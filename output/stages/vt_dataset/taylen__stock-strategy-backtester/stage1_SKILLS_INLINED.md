---
name: stock-strategy-backtester
description: Backtest stock trading strategies on historical OHLCV data and report win rate, return, CAGR, drawdown, Sharpe ratio, and trade logs. Use when evaluating or comparing strategy rules (SMA crossover, RSI mean reversion, breakout), quantifying transaction-cost impact, tuning parameters, or generating performance summaries from CSV data. Trigger for requests like "回测股票策略胜率", "测收益率", "compare two strategy backtests", and "build a strategy report from historical prices".
---

# Stock Strategy Backtester

## Overview

Run repeatable, long-only stock strategy backtests from daily OHLCV CSV files.
Use bundled scripts to generate consistent metrics and trade-level output, then summarize with investor-friendly conclusions.

## Quick Start

1. Prepare a CSV with at least `Date` and `Close` columns.
2. Run a baseline backtest:

```bash
python scripts/backtest_strategy.py \
  --csv /path/to/prices.csv \
  --strategy sma-crossover \
  --fast-window 20 \
  --slow-window 60
```

3. Export artifacts for review:

```bash
python scripts/backtest_strategy.py \
  --csv /path/to/prices.csv \
  --strategy rsi-reversion \
  --rsi-period 14 \
  --rsi-entry 30 \
  --rsi-exit 55 \
  --commission-bps 5 \
  --slippage-bps 2 \
  --output-json /path/to/result.json \
  --output-trades /path/to/trades.csv
```

## Workflow

1. Validate data
- Ensure `Date` is parseable and sorted ascending.
- Ensure `Open/High/Low/Close` are numeric; missing `Open/High/Low` falls back to `Close`.

2. Pick strategy logic
- `sma-crossover`: trend-following with fast/slow moving averages.
- `rsi-reversion`: buy oversold and exit on momentum recovery.
- `breakout`: enter on highs breakout and exit on lows breakdown.

3. Set realistic assumptions
- Always set `--commission-bps` and `--slippage-bps`.
- Avoid reporting cost-free backtests as production-ready.

4. Compare variants
- Change one parameter block at a time.
- Compare on the same date range and same cost model.

5. Produce final summary
- Report: `total_return_pct`, `cagr_pct`, `win_rate_pct`, `max_drawdown_pct`, `sharpe_ratio`, `profit_factor`, and trade count.
- Use trade CSV to explain where alpha is coming from.

## Supported Commands

- Baseline SMA strategy:

```bash
python scripts/backtest_strategy.py \
  --csv /path/to/prices.csv \
  --strategy sma-crossover \
  --fast-window 10 \
  --slow-window 50
```

- Breakout strategy:

```bash
python scripts/backtest_strategy.py \
  --csv /path/to/prices.csv \
  --strategy breakout \
  --lookback 20
```

- JSON-only output (for automation pipelines):

```bash
python scripts/backtest_strategy.py \
  --csv /path/to/prices.csv \
  --strategy rsi-reversion \
  --quiet
```

## Output Contract

- Script prints a JSON object to stdout with:
- `strategy`
- `period`
- `metrics`
- `config`
- `trades`
- Optional files:
- `--output-json`: full result JSON
- `--output-trades`: trade-by-trade CSV

## Analysis Guardrails

1. Use out-of-sample logic
- Prefer walk-forward validation over one-shot tuning.

2. Avoid leakage
- Compute signals from bar `t`, execute at bar `t+1` open.

3. Report downside with upside
- Never present return without drawdown and trade count.

4. Treat results as research
- Backtests are not guarantees and should not be framed as financial advice.

## References

- Metrics details: `references/backtest-metrics.md`

## [Additional Markdown]

### references/backtest-metrics.md

# Backtest Metrics Reference

Use this file when interpreting outputs from `scripts/backtest_strategy.py`.

## Core Performance Metrics

- `total_return_pct`
  - Formula: `(final_equity / initial_capital - 1) * 100`
  - Meaning: End-to-end growth over the tested date range.

- `cagr_pct`
  - Formula: `((final_equity / initial_capital)^(1/years) - 1) * 100`
  - Meaning: Annualized compound growth rate.

- `max_drawdown_pct`
  - Formula: `abs(min(equity / rolling_peak - 1)) * 100`
  - Meaning: Worst peak-to-trough loss.

- `sharpe_ratio`
  - Formula: `(mean(daily_return - rf/252) / stdev(daily_return)) * sqrt(252)`
  - Meaning: Risk-adjusted return using total volatility.

## Trade Quality Metrics

- `trade_count`
  - Number of completed trades.

- `win_rate_pct`
  - Formula: `winning_trades / total_trades * 100`
  - Meaning: Percent of trades with positive return.

- `avg_trade_return_pct`
  - Arithmetic mean of per-trade returns.

- `avg_win_pct` and `avg_loss_pct`
  - Mean gain on winners and mean loss on losers.

- `profit_factor`
  - Formula: `sum(winning_returns_pct) / abs(sum(losing_returns_pct))`
  - Meaning: Return concentration of winners versus losers.
  - Note: `null` means no losing trades in the sample.

## Exposure and Friction

- `exposure_pct`
  - Fraction of bars where capital is invested.
  - Compare strategies with similar exposure when possible.

- `commission_bps` and `slippage_bps`
  - Always include these assumptions in reports.
  - Re-run with higher friction to test robustness.

## Practical Review Checklist

1. Reject strategies with high return but extreme drawdown.
2. Reject strategies with tiny trade count and unstable CAGR.
3. Compare in-sample and out-of-sample periods before final conclusions.
4. Record assumptions (date range, costs, parameter set) with each run.

### references/listing-copy-ab.md

# A/B Listing Copy

Use these variants for marketplace title/subtitle/description testing.

## Variant A (Professional Quant)

- Title:
  - Stock Backtest Analyst
- Short Description:
  - Backtest stock strategies for win rate and returns
- One-Line Pitch:
  - Validate stock strategies on historical OHLCV with win rate, CAGR, drawdown, Sharpe, and trade logs.
- Description:
  - Stock Backtest Analyst helps traders and researchers evaluate stock strategy quality with consistent, reproducible backtests.
  - It supports three core strategy families: SMA crossover (trend), RSI mean reversion, and breakout.
  - Every run includes transaction costs and slippage, and avoids look-ahead by executing at next-bar open.
  - Outputs include JSON for automation and CSV trade logs for audit.

## Variant B (Outcome-Focused)

- Title:
  - Win Rate & Return Backtester
- Short Description:
  - One-command stock backtesting with clear risk metrics
- One-Line Pitch:
  - See if your stock strategy really works before risking capital.
- Description:
  - Run a stock strategy backtest in one command and instantly get the numbers that matter:
  - Win rate, total return, CAGR, max drawdown, Sharpe ratio, profit factor, and trade count.
  - Compare parameter sets fast, keep assumptions explicit, and export trade logs for deep review.

## Chinese Variant (CN Audience)

- Title:
  - 股票策略回测分析器
- Short Description:
  - 一键回测股票策略并输出胜率与收益率
- One-Line Pitch:
  - 用历史 OHLCV 数据快速评估策略胜率、收益率与回撤风险。
- Description:
  - 该技能面向量化研究与交易策略验证场景，支持均线、RSI、突破三类主流规则。
  - 默认包含手续费和滑点，避免未来函数偏差（信号在 t，成交在 t+1 开盘）。
  - 输出 JSON 与交易明细 CSV，方便自动化分析与复盘审计。

## Suggested Tag Sets

- Set A:
  - quant,stocks,backtest,strategy,trading,research
- Set B:
  - win-rate,returns,risk,drawdown,sharpe,analysis
- Set C (CN blend):
  - 股票,回测,量化,胜率,收益率,策略

## Change Log Snippets

- 1.0.0:
  - Initial release with SMA/RSI/Breakout backtesting and core performance metrics.
- 1.0.1:
  - Improved listing copy, added growth-oriented positioning and localized CN copy.

### references/listing-copy.md

# Listing Copy Template

Use these snippets when publishing to the OpenClaw skills market.

## Title

Stock Backtest Analyst

## One-Line Pitch

Backtest stock strategies from OHLCV data and instantly report return, win rate, drawdown, Sharpe, and trade logs.

## Full Description

Stock Backtest Analyst is a practical research skill for validating stock trading strategies on historical data. It supports trend-following (SMA crossover), mean-reversion (RSI), and breakout logic with realistic execution assumptions.

What it does:
- Runs long-only backtests with signal-at-t, execution-at-t+1 open.
- Includes transaction costs and slippage in every run.
- Outputs machine-readable JSON and trade-by-trade CSV.
- Reports essential metrics: total return, CAGR, max drawdown, Sharpe ratio, win rate, and profit factor.

Who should use it:
- Quant researchers validating ideas before coding full systems.
- Discretionary traders testing entry/exit rules.
- Builders who need standardized strategy reports for clients or teams.

## Suggested Tags

- quant
- backtest
- stocks
- strategy
- trading
- research

## Default Prompt (for listing UI)

Use $stock-strategy-backtester to run a stock strategy backtest from OHLCV CSV data and compare return, drawdown, and win rate across parameter sets.

### references/market-launch-checklist.md

# Market Launch Checklist

Use this checklist when publishing the skill to a public marketplace and targeting high adoption.

## Positioning

1. Lead with outcome in one line:
- "Backtest stock strategies and output win rate, return, drawdown, and Sharpe in one command."

2. Emphasize differentiation:
- Long-only execution with `t+1` open fills (anti-look-ahead).
- Built-in transaction cost + slippage handling.
- Trade-level CSV plus machine-readable JSON.

3. Include trigger phrases in listing copy:
- "strategy backtest"
- "win rate analysis"
- "收益率回测"
- "量化策略验证"

## Listing Asset Checklist

1. `SKILL.md` has explicit command examples.
2. `agents/openai.yaml` has clear `display_name`, `short_description`, and `default_prompt`.
3. Include one sample CSV for quick demo.
4. Keep script dependency-light to reduce setup friction.

## Conversion Boosters

1. Provide copy/paste examples for three strategy families:
- Trend following (SMA)
- Mean reversion (RSI)
- Breakout

2. Make outputs actionable:
- Show not only returns but also drawdown and trade quality metrics.

3. Add "first run under 60 seconds" claim only if verified in your environment.

## Post-Launch Growth Loop

1. Track user feedback by failure pattern:
- Input parsing issues
- Missing strategy presets
- Output format requests

2. Release frequent small improvements:
- New preset
- Better error messages
- Extra output field

3. Keep changelog visible in marketplace update notes.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "taylen",
  "slug": "stock-strategy-backtester",
  "displayName": "Stock Strategy Backtester",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771988707012,
    "commit": "https://github.com/openclaw/skills/commit/a488da931e0a7c7c1ca4e2031d6c9fbfd3615ae5"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771950566030,
      "commit": "https://github.com/openclaw/skills/commit/88759cfb7589919d9632de77975b7ad864949ccb"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Stock Backtest Analyst"
  short_description: "Backtest stock strategies for win rate and returns"
  default_prompt: "Use $stock-strategy-backtester to backtest one or more stock strategies from OHLCV data and compare return, drawdown, and win rate."
```

### assets/sample_ohlcv.csv

```csv
Date,Open,High,Low,Close,Volume
2024-01-02,100.00,100.19,98.98,99.65,950705
2024-01-03,99.65,100.27,99.54,99.87,1255205
2024-01-04,99.87,100.33,98.85,98.96,963499
2024-01-05,98.96,99.87,98.80,99.05,1056267
2024-01-08,99.05,100.62,98.45,99.67,1177676
2024-01-09,99.67,101.29,98.81,101.20,1102726
2024-01-10,101.20,101.36,100.44,100.78,1471288
2024-01-11,100.78,101.39,99.84,100.50,1160678
2024-01-12,100.50,101.27,100.40,101.16,1044171
2024-01-15,101.16,102.64,100.81,102.18,1309893
2024-01-16,102.18,103.03,101.35,102.68,1389296
2024-01-17,102.68,103.32,102.12,102.70,1512596
2024-01-18,102.70,104.28,101.70,103.94,982646
2024-01-19,103.94,105.23,103.74,104.43,1242274
2024-01-22,104.43,105.14,103.16,103.97,1301118
2024-01-23,103.97,105.97,103.23,105.60,1316058
2024-01-24,105.60,107.01,104.71,106.50,1561276
2024-01-25,106.50,107.84,106.38,107.11,1391044
2024-01-26,107.11,109.23,106.22,108.15,1099216
2024-01-29,108.15,109.23,108.07,108.49,1223186
2024-01-30,108.49,108.66,108.10,108.22,1437763
2024-01-31,108.22,108.53,107.35,107.80,1509995
2024-02-01,107.80,108.31,106.59,107.21,1518368
2024-02-02,107.21,109.40,106.87,108.46,1190707
2024-02-05,108.46,109.43,107.42,108.46,1005644
2024-02-06,108.46,108.76,107.63,107.93,1239473
2024-02-07,107.93,108.72,107.87,108.40,1193262
2024-02-08,108.40,109.03,107.19,108.22,1383345
2024-02-09,108.22,109.05,107.47,108.36,937795
2024-02-12,108.36,110.29,107.41,109.42,1458511
2024-02-13,109.42,109.89,108.93,109.09,1344002
2024-02-14,109.09,109.22,107.56,107.83,1013612
2024-02-15,107.83,107.93,107.17,107.23,1005885
2024-02-16,107.23,107.65,105.88,105.95,1512032
2024-02-19,105.95,106.16,105.63,105.94,1143172
2024-02-20,105.94,106.12,104.34,105.24,1595171
2024-02-21,105.24,105.77,104.61,104.75,971531
2024-02-22,104.75,105.06,103.04,103.91,1013007
2024-02-23,103.91,104.90,101.68,102.24,1002621
2024-02-26,102.24,102.32,101.29,101.85,1584950
2024-02-27,101.85,102.95,101.54,102.22,1156689
2024-02-28,102.22,103.02,100.31,100.87,1445338
2024-02-29,100.87,101.13,99.10,99.92,1589448
2024-03-01,99.92,101.06,99.09,100.24,1417911
2024-03-04,100.24,100.78,98.67,99.06,920286
2024-03-05,99.06,99.37,97.15,97.44,1384765
2024-03-06,97.44,98.50,96.52,98.03,1591626
2024-03-07,98.03,99.05,97.78,98.66,1058792
2024-03-08,98.66,98.90,96.90,97.53,1530215
2024-03-11,97.53,98.45,96.87,97.96,1459750
2024-03-12,97.96,98.62,95.78,96.66,1447612
2024-03-13,96.66,97.46,96.45,96.97,1452394
2024-03-14,96.97,97.76,95.43,96.37,1177086
2024-03-15,96.37,97.28,95.28,95.99,1019002
2024-03-18,95.99,96.17,94.17,95.03,1464551
2024-03-19,95.03,95.83,93.27,94.19,1360087
2024-03-20,94.19,94.73,93.72,93.89,909970
2024-03-21,93.89,95.68,93.37,95.04,1553537
2024-03-22,95.04,95.88,94.25,95.05,1047729
2024-03-25,95.05,95.36,94.44,94.70,1310506
2024-03-26,94.70,95.13,94.27,94.44,1537011
2024-03-27,94.44,94.90,93.87,94.44,1533007
2024-03-28,94.44,95.52,93.94,94.65,1272277
2024-03-29,94.65,95.21,94.21,95.14,1028175
2024-04-01,95.14,95.91,94.29,94.50,1231445
2024-04-02,94.50,96.08,94.16,95.53,1262844
2024-04-03,95.53,96.99,95.39,96.22,1292207
2024-04-04,96.22,96.54,95.47,96.24,1255399
2024-04-05,96.24,97.75,95.35,97.00,1210273
2024-04-08,97.00,98.42,96.48,97.90,1384911
2024-04-09,97.90,98.99,97.41,98.44,1559050
2024-04-10,98.44,100.45,97.51,99.57,1081714
2024-04-11,99.57,101.33,98.73,100.38,995994
2024-04-12,100.38,100.85,100.00,100.12,1068447
2024-04-15,100.12,100.80,98.93,99.72,1527918
2024-04-16,99.72,100.45,98.82,99.50,1000085
2024-04-17,99.50,101.95,99.24,100.98,1566752
2024-04-18,100.98,101.78,99.98,101.26,1482711
2024-04-19,101.26,101.73,100.38,100.93,1137381
2024-04-22,100.93,101.28,99.89,100.63,913638
2024-04-23,100.63,101.61,100.56,101.14,1132048
2024-04-24,101.14,102.30,101.02,101.76,1589558
2024-04-25,101.76,103.72,101.61,102.72,1085894
2024-04-26,102.72,103.53,101.47,101.78,990688
2024-04-29,101.78,102.71,100.88,101.72,1081026
2024-04-30,101.72,102.66,100.33,100.92,1390292
2024-05-01,100.92,101.03,99.22,99.92,1197721
2024-05-02,99.92,100.86,98.18,98.82,1461140
2024-05-03,98.82,99.67,97.59,97.70,1503942
2024-05-06,97.70,98.06,96.83,97.40,1548668
2024-05-07,97.40,97.56,96.07,96.60,1066905
2024-05-08,96.60,96.80,95.30,95.40,1041237
2024-05-09,95.40,95.72,93.89,94.62,1102972
2024-05-10,94.62,94.83,93.89,94.24,912714
2024-05-13,94.24,94.30,92.57,93.26,1285734
2024-05-14,93.26,93.73,91.26,92.13,974396
2024-05-15,92.13,92.80,91.65,92.37,1484229
2024-05-16,92.37,92.86,91.02,91.66,1587708
2024-05-17,91.66,92.43,90.18,90.83,1345183
2024-05-20,90.83,91.18,90.05,90.14,990873
2024-05-21,90.14,90.82,88.48,88.74,1014272
2024-05-22,88.74,89.49,86.63,87.40,1369380
2024-05-23,87.40,87.64,86.22,86.51,1221617
2024-05-24,86.51,86.92,85.13,85.39,1573250
2024-05-27,85.39,86.47,85.15,85.98,1575966
2024-05-28,85.98,86.32,85.20,85.25,1167138
2024-05-29,85.25,85.70,84.69,84.89,1253314
2024-05-30,84.89,85.15,83.51,83.62,1179657
2024-05-31,83.62,83.68,82.21,82.49,1062966
2024-06-03,82.49,82.96,81.86,82.50,1360280
2024-06-04,82.50,83.55,82.15,82.82,1128294
2024-06-05,82.82,83.89,82.21,83.73,1350253
2024-06-06,83.73,84.43,82.06,82.81,1339132
2024-06-07,82.81,84.01,82.66,83.32,1266630
2024-06-10,83.32,84.15,82.65,83.44,1478486
2024-06-11,83.44,84.53,82.86,83.77,1385328
2024-06-12,83.77,83.84,83.30,83.45,1152495
2024-06-13,83.45,84.15,82.44,82.93,1339436
2024-06-14,82.93,84.07,82.50,83.49,902320
2024-06-17,83.49,85.10,83.05,84.45,1274639
2024-06-18,84.45,85.28,83.82,85.19,1076535
2024-06-19,85.19,85.44,84.14,84.77,1043652
2024-06-20,84.77,86.58,84.33,85.74,1167792
2024-06-21,85.74,86.82,85.08,86.22,1331881
2024-06-24,86.22,87.17,86.05,87.06,1077758
2024-06-25,87.06,88.43,86.54,88.13,908728
2024-06-26,88.13,88.40,87.19,87.79,1384529
2024-06-27,87.79,89.04,87.32,88.75,1225263
2024-06-28,88.75,89.41,87.95,89.27,1039475
2024-07-01,89.27,91.73,89.21,90.88,1221279
2024-07-02,90.88,93.06,90.45,92.16,1088060
2024-07-03,92.16,93.04,91.86,92.09,1307030
2024-07-04,92.09,92.59,90.96,91.84,992823
2024-07-05,91.84,93.55,91.02,93.05,1392335
2024-07-08,93.05,93.89,92.45,92.92,917384
2024-07-09,92.92,93.41,91.80,92.25,1111365
2024-07-10,92.25,92.59,91.50,91.83,1488161
2024-07-11,91.83,92.53,90.28,91.05,984028
2024-07-12,91.05,92.92,90.22,92.24,1102883
2024-07-15,92.24,92.63,91.25,92.17,1312423
2024-07-16,92.17,92.59,91.72,92.01,933787
2024-07-17,92.01,92.79,90.93,91.22,1554912
2024-07-18,91.22,91.49,90.21,90.70,1032894
2024-07-19,90.70,91.56,89.58,90.38,1468373
2024-07-22,90.38,91.41,89.53,90.58,1284459
2024-07-23,90.58,90.99,89.90,90.90,1215602
2024-07-24,90.90,91.85,90.61,91.25,934283
2024-07-25,91.25,92.09,90.80,91.93,1140563
2024-07-26,91.93,92.62,90.28,91.18,1082118
2024-07-29,91.18,91.48,90.64,91.17,1176057
2024-07-30,91.17,91.36,89.84,90.06,1534171
2024-07-31,90.06,90.29,88.83,89.64,1597532
2024-08-01,89.64,89.81,88.89,89.10,963500
2024-08-02,89.10,89.22,88.07,88.31,1080850
2024-08-05,88.31,89.10,87.33,88.00,1188947
2024-08-06,88.00,88.48,86.99,87.35,1136742
2024-08-07,87.35,87.62,85.14,85.97,988111
2024-08-08,85.97,86.53,84.78,85.53,1051174
2024-08-09,85.53,85.77,84.26,84.62,1212100
2024-08-12,84.62,85.86,83.88,85.13,915267
2024-08-13,85.13,85.75,83.04,83.79,1231287
2024-08-14,83.79,83.83,83.26,83.61,1548779
2024-08-15,83.61,84.67,82.80,83.95,1073925
2024-08-16,83.95,84.11,82.43,82.88,1377452
2024-08-19,82.88,84.14,82.33,83.52,1435360
2024-08-20,83.52,84.00,83.18,83.25,1447609
2024-08-21,83.25,84.02,82.03,82.58,1112647
2024-08-22,82.58,82.82,81.22,81.75,1389007
2024-08-23,81.75,81.85,80.52,80.96,1308023
2024-08-26,80.96,81.17,80.26,80.76,907323
2024-08-27,80.76,81.16,79.68,80.46,1351202
2024-08-28,80.46,81.73,80.24,81.33,1072940
2024-08-29,81.33,83.00,81.05,82.41,915251
2024-08-30,82.41,83.21,82.04,82.64,1080079
2024-09-02,82.64,84.04,82.42,83.26,923868
2024-09-03,83.26,83.65,82.68,83.28,1038655
2024-09-04,83.28,84.89,82.84,84.25,1043653
2024-09-05,84.25,85.93,83.55,85.63,1061566
2024-09-06,85.63,86.29,85.25,85.53,1566348
2024-09-09,85.53,86.22,85.31,86.02,1191920
2024-09-10,86.02,87.72,85.86,86.90,1175421
2024-09-11,86.90,87.74,86.69,86.85,936288
2024-09-12,86.85,87.22,85.73,86.51,1518508
2024-09-13,86.51,88.44,85.70,87.57,1130469
2024-09-16,87.57,88.39,86.83,87.50,922325
2024-09-17,87.50,88.78,87.14,88.42,1132188
2024-09-18,88.42,88.47,88.02,88.30,1146026
2024-09-19,88.30,89.97,87.44,89.82,1045181
2024-09-20,89.82,90.80,89.07,90.06,1202714
2024-09-23,90.06,90.51,89.23,89.60,1543654
2024-09-24,89.60,89.95,88.61,89.41,921197
2024-09-25,89.41,90.39,88.72,89.66,928454
2024-09-26,89.66,89.76,88.23,89.05,1079911
2024-09-27,89.05,90.73,88.72,89.92,1090620
2024-09-30,89.92,91.77,89.65,91.19,1401645
2024-10-01,91.19,91.48,90.98,91.03,1428956
2024-10-02,91.03,92.72,90.17,92.12,916979
2024-10-03,92.12,92.58,90.77,91.65,1567737
2024-10-04,91.65,91.92,91.04,91.46,1245431
2024-10-07,91.46,92.61,90.72,92.40,1416941
2024-10-08,92.40,93.78,91.82,93.05,1129459
2024-10-09,93.05,93.42,91.80,92.53,955310
2024-10-10,92.53,93.24,91.42,91.68,945313
2024-10-11,91.68,92.21,90.10,90.42,1586179
2024-10-14,90.42,91.88,90.15,90.98,958857
2024-10-15,90.98,91.46,89.12,89.78,1212874
2024-10-16,89.78,90.18,88.28,88.84,1371876
2024-10-17,88.84,89.74,88.24,88.98,984815
2024-10-18,88.98,89.59,88.46,89.29,1161079
2024-10-21,89.29,89.58,89.04,89.36,1071738
2024-10-22,89.36,90.16,87.63,88.16,1128436
2024-10-23,88.16,89.03,87.01,87.47,1061966
2024-10-24,87.47,88.25,86.61,87.66,971632
2024-10-25,87.66,88.38,86.40,87.14,1540062
2024-10-28,87.14,87.43,85.59,85.73,1032701
2024-10-29,85.73,86.80,84.93,86.28,1160565
2024-10-30,86.28,87.04,86.02,86.63,1444443
2024-10-31,86.63,87.30,86.09,87.17,1333963
2024-11-01,87.17,87.52,86.07,86.23,1042783
2024-11-04,86.23,86.76,84.84,85.41,1042409
2024-11-05,85.41,85.72,83.56,84.14,1029601
2024-11-06,84.14,84.35,82.88,83.55,1283631
2024-11-07,83.55,83.67,82.16,82.51,1285096
2024-11-08,82.51,82.78,82.34,82.67,1386784
2024-11-11,82.67,82.93,82.14,82.43,1567232
2024-11-12,82.43,82.91,81.73,82.05,1191511
2024-11-13,82.05,83.64,81.72,82.81,1038041
2024-11-14,82.81,83.57,82.77,83.37,1531141
2024-11-15,83.37,84.06,83.00,83.37,1517986
2024-11-18,83.37,83.68,83.32,83.51,1286083
2024-11-19,83.51,84.82,83.39,84.05,1335536
2024-11-20,84.05,84.55,83.89,84.11,1098306
2024-11-21,84.11,85.30,83.98,84.51,1243356
2024-11-22,84.51,86.37,84.31,85.54,988655
2024-11-25,85.54,87.75,85.10,86.90,937362
2024-11-26,86.90,88.65,86.11,88.28,1334240
2024-11-27,88.28,89.68,87.58,89.50,1055452
2024-11-28,89.50,90.62,88.75,89.86,1028075
2024-11-29,89.86,90.24,89.35,89.83,1168503
2024-12-02,89.83,90.09,88.96,89.62,1528106
```

### scripts/backtest_strategy.py

```python
#!/usr/bin/env python3
"""
Backtest long-only stock strategies from OHLCV CSV data.

The script avoids look-ahead bias by generating a signal on bar t and
executing entries/exits at bar t+1 open.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from dataclasses import asdict, dataclass
from datetime import date, datetime
from pathlib import Path
from statistics import mean, stdev
from typing import Dict, List, Optional, Sequence, Tuple

TRADING_DAYS_PER_YEAR = 252


@dataclass
class Candle:
    date: date
    open_price: float
    high: float
    low: float
    close: float
    volume: float


@dataclass
class Trade:
    entry_date: str
    exit_date: str
    entry_price: float
    exit_price: float
    return_pct: float
    pnl: float
    holding_days: int


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Backtest long-only stock strategies from OHLCV CSV data.",
    )
    parser.add_argument("--csv", required=True, help="Path to OHLCV CSV file.")
    parser.add_argument(
        "--strategy",
        default="sma-crossover",
        choices=["sma-crossover", "rsi-reversion", "breakout"],
        help="Strategy preset to run.",
    )
    parser.add_argument(
        "--initial-capital",
        type=float,
        default=100000.0,
        help="Initial portfolio value.",
    )
    parser.add_argument(
        "--commission-bps",
        type=float,
        default=5.0,
        help="Commission in basis points per side.",
    )
    parser.add_argument(
        "--slippage-bps",
        type=float,
        default=2.0,
        help="Slippage in basis points per side.",
    )
    parser.add_argument(
        "--risk-free-rate",
        type=float,
        default=0.02,
        help="Annual risk-free rate for Sharpe ratio (e.g. 0.02).",
    )

    parser.add_argument("--fast-window", type=int, default=20)
    parser.add_argument("--slow-window", type=int, default=60)
    parser.add_argument("--rsi-period", type=int, default=14)
    parser.add_argument("--rsi-entry", type=float, default=30.0)
    parser.add_argument("--rsi-exit", type=float, default=55.0)
    parser.add_argument("--lookback", type=int, default=20)

    parser.add_argument(
        "--output-json",
        help="Optional path to write full JSON result.",
    )
    parser.add_argument(
        "--output-trades",
        help="Optional path to write trade log CSV.",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Skip human-readable summary and print JSON only.",
    )
    return parser.parse_args()


def normalize_header(name: str) -> str:
    return "".join(ch.lower() for ch in name if ch.isalnum())


def parse_date(raw: str) -> date:
    text = raw.strip()
    if not text:
        raise ValueError("empty date")
    try:
        return datetime.fromisoformat(text.replace("Z", "+00:00")).date()
    except ValueError:
        pass
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%m/%d/%Y", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"unsupported date format: {raw}")


def parse_float(raw: str, field_name: str, line_no: int) -> float:
    text = (raw or "").strip()
    if text == "":
        raise ValueError(f"line {line_no}: missing {field_name}")
    try:
        return float(text.replace(",", ""))
    except ValueError as exc:
        raise ValueError(f"line {line_no}: invalid {field_name} value '{raw}'") from exc


def resolve_columns(fieldnames: Sequence[str]) -> Dict[str, str]:
    normalized = {normalize_header(name): name for name in fieldnames}
    aliases = {
        "date": ("date", "datetime", "timestamp", "time"),
        "open": ("open", "openprice", "o"),
        "high": ("high", "highprice", "h"),
        "low": ("low", "lowprice", "l"),
        "close": ("close", "adjclose", "adjustedclose", "c"),
        "volume": ("volume", "vol", "v"),
    }

    resolved: Dict[str, str] = {}
    for canonical, candidates in aliases.items():
        for candidate in candidates:
            if candidate in normalized:
                resolved[canonical] = normalized[candidate]
                break
    if "date" not in resolved or "close" not in resolved:
        raise ValueError("CSV must include Date and Close columns.")
    return resolved


def load_candles(csv_path: Path) -> List[Candle]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    with csv_path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV is missing headers.")
        columns = resolve_columns(reader.fieldnames)

        deduped: Dict[date, Candle] = {}
        for line_no, row in enumerate(reader, start=2):
            date_value = parse_date(row[columns["date"]])
            close = parse_float(row[columns["close"]], "close", line_no)
            open_value = close
            high = close
            low = close
            volume = 0.0
            if "open" in columns and row.get(columns["open"], "").strip():
                open_value = parse_float(row[columns["open"]], "open", line_no)
            if "high" in columns and row.get(columns["high"], "").strip():
                high = parse_float(row[columns["high"]], "high", line_no)
            if "low" in columns and row.get(columns["low"], "").strip():
                low = parse_float(row[columns["low"]], "low", line_no)
            if "volume" in columns and row.get(columns["volume"], "").strip():
                volume = parse_float(row[columns["volume"]], "volume", line_no)
            deduped[date_value] = Candle(
                date=date_value,
                open_price=open_value,
                high=high,
                low=low,
                close=close,
                volume=volume,
            )

    candles = [deduped[key] for key in sorted(deduped)]
    if len(candles) < 3:
        raise ValueError("Need at least 3 rows of OHLCV data for backtesting.")
    return candles


def rolling_sma(values: Sequence[float], window: int) -> List[Optional[float]]:
    if window <= 0:
        raise ValueError("SMA window must be > 0.")
    result: List[Optional[float]] = [None] * len(values)
    running_sum = 0.0
    for idx, value in enumerate(values):
        running_sum += value
        if idx >= window:
            running_sum -= values[idx - window]
        if idx >= window - 1:
            result[idx] = running_sum / window
    return result


def rolling_rsi(values: Sequence[float], period: int) -> List[Optional[float]]:
    if period <= 0:
        raise ValueError("RSI period must be > 0.")
    result: List[Optional[float]] = [None] * len(values)
    if len(values) <= period:
        return result

    gains: List[float] = []
    losses: List[float] = []
    for idx in range(1, period + 1):
        delta = values[idx] - values[idx - 1]
        gains.append(max(delta, 0.0))
        losses.append(max(-delta, 0.0))

    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period
    result[period] = 100.0 if avg_loss == 0 else 100.0 - (100.0 / (1.0 + (avg_gain / avg_loss)))

    for idx in range(period + 1, len(values)):
        delta = values[idx] - values[idx - 1]
        gain = max(delta, 0.0)
        loss = max(-delta, 0.0)
        avg_gain = ((avg_gain * (period - 1)) + gain) / period
        avg_loss = ((avg_loss * (period - 1)) + loss) / period
        result[idx] = 100.0 if avg_loss == 0 else 100.0 - (100.0 / (1.0 + (avg_gain / avg_loss)))

    return result


def round_or_none(value: Optional[float], digits: int = 4) -> Optional[float]:
    if value is None:
        return None
    return round(value, digits)


def choose_target_position(
    *,
    strategy: str,
    index: int,
    in_position: bool,
    closes: Sequence[float],
    highs: Sequence[float],
    lows: Sequence[float],
    fast_sma: Sequence[Optional[float]],
    slow_sma: Sequence[Optional[float]],
    rsi_values: Sequence[Optional[float]],
    args: argparse.Namespace,
) -> bool:
    if strategy == "sma-crossover":
        fast = fast_sma[index]
        slow = slow_sma[index]
        if fast is None or slow is None:
            return in_position
        return fast > slow

    if strategy == "rsi-reversion":
        rsi_value = rsi_values[index]
        if rsi_value is None:
            return in_position
        if not in_position and rsi_value <= args.rsi_entry:
            return True
        if in_position and rsi_value >= args.rsi_exit:
            return False
        return in_position

    lookback = args.lookback
    if index < lookback:
        return in_position
    highest_recent = max(highs[index - lookback : index])
    lowest_recent = min(lows[index - lookback : index])
    close_value = closes[index]
    if not in_position and close_value > highest_recent:
        return True
    if in_position and close_value < lowest_recent:
        return False
    return in_position


def calc_max_drawdown(equity_values: Sequence[float]) -> float:
    peak = equity_values[0]
    worst = 0.0
    for equity in equity_values:
        if equity > peak:
            peak = equity
        if peak <= 0:
            continue
        drawdown = (equity / peak) - 1.0
        if drawdown < worst:
            worst = drawdown
    return abs(worst)


def calc_sharpe_ratio(daily_returns: Sequence[float], risk_free_rate: float) -> float:
    if len(daily_returns) < 2:
        return 0.0
    volatility = stdev(daily_returns)
    if volatility == 0:
        return 0.0
    excess_daily = mean(daily_returns) - (risk_free_rate / TRADING_DAYS_PER_YEAR)
    return (excess_daily / volatility) * math.sqrt(TRADING_DAYS_PER_YEAR)


def calc_cagr(initial_equity: float, final_equity: float, period_days: int) -> float:
    if period_days <= 0 or initial_equity <= 0 or final_equity <= 0:
        return -1.0
    years = period_days / 365.25
    if years <= 0:
        return -1.0
    return (final_equity / initial_equity) ** (1.0 / years) - 1.0


def write_trades_csv(path: Path, trades: Sequence[Trade]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "entry_date",
                "exit_date",
                "entry_price",
                "exit_price",
                "return_pct",
                "pnl",
                "holding_days",
            ],
        )
        writer.writeheader()
        for trade in trades:
            row = asdict(trade)
            row["entry_price"] = round(trade.entry_price, 6)
            row["exit_price"] = round(trade.exit_price, 6)
            row["return_pct"] = round(trade.return_pct, 4)
            row["pnl"] = round(trade.pnl, 4)
            writer.writerow(row)


def run_backtest(candles: Sequence[Candle], args: argparse.Namespace) -> Tuple[dict, List[Trade]]:
    commission = max(args.commission_bps, 0.0) / 10000.0
    slippage = max(args.slippage_bps, 0.0) / 10000.0
    cash = args.initial_capital
    shares = 0.0
    in_position = False
    entry_date: Optional[date] = None
    entry_price = 0.0
    entry_cost_basis = 0.0
    trades: List[Trade] = []
    days_in_market = 0

    closes = [candle.close for candle in candles]
    highs = [candle.high for candle in candles]
    lows = [candle.low for candle in candles]
    fast_sma = rolling_sma(closes, args.fast_window)
    slow_sma = rolling_sma(closes, args.slow_window)
    rsi_values = rolling_rsi(closes, args.rsi_period)

    equity_curve: List[Tuple[date, float]] = [(candles[0].date, cash)]

    for index in range(len(candles) - 1):
        target_position = choose_target_position(
            strategy=args.strategy,
            index=index,
            in_position=in_position,
            closes=closes,
            highs=highs,
            lows=lows,
            fast_sma=fast_sma,
            slow_sma=slow_sma,
            rsi_values=rsi_values,
            args=args,
        )

        next_candle = candles[index + 1]

        if not in_position and target_position:
            entry_exec = next_candle.open_price * (1.0 + slippage)
            unit_cost = entry_exec * (1.0 + commission)
            if unit_cost > 0:
                shares = cash / unit_cost
                fee = shares * entry_exec * commission
                notional = shares * entry_exec
                entry_cost_basis = notional + fee
                cash -= entry_cost_basis
                cash = max(cash, 0.0)
                in_position = True
                entry_date = next_candle.date
                entry_price = entry_exec

        elif in_position and not target_position:
            exit_exec = next_candle.open_price * (1.0 - slippage)
            gross = shares * exit_exec
            fee = gross * commission
            proceeds = gross - fee
            cash += proceeds
            trade_return = 0.0 if entry_cost_basis <= 0 else (proceeds / entry_cost_basis) - 1.0
            assert entry_date is not None
            trades.append(
                Trade(
                    entry_date=entry_date.isoformat(),
                    exit_date=next_candle.date.isoformat(),
                    entry_price=entry_price,
                    exit_price=exit_exec,
                    return_pct=trade_return * 100.0,
                    pnl=proceeds - entry_cost_basis,
                    holding_days=max((next_candle.date - entry_date).days, 1),
                )
            )
            shares = 0.0
            in_position = False
            entry_date = None
            entry_price = 0.0
            entry_cost_basis = 0.0

        equity = cash + (shares * next_candle.close if in_position else 0.0)
        if in_position:
            days_in_market += 1
        equity_curve.append((next_candle.date, equity))

    if in_position:
        last_candle = candles[-1]
        exit_exec = last_candle.close * (1.0 - slippage)
        gross = shares * exit_exec
        fee = gross * commission
        proceeds = gross - fee
        cash += proceeds
        trade_return = 0.0 if entry_cost_basis <= 0 else (proceeds / entry_cost_basis) - 1.0
        assert entry_date is not None
        trades.append(
            Trade(
                entry_date=entry_date.isoformat(),
                exit_date=last_candle.date.isoformat(),
                entry_price=entry_price,
                exit_price=exit_exec,
                return_pct=trade_return * 100.0,
                pnl=proceeds - entry_cost_basis,
                holding_days=max((last_candle.date - entry_date).days, 1),
            )
        )
        shares = 0.0
        in_position = False
        equity_curve[-1] = (last_candle.date, cash)

    equity_values = [item[1] for item in equity_curve]
    daily_returns = [
        (equity_values[idx] / equity_values[idx - 1]) - 1.0
        for idx in range(1, len(equity_values))
        if equity_values[idx - 1] > 0
    ]

    start_date = equity_curve[0][0]
    end_date = equity_curve[-1][0]
    period_days = max((end_date - start_date).days, 1)
    final_equity = equity_values[-1]
    total_return = (final_equity / args.initial_capital) - 1.0
    cagr = calc_cagr(args.initial_capital, final_equity, period_days)
    max_drawdown = calc_max_drawdown(equity_values)
    sharpe = calc_sharpe_ratio(daily_returns, args.risk_free_rate)
    wins = [trade.return_pct for trade in trades if trade.return_pct > 0]
    losses = [trade.return_pct for trade in trades if trade.return_pct <= 0]
    win_rate = (len(wins) / len(trades)) if trades else 0.0
    gross_win = sum(wins)
    gross_loss = abs(sum(losses))
    profit_factor: Optional[float]
    if gross_loss == 0:
        profit_factor = None
    else:
        profit_factor = gross_win / gross_loss
    expectancy = mean([trade.return_pct for trade in trades]) if trades else 0.0

    result = {
        "strategy": args.strategy,
        "period": {
            "start": start_date.isoformat(),
            "end": end_date.isoformat(),
            "bars": len(candles),
            "days": period_days,
        },
        "metrics": {
            "initial_capital": round(args.initial_capital, 2),
            "final_equity": round(final_equity, 2),
            "net_profit": round(final_equity - args.initial_capital, 2),
            "total_return_pct": round(total_return * 100.0, 4),
            "cagr_pct": round(cagr * 100.0, 4),
            "max_drawdown_pct": round(max_drawdown * 100.0, 4),
            "sharpe_ratio": round(sharpe, 4),
            "exposure_pct": round((days_in_market / max(len(candles) - 1, 1)) * 100.0, 4),
            "trade_count": len(trades),
            "win_rate_pct": round(win_rate * 100.0, 4),
            "avg_trade_return_pct": round(expectancy, 4),
            "avg_win_pct": round(mean(wins), 4) if wins else 0.0,
            "avg_loss_pct": round(mean(losses), 4) if losses else 0.0,
            "profit_factor": round_or_none(profit_factor, 4),
        },
        "config": {
            "commission_bps": args.commission_bps,
            "slippage_bps": args.slippage_bps,
            "risk_free_rate": args.risk_free_rate,
            "fast_window": args.fast_window,
            "slow_window": args.slow_window,
            "rsi_period": args.rsi_period,
            "rsi_entry": args.rsi_entry,
            "rsi_exit": args.rsi_exit,
            "lookback": args.lookback,
        },
        "trades": [asdict(trade) for trade in trades],
    }
    return result, trades


def print_summary(result: dict) -> None:
    metrics = result["metrics"]
    period = result["period"]
    print("Backtest Summary")
    print("================")
    print(f"Strategy: {result['strategy']}")
    print(f"Period:   {period['start']} -> {period['end']} ({period['bars']} bars)")
    print(f"Return:   {metrics['total_return_pct']}%")
    print(f"CAGR:     {metrics['cagr_pct']}%")
    print(f"MDD:      {metrics['max_drawdown_pct']}%")
    print(f"Sharpe:   {metrics['sharpe_ratio']}")
    print(f"Trades:   {metrics['trade_count']}")
    print(f"Win rate: {metrics['win_rate_pct']}%")
    print(f"P/L:      {metrics['net_profit']}")


def validate_args(args: argparse.Namespace) -> None:
    if args.initial_capital <= 0:
        raise ValueError("--initial-capital must be > 0.")
    if args.fast_window <= 0 or args.slow_window <= 0:
        raise ValueError("--fast-window and --slow-window must be > 0.")
    if args.fast_window >= args.slow_window:
        raise ValueError("--fast-window must be smaller than --slow-window.")
    if args.rsi_period <= 0:
        raise ValueError("--rsi-period must be > 0.")
    if not (0 <= args.rsi_entry <= 100 and 0 <= args.rsi_exit <= 100):
        raise ValueError("--rsi-entry and --rsi-exit must be between 0 and 100.")
    if args.rsi_entry >= args.rsi_exit:
        raise ValueError("--rsi-entry must be smaller than --rsi-exit.")
    if args.lookback <= 1:
        raise ValueError("--lookback must be > 1.")
    if args.commission_bps < 0 or args.slippage_bps < 0:
        raise ValueError("--commission-bps and --slippage-bps must be >= 0.")


def main() -> None:
    args = parse_args()
    validate_args(args)

    candles = load_candles(Path(args.csv))
    result, trades = run_backtest(candles, args)

    if args.output_json:
        output_json_path = Path(args.output_json)
        output_json_path.parent.mkdir(parents=True, exist_ok=True)
        output_json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    if args.output_trades:
        write_trades_csv(Path(args.output_trades), trades)

    if not args.quiet:
        print_summary(result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/check_openclaw_status.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SLUG="${1:-stock-strategy-backtester}"
ATTEMPTS="${2:-12}"
SLEEP_SECONDS="${3:-30}"

for ((i=1; i<=ATTEMPTS; i++)); do
  echo "[${i}/${ATTEMPTS}] Checking ${SLUG}..."
  OUTPUT="$(clawhub inspect "${SLUG}" 2>&1 || true)"
  echo "${OUTPUT}"
  if [[ "${OUTPUT}" != *"hidden while security scan is pending"* ]] && [[ "${OUTPUT}" != *"Error:"* ]]; then
    echo "Status looks ready."
    exit 0
  fi
  if [[ "${i}" -lt "${ATTEMPTS}" ]]; then
    sleep "${SLEEP_SECONDS}"
  fi
done

echo "Still pending or inaccessible after ${ATTEMPTS} checks."
exit 1

```

### scripts/publish_openclaw.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

SLUG="${OPENCLAW_SKILL_SLUG:-stock-strategy-backtester}"
VERSION="${1:-1.0.0}"
CHANGELOG="${2:-Initial release: stock strategy backtesting with win-rate and return analytics.}"

if ! command -v clawhub >/dev/null 2>&1; then
  echo "clawhub CLI not found."
  echo "Install: npm install -g clawhub"
  exit 1
fi

echo "Publishing ${SLUG}@${VERSION} from ${SKILL_DIR}"
if ! clawhub whoami >/dev/null 2>&1; then
  clawhub login
fi
clawhub publish "${SKILL_DIR}" \
  --slug "${SLUG}" \
  --version "${VERSION}" \
  --tags "latest,stocks,quant,backtest" \
  --changelog "${CHANGELOG}"
```

### scripts/publish_with_retry.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PUBLISH_SCRIPT="${SCRIPT_DIR}/publish_openclaw.sh"

VERSION="${1:-1.0.1}"
CHANGELOG="${2:-Add A/B marketplace copy variants and Chinese listing text for conversion optimization.}"
MAX_RETRIES="${3:-8}"
SLEEP_SECONDS="${4:-45}"

for ((i=1; i<=MAX_RETRIES; i++)); do
  echo "[${i}/${MAX_RETRIES}] Publishing version ${VERSION}..."
  OUTPUT="$(bash "${PUBLISH_SCRIPT}" "${VERSION}" "${CHANGELOG}" 2>&1 || true)"
  echo "${OUTPUT}"

  if [[ "${OUTPUT}" == *"Published stock-strategy-backtester@${VERSION}"* ]]; then
    echo "Publish succeeded."
    exit 0
  fi

  if [[ "${OUTPUT}" == *"Rate limit exceeded"* ]]; then
    if [[ "${i}" -lt "${MAX_RETRIES}" ]]; then
      echo "Rate limited, waiting ${SLEEP_SECONDS}s before retry..."
      sleep "${SLEEP_SECONDS}"
      continue
    fi
  fi

  echo "Publish failed with non-retryable output."
  exit 1
done

echo "Publish retries exhausted."
exit 1

```

