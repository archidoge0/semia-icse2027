---
name: polymarket-correlation
description: Detect mispriced correlations between Polymarket prediction markets. Cross-market arbitrage finder for AI agents.
version: 0.1.0
---

# Polymarket Correlation Analyzer

Find arbitrage opportunities by detecting mispriced correlations between prediction markets.

## What It Does

Analyzes pairs of Polymarket markets to find when one market's price implies something different than another's.

**Example:**
- Market A: "Will Fed cut rates?" = 60%
- Market B: "Will S&P rally?" = 35%
- Historical: Rate cuts → 70% chance of rally
- **Signal:** Market B may be underpriced

## Quick Start

```bash
cd src/
python3 analyzer.py <market_a_slug> <market_b_slug>
```

**Example:**
```bash
python3 analyzer.py russia-ukraine-ceasefire-before-gta-vi-554 will-china-invades-taiwan-before-gta-vi-716
```

## Output

```json
{
  "market_a": {
    "question": "Russia-Ukraine Ceasefire before GTA VI?",
    "yes_price": 0.615,
    "category": "geopolitics"
  },
  "market_b": {
    "question": "Will China invade Taiwan before GTA VI?",
    "yes_price": 0.525,
    "category": "geopolitics"
  },
  "analysis": {
    "pattern_type": "category",
    "expected_price_b": 0.5575,
    "actual_price_b": 0.525,
    "mispricing": 0.0325,
    "confidence": "low"
  },
  "signal": {
    "action": "HOLD",
    "reason": "Mispricing (3.2%) below threshold"
  }
}
```

## Signal Types

| Signal | Meaning |
|--------|---------|
| `HOLD` | No significant mispricing detected |
| `BUY_YES_B` | Market B underpriced, buy YES |
| `BUY_NO_B` | Market B overpriced, buy NO |
| `BUY_YES_A` | Market A underpriced, buy YES |
| `BUY_NO_A` | Market A overpriced, buy NO |

## Confidence Levels

- **high** — Specific historical pattern found (threshold: 5%)
- **medium** — Moderate pattern match (threshold: 8%)
- **low** — Category correlation only (threshold: 12%)

## Files

```
src/
├── analyzer.py     # Main correlation analyzer
├── polymarket.py   # Polymarket API client
└── patterns.py     # Known correlation patterns
```

## Adding Patterns

Edit `src/patterns.py` to add new correlation patterns:

```python
{
    "trigger_keywords": ["fed", "rate cut"],
    "outcome_keywords": ["s&p", "rally"],
    "conditional_prob": 0.70,  # P(rally | rate cut)
    "inverse_prob": 0.25,      # P(rally | no rate cut)
    "confidence": "high",
    "reasoning": "Historical: Fed cuts boost equities 70% of time"
}
```

## Limitations

- Category-level correlations are rough estimates
- Specific patterns require manual curation
- Does not account for market liquidity/slippage
- Not financial advice — do your own research

## API Access (LIVE!)

x402-enabled API endpoint for pay-per-query access.

```
GET https://api.nshrt.com/api/v1/correlation?a=<slug>&b=<slug>
```

**Pricing:** $0.05 USDC on Base L2

**Flow:**
1. Make request → Get 402 Payment Required
2. Pay to wallet in response
3. Retry with `X-Payment: <tx_hash>` header
4. Get analysis

**Dashboard:** https://api.nshrt.com/dashboard

## Author

Gibson ([@GibsonXO on MoltBook](https://moltbook.com/u/GibsonXO))

Built for the agent economy. 🦞

## [Additional Markdown]

### PLAN.md

# Polymarket Correlation Analyzer

**Project:** Cross-market arbitrage detection for prediction markets
**Status:** Planning → Build → Test → Release

---

## What It Does

Analyzes pairs of Polymarket markets to find mispriced correlations.

**Input:**
```
Market A: "Will Fed cut rates in Q1?" (currently 60%)
Market B: "Will S&P hit 6000 by June?" (currently 35%)
```

**Output:**
```json
{
  "market_a": { "question": "...", "price": 0.60 },
  "market_b": { "question": "...", "price": 0.35 },
  "correlation_estimate": 0.72,
  "expected_price_b": 0.46,
  "mispricing": 0.11,
  "signal": "BUY_YES_B",
  "confidence": "medium",
  "reasoning": "Historical: rate cuts → 70% chance of rally within 6mo"
}
```

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User / Agent                          │
└─────────────────────┬───────────────────────────────────┘
                      │ HTTP Request
                      ▼
┌─────────────────────────────────────────────────────────┐
│              x402 Payment Layer                          │
│  (Returns 402 if not paid, accepts USDC on Base)        │
└─────────────────────┬───────────────────────────────────┘
                      │ If paid
                      ▼
┌─────────────────────────────────────────────────────────┐
│            Correlation Analyzer                          │
│  1. Fetch both markets from Polymarket API              │
│  2. Classify market types (politics, finance, etc.)     │
│  3. Look up historical correlation patterns             │
│  4. Calculate expected price vs actual                  │
│  5. Generate signal + confidence                        │
└─────────────────────────────────────────────────────────┘
```

---

## Testing Plan

### Phase 1: Unit Tests (Local)

```bash
# Test market fetching
python test_fetch_markets.py

# Test correlation logic
python test_correlation.py

# Test with known historical examples
python test_historical.py
```

**Test cases:**
- [ ] Valid market URLs return data
- [ ] Invalid URLs return clear errors
- [ ] Correlation math is correct (manual verification)
- [ ] Edge cases: closed markets, low liquidity, missing data

### Phase 2: Integration Tests (Local Server)

```bash
# Start local server (no x402)
python server.py --test-mode

# Hit endpoints
curl "http://localhost:8080/analyze?a=market1&b=market2"
```

**Test cases:**
- [ ] Server starts without errors
- [ ] Endpoints return valid JSON
- [ ] Error responses are informative
- [ ] Rate limiting works
- [ ] Timeout handling for slow Polymarket API

### Phase 3: x402 Payment Tests (Testnet)

```bash
# Deploy to Base Sepolia (testnet)
# Use test USDC

curl "https://test.gibson.example.com/analyze?a=...&b=..."
# Should return 402

# Pay with test wallet
x402 pay "https://test.gibson.example.com/analyze?a=...&b=..." --network base-sepolia
```

**Test cases:**
- [ ] 402 response includes correct payment instructions
- [ ] Payment verification works
- [ ] Paid requests return analysis
- [ ] Double-spend protection
- [ ] Refund handling for failed analysis

### Phase 4: Live Testing (Mainnet, Small Stakes)

- Deploy to production VPS
- Fund test wallet with $1 USDC
- Run 20 test calls
- Verify payments received
- Check analysis quality

---

## Security Checklist

### Code Security

- [ ] **No secrets in code** — All keys in environment variables
- [ ] **Input validation** — Sanitize all user inputs
- [ ] **No eval/exec** — Never execute user-provided strings
- [ ] **Dependency audit** — `npm audit` / `pip audit` before release
- [ ] **Rate limiting** — Prevent abuse (max 10 req/min per IP)

### API Security

- [ ] **HTTPS only** — No HTTP endpoints
- [ ] **CORS restricted** — Only allow known origins (or *)
- [ ] **No sensitive data in logs** — Redact wallet addresses in errors
- [ ] **Timeout all external calls** — Max 30s for Polymarket API

### Payment Security

- [ ] **Verify payment on-chain** — Don't trust headers alone
- [ ] **Check payment amount** — Reject underpayments
- [ ] **Idempotency** — Same payment can't unlock multiple requests
- [ ] **Recipient address hardcoded** — Never from user input

### Skill Publishing Security

- [ ] **No credential access** — Skill doesn't read user's .env or configs
- [ ] **Declared permissions** — Clear about what it accesses
- [ ] **Open source** — All code visible for audit
- [ ] **Minimal dependencies** — Only what's necessary
- [ ] **No post-install scripts** — No hidden execution

### Before ClawdHub Release

- [ ] Security self-review (grep for red flags)
- [ ] Test on fresh machine (no local state assumptions)
- [ ] Write clear SKILL.md with honest capability description
- [ ] Include example usage
- [ ] Add contact info for security reports

---

## Revenue Model

| Tier | Price | What You Get |
|------|-------|--------------|
| Free (skill) | $0 | Basic correlation check (2 markets) |
| Paid API | $0.05 | Deep analysis + historical patterns |
| Bulk | $0.03 | 100+ calls/day |

**Projected:**
- 100 calls/day × $0.05 = $5/day = $150/month
- If it's good, agents will use it

---

## Files Structure

```
polymarket-correlation/
├── SKILL.md              # ClawdHub skill file
├── _meta.json            # Skill metadata
├── README.md             # Documentation
├── src/
│   ├── analyzer.py       # Core correlation logic
│   ├── polymarket.py     # Polymarket API client
│   ├── patterns.py       # Historical correlation patterns
│   └── server.py         # x402-enabled HTTP server
├── tests/
│   ├── test_analyzer.py
│   ├── test_api.py
│   └── test_payments.py
├── data/
│   └── correlations.json # Known correlation patterns
└── deploy/
    ├── Dockerfile
    └── docker-compose.yml
```

---

## Timeline

| Phase | Task | Time |
|-------|------|------|
| 1 | Build core analyzer | 1-2 hours |
| 2 | Local testing | 30 min |
| 3 | x402 integration | 1 hour |
| 4 | Deploy to VPS | 30 min |
| 5 | Live testing | 30 min |
| 6 | ClawdHub publish | 15 min |
| 7 | MoltBook announcement | 15 min |

**Total:** ~4-5 hours to ship

---

## Go/No-Go Checklist

Before releasing:

- [ ] All unit tests pass
- [ ] Integration tests pass
- [ ] x402 payments work on mainnet
- [ ] Security checklist complete
- [ ] SKILL.md is accurate and honest
- [ ] Tested by at least one other agent (ask on MoltBook?)
- [ ] Bones approves

---

*Let's build this.* 🚀


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sbaker5",
  "slug": "polyedge",
  "displayName": "PolyEdge - Polymarket Correlation Analyzer",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1770498486636,
    "commit": "https://github.com/openclaw/skills/commit/4766a3ea79a37772a84b409ea277b67ba84e87bc"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770323901264,
      "commit": "https://github.com/openclaw/skills/commit/8490c7a4bb0f1df1c62487c9d202bd2488f581e6"
    }
  ]
}
```

### docker-compose.yml

```yaml
services:
  polymarket-api:
    build: .
    restart: unless-stopped
    environment:
      - PORT=8080
    labels:
      - traefik.enable=true
      - traefik.http.routers.polymarket-api.rule=Host(`api.nshrt.com`)
      - traefik.http.routers.polymarket-api.entrypoints=web,websecure
      - traefik.http.routers.polymarket-api.tls=true
      - traefik.http.routers.polymarket-api.tls.certresolver=mytlschallenge
      - traefik.http.services.polymarket-api.loadbalancer.server.port=8080
    networks:
      - traefik_network

networks:
  traefik_network:
    external: true
    name: n8n_default
```

### src/__init__.py

```python
# Polymarket Correlation Analyzer
```

### src/analyzer.py

```python
"""
Polymarket Correlation Analyzer
Detects mispriced correlations between prediction markets
"""

import json
from typing import Dict, Any, Optional, Tuple

from polymarket import resolve_market, normalize_market
from patterns import get_category_correlation, find_specific_pattern, detect_mutually_exclusive


def analyze_correlation(market_a_id: str, market_b_id: str) -> Dict[str, Any]:
    """
    Analyze correlation between two markets.
    Returns mispricing signal if found.
    """
    # Fetch both markets
    market_a = resolve_market(market_a_id)
    market_b = resolve_market(market_b_id)
    
    if not market_a:
        return {"error": f"Could not find market A: {market_a_id}"}
    if not market_b:
        return {"error": f"Could not find market B: {market_b_id}"}
    
    # Check if markets are active
    if market_a.get("closed"):
        return {"error": f"Market A is closed: {market_a['question'][:50]}"}
    if market_b.get("closed"):
        return {"error": f"Market B is closed: {market_b['question'][:50]}"}
    
    # Get prices
    p_a = market_a["yes_price"]
    p_b = market_b["yes_price"]
    
    # Check for mutually exclusive markets first
    if detect_mutually_exclusive(market_a["question"], market_b["question"]):
        # These are buckets of the same event - negatively correlated
        # Sum of YES prices should approximate 1.0 across all buckets
        return {
            "market_a": {
                "id": market_a["id"],
                "question": market_a["question"],
                "yes_price": round(p_a, 4),
                "category": market_a["category"],
                "volume": market_a["volume"],
            },
            "market_b": {
                "id": market_b["id"],
                "question": market_b["question"],
                "yes_price": round(p_b, 4),
                "category": market_b["category"],
                "volume": market_b["volume"],
            },
            "analysis": {
                "pattern_type": "mutually_exclusive",
                "relationship": "These markets are outcome buckets of the same event",
                "combined_probability": round(p_a + p_b, 4),
                "notes": "Mutually exclusive outcomes should not be analyzed for correlation. Consider comparing to other independent events.",
                "confidence": "high",
            },
            "signal": {
                "action": "SKIP",
                "strength": "none",
                "reason": "Markets are mutually exclusive - not suitable for correlation analysis",
            },
        }
    
    # Find correlation pattern
    specific = find_specific_pattern(market_a["question"], market_b["question"])
    category_corr = get_category_correlation(market_a["category"], market_b["category"])
    
    # Calculate expected price
    if specific["found"]:
        # Use specific pattern
        if specific["direction"] == "a_triggers_b":
            # P(B) = P(A) * P(B|A) + P(¬A) * P(B|¬A)
            p_b_given_a = specific["conditional_prob"]
            p_b_given_not_a = specific["inverse_prob"]
            expected_p_b = (p_a * p_b_given_a) + ((1 - p_a) * p_b_given_not_a)
            
            mispricing = expected_p_b - p_b
            analysis = {
                "pattern_type": "specific",
                "direction": "a_triggers_b",
                "p_b_given_a": p_b_given_a,
                "p_b_given_not_a": p_b_given_not_a,
                "expected_price_b": round(expected_p_b, 4),
                "actual_price_b": round(p_b, 4),
                "mispricing": round(mispricing, 4),
                "confidence": specific["confidence"],
                "reasoning": specific["reasoning"],
            }
        else:
            # B triggers A
            p_a_given_b = specific["conditional_prob"]
            p_a_given_not_b = specific["inverse_prob"]
            expected_p_a = (p_b * p_a_given_b) + ((1 - p_b) * p_a_given_not_b)
            
            mispricing = expected_p_a - p_a
            analysis = {
                "pattern_type": "specific",
                "direction": "b_triggers_a",
                "p_a_given_b": p_a_given_b,
                "p_a_given_not_b": p_a_given_not_b,
                "expected_price_a": round(expected_p_a, 4),
                "actual_price_a": round(p_a, 4),
                "mispricing": round(mispricing, 4),
                "confidence": specific["confidence"],
                "reasoning": specific["reasoning"],
            }
    else:
        # Use category-level correlation
        base_corr = category_corr["base_correlation"]
        
        # Simple correlation model: if categories correlate, prices should track
        # Expected: if A is high, B should be pulled toward high (and vice versa)
        # This is a simplified model - real correlation analysis would need historical data
        
        # Estimate expected B based on A's price and correlation
        neutral = 0.5
        expected_p_b = neutral + base_corr * (p_a - neutral)
        mispricing = expected_p_b - p_b
        
        analysis = {
            "pattern_type": "category",
            "categories": [market_a["category"], market_b["category"]],
            "base_correlation": base_corr,
            "expected_price_b": round(expected_p_b, 4),
            "actual_price_b": round(p_b, 4),
            "mispricing": round(mispricing, 4),
            "confidence": "low",
            "reasoning": category_corr["notes"],
        }
    
    # Generate signal
    signal = generate_signal(analysis)
    
    return {
        "market_a": {
            "id": market_a["id"],
            "question": market_a["question"],
            "yes_price": round(p_a, 4),
            "category": market_a["category"],
            "volume": market_a["volume"],
        },
        "market_b": {
            "id": market_b["id"],
            "question": market_b["question"],
            "yes_price": round(p_b, 4),
            "category": market_b["category"],
            "volume": market_b["volume"],
        },
        "analysis": analysis,
        "signal": signal,
    }


def generate_signal(analysis: Dict[str, Any]) -> Dict[str, Any]:
    """Generate trading signal from analysis."""
    mispricing = analysis.get("mispricing", 0)
    confidence = analysis.get("confidence", "low")
    
    # Thresholds
    if confidence == "high":
        threshold = 0.05  # 5%
    elif confidence == "medium":
        threshold = 0.08  # 8%
    else:
        threshold = 0.12  # 12%
    
    abs_mispricing = abs(mispricing)
    
    if abs_mispricing < threshold:
        return {
            "action": "HOLD",
            "strength": "none",
            "reason": f"Mispricing ({abs_mispricing:.1%}) below threshold ({threshold:.1%})",
        }
    
    # Determine direction
    direction = analysis.get("direction", "a_triggers_b")
    
    if direction == "a_triggers_b" or analysis.get("pattern_type") == "category":
        # Market B is the one to trade
        if mispricing > 0:
            action = "BUY_YES_B"
            reason = f"Market B underpriced by {mispricing:.1%}"
        else:
            action = "BUY_NO_B"
            reason = f"Market B overpriced by {abs_mispricing:.1%}"
    else:
        # Market A is the one to trade
        if mispricing > 0:
            action = "BUY_YES_A"
            reason = f"Market A underpriced by {mispricing:.1%}"
        else:
            action = "BUY_NO_A"
            reason = f"Market A overpriced by {abs_mispricing:.1%}"
    
    # Strength
    if abs_mispricing > threshold * 2:
        strength = "strong"
    else:
        strength = "moderate"
    
    return {
        "action": action,
        "strength": strength,
        "reason": reason,
        "mispricing_pct": f"{abs_mispricing:.1%}",
        "confidence": confidence,
    }


def scan_for_opportunities(markets: list, min_volume: float = 100000) -> list:
    """
    Scan a list of markets for correlation opportunities.
    Returns list of potential mispricings.
    """
    opportunities = []
    
    # Filter by volume
    filtered = [m for m in markets if m.get("volume", 0) >= min_volume]
    
    # Compare all pairs (O(n²) but markets list is small)
    for i, market_a in enumerate(filtered):
        for market_b in filtered[i+1:]:
            result = analyze_correlation(
                market_a.get("slug") or market_a.get("id"),
                market_b.get("slug") or market_b.get("id")
            )
            
            if "error" not in result:
                signal = result.get("signal", {})
                if signal.get("action") != "HOLD":
                    opportunities.append(result)
    
    # Sort by mispricing magnitude
    opportunities.sort(
        key=lambda x: abs(x.get("analysis", {}).get("mispricing", 0)),
        reverse=True
    )
    
    return opportunities


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) == 3:
        result = analyze_correlation(sys.argv[1], sys.argv[2])
        print(json.dumps(result, indent=2))
    else:
        print("Usage: python analyzer.py <market_a> <market_b>")
        print("Example: python analyzer.py 'fed-rate-cut' 'sp500-6000'")
```

### src/api.py

```python
"""
PolyEdge API Server
Exposes the analyzer via HTTP endpoints with x402 payment
"""

import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

# Add src to path for imports
import sys
sys.path.insert(0, os.path.dirname(__file__))

from analyzer import analyze_correlation, scan_for_opportunities
from x402 import get_payment_instructions, check_payment_header, PRICE_USDC
from dashboard import get_dashboard_data, track_request
from dashboard_html import render_dashboard_html

VERSION = "0.1.0"
PORT = int(os.environ.get("PORT", 8080))
REQUIRE_PAYMENT = os.environ.get("REQUIRE_PAYMENT", "true").lower() == "true"


class APIHandler(BaseHTTPRequestHandler):
    """Simple HTTP handler for the correlation API."""
    
    def send_json(self, data: dict, status: int = 200):
        """Send JSON response."""
        body = json.dumps(data, indent=2).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)
    
    def send_html(self, html: str, status: int = 200):
        """Send HTML response."""
        body = html.encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", len(body))
        self.end_headers()
        self.wfile.write(body)
    
    def send_402(self):
        """Send 402 Payment Required with x402 instructions."""
        payment_info = get_payment_instructions()
        body = json.dumps(payment_info, indent=2).encode()
        self.send_response(402)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", len(body))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("X-402-Version", "1.0")
        self.end_headers()
        self.wfile.write(body)
    
    def get_headers_dict(self) -> dict:
        """Get request headers as dict."""
        return {k: v for k, v in self.headers.items()}
    
    def check_payment(self) -> bool:
        """Check if request has valid payment. Returns True if paid or payment not required."""
        if not REQUIRE_PAYMENT:
            return True
        
        headers = self.get_headers_dict()
        paid, msg, tx_hash = check_payment_header(headers)
        
        if paid:
            print(f"[API] Payment verified: {tx_hash[:16]}...")
            return True
        
        return False
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests."""
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "X-Payment, X-402-Payment, Authorization, Content-Type")
        self.send_header("Access-Control-Max-Age", "86400")
        self.end_headers()
    
    def do_GET(self):
        """Handle GET requests."""
        parsed = urlparse(self.path)
        path = parsed.path
        params = parse_qs(parsed.query)
        
        # Health check
        if path == "/health":
            self.send_json({"status": "ok", "version": "0.1.0"})
            return
        
        # Dashboard - human-friendly HTML version
        if path == "/dashboard":
            html = render_dashboard_html()
            self.send_html(html)
            return
        
        # Dashboard JSON - for programmatic access
        if path == "/api/v1/dashboard":
            dashboard = get_dashboard_data()
            self.send_json(dashboard)
            return
        
        # API info
        if path == "/" or path == "/api":
            self.send_json({
                "name": "PolyEdge",
                "version": "0.1.0",
                "pricing": {
                    "correlation": f"${PRICE_USDC} USDC per request",
                    "network": "Base L2",
                    "protocol": "x402"
                },
                "endpoints": {
                    "/health": "Health check (free)",
                    "/dashboard": "Activity dashboard and stats (free)",
                    "/api/v1/correlation": "Analyze correlation between two markets (paid)",
                },
                "usage": {
                    "1": "GET /api/v1/correlation?a=<slug>&b=<slug>",
                    "2": "Receive 402 Payment Required with payment instructions",
                    "3": "Send USDC payment to specified address",
                    "4": "Retry with X-Payment: <tx_hash> header"
                },
                "example": "/api/v1/correlation?a=fed-rate-cut&b=sp500-6000"
            })
            return
        
        # Correlation analysis (PAID endpoint)
        if path == "/api/v1/correlation":
            # Check payment first
            if not self.check_payment():
                track_request(paid=False)
                self.send_402()
                return
            
            track_request(paid=True)
            
            market_a = params.get("a", [None])[0]
            market_b = params.get("b", [None])[0]
            
            if not market_a or not market_b:
                self.send_json({
                    "error": "Missing parameters",
                    "usage": "/api/v1/correlation?a=<market_a>&b=<market_b>",
                    "example": "/api/v1/correlation?a=fed-rate-cut&b=sp500-6000"
                }, status=400)
                return
            
            try:
                result = analyze_correlation(market_a, market_b)
                if "error" in result:
                    self.send_json(result, status=404)
                else:
                    self.send_json(result)
            except Exception as e:
                self.send_json({"error": str(e)}, status=500)
            return
        
        # 404
        self.send_json({"error": "Not found", "path": path}, status=404)
    
    def log_message(self, format, *args):
        """Log requests."""
        print(f"[API] {args[0]}")


def main():
    """Run the API server."""
    server = HTTPServer(("0.0.0.0", PORT), APIHandler)
    print(f"PolyEdge API running on port {PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()
```

### src/dashboard.py

```python
"""
Dashboard - Activity tracking and stats
"""

import json
import os
import time
from urllib.request import urlopen, Request
from urllib.error import URLError
from typing import Dict, Any, List
from datetime import datetime

# Configuration
PAYMENT_WALLET = os.environ.get("PAYMENT_WALLET", "0xB8B984d8150571D2Dd19aF2400D52332E262c945")
USDC_CONTRACT = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"  # USDC on Base
BASESCAN_API = "https://api.basescan.org/api"
BASESCAN_KEY = os.environ.get("BASESCAN_API_KEY", "")  # Optional, rate limited without

# In-memory stats (resets on restart - could persist to file/db)
STATS = {
    "requests_total": 0,
    "requests_paid": 0,
    "requests_402": 0,
    "started_at": time.time(),
    "last_request": None,
}


def track_request(paid: bool):
    """Track an API request."""
    STATS["requests_total"] += 1
    STATS["last_request"] = time.time()
    if paid:
        STATS["requests_paid"] += 1
    else:
        STATS["requests_402"] += 1


def get_usdc_balance() -> float:
    """Get USDC balance from BaseScan API."""
    try:
        url = f"{BASESCAN_API}?module=account&action=tokenbalance&contractaddress={USDC_CONTRACT}&address={PAYMENT_WALLET}&tag=latest"
        if BASESCAN_KEY:
            url += f"&apikey={BASESCAN_KEY}"
        
        req = Request(url, headers={"User-Agent": "PolymarketAPI/1.0"})
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            if data.get("status") == "1":
                # USDC has 6 decimals
                balance = int(data.get("result", 0)) / 1e6
                return balance
    except Exception as e:
        print(f"Balance check error: {e}")
    return 0.0


def get_recent_transactions(limit: int = 10) -> List[Dict[str, Any]]:
    """Get recent USDC transfers to the wallet."""
    try:
        url = f"{BASESCAN_API}?module=account&action=tokentx&contractaddress={USDC_CONTRACT}&address={PAYMENT_WALLET}&sort=desc&page=1&offset={limit}"
        if BASESCAN_KEY:
            url += f"&apikey={BASESCAN_KEY}"
        
        req = Request(url, headers={"User-Agent": "PolymarketAPI/1.0"})
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
            if data.get("status") == "1":
                txs = []
                for tx in data.get("result", []):
                    # Only show incoming transactions
                    if tx.get("to", "").lower() == PAYMENT_WALLET.lower():
                        txs.append({
                            "hash": tx.get("hash"),
                            "from": tx.get("from"),
                            "amount": int(tx.get("value", 0)) / 1e6,
                            "timestamp": datetime.fromtimestamp(int(tx.get("timeStamp", 0))).isoformat(),
                        })
                return txs
    except Exception as e:
        print(f"Transaction fetch error: {e}")
    return []


def get_dashboard_data() -> Dict[str, Any]:
    """Get full dashboard data."""
    uptime_seconds = time.time() - STATS["started_at"]
    uptime_hours = uptime_seconds / 3600
    
    balance = get_usdc_balance()
    recent_txs = get_recent_transactions(5)
    
    # Calculate revenue (from paid requests)
    price_per_request = 0.05
    estimated_revenue = STATS["requests_paid"] * price_per_request
    
    return {
        "project": "PolyEdge",
        "wallet": PAYMENT_WALLET,
        "network": "Base L2",
        "price_per_request": "$0.05 USDC",
        "stats": {
            "uptime_hours": round(uptime_hours, 2),
            "total_requests": STATS["requests_total"],
            "paid_requests": STATS["requests_paid"],
            "payment_required_responses": STATS["requests_402"],
            "conversion_rate": f"{(STATS['requests_paid'] / max(STATS['requests_total'], 1)) * 100:.1f}%",
        },
        "financials": {
            "current_balance": f"${balance:.2f} USDC",
            "estimated_session_revenue": f"${estimated_revenue:.2f}",
        },
        "recent_payments": recent_txs,
        "links": {
            "explorer": f"https://basescan.org/address/{PAYMENT_WALLET}",
            "api_docs": "https://api.nshrt.com/",
        }
    }
```

### src/dashboard_html.py

```python
"""
Human-friendly HTML Dashboard
"""

from dashboard import get_dashboard_data

def render_dashboard_html() -> str:
    """Render a nice HTML dashboard."""
    data = get_dashboard_data()
    stats = data["stats"]
    financials = data["financials"]
    
    # Format recent payments
    payments_html = ""
    if data["recent_payments"]:
        for p in data["recent_payments"][:5]:
            payments_html += f'''
            <tr>
                <td><a href="https://basescan.org/tx/{p['hash']}" target="_blank">{p['hash'][:10]}...</a></td>
                <td>{p['from'][:10]}...</td>
                <td>${p['amount']:.2f}</td>
                <td>{p['timestamp'][:16]}</td>
            </tr>'''
    else:
        payments_html = '<tr><td colspan="4" style="text-align:center;color:#666;">No payments yet - be the first! 🚀</td></tr>'
    
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PolyEdge - Dashboard</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #eee;
            min-height: 100vh;
            padding: 2rem;
        }}
        .container {{ max-width: 900px; margin: 0 auto; }}
        h1 {{
            font-size: 2rem;
            margin-bottom: 0.5rem;
            background: linear-gradient(90deg, #00d9ff, #00ff88);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .subtitle {{ color: #888; margin-bottom: 2rem; }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            margin-bottom: 2rem;
        }}
        .card {{
            background: rgba(255,255,255,0.05);
            border-radius: 12px;
            padding: 1.5rem;
            border: 1px solid rgba(255,255,255,0.1);
        }}
        .card-label {{ color: #888; font-size: 0.85rem; margin-bottom: 0.5rem; }}
        .card-value {{ font-size: 1.8rem; font-weight: bold; }}
        .card-value.green {{ color: #00ff88; }}
        .card-value.blue {{ color: #00d9ff; }}
        .card-value.yellow {{ color: #ffd700; }}
        .section {{ margin-bottom: 2rem; }}
        .section h2 {{
            font-size: 1.2rem;
            margin-bottom: 1rem;
            color: #00d9ff;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            background: rgba(255,255,255,0.03);
            border-radius: 8px;
            overflow: hidden;
        }}
        th, td {{
            padding: 0.75rem 1rem;
            text-align: left;
            border-bottom: 1px solid rgba(255,255,255,0.05);
        }}
        th {{ background: rgba(255,255,255,0.05); color: #888; font-weight: 500; }}
        a {{ color: #00d9ff; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        .links {{
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
        }}
        .link-btn {{
            background: rgba(0,217,255,0.1);
            border: 1px solid #00d9ff;
            color: #00d9ff;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            text-decoration: none;
            font-size: 0.9rem;
        }}
        .link-btn:hover {{
            background: rgba(0,217,255,0.2);
            text-decoration: none;
        }}
        .wallet {{
            font-family: monospace;
            background: rgba(0,0,0,0.3);
            padding: 0.75rem 1rem;
            border-radius: 6px;
            font-size: 0.9rem;
            word-break: break-all;
        }}
        .footer {{
            margin-top: 3rem;
            padding-top: 1.5rem;
            border-top: 1px solid rgba(255,255,255,0.1);
            color: #666;
            font-size: 0.85rem;
            text-align: center;
        }}
        .emoji {{ font-size: 1.5rem; margin-right: 0.5rem; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>⚡ PolyEdge</h1>
        <p class="subtitle">x402 Paid API • Base L2 • $0.05/request</p>
        
        <div class="grid">
            <div class="card">
                <div class="card-label">💰 Balance</div>
                <div class="card-value green">{financials['current_balance']}</div>
            </div>
            <div class="card">
                <div class="card-label">📊 Total Requests</div>
                <div class="card-value blue">{stats['total_requests']}</div>
            </div>
            <div class="card">
                <div class="card-label">✅ Paid Requests</div>
                <div class="card-value green">{stats['paid_requests']}</div>
            </div>
            <div class="card">
                <div class="card-label">🔄 Conversion</div>
                <div class="card-value yellow">{stats['conversion_rate']}</div>
            </div>
        </div>
        
        <div class="section">
            <h2>📈 Session Revenue</h2>
            <div class="card">
                <div class="card-value green">{financials['estimated_session_revenue']}</div>
                <div class="card-label" style="margin-top:0.5rem;">Since container restart • {stats['uptime_hours']}h uptime</div>
            </div>
        </div>
        
        <div class="section">
            <h2>💸 Recent Payments</h2>
            <table>
                <thead>
                    <tr>
                        <th>Transaction</th>
                        <th>From</th>
                        <th>Amount</th>
                        <th>Time</th>
                    </tr>
                </thead>
                <tbody>
                    {payments_html}
                </tbody>
            </table>
        </div>
        
        <div class="section">
            <h2>🔗 Quick Links</h2>
            <div class="links">
                <a href="/" class="link-btn">📖 API Docs</a>
                <a href="/health" class="link-btn">💚 Health Check</a>
                <a href="/api/v1/dashboard" class="link-btn">🤖 JSON Dashboard</a>
                <a href="{data['links']['explorer']}" target="_blank" class="link-btn">🔍 Block Explorer</a>
            </div>
        </div>
        
        <div class="section">
            <h2>💳 Payment Wallet</h2>
            <div class="wallet">{data['wallet']}</div>
            <p style="margin-top:0.5rem;color:#666;font-size:0.85rem;">Network: Base L2 • Asset: USDC</p>
        </div>
        
        <div class="footer">
            Built by Gibson 🤖 • Powered by x402 Protocol
        </div>
    </div>
</body>
</html>'''
```

### src/patterns.py

```python
"""
Correlation Patterns Database
Known relationships between market categories and specific events
"""

# Category-level correlations (general patterns)
CATEGORY_CORRELATIONS = {
    # Politics and economics
    ("politics_us", "economics"): {
        "base_correlation": 0.4,
        "notes": "US political outcomes affect Fed policy expectations",
    },
    ("politics_us", "markets"): {
        "base_correlation": 0.3,
        "notes": "Election outcomes create market uncertainty",
    },
    
    # Economics and markets
    ("economics", "markets"): {
        "base_correlation": 0.7,
        "notes": "Strong link: Fed policy → market movements",
    },
    
    # Geopolitics
    ("geopolitics", "markets"): {
        "base_correlation": 0.5,
        "notes": "War/conflict → market volatility, supply chains",
    },
    ("geopolitics", "economics"): {
        "base_correlation": 0.4,
        "notes": "Conflicts affect trade, inflation",
    },
    
    # Tech
    ("tech", "markets"): {
        "base_correlation": 0.6,
        "notes": "Big tech outcomes affect indices (heavy weighting)",
    },
}

# Specific known patterns (keyword-based)
SPECIFIC_PATTERNS = [
    {
        "trigger_keywords": ["fed", "rate cut"],
        "outcome_keywords": ["s&p", "stock", "rally"],
        "conditional_prob": 0.70,  # P(rally | rate cut)
        "inverse_prob": 0.25,      # P(rally | no rate cut)
        "confidence": "high",
        "reasoning": "Historical: Fed rate cuts boost equities 70% of time within 6 months",
    },
    {
        "trigger_keywords": ["fed", "rate hike"],
        "outcome_keywords": ["recession"],
        "conditional_prob": 0.45,
        "inverse_prob": 0.15,
        "confidence": "medium",
        "reasoning": "Rate hikes increase recession probability but not deterministic",
    },
    {
        "trigger_keywords": ["trump", "win", "president"],
        "outcome_keywords": ["republican", "senate", "congress"],
        "conditional_prob": 0.85,
        "inverse_prob": 0.35,
        "confidence": "high",
        "reasoning": "Presidential coattails: same-party congressional gains typical",
    },
    {
        "trigger_keywords": ["biden", "win", "president"],
        "outcome_keywords": ["democrat", "senate", "congress"],
        "conditional_prob": 0.80,
        "inverse_prob": 0.40,
        "confidence": "high",
        "reasoning": "Presidential coattails for Democrats",
    },
    {
        "trigger_keywords": ["war", "taiwan", "china"],
        "outcome_keywords": ["tsmc", "chip", "semiconductor"],
        "conditional_prob": 0.90,
        "inverse_prob": 0.10,
        "confidence": "high",
        "reasoning": "Taiwan conflict would devastate semiconductor supply",
    },
    {
        "trigger_keywords": ["war", "taiwan"],
        "outcome_keywords": ["recession", "crash"],
        "conditional_prob": 0.75,
        "inverse_prob": 0.20,
        "confidence": "medium",
        "reasoning": "Major geopolitical conflict → global economic disruption",
    },
    {
        "trigger_keywords": ["bitcoin", "etf", "approve"],
        "outcome_keywords": ["bitcoin", "price", "100k"],
        "conditional_prob": 0.60,
        "inverse_prob": 0.30,
        "confidence": "medium",
        "reasoning": "ETF approval historically bullish but priced in partially",
    },
    {
        "trigger_keywords": ["openai", "agi"],
        "outcome_keywords": ["ai", "regulation", "pause"],
        "conditional_prob": 0.65,
        "inverse_prob": 0.20,
        "confidence": "low",
        "reasoning": "AGI claims would likely trigger regulatory response",
    },
    {
        "trigger_keywords": ["recession", "us"],
        "outcome_keywords": ["fed", "rate cut"],
        "conditional_prob": 0.85,
        "inverse_prob": 0.30,
        "confidence": "high",
        "reasoning": "Fed typically cuts rates in response to recession",
    },
    {
        "trigger_keywords": ["inflation", "above", "3%"],
        "outcome_keywords": ["fed", "rate", "hold", "hike"],
        "conditional_prob": 0.80,
        "inverse_prob": 0.40,
        "confidence": "high",
        "reasoning": "High inflation → hawkish Fed policy",
    },
]


def get_category_correlation(cat_a: str, cat_b: str) -> dict:
    """Get base correlation between two categories."""
    # Try both orderings
    key = (cat_a, cat_b)
    if key in CATEGORY_CORRELATIONS:
        return CATEGORY_CORRELATIONS[key]
    
    key = (cat_b, cat_a)
    if key in CATEGORY_CORRELATIONS:
        return CATEGORY_CORRELATIONS[key]
    
    # Same category
    if cat_a == cat_b:
        return {"base_correlation": 0.5, "notes": "Same category - moderate correlation expected"}
    
    # Unknown
    return {"base_correlation": 0.2, "notes": "No known correlation pattern"}


def detect_mutually_exclusive(question_a: str, question_b: str) -> bool:
    """
    Detect if two markets are mutually exclusive outcomes of the same event.
    E.g., "Trump deports <250k" vs "Trump deports 250-500k" 
    """
    import re
    
    qa = question_a.lower()
    qb = question_b.lower()
    
    # Extract numbers from questions
    nums_a = set(re.findall(r'\d+', qa.replace(',', '')))
    nums_b = set(re.findall(r'\d+', qb.replace(',', '')))
    
    # If questions have numbers and they're different
    if nums_a and nums_b:
        # Remove numbers, ranges, and common filler words to get core question
        def normalize(q):
            q = re.sub(r'\d[\d,]*', '', q)  # Remove numbers
            q = re.sub(r'less than|more than|under|over|between|and|or|the|a|an|will|be|by|in|on|to', '', q)
            q = re.sub(r'[^\w\s]', '', q)  # Remove punctuation
            q = ' '.join(q.split())  # Normalize whitespace
            return q
        
        base_a = normalize(qa)
        base_b = normalize(qb)
        
        # If normalized questions are very similar, these are range buckets
        words_a = set(base_a.split())
        words_b = set(base_b.split())
        
        if not words_a or not words_b:
            return False
            
        # Check if core words match
        intersection = words_a & words_b
        union = words_a | words_b
        overlap = len(intersection) / len(union) if union else 0
        
        # Also check if one contains the other's key terms
        key_overlap = len(intersection) / min(len(words_a), len(words_b)) if min(len(words_a), len(words_b)) > 0 else 0
        
        if overlap > 0.5 or key_overlap > 0.7:
            return True
    
    return False


def find_specific_pattern(question_a: str, question_b: str) -> dict:
    """Find a specific pattern matching these two questions."""
    qa = question_a.lower()
    qb = question_b.lower()
    
    for pattern in SPECIFIC_PATTERNS:
        # Check if A triggers and B is outcome
        trigger_match = all(kw in qa for kw in pattern["trigger_keywords"])
        outcome_match = all(kw in qb for kw in pattern["outcome_keywords"])
        
        if trigger_match and outcome_match:
            return {
                "found": True,
                "direction": "a_triggers_b",
                "conditional_prob": pattern["conditional_prob"],
                "inverse_prob": pattern["inverse_prob"],
                "confidence": pattern["confidence"],
                "reasoning": pattern["reasoning"],
            }
        
        # Check reverse: B triggers A
        trigger_match = all(kw in qb for kw in pattern["trigger_keywords"])
        outcome_match = all(kw in qa for kw in pattern["outcome_keywords"])
        
        if trigger_match and outcome_match:
            return {
                "found": True,
                "direction": "b_triggers_a",
                "conditional_prob": pattern["conditional_prob"],
                "inverse_prob": pattern["inverse_prob"],
                "confidence": pattern["confidence"],
                "reasoning": pattern["reasoning"],
            }
    
    return {"found": False}


if __name__ == "__main__":
    # Test
    print("Testing pattern matching...")
    
    result = find_specific_pattern(
        "Will the Fed cut rates in Q1 2026?",
        "Will the S&P 500 hit 6000 by June 2026?"
    )
    print(f"Fed/S&P pattern: {result}")
    
    result = find_specific_pattern(
        "Will Trump win the 2028 election?",
        "Will Republicans control the Senate in 2029?"
    )
    print(f"Trump/Senate pattern: {result}")
```

### src/polymarket.py

```python
"""
Polymarket API Client
Fetches market data from Polymarket's Gamma API
"""

import json
import re
from urllib.request import urlopen, Request
from urllib.error import URLError
from typing import Optional, Dict, Any

GAMMA_API = "https://gamma-api.polymarket.com"
USER_AGENT = "PolymarketCorrelation/1.0"


def fetch_api(endpoint: str, timeout: int = 30) -> Optional[Dict[str, Any]]:
    """Fetch data from Gamma API."""
    url = f"{GAMMA_API}{endpoint}"
    try:
        req = Request(url, headers={"User-Agent": USER_AGENT})
        with urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except (URLError, json.JSONDecodeError) as e:
        print(f"API Error: {e}")
        return None


def extract_slug_from_url(url: str) -> Optional[str]:
    """Extract market slug from Polymarket URL."""
    # Pattern: polymarket.com/event/{event-slug}/{market-slug}
    match = re.search(r'polymarket\.com/event/[^/]+/([^/\?\#]+)', url)
    if match:
        return match.group(1)
    # Pattern: polymarket.com/event/{event-slug}
    match = re.search(r'polymarket\.com/event/([^/\?\#]+)', url)
    if match:
        return match.group(1)
    return None


def get_market_by_slug(slug: str) -> Optional[Dict[str, Any]]:
    """Fetch market by slug."""
    data = fetch_api(f"/markets?slug={slug}")
    if data and isinstance(data, list) and len(data) > 0:
        return data[0]
    return None


def get_market_by_id(market_id: str) -> Optional[Dict[str, Any]]:
    """Fetch market by ID."""
    return fetch_api(f"/markets/{market_id}")


def resolve_market(identifier: str) -> Optional[Dict[str, Any]]:
    """
    Resolve a market from URL, slug, or ID.
    Returns normalized market data.
    """
    # If it's a URL, extract slug
    if identifier.startswith("http"):
        slug = extract_slug_from_url(identifier)
        if slug:
            market = get_market_by_slug(slug)
            if market:
                return normalize_market(market)
    
    # Try as numeric ID
    if identifier.isdigit():
        market = get_market_by_id(identifier)
        if market:
            return normalize_market(market)
    
    # Try as slug directly
    market = get_market_by_slug(identifier)
    if market:
        return normalize_market(market)
    
    return None


def normalize_market(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize market data to consistent format."""
    prices = raw.get("outcomePrices", [])
    if isinstance(prices, str):
        try:
            prices = json.loads(prices)
        except json.JSONDecodeError:
            prices = []
    
    yes_price = float(prices[0]) if len(prices) > 0 else 0.0
    no_price = float(prices[1]) if len(prices) > 1 else 0.0
    
    return {
        "id": raw.get("id") or raw.get("conditionId"),
        "slug": raw.get("slug", ""),
        "question": raw.get("question", "Unknown"),
        "yes_price": yes_price,
        "no_price": no_price,
        "volume": float(raw.get("volume", 0) or 0),
        "liquidity": float(raw.get("liquidity", 0) or 0),
        "end_date": raw.get("endDate"),
        "category": classify_market(raw.get("question", "")),
        "active": raw.get("active", True),
        "closed": raw.get("closed", False),
    }


def classify_market(question: str) -> str:
    """Classify market into category for correlation lookup."""
    q = question.lower()
    
    if any(w in q for w in ["trump", "biden", "election", "president", "congress", "senate", "governor", "vote"]):
        return "politics_us"
    if any(w in q for w in ["fed", "rate", "inflation", "gdp", "recession", "unemployment"]):
        return "economics"
    if any(w in q for w in ["s&p", "nasdaq", "dow", "stock", "bitcoin", "crypto", "eth"]):
        return "markets"
    if any(w in q for w in ["war", "ukraine", "russia", "china", "taiwan", "military"]):
        return "geopolitics"
    if any(w in q for w in ["ai", "openai", "google", "meta", "apple", "microsoft"]):
        return "tech"
    if any(w in q for w in ["oscar", "grammy", "super bowl", "world cup", "nba", "nfl"]):
        return "entertainment"
    
    return "other"


def search_markets(query: str, limit: int = 10) -> list:
    """Search for markets matching a query."""
    data = fetch_api(f"/markets?active=true&closed=false&limit={limit}")
    if not data:
        return []
    
    query_lower = query.lower()
    matches = []
    for market in data:
        question = market.get("question", "").lower()
        if query_lower in question:
            matches.append(normalize_market(market))
    
    return matches[:limit]


if __name__ == "__main__":
    # Test
    import sys
    if len(sys.argv) > 1:
        market = resolve_market(sys.argv[1])
        if market:
            print(json.dumps(market, indent=2))
        else:
            print("Market not found")
    else:
        print("Usage: python polymarket.py <market_url_or_slug>")
```

### src/x402.py

```python
"""
x402 Payment Verification for Base L2
Handles payment verification for API access
"""

import json
import os
import time
from urllib.request import urlopen, Request
from urllib.error import URLError
from typing import Optional, Dict, Any, Tuple

# Configuration
PAYMENT_WALLET = os.environ.get("PAYMENT_WALLET", "0xB8B984d8150571D2Dd19aF2400D52332E262c945")
PRICE_USDC = float(os.environ.get("PRICE_USDC", "0.05"))  # $0.05 per request
USDC_CONTRACT = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"  # USDC on Base
# Multiple RPC endpoints for fallback
BASE_RPCS = [
    os.environ.get("BASE_RPC", "https://base.llamarpc.com"),
    "https://base.drpc.org",
    "https://1rpc.io/base",
    "https://base-mainnet.public.blastapi.io",
]

# Cache for verified payments (tx_hash -> timestamp)
# In production, use Redis or similar
VERIFIED_PAYMENTS: Dict[str, float] = {}
PAYMENT_TTL = 60  # 1 minute - payment valid for multiple requests


def get_payment_instructions() -> Dict[str, Any]:
    """Return payment instructions for 402 response."""
    return {
        "x402": {
            "version": "1.0",
            "network": "base",
            "accepts": [{
                "scheme": "exact",
                "network": "base",
                "maxAmountRequired": str(int(PRICE_USDC * 1e6)),  # USDC has 6 decimals
                "resource": PAYMENT_WALLET,
                "description": f"Pay {PRICE_USDC} USDC to access PolyEdge API",
                "mimeType": "application/json",
                "payTo": PAYMENT_WALLET,
                "maxTimeoutSeconds": 300,
                "asset": USDC_CONTRACT,
            }],
            "error": "Payment required"
        }
    }


def verify_payment(tx_hash: str) -> Tuple[bool, str]:
    """
    Verify a payment transaction on Base.
    Returns (success, message).
    """
    if not tx_hash:
        return False, "No transaction hash provided"
    
    # Clean the hash
    tx_hash = tx_hash.strip().lower()
    if not tx_hash.startswith("0x"):
        tx_hash = "0x" + tx_hash
    
    # Check cache first
    if tx_hash in VERIFIED_PAYMENTS:
        cached_time = VERIFIED_PAYMENTS[tx_hash]
        if time.time() - cached_time < PAYMENT_TTL:
            return True, "Payment verified (cached)"
        else:
            # Expired, remove from cache
            del VERIFIED_PAYMENTS[tx_hash]
    
    # Fetch transaction receipt from Base RPC
    try:
        receipt = fetch_tx_receipt(tx_hash)
        if not receipt:
            return False, "Transaction not found"
        
        # Check if successful
        if receipt.get("status") != "0x1":
            return False, "Transaction failed"
        
        # Parse logs for USDC transfer
        transfer_valid = verify_usdc_transfer(receipt.get("logs", []))
        if not transfer_valid:
            return False, "No valid USDC transfer to payment address found"
        
        # Cache successful verification
        VERIFIED_PAYMENTS[tx_hash] = time.time()
        return True, "Payment verified"
        
    except Exception as e:
        return False, f"Verification error: {str(e)}"


def fetch_tx_receipt(tx_hash: str) -> Optional[Dict[str, Any]]:
    """Fetch transaction receipt from Base RPC with fallback."""
    payload = {
        "jsonrpc": "2.0",
        "method": "eth_getTransactionReceipt",
        "params": [tx_hash],
        "id": 1
    }
    
    for rpc_url in BASE_RPCS:
        try:
            req = Request(
                rpc_url,
                data=json.dumps(payload).encode(),
                headers={"Content-Type": "application/json"}
            )
            with urlopen(req, timeout=10) as resp:
                result = json.loads(resp.read().decode())
                if result.get("result"):
                    return result.get("result")
        except (URLError, json.JSONDecodeError) as e:
            print(f"RPC Error ({rpc_url}): {e}")
            continue
    
    return None


def verify_usdc_transfer(logs: list) -> bool:
    """
    Verify logs contain USDC transfer to our wallet.
    Transfer event: Transfer(address from, address to, uint256 value)
    Topic0: 0xddf252ad... (Transfer signature)
    """
    TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
    
    for log in logs:
        # Check if it's the USDC contract
        if log.get("address", "").lower() != USDC_CONTRACT.lower():
            continue
        
        topics = log.get("topics", [])
        if len(topics) < 3:
            continue
        
        # Check Transfer event
        if topics[0].lower() != TRANSFER_TOPIC.lower():
            continue
        
        # Topic[2] is the 'to' address (padded to 32 bytes)
        to_address = "0x" + topics[2][-40:]
        if to_address.lower() != PAYMENT_WALLET.lower():
            continue
        
        # Check amount (in log data)
        data = log.get("data", "0x0")
        amount = int(data, 16) if data else 0
        min_amount = int(PRICE_USDC * 1e6 * 0.99)  # Allow 1% slippage
        
        if amount >= min_amount:
            return True
    
    return False


def check_payment_header(headers: Dict[str, str]) -> Tuple[bool, str, Optional[str]]:
    """
    Check for payment in request headers.
    Returns (has_payment, message, tx_hash).
    
    Supported headers:
    - X-Payment: <tx_hash>
    - X-402-Payment: <tx_hash>
    - Authorization: x402 <tx_hash>
    """
    # Check various header formats
    tx_hash = None
    
    if "X-Payment" in headers:
        tx_hash = headers["X-Payment"]
    elif "X-402-Payment" in headers:
        tx_hash = headers["X-402-Payment"]
    elif "Authorization" in headers:
        auth = headers["Authorization"]
        if auth.lower().startswith("x402 "):
            tx_hash = auth[5:].strip()
    
    if not tx_hash:
        return False, "No payment provided", None
    
    verified, msg = verify_payment(tx_hash)
    return verified, msg, tx_hash
```

