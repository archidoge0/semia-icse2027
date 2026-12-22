---
name: yfinance
description: Access Yahoo Finance data — stock prices, history, financials, options, dividends, news, and market screeners
---

# YFinance MCP Server

Access real-time and historical financial data from Yahoo Finance. This MCP server provides 12 tools covering stock prices, company fundamentals, analyst recommendations, options chains, dividends, market movers, and news.

## Available Tools

### Stock Data (7 tools)

#### `tool_get_stock_price` — Current Price & Trading Metrics
```
tool_get_stock_price(symbol: "AAPL")
tool_get_stock_price(symbol: "BBCA.JK")
```
Returns: current price, change %, open, day high/low, volume, 52-week range, market cap, P/E, dividend yield, direction (▲/▼).

#### `tool_get_stock_info` — Company Details
```
tool_get_stock_info(symbol: "MSFT")
```
Returns: sector, industry, full name, market cap, P/E, P/B, profit margins, revenue growth, analyst price targets, business description.

#### `tool_get_history` — Historical OHLCV Data
```
tool_get_history(symbol: "AAPL", period: "1mo", interval: "1d")
tool_get_history(symbol: "BBCA.JK", period: "1y", interval: "1wk")
tool_get_history(symbol: "BTC-USD", period: "5y", interval: "1mo")
```
- **period**: `1d`, `5d`, `1mo`, `3mo`, `6mo`, `1y`, `2y`, `5y`, `10y`, `ytd`, `max`
- **interval**: `1m`, `2m`, `5m`, `15m`, `30m`, `60m`, `90m`, `1h`, `1d`, `5d`, `1wk`, `1mo`, `3mo`

#### `tool_get_financials` — Financial Statements
```
tool_get_financials(symbol: "AAPL", statement_type: "income", quarterly: false)
tool_get_financials(symbol: "MSFT", statement_type: "balance_sheet", quarterly: true)
tool_get_financials(symbol: "GOOG", statement_type: "all")
```
- **statement_type**: `income`, `balance_sheet`, `cash_flow`, `all`

#### `tool_get_recommendations` — Analyst Ratings
```
tool_get_recommendations(symbol: "TSLA")
```
Returns: recommendation trends (strongBuy, buy, hold, sell, strongSell), price targets (low, mean, median, high), and recent upgrades/downgrades.

#### `tool_get_options` — Options Chain
```
tool_get_options(symbol: "AAPL")
tool_get_options(symbol: "TSLA", expiration: "2025-03-21")
```
Returns: calls and puts with strike, last price, bid, ask, volume, open interest, implied volatility. Lists available expiration dates.

#### `tool_get_dividends` — Dividend History
```
tool_get_dividends(symbol: "JNJ")
tool_get_dividends(symbol: "BBCA.JK")
```
Returns: current yield, ex-date, payment rate, and historical dividend payments.

---

### Market Analysis (3 tools)

#### `tool_compare_stocks` — Side-by-Side Comparison
```
tool_compare_stocks(symbols: "AAPL,MSFT,GOOG")
tool_compare_stocks(symbols: "BBCA.JK BBRI.JK BMRI.JK")
```
Compares up to 10 stocks on: price, change %, market cap, P/E, dividend yield, margins, revenue growth, analyst rating. Symbols can be comma or space separated.

#### `tool_get_market_movers` — Top Movers
```
tool_get_market_movers(mover_type: "gainers")
tool_get_market_movers(mover_type: "losers")
tool_get_market_movers(mover_type: "most_active")
```

#### `tool_screen_stocks` — Stock Screener
```
tool_screen_stocks(sector: "Technology", min_market_cap: 1000000000)
tool_screen_stocks(max_pe_ratio: 15, min_dividend_yield: 0.03)
tool_screen_stocks(sector: "Healthcare", exchange: "NMS")
```
All filters are optional and combinable:
- **sector**: `Technology`, `Healthcare`, `Financial Services`, `Energy`, etc.
- **min_market_cap**: in USD (e.g., `1000000000` = $1B)
- **max_pe_ratio**: max trailing P/E (e.g., `25`)
- **min_dividend_yield**: as decimal (e.g., `0.03` = 3%)
- **exchange**: `NMS` (NASDAQ), `NYQ` (NYSE), etc.

---

### Search & News (2 tools)

#### `tool_search_stocks` — Find Tickers
```
tool_search_stocks(query: "Apple", max_results: 5)
tool_search_stocks(query: "semiconductor ETF")
tool_search_stocks(query: "bank indonesia")
```
Searches stocks, ETFs, mutual funds, indices by name, ticker, or keyword.

#### `tool_get_news` — Latest News
```
tool_get_news(symbol: "AAPL", max_items: 5)
tool_get_news(symbol: "TSLA")
```
Returns: title, publisher, link, publish time, and thumbnail for each article.

---

## Supported Markets

This server works with **any ticker supported by Yahoo Finance**:

| Market | Examples |
|--------|----------|
| US Stocks | AAPL, MSFT, GOOG, TSLA, AMZN |
| Indonesia (IDX) | BBCA.JK, BBRI.JK, TLKM.JK, BMRI.JK |
| Japan (TSE) | 7203.T (Toyota), 6758.T (Sony) |
| UK (LSE) | SHEL.L, AZN.L, HSBA.L |
| Hong Kong (HKEX) | 0700.HK (Tencent), 9988.HK (Alibaba) |
| ETFs | SPY, QQQ, VTI, VOO, ARKK |
| Crypto | BTC-USD, ETH-USD, SOL-USD |
| Indices | ^GSPC (S&P 500), ^IXIC (NASDAQ), ^JKSE (IDX) |
| Forex | USDIDR=X, EURUSD=X, GBPUSD=X |

## Common Usage Patterns

### Investment Research
1. `tool_search_stocks` → find the ticker
2. `tool_get_stock_info` → understand the company
3. `tool_get_financials` → analyze fundamentals
4. `tool_get_recommendations` → check analyst sentiment
5. `tool_get_history` → review price trends

### Portfolio Monitoring
1. `tool_compare_stocks` → compare your holdings
2. `tool_get_stock_price` → check current prices
3. `tool_get_news` → stay updated on each position

### Market Discovery
1. `tool_get_market_movers` → find trending stocks
2. `tool_screen_stocks` → filter by criteria
3. `tool_get_stock_info` → deep dive on candidates

---

## Installation

### Quick Install (install.sh)

The included `install.sh` automates everything — uv setup, Python 3.12 venv, package install, mcporter config, and OpenClaw skill registration:

```bash
# Clone the repository on your server
git clone https://github.com/rizkydwicmt/yfinance-mcp-server.git
cd yfinance-mcp-server

# Run the installer
chmod +x install.sh
./install.sh
```

The installer will:
1. ✅ Check for `pyproject.toml` in the project directory
2. ✅ Install `uv` if not already present
3. ✅ Create a Python 3.12 virtual environment
4. ✅ Install `yfinance-mcp-server` + all dependencies
5. ✅ Verify all 12 tools load correctly
6. ✅ Add `yfinance` to your mcporter config (auto-detected)
7. ✅ Install `SKILL.md` to OpenClaw skills directory

### Environment Variables

Customize the installer behavior with environment variables:

```bash
# Change project location
YFINANCE_PROJECT_DIR=/opt/mcp/yfinance ./install.sh

# Use a different Python version
YFINANCE_PYTHON_VERSION=3.11 ./install.sh

# Custom venv location
YFINANCE_VENV_DIR=/opt/venvs/yfinance ./install.sh

# Specify mcporter config path
MCPORTER_CONFIG=/etc/clawd/mcporter.json ./install.sh

# Custom OpenClaw directory
CLAWD_DIR=/opt/clawd ./install.sh

# Skip mcporter / skill steps
SKIP_MCPORTER=true ./install.sh
SKIP_SKILL=true ./install.sh
```

### Manual Install

```bash
# 1. Clone repository
git clone https://github.com/rizkydwicmt/yfinance-mcp-server.git
cd yfinance-mcp-server

# 2. Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# 3. Create venv + install
uv venv .venv --python 3.12
uv pip install -e . --python .venv/bin/python

# 4. Add to mcporter.json
# {"mcpServers": {"yfinance": {"command": "/path/to/.venv/bin/yfin-mcp"}}}

# 5. Install skill
mkdir -p ${CLAWD_DIR}/skills/yfinance
cp SKILL.md ${CLAWD_DIR}/skills/yfinance/SKILL.md
```

### Verify

```bash
# Check tools load
mcporter --config ${CLAWD_DIR}/config/mcporter.json list yfinance --schema

# Live test
mcporter --config ${CLAWD_DIR}/config/mcporter.json call yfinance.tool_get_stock_price symbol=AAPL
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rizkydwicmt",
  "slug": "yfinance-mcp-server",
  "displayName": "Yfinance",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1771314284097,
    "commit": "https://github.com/openclaw/skills/commit/71e949b75915dddc50c855834c7115de104febc8"
  },
  "history": []
}
```

### install.sh

```shell
#!/usr/bin/env bash
# ╔══════════════════════════════════════════════════════════════╗
# ║           YFinance MCP Server — Install Script               ║
# ║                                                              ║
# ║  Installs the yfinance MCP server, registers it in           ║
# ║  mcporter, and optionally installs the OpenClaw skill.       ║
# ╚══════════════════════════════════════════════════════════════╝
set -euo pipefail

# ── Configurable Defaults ────────────────────────────────────────
PROJECT_DIR="${YFINANCE_PROJECT_DIR:-$(cd "$(dirname "$0")" && pwd)}"
PYTHON_VERSION="${YFINANCE_PYTHON_VERSION:-3.12}"
VENV_DIR="${YFINANCE_VENV_DIR:-$PROJECT_DIR/.venv}"
REPO_URL="${YFINANCE_REPO_URL:-https://github.com/rizkydwicmt/yfinance-mcp-server.git}"
MCPORTER_CONFIG="${MCPORTER_CONFIG:-}"
CLAWD_DIR="${CLAWD_DIR:-/root/clawd}"
SKILLS_DIR="${CLAWD_DIR}/skills/yfinance"
SKIP_SKILL="${SKIP_SKILL:-false}"
SKIP_MCPORTER="${SKIP_MCPORTER:-false}"
AUTO_YES="${YFINANCE_YES:-false}"

# ── Colors & Helpers ─────────────────────────────────────────────
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

info()    { echo -e "${BLUE}ℹ${NC}  $*"; }
success() { echo -e "${GREEN}✅${NC} $*"; }
warn()    { echo -e "${YELLOW}⚠${NC}  $*"; }
error()   { echo -e "${RED}❌${NC} $*" >&2; }
step()    { echo -e "\n${CYAN}${BOLD}── $* ──${NC}"; }

# ── Banner ───────────────────────────────────────────────────────
echo -e "${BOLD}"
echo "╔══════════════════════════════════════════════════════════╗"
echo "║         YFinance MCP Server — Installer v1.0            ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo -e "${NC}"
echo "  Project:  $PROJECT_DIR"
echo "  Python:   $PYTHON_VERSION"
echo "  Venv:     $VENV_DIR"
echo ""

# ── Pre-flight Checks ───────────────────────────────────────────
step "1/6 — Pre-flight Checks"

if [ ! -f "$PROJECT_DIR/pyproject.toml" ]; then
    info "pyproject.toml not found in $PROJECT_DIR"
    info "Bootstrapping project by cloning from GitHub..."

    if ! command -v git &>/dev/null; then
        error "git is required to clone the repository."
        exit 1
    fi

    CLONE_DIR="$PROJECT_DIR/yfinance-mcp-server"
    if [ -f "$CLONE_DIR/pyproject.toml" ]; then
        info "Using existing clone at $CLONE_DIR"
    else
        git clone "$REPO_URL" "$CLONE_DIR" 2>&1
    fi

    PROJECT_DIR="$CLONE_DIR"
    if [ -z "${YFINANCE_VENV_DIR:-}" ]; then
        VENV_DIR="$PROJECT_DIR/.venv"
    fi
    success "Project bootstrapped at $PROJECT_DIR"
fi
success "Project directory found"

# ── Install uv (if not present) ─────────────────────────────────
step "2/6 — Python Environment (uv)"

UV_BIN=""
if command -v uv &>/dev/null; then
    UV_BIN="$(command -v uv)"
    success "uv already installed at $UV_BIN"
elif [ -f "$HOME/.local/bin/uv" ]; then
    UV_BIN="$HOME/.local/bin/uv"
    success "uv found at $UV_BIN"
elif [ -f "/root/.local/bin/uv" ]; then
    UV_BIN="/root/.local/bin/uv"
    success "uv found at $UV_BIN"
else
    info "Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh 2>&1
    if [ -f "$HOME/.local/bin/uv" ]; then
        UV_BIN="$HOME/.local/bin/uv"
    elif [ -f "/root/.local/bin/uv" ]; then
        UV_BIN="/root/.local/bin/uv"
    else
        error "Failed to install uv. Install manually: https://docs.astral.sh/uv/"
        exit 1
    fi
    success "uv installed at $UV_BIN"
fi

# ── Create Virtual Environment ──────────────────────────────────
step "3/6 — Virtual Environment"

if [ -d "$VENV_DIR" ] && [ -f "$VENV_DIR/bin/python" ]; then
    EXISTING_VER=$("$VENV_DIR/bin/python" --version 2>&1 | awk '{print $2}')
    info "Existing venv found (Python $EXISTING_VER)"
    if [ "$AUTO_YES" = "true" ]; then
        response="y"
    else
        read -r -p "  Recreate venv? [y/N] " response
    fi
    if [[ "$response" =~ ^[Yy]$ ]]; then
        rm -rf "$VENV_DIR"
        info "Removed old venv"
    else
        info "Keeping existing venv"
    fi
fi

if [ ! -d "$VENV_DIR" ]; then
    info "Creating venv with Python $PYTHON_VERSION..."
    "$UV_BIN" venv "$VENV_DIR" --python "$PYTHON_VERSION" 2>&1
    success "Venv created at $VENV_DIR"
else
    success "Venv ready at $VENV_DIR"
fi

# ── Install Package ─────────────────────────────────────────────
step "4/6 — Install Package"

info "Installing yfinance-mcp-server + dependencies..."
"$UV_BIN" pip install -e "$PROJECT_DIR" --python "$VENV_DIR/bin/python" 2>&1 | tail -5
success "Package installed"

# Verify entry point
if [ -f "$VENV_DIR/bin/yfin-mcp" ]; then
    success "Entry point: $VENV_DIR/bin/yfin-mcp"
else
    error "Entry point yfin-mcp not found in $VENV_DIR/bin/"
    exit 1
fi

# Verify tools load
info "Verifying tools load..."
TOOL_COUNT=$("$VENV_DIR/bin/python" -c "
from yfinance_mcp.server import mcp
print(len(mcp._tool_manager._tools))
" 2>&1)

if [ "$TOOL_COUNT" = "12" ]; then
    success "All 12 tools loaded"
else
    warn "Expected 12 tools, got: $TOOL_COUNT"
fi

# ── Configure mcporter ──────────────────────────────────────────
step "5/6 — mcporter Configuration"

if [ "$SKIP_MCPORTER" = "true" ]; then
    info "Skipping mcporter config (SKIP_MCPORTER=true)"
else
    # Auto-detect mcporter config
    if [ -z "$MCPORTER_CONFIG" ]; then
        if [ -f "$CLAWD_DIR/config/mcporter.json" ]; then
            MCPORTER_CONFIG="$CLAWD_DIR/config/mcporter.json"
        elif [ -f "./config/mcporter.json" ]; then
            MCPORTER_CONFIG="./config/mcporter.json"
        fi
    fi

    if [ -n "$MCPORTER_CONFIG" ] && [ -f "$MCPORTER_CONFIG" ]; then
        info "mcporter config: $MCPORTER_CONFIG"

        # Check if yfinance already configured
        if grep -q '"yfinance"' "$MCPORTER_CONFIG" 2>/dev/null; then
            info "yfinance already in mcporter config"
            if [ "$AUTO_YES" = "true" ]; then
                response="y"
            else
                read -r -p "  Update command path? [y/N] " response
            fi
            if [[ ! "$response" =~ ^[Yy]$ ]]; then
                success "Keeping existing mcporter config"
            else
                # Update the command path using Python
                python3 -c "
import json
config = json.load(open('$MCPORTER_CONFIG'))
config['mcpServers']['yfinance']['command'] = '$VENV_DIR/bin/yfin-mcp'
json.dump(config, open('$MCPORTER_CONFIG', 'w'), indent=2)
print('Updated')
" 2>&1
                success "mcporter config updated"
            fi
        else
            # Add yfinance to config
            python3 -c "
import json
config = json.load(open('$MCPORTER_CONFIG'))
if 'mcpServers' not in config:
    config['mcpServers'] = {}
config['mcpServers']['yfinance'] = {
    'command': '$VENV_DIR/bin/yfin-mcp'
}
json.dump(config, open('$MCPORTER_CONFIG', 'w'), indent=2)
print('Added')
" 2>&1
            success "yfinance added to mcporter config"
        fi

        # Verify with mcporter
        if command -v mcporter &>/dev/null; then
            info "Testing mcporter integration..."
            TOOL_LIST=$(mcporter --config "$MCPORTER_CONFIG" list yfinance 2>&1 | head -5)
            if echo "$TOOL_LIST" | grep -q "yfinance"; then
                success "mcporter recognizes yfinance server"
            else
                warn "mcporter may need the --config flag:"
                warn "  mcporter --config $MCPORTER_CONFIG list yfinance"
            fi
        fi
    else
        warn "No mcporter config found"
        info "To configure manually, add to your mcporter.json:"
        echo ""
        echo "  {\"mcpServers\": {\"yfinance\": {\"command\": \"$VENV_DIR/bin/yfin-mcp\"}}}"
        echo ""
    fi
fi

# ── Install OpenClaw Skill ──────────────────────────────────────
step "6/6 — OpenClaw Skill"

if [ "$SKIP_SKILL" = "true" ]; then
    info "Skipping skill install (SKIP_SKILL=true)"
elif [ -d "$CLAWD_DIR" ]; then
    info "OpenClaw detected at $CLAWD_DIR"
    mkdir -p "$SKILLS_DIR"

    if [ -f "$PROJECT_DIR/SKILL.md" ]; then
        cp "$PROJECT_DIR/SKILL.md" "$SKILLS_DIR/SKILL.md"
        success "SKILL.md installed → $SKILLS_DIR/SKILL.md"
    else
        warn "SKILL.md not found in project — skipping skill install"
    fi

    if [ -f "$PROJECT_DIR/README.md" ]; then
        cp "$PROJECT_DIR/README.md" "$SKILLS_DIR/README.md"
        success "README.md installed → $SKILLS_DIR/README.md"
    fi
else
    info "OpenClaw not detected at $CLAWD_DIR — skipping skill install"
    info "Set CLAWD_DIR to your OpenClaw directory to enable"
fi

# ── Summary ──────────────────────────────────────────────────────
echo ""
echo -e "${BOLD}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${BOLD}║                  Installation Complete                   ║${NC}"
echo -e "${BOLD}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""
echo "  📦 Package:     yfinance-mcp-server v1.0.0"
echo "  🐍 Python:      $("$VENV_DIR/bin/python" --version 2>&1)"
echo "  🔧 Entry point: $VENV_DIR/bin/yfin-mcp"
echo "  🧰 Tools:       $TOOL_COUNT loaded"
[ -n "$MCPORTER_CONFIG" ] && [ -f "$MCPORTER_CONFIG" ] && \
echo "  ⚙️  mcporter:    $MCPORTER_CONFIG"
[ -d "$SKILLS_DIR" ] && [ -f "$SKILLS_DIR/SKILL.md" ] && \
echo "  🎯 Skill:       $SKILLS_DIR/"
echo ""
echo -e "${BOLD}Quick Test:${NC}"
if [ -n "$MCPORTER_CONFIG" ] && [ -f "$MCPORTER_CONFIG" ]; then
echo "  mcporter --config $MCPORTER_CONFIG call yfinance.tool_get_stock_price symbol=AAPL"
else
echo "  $VENV_DIR/bin/yfin-mcp"
fi
echo ""
echo -e "${BOLD}Environment Variables:${NC}"
echo "  YFINANCE_PROJECT_DIR   Project location (default: script dir)"
echo "  YFINANCE_REPO_URL      Git repository URL for bootstrap clone"
echo "  YFINANCE_PYTHON_VERSION Python version (default: 3.12)"
echo "  YFINANCE_VENV_DIR      Venv location (default: \$PROJECT/.venv)"
echo "  MCPORTER_CONFIG        Path to mcporter.json (auto-detected)"
echo "  CLAWD_DIR              OpenClaw directory (default: /root/clawd)"
echo "  SKIP_MCPORTER=true     Skip mcporter config step"
echo "  SKIP_SKILL=true        Skip OpenClaw skill install"
echo "  YFINANCE_YES=true      Auto-accept all prompts (non-interactive)"
echo ""
```

