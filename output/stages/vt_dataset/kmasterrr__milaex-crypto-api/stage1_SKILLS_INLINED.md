---
name: milaex
description: Unified crypto market data API and scripts for exchanges, markets, tickers, OHLCV, and orderbooks.
homepage: https://api.milaex.com/api-docs/index.html
metadata: {"clawdbot":{"emoji":"📈","requires":{"bins":["python3"],"env":["MILAEX_API_KEY"]}}}
---

# Milaex skill (crypto market data)

Use this skill for **crypto data-related searches** that need real-time or normalized market data across multiple exchanges using the **Milaex unified REST API**.

## What this gives an agent
- One place to query exchanges, markets/pairs, tickers, OHLCV/candles, and orderbooks.
- Normalized request/response shapes across exchanges.
- Consistent JSON output for piping into other tools.
- Friendly error output (HTTP code + Milaex error payload) and optional rate-limit header printing.

## Service facts (from milaex.com)
- Milaex is a unified crypto market data SaaS with a REST API across many exchanges.
- Data types include markets, tickers, OHLCV, and order books.
- API access is via an API key from the dashboard.
- Milaex is data-only (no custody, no trade execution).
- Docs: https://api.milaex.com/api-docs/index.html

## Setup (get an API key)

1. Go to https://milaex.com and sign up or log in.
2. In the Milaex dashboard, generate an API key for the market data API.

## Configuration

Required env vars:
- `MILAEX_API_KEY` (sent as `x-api-key`)

### Recommended (Clawdbot): store the key in openclaw config

This lets Clawdbot inject the env var when running the skill.

Edit `~/.clawdbot/openclaw.json`:
```json
{
  "skills": {
    "entries": {
      "milaex": {
        "enabled": true,
        "env": {
          "MILAEX_API_KEY": "..."
        }
      }
    }
  }
}
```

### Manual shell usage (export env vars)

```bash
export MILAEX_API_KEY="..."
```

## Endpoints (from public OpenAPI v1)
These scripts map to the following Milaex endpoints:
- `GET /api/v1/exchange`
- `GET /api/v1/exchange/markets?exchange=`
- `GET /api/v1/exchange/ticker?exchange=&base_name=&quote_name=`
- `GET /api/v1/exchange/tickers?exchange=&symbols=`
- `GET /api/v1/exchange/ohlcv?exchange=&base_name=&quote_name=`
- `GET /api/v1/exchange/orderbook?exchange=&base_name=&quote_name=`
- `GET /api/v1/exchange/orderbook/complete?exchange=&base_name=&quote_name=`

## Mapping common search questions to endpoints
- Which exchanges are supported? -> `GET /api/v1/exchange`
- What markets does exchange X support? -> `GET /api/v1/exchange/markets?exchange=`
- Current price for BTC/USDT on exchange X? -> `GET /api/v1/exchange/ticker?exchange=&base_name=&quote_name=`
- Multiple symbols on exchange X? -> `GET /api/v1/exchange/tickers?exchange=&symbols=`
- Candle data for a pair? -> `GET /api/v1/exchange/ohlcv?exchange=&base_name=&quote_name=`
- Orderbook snapshot? -> `GET /api/v1/exchange/orderbook?exchange=&base_name=&quote_name=`

## Quick commands

All commands print JSON to **stdout**. Rate limit headers (when present) print to **stderr**.

### List exchanges
```bash
python3 skills/milaex/scripts/list_exchanges.py
# or
bash skills/milaex/bin/list_exchanges.sh
```

### List markets for an exchange
```bash
python3 skills/milaex/scripts/list_markets.py --exchange binance
```

### Get a single ticker
```bash
python3 skills/milaex/scripts/get_ticker.py --exchange binance --symbol BTC/USDT
```

### Get tickers (optionally filtered by symbols)
```bash
python3 skills/milaex/scripts/get_tickers.py --exchange binance
python3 skills/milaex/scripts/get_tickers.py --exchange binance --symbols "BTC/USDT,ETH/USDT"
```

### Get OHLCV
Note: Milaex v1 OpenAPI exposes OHLCV by `exchange/base_name/quote_name`. The script accepts `--timeframe` for forward-compat but does not send it (to avoid 400s).
```bash
python3 skills/milaex/scripts/get_ohlcv.py --exchange binance --symbol BTC/USDT --limit 200
```

### Get orderbook
```bash
python3 skills/milaex/scripts/get_orderbook.py --exchange binance --symbol BTC/USDT --limit 50
python3 skills/milaex/scripts/get_orderbook.py --exchange binance --symbol BTC/USDT --complete
```

## Common use cases

### For traders
- Monitor best bid/ask spreads across venues
- Build simple cross-exchange arb screens
- Detect volatility regime changes via OHLCV
- Alerting: “price moved X% in Y minutes”

### For data engineers / analysts
- Pull normalized tick data for dashboards
- Build research datasets (candles + orderbook snapshots)
- Run periodic ETL without maintaining exchange adapters

### For product and support teams
- Answer coverage questions (exchanges, pairs, availability)
- Validate pricing/latency assumptions with real data

## Notes
- Keep within endpoint RPM limits (Milaex also returns standard rate-limit headers when enabled for your plan).
- Scripts require Python 3 and `requests`.

Install dependency if needed:
```bash
python3 -m pip install --user requests
```

## Test (expected unauthorized)
This is a small smoke test that verifies unauthorized handling using a dummy key. Some deployments return **401**, others return **404** with an "Api Key not found" message.
```bash
MILAEX_API_KEY=dummy python3 skills/milaex/scripts/test_unauthorized.py
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kmasterrr",
  "slug": "milaex-crypto-api",
  "displayName": "Unified crypto market data API and scripts for exchanges, markets, tickers, OHLCV, and orderbooks",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771139580883,
    "commit": "https://github.com/openclaw/skills/commit/c78b61bd0a389a2d90405ae2fb5283ab9900a111"
  },
  "history": []
}
```

### bin/get_ohlcv.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
python3 "$(dirname "$0")/../scripts/get_ohlcv.py" "$@"
```

### bin/get_orderbook.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
python3 "$(dirname "$0")/../scripts/get_orderbook.py" "$@"
```

### bin/get_ticker.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
python3 "$(dirname "$0")/../scripts/get_ticker.py" "$@"
```

### bin/get_tickers.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
python3 "$(dirname "$0")/../scripts/get_tickers.py" "$@"
```

### bin/list_exchanges.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
python3 "$(dirname "$0")/../scripts/list_exchanges.py" "$@"
```

### bin/list_markets.sh

```shell
#!/usr/bin/env bash
set -euo pipefail
python3 "$(dirname "$0")/../scripts/list_markets.py" "$@"
```

### scripts/get_ohlcv.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse

from milaex_client import print_json, request_json


def _split_symbol(symbol: str) -> tuple[str, str]:
    for sep in ("/", "-", "_"):
        if sep in symbol:
            base, quote = symbol.split(sep, 1)
            return base.strip(), quote.strip()
    raise SystemExit("Invalid --symbol format. Use BTC/USDT (or BTC-USDT).")


def main() -> None:
    ap = argparse.ArgumentParser(description="Get OHLCV (candles) for a market pair")
    ap.add_argument("--exchange", required=False, help="Exchange id/name (optional)")
    ap.add_argument("--symbol", required=True, help="Market pair like BTC/USDT")
    ap.add_argument(
        "--timeframe",
        required=False,
        help="Not currently exposed in Milaex v1 OpenAPI; accepted for forwards-compat. (ignored client-side)",
    )
    ap.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit returned candles client-side (if response is a list/array)",
    )
    ap.add_argument("--no-rate-headers", action="store_true")
    args = ap.parse_args()

    base, quote = _split_symbol(args.symbol)

    params = {
        "base_name": base,
        "quote_name": quote,
    }
    if args.exchange:
        params["exchange"] = args.exchange

    data = request_json("/api/v1/exchange/ohlcv", params=params, print_rate_headers=not args.no_rate_headers)

    # Best-effort limit if it's an array-like structure.
    if args.limit is not None:
        if isinstance(data, list):
            data = data[: args.limit]
        elif isinstance(data, dict) and "Data" in data and isinstance(data["Data"], list):
            data["Data"] = data["Data"][: args.limit]

    print_json(data)


if __name__ == "__main__":
    main()
```

### scripts/get_orderbook.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse

from milaex_client import print_json, request_json


def _split_symbol(symbol: str) -> tuple[str, str]:
    for sep in ("/", "-", "_"):
        if sep in symbol:
            base, quote = symbol.split(sep, 1)
            return base.strip(), quote.strip()
    raise SystemExit("Invalid --symbol format. Use BTC/USDT (or BTC-USDT).")


def main() -> None:
    ap = argparse.ArgumentParser(description="Get orderbook for a market pair")
    ap.add_argument("--exchange", required=False, help="Exchange id/name (optional)")
    ap.add_argument("--symbol", required=True, help="Market pair like BTC/USDT")
    ap.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Limit bids/asks client-side if present (best-effort)",
    )
    ap.add_argument("--complete", action="store_true", help="Use /orderbook/complete endpoint when available")
    ap.add_argument("--no-rate-headers", action="store_true")
    args = ap.parse_args()

    base, quote = _split_symbol(args.symbol)

    params = {
        "base_name": base,
        "quote_name": quote,
    }
    if args.exchange:
        params["exchange"] = args.exchange

    path = "/api/v1/exchange/orderbook/complete" if args.complete else "/api/v1/exchange/orderbook"
    data = request_json(path, params=params, print_rate_headers=not args.no_rate_headers)

    if args.limit is not None and isinstance(data, dict):
        # Common shapes: Data: { bids: [...], asks: [...] } OR direct bids/asks
        ob = data.get("Data") if isinstance(data.get("Data"), dict) else data
        if isinstance(ob, dict):
            for side in ("bids", "asks", "Bids", "Asks"):
                if side in ob and isinstance(ob[side], list):
                    ob[side] = ob[side][: args.limit]

    print_json(data)


if __name__ == "__main__":
    main()
```

### scripts/get_ticker.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse

from milaex_client import print_json, request_json


def _split_symbol(symbol: str) -> tuple[str, str]:
    # Accept formats like BTC/USDT or BTC-USDT or BTC_USDT
    for sep in ("/", "-", "_"):
        if sep in symbol:
            base, quote = symbol.split(sep, 1)
            return base.strip(), quote.strip()
    raise SystemExit("Invalid --symbol format. Use BTC/USDT (or BTC-USDT).")


def main() -> None:
    ap = argparse.ArgumentParser(description="Get a single ticker for a market pair")
    ap.add_argument("--exchange", required=False, help="Exchange id/name (optional)")
    ap.add_argument("--symbol", required=True, help="Market pair like BTC/USDT")
    ap.add_argument("--no-rate-headers", action="store_true")
    args = ap.parse_args()

    base, quote = _split_symbol(args.symbol)

    params = {
        "base_name": base,
        "quote_name": quote,
    }
    if args.exchange:
        params["exchange"] = args.exchange

    data = request_json("/api/v1/exchange/ticker", params=params, print_rate_headers=not args.no_rate_headers)
    print_json(data)


if __name__ == "__main__":
    main()
```

### scripts/get_tickers.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse

from milaex_client import print_json, request_json


def main() -> None:
    ap = argparse.ArgumentParser(description="Get tickers for multiple symbols")
    ap.add_argument("--exchange", required=False, help="Exchange id/name (optional)")
    ap.add_argument(
        "--symbols",
        required=False,
        help="Comma-separated symbols. Format typically BASE/QUOTE (e.g. BTC/USDT,ETH/USDT).",
    )
    ap.add_argument("--no-rate-headers", action="store_true")
    args = ap.parse_args()

    params = {}
    if args.exchange:
        params["exchange"] = args.exchange
    if args.symbols:
        params["symbols"] = args.symbols

    data = request_json("/api/v1/exchange/tickers", params=params, print_rate_headers=not args.no_rate_headers)
    print_json(data)


if __name__ == "__main__":
    main()
```

### scripts/list_exchanges.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse

from milaex_client import print_json, request_json


def main() -> None:
    ap = argparse.ArgumentParser(description="List available exchanges from Milaex")
    ap.add_argument("--no-rate-headers", action="store_true", help="Do not print rate limit headers to stderr")
    args = ap.parse_args()

    data = request_json("/api/v1/exchange", print_rate_headers=not args.no_rate_headers)
    print_json(data)


if __name__ == "__main__":
    main()
```

### scripts/list_markets.py

```python
#!/usr/bin/env python3
from __future__ import annotations

import argparse

from milaex_client import print_json, request_json


def main() -> None:
    ap = argparse.ArgumentParser(description="List markets (pairs) for an exchange via Milaex")
    ap.add_argument("--exchange", required=False, help="Exchange id/name (optional; if omitted returns combined/available)")
    ap.add_argument("--no-rate-headers", action="store_true")
    args = ap.parse_args()

    params = {}
    if args.exchange:
        params["exchange"] = args.exchange

    data = request_json("/api/v1/exchange/markets", params=params, print_rate_headers=not args.no_rate_headers)
    print_json(data)


if __name__ == "__main__":
    main()
```

### scripts/milaex_client.py

```python
#!/usr/bin/env python3
"""Small Milaex API client helper used by this skill's scripts.

Design goals:
- minimal deps (requests only)
- prints JSON to stdout
- consistent error handling
- optionally emits rate-limit headers to stderr
"""

from __future__ import annotations

import json
import os
import sys
from dataclasses import dataclass
from typing import Any, Dict, Optional

import requests

RATE_HEADERS = [
    "X-Rate-Limit-Limit",
    "X-Rate-Limit-Remaining",
    "X-Rate-Limit-Reset",
    "X-Rate-Limit-Monthly",
]


@dataclass
class MilaexConfig:
    base_url: str
    api_key: str


def load_config() -> MilaexConfig:
    base_url = os.getenv("MILAEX_BASE_URL", "https://api.milaex.com").rstrip("/")
    api_key = os.getenv("MILAEX_API_KEY", "").strip()
    if not api_key:
        raise SystemExit(
            "Missing MILAEX_API_KEY env var. "
            "Set it to your Milaex API key (x-api-key header)."
        )
    return MilaexConfig(base_url=base_url, api_key=api_key)


def _print_rate_headers(resp: requests.Response) -> None:
    present = {k: resp.headers.get(k) for k in RATE_HEADERS if resp.headers.get(k) is not None}
    if present:
        sys.stderr.write("Rate-limit headers:\n")
        for k in RATE_HEADERS:
            if k in present:
                sys.stderr.write(f"  {k}: {present[k]}\n")


def _parse_first_json_object(text: str) -> Any:
    """Parse the first JSON object/array from a string.

    Some Milaex deployments return JSON with an incorrect content-type, and in
    some cases return two concatenated JSON payloads. We parse the first complete
    JSON object/array to keep output consistent.
    """

    s = (text or "").strip()
    if not s:
        return {"raw": text}

    # Fast path
    try:
        return json.loads(s)
    except Exception:
        pass

    # Attempt to extract the first balanced {...} or [...]
    opener = None
    for ch in s:
        if ch in "{[":
            opener = ch
            break
        if not ch.isspace():
            break

    if opener is None:
        return {"raw": text}

    closer = "}" if opener == "{" else "]"
    level = 0
    end = None

    for i, ch in enumerate(s):
        if ch == opener:
            level += 1
        elif ch == closer:
            level -= 1
            if level == 0:
                end = i + 1
                break

    if end is None:
        return {"raw": text}

    try:
        return json.loads(s[:end])
    except Exception:
        return {"raw": text}


def request_json(
    path: str,
    params: Optional[Dict[str, Any]] = None,
    *,
    print_rate_headers: bool = True,
    timeout_s: int = 30,
) -> Any:
    cfg = load_config()
    url = f"{cfg.base_url}{path}"

    headers = {
        "x-api-key": cfg.api_key,
        "accept": "application/json",
    }

    try:
        resp = requests.get(url, headers=headers, params=params or {}, timeout=timeout_s)
    except requests.RequestException as e:
        raise SystemExit(f"Request failed: {e}")

    if print_rate_headers:
        _print_rate_headers(resp)

    # Try to parse JSON even on errors (API often returns structured errors)
    body_text = resp.text
    data: Any
    content_type = (resp.headers.get("content-type") or "").lower()
    if "application/json" in content_type:
        try:
            data = resp.json()
        except Exception:
            data = _parse_first_json_object(body_text)
    else:
        # Content-type may be wrong; try parsing anyway.
        data = _parse_first_json_object(body_text)

    if resp.status_code >= 400:
        # Print a helpful error to stderr and exit non-zero.
        sys.stderr.write(f"HTTP {resp.status_code} calling {url}\n")
        try:
            sys.stderr.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        except Exception:
            sys.stderr.write(str(data) + "\n")
        raise SystemExit(1)

    # Milaex can also return a structured *application-level* error with HTTP 200.
    # The common envelope looks like: {"Code": 104, "Message": "...", "Description": "...", "Errors": [...]}
    # where Code==0 means success.
    if isinstance(data, dict) and "Code" in data:
        code = data.get("Code")
        try:
            code_int = int(code)
        except Exception:
            code_int = None

        if code_int not in (None, 0):
            msg = data.get("Message") or "Milaex operation failed"
            desc = data.get("Description")
            sys.stderr.write(f"Milaex error Code={code_int}: {msg}\n")
            if desc:
                sys.stderr.write(f"Description: {desc}\n")
            # Special-case: 104 = operation not supported (capabilities mismatch)
            if code_int == 104:
                sys.stderr.write(
                    "Hint: This exchange may not support the requested operation. "
                    "Check the exchange capabilities payload from /api/v1/exchange.\n"
                )
            # Print full payload for debugging.
            try:
                sys.stderr.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
            except Exception:
                sys.stderr.write(str(data) + "\n")
            raise SystemExit(1)

    return data


def print_json(data: Any) -> None:
    json.dump(data, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
```

### scripts/test_unauthorized.py

```python
#!/usr/bin/env python3
"""Small sanity test: call /api/v1/exchange with a dummy key and verify 401 handling.

Run:
  MILAEX_API_KEY=dummy python3 skills/milaex/scripts/test_unauthorized.py

Expected:
  - exit code 1
  - stderr contains HTTP 401 or HTTP 404 (some deployments return 404 with "Api Key not found")
"""

from __future__ import annotations

import os
import subprocess
import sys


def main() -> None:
    env = dict(os.environ)
    env.setdefault("MILAEX_API_KEY", "dummy")

    p = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(__file__), "list_exchanges.py")],
        env=env,
        capture_output=True,
        text=True,
    )

    sys.stdout.write("STDOUT:\n" + (p.stdout or "") + "\n")
    sys.stdout.write("STDERR:\n" + (p.stderr or "") + "\n")
    sys.stdout.write(f"EXIT_CODE: {p.returncode}\n")

    if p.returncode == 0:
        raise SystemExit("Expected non-zero exit code for unauthorized dummy key.")
    if ("HTTP 401" not in (p.stderr or "")) and ("HTTP 404" not in (p.stderr or "")):
        raise SystemExit("Expected 'HTTP 401' or 'HTTP 404' in stderr.")


if __name__ == "__main__":
    main()
```

