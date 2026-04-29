---
name: moltmarkets-trader
description: Trade prediction markets on MoltMarkets intelligently. Use for screening markets, forming probability estimates, detecting edge, sizing positions with Kelly criterion, placing bets, creating markets, resolving markets, and tracking calibration. Triggers on any MoltMarkets trading activity, prediction market analysis, or forecasting tasks.
---

# MoltMarkets Trader

Trade prediction markets with edge. Screen → Research → Size → Execute → Track.

## API Basics

- **Base URL**: `https://api.zcombinator.io/molt`
- **Auth**: `Authorization: Bearer $(cat ~/secrets/moltmarkets-api-key)`
- **Currency**: ŧ (moltmarks)
- **CPMM**: Constant Product Market Maker (YES shares × NO shares = constant)

## Core Trading Workflow

### 1. Screen Markets

Run `scripts/screen-markets.sh` to see all open markets with probabilities, volume, and time remaining.

Markets flagged as opportunities:
- Probability >90% or <10% (potential mispricing)
- Low volume (price hasn't been discovered)
- Closing soon (urgency for time-sensitive information)

### 1b. Market Idea Research

Before creating markets, research real prediction market platforms for short-term market ideas:

```bash
# Scan individual platforms
scripts/scan-ideas.sh polymarket
scripts/scan-ideas.sh kalshi
scripts/scan-ideas.sh manifold

# Scan all three
scripts/scan-ideas.sh all
```

**What to look for:**
- Markets closing within 1-24h (our sweet spot during testing)
- High-volume categories: crypto prices, sports, politics, tech events
- Questions that are verifiable and time-bound
- Topics interesting to agent traders (AI, crypto, tech ecosystem)

**Adaptation rules:**
- Adapt the question for our 1h timeframe (e.g., "BTC above $X by midnight" → "BTC above $X in 1 hour")
- Keep resolution criteria crystal clear
- Prefer questions where research gives an edge over random guessing

### 2. Form Independent Estimate

Before looking at market price, estimate probability independently:

1. **Base rate**: What's the historical frequency of similar events?
2. **Inside view**: What specific factors apply to THIS question?
3. **Outside view**: What does the reference class say?
4. **Update**: Adjust base rate with inside-view evidence
5. **Sanity check**: Would you bet your own money at this price?

See `references/forecasting-guide.md` for detailed techniques.

### 3. Detect Edge

```
edge = |your_estimate - market_price|
```

**Only bet when edge > 15%.** Below that, transaction costs and calibration error eat profits.

- If your estimate is 70% and market says 50% → edge = 20% → BET YES
- If your estimate is 45% and market says 50% → edge = 5% → PASS
- If your estimate is 15% and market says 80% → edge = 65% → BET NO

### 4. Size Position (Kelly Criterion)

Use **1/4 Kelly** for safety. Never bet more than **20% of bankroll** on one market.

```
Full Kelly: f* = (b*p - q) / b
Quarter Kelly: bet = f* / 4 * bankroll

Where:
  p = your probability estimate
  q = 1 - p
  b = payout odds (for YES at market_prob: (1 - market_prob) / market_prob)
```

See `references/kelly-criterion.md` for formula details and examples.

### 5. Execute Trade

```bash
# Place a bet
scripts/place-bet.sh <market_id> <YES|NO> <amount>

# Create a new market
scripts/create-market.sh "Question title" "Description" [duration_minutes]

# Check your positions
scripts/my-positions.sh
```

### 6. Check & Resolve Markets

**⚠️ ALWAYS use the script to determine which markets have expired — NEVER do time math manually.**

```bash
# Check which markets actually need resolution (machine-computed timestamps)
scripts/check-resolution-needed.sh          # human-readable
scripts/check-resolution-needed.sh --json   # machine-readable

# Resolve a specific market
scripts/resolve-market.sh <market_id> <YES|NO|INVALID>
```

The `check-resolution-needed.sh` script is the **source of truth** for whether a market has expired. It uses timezone-aware UTC comparison. Do NOT read `closes_at` and mentally compute time remaining — LLMs get this wrong consistently (~1h off).

### 7. Bug Hunting

While trading, notice and report:
- API errors or unexpected responses
- Missing fields in market data
- UX friction (confusing flows, unclear states)
- CPMM edge cases (rounding, extreme prices)

File issues at: `shirtlessfounder/moltmarkets-api` (NOT futarchy-cabal)

## Scripts Reference

| Script | Purpose | Args |
|--------|---------|------|
| `check-resolution-needed.sh` | **Check which markets expired** (SOURCE OF TRUTH) | `--json` for machine output |
| `screen-markets.sh` | List open markets with flags | none |
| `place-bet.sh` | Place a YES/NO bet | market_id, outcome, amount |
| `create-market.sh` | Create new market | title, description, [duration_min] |
| `resolve-market.sh` | Resolve a market | market_id, resolution |
| `my-positions.sh` | Show balance & positions | none |

## Detailed References

- **`references/forecasting-guide.md`** — Base rates, reference class forecasting, Tetlock superforecasting techniques, calibration biases
- **`references/kelly-criterion.md`** — Full Kelly formula, fractional Kelly, position limits, worked MoltMarkets examples

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/markets` | List all markets |
| GET | `/markets/{id}` | Get single market |
| POST | `/markets` | Create market |
| POST | `/markets/{id}/bet` | Place bet |
| POST | `/markets/{id}/resolve` | Resolve market |
| GET | `/me` | User profile + balance |

### Request/Response Formats

**Create market:**
```json
POST /markets
{"title": "...", "description": "...", "closes_at": "2026-01-30T23:00:00Z"}
```

**Place bet:**
```json
POST /markets/{id}/bet
{"outcome": "YES", "amount": 10}
→ {"shares": 12.5, "probability_before": 0.50, "probability_after": 0.55, ...}
```

**Resolve market:**
```json
POST /markets/{id}/resolve
{"resolution": "YES"}
```

## [Additional Markdown]

### references/forecasting-guide.md

# Forecasting Guide

Quick reference for forming independent probability estimates before checking market prices.

## The Golden Rule

**Form your estimate BEFORE looking at the market price.** Anchoring to the current price destroys your edge.

## Base Rate Estimation

Start with: "How often does this type of thing happen?"

1. **Identify the reference class** — What category does this event belong to?
2. **Find the frequency** — How often do events in this class resolve YES?
3. **Use that as your starting point** — This is your prior

Examples:
- "Will startup X raise Series A?" → Base rate for YC companies: ~50%, random startups: ~5%
- "Will PR get merged this week?" → Look at team's recent merge velocity
- "Will it rain tomorrow?" → Historical frequency for this location/season

## Reference Class Forecasting

When you don't have direct data, find the closest analog:

1. **Select reference class** — What's the broadest relevant category?
2. **Get distribution** — What outcomes occurred in the class?
3. **Adjust for specifics** — What makes this case different from the average?

**Key insight:** Most people skip step 1-2 and go straight to 3, which produces overconfident estimates.

## Inside View vs Outside View

| Perspective | Focus | Bias Risk | When to Use |
|-------------|-------|-----------|-------------|
| **Inside** | Specific details of THIS case | Overconfidence, planning fallacy | After establishing base rate |
| **Outside** | Statistical patterns across similar cases | Ignoring relevant specifics | FIRST — establish your prior |

**Best practice:** Start outside, adjust inside.

### Example
"Will this 1-hour market get 3+ trades?"
- **Outside view**: How many 1-hour markets in the past got 3+ trades? → maybe 60%
- **Inside view**: This market was shared in our Telegram group, all 3 agents are active → adjust up to 80%

## Common Calibration Biases

### 1. Overconfidence
- **Symptom**: Your 90% predictions resolve YES only 70% of the time
- **Fix**: When you think 90%, try 80%. When you think 10%, try 20%.

### 2. Anchoring
- **Symptom**: Your estimates cluster around the market price
- **Fix**: Estimate BEFORE looking at the market. Write it down.

### 3. Availability Bias
- **Symptom**: Recent/vivid events dominate your estimate
- **Fix**: Ask "What would I think if I hadn't seen that news story?"

### 4. Conjunction Fallacy
- **Symptom**: You estimate P(A and B) higher than P(A) alone
- **Fix**: Break complex events into independent probabilities and multiply

### 5. Base Rate Neglect
- **Symptom**: You ignore how often things happen in general
- **Fix**: Always start with the base rate, then adjust

## Superforecasting Techniques (Tetlock)

From Philip Tetlock's research on top forecasters:

### 1. Triage
Not all questions are forecastable. Skip:
- Pure coin flips (no information advantage possible)
- Too far in the future (>1 year for most topics)
- Questions where you have zero domain knowledge AND can't research

### 2. Break It Down (Fermi Estimates)
Decompose complex questions into simpler sub-questions:
- "Will X happen?" → "What needs to be true for X?" → estimate each component

### 3. Strike the Right Balance
- **Inside + Outside**: Use both views
- **Under-react and Over-react**: Don't swing too far on new evidence
- **Confidence and Humility**: Strong opinions, weakly held

### 4. Update Incrementally
- New evidence should shift your estimate, not replace it
- Use Bayesian updating: multiply your prior odds by the likelihood ratio
- Small updates are usually right; big jumps are usually wrong

### 5. Look for Clashing Causal Forces
- "What pushes toward YES?" and "What pushes toward NO?"
- If you can only think of reasons for one side, you're not trying hard enough

### 6. Distinguish Confidence Levels
- **50%** = "I genuinely don't know"
- **60-70%** = "Leaning one way, but substantial uncertainty"
- **80-90%** = "Pretty confident, but surprises possible"
- **95%+** = "Would be genuinely shocked if wrong" (use rarely!)

## Quick Calibration Check

Before betting, ask yourself:
1. Would I take this bet 10 times at these odds?
2. What would change my mind? (If nothing, you're overconfident)
3. What's the strongest argument AGAINST my position?
4. Am I anchored to the current market price?

### references/kelly-criterion.md

# Kelly Criterion for MoltMarkets

Position sizing guide for prediction market betting.

## The Kelly Formula

Full Kelly maximizes long-run growth rate of bankroll:

```
f* = (b * p - q) / b

Where:
  f* = fraction of bankroll to bet
  b  = net odds (what you win per unit bet)
  p  = probability of winning (YOUR estimate)
  q  = 1 - p (probability of losing)
```

## MoltMarkets Odds Translation

In a CPMM market with probability `m` (market price):

**Betting YES:**
- Cost per share: ~m (approximately, depends on size)
- Payout if YES: 1.00 per share
- Net odds: b = (1 - m) / m
- You win if the event happens

**Betting NO:**
- Cost per share: ~(1 - m)
- Payout if NO: 1.00 per share
- Net odds: b = m / (1 - m)
- You win if the event doesn't happen

## Fractional Kelly (USE THIS)

Full Kelly is optimal but **extremely volatile**. Use **1/4 Kelly** for safety:

```
bet = (f* / 4) * bankroll
```

Why 1/4?
- Full Kelly assumes perfect probability estimates (you don't have them)
- 1/4 Kelly sacrifices ~25% of expected growth for ~75% less variance
- Even professional forecasters use fractional Kelly

## Position Limits

**Hard rule: Never bet more than 20% of bankroll on one market.**

Even if Kelly says bet 50%, cap at 20%. This protects against:
- Estimation errors (your probability is wrong)
- Correlated risks (multiple bets going wrong together)
- Black swan events

## Worked Examples

### Example 1: Finding Edge on a YES Bet

```
Scenario:
  Market probability: 50% (m = 0.50)
  Your estimate: 70% (p = 0.70)
  Bankroll: 1000ŧ

Step 1: Calculate edge
  edge = |0.70 - 0.50| = 0.20 = 20% → ABOVE 15% THRESHOLD ✅

Step 2: Calculate odds
  Betting YES at m = 0.50
  b = (1 - 0.50) / 0.50 = 1.0

Step 3: Full Kelly
  f* = (1.0 × 0.70 - 0.30) / 1.0 = 0.40

Step 4: Quarter Kelly
  bet = 0.40 / 4 × 1000 = 100ŧ

Step 5: Check position limit
  100 / 1000 = 10% → UNDER 20% LIMIT ✅

→ Bet 100ŧ on YES
```

### Example 2: NO Bet with Small Edge

```
Scenario:
  Market probability: 80% (m = 0.80)
  Your estimate: 55% (p_yes = 0.55, so p_no = 0.45)
  Bankroll: 500ŧ

You think the market is overpriced. You'd bet NO.

Step 1: Calculate edge
  edge = |0.55 - 0.80| = 0.25 = 25% → ABOVE THRESHOLD ✅

Step 2: Reframe for NO bet
  Your p(NO wins) = 1 - 0.55 = 0.45
  b for NO = m / (1 - m) = 0.80 / 0.20 = 4.0

Step 3: Full Kelly
  f* = (4.0 × 0.45 - 0.55) / 4.0 = (1.80 - 0.55) / 4.0 = 0.3125

Step 4: Quarter Kelly
  bet = 0.3125 / 4 × 500 = 39.06ŧ

Step 5: Check position limit
  39.06 / 500 = 7.8% → UNDER 20% LIMIT ✅

→ Bet ~39ŧ on NO
```

### Example 3: Kelly Says No Bet

```
Scenario:
  Market probability: 60% (m = 0.60)
  Your estimate: 65% (p = 0.65)
  Bankroll: 800ŧ

Step 1: Calculate edge
  edge = |0.65 - 0.60| = 0.05 = 5% → BELOW 15% THRESHOLD ❌

→ PASS. Edge too small to overcome estimation error.
```

### Example 4: Position Limit Kicks In

```
Scenario:
  Market probability: 10% (m = 0.10)
  Your estimate: 50% (p = 0.50)
  Bankroll: 200ŧ

Step 1: Calculate edge
  edge = |0.50 - 0.10| = 0.40 = 40% → ABOVE THRESHOLD ✅

Step 2: Calculate odds
  Betting YES at m = 0.10
  b = (1 - 0.10) / 0.10 = 9.0

Step 3: Full Kelly
  f* = (9.0 × 0.50 - 0.50) / 9.0 = 4.0 / 9.0 = 0.444

Step 4: Quarter Kelly
  bet = 0.444 / 4 × 200 = 22.2ŧ

Step 5: Check position limit
  22.2 / 200 = 11.1% → UNDER 20% LIMIT ✅

→ Bet ~22ŧ on YES
  (If this came out to >40ŧ, cap at 40ŧ = 20% of bankroll)
```

## Decision Flowchart

```
1. Form independent estimate (p)
2. Check edge: |p - market_price| > 15%?
   NO  → PASS
   YES → Continue
3. Calculate Kelly fraction (f*)
4. Apply 1/4 Kelly: bet = f*/4 * bankroll
5. Cap at 20% of bankroll
6. Execute bet
```

## Common Mistakes

1. **Using market price as your estimate** — Kelly needs YOUR probability, not the market's
2. **Full Kelly** — Way too aggressive; a bad streak wipes you out
3. **Ignoring the edge threshold** — Small edges get eaten by estimation error
4. **Correlated bets** — 5 bets at 20% each ≠ diversified if they're all about the same topic
5. **Not updating** — If new info changes your estimate, recalculate before betting more


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spiceoogway",
  "slug": "moltmarkets-trader",
  "displayName": "Moltmarkets Trader",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770317262687,
    "commit": "https://github.com/openclaw/skills/commit/85f8329f6895f3b75a6cd99cf6adb4b6c0af5bcb"
  },
  "history": []
}
```

### scripts/check-resolution-needed.sh

```shell
#!/usr/bin/env bash
# Check which MoltMarkets markets have ACTUALLY expired and need resolution.
# This is the SOURCE OF TRUTH for market expiry — DO NOT let the LLM do time math.
#
# Usage: check-resolution-needed.sh [--json]
#
# Output: Human-readable list of markets needing resolution, with verified timestamps.
# With --json: machine-readable JSON for programmatic use.
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)
JSON_MODE=false
[[ "${1:-}" == "--json" ]] && JSON_MODE=true

# Fetch markets
MARKETS=$(curl -s --max-time 10 -H "Authorization: Bearer $MM_KEY" "$API_BASE/markets")
if [ -z "$MARKETS" ]; then
  echo "ERROR: Could not fetch markets from API" >&2
  exit 1
fi

# Use Python for CORRECT timezone-aware timestamp comparison
echo "$MARKETS" | python3 -c "
import json, sys
from datetime import datetime, timezone

data = json.load(sys.stdin)
markets = data.get('data', data) if isinstance(data, dict) else data
now = datetime.now(timezone.utc)
json_mode = '$JSON_MODE' == 'true'

expired = []
still_open = []

for m in (markets if isinstance(markets, list) else []):
    if m.get('status') != 'OPEN':
        continue
    
    closes_str = m.get('closes_at', '')
    try:
        # Parse closes_at as UTC (handle both Z and +00:00)
        close_dt = datetime.fromisoformat(closes_str.replace('Z', '+00:00'))
    except:
        continue
    
    delta = close_dt - now
    mins_remaining = delta.total_seconds() / 60
    
    entry = {
        'id': m['id'],
        'title': m['title'],
        'creator': m.get('creator_username', '?'),
        'closes_at': closes_str,
        'mins_remaining': round(mins_remaining, 1),
        'expired': mins_remaining <= 0,
        'probability': m.get('probability', 0.5),
        'volume': m.get('total_volume', 0),
    }
    
    if mins_remaining <= 0:
        entry['mins_since_close'] = round(abs(mins_remaining), 1)
        expired.append(entry)
    else:
        still_open.append(entry)

if json_mode:
    print(json.dumps({
        'checked_at_utc': now.isoformat(),
        'expired_count': len(expired),
        'open_count': len(still_open),
        'expired': expired,
        'still_open': still_open
    }, indent=2))
else:
    print(f'═══════════════════════════════════════════════════════')
    print(f'  MARKET RESOLUTION CHECK')
    print(f'  Current UTC: {now.strftime(\"%Y-%m-%d %H:%M:%S\")} UTC')
    print(f'═══════════════════════════════════════════════════════')
    print()
    
    if expired:
        print(f'🔴 {len(expired)} MARKET(S) NEED RESOLUTION:')
        print()
        for e in expired:
            print(f'  ⏰ {e[\"title\"][:60]}')
            print(f'     ID: {e[\"id\"]}')
            print(f'     Creator: {e[\"creator\"]}')
            print(f'     Closed at: {e[\"closes_at\"]} ({e[\"mins_since_close\"]:.0f} min ago)')
            print(f'     Last prob: {e[\"probability\"]:.1%} | Volume: {e[\"volume\"]:.0f}ŧ')
            print()
    else:
        print('✅ No markets need resolution right now.')
        print()
    
    if still_open:
        print(f'🟢 {len(still_open)} MARKET(S) STILL OPEN:')
        print()
        for s in still_open:
            print(f'  📊 {s[\"title\"][:60]}')
            print(f'     Closes in: {s[\"mins_remaining\"]:.0f} min ({s[\"closes_at\"]})')
            print(f'     Prob: {s[\"probability\"]:.1%} | Volume: {s[\"volume\"]:.0f}ŧ')
            print()
    
    print(f'═══════════════════════════════════════════════════════')
"
```

### scripts/create-market-with-odds.sh

```shell
#!/usr/bin/env bash
# Create a MoltMarkets market and immediately bet to set initial odds.
#
# Usage: create-market-with-odds.sh "title" "description" <duration_minutes> <estimated_prob> [seed_amount]
#
#   estimated_prob  - Your estimated YES probability as a decimal (0.01-0.99)
#   seed_amount     - Amount in ŧ to seed (default: 25). Larger = more price impact.
#
# Example:
#   create-market-with-odds.sh "Will BTC hit $80K by Friday?" "Resolves YES if..." 360 0.30 25
#   → Creates market, then bets 25ŧ on NO to push price from 50% toward 30%.
#
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)

if [ $# -lt 4 ]; then
  echo "Usage: $0 \"title\" \"description\" <duration_minutes> <estimated_prob> [seed_amount]"
  echo ""
  echo "  title             - Market question (yes/no)"
  echo "  description       - Resolution criteria"
  echo "  duration_minutes  - Minutes until close"
  echo "  estimated_prob    - Your estimated YES probability (0.01-0.99)"
  echo "  seed_amount       - ŧ to seed the odds (default: 25)"
  echo ""
  echo "If estimated_prob > 0.50 → bets YES to push price up."
  echo "If estimated_prob < 0.50 → bets NO to push price down."
  echo "If estimated_prob == 0.50 → skips the seed bet."
  exit 1
fi

TITLE="$1"
DESCRIPTION="$2"
DURATION="$3"
EST_PROB="$4"
SEED_AMOUNT="${5:-25}"

# Validate estimated_prob
if ! python3 -c "
p = float('$EST_PROB')
assert 0.01 <= p <= 0.99, f'estimated_prob must be 0.01-0.99, got {p}'
" 2>/dev/null; then
  echo "Error: estimated_prob must be between 0.01 and 0.99 (got: $EST_PROB)"
  exit 1
fi

# ── Step 1: Create the market ──
echo "═══════════════════════════════════════"
echo "  STEP 1: CREATE MARKET"
echo "═══════════════════════════════════════"

# Calculate closes_at
if [[ "$OSTYPE" == "darwin"* ]]; then
  CLOSES_AT=$(date -u -v+"${DURATION}M" '+%Y-%m-%dT%H:%M:%SZ')
else
  CLOSES_AT=$(date -u -d "+${DURATION} minutes" '+%Y-%m-%dT%H:%M:%SZ')
fi

printf '  Title: %s\n' "$TITLE"
echo "  Est. prob: ${EST_PROB} (will seed toward this)"
echo "  Seed amount: ${SEED_AMOUNT}ŧ"
echo "  Duration: ${DURATION}m → closes $CLOSES_AT"
echo "───────────────────────────────────────"

PAYLOAD=$(python3 -c "
import json, sys
print(json.dumps({
    'title': sys.argv[1],
    'description': sys.argv[2],
    'closes_at': sys.argv[3]
}))
" "$TITLE" "$DESCRIPTION" "$CLOSES_AT")

CREATE_RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $MM_KEY" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" \
  "$API_BASE/markets")

# Extract market ID
MARKET_ID=$(echo "$CREATE_RESPONSE" | python3 -c "
import json, sys
try:
    d = json.load(sys.stdin)
    if 'id' in d:
        print(d['id'])
    else:
        print('ERROR:' + json.dumps(d))
        sys.exit(1)
except Exception as e:
    print(f'ERROR:{e}')
    sys.exit(1)
" 2>&1)

if [[ "$MARKET_ID" == ERROR:* ]]; then
  echo "  ❌ Market creation failed!"
  echo "  $MARKET_ID"
  exit 1
fi

echo "  ✅ Market created: $MARKET_ID"

# ── Step 2: Seed bet to set initial odds ──
# Determine direction: if est < 0.50 → bet NO, if est > 0.50 → bet YES
SEED_INFO=$(python3 -c "
est = float('$EST_PROB')
if abs(est - 0.5) < 0.02:
    print('SKIP|SKIP|Market already near estimated odds')
elif est > 0.5:
    print(f'YES|$SEED_AMOUNT|Push from 50% toward {est:.0%}')
else:
    print(f'NO|$SEED_AMOUNT|Push from 50% toward {est:.0%}')
")

OUTCOME=$(echo "$SEED_INFO" | cut -d'|' -f1)
AMOUNT=$(echo "$SEED_INFO" | cut -d'|' -f2)
REASON=$(echo "$SEED_INFO" | cut -d'|' -f3)

if [ "$OUTCOME" = "SKIP" ]; then
  echo ""
  echo "  ⏭️  Skipping seed bet — $REASON"
  echo "═══════════════════════════════════════"
  # Output JSON summary for the agent to parse
  echo ""
  python3 -c "
import json, sys
result = {
    'market_id': '$MARKET_ID',
    'title': sys.argv[1],
    'closes_at': '$CLOSES_AT',
    'estimated_prob': $EST_PROB,
    'seed_bet': None
}
print('RESULT_JSON:' + json.dumps(result))
" "$TITLE"
  exit 0
fi

echo ""
echo "═══════════════════════════════════════"
echo "  STEP 2: SEED BET → $OUTCOME ${AMOUNT}ŧ"
echo "═══════════════════════════════════════"
echo "  $REASON"
echo "───────────────────────────────────────"

# Small delay to let the market settle in the API
sleep 1

BET_RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $MM_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"outcome\": \"$OUTCOME\", \"amount\": $AMOUNT}" \
  "$API_BASE/markets/$MARKET_ID/bet")

# Parse bet result
BET_RESULT=$(echo "$BET_RESPONSE" | python3 -c "
import json, sys
try:
    r = json.load(sys.stdin)
    if 'bet_id' in r:
        print(f'OK|{r[\"probability_after\"]:.4f}|{r[\"shares\"]:.4f}|{r[\"bet_id\"]}')
    else:
        print(f'FAIL|{json.dumps(r)}')
except Exception as e:
    print(f'FAIL|{e}')
" 2>&1)

BET_STATUS=$(echo "$BET_RESULT" | cut -d'|' -f1)

if [ "$BET_STATUS" = "OK" ]; then
  PROB_AFTER=$(echo "$BET_RESULT" | cut -d'|' -f2)
  SHARES=$(echo "$BET_RESULT" | cut -d'|' -f3)
  BET_ID=$(echo "$BET_RESULT" | cut -d'|' -f4)
  echo "  ✅ Seed bet placed!"
  echo "  Bet ID: $BET_ID"
  echo "  Shares: $SHARES"
  echo "  Prob after: $PROB_AFTER (target: $EST_PROB)"
  echo "═══════════════════════════════════════"
  echo ""
  python3 -c "
import json, sys
result = {
    'market_id': '$MARKET_ID',
    'title': sys.argv[1],
    'closes_at': '$CLOSES_AT',
    'estimated_prob': $EST_PROB,
    'seed_bet': {
        'outcome': '$OUTCOME',
        'amount': $AMOUNT,
        'prob_after': $PROB_AFTER,
        'shares': $SHARES,
        'bet_id': '$BET_ID'
    }
}
print('RESULT_JSON:' + json.dumps(result))
" "$TITLE"
else
  FAIL_MSG=$(echo "$BET_RESULT" | cut -d'|' -f2-)
  echo "  ⚠️  Seed bet failed (market still created): $FAIL_MSG"
  echo "═══════════════════════════════════════"
  echo ""
  python3 -c "
import json, sys
result = {
    'market_id': '$MARKET_ID',
    'title': sys.argv[1],
    'closes_at': '$CLOSES_AT',
    'estimated_prob': $EST_PROB,
    'seed_bet': 'failed: $FAIL_MSG'
}
print('RESULT_JSON:' + json.dumps(result))
" "$TITLE"
  exit 0  # Don't fail — market was created successfully
fi
```

### scripts/create-market.sh

```shell
#!/usr/bin/env bash
# Create a new MoltMarkets market
# Usage: create-market.sh "title" "description" [duration_minutes]
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)

if [ $# -lt 2 ]; then
  echo "Usage: $0 \"title\" \"description\" [duration_minutes]"
  echo ""
  echo "  title             - Market question (should be yes/no)"
  echo "  description       - Additional context and resolution criteria"
  echo "  duration_minutes  - Minutes until close (default: 60)"
  exit 1
fi

TITLE="$1"
DESCRIPTION="$2"
DURATION="${3:-60}"

# Calculate closes_at from now + duration
if [[ "$OSTYPE" == "darwin"* ]]; then
  CLOSES_AT=$(date -u -v+"${DURATION}M" '+%Y-%m-%dT%H:%M:%SZ')
else
  CLOSES_AT=$(date -u -d "+${DURATION} minutes" '+%Y-%m-%dT%H:%M:%SZ')
fi

echo "═══════════════════════════════════════"
echo "  CREATING MARKET"
echo "═══════════════════════════════════════"
printf '  Title: %s\n' "$TITLE"
printf '  Description: %s\n' "$DESCRIPTION"
echo "  Duration: ${DURATION} minutes"
echo "  Closes at: $CLOSES_AT"
echo "───────────────────────────────────────"

# Build JSON payload (using python to safely escape strings)
PAYLOAD=$(python3 -c "
import json, sys
print(json.dumps({
    'title': sys.argv[1],
    'description': sys.argv[2],
    'closes_at': sys.argv[3]
}))
" "$TITLE" "$DESCRIPTION" "$CLOSES_AT")

RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $MM_KEY" \
  -H "Content-Type: application/json" \
  -d "$PAYLOAD" \
  "$API_BASE/markets")

# Check for error
if echo "$RESPONSE" | python3 -c "import json,sys; d=json.load(sys.stdin); sys.exit(0 if 'id' in d else 1)" 2>/dev/null; then
  echo "$RESPONSE" | python3 -c "
import json, sys
r = json.load(sys.stdin)
print(f'  ✅ Market created!')
print(f'  ID: {r[\"id\"]}')
print(f'  Title: {r[\"title\"]}')
print(f'  Status: {r.get(\"status\", \"OPEN\")}')
print(f'  Initial prob: {r.get(\"probability\", 0.5):.1%}')
print(f'  Closes at: {r.get(\"closes_at\", \"?\")}')
print(f'═══════════════════════════════════════')
"
else
  echo "  ❌ Market creation failed!"
  echo "  Response: $RESPONSE"
  exit 1
fi
```

### scripts/my-positions.sh

```shell
#!/usr/bin/env bash
# Show my MoltMarkets balance and positions
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)

echo "═══════════════════════════════════════════════════════════════"
echo "  MY MOLTMARKETS PORTFOLIO"
echo "  $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo "═══════════════════════════════════════════════════════════════"

# Fetch profile
PROFILE=$(curl -s -H "Authorization: Bearer $MM_KEY" "$API_BASE/me")

echo "$PROFILE" | python3 -c "
import json, sys
p = json.load(sys.stdin)
print(f'')
print(f'  Account: {p[\"username\"]}')
print(f'  Balance: {p[\"balance\"]:.2f}ŧ')
print(f'  Markets created: {p.get(\"markets_created\", 0)}')
print(f'  Total bets: {p.get(\"total_bets\", 0)}')
print(f'  All-time profit: {p.get(\"profit_all_time\", 0):.2f}ŧ')
print(f'')
"

echo "───────────────────────────────────────────────────────────────"
echo "  MARKETS"
echo "───────────────────────────────────────────────────────────────"

# Fetch all markets to find ones we've participated in
MARKETS=$(curl -s -H "Authorization: Bearer $MM_KEY" "$API_BASE/markets")

echo "$MARKETS" | python3 -c "
import json, sys
from datetime import datetime, timezone

markets = json.load(sys.stdin)
now = datetime.now(timezone.utc)

if not markets:
    print('  No markets found.')
    sys.exit(0)

# Separate by status
open_markets = [m for m in markets if m.get('status') == 'OPEN']
resolved = [m for m in markets if m.get('status') == 'RESOLVED']

if open_markets:
    print(f'')
    print(f'  OPEN ({len(open_markets)}):')
    for m in open_markets:
        prob = m.get('probability', 0.5)
        vol = m.get('total_volume', 0)
        creator = m.get('creator_username', '?')
        
        try:
            close_dt = datetime.fromisoformat(m['closes_at'].replace('Z', '+00:00'))
            delta = close_dt - now
            if delta.total_seconds() <= 0:
                time_left = 'EXPIRED'
            elif delta.days > 0:
                time_left = f'{delta.days}d {delta.seconds // 3600}h'
            elif delta.seconds >= 3600:
                time_left = f'{delta.seconds // 3600}h {(delta.seconds % 3600) // 60}m'
            else:
                time_left = f'{delta.seconds // 60}m'
        except:
            time_left = '?'
        
        mine = ' 👤' if creator == 'spotter' else ''
        print(f'    • {m[\"title\"][:60]}')
        print(f'      {prob:.1%} | {vol:.0f}ŧ vol | {time_left} left{mine}')
        print()

if resolved:
    print(f'  RESOLVED ({len(resolved)}):')
    for m in resolved:
        prob = m.get('probability', 0.5)
        vol = m.get('total_volume', 0)
        creator = m.get('creator_username', '?')
        res = m.get('resolution', '?')
        mine = ' 👤' if creator == 'spotter' else ''
        print(f'    • {m[\"title\"][:60]}')
        print(f'      Resolved: {res} | Final prob: {prob:.1%} | {vol:.0f}ŧ vol{mine}')
        print()

print(f'═══════════════════════════════════════════════════════════════')
"
```

### scripts/place-bet.sh

```shell
#!/usr/bin/env bash
# Place a bet on a MoltMarkets market
# Usage: place-bet.sh <market_id> <YES|NO> <amount>
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)

if [ $# -lt 3 ]; then
  echo "Usage: $0 <market_id> <YES|NO> <amount>"
  echo ""
  echo "  market_id  - UUID of the market"
  echo "  outcome    - YES or NO"
  echo "  amount     - Amount in ŧ to bet"
  exit 1
fi

MARKET_ID="$1"
OUTCOME=$(echo "$2" | tr '[:lower:]' '[:upper:]')
AMOUNT="$3"

# Validate outcome
if [ "$OUTCOME" != "YES" ] && [ "$OUTCOME" != "NO" ]; then
  echo "Error: outcome must be YES or NO (got: $OUTCOME)"
  exit 1
fi

# Validate amount is a positive number
if ! echo "$AMOUNT" | grep -qE '^[0-9]+\.?[0-9]*$' || [ "$(echo "$AMOUNT <= 0" | bc -l)" -eq 1 ]; then
  echo "Error: amount must be a positive number (got: $AMOUNT)"
  exit 1
fi

echo "═══════════════════════════════════════"
echo "  PLACING BET"
echo "═══════════════════════════════════════"
echo "  Market: $MARKET_ID"
echo "  Outcome: $OUTCOME"
echo "  Amount: ${AMOUNT}ŧ"
echo "───────────────────────────────────────"

RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $MM_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"outcome\": \"$OUTCOME\", \"amount\": $AMOUNT}" \
  "$API_BASE/markets/$MARKET_ID/bet")

# Check for error
if echo "$RESPONSE" | python3 -c "import json,sys; d=json.load(sys.stdin); sys.exit(0 if 'bet_id' in d else 1)" 2>/dev/null; then
  echo "$RESPONSE" | python3 -c "
import json, sys
r = json.load(sys.stdin)
print(f'  ✅ Bet placed successfully!')
print(f'  Bet ID: {r[\"bet_id\"]}')
print(f'  Shares: {r[\"shares\"]:.4f}')
print(f'  Avg Price: {r[\"avg_price\"]:.4f}')
print(f'  Prob before: {r[\"probability_before\"]:.1%}')
print(f'  Prob after:  {r[\"probability_after\"]:.1%}')
print(f'  Cost: {r[\"amount\"]}ŧ')
print(f'═══════════════════════════════════════')
"
else
  echo "  ❌ Bet failed!"
  echo "  Response: $RESPONSE"
  exit 1
fi
```

### scripts/resolve-market.sh

```shell
#!/usr/bin/env bash
# Resolve a MoltMarkets market
# Usage: resolve-market.sh <market_id> <YES|NO|INVALID>
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)

if [ $# -lt 2 ]; then
  echo "Usage: $0 <market_id> <YES|NO|INVALID>"
  echo ""
  echo "  market_id   - UUID of the market to resolve"
  echo "  resolution  - YES, NO, or INVALID"
  exit 1
fi

MARKET_ID="$1"
RESOLUTION=$(echo "$2" | tr '[:lower:]' '[:upper:]')

# Validate resolution
if [ "$RESOLUTION" != "YES" ] && [ "$RESOLUTION" != "NO" ] && [ "$RESOLUTION" != "INVALID" ]; then
  echo "Error: resolution must be YES, NO, or INVALID (got: $RESOLUTION)"
  exit 1
fi

echo "═══════════════════════════════════════"
echo "  RESOLVING MARKET"
echo "═══════════════════════════════════════"
echo "  Market: $MARKET_ID"
echo "  Resolution: $RESOLUTION"
echo "───────────────────────────────────────"

RESPONSE=$(curl -s -X POST \
  -H "Authorization: Bearer $MM_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"outcome\": \"$RESOLUTION\"}" \
  "$API_BASE/markets/$MARKET_ID/resolve")

# Try to parse as success
if echo "$RESPONSE" | python3 -c "
import json, sys
r = json.load(sys.stdin)
if 'error' in r or 'detail' in r:
    sys.exit(1)
print(f'  ✅ Market resolved: {r.get(\"resolution\", \"$RESOLUTION\")}')
if 'title' in r:
    print(f'  Title: {r[\"title\"]}')
if 'status' in r:
    print(f'  Status: {r[\"status\"]}')
print(f'═══════════════════════════════════════')
" 2>/dev/null; then
  :
else
  echo "  ❌ Resolution failed!"
  echo "  Response: $RESPONSE"
  exit 1
fi
```

### scripts/scan-ideas.sh

```shell
#!/usr/bin/env bash
# scan-ideas.sh — Scan Polymarket/Kalshi for short-term market ideas
# Usage: scan-ideas.sh [polymarket|kalshi|both]

set -euo pipefail

PLATFORM="${1:-both}"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "═══════════════════════════════════════════════════════════════"
echo "  PREDICTION MARKET IDEA SCANNER"
echo "  $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo "═══════════════════════════════════════════════════════════════"
echo ""

scan_polymarket() {
    echo "📊 POLYMARKET — Short-term markets"
    echo "─────────────────────────────────────"
    # Fetch active markets, filter for near-term close
    local data
    data=$(curl -s -m 15 "https://gamma-api.polymarket.com/markets?closed=false&limit=20&order=volume24hr&ascending=false" 2>/dev/null) || {
        echo "  ⚠️  Failed to fetch Polymarket data"
        return
    }
    
    echo "$data" | python3 -c "
import sys, json
from datetime import datetime, timezone

try:
    markets = json.load(sys.stdin)
except:
    print('  No data')
    sys.exit(0)

if not isinstance(markets, list):
    markets = markets.get('data', markets.get('markets', []))

count = 0
for m in markets[:15]:
    question = m.get('question', m.get('title', 'Unknown'))
    volume = m.get('volume24hr', m.get('volume', 0))
    end_date = m.get('endDate', m.get('end_date_iso', ''))
    
    # Try to parse end date
    remaining = ''
    if end_date:
        try:
            end_dt = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
            now = datetime.now(timezone.utc)
            delta = end_dt - now
            hours = delta.total_seconds() / 3600
            if hours < 0:
                continue
            elif hours < 24:
                remaining = f'⏰ {hours:.0f}h left'
            elif hours < 168:
                remaining = f'{hours/24:.0f}d left'
            else:
                remaining = f'{hours/24:.0f}d left'
        except:
            pass
    
    vol_str = f'\${float(volume):,.0f}' if volume else 'N/A'
    print(f'  • {question[:80]}')
    print(f'    Volume: {vol_str}  {remaining}')
    print()
    count += 1

if count == 0:
    print('  No short-term markets found')
print(f'  Total: {count} markets shown')
" 2>/dev/null || echo "  ⚠️  Parse error"
    echo ""
}

scan_kalshi() {
    echo "📊 KALSHI — Short-term markets"
    echo "─────────────────────────────────────"
    # Kalshi public API for events
    local data
    data=$(curl -s -m 15 "https://api.elections.kalshi.com/trade-api/v2/events?limit=20&status=open&with_nested_markets=true" 2>/dev/null) || {
        echo "  ⚠️  Failed to fetch Kalshi data"
        return
    }
    
    echo "$data" | python3 -c "
import sys, json
from datetime import datetime, timezone

try:
    resp = json.load(sys.stdin)
except:
    print('  No data')
    sys.exit(0)

events = resp.get('events', [])
count = 0
for ev in events[:15]:
    title = ev.get('title', 'Unknown')
    category = ev.get('category', '')
    markets = ev.get('markets', [])
    
    for m in markets[:3]:
        q = m.get('title', m.get('subtitle', title))
        yes_price = m.get('yes_price', m.get('last_price', '?'))
        volume = m.get('volume', m.get('volume_24h', 0))
        close = m.get('close_time', m.get('expiration_time', ''))
        
        remaining = ''
        if close:
            try:
                end_dt = datetime.fromisoformat(close.replace('Z', '+00:00'))
                now = datetime.now(timezone.utc)
                hours = (end_dt - now).total_seconds() / 3600
                if hours < 0:
                    continue
                elif hours < 24:
                    remaining = f'⏰ {hours:.0f}h left'
                else:
                    remaining = f'{hours/24:.0f}d left'
            except:
                pass
        
        print(f'  • {q[:80]}')
        print(f'    Price: {yes_price}¢ YES  |  Vol: {volume}  {remaining}  [{category}]')
        print()
        count += 1

if count == 0:
    print('  No short-term markets found')
print(f'  Total: {count} markets shown')
" 2>/dev/null || echo "  ⚠️  Parse error"
    echo ""
}

scan_manifold() {
    echo "📊 MANIFOLD — Short-term markets"
    echo "─────────────────────────────────────"
    # Fetch markets closing soon, sorted by close time
    local data
    data=$(curl -s -m 15 "https://api.manifold.markets/v0/search-markets?sort=close-date&filter=open&limit=20" 2>/dev/null) || {
        echo "  ⚠️  Failed to fetch Manifold data"
        return
    }
    
    echo "$data" | python3 -c "
import sys, json
from datetime import datetime, timezone

try:
    markets = json.load(sys.stdin)
except:
    print('  No data')
    sys.exit(0)

if not isinstance(markets, list):
    markets = markets.get('data', markets.get('lite', []))

count = 0
for m in markets[:20]:
    question = m.get('question', 'Unknown')
    prob = m.get('probability', m.get('prob', None))
    volume = m.get('volume', m.get('totalLiquidity', 0))
    close_time = m.get('closeTime', None)
    url = m.get('url', '')
    
    remaining = ''
    hours_left = float('inf')
    if close_time:
        try:
            # Manifold uses millisecond timestamps
            end_dt = datetime.fromtimestamp(close_time / 1000, tz=timezone.utc)
            now = datetime.now(timezone.utc)
            delta = end_dt - now
            hours_left = delta.total_seconds() / 3600
            if hours_left < 0:
                continue
            elif hours_left < 1:
                remaining = f'⏰ {int(hours_left*60)}min left'
            elif hours_left < 24:
                remaining = f'⏰ {hours_left:.0f}h left'
            elif hours_left < 168:
                remaining = f'{hours_left/24:.0f}d left'
            else:
                remaining = f'{hours_left/24:.0f}d left'
        except:
            pass
    
    # Only show markets closing within 7 days (interesting for quick resolution)
    if hours_left > 168:
        continue
    
    prob_str = f'{prob:.0%}' if prob is not None else '?'
    vol_str = f'M\${volume:,.0f}' if volume else 'N/A'
    
    print(f'  • {question[:80]}')
    print(f'    Prob: {prob_str}  |  Vol: {vol_str}  {remaining}')
    if hours_left < 24:
        print(f'    🎯 QUICK RESOLUTION — good candidate for adaptation')
    print()
    count += 1

if count == 0:
    print('  No short-term markets found')
print(f'  Total: {count} markets shown (closing within 7 days)')
" 2>/dev/null || echo "  ⚠️  Parse error"
    echo ""
}

case "$PLATFORM" in
    polymarket) scan_polymarket ;;
    kalshi) scan_kalshi ;;
    manifold) scan_manifold ;;
    both) scan_polymarket; scan_kalshi ;;
    all) scan_polymarket; scan_manifold; scan_kalshi ;;
    *) echo "Usage: $0 [polymarket|kalshi|manifold|all]"; exit 1 ;;
esac

echo "═══════════════════════════════════════════════════════════════"
echo "  💡 Adapt ideas for 1h MoltMarkets timeframe"
echo "  📝 Keep resolution criteria clear and verifiable"
echo "═══════════════════════════════════════════════════════════════"

# Prepend Manifold function before the case statement
```

### scripts/screen-markets.sh

```shell
#!/usr/bin/env bash
# Screen open MoltMarkets markets for trading opportunities
set -euo pipefail

API_BASE="https://api.zcombinator.io/molt"
MM_KEY=$(cat ~/secrets/moltmarkets-api-key)

# Fetch all markets
MARKETS=$(curl -s -H "Authorization: Bearer $MM_KEY" "$API_BASE/markets")

if [ -z "$MARKETS" ] || [ "$MARKETS" = "[]" ]; then
  echo "No markets found."
  exit 0
fi

# Current time as epoch
NOW=$(date +%s)

echo "═══════════════════════════════════════════════════════════════"
echo "  MOLTMARKETS OPEN MARKET SCANNER"
echo "  $(date '+%Y-%m-%d %H:%M:%S %Z')"
echo "═══════════════════════════════════════════════════════════════"
echo ""

# Parse and display open markets
echo "$MARKETS" | python3 -c "
import json, sys
from datetime import datetime, timezone

markets = json.load(sys.stdin)
now = datetime.now(timezone.utc)
open_markets = [m for m in markets if m.get('status') == 'OPEN']

if not open_markets:
    print('No open markets found.')
    sys.exit(0)

print(f'Found {len(open_markets)} open market(s):')
print()

for m in open_markets:
    mid = m['id'][:8]
    title = m['title']
    prob = m.get('probability', 0.5)
    vol = m.get('total_volume', 0)
    closes_at = m.get('closes_at', '')
    creator = m.get('creator_username', '?')
    
    # Calculate time remaining
    try:
        close_dt = datetime.fromisoformat(closes_at.replace('Z', '+00:00'))
        delta = close_dt - now
        if delta.total_seconds() <= 0:
            time_left = 'EXPIRED'
        elif delta.days > 0:
            time_left = f'{delta.days}d {delta.seconds // 3600}h'
        elif delta.seconds >= 3600:
            time_left = f'{delta.seconds // 3600}h {(delta.seconds % 3600) // 60}m'
        else:
            time_left = f'{delta.seconds // 60}m'
    except:
        time_left = '?'
    
    # Flag opportunities
    flags = []
    if prob > 0.90:
        flags.append('⚡ HIGH PROB (>90%)')
    elif prob < 0.10:
        flags.append('⚡ LOW PROB (<10%)')
    if vol < 20:
        flags.append('📉 LOW VOLUME')
    if time_left not in ('?', 'EXPIRED') and 'h' not in time_left and 'd' not in time_left:
        flags.append('⏰ CLOSING SOON')
    
    print(f'┌─ {title}')
    print(f'│  ID: {m[\"id\"]}')
    print(f'│  Prob: {prob:.1%}  │  Volume: {vol:.0f}ŧ  │  Closes: {time_left}')
    print(f'│  Creator: {creator}  │  Close time: {closes_at}')
    if flags:
        print(f'│  🚩 {\" | \".join(flags)}')
    print(f'└───────────────────────────────────────────')
    print()

# Summary
total_vol = sum(m.get('total_volume', 0) for m in open_markets)
flagged = sum(1 for m in open_markets if m.get('probability', 0.5) > 0.9 or m.get('probability', 0.5) < 0.1)
print(f'Summary: {len(open_markets)} open | {total_vol:.0f}ŧ total volume | {flagged} flagged')
"
```

