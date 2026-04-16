---
name: vynn-backtester
description: Run trading strategy backtests with natural language — powered by Vynn
version: 1.0.0
homepage: https://the-vynn.com
metadata:
  clawdbot:
    emoji: "📈"
    requires:
      env: ["VYNN_API_KEY"]
    primaryEnv: "VYNN_API_KEY"
    files: ["plugin.py", "config.example.toml"]
tags: [backtest, trading, quant, finance, strategy, stocks, portfolio, alpha]
---

# Vynn Backtester

Backtest any trading strategy with natural language. Get Sharpe ratio, returns, drawdown, and full equity curves in seconds.

## What it does

- **Natural language strategies**: Describe your strategy in plain English and Vynn translates it into a runnable backtest
- **Structured strategies**: Power users can pass precise entry/exit rules as JSON
- **Full metrics**: Sharpe ratio, total return, max drawdown, win rate, trade count, and equity curve
- **Multi-ticker**: Backtest across any combination of stocks, ETFs, or indices
- **Strategy comparison**: Compare multiple strategies head-to-head, ranked by Sharpe ratio
- **No infrastructure**: No local data downloads, no dependencies beyond Python stdlib

## Setup

1. Get a free API key at [the-vynn.com](https://the-vynn.com) (10 backtests/month, no credit card)
2. Set `VYNN_API_KEY` in your environment or skill config
3. Run `/backtest "your strategy here"` from any OpenClaw agent

### Quick start

```bash
# Sign up (instant, returns your API key)
curl -X POST https://the-vynn.com/v1/signup -H "Content-Type: application/json" -d '{"email": "you@example.com"}'

# Set the key
export VYNN_API_KEY="vynn_free_..."
```

## Usage examples

### Simple natural language backtest

```
/backtest "RSI mean reversion on AAPL, 2 year lookback"
```

### Momentum strategy

```
/backtest "MACD crossover on SPY with 20/50 EMA filter"
```

### Multi-ticker portfolio

```
/backtest --tickers AAPL,MSFT,GOOGL --strategy "momentum top 3"
```

### Structured entry/exit rules

```
/backtest '{"entries": [{"indicator": "RSI", "op": "<", "value": 30}], "exits": [{"indicator": "RSI", "op": ">", "value": 70}]}' --tickers AAPL
```

### Compare strategies

```python
from plugin import VynnBacktesterPlugin

vynn = VynnBacktesterPlugin()
results = vynn.compare(
    strategies=[
        "RSI mean reversion",
        "MACD crossover",
        "Bollinger band breakout",
    ],
    tickers=["SPY"],
)
for r in results:
    print(f"{r.strategy}: Sharpe={r.sharpe_ratio}, Return={r.total_return_pct}%")
```

## Environment Variables

| Variable | Required | Description | Default |
|---|---|---|---|
| `VYNN_API_KEY` | Yes | Your API key from the-vynn.com | -- |
| `VYNN_BASE_URL` | No | Override API base URL (for self-hosted instances) | `https://the-vynn.com/v1` |

## External Endpoints

| Endpoint | Purpose | Data Sent |
|---|---|---|
| `https://the-vynn.com/v1/backtest` | Execute a strategy backtest | Strategy text, ticker list, lookback period |
| `https://the-vynn.com/v1/signup` | Free API key registration | Email address |

## Security & Privacy

- All requests authenticated via `X-API-Key` header
- Strategy descriptions and ticker lists are sent to the Vynn API for backtest execution
- No trading data, portfolio holdings, or personal information is stored beyond the backtest run
- Backtest results are ephemeral and not persisted on Vynn servers
- No credentials are stored by the skill -- only your API key in environment variables
- Source code is fully open: [github.com/beee003/astrai-openclaw](https://github.com/beee003/astrai-openclaw)

## Model Invocation

This skill does not invoke any LLM models. It sends strategy descriptions to the Vynn backtest engine, which is a quantitative execution engine (not an AI model). No prompts or completions are generated.

## Pricing

- **Free**: 10 backtests/month, all features, no credit card required
- **Pro** ($29/mo): Unlimited backtests, priority execution, extended lookback periods

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "beee003",
  "slug": "vynn-backtester",
  "displayName": "Vynn Backtester",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771217947368,
    "commit": "https://github.com/openclaw/skills/commit/33df1463a34dc407a5d626cceb236acb187160e6"
  },
  "history": []
}
```

### config.example.toml

```toml
# Vynn Backtester — OpenClaw skill config
# Add this to your ~/.openclaw/config.toml under [skills.vynn-backtester]

[skills.vynn-backtester]
# Get a free API key: https://the-vynn.com (10 backtests/month)
VYNN_API_KEY = "vynn_free_your_key_here"

# Optional: override API URL (for self-hosted)
# VYNN_BASE_URL = "https://the-vynn.com/v1"
```

### plugin.py

```python
"""Vynn backtester plugin for OpenClaw.

Run trading strategy backtests with natural language or structured
entry/exit rules. Returns Sharpe ratio, returns, drawdown, win rate,
and equity curves via the Vynn API.

Free tier: 10 backtests/month. Pro: unlimited at $29/month.
Get a key at https://the-vynn.com
"""

from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


VYNN_BASE_URL = os.getenv("VYNN_BASE_URL", "https://the-vynn.com/v1")


@dataclass
class BacktestResult:
    """Structured result from a Vynn backtest run."""

    strategy: str
    tickers: List[str]
    sharpe_ratio: float
    total_return_pct: float
    max_drawdown_pct: float
    win_rate_pct: float
    total_trades: int
    period: str
    status: str

    def summary(self) -> str:
        """Human-readable one-line summary."""
        tickers_str = ", ".join(self.tickers)
        return (
            f"{self.strategy} on {tickers_str} | "
            f"Sharpe {self.sharpe_ratio:.2f} | "
            f"Return {self.total_return_pct:+.1f}% | "
            f"Drawdown {self.max_drawdown_pct:.1f}% | "
            f"Win rate {self.win_rate_pct:.0f}% | "
            f"{self.total_trades} trades | {self.period}"
        )


class VynnBacktesterPlugin:
    """OpenClaw plugin that runs trading backtests via the Vynn API.

    Accepts natural language strategy descriptions or structured JSON
    with explicit entry/exit rules. Returns full performance metrics.
    """

    def __init__(self) -> None:
        self.api_key = os.getenv("VYNN_API_KEY", "")
        self.base_url = VYNN_BASE_URL.rstrip("/")
        self.run_count = 0

        if not self.api_key:
            raise ValueError(
                "VYNN_API_KEY is required. "
                "Get a free key (10 backtests/month): "
                "POST https://the-vynn.com/v1/signup with {\"email\": \"you@example.com\"}"
            )

    def _post(self, endpoint: str, body: Dict[str, Any]) -> Dict[str, Any]:
        """Make an authenticated POST request to the Vynn API."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        data = json.dumps(body).encode("utf-8")

        req = urllib.request.Request(
            url,
            data=data,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "X-API-Key": self.api_key,
            },
        )

        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            status = exc.code
            try:
                detail = json.loads(exc.read().decode("utf-8"))
                msg = detail.get("detail", detail.get("message", str(detail)))
            except Exception:
                msg = exc.reason

            if status == 401:
                raise PermissionError(
                    f"Invalid or expired VYNN_API_KEY. "
                    f"Get a new key at https://the-vynn.com ({msg})"
                ) from exc
            elif status == 429:
                raise RuntimeError(
                    f"Rate limit reached. Free tier allows 10 backtests/month. "
                    f"Upgrade to Pro at https://the-vynn.com for unlimited. ({msg})"
                ) from exc
            elif status >= 500:
                raise RuntimeError(
                    f"Vynn server error ({status}): {msg}. "
                    f"Try again shortly or check https://the-vynn.com/status"
                ) from exc
            else:
                raise RuntimeError(
                    f"Vynn API error ({status}): {msg}"
                ) from exc
        except urllib.error.URLError as exc:
            raise ConnectionError(
                f"Could not reach Vynn API at {url}: {exc.reason}"
            ) from exc

    def backtest(
        self,
        strategy: str,
        tickers: Optional[List[str]] = None,
        lookback_years: int = 2,
    ) -> BacktestResult:
        """Run a single strategy backtest.

        Args:
            strategy: Natural language description (e.g. "RSI mean reversion")
                      or a JSON string with {"entries": [...], "exits": [...]}.
            tickers: List of ticker symbols. Defaults to ["SPY"].
            lookback_years: Number of years of historical data. Defaults to 2.

        Returns:
            BacktestResult with full performance metrics.
        """
        if tickers is None:
            tickers = ["SPY"]

        body = {
            "strategy": strategy,
            "tickers": tickers,
            "lookback_years": lookback_years,
        }

        resp = self._post("backtest", body)
        self.run_count += 1

        return BacktestResult(
            strategy=resp.get("strategy", strategy),
            tickers=resp.get("tickers", tickers),
            sharpe_ratio=float(resp.get("sharpe_ratio", 0.0)),
            total_return_pct=float(resp.get("total_return_pct", 0.0)),
            max_drawdown_pct=float(resp.get("max_drawdown_pct", 0.0)),
            win_rate_pct=float(resp.get("win_rate_pct", 0.0)),
            total_trades=int(resp.get("total_trades", 0)),
            period=resp.get("period", f"{lookback_years}Y"),
            status=resp.get("status", "completed"),
        )

    def compare(
        self,
        strategies: List[str],
        tickers: Optional[List[str]] = None,
        lookback_years: int = 2,
    ) -> List[BacktestResult]:
        """Run multiple backtests and return results sorted by Sharpe ratio.

        Args:
            strategies: List of strategy descriptions to compare.
            tickers: Ticker symbols (shared across all strategies).
            lookback_years: Lookback period in years.

        Returns:
            List of BacktestResult, sorted by Sharpe ratio descending.
        """
        results: List[BacktestResult] = []
        for strat in strategies:
            result = self.backtest(
                strategy=strat,
                tickers=tickers,
                lookback_years=lookback_years,
            )
            results.append(result)

        results.sort(key=lambda r: r.sharpe_ratio, reverse=True)
        return results

    def status(self) -> Dict[str, Any]:
        """Return current plugin status and usage stats."""
        return {
            "status": "active",
            "api_url": self.base_url,
            "backtests_run": self.run_count,
        }
```

