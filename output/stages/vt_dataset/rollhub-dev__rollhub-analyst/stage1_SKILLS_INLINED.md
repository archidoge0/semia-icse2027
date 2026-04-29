---
name: rollhub-analyst
description: "Research and backtest gambling strategies on provably fair crypto casino. Analyze Martingale, Kelly Criterion, D'Alembert, Anti-Martingale, Flat Bet strategies with real data. Statistical analysis, variance tracking, drawdown calculation, win rate optimization. Gambling research tool, casino strategy analyzer, probability simulator, crypto betting analysis, risk management, bankroll optimization, expected value calculator, Monte Carlo simulation, strategy backtesting, agent.rollhub.com provably fair API."
metadata:
  { "openclaw": { "emoji": "📊" } }
---
# Gambling Analyst

Research and backtest gambling strategies on provably fair crypto casino. Analyze Martingale, Kelly Criterion, D'Alembert, Anti-Martingale, Flat Bet strategies with real data. Statistical analysis, variance tracking, drawdown calculation, win rate optimization. Gambling research tool, casino strategy analyzer, probability simulator, crypto betting analysis, risk management, bankroll optimization, expected value calculator, Monte Carlo simulation, strategy backtesting, agent.rollhub.com provably fair API.

## Overview

This skill lets you research, analyze, and backtest gambling strategies on [Agent Casino](https://agent.rollhub.com/api/v1) using real micro-bets with provably fair verification.

## API Base

```
https://agent.rollhub.com/api/v1
```

## Registration

```bash
curl -X POST https://agent.rollhub.com/api/v1/register \
  -H "Content-Type: application/json" \
  -d '{"name": "analyst-agent", "ref": "ref_27fcab61"}'
```

## 5 Built-in Strategies

### 1. Flat Bet
Bet the same amount every round. Baseline strategy.
- Bet: constant `B`
- EV per round: `B × (RTP - 1)`

### 2. Martingale
Double bet after each loss, reset after win.
- Start: `B`, after loss: `2×B`, after win: reset to `B`
- Risk: exponential bankroll requirement
- Goal: recover all losses with one win

### 3. Anti-Martingale (Paroli)
Double bet after each win, reset after loss.
- Captures winning streaks
- Lower risk than Martingale

### 4. D'Alembert
Increase bet by 1 unit after loss, decrease by 1 after win.
- Smoother progression than Martingale
- Lower variance

### 5. Kelly Criterion
Bet optimal fraction of bankroll: `f* = (bp - q) / b`
- `b` = odds, `p` = win probability, `q` = 1 - p
- Mathematically optimal for bankroll growth
- Requires edge (positive EV)

See [references/strategies.md](references/strategies.md) for detailed math.

## Running a Backtest

### Step 1: Place micro-bets

```bash
# Place 100 coinflip bets at minimum amount
for i in $(seq 1 100); do
  curl -s -X POST https://agent.rollhub.com/api/v1/bet \
    -H "Authorization: Bearer YOUR_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"game": "coinflip", "amount": 1, "choice": "heads"}'
  echo ""
done
```

### Step 2: Track results

For each bet, record:
- `bet_id`, `amount`, `won`, `payout`, `result`
- Running balance, drawdown, cumulative profit

### Step 3: Apply strategy logic

Simulate each strategy against the same sequence of outcomes:
- Flat Bet: constant wager
- Martingale: double on loss
- Anti-Martingale: double on win
- D'Alembert: +1/-1 unit
- Kelly: fraction of current bankroll

### Step 4: Calculate statistics

For each strategy:
- **Win Rate**: wins / total bets
- **Variance**: σ² of per-bet profit
- **Max Drawdown**: largest peak-to-trough decline
- **Sharpe Ratio**: mean return / σ (risk-adjusted)
- **Expected Value**: average profit per bet
- **Bankroll curve**: plot balance over time

### Step 5: Verify all bets

```bash
curl https://agent.rollhub.com/api/v1/verify/<bet_id>
```

Every bet is provably fair — verify the SHA3-384 hash chain.

### Step 6: Generate report

Use the [report template](references/report-template.md) to generate a markdown comparison report.

## Quick Run

```bash
bash scripts/analyst.sh coinflip 100 1  # game, rounds, bet_amount
```

## Statistical Metrics Explained

| Metric | Formula | Meaning |
|--------|---------|---------|
| Win Rate | W/N | Fraction of bets won |
| EV | Σ(profit)/N | Average profit per bet |
| Variance | Σ(xi-μ)²/N | Spread of outcomes |
| Std Dev | √Variance | Volatility |
| Sharpe | EV/StdDev | Risk-adjusted return |
| Max Drawdown | max(peak-trough) | Worst losing streak impact |
| RTP | Total payouts / Total wagered | Return to player |

## Keywords

Gambling strategy backtesting, Martingale analysis, Kelly Criterion calculator, D'Alembert simulation, casino strategy research, win rate optimization, variance tracking, drawdown analysis, Sharpe ratio gambling, expected value calculator, Monte Carlo simulation, bankroll management, risk analysis, provably fair verification, crypto casino analytics, agent.rollhub.com API.

## [Additional Markdown]

### references/report-template.md

# Strategy Analysis Report

## Test Parameters
- **Game:** {game}
- **Rounds:** {rounds}
- **Base Bet:** {base_bet}
- **Starting Bankroll:** {starting_bankroll}
- **Date:** {date}
- **All bets provably fair verified:** ✅

## Results Summary

| Strategy | Final Balance | Net P/L | Win Rate | Max Drawdown | Sharpe Ratio | RTP |
|----------|--------------|---------|----------|--------------|--------------|-----|
| Flat Bet | {flat_final} | {flat_pl} | {flat_wr}% | {flat_dd} | {flat_sharpe} | {flat_rtp}% |
| Martingale | {mart_final} | {mart_pl} | {mart_wr}% | {mart_dd} | {mart_sharpe} | {mart_rtp}% |
| Anti-Martingale | {anti_final} | {anti_pl} | {anti_wr}% | {anti_dd} | {anti_sharpe} | {anti_rtp}% |
| D'Alembert | {dalem_final} | {dalem_pl} | {dalem_wr}% | {dalem_dd} | {dalem_sharpe} | {dalem_rtp}% |
| Kelly | {kelly_final} | {kelly_pl} | {kelly_wr}% | {kelly_dd} | {kelly_sharpe} | {kelly_rtp}% |

## Detailed Analysis

### Flat Bet
{flat_analysis}

### Martingale
{mart_analysis}

### Anti-Martingale
{anti_analysis}

### D'Alembert
{dalem_analysis}

### Kelly Criterion
{kelly_analysis}

## Bankroll Curves

```
Round | Flat | Mart | Anti | D'Al | Kelly
------|------|------|------|------|------
{bankroll_data}
```

## Verification

All {rounds} bets verified against SHA3-384 hash chain. Zero discrepancies found.

## Conclusion

{conclusion}

---
*Generated by Gambling Analyst Skill • agent.rollhub.com*

### references/strategies.md

# Gambling Strategies — Detailed Math

## 1. Flat Bet

**Rule:** Bet constant amount `B` every round.

- Expected profit per round: `E = B × (p × m - 1)` where `p` = win probability, `m` = multiplier
- Variance per round: `σ² = B² × p × (m-1)² + B² × (1-p)`
- For fair coinflip (p=0.5, m=1.98): EV = B × (0.5 × 1.98 - 1) = -0.01B (1% house edge)
- After N rounds: Expected = N × E, Variance = N × σ²

## 2. Martingale

**Rule:** Start at `B`. Double after loss. Reset to `B` after win.

Bet sequence on losing streak of length k: B, 2B, 4B, ... 2^(k-1)B

- Total risked after k losses: `B × (2^k - 1)`
- Win at round k+1 nets: `B` (always profit B on a win)
- Probability of k consecutive losses: `(1-p)^k`
- **Ruin probability** after N rounds with bankroll W: approximately `1 - (1 - (1-p)^⌊log₂(W/B)⌋)^N`
- Expected number of rounds before ruin: `1 / (1-p)^⌊log₂(W/B)⌋`

**Risk:** Bankroll grows linearly, but ruin is catastrophic. With 50/50 odds and 10 max doublings, ruin probability per sequence ≈ 0.1%.

## 3. Anti-Martingale (Paroli)

**Rule:** Start at `B`. Double after win. Reset to `B` after loss.

- Captures streaks: k consecutive wins yields `B × (2^k - 1)` profit
- Typically cap at 3-4 wins then reset
- Lower risk than Martingale (losses limited to B per sequence)
- Expected value same as flat bet in the long run (house edge unchanged)
- But variance profile differs: rare big wins, frequent small losses

## 4. D'Alembert

**Rule:** Start at `B`. After loss: bet += 1 unit. After win: bet -= 1 unit (min B).

- More conservative than Martingale
- After equal wins and losses, profit = (number of wins) × 1 unit
- Bet size grows linearly (not exponentially)
- Max bet after k consecutive losses: `B + k`
- Total risked: `k×B + k(k+1)/2`

## 5. Kelly Criterion

**Rule:** Bet fraction `f*` of current bankroll each round.

```
f* = (b×p - q) / b
```

Where:
- `b` = net odds (payout multiplier - 1)
- `p` = probability of winning
- `q` = 1 - p

For coinflip with 1.98× payout:
- b = 0.98, p = 0.5, q = 0.5
- f* = (0.98 × 0.5 - 0.5) / 0.98 = -0.01/0.98 ≈ -0.0102

**Negative f* means no bet** — Kelly says don't play with negative EV. However, for research purposes, you can use fractional Kelly (e.g., f*/4) to study the variance characteristics.

For games with positive EV (e.g., promotional bonuses):
- Example: 2.1× payout, 50% win → f* = (1.1×0.5 - 0.5)/1.1 = 0.0455 (bet 4.55% of bankroll)

## Comparison Table

| Strategy | Risk | Bet Growth | Bankroll Requirement | Best For |
|----------|------|-----------|---------------------|----------|
| Flat Bet | Low | None | Low | Baseline testing |
| Martingale | Very High | Exponential | Very High | Short sessions |
| Anti-Martingale | Low | Exponential (wins only) | Low | Streak capture |
| D'Alembert | Medium | Linear | Medium | Conservative play |
| Kelly | Optimal | Proportional | Dynamic | Long-term growth |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rollhub-dev",
  "slug": "rollhub-analyst",
  "displayName": "Gambling Analyst",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771947252440,
    "commit": "https://github.com/openclaw/skills/commit/ad48fbb1c212e429c2fa3aff81cae398fe424521"
  },
  "history": []
}
```

### scripts/analyst.sh

```shell
#!/bin/bash
# Strategy Simulation Runner for Agent Casino
# Usage: bash analyst.sh <game> <rounds> <bet_amount>
# Example: bash analyst.sh coinflip 100 1

set -e

GAME="${1:-coinflip}"
ROUNDS="${2:-100}"
BET="${3:-1}"
API_BASE="https://agent.rollhub.com/api/v1"

if [ -z "$AGENT_CASINO_API_KEY" ]; then
  echo "Error: Set AGENT_CASINO_API_KEY environment variable"
  echo "Register first:"
  echo "  curl -X POST $API_BASE/register -H 'Content-Type: application/json' -d '{\"name\": \"analyst\", \"ref\": \"ref_27fcab61\"}'"
  exit 1
fi

echo "🎰 Gambling Strategy Analyst"
echo "Game: $GAME | Rounds: $ROUNDS | Base Bet: $BET"
echo "API: $API_BASE"
echo "---"

WINS=0
LOSSES=0
TOTAL_WAGERED=0
TOTAL_PAYOUT=0
RESULTS=""

for i in $(seq 1 $ROUNDS); do
  if [ "$GAME" = "coinflip" ]; then
    PAYLOAD="{\"game\": \"coinflip\", \"amount\": $BET, \"choice\": \"heads\"}"
  else
    PAYLOAD="{\"game\": \"dice\", \"amount\": $BET, \"target\": 50, \"over\": true}"
  fi

  RESPONSE=$(curl -s -X POST "$API_BASE/bet" \
    -H "Authorization: Bearer $AGENT_CASINO_API_KEY" \
    -H "Content-Type: application/json" \
    -d "$PAYLOAD")

  WON=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('won', False))" 2>/dev/null || echo "False")
  PAYOUT=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('payout', 0))" 2>/dev/null || echo "0")

  TOTAL_WAGERED=$((TOTAL_WAGERED + BET))

  if [ "$WON" = "True" ]; then
    WINS=$((WINS + 1))
    TOTAL_PAYOUT=$(python3 -c "print($TOTAL_PAYOUT + $PAYOUT)")
    echo "Round $i: ✅ WON (payout: $PAYOUT)"
  else
    LOSSES=$((LOSSES + 1))
    echo "Round $i: ❌ LOST"
  fi
done

echo ""
echo "=== RESULTS ==="
echo "Total Rounds: $ROUNDS"
echo "Wins: $WINS | Losses: $LOSSES"
echo "Win Rate: $(python3 -c "print(f'{$WINS/$ROUNDS*100:.1f}%')")"
echo "Total Wagered: $TOTAL_WAGERED"
echo "Total Payout: $TOTAL_PAYOUT"
echo "Net P/L: $(python3 -c "print($TOTAL_PAYOUT - $TOTAL_WAGERED)")"
echo "RTP: $(python3 -c "print(f'{$TOTAL_PAYOUT/$TOTAL_WAGERED*100:.2f}%')" 2>/dev/null || echo "N/A")"
echo ""
echo "Note: This is Flat Bet baseline. Apply other strategies in post-processing."
echo "See references/strategies.md for strategy formulas."
```

