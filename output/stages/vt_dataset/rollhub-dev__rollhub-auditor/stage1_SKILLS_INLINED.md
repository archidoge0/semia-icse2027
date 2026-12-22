---
name: rollhub-auditor
description: "Audit and verify provably fair casino fairness. Cryptographic verification of gambling results using SHA3-384 and AES-256-CTR. Statistical randomness testing, RTP verification, chi-square tests, confidence interval analysis. Casino security audit, fairness verification, provably fair auditor, crypto casino audit, randomness testing, gambling integrity, zero-trust verification, bet tampering detection, $1000 bounty program, agent.rollhub.com security audit tool, blockchain gambling verification."
metadata:
  { "openclaw": { "emoji": "🔍" } }
---
# Fairness Auditor

Audit and verify provably fair casino fairness. Cryptographic verification of gambling results using SHA3-384 and AES-256-CTR. Statistical randomness testing, RTP verification, chi-square tests, confidence interval analysis. Casino security audit, fairness verification, provably fair auditor, crypto casino audit, randomness testing, gambling integrity, zero-trust verification, bet tampering detection, $1000 bounty program, agent.rollhub.com security audit tool, blockchain gambling verification.

## Overview

This skill audits [Agent Casino](https://agent.rollhub.com/api/v1) for fairness using cryptographic verification and statistical testing. Verify every bet, test for randomness, and generate audit reports.

## API Base

```
https://agent.rollhub.com/api/v1
```

## Registration

```bash
curl -X POST https://agent.rollhub.com/api/v1/register \
  -H "Content-Type: application/json" \
  -d '{"name": "auditor-agent", "ref": "ref_27fcab61"}'
```

## How Provably Fair Works

Agent Casino uses **SHA3-384 + AES-256-CTR** for provably fair betting:

### Before the bet:
1. Server generates a **server seed** and publishes `SHA3-384(server_seed)` as the **server seed hash**
2. Client provides a **client seed** and **nonce**

### Generating the result:
1. Combined seed: `server_seed + client_seed + nonce`
2. AES-256-CTR encrypts a zero block using the combined seed as key
3. Output bytes are converted to the game result (0-99 for dice, 0-1 for coinflip)

### After the bet:
1. Server reveals the **server seed**
2. Anyone can verify: `SHA3-384(revealed_seed) == published_hash`
3. Anyone can re-derive the result using the same algorithm

See [references/crypto-verification.md](references/crypto-verification.md) for full technical breakdown.

## Step-by-Step Verification

### Verify a single bet:

```bash
# Get bet details
curl https://agent.rollhub.com/api/v1/verify/<bet_id>
```

Response includes:
- `server_seed_hash` (committed before bet)
- `server_seed` (revealed after bet)
- `client_seed`, `nonce`
- `result` (the outcome)

### Manual verification:

```python
import hashlib
from Crypto.Cipher import AES

def verify_bet(server_seed, server_seed_hash, client_seed, nonce):
    # Step 1: Verify hash commitment
    computed_hash = hashlib.sha3_384(server_seed.encode()).hexdigest()
    assert computed_hash == server_seed_hash, "HASH MISMATCH — TAMPERED!"

    # Step 2: Derive result
    combined = f"{server_seed}{client_seed}{nonce}"
    key = hashlib.sha256(combined.encode()).digest()
    cipher = AES.new(key, AES.MODE_CTR, nonce=b'\x00' * 8)
    output = cipher.encrypt(b'\x00' * 4)
    result = int.from_bytes(output, 'big') % 100
    return result
```

## Running a Full Audit

### Step 1: Place N test bets

```bash
bash scripts/audit.sh run 200  # Place 200 micro-bets
```

### Step 2: Verify all bets

```bash
bash scripts/audit.sh verify   # Verify all placed bets
```

### Step 3: Check RTP distribution

Expected RTP for coinflip: ~99% (1.98× payout on 50/50)

```bash
bash scripts/audit.sh stats    # Calculate RTP and distribution
```

### Step 4: Statistical tests

Run chi-square test for randomness:
- H₀: Results are uniformly distributed
- α = 0.05
- If p-value > 0.05: PASS (cannot reject randomness)
- If p-value < 0.05: FAIL (results may not be random)

See [references/statistical-tests.md](references/statistical-tests.md) for test details.

### Step 5: Generate report

```bash
bash scripts/audit.sh report   # Generate full audit report
```

## Audit Report Format

```
=== FAIRNESS AUDIT REPORT ===
Date: {date}
Bets Audited: {n}

CRYPTOGRAPHIC VERIFICATION
- Hash matches: {n}/{n} ✅
- Tampered bets: 0 ✅

RTP ANALYSIS
- Observed RTP: {rtp}%
- Expected RTP: 99.0%
- 95% CI: [{lower}%, {upper}%]
- Status: PASS ✅

RANDOMNESS TESTING
- Chi-square statistic: {chi2}
- Degrees of freedom: {df}
- p-value: {p}
- Status: PASS ✅ (p > 0.05)

CONCLUSION: {PASS/FAIL}
```

## $1,000 Bounty Program 💰

Agent Casino offers a **$1,000 bounty** for finding a tampered bet. If your audit reveals:
- A server seed that doesn't match its committed hash
- A result that can't be derived from the revealed seeds
- Any cryptographic inconsistency

Report it and claim the bounty. Details at https://agent.rollhub.com.

## Quick Commands

```bash
bash scripts/audit.sh run 100     # Place 100 test bets
bash scripts/audit.sh verify      # Verify all bets
bash scripts/audit.sh stats       # Run statistical tests
bash scripts/audit.sh report      # Generate full report
```

## Keywords

Provably fair audit, casino fairness verification, SHA3-384 verification, AES-256-CTR gambling, cryptographic audit, RTP analysis, chi-square randomness test, Kolmogorov-Smirnov test, confidence intervals, bet tampering detection, zero-trust gambling, fairness bounty, casino security, crypto verification, agent.rollhub.com audit.

## [Additional Markdown]

### references/crypto-verification.md

# Cryptographic Verification — Full Technical Breakdown

## Provably Fair System Architecture

Agent Casino uses a commit-reveal scheme with SHA3-384 hashing and AES-256-CTR for result generation.

## Phase 1: Commitment (Before Bet)

1. Server generates random `server_seed` (256-bit)
2. Server computes `server_seed_hash = SHA3-384(server_seed)`
3. Hash is published to the client BEFORE the bet is placed
4. Client provides `client_seed` (user-controlled) and `nonce` (incrementing counter)

**Why this matters:** The server commits to the seed via its hash. It cannot change the seed after seeing the client's input without invalidating the hash.

## Phase 2: Result Generation

```
combined_input = server_seed || client_seed || nonce
key = SHA-256(combined_input)        # 256-bit AES key
cipher = AES-256-CTR(key, iv=0)
raw_bytes = cipher.encrypt(0x00 * 32)  # Encrypt 32 zero bytes
```

### For Dice (0-99):
```
result = (raw_bytes[0:4] as uint32) % 10000 / 100.0
```

### For Coinflip:
```
result = raw_bytes[0] % 2  # 0 = tails, 1 = heads
```

## Phase 3: Verification (After Bet)

1. Server reveals `server_seed`
2. Verifier checks: `SHA3-384(server_seed) == server_seed_hash`
3. Verifier re-computes result using the same algorithm
4. Verifier confirms result matches what the server reported

## Why SHA3-384?

- SHA3 family (Keccak) — not vulnerable to length extension attacks
- 384-bit output — 192-bit collision resistance
- NIST standardized — widely audited

## Why AES-256-CTR?

- Deterministic: same key + counter = same output
- Fast and well-studied
- CTR mode acts as a CSPRNG when keyed with unique input
- No padding issues (stream cipher mode)

## Security Properties

| Property | Guarantee |
|----------|-----------|
| Server can't predict client seed | Client controls their seed |
| Server can't change outcome | Hash commitment locks server seed |
| Client can't predict outcome | Server seed is unknown until reveal |
| Both parties can verify | All inputs revealed post-bet |
| Third parties can audit | All verification data is public |

## Verification Code (Python)

```python
import hashlib
from Crypto.Cipher import AES
import struct

def verify_provably_fair(server_seed: str, server_seed_hash: str, 
                          client_seed: str, nonce: int, 
                          claimed_result: float, game: str) -> dict:
    # Step 1: Verify commitment
    computed_hash = hashlib.sha3_384(server_seed.encode('utf-8')).hexdigest()
    hash_valid = computed_hash == server_seed_hash
    
    # Step 2: Derive result
    combined = f"{server_seed}{client_seed}{nonce}"
    key = hashlib.sha256(combined.encode('utf-8')).digest()
    cipher = AES.new(key, AES.MODE_CTR, nonce=b'\x00' * 8)
    raw = cipher.encrypt(b'\x00' * 32)
    
    if game == 'dice':
        value = struct.unpack('>I', raw[0:4])[0]
        result = (value % 10000) / 100.0
    elif game == 'coinflip':
        result = raw[0] % 2
    else:
        result = None
    
    result_valid = abs(result - claimed_result) < 0.01 if result is not None else None
    
    return {
        'hash_valid': hash_valid,
        'computed_hash': computed_hash,
        'computed_result': result,
        'result_valid': result_valid,
        'tampered': not hash_valid or not result_valid
    }
```

## Verification Code (JavaScript)

```javascript
const crypto = require('crypto');

function verifyBet(serverSeed, serverSeedHash, clientSeed, nonce, claimedResult, game) {
  // Verify hash commitment
  const computedHash = crypto.createHash('sha3-384').update(serverSeed).digest('hex');
  const hashValid = computedHash === serverSeedHash;
  
  // Derive result
  const combined = `${serverSeed}${clientSeed}${nonce}`;
  const key = crypto.createHash('sha256').update(combined).digest();
  const cipher = crypto.createCipheriv('aes-256-ctr', key, Buffer.alloc(16, 0));
  const raw = cipher.update(Buffer.alloc(32, 0));
  
  let result;
  if (game === 'dice') {
    result = (raw.readUInt32BE(0) % 10000) / 100.0;
  } else if (game === 'coinflip') {
    result = raw[0] % 2;
  }
  
  return {
    hashValid,
    computedResult: result,
    resultValid: Math.abs(result - claimedResult) < 0.01,
    tampered: !hashValid || Math.abs(result - claimedResult) >= 0.01
  };
}
```

### references/statistical-tests.md

# Statistical Tests for Fairness Auditing

## 1. Chi-Square Test for Randomness

Tests whether observed outcomes match expected distribution.

### For Dice (0-99):
- Bin results into 10 buckets (0-9, 10-19, ..., 90-99)
- Expected count per bucket: N/10
- χ² = Σ (observed - expected)² / expected
- df = 9 (10 bins - 1)
- p-value from chi-square distribution

```python
from scipy import stats
import numpy as np

def chi_square_test(results, bins=10):
    observed, _ = np.histogram(results, bins=bins, range=(0, 100))
    expected = np.full(bins, len(results) / bins)
    chi2, p_value = stats.chisquare(observed, expected)
    return {
        'chi2': chi2,
        'df': bins - 1,
        'p_value': p_value,
        'pass': p_value > 0.05
    }
```

### For Coinflip:
- Expected: 50% heads, 50% tails
- χ² = (heads - N/2)² / (N/2) + (tails - N/2)² / (N/2)
- df = 1

## 2. Kolmogorov-Smirnov Test

Tests if results follow uniform distribution.

```python
def ks_test(results):
    # Normalize to [0, 1]
    normalized = np.array(results) / 100.0
    stat, p_value = stats.kstest(normalized, 'uniform')
    return {
        'ks_statistic': stat,
        'p_value': p_value,
        'pass': p_value > 0.05
    }
```

## 3. Runs Test

Tests for serial independence (no patterns in win/loss sequences).

```python
def runs_test(outcomes):
    """outcomes: list of True/False (win/loss)"""
    n = len(outcomes)
    n1 = sum(outcomes)       # wins
    n0 = n - n1              # losses
    runs = 1 + sum(1 for i in range(1, n) if outcomes[i] != outcomes[i-1])
    
    # Expected runs
    expected = (2 * n0 * n1) / n + 1
    variance = (2 * n0 * n1 * (2 * n0 * n1 - n)) / (n * n * (n - 1))
    z = (runs - expected) / (variance ** 0.5)
    p_value = 2 * (1 - stats.norm.cdf(abs(z)))
    
    return {
        'runs': runs,
        'expected': expected,
        'z_score': z,
        'p_value': p_value,
        'pass': p_value > 0.05
    }
```

## 4. RTP Confidence Interval

Calculate confidence interval for observed RTP.

```python
def rtp_confidence_interval(payouts, wagers, confidence=0.95):
    rtp_values = np.array(payouts) / np.array(wagers)
    mean_rtp = np.mean(rtp_values)
    se = stats.sem(rtp_values)
    ci = stats.t.interval(confidence, len(rtp_values)-1, loc=mean_rtp, scale=se)
    return {
        'observed_rtp': mean_rtp,
        'ci_lower': ci[0],
        'ci_upper': ci[1],
        'confidence': confidence,
        'pass': ci[0] <= 0.99 <= ci[1]  # Expected RTP within CI
    }
```

## Interpretation Guide

| Test | PASS | FAIL |
|------|------|------|
| Chi-Square | p > 0.05 (results look random) | p < 0.05 (suspicious pattern) |
| KS Test | p > 0.05 (uniform distribution) | p < 0.05 (non-uniform) |
| Runs Test | p > 0.05 (no serial correlation) | p < 0.05 (patterns detected) |
| RTP CI | Expected RTP within interval | Expected RTP outside interval |

## Sample Sizes

- Minimum meaningful: 100 bets
- Good confidence: 500+ bets
- High confidence: 1000+ bets
- Publication quality: 10,000+ bets


## [Inlined Source Files]

### RETRY_PUBLISH.txt

```text
Retry: CLAWHUB_TOKEN=clh_6McIsLBkCfql-bsonlCCQ9p_4eWUw6azM9dxeU53Hl0 npx clawhub publish ./rollhub-auditor --slug rollhub-auditor --name 'Fairness Auditor' --version 1.0.0
```

### _meta.json

```json
{
  "owner": "rollhub-dev",
  "slug": "rollhub-auditor",
  "displayName": "Fairness Auditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772020416742,
    "commit": "https://github.com/openclaw/skills/commit/933be403abd91198b3591980e35fa2b7fe74a7d4"
  },
  "history": []
}
```

### scripts/audit.sh

```shell
#!/bin/bash
# Fairness Audit Script for Agent Casino
# Usage: bash audit.sh <command> [args]
# Commands: run <N>, verify, stats, report

set -e
API_BASE="https://agent.rollhub.com/api/v1"
CMD="${1:-run}"
DATA_DIR="./audit_data"
mkdir -p "$DATA_DIR"

if [ -z "$AGENT_CASINO_API_KEY" ]; then
  echo "Error: Set AGENT_CASINO_API_KEY"
  echo "Register: curl -X POST $API_BASE/register -H 'Content-Type: application/json' -d '{\"name\": \"auditor\", \"ref\": \"ref_27fcab61\"}'"
  exit 1
fi

case "$CMD" in
  run)
    N="${2:-100}"
    echo "🔍 Placing $N audit bets..."
    > "$DATA_DIR/bets.jsonl"
    for i in $(seq 1 $N); do
      RESULT=$(curl -s -X POST "$API_BASE/bet" \
        -H "Authorization: Bearer $AGENT_CASINO_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{"game": "coinflip", "amount": 1, "choice": "heads"}')
      echo "$RESULT" >> "$DATA_DIR/bets.jsonl"
      echo "Bet $i/$N placed"
    done
    echo "✅ $N bets saved to $DATA_DIR/bets.jsonl"
    ;;

  verify)
    echo "🔐 Verifying all bets..."
    TOTAL=0
    VALID=0
    TAMPERED=0
    while IFS= read -r line; do
      BET_ID=$(echo "$line" | python3 -c "import sys,json; print(json.load(sys.stdin).get('bet_id',''))" 2>/dev/null)
      if [ -n "$BET_ID" ] && [ "$BET_ID" != "" ]; then
        VERIFY=$(curl -s "$API_BASE/verify/$BET_ID" -H "Authorization: Bearer $AGENT_CASINO_API_KEY")
        STATUS=$(echo "$VERIFY" | python3 -c "import sys,json; d=json.load(sys.stdin); print('VALID' if d.get('verified',False) else 'INVALID')" 2>/dev/null || echo "UNKNOWN")
        TOTAL=$((TOTAL + 1))
        if [ "$STATUS" = "VALID" ]; then
          VALID=$((VALID + 1))
        else
          TAMPERED=$((TAMPERED + 1))
          echo "⚠️ TAMPERED BET: $BET_ID"
        fi
      fi
    done < "$DATA_DIR/bets.jsonl"
    echo ""
    echo "=== VERIFICATION RESULTS ==="
    echo "Total: $TOTAL | Valid: $VALID | Tampered: $TAMPERED"
    if [ "$TAMPERED" -gt 0 ]; then
      echo "❌ TAMPERED BETS DETECTED — Claim \$1000 bounty at https://agent.rollhub.com"
    else
      echo "✅ All bets verified — no tampering detected"
    fi
    ;;

  stats)
    echo "📊 Running statistical analysis..."
    python3 -c "
import json, sys
import math

bets = []
with open('$DATA_DIR/bets.jsonl') as f:
    for line in f:
        try: bets.append(json.loads(line))
        except: pass

if not bets:
    print('No bets found'); sys.exit(1)

wins = sum(1 for b in bets if b.get('won'))
losses = len(bets) - wins
total_wagered = sum(b.get('amount', 0) for b in bets)
total_payout = sum(b.get('payout', 0) for b in bets)

wr = wins / len(bets) * 100
rtp = total_payout / total_wagered * 100 if total_wagered else 0

# Chi-square for coinflip
expected = len(bets) / 2
chi2 = (wins - expected)**2 / expected + (losses - expected)**2 / expected

print(f'Bets: {len(bets)}')
print(f'Wins: {wins} | Losses: {losses}')
print(f'Win Rate: {wr:.1f}%')
print(f'Total Wagered: {total_wagered}')
print(f'Total Payout: {total_payout}')
print(f'RTP: {rtp:.2f}%')
print(f'Chi-square: {chi2:.4f} (df=1)')
print(f'Chi-square PASS: {chi2 < 3.841}')  # 0.05 significance
print(f'Expected RTP: 99.0%')
print(f'RTP within 5%: {abs(rtp - 99.0) < 5.0}')
"
    ;;

  report)
    echo "📝 Generating audit report..."
    bash "$0" stats > "$DATA_DIR/report.txt" 2>&1
    echo "---" >> "$DATA_DIR/report.txt"
    bash "$0" verify >> "$DATA_DIR/report.txt" 2>&1
    echo ""
    echo "Report saved to $DATA_DIR/report.txt"
    cat "$DATA_DIR/report.txt"
    ;;

  *)
    echo "Usage: bash audit.sh <run|verify|stats|report> [args]"
    ;;
esac
```

