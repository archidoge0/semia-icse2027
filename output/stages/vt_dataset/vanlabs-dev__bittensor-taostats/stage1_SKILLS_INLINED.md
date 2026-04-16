# TaoStats Skill

**Purpose**: Interact with TaoStats API for Bittensor blockchain data - subnets, validators, miners, staking, emissions, and more.

**API Documentation**: https://docs.taostats.io/  
**Base URL**: `https://api.taostats.io`  
**Rate Limit**: 5 calls/minute (free tier)

---
## Setup

### 1. Set API Key
Get a free API key from [taostats.io](https://taostats.io) and export it as an environment variable:
```bash
export TAOSTATS_API_KEY="tao-xxxxx:yyyyy"
```

### 2. Source Helper Functions
```bash
source ~/.openclaw/workspace/skills/taostats/taostats.sh
```

---

## Complete Endpoint Reference

### dTAO Pool Endpoints

#### `GET /api/dtao/pool/latest/v1?netuid={N}`
**CRITICAL**: This endpoint has EVERYTHING for trading decisions.

**Key Fields**:
- `price` - Current alpha price in TAO
- `root_prop` - % of price from root TAO injection (CRITICAL for entry validation)
- `fear_and_greed_index` / `fear_and_greed_sentiment` - Market sentiment
- `seven_day_prices` - Historical price array (42 data points)
- `price_change_1_hour`, `price_change_1_day`, `price_change_1_week`, `price_change_1_month`
- `market_cap`, `liquidity`, `total_tao`, `total_alpha`
- `tao_volume_24_hr`, `alpha_volume_24_hr`, `buys_24_hr`, `sells_24_hr`
- `highest_price_24_hr`, `lowest_price_24_hr`

**Example**:
```bash
curl -s "https://api.taostats.io/api/dtao/pool/latest/v1?netuid=33" \
  -H "Authorization: $TAOSTATS_API_KEY" | jq '.data[0].root_prop'
# Returns: "0.2104087259347016725" (21% - GOOD entry)
```

#### `GET /api/dtao/pool/history/v1?netuid={N}&limit={L}`
Historical pool snapshots for backtesting.

#### `GET /api/dtao/validator/yield/latest/v1?netuid={N}`
Validator APYs with multiple timeframes.

**Key Fields**:
- `seven_day_apy` - Primary metric for staking decisions
- `one_day_apy`, `one_hour_apy`, `thirty_day_apy`
- `seven_day_epoch_participation` - Validator reliability
- `name`, `hotkey.ss58`, `stake`, `take`

**Example**:
```bash
curl -s "https://api.taostats.io/api/dtao/validator/yield/latest/v1?netuid=33" \
  -H "Authorization: $TAOSTATS_API_KEY" | \
  jq -r '.data | sort_by(-.seven_day_apy) | .[0] | 
  "\(.name // .hotkey.ss58): \(.seven_day_apy * 100)% APY"'
```

#### `GET /api/dtao/stake_balance/latest/v1?coldkey={COLDKEY}`
All stake positions across all subnets.

**Key Fields**:
- `netuid`, `hotkey.ss58`, `hotkey_name`
- `balance_as_tao` - ⚠️ IN RAO (divide by 1e9)
- `price`, `price_change_1_day`
- `root_prop` - Per-position root proportion

### Subnet Endpoints

#### `GET /api/subnet/latest/v1` or `?netuid={N}`
Complete subnet parameters and economics.

**Key Fields**:
- `netuid`, `emission`, `projected_emission`
- `net_flow_1_day`, `net_flow_7_days`, `net_flow_30_days` - Capital flow tracking
- `recycled_24_hours`, `recycled_lifetime` - Registration economics
- `tao_flow`, `excess_tao` - dTAO mechanics
- `immune_owner_uids_limit`, `immunity_period` - Risk assessment
- `max_validators`, `active_validators`
- `difficulty`, `adjustment_alpha` - Mining economics

#### `GET /api/subnet/registration/v1?netuid={N}`
Subnet registration details.

**Key Fields**:
- `owner.ss58` - Subnet owner
- `registration_cost` - Current registration cost
- `timestamp` - When registered

### Validator Endpoints

#### `GET /api/validator/latest/v1?netuid={N}`
Current validator state.

**Key Fields**:
- `apr`, `apr_7_day_average`, `apr_30_day_average`
- `nominator_return_per_k` - Staker yield per 1000 TAO
- `nominators`, `nominators_24_hr_change` - Capital inflows/outflows
- `stake`, `stake_24_hr_change`, `validator_stake`, `system_stake`
- `take` - Commission rate
- `name`, `coldkey.ss58`, `hotkey.ss58`
- `permits` - Subnet permissions

#### `GET /api/validator/history/v1?netuid={N}&hotkey={H}&limit={L}`
Historical validator performance.

**Key Fields**:
- All APR metrics with daily granularity
- `nominators_24_hr_change` - Track capital movements
- `dominance`, `subnet_dominance` - Market share

### Transaction Endpoints

#### `GET /api/delegation/v1?nominator={COLDKEY}&action={all|stake|unstake}&limit={L}`
Complete transaction history (stakes, unstakes, transfers).

**Key Fields**:
- `action` ("add" = stake, "remove" = unstake)
- `amount`, `rate` (price), `tao_amount`, `alpha_amount`
- `fee`, `slippage`
- `block_number`, `timestamp`
- `hotkey.ss58`, `coldkey.ss58`

#### `GET /api/transfer/v1?from={COLDKEY}&limit={L}`
TAO transfer history (not staking).

**Key Fields**:
- `from.ss58`, `to.ss58`, `amount`, `fee`
- `block_number`, `timestamp`

### Metagraph Endpoints

#### `GET /api/metagraph/latest/v1?netuid={N}&limit={L}`
Complete subnet state for every neuron.

**Key Fields**:
- `uid`, `hotkey.ss58`, `coldkey.ss58`
- `rank`, `trust`, `consensus`, `incentive`, `dividends`, `emission`
- `alpha_stake`, `root_stake`, `total_alpha_stake`
- `daily_mining_alpha`, `daily_validating_alpha`, `daily_reward`
- `validator_permit`, `is_immunity_period`, `in_danger`
- `daily_burned_alpha`, `daily_owner_alpha`

#### `GET /api/neuron/latest/v1?netuid={N}&limit={L}`
Simplified neuron view with pruning risk.

**Key Fields**:
- `uid`, `name`, `hotkey.ss58`, `coldkey.ss58`
- `pruning_score`, `in_danger`, `is_immune`
- `miner_rank`, `validator_rank`

---

## Quick Reference

### Get Subnet Pool Data
```bash
taostats_pool 33
# Returns: price, root_prop, fear_and_greed_index, 7-day price history, volume
```

### Get Validator APYs
```bash
taostats_validator_yield 33
# Returns: All validators with 1h/1d/7d/30d APYs
```

### Get Stake Balances
```bash
taostats_stake_balance "YOUR_COLDKEY_HERE"
# Returns: All positions with root_prop per subnet
```

### Get Transaction History
```bash
taostats_delegation_history "YOUR_COLDKEY_HERE"
# Returns: All stake/unstake transactions with slippage
```

### Get Subnet Parameters
```bash
taostats_subnet_info 33
# Returns: Emissions, net flows, registration cost, immunity params
```

### Get Metagraph
```bash
taostats_metagraph 33
# Returns: All neurons with stakes, ranks, emissions
```

---

## Common Patterns

### Check Entry Quality (root_prop < 0.30)
```bash
NETUID=33
ROOT_PROP=$(curl -s "https://api.taostats.io/api/dtao/pool/latest/v1?netuid=$NETUID" \
  -H "Authorization: $TAOSTATS_API_KEY" | jq -r '.data[0].root_prop')

if (( $(echo "$ROOT_PROP < 0.30" | bc -l) )); then
  echo "SN$NETUID: GOOD entry (root_prop: $ROOT_PROP)"
else
  echo "SN$NETUID: AVOID (root_prop: $ROOT_PROP - artificial price)"
fi
```

### Find Best Validator for Subnet
```bash
NETUID=33
curl -s "https://api.taostats.io/api/dtao/validator/yield/latest/v1?netuid=$NETUID" \
  -H "Authorization: $TAOSTATS_API_KEY" | \
  jq -r '.data | sort_by(-.seven_day_apy) | .[0] | 
  "\(.name // .hotkey.ss58) | APY: \(.seven_day_apy * 100)% | Commission: \(.take * 100)%"'
```

### Check Portfolio with root_prop per Position
```bash
COLDKEY="YOUR_COLDKEY_HERE"
curl -s "https://api.taostats.io/api/dtao/stake_balance/latest/v1?coldkey=$COLDKEY" \
  -H "Authorization: $TAOSTATS_API_KEY" | \
  jq -r '.data[] | 
  "SN\(.netuid): \((.balance_as_tao | tonumber) / 1000000000) TAO | root_prop: \(.root_prop)"'
```

### Scan for High APY Opportunities (S-tier only)
```bash
for NETUID in 33 64 51 13 3 1 100; do
  MAX_APY=$(curl -s "https://api.taostats.io/api/dtao/validator/yield/latest/v1?netuid=$NETUID" \
    -H "Authorization: $TAOSTATS_API_KEY" | jq -r '.data | max_by(.seven_day_apy) | .seven_day_apy')
  echo "$NETUID|$MAX_APY"
  sleep 0.3
done | sort -t'|' -k2 -rn | while IFS='|' read netuid apy; do
  printf "SN%-3s: %6.1f%%\n" "$netuid" "$(echo "$apy * 100" | bc -l)"
done
```

### Monitor Capital Flows (net_flow indicates momentum)
```bash
curl -s "https://api.taostats.io/api/subnet/latest/v1" \
  -H "Authorization: $TAOSTATS_API_KEY" | \
  jq -r '.data[] | select(.netuid != 0) | 
  "SN\(.netuid): net_flow_7d=\(.net_flow_7_days) | emission=\(.emission)"' | \
  sort -t'=' -k2 -rn | head -10
```

---

## Python Tools

### `taostats_client.py`
Robust API client with automatic retry logic.

```python
from taostats_client import TaostatsAPI

api = TaostatsAPI("your-api-key")

# Single call with retry
result = api.get_json("dtao/pool/latest/v1?netuid=33")

# Paginated (handles all pages automatically)
all_data = api.get_paginated("dtao/stake_balance/latest/v1?coldkey=XYZ")

# Balance history
history = api.get_balance_history(coldkey, start_timestamp, end_timestamp)
```

### `balance_history.py`
Track daily portfolio changes over time.

```bash
# View last 30 days
python3 skills/taostats/balance_history.py --days 30

# Export to CSV
python3 skills/taostats/balance_history.py --days 90 --export
```

**Output:**
```
📊 Portfolio History (30 records):
--------------------------------------------------------------------------------
Date         Free τ    Staked τ    Total τ    Daily Δ
--------------------------------------------------------------------------------
2026-01-07   0.0234    1.9567    1.9801            
2026-01-08   0.0256    1.9789    2.0045   +0.0244
...
Overall Change: +0.5399 τ (+27.27%)
```

---

## Bash Functions (taostats.sh)

### Core Trading Functions

#### `taostats_pool <netuid>`
Get full pool data including root_prop and fear & greed.
- **Returns**: price, root_prop, fear_and_greed_index, seven_day_prices, volume
- **Use for**: Entry validation, sentiment analysis, price history

#### `taostats_pool_history <netuid> [limit]`
Historical pool snapshots.
- **Returns**: Time-series of pool state
- **Use for**: Backtesting, trend analysis

#### `taostats_validator_yield <netuid>`
All validators with APYs.
- **Returns**: 1h/1d/7d/30d APYs, participation rates
- **Use for**: Validator selection

#### `taostats_stake_balance <coldkey>`
All positions with per-subnet root_prop.
- **Returns**: Balance, price, root_prop per position
- **Use for**: Portfolio monitoring, risk assessment

#### `taostats_delegation_history <coldkey> [limit]`
Transaction history with slippage.
- **Returns**: Stakes, unstakes, fees, slippage
- **Use for**: Performance tracking, tax records

### Subnet Analysis Functions

#### `taostats_subnet_info [netuid]`
Subnet parameters and economics.
- **Returns**: Emissions, net flows, registration costs
- **Use for**: Fundamental analysis

#### `taostats_subnet_registration <netuid>`
Subnet ownership and registration details.
- **Returns**: Owner, registration cost, timestamp
- **Use for**: Due diligence

### Validator Analysis Functions

#### `taostats_validator_info <netuid>`
Current validator state.
- **Returns**: APR, nominator returns, stake changes
- **Use for**: Deep validator research

#### `taostats_validator_history <netuid> <hotkey> [limit]`
Historical validator performance.
- **Returns**: Daily APR trends
- **Use for**: Validator reliability assessment

### Metagraph Functions

#### `taostats_metagraph <netuid>`
Complete subnet state.
- **Returns**: All neurons with stakes, emissions, ranks
- **Use for**: Ecosystem analysis

#### `taostats_neurons <netuid>`
Simplified neuron view.
- **Returns**: Pruning scores, immunity status
- **Use for**: Risk monitoring

---

## Rate Limit Handling

**Free tier**: 5 calls per minute

**Best practices**:
1. Cache pool data (changes slowly)
2. Use `sleep 0.3` between calls (20 calls/min safe)
3. Batch where possible
4. Monitor for 429 errors

**Example rate-limited loop**:
```bash
for NETUID in {1..50}; do
  taostats_pool $NETUID | jq -r '.data[0] | "SN\(.netuid): root_prop=\(.root_prop)"'
  sleep 0.3
done
```

---

## Error Handling

| Code | Cause | Fix |
|------|-------|-----|
| 401 | Invalid API key | Check `.taostats` format, no "Bearer" prefix |
| 404 | Wallet not indexed | Wait 1-2 hours for new wallets |
| 429 | Rate limit | Add `sleep` delays between calls |
| Empty | Inactive subnet | Check if subnet exists first |

---

## Critical Fields for Trading

### Entry Validation
- `root_prop` < 0.30 = Good (organic price)
- `root_prop` > 0.70 = Bad (artificially pumped)

### Momentum Signals
- `net_flow_7_days` > 0 = Capital inflow
- `nominators_24_hr_change` > 0 = Growing validator stake

### Risk Metrics
- `in_danger` = true → Pruning risk
- `is_immunity_period` = true → Protected from dereg
- `pruning_score` → Lower is safer

### Sentiment
- `fear_and_greed_index` < 30 = Fear (potential buy)
- `fear_and_greed_index` > 70 = Greed (potential wait)

---

## Known Issues

### `balance_as_tao` Field Bug
**Issue**: Returns value in rao (raw units), not TAO.

**Workaround**: Always divide by 1,000,000,000
```bash
balance_tao=$(echo "$balance_as_tao / 1000000000" | bc -l)
```

**Affected endpoints**:
- `/api/dtao/stake_balance/latest/v1`

---

## Integration Examples

### Entry Scanner (root_prop + APY + flow)
```bash
#!/bin/bash
source ~/.openclaw/workspace/skills/taostats/taostats.sh

echo "=== High-Quality Entry Opportunities ==="
for NETUID in 33 64 51 13 3 1 100 117 12 120; do
  POOL=$(taostats_pool $NETUID)
  ROOT_PROP=$(echo "$POOL" | jq -r '.data[0].root_prop')
  PRICE=$(echo "$POOL" | jq -r '.data[0].price')
  FEAR_GREED=$(echo "$POOL" | jq -r '.data[0].fear_and_greed_sentiment')
  
  MAX_APY=$(taostats_validator_yield $NETUID | jq -r '.data | max_by(.seven_day_apy) | .seven_day_apy')
  
  if (( $(echo "$ROOT_PROP < 0.30" | bc -l) )); then
    printf "SN%-3s | root_prop: %.2f | APY: %5.1f%% | Sentiment: %s\n" \
      "$NETUID" "$ROOT_PROP" "$(echo "$MAX_APY * 100" | bc -l)" "$FEAR_GREED"
  fi
  sleep 0.3
done
```

### Portfolio Risk Monitor
```bash
#!/bin/bash
source ~/.openclaw/workspace/skills/taostats/taostats.sh

COLDKEY="YOUR_COLDKEY"
echo "=== Portfolio Risk Assessment ==="

taostats_stake_balance $COLDKEY | jq -r '.data[] | 
  "\(.netuid)|\(.balance_as_tao)|\(.root_prop)"' | while IFS='|' read netuid balance root_prop; do
  BALANCE_TAO=$(echo "$balance / 1000000000" | bc -l)
  if (( $(echo "$root_prop > 0.50" | bc -l) )); then
    printf "⚠️ SN%-3s: %6.3f TAO | HIGH root_prop: %.2f - Consider exit\n" "$netuid" "$BALANCE_TAO" "$root_prop"
  else
    printf "✅ SN%-3s: %6.3f TAO | OK root_prop: %.2f\n" "$netuid" "$BALANCE_TAO" "$root_prop"
  fi
done
```

---

## Python Wrapper

```python
import requests
import os

class TaoStatsAPI:
    def __init__(self):
        self.base_url = "https://api.taostats.io"
        self.api_key = os.getenv("TAOSTATS_API_KEY")
        
    def _get(self, endpoint):
        headers = {"Authorization": self.api_key, "accept": "application/json"}
        r = requests.get(f"{self.base_url}{endpoint}", headers=headers)
        return r.json()
    
    def pool(self, netuid):
        """Get pool data with root_prop and fear & greed"""
        return self._get(f"/api/dtao/pool/latest/v1?netuid={netuid}")
    
    def validator_yield(self, netuid):
        """Get all validators with APYs"""
        return self._get(f"/api/dtao/validator/yield/latest/v1?netuid={netuid}")
    
    def stake_balance(self, coldkey):
        """Get all positions with root_prop per subnet"""
        return self._get(f"/api/dtao/stake_balance/latest/v1?coldkey={coldkey}")
    
    def subnet_info(self, netuid=None):
        """Get subnet parameters and net flows"""
        if netuid:
            return self._get(f"/api/subnet/latest/v1?netuid={netuid}")
        return self._get("/api/subnet/latest/v1")

# Usage
api = TaoStatsAPI()
pool = api.pool(33)
print(f"SN33 root_prop: {pool['data'][0]['root_prop']}")
```

---

## Skill Maintenance

**Last Updated**: 2026-02-06  
**Author**: vanlabs-dev  
**Dependencies**: `curl`, `jq`, `bc`

**Changelog**:
- 2026-02-06: COMPLETE OVERHAUL - Discovered root_prop, fear_and_greed, 7-day history in pool endpoint
- 2026-02-06: Added all working endpoints from discovery testing
- 2026-02-06: Added entry validation patterns using root_prop
- 2026-02-03: Initial version

**TODO**:
- [ ] Add caching layer for pool data
- [ ] Build retry logic with exponential backoff
- [ ] Create real-time monitoring dashboard
- [ ] Add root_prop alerts for portfolio positions

## [Additional Markdown]

### README.md

# TaoStats Skill - Quick Start

## Installation
```bash
# Already installed at ~/.openclaw/workspace/skills/taostats/
```

## Setup
1. Ensure `.taostats` file exists in workspace root with your API key
2. Source the functions: `source ~/.openclaw/workspace/skills/taostats/taostats.sh`

## Most Useful Commands

### Check Portfolio
```bash
taostats_stake_balance "YOUR_COLDKEY" | jq '.data[] | "SN\(.netuid): \((.balance_as_tao | tonumber) / 1e9) TAO"'
```

### Find Best Validator
```bash
taostats_top_validators 12
```

### Scan for High APY
```bash
taostats_scan_apy 80  # Find subnets with >80% APY
```

### Check Transaction History
```bash
taostats_delegation_history "YOUR_COLDKEY" 10
```

### Get Total Staked
```bash
taostats_total_staked "YOUR_COLDKEY"
```

## Full Documentation
See `SKILL.md` for complete function reference and examples.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vanlabs-dev",
  "slug": "bittensor-taostats",
  "displayName": "Bittensor - taostats",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770781940687,
    "commit": "https://github.com/openclaw/skills/commit/8ca463f57cb2ec2d2f08dfd55be943218c41bb65"
  },
  "history": []
}
```

### balance_history.py

```python
#!/usr/bin/env python3
"""
Historical Balance Tracker
Track daily portfolio balance changes via TaoStats API
"""

import sys
import json
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common.config import COLDKEY, RAO_TO_TAO, get_taostats_client

def get_api():
    """Initialize API client"""
    return get_taostats_client()

def get_daily_balances(days: int = 30):
    """
    Get daily balance history for portfolio tracking
    
    Args:
        days: Number of days to look back
        
    Returns:
        List of daily balance records
    """
    api = get_api()
    
    # Calculate timestamps
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    start_timestamp = int(start_date.timestamp())
    end_timestamp = int(end_date.timestamp())
    
    print(f"Fetching balance history from {start_date.date()} to {end_date.date()}...")
    
    try:
        history = api.get_balance_history(COLDKEY, start_timestamp, end_timestamp)
        
        print(f"\n📊 Portfolio History ({len(history)} records):")
        print("-" * 80)
        print(f"{'Date':<12} {'Free τ':>12} {'Staked τ':>12} {'Total τ':>12} {'Daily Δ':>10}")
        print("-" * 80)
        
        prev_total = 0
        for record in history:
            date = record.get('timestamp', '')[:10]
            free = float(record.get('balance_free', 0)) / RAO_TO_TAO
            staked = float(record.get('balance_staked', 0)) / RAO_TO_TAO
            total = float(record.get('balance_total', 0)) / RAO_TO_TAO
            
            delta = ""
            if prev_total > 0:
                change = total - prev_total
                delta = f"{change:+.4f}"
            
            print(f"{date:<12} {free:>12.4f} {staked:>12.4f} {total:>12.4f} {delta:>10}")
            prev_total = total
        
        print("-" * 80)
        
        if history:
            first = history[0]
            last = history[-1]
            first_total = float(first.get('balance_total', 0)) / RAO_TO_TAO
            last_total = float(last.get('balance_total', 0)) / RAO_TO_TAO
            overall_change = last_total - first_total
            pct_change = (overall_change / first_total * 100) if first_total > 0 else 0
            
            print(f"\nOverall Change: {overall_change:+.4f} τ ({pct_change:+.2f}%)")
        
        return history
        
    except Exception as e:
        print(f"Error: {e}")
        return []

def export_to_csv(history: list, filename: str = None):
    """Export balance history to CSV"""
    if not filename:
        date_str = datetime.now().strftime("%Y%m%d")
        filename = f"portfolio_history_{date_str}.csv"
    
    filepath = Path("~/.openclaw/workspace/data").expanduser() / filename
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    with open(filepath, 'w') as f:
        f.write("date,free_tao,staked_tao,total_tao,total_delta\n")
        
        prev_total = 0
        for record in history:
            date = record.get('timestamp', '')[:10]
            free = float(record.get('balance_free', 0)) / RAO_TO_TAO
            staked = float(record.get('balance_staked', 0)) / RAO_TO_TAO
            total = float(record.get('balance_total', 0)) / RAO_TO_TAO
            
            delta = total - prev_total if prev_total > 0 else 0
            
            f.write(f"{date},{free:.6f},{staked:.6f},{total:.6f},{delta:.6f}\n")
            prev_total = total
    
    print(f"\n✅ Exported to: {filepath}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Track historical portfolio balances")
    parser.add_argument("--days", type=int, default=30, help="Number of days to track")
    parser.add_argument("--export", action="store_true", help="Export to CSV")
    
    args = parser.parse_args()
    
    history = get_daily_balances(args.days)
    
    if args.export and history:
        export_to_csv(history)
```

### skill.json

```json
{
  "name": "taostats",
  "version": "1.1.0",
  "description": "TaoStats API wrapper for Bittensor blockchain data - subnets, validators, staking, emissions. Read-only GET calls to api.taostats.io.",
  "author": "vanlabs-dev",
  "created": "2026-02-03",
  "tags": [
    "bittensor",
    "taostats",
    "blockchain",
    "crypto",
    "api"
  ],
  "dependencies": {
    "system": [
      "curl",
      "jq",
      "bc"
    ],
    "python": [
      "requests"
    ],
    "api": [
      "TaoStats API key (free tier at taostats.io)"
    ]
  },
  "files": {
    "main": "taostats.sh",
    "python": [
      "taostats_client.py",
      "balance_history.py",
      "validator_tracker.py"
    ],
    "docs": [
      "SKILL.md",
      "README.md"
    ]
  },
  "credentials": {
    "required": [
      "TAOSTATS_API_KEY"
    ],
    "description": "Free API key from taostats.io. Export as environment variable.",
    "storage": "environment_variable"
  },
  "setup": {
    "env_vars": [
      "TAOSTATS_API_KEY"
    ]
  },
  "permissions": {
    "network": [
      "api.taostats.io"
    ],
    "filesystem": "read-only",
    "disableModelInvocation": true
  },
  "functions": [
    "taostats_pool",
    "taostats_validator_yield",
    "taostats_stake_balance",
    "taostats_delegation_history",
    "taostats_pruning",
    "taostats_dev_activity",
    "taostats_metagraph",
    "taostats_slippage",
    "taostats_coldkey_balance",
    "taostats_top_validators",
    "taostats_total_staked",
    "taostats_dereg_risk",
    "taostats_scan_apy",
    "taostats_tao_price",
    "rao_to_tao",
    "tao_to_rao",
    "taostats_batch_apy"
  ],
  "examples": [
    {
      "name": "Check portfolio",
      "command": "taostats_total_staked YOUR_COLDKEY"
    },
    {
      "name": "Find best validator",
      "command": "taostats_top_validators 12"
    },
    {
      "name": "Scan high APY",
      "command": "taostats_scan_apy 100"
    }
  ],
  "requires": {
    "env": [
      "TAOSTATS_API_KEY"
    ]
  }
}
```

### taostats.sh

```shell
#!/bin/bash
# TaoStats API Helper Functions
# Source this file to use: source ~/path/to/skills/taostats/taostats.sh

# Load API key from environment variable (preferred) or fallback to .taostats file
if [ -z "$TAOSTATS_API_KEY" ] && [ -f ~/.openclaw/workspace/.taostats ]; then
    export TAOSTATS_API_KEY=$(grep TAOSTATS_API_KEY ~/.openclaw/workspace/.taostats | cut -d= -f2)
fi

if [ -z "$TAOSTATS_API_KEY" ]; then
    echo "⚠️  TAOSTATS_API_KEY not set. Export it: export TAOSTATS_API_KEY=your-key" >&2
fi

# Base URL
TAOSTATS_BASE_URL="https://api.taostats.io"

# Internal helper for GET requests with retry logic
_taostats_get() {
    local endpoint="$1"
    local max_retries=3
    local retry_delay=12
    local attempt=0
    
    while [ $attempt -lt $max_retries ]; do
        local response=$(curl -s "${TAOSTATS_BASE_URL}${endpoint}" \
            -H "Authorization: ${TAOSTATS_API_KEY}" \
            -H "accept: application/json" \
            -w "\n%{http_code}")
        
        local http_code=$(echo "$response" | tail -1)
        local body=$(echo "$response" | sed '$d')
        
        # Check for rate limit (429)
        if [ "$http_code" = "429" ]; then
            attempt=$((attempt + 1))
            if [ $attempt -lt $max_retries ]; then
                echo "  Rate limited. Waiting ${retry_delay}s... (retry $attempt/$max_retries)" >&2
                sleep $retry_delay
                continue
            else
                echo "Error: Rate limit exceeded after $max_retries retries" >&2
                return 1
            fi
        fi
        
        # Check for errors
        if [ "$http_code" != "200" ] || echo "$body" | grep -q '"error"'; then
            echo "API Failure (HTTP $http_code): $body" >&2
            return 1
        fi
        
        echo "$body"
        return 0
    done
}

# Python API Client (more robust, with retry logic)
# Usage: taostats_py <endpoint>
taostats_py() {
    local endpoint="$1"
    python3 "${SKILL_DIR}/taostats_client.py" "$endpoint"
}

# ==================== Core Queries ====================

# Get dTAO pool data for a subnet (includes root_prop, fear_and_greed, 7-day history)
# Usage: taostats_pool <netuid>
taostats_pool() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_pool <netuid>" >&2
        return 1
    fi
    _taostats_get "/api/dtao/pool/latest/v1?netuid=${netuid}"
}

# Get historical pool snapshots for backtesting
# Usage: taostats_pool_history <netuid> [limit]
taostats_pool_history() {
    local netuid="$1"
    local limit="${2:-100}"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_pool_history <netuid> [limit]" >&2
        return 1
    fi
    _taostats_get "/api/dtao/pool/history/v1?netuid=${netuid}&limit=${limit}"
}

# Get validator yield (APY) for a subnet
# Usage: taostats_validator_yield <netuid>
taostats_validator_yield() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_validator_yield <netuid>" >&2
        return 1
    fi
    _taostats_get "/api/dtao/validator/yield/latest/v1?netuid=${netuid}"
}

# Get stake balances for a coldkey across all subnets
# Usage: taostats_stake_balance <coldkey>
taostats_stake_balance() {
    local coldkey="$1"
    if [ -z "$coldkey" ]; then
        echo "Usage: taostats_stake_balance <coldkey>" >&2
        return 1
    fi
    _taostats_get "/api/dtao/stake_balance/latest/v1?coldkey=${coldkey}"
}

# Get delegation transaction history
# Usage: taostats_delegation_history <coldkey> [limit]
taostats_delegation_history() {
    local coldkey="$1"
    local limit="${2:-50}"
    if [ -z "$coldkey" ]; then
        echo "Usage: taostats_delegation_history <coldkey> [limit]" >&2
        return 1
    fi
    _taostats_get "/api/delegation/v1?nominator=${coldkey}&action=all&page=1&limit=${limit}"
}

# Get pruning data for all subnets
# Usage: taostats_pruning
taostats_pruning() {
    _taostats_get "/api/subnet/pruning/latest/v1"
}

# Get dev activity for all subnets
# Usage: taostats_dev_activity
taostats_dev_activity() {
    _taostats_get "/api/dev_activity/latest/v1"
}

# Get metagraph (full subnet state)
# Usage: taostats_metagraph <netuid>
taostats_metagraph() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_metagraph <netuid>" >&2
        return 1
    fi
    _taostats_get "/api/metagraph/latest/v1?netuid=${netuid}"
}

# Get simplified neuron view with pruning risk
# Usage: taostats_neurons <netuid> [limit]
taostats_neurons() {
    local netuid="$1"
    local limit="${2:-100}"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_neurons <netuid> [limit]" >&2
        return 1
    fi
    _taostats_get "/api/neuron/latest/v1?netuid=${netuid}&limit=${limit}"
}

# Get subnet parameters and economics
# Usage: taostats_subnet_info [netuid]
taostats_subnet_info() {
    local netuid="$1"
    if [ -n "$netuid" ]; then
        _taostats_get "/api/subnet/latest/v1?netuid=${netuid}"
    else
        _taostats_get "/api/subnet/latest/v1"
    fi
}

# Get subnet registration details (owner, cost)
# Usage: taostats_subnet_registration <netuid>
taostats_subnet_registration() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_subnet_registration <netuid>" >&2
        return 1
    fi
    _taostats_get "/api/subnet/registration/v1?netuid=${netuid}"
}

# Get detailed validator info
# Usage: taostats_validator_info <netuid>
taostats_validator_info() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_validator_info <netuid>" >&2
        return 1
    fi
    _taostats_get "/api/validator/latest/v1?netuid=${netuid}"
}

# Get validator historical performance
# Usage: taostats_validator_history <netuid> <hotkey> [limit]
taostats_validator_history() {
    local netuid="$1"
    local hotkey="$2"
    local limit="${3:-100}"
    if [ -z "$netuid" ] || [ -z "$hotkey" ]; then
        echo "Usage: taostats_validator_history <netuid> <hotkey> [limit]" >&2
        return 1
    fi
    _taostats_get "/api/validator/history/v1?netuid=${netuid}&hotkey=${hotkey}&limit=${limit}"
}

# Get transfer history (non-staking)
# Usage: taostats_transfer_history <coldkey> [limit]
taostats_transfer_history() {
    local coldkey="$1"
    local limit="${2:-50}"
    if [ -z "$coldkey" ]; then
        echo "Usage: taostats_transfer_history <coldkey> [limit]" >&2
        return 1
    fi
    _taostats_get "/api/transfer/v1?from=${coldkey}&limit=${limit}"
}

# Calculate slippage for a trade
# Usage: taostats_slippage <netuid> <amount_rao> <direction>
# Direction: tao_to_alpha or alpha_to_tao
taostats_slippage() {
    local netuid="$1"
    local amount_rao="$2"
    local direction="$3"
    if [ -z "$netuid" ] || [ -z "$amount_rao" ] || [ -z "$direction" ]; then
        echo "Usage: taostats_slippage <netuid> <amount_rao> <direction>" >&2
        echo "Direction: tao_to_alpha or alpha_to_tao" >&2
        return 1
    fi
    _taostats_get "/api/dtao/slippage/v1?netuid=${netuid}&input_tokens=${amount_rao}&direction=${direction}"
}

# Get free TAO balance (not staked)
# Usage: taostats_coldkey_balance <coldkey>
taostats_coldkey_balance() {
    local coldkey="$1"
    if [ -z "$coldkey" ]; then
        echo "Usage: taostats_coldkey_balance <coldkey>" >&2
        return 1
    fi
    _taostats_get "/api/wallet/coldkey/balance/latest/v2?coldkey=${coldkey}"
}

# ==================== Helper Functions ====================

# Get top N validators by APY for a subnet
# Usage: taostats_top_validators <netuid> [n]
taostats_top_validators() {
    local netuid="$1"
    local n="${2:-10}"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_top_validators <netuid> [n]" >&2
        return 1
    fi
    taostats_validator_yield "$netuid" | jq -r --arg n "$n" \
        '.data | sort_by(-.seven_day_apy) | .[:($n | tonumber)] | .[] | 
        "\(.name // .hotkey.ss58): \(.seven_day_apy * 100 | floor)% APY"'
}

# Get total staked TAO for a coldkey
# Usage: taostats_total_staked <coldkey>
taostats_total_staked() {
    local coldkey="$1"
    if [ -z "$coldkey" ]; then
        echo "Usage: taostats_total_staked <coldkey>" >&2
        return 1
    fi
    taostats_stake_balance "$coldkey" | jq -r \
        '[.data[].balance_as_tao | tonumber] | add / 1000000000'
}

# Check if subnet is at deregistration risk
# Usage: taostats_dereg_risk <netuid>
taostats_dereg_risk() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_dereg_risk <netuid>" >&2
        return 1
    fi
    taostats_pruning | jq -r --arg netuid "$netuid" \
        '.data[] | select(.netuid == ($netuid | tonumber)) | 
        if .is_immune then
            "✅ SAFE - Immune (expires: \(.immunity_period_end))"
        elif .pruning_rank < 20 then
            "🚨 HIGH RISK - Rank \(.pruning_rank)/\(.total_validators) (non-immune)"
        else
            "⚠️  MEDIUM RISK - Rank \(.pruning_rank)/\(.total_validators) (non-immune)"
        end'
}

# Scan all subnets for APY opportunities above threshold
# Usage: taostats_scan_apy <min_apy_percent>
taostats_scan_apy() {
    local min_apy="${1:-100}"
    echo "Scanning for subnets with >${min_apy}% APY..." >&2
    for netuid in {1..50}; do
        max_apy=$(taostats_validator_yield $netuid 2>/dev/null | \
            jq -r '.data | max_by(.seven_day_apy) | .seven_day_apy * 100' 2>/dev/null || echo "0")
        
        if [ "$max_apy" != "null" ] && [ "$max_apy" != "0" ]; then
            if (( $(echo "$max_apy > $min_apy" | bc -l) )); then
                subnet_name=$(python3 ~/.openclaw/workspace/scripts/subnet_db.py name "$netuid" 2>/dev/null || echo "Unknown")
                printf "SN%-3s %-25s %6.1f%%\n" "$netuid" "$subnet_name" "$max_apy"
            fi
        fi
        sleep 0.3  # Rate limit
    done
}

# Get current TAO price in USD
# Usage: taostats_tao_price
taostats_tao_price() {
    # Use subnet pool data
    local pool=$(taostats_pool 1)
    echo "$pool" | jq -r '.data[0].price'
}

# Get root_prop for entry validation
# Usage: taostats_root_prop <netuid>
taostats_root_prop() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_root_prop <netuid>" >&2
        return 1
    fi
    taostats_pool "$netuid" | jq -r '.data[0].root_prop'
}

# Check if entry is safe (root_prop < threshold)
# Usage: taostats_entry_check <netuid> [threshold]
taostats_entry_check() {
    local netuid="$1"
    local threshold="${2:-0.30}"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_entry_check <netuid> [threshold]" >&2
        return 1
    fi
    
    local pool=$(taostats_pool "$netuid")
    local root_prop=$(echo "$pool" | jq -r '.data[0].root_prop')
    local price=$(echo "$pool" | jq -r '.data[0].price')
    local fear_greed=$(echo "$pool" | jq -r '.data[0].fear_and_greed_sentiment')
    
    if (( $(echo "$root_prop < $threshold" | bc -l) )); then
        echo "✅ SN${netuid}: GOOD entry | price: $price | root_prop: $root_prop | sentiment: $fear_greed"
        return 0
    else
        echo "⚠️  SN${netuid}: AVOID | price: $price | root_prop: $root_prop (artificial pump) | sentiment: $fear_greed"
        return 1
    fi
}

# Scan S-tier subnets for best entry opportunities
# Usage: taostats_scan_entries
taostats_scan_entries() {
    echo "=== Scanning S-tier subnets for entry opportunities ==="
    local subnets="33 64 51 13 3 1 100"  # S-tier netuids
    for netuid in $subnets; do
        taostats_entry_check "$netuid" 2>/dev/null
        sleep 0.3
    done
}

# Get fear & greed index for a subnet
# Usage: taostats_sentiment <netuid>
taostats_sentiment() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_sentiment <netuid>" >&2
        return 1
    fi
    taostats_pool "$netuid" | jq -r '.data[0] | "Index: \(.fear_and_greed_index) | Sentiment: \(.fear_and_greed_sentiment)"'
}

# Get 7-day price performance
# Usage: taostats_price_change <netuid>
taostats_price_change() {
    local netuid="$1"
    if [ -z "$netuid" ]; then
        echo "Usage: taostats_price_change <netuid>" >&2
        return 1
    fi
    taostats_pool "$netuid" | jq -r '.data[0] | "1h: \(.price_change_1_hour // 0 * 100)% | 1d: \(.price_change_1_day // 0 * 100)% | 1w: \(.price_change_1_week // 0 * 100)% | 1m: \(.price_change_1_month // 0 * 100)%"'
}

# Convert rao to TAO
# Usage: rao_to_tao <rao_amount>
rao_to_tao() {
    local rao="$1"
    echo "scale=9; $rao / 1000000000" | bc -l
}

# Convert TAO to rao
# Usage: tao_to_rao <tao_amount>
tao_to_rao() {
    local tao="$1"
    echo "$tao * 1000000000" | bc | cut -d. -f1
}

# ==================== Batch Queries ====================

# Get APY for multiple subnets at once
# Usage: taostats_batch_apy <netuid1> <netuid2> ...
taostats_batch_apy() {
    for netuid in "$@"; do
        max_apy=$(taostats_validator_yield $netuid 2>/dev/null | \
            jq -r '.data | max_by(.seven_day_apy) | .seven_day_apy * 100' 2>/dev/null || echo "N/A")
        echo "SN${netuid}: ${max_apy}%"
        sleep 0.3
    done
}

# ==================== Export Functions ====================

# Make functions available to subshells
export -f _taostats_get
export -f taostats_pool
export -f taostats_pool_history
export -f taostats_validator_yield
export -f taostats_validator_info
export -f taostats_validator_history
export -f taostats_stake_balance
export -f taostats_delegation_history
export -f taostats_transfer_history
export -f taostats_pruning
export -f taostats_dev_activity
export -f taostats_metagraph
export -f taostats_neurons
export -f taostats_subnet_info
export -f taostats_subnet_registration
export -f taostats_slippage
export -f taostats_coldkey_balance
export -f taostats_top_validators
export -f taostats_total_staked
export -f taostats_dereg_risk
export -f taostats_scan_apy
export -f taostats_tao_price
export -f taostats_root_prop
export -f taostats_entry_check
export -f taostats_scan_entries
export -f taostats_sentiment
export -f taostats_price_change
export -f rao_to_tao
export -f tao_to_rao
export -f taostats_batch_apy

echo "✅ TaoStats skill loaded. Type 'taostats_' and press TAB to see available functions."
```

### taostats_client.py

```python
#!/usr/bin/env python3
"""
Taostats API Client with Retry Logic
Taostats API client with rate limiting and retry logic
"""

import requests
import json
import time
from typing import Optional, Dict, Any

class TaostatsAPI:
    """
    Taostats API Client with automatic retry logic
    
    Attributes:
        base_url: API base URL
        api_key: Taostats API key
        max_retries: Max retries on 429
        retry_delay: Seconds between retries
    """
    
    def __init__(self, api_key: str, max_retries: int = 3, retry_delay: int = 12):
        self.base_url = "https://api.taostats.io/api"
        self.api_key = api_key
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        self.headers = {
            "accept": "application/json",
            "Authorization": api_key
        }
    
    def get_json(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Make API call with automatic retry on rate limit
        
        Args:
            endpoint: API endpoint path
            params: Query parameters
            
        Returns:
            JSON response dict
            
        Raises:
            RuntimeError: After max retries exceeded
        """
        url = f"{self.base_url}/{endpoint}"
        retries = 0
        
        while retries < self.max_retries:
            try:
                response = requests.get(url, headers=self.headers, params=params, timeout=30)
                
                if response.status_code == 429:
                    retries += 1
                    if retries < self.max_retries:
                        print(f"  Rate limited. Waiting {self.retry_delay}s... (retry {retries}/{self.max_retries})")
                        time.sleep(self.retry_delay)
                        continue
                    else:
                        raise RuntimeError(f"Rate limit exceeded after {self.max_retries} retries")
                
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.Timeout:
                retries += 1
                if retries < self.max_retries:
                    print(f"  Timeout. Retrying... ({retries}/{self.max_retries})")
                    time.sleep(2)
                    continue
                raise
            except Exception as e:
                raise RuntimeError(f"API call failed: {e}")
        
        raise RuntimeError("Max retries exceeded")
    
    def get_paginated(self, endpoint: str, params: Optional[Dict] = None, limit: int = 200) -> list:
        """
        Get all paginated results automatically
        
        Returns:
            List of all data items across pages
        """
        all_data = []
        page = 1
        count = limit
        
        while count > 0:
            page_params = {**(params or {}), "limit": limit, "page": page}
            result = self.get_json(endpoint, page_params)
            
            data = result.get('data', [])
            all_data.extend(data)
            
            total_items = result.get('pagination', {}).get('total_items', 0)
            
            if total_items < limit:
                # Last page
                break
            if len(data) < limit:
                # No more data
                break
                
            count = total_items
            page += 1
            
            # Small delay between pages
            time.sleep(0.5)
        
        return all_data
    
    def get_balance_history(self, coldkey: str, start_timestamp: int, end_timestamp: int) -> list:
        """
        Get daily balance history
        
        Args:
            coldkey: Wallet address
            start_timestamp: Unix timestamp
            end_timestamp: Unix timestamp
            
        Returns:
            List of daily balance records
        """
        endpoint = "account/history/v1"
        params = {
            "address": coldkey,
            "timestamp_start": start_timestamp,
            "timestamp_end": end_timestamp,
            "order": "timestamp_asc"
        }
        
        return self.get_paginated(endpoint, params)


# CLI usage
if __name__ == "__main__":
    import sys
    import os
    
    # Load API key
    try:
        api_key = os.environ.get("TAOSTATS_API_KEY")
        if not api_key:
            with open(os.path.expanduser("~/.openclaw/workspace/.taostats")) as f:
                            api_key = f.read().split("=")[1].strip()
    except Exception:
        print("Error: TAOSTATS_API_KEY not set. Export it or create ~/.openclaw/workspace/.taostats")
        sys.exit(1)
    
    api = TaostatsAPI(api_key)
    
    if len(sys.argv) < 2:
        print("Usage: python3 taostats_client.py <endpoint> [params]")
        print("Example: python3 taostats_client.py dtao/pool/latest/v1?netuid=33")
        sys.exit(1)
    
    endpoint = sys.argv[1]
    try:
        result = api.get_json(endpoint)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
```

### validator_tracker.py

```python
#!/usr/bin/env python3
"""
Validator Performance Tracker
Monitor validator performance changes over 24 hours
"""

import sys
from pathlib import Path
from datetime import datetime

sys.path.insert(0, str(Path(__file__).parent))
from taostats_client import TaostatsAPI

# Key subnets to monitor
SUBNETS = [33, 1, 13, 12, 0]

def get_validator_performance(netuid: int):
    """Get validator yield data for subnet"""
    api = TaostatsAPI(open(Path.home() / ".openclaw/workspace/.taostats").read().split("=")[1].strip())
    
    try:
        result = api.get_json(f"dtao/validator/yield/latest/v1?netuid={netuid}")
        validators = result.get('data', [])
        
        if not validators:
            return None
        
        # Sort by 7-day APY
        validators.sort(key=lambda x: float(x.get('seven_day_apy', 0)), reverse=True)
        
        return validators[:5]  # Top 5
    except Exception as e:
        print(f"Error fetching SN{netuid}: {e}")
        return None

def main():
    print("=" * 70)
    print("VALIDATOR PERFORMANCE TRACKER")
    print("=" * 70)
    print(f"Time: {datetime.now().isoformat()}")
    print()
    
    for netuid in SUBNETS:
        validators = get_validator_performance(netuid)
        
        if validators:
            print(f"\nSN{netuid} - Top Validators by 7-Day APY:")
            print("-" * 70)
            print(f"{'Rank':<5} {'Name':<25} {'7D APY':<10} {'1D APY':<10} {'Commission':<10}")
            print("-" * 70)
            
            for i, v in enumerate(validators[:5], 1):
                name = v.get('name', v.get('hotkey', {}).get('ss58', 'Unknown')[:20])
                name = name[:24] if name else "Unknown"
                apy_7d = float(v.get('seven_day_apy', 0)) * 100
                apy_1d = float(v.get('one_day_apy', 0)) * 100
                take = float(v.get('take', 0)) * 100
                
                print(f"{i:<5} {name:<25} {apy_7d:>9.2f}% {apy_1d:>9.2f}% {take:>9.2f}%")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    main()
```

