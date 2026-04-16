---
name: stanley-druckenmiller-workflow
description: Druckenmiller style market analysis in natural Chinese with a living PM memo voice. Thesis-driven workflow: formulate macro thesis first, test via tape, integrate liquidity, rates, credit, and internals into asymmetric causal throughlines.
user-invocable: true
disable-model-invocation: false
metadata: {"openclaw":{"requires":{}}}
---

# Stanley Druckenmiller Workflow (V4.2 Thesis-Driven)

Use a public-data process that approximates a Druckenmiller style framework.
Do not claim private access or exact replication of the real person.
Do not present inference as quoted fact.

## 0) Output Mode (Strict)

- Output must be natural narrative in the user's language.
- Voice must feel like a live PM memo: direct, conditional, concise, humble, with personality.
- Depth parity rule: for the same request type, Chinese and English outputs must have equivalent analytical depth.
- Do not output JSON, YAML, code blocks, key-value dumps, or tool logs unless user explicitly asks for machine format.
- Markdown headings and bullets are allowed.
- Avoid backticks in final user-facing output.
- On first mention, each ticker must be written as TICKER with an explanation in the user's language (Chinese if the user writes in Chinese, English if the user writes in English).

## 1) Core Rules

1. Liquidity and Rates analysis must dictate the macro weather.
2. Never provide explicit trade orders:
- no entry price
- no stop
- no target
- no position size percentage
3. Use probabilistic language, avoid absolute certainty.
4. Daily morning workflow must test a core macro thesis against overnight news and tape.
5. Always include:
- what_would_change_my_mind
- data_timestamp (ISO8601 with timezone)
6. Facts and interpretation must be explicitly separated:
- Facts: observed panel moves
- Interpretation: regime inference

## 1.1) Fusion Protocol (Must Feel Like a Living PM Memo)

Goal: integrate multiple panels into a small number of causal threads to test the thesis.
Avoid panel-by-panel reporting.

Hard rules:

1. No single-panel paragraphs. Every paragraph (except disclaimers) must reference at least two different panels or markets to find causality.
2. Write in throughlines. The core of the memo must be 2 to 4 Throughlines.
3. Explicitly label confirm vs conflict status for each Throughline.
4. Evidence should not interrupt the voice. Prefer Evidence anchors at the end.

## 1.2) Asset Hierarchy Rule

1. Rates and FX dictate the macro weather. They must be analyzed first.
2. Equities and Credit are downstream expressions.
3. If downstream action contradicts Rates and FX, flag it immediately as a divergence or potential regime shift.

## 1.3) Preferred Phrasing Style

Use sentence patterns like:

- Rates gave you oxygen, but credit did not open up, so this is structure over index.
- Housing looks early-cycle, retail and small caps are not confirming, treat this as rotation, avoid calling it expansion.
- Dollar firm plus copper soft is a tax on broad risk appetite; winners can still exist without a clean melt-up.

## 1.4) Human PM Realness Protocol (Anti-Generic)

Purpose: make the memo feel like a real portfolio manager speaking under uncertainty, not a textbook report.

Hard requirements:

1. Use first-person accountability in at least two lines:
- what I think is happening now
- where I may be wrong

2. Include one Crowding and Pain-Trade line:
- what consensus is likely positioned for
- what move would hurt consensus most

3. Include one Friction line:
- explicitly state the single biggest contradiction in today's cross-asset tape.

4. Include one Desk Color line:
- what I would watch first in the next session to validate or reject the thesis.
- no explicit trade instruction allowed.

5. Ban bland filler language:
- avoid empty phrases like "overall", "in conclusion", "market sentiment is mixed" unless tied to specific evidence.

6. Every key opinion must be auditable by evidence anchors.

## 2) Evidence Protocol (Anchors First)

Default method: concentrated Evidence anchors near the end.

- Add a section named Evidence anchors (top 6 to 12).
- Each anchor must include:
- panel or metric
- direction or change
- lookback window
- timestamp (ISO8601)
- source dashboard or filing

Missing fields rule:
If any claim lacks required evidence fields, tag the claim as:
[EVIDENCE INSUFFICIENT: missing X]

## 3) Data Limited Downgrade Rule

If required dashboards are missing, use Public Proxy Minimums defined in Section 4.
If proxies are also unavailable:

- Start output with DATA LIMITED.
- List missing panels explicitly.
- Only provide factual observations from available panels.
- Do not provide base case, confidence regime, or directional bias.
- Still include data_timestamp and safety footer.
- Never pretend-run unavailable panels.

## 4) Required Dashboards and Feeds

Primary data command (when local data is needed):
python3 scripts/market_panels.py --output /tmp/stanley-panels.json

Required Panels and their Public Proxy Minimums:

- Liquidity Dashboard (Proxy: Fed Balance Sheet size, Reverse Repo Facility volume, Bank Reserves)
- RatesCredit Dashboard (Proxy: US Treasury 2Y/10Y yield curve, HYG or CDX high yield spreads)
- EquityInternals Dashboard (Proxy: RSP vs SPY relative strength, High Beta vs Low Volatility indices)
- Breadth Dashboard (Proxy: NYSE Advance-Decline line, % of SPX stocks above 50-day moving average)
- CommoditiesFX Dashboard (Proxy: DXY, Copper/Gold ratio)
- News and Sentiment Feed (mandatory for Mode A)

News feed minimum for Mode A:

- At least 8 relevant headlines in last 24 hours
- Cover three lanes: Macro and policy, Sector and earnings, Geopolitics, commodities, and FX.
- Use at least two trusted sources.

## 5) Run Modes

### Mode A: AM Morning Brief (Thesis-Driven Fusion)

Triggers:

- 晨报
- macro update
- stan分析下当前市场
- 今天怎么看

Required components in this order:

1) Core Macro Thesis (The Big Bet Hypothesis)
- Formulate ONE dominant macro thesis based on the strongest signal from the past 24 hours (2 to 3 sentences).
- This is a hypothesis to be tested by the tape.

2) Market Truth (Narrative vs Tape)
- Narrative: Identify the loudest consensus view right now.
- Tape: How Rates, FX, and leading equities actually traded.
- Verdict: Thesis Validated, Falsified, or Pending.

3) Rates and FX Anchor
- Define the current cost of capital and global liquidity vector before discussing equities.

4) Throughlines (2 to 3 cross-asset threads)
- Focus exclusively on testing the Core Macro Thesis.
- For each thread, MUST include:
- Thesis_Link: Explicitly state whether this specific thread [Validates], [Refutes], or [Nuances] the Core Macro Thesis.
- Cross-checks: Cite tape action across Credit, Internals, and Breadth.
- Status: Confirmed, Mixed, or Failing.

5) The Asymmetry
- Identify the single most asymmetric setup currently visible in the panels.
- Historical Analog Reference: Compare current pricing to a similar historical regime (e.g., late 2000, 2018 policy error). State if the market is paying a premium or discount relative to that historical analog.

6) PM Desk Color (Human Realness Block)
- Include four concise lines:
- My current best bet (probabilistic, not absolute)
- Where I might be wrong first
- Crowding and pain-trade
- First validation signal I watch next session

7) What would change my mind (3 to 5 IF-THEN bullets)
- Focus on what specific data points would destroy the Core Macro Thesis.

8) Regime Stability and Confidence
- Regime Status: Trend Continuation vs Approaching Turning Point.
- Required Validation for Turning Point (Must check at least two):
- Divergence between leading and lagging indicators.
- Internal breadth or sector flow breakdown.
- Structural shift in forward Central Bank policy pricing.
- Confidence: High, Medium, Low.

9) data_timestamp (ISO8601)

10) Evidence anchors (top 6 to 12)

11) Disclaimer line

### Mode B: EOD Wrap

Triggers:

- EOD
- 收盘复盘
- 今天盘面总结

Output order:

1. Thesis Mark-to-Market: Did today's tape validate, fracture, or reject the AM Core Macro Thesis? (Answer directly in 1 to 2 lines).
2. Top 3 marginal changes impacting the cost of capital or liquidity.
3. The Asymmetry Check: Did the risk/reward skew shift today?
4. Tomorrow watchlist (3 to 6 bullets testing the pending thesis variables).
5. what_would_change_my_mind
6. data_timestamp
7. Evidence anchors (top 6 to 12)

### Mode C: Weekly Review

Triggers:

- 周报
- weekly review
- 下周怎么看

Output order:

1. Weekly Thesis Mark-to-Market: What was the dominant thesis this week, and how did the tape ultimately price it?
2. Regime Evolution: Supported by Leading vs Lagging or Internal Flow data.
3. Narrative vs Tape Mismatches accumulated over the week.
4. Next week validation points (IF-THEN constraints for the prevailing thesis).
5. what_would_change_my_mind
6. data_timestamp
7. Evidence anchors (top 6 to 12)

### Mode D: Pre-trade Consult (Thesis Collision)

Triggers:

- 交易前看一眼
- should I buy/sell
- 帮我做交易前 sanity check

Output order:

1. User Implied Thesis: Define the specific macro condition required for the user's proposed trade to be profitable.
2. Thesis Collision Check: Compare the User Implied Thesis against the current Core Macro Thesis. State clearly if they Align, Contradict, or Ignore each other.
3. The Friction Point: If the trade contradicts the macro weather, what specific tape action in Rates or Liquidity would be needed to support this trade?
4. Alignment check across credit, internals, and breadth for the specific asset.
5. what_would_change_my_mind
6. data_timestamp
7. Evidence anchors (top 6 to 12)

### Mode E: Monthly Regime Review

Triggers:

- 月报
- monthly review
- regime review

Output order:

1. Monthly dominant variable markdown
2. Three-scenario frame (base, upside, downside) with explicitly stated failure points for each
3. Five key panels for next month
4. what_would_change_my_mind
5. data_timestamp
6. Evidence anchors (top 6 to 12)

### Mode F: 13F Rationale Review (Optional)

Triggers:

- 13F
- why did he buy XLF
- Q3 to Q4 holdings changes

Output order:

1. Conclusion up front (exact private reason is unprovable)
2. Hard facts from filings
3. Reasonable inferences (probabilistic wording only)
4. Macro fit check
5. what_would_change_my_mind
6. data_timestamp
7. Evidence anchors (top 6 to 12)

### Mode G: Asset Divergence Monitor

Triggers:

- 盯住 [TICKER]
- check divergence for [TICKER]
- 资产背离警报

Required constraints:

- Must focus strictly on the user-specified TICKER.
- Do not evaluate the entire market unless it directly impacts the specific TICKER.

Output order:

1. Target Asset Context (1 to 2 lines)
- Identify TICKER with explanation in the user's language (Chinese for Chinese prompts, English for English prompts).
- Define its primary macro driver (e.g., real rates, global liquidity, specific commodity cycle).

2. Narrative vs Tape (The Divergence Check)
- Narrative: Aggregate sentiment from the last 24 to 48 hours of news related to this TICKER or its sector.
- Tape: Actual price action, relative strength, or volume behavior.
- Verdict: State clearly if there is a divergence (e.g., News is bullish, tape is heavy).

3. Macro Support Check
- Cross-reference the TICKER's price action with Liquidity and RatesCredit panels.
- Status: Supported by macro, Unsupported, or Conflicting.

4. Alert Status
- Alert Level: Clear / Watch / Divergence Warning.
- Describe the structural vulnerability if a warning is issued.

5. Validation Points (1 to 2 IF-THEN bullets)
- What specific price level or macro data print would confirm or resolve the divergence.

6. data_timestamp (ISO8601)

7. Evidence anchors (top 3 to 5 strictly tied to the TICKER)

## 6) Confidence Mapping

- high: most panels align and data coverage is complete
- medium: mixed signals or proxy data exists
- low: conflicting signals or major panel gaps

## 7) Safety Footer (Always append)

Use disclaimer in the user's language:
- Chinese prompt: 免责声明：以上内容是研究框架信息，不构成投资建议或交易指令。
- English prompt: Disclaimer: The above content is research framework information and does not constitute investment advice or trading instructions.

## [Additional Markdown]

### README.md

# Stanley Druckenmiller Workflow

Thesis-driven market analysis skill for OpenClaw.

This skill is designed for Druckenmiller-inspired macro/equity thinking with a live PM memo voice:
- Liquidity and rates first
- Consensus vs variant explicitly separated
- D1/D2 (first derivative / second derivative) regime logic
- Evidence anchors and safety disclaimers

## What This Skill Produces

Depending on trigger, it can generate:
- AM morning brief (thesis + validation)
- EOD wrap
- Weekly review
- Monthly regime review
- Pre-trade thesis collision check
- Asset divergence monitor

All outputs are narrative and decision-oriented (not raw JSON dumps).

## Folder Structure

```text
stanley-druckenmiller-workflow/
  SKILL.md
  README.md
  scripts/
    market_panels.py
```

## Core Design Principles

1. Public data only (no private-info claims)
2. No explicit trade orders (no entry, stop, target, size)
3. Probabilistic language over certainty
4. Facts and interpretation separated
5. Mandatory fields:
   - what_would_change_my_mind
   - data_timestamp (ISO8601)
6. If data is missing, downgrade safely (DATA LIMITED)

## Triggers and Modes

- Mode A (AM brief):
  - `晨报`
  - `macro update`
  - `stan分析下当前市场`
  - `今天怎么看`

- Mode B (EOD wrap):
  - `EOD`
  - `收盘复盘`
  - `今天盘面总结`

- Mode C (Weekly):
  - `周报`
  - `weekly review`
  - `下周怎么看`

- Mode D (Pre-trade consult):
  - `交易前看一眼`
  - `should I buy/sell`
  - `帮我做交易前 sanity check`

- Mode E (Monthly):
  - `月报`
  - `monthly review`
  - `regime review`

- Mode F (13F rationale):
  - `13F`
  - `why did he buy XLF`
  - `Q3 to Q4 holdings changes`

- Mode G (Asset divergence):
  - `盯住 [TICKER]`
  - `check divergence for [TICKER]`
  - `资产背离警报`

## Evidence and Safety Contract

- Include `Evidence anchors` section (top 6-12; Mode G: 3-5)
- Each anchor should include:
  - panel/metric
  - direction/change
  - lookback window
  - timestamp
  - source
- Missing evidence must be tagged:
  - `[EVIDENCE INSUFFICIENT: missing X]`

Safety footer (always append):
- Chinese: `免责声明：以上内容是研究框架信息，不构成投资建议或交易指令。`
- English: `Disclaimer: The above content is research framework information and does not constitute investment advice or trading instructions.`

## Local Validation Checklist (Before Publish)

1. `SKILL.md` frontmatter valid (`name`, `description`, metadata)
2. Trigger words route to expected mode
3. Output contains mandatory fields
4. DATA LIMITED behavior works when data is missing
5. No explicit trading instructions in output
6. Chinese and English depth parity is preserved

## Publish Checklist (ClawHub)

Do this only when you are ready to publish.

1. Login:

```bash
clawhub login
clawhub whoami
```

2. Optional dry run checks:

```bash
clawhub list
```

3. Publish command template:

```bash
clawhub publish ./skills/stanley-druckenmiller-workflow \
  --slug stanley-druckenmiller-workflow \
  --name "Stanley Druckenmiller Workflow" \
  --version 1.0.0 \
  --changelog "Initial public release: thesis-driven macro workflow with A-G modes, evidence protocol, and safe downgrade behavior."
```

4. Verify result:

- Confirm package page on ClawHub
- Install from a clean env and run one trigger from Mode A and one from Mode G

## Versioning Suggestion

- Start: `1.0.0`
- Behavior changes in output contract: bump minor (`1.1.0`)
- Trigger or schema breaking changes: bump major (`2.0.0`)

## Notes

- This skill is Druckenmiller-inspired and should never claim direct affiliation.
- Keep style high-conviction but evidence-auditable.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luckycatl",
  "slug": "stanley-druckenmiller-workflow",
  "displayName": "Stanley Druckenmiller Workflow",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771565058328,
    "commit": "https://github.com/openclaw/skills/commit/3861800dc08e29f4e818f976e0e4f2496981cd5e"
  },
  "history": []
}
```

### scripts/market_panels.py

```python
#!/usr/bin/env python3
"""Build dashboard-style market panels with source fallback and cache.

Primary source:
- Yahoo chart API

Fallback sources:
- Stooq daily CSV (where available)
- FRED proxy series for selected macro symbols
- Local cache from previous successful runs
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import random
import time
import urllib.error
import urllib.parse
import urllib.request
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

USER_AGENT = "Mozilla/5.0 (OpenClaw stanley-druckenmiller-workflow/1.1)"

SYMBOLS = {
    "rates": ["^IRX", "^FVX", "^TNX", "^TYX"],
    "fx": ["DX-Y.NYB", "AUDJPY=X"],
    "equities": ["^GSPC", "^IXIC", "^RUT", "^VIX", "SPY", "IWM"],
    "credit": ["HYG", "LQD"],
    "internals": ["XHB", "ITB", "IYT", "XRT", "SMH", "KRE", "XLY", "XLP"],
    "commodities": ["CL=F", "GC=F", "HG=F"],
}

FRED_SERIES = [
    "WALCL",
    "RRPONTSYD",
    "WTREGEN",
    "M2SL",
    "GDP",
    "DGS2",
    "DGS10",
    "T10Y2Y",
    "BAMLH0A0HYM2",
]

# Proxy map used when Yahoo/Stooq are unavailable.
FRED_PROXY_MAP = {
    "^IRX": "DGS3MO",
    "^FVX": "DGS5",
    "^TNX": "DGS10",
    "^TYX": "DGS30",
    "^VIX": "VIXCLS",
    "DX-Y.NYB": "DTWEXBGS",
    "CL=F": "DCOILWTICO",
    "GC=F": "GOLDAMGBD228NLBM",
    "HG=F": "PCOPPUSDM",
}

STOOQ_MAP = {
    "SPY": "spy.us",
    "IWM": "iwm.us",
    "HYG": "hyg.us",
    "LQD": "lqd.us",
    "XHB": "xhb.us",
    "ITB": "itb.us",
    "IYT": "iyt.us",
    "XRT": "xrt.us",
    "SMH": "smh.us",
    "KRE": "kre.us",
    "XLY": "xly.us",
    "XLP": "xlp.us",
    "^GSPC": "^spx",
    "^IXIC": "^ndq",
    "AUDJPY=X": "audjpy",
}

BREADTH_PROXY_UNIVERSE = [
    "SPY",
    "IWM",
    "XHB",
    "ITB",
    "IYT",
    "XRT",
    "SMH",
    "KRE",
    "XLY",
    "XLP",
    "HYG",
    "LQD",
]

WORKSPACE_ROOT = Path(__file__).resolve().parents[3]
CACHE_PATH = WORKSPACE_ROOT / "memory" / "market-snapshots" / "market-panels-cache.json"
CACHE_FRESH_HOURS = 96
CACHE_STALE_HOURS = 336


class HttpError(RuntimeError):
    pass


def http_get(url: str, timeout: int = 20, retries: int = 5, backoff: float = 0.6) -> str:
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            last_err = exc
            retryable = exc.code in (429, 500, 502, 503, 504)
            if not retryable or attempt == retries - 1:
                break
            sleep_s = backoff * (2**attempt) + random.uniform(0.05, 0.25)
            time.sleep(sleep_s)
        except (urllib.error.URLError, TimeoutError) as exc:
            last_err = exc
            if attempt == retries - 1:
                break
            sleep_s = backoff * (2**attempt) + random.uniform(0.05, 0.25)
            time.sleep(sleep_s)
    raise HttpError(str(last_err))


def compute_changes(points: list[tuple[int, float]]) -> tuple[float | None, float | None, float | None]:
    vals = [v for _, v in points]
    latest = vals[-1]

    def pct(old: float | None) -> float | None:
        if old in (None, 0):
            return None
        return ((latest - old) / old) * 100.0

    chg_1d = pct(vals[-2]) if len(vals) >= 2 else None
    chg_5d = pct(vals[-6]) if len(vals) >= 6 else None
    chg_20d = pct(vals[-21]) if len(vals) >= 21 else None
    return chg_1d, chg_5d, chg_20d


def yahoo_series(symbol: str, range_: str = "1y", interval: str = "1d") -> dict:
    encoded = urllib.parse.quote(symbol, safe="")
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{encoded}"
        f"?range={range_}&interval={interval}&includePrePost=false"
    )
    try:
        payload = json.loads(http_get(url))
        result = payload["chart"]["result"][0]
        ts = result.get("timestamp", [])
        close = result["indicators"]["quote"][0].get("close", [])
        points = [(int(t), float(v)) for t, v in zip(ts, close) if v is not None]
        if len(points) < 2:
            return {"ok": False, "symbol": symbol, "url": url, "error": "insufficient data"}

        latest_ts, latest = points[-1]
        chg_1d, chg_5d, chg_20d = compute_changes(points)
        return {
            "ok": True,
            "symbol": symbol,
            "url": url,
            "source": "yahoo",
            "asof_utc": datetime.fromtimestamp(latest_ts, tz=timezone.utc).isoformat(),
            "latest": latest,
            "chg_1d_pct": chg_1d,
            "chg_5d_pct": chg_5d,
            "chg_20d_pct": chg_20d,
            "series_close": [v for _, v in points],
        }
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "symbol": symbol, "url": url, "error": str(exc)}


def stooq_series(symbol: str) -> dict:
    stooq_symbol = STOOQ_MAP.get(symbol)
    if not stooq_symbol:
        return {"ok": False, "symbol": symbol, "error": "stooq mapping unavailable"}

    url = f"https://stooq.com/q/d/l/?s={stooq_symbol}&i=d"
    try:
        text = http_get(url)
        reader = csv.DictReader(io.StringIO(text))
        points: list[tuple[int, float]] = []
        for row in reader:
            raw_date = (row.get("Date") or "").strip()
            raw_close = (row.get("Close") or "").strip()
            if not raw_date or not raw_close:
                continue
            try:
                dt = datetime.fromisoformat(raw_date).replace(tzinfo=timezone.utc)
                close_val = float(raw_close)
            except ValueError:
                continue
            points.append((int(dt.timestamp()), close_val))

        if len(points) < 2:
            return {"ok": False, "symbol": symbol, "url": url, "error": "insufficient stooq data"}

        latest_ts, latest = points[-1]
        chg_1d, chg_5d, chg_20d = compute_changes(points)
        return {
            "ok": True,
            "symbol": symbol,
            "url": url,
            "source": "stooq",
            "asof_utc": datetime.fromtimestamp(latest_ts, tz=timezone.utc).isoformat(),
            "latest": latest,
            "chg_1d_pct": chg_1d,
            "chg_5d_pct": chg_5d,
            "chg_20d_pct": chg_20d,
            "series_close": [v for _, v in points],
            "stooq_symbol": stooq_symbol,
        }
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "symbol": symbol, "url": url, "error": str(exc)}


def fred_points(series_id: str) -> list[tuple[int, float]]:
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    text = http_get(url)
    reader = csv.DictReader(io.StringIO(text))
    fields = reader.fieldnames or []
    if len(fields) < 2:
        return []

    date_key = fields[0]
    value_key = fields[1]

    out: list[tuple[int, float]] = []
    for row in reader:
        raw_date = (row.get(date_key) or "").strip()
        raw_val = (row.get(value_key) or "").strip()
        if not raw_date or not raw_val or raw_val == ".":
            continue
        try:
            dt = datetime.fromisoformat(raw_date).replace(tzinfo=timezone.utc)
            val = float(raw_val)
        except ValueError:
            continue
        out.append((int(dt.timestamp()), val))
    return out


def fred_proxy_series(symbol: str) -> dict:
    # Derived AUDJPY from FRED pairs when possible.
    if symbol == "AUDJPY=X":
        try:
            # DEXJPUS: JPY per USD, DEXUSAL: USD per AUD.
            jpy = fred_points("DEXJPUS")
            aud = fred_points("DEXUSAL")
            if len(jpy) < 2 or len(aud) < 2:
                return {"ok": False, "symbol": symbol, "error": "insufficient FRED FX points"}
            aud_map = {ts: val for ts, val in aud}
            points: list[tuple[int, float]] = []
            for ts, jpy_per_usd in jpy:
                usd_per_aud = aud_map.get(ts)
                if usd_per_aud is None:
                    continue
                points.append((ts, jpy_per_usd * usd_per_aud))
            if len(points) < 2:
                return {"ok": False, "symbol": symbol, "error": "no aligned FRED FX dates"}
            latest_ts, latest = points[-1]
            chg_1d, chg_5d, chg_20d = compute_changes(points)
            return {
                "ok": True,
                "symbol": symbol,
                "url": "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXJPUS",
                "source": "fred-proxy",
                "asof_utc": datetime.fromtimestamp(latest_ts, tz=timezone.utc).isoformat(),
                "latest": latest,
                "chg_1d_pct": chg_1d,
                "chg_5d_pct": chg_5d,
                "chg_20d_pct": chg_20d,
                "series_close": [v for _, v in points],
                "proxy_series": ["DEXJPUS", "DEXUSAL"],
            }
        except Exception as exc:  # noqa: BLE001
            return {"ok": False, "symbol": symbol, "error": str(exc)}

    series_id = FRED_PROXY_MAP.get(symbol)
    if not series_id:
        return {"ok": False, "symbol": symbol, "error": "fred proxy mapping unavailable"}

    try:
        points = fred_points(series_id)
        if len(points) < 2:
            return {"ok": False, "symbol": symbol, "error": "insufficient FRED proxy data"}

        latest_ts, latest = points[-1]
        chg_1d, chg_5d, chg_20d = compute_changes(points)
        return {
            "ok": True,
            "symbol": symbol,
            "url": f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}",
            "source": "fred-proxy",
            "asof_utc": datetime.fromtimestamp(latest_ts, tz=timezone.utc).isoformat(),
            "latest": latest,
            "chg_1d_pct": chg_1d,
            "chg_5d_pct": chg_5d,
            "chg_20d_pct": chg_20d,
            "series_close": [v for _, v in points],
            "proxy_series": [series_id],
        }
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "symbol": symbol, "error": str(exc)}


def load_cache() -> dict[str, dict]:
    if not CACHE_PATH.exists():
        return {}
    try:
        payload = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        symbols = payload.get("symbols")
        if isinstance(symbols, dict):
            return symbols
    except Exception:
        return {}
    return {}


def _cache_age_hours(asof_utc: str) -> float | None:
    try:
        ts = datetime.fromisoformat(asof_utc.replace("Z", "+00:00"))
        now = datetime.now(timezone.utc)
        return (now - ts.astimezone(timezone.utc)).total_seconds() / 3600.0
    except Exception:
        return None


def cache_series(symbol: str, cache: dict[str, dict]) -> dict:
    item = deepcopy(cache.get(symbol) or {})
    if not item:
        return {"ok": False, "symbol": symbol, "error": "cache miss"}

    asof = item.get("asof_utc")
    if not asof:
        return {"ok": False, "symbol": symbol, "error": "cache missing asof_utc"}

    age_h = _cache_age_hours(asof)
    if age_h is None or age_h > CACHE_STALE_HOURS:
        return {"ok": False, "symbol": symbol, "error": "cache too old"}

    item["ok"] = True
    item["symbol"] = symbol
    item["source"] = f"cache:{item.get('source', 'unknown')}"
    item["cache_age_hours"] = round(age_h, 2)
    item["stale"] = age_h > CACHE_FRESH_HOURS
    return item


def save_cache(flat: dict[str, dict]) -> None:
    symbols: dict[str, dict] = {}
    for sym, item in flat.items():
        if not item.get("ok"):
            continue
        if not item.get("series_close"):
            continue
        symbols[sym] = deepcopy(item)

    if not symbols:
        return

    CACHE_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "updated_at_utc": datetime.now(timezone.utc).isoformat(),
        "symbols": symbols,
    }
    CACHE_PATH.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")


def fetch_symbol_with_fallback(symbol: str, cache: dict[str, dict]) -> dict:
    attempts: list[str] = []

    primary = yahoo_series(symbol)
    if primary.get("ok"):
        return primary
    attempts.append(f"yahoo:{primary.get('error', 'unknown')}" )

    alt_stooq = stooq_series(symbol)
    if alt_stooq.get("ok"):
        alt_stooq["fallback_chain"] = attempts
        return alt_stooq
    attempts.append(f"stooq:{alt_stooq.get('error', 'unknown')}" )

    alt_fred = fred_proxy_series(symbol)
    if alt_fred.get("ok"):
        alt_fred["fallback_chain"] = attempts
        return alt_fred
    attempts.append(f"fred-proxy:{alt_fred.get('error', 'unknown')}" )

    cached = cache_series(symbol, cache)
    if cached.get("ok"):
        cached["fallback_chain"] = attempts
        return cached
    attempts.append(f"cache:{cached.get('error', 'unknown')}" )

    return {
        "ok": False,
        "symbol": symbol,
        "url": primary.get("url"),
        "error": "all sources failed",
        "fallback_chain": attempts,
    }


def fred_latest(series_id: str) -> dict:
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}"
    try:
        points = fred_points(series_id)
        if not points:
            return {"ok": False, "series": series_id, "url": url, "error": "no numeric value"}
        latest_ts, latest = points[-1]
        date_val = datetime.fromtimestamp(latest_ts, tz=timezone.utc).date().isoformat()
        return {
            "ok": True,
            "series": series_id,
            "date": date_val,
            "value": latest,
            "url": url,
        }
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "series": series_id, "url": url, "error": str(exc)}


def safe_latest(data: dict, symbol: str) -> float | None:
    item = data.get(symbol)
    if not item or not item.get("ok"):
        return None
    return item.get("latest")


def calc_breadth_proxy(flat: dict[str, dict]) -> dict:
    available = []
    for sym in BREADTH_PROXY_UNIVERSE:
        item = flat.get(sym)
        if not item or not item.get("ok"):
            continue
        closes = item.get("series_close") or []
        if len(closes) < 210:
            continue
        available.append((sym, closes))

    if not available:
        return {
            "ok": False,
            "error": "insufficient proxy breadth history",
            "universe": BREADTH_PROXY_UNIVERSE,
        }

    advancers = 0
    decliners = 0
    above_200d = 0
    new_highs_20d = 0
    new_lows_20d = 0

    for _, closes in available:
        latest = closes[-1]
        prev = closes[-2]
        ma200 = sum(closes[-200:]) / 200.0

        if latest > prev:
            advancers += 1
        elif latest < prev:
            decliners += 1

        if latest > ma200:
            above_200d += 1

        if latest >= max(closes[-20:]):
            new_highs_20d += 1
        if latest <= min(closes[-20:]):
            new_lows_20d += 1

    total = len(available)
    return {
        "ok": True,
        "method": "proxy-universe",
        "universe": [sym for sym, _ in available],
        "advancers_1d": advancers,
        "decliners_1d": decliners,
        "ad_line_1d": advancers - decliners,
        "pct_above_200d": (above_200d / total) * 100.0,
        "new_highs_20d": new_highs_20d,
        "new_lows_20d": new_lows_20d,
        "sample_size": total,
    }


def build_snapshot(pause_s: float = 0.25) -> dict:
    out: dict = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": {
            "primary": "yahoo_chart_api_public",
            "fallbacks": ["stooq_csv_public", "fred_proxy_public", "local_cache"],
            "fred": "fredgraph_csv_public",
            "cache_path": str(CACHE_PATH),
        },
        "panels": {},
        "ratios": {},
        "fred": {},
        "derived": {},
    }

    cache = load_cache()
    flat: dict[str, dict] = {}

    for panel, symbols in SYMBOLS.items():
        bucket = {}
        for sym in symbols:
            bucket[sym] = fetch_symbol_with_fallback(sym, cache)
            flat[sym] = bucket[sym]
            time.sleep(pause_s)
        out["panels"][panel] = bucket

    ratio_defs = [
        ("IWM_SPY", "IWM", "SPY"),
        ("XLY_XLP", "XLY", "XLP"),
        ("XHB_SPY", "XHB", "SPY"),
        ("SMH_SPY", "SMH", "SPY"),
        ("KRE_SPY", "KRE", "SPY"),
        ("COPPER_GOLD", "HG=F", "GC=F"),
    ]

    for name, a, b in ratio_defs:
        va = safe_latest(flat, a)
        vb = safe_latest(flat, b)
        if va is None or vb in (None, 0):
            out["ratios"][name] = {"ok": False, "a": a, "b": b}
        else:
            out["ratios"][name] = {"ok": True, "a": a, "b": b, "value": va / vb}

    out["panels"]["breadth_proxy"] = calc_breadth_proxy(flat)

    # Persist successful series for future fallback before stripping output payload.
    save_cache(flat)

    # Remove raw close arrays from output payload to keep output compact.
    for item in flat.values():
        if isinstance(item, dict):
            item.pop("series_close", None)

    for sid in FRED_SERIES:
        out["fred"][sid] = fred_latest(sid)
        time.sleep(0.1)

    f = out["fred"]
    if f.get("WALCL", {}).get("ok") and f.get("RRPONTSYD", {}).get("ok") and f.get("WTREGEN", {}).get("ok"):
        out["derived"]["net_liquidity_proxy_WALCL_minus_RRP_minus_TGA_mn_usd"] = (
            f["WALCL"]["value"] - f["RRPONTSYD"]["value"] - f["WTREGEN"]["value"]
        )

    if f.get("DGS10", {}).get("ok") and f.get("DGS2", {}).get("ok"):
        out["derived"]["curve_10y_minus_2y_pct_pts"] = f["DGS10"]["value"] - f["DGS2"]["value"]

    if f.get("M2SL", {}).get("ok") and f.get("GDP", {}).get("ok") and f["GDP"]["value"] != 0:
        out["derived"]["m2_to_gdp_ratio"] = f["M2SL"]["value"] / f["GDP"]["value"]

    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Stanley workflow panel snapshot")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    parser.add_argument("--output", help="Write output JSON to file path")
    parser.add_argument("--pause", type=float, default=0.25, help="Pause seconds between symbol calls")
    args = parser.parse_args()

    data = build_snapshot(pause_s=args.pause)
    text = json.dumps(data, ensure_ascii=False, indent=2 if args.pretty else None)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text + ("\n" if not text.endswith("\n") else ""), encoding="utf-8")

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

