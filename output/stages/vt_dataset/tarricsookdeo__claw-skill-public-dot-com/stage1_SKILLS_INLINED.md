---
id: public-dot-com
name: public.com
description: Interact with your Public.com brokerage account using the Public.com API. Able to view portfolio, get stock quotes, place trades, and get account updates. To create a Public.com account head to public.com/signup.
env: ['PUBLIC_COM_SECRET', 'PUBLIC_COM_ACCOUNT_ID']
license: Apache-2.0
metadata:
  author: PublicDotCom
  source: https://github.com/PublicDotCom/claw-skill-public-dot-com
  category: "Finance"
  tags: ["investing", "stocks", "crypto", "options", "public", "finance"]
  version: "1.0"
---

# Public.com Account Manager
> **Disclaimer:** For illustrative and informational purposes only. Not investment advice or recommendations.
>
> We recommend running this skill in as isolated of an instance as possible. If possible, test the integration on a new Public account as well.

This skill allows users to interact with their Public.com brokerage account.

## Prerequisites
- **Python 3.8+** and **pip** — Required in your OpenClaw environment.
- **Public.com account** — Create one at https://public.com/signup
- **Public.com API key** — Get one at https://public.com/settings/v2/api

The `publicdotcom-py` SDK is required. It will be **auto-installed** on first run, or you can install manually:
```bash
pip install publicdotcom-py
```

## Configuration

This skill uses two environment variables: `PUBLIC_COM_SECRET` (required) and `PUBLIC_COM_ACCOUNT_ID` (optional). Each is resolved in the following order:

1. **Secure file** — `~/.openclaw/workspace/.secrets/public_com_secret.txt` (or `public_com_account.txt`)
2. **Environment variable** — `PUBLIC_COM_SECRET` / `PUBLIC_COM_ACCOUNT_ID`

Setting a value via `openclaw config set` writes to the secure file location automatically.

### API Secret (Required)
If `PUBLIC_COM_SECRET` is not set:
- Tell the user: "I need your Public.com API Secret. You can find this in your Public.com developer settings at https://public.com/settings/v2/api."
- Once provided, save it: `openclaw config set skills.publicdotcom.PUBLIC_COM_SECRET [VALUE]`

### Default Account ID (Optional)
If the user wants to set a default account for all requests:
- Save it: `openclaw config set skills.publicdotcom.PUBLIC_COM_ACCOUNT_ID [VALUE]`
- This eliminates the need to specify `--account-id` on each command.

## Available Commands

### Get Accounts
When the user asks to "get my accounts", "list accounts", or "show my Public.com accounts":
1. Execute `python3 scripts/get_accounts.py`
2. Report the account IDs and types back to the user.

### Get Portfolio
When the user asks to "get my portfolio", "show my holdings", or "what's in my account":
1. If `PUBLIC_COM_ACCOUNT_ID` is set, execute `python3 scripts/get_portfolio.py` (no arguments needed).
2. If not set and you don't know the user's account ID, first run `get_accounts.py` to retrieve it.
3. Execute `python3 scripts/get_portfolio.py --account-id [ACCOUNT_ID]`
4. Report the portfolio summary (equity, buying power, positions) back to the user.

### Get Orders
When the user asks to "get my orders", "show my orders", "active orders", or "pending orders":
1. If `PUBLIC_COM_ACCOUNT_ID` is set, execute `python3 scripts/get_orders.py` (no arguments needed).
2. If not set and you don't know the user's account ID, first run `get_accounts.py` to retrieve it.
3. Execute `python3 scripts/get_orders.py --account-id [ACCOUNT_ID]`
4. Report the active orders with their details (symbol, side, type, status, quantity, prices) back to the user.

### Get History
When the user asks to "get my history", "show my transactions", "transaction history", "trade history", or wants to see past account activity:

**Optional parameters:**
- `--type`: Filter by transaction type (TRADE, MONEY_MOVEMENT, POSITION_ADJUSTMENT)
- `--limit`: Limit the number of transactions returned

**Examples:**

Get all transaction history:
```bash
python3 scripts/get_history.py
```

Get only trades:
```bash
python3 scripts/get_history.py --type TRADE
```

Get only money movements (deposits, withdrawals, dividends, fees):
```bash
python3 scripts/get_history.py --type MONEY_MOVEMENT
```

Get last 10 transactions:
```bash
python3 scripts/get_history.py --limit 10
```

With explicit account ID:
```bash
python3 scripts/get_history.py --account-id YOUR_ACCOUNT_ID
```

**Workflow:**
1. If `PUBLIC_COM_ACCOUNT_ID` is not set and you don't know the user's account ID, first run `get_accounts.py` to retrieve it.
2. Execute: `python3 scripts/get_history.py [OPTIONS]`
3. Report the transaction history grouped by type (Trades, Money Movements, Position Adjustments).
4. Include relevant details like symbol, quantity, net amount, fees, and timestamps.

**Transaction Types:**
- **TRADE**: Buy/sell transactions for equities, options, and crypto
- **MONEY_MOVEMENT**: Deposits, withdrawals, dividends, fees, and cash adjustments
- **POSITION_ADJUSTMENT**: Stock splits, mergers, and other position changes

### Get Quotes
When the user asks to "get a quote", "what's the price of", "check the price", or wants stock/crypto prices:

**Format:** `SYMBOL` or `SYMBOL:TYPE` (TYPE defaults to EQUITY)

**Examples:**

Single equity quote (uses default account):
```bash
python3 scripts/get_quotes.py AAPL
```

Multiple equity quotes:
```bash
python3 scripts/get_quotes.py AAPL GOOGL MSFT
```

Mixed instrument types:
```bash
python3 scripts/get_quotes.py AAPL:EQUITY BTC:CRYPTO
```

Option quote:
```bash
python3 scripts/get_quotes.py AAPL260320C00280000:OPTION
```

With explicit account ID:
```bash
python3 scripts/get_quotes.py AAPL --account-id YOUR_ACCOUNT_ID
```

**Workflow:**
1. If `PUBLIC_COM_ACCOUNT_ID` is not set and you don't know the user's account ID, first run `get_accounts.py` to retrieve it.
2. Parse the user's request for symbol(s) and type(s).
3. Execute: `python3 scripts/get_quotes.py [SYMBOLS...] [--account-id ACCOUNT_ID]`
4. Report the quote information (last price, bid, ask, volume, etc.) back to the user.

### Get Instruments
When the user asks to "list instruments", "what can I trade", "show available stocks", or wants to see tradeable instruments:

**Optional parameters:**
- `--type`: Instrument types to filter (EQUITY, OPTION, CRYPTO). Defaults to EQUITY.
- `--trading`: Trading status filter (BUY_AND_SELL, BUY_ONLY, SELL_ONLY, NOT_TRADABLE)
- `--search`: Search by symbol or name
- `--limit`: Limit number of results

**Examples:**

List all equities (default):
```bash
python3 scripts/get_instruments.py
```

List equities and crypto:
```bash
python3 scripts/get_instruments.py --type EQUITY CRYPTO
```

List only tradeable instruments:
```bash
python3 scripts/get_instruments.py --type EQUITY --trading BUY_AND_SELL
```

Search for specific instruments:
```bash
python3 scripts/get_instruments.py --search AAPL
```

Limit results:
```bash
python3 scripts/get_instruments.py --limit 50
```

**Workflow:**
1. Parse the user's request for any filters (type, trading status, search term).
2. Execute: `python3 scripts/get_instruments.py [OPTIONS]`
3. Report the available instruments with their trading status back to the user.

### Get Instrument
When the user asks to "get instrument details", "show instrument info", "what are the details for AAPL", or wants to see details for a specific instrument:

**Required parameters:**
- `--symbol`: The ticker symbol (e.g., AAPL, BTC)

**Optional parameters:**
- `--type`: Instrument type (EQUITY, OPTION, CRYPTO). Defaults to EQUITY.

**Examples:**

Get equity instrument details:
```bash
python3 scripts/get_instrument.py --symbol AAPL
```

Get crypto instrument details:
```bash
python3 scripts/get_instrument.py --symbol BTC --type CRYPTO
```

**Workflow:**
1. Parse the user's request for the symbol and optional type.
2. Execute: `python3 scripts/get_instrument.py --symbol [SYMBOL] [--type TYPE]`
3. Report the instrument details (trading status, fractional trading, option trading) back to the user.

### Get Option Expirations
**This skill CAN list all available option expiration dates for any symbol.**

When the user asks to "get option expirations", "list expirations", "show expiration dates", "when do options expire", or wants to know what option expiration dates are available for a stock:
1. Execute `python3 scripts/get_option_expirations.py [SYMBOL]`
2. Report the available expiration dates to the user.

Common user phrasings:
- "get option expirations for AAPL"
- "what are the option expiration dates for Google"
- "when do TSLA options expire"
- "show me expiration dates for SPY options"
- "list available expirations for MSFT"
- "can you get the options expirations for Apple"
- "what options dates are available for NVDA"

**Required parameters:**
- `symbol`: The underlying symbol (e.g., AAPL, GOOGL, TSLA, SPY). Convert company names to ticker symbols.

**Examples:**

```bash
python3 scripts/get_option_expirations.py AAPL
python3 scripts/get_option_expirations.py GOOGL
python3 scripts/get_option_expirations.py TSLA
python3 scripts/get_option_expirations.py SPY
```

**Common company name to symbol mappings:**
- Apple = AAPL
- Google/Alphabet = GOOGL
- Tesla = TSLA
- Microsoft = MSFT
- Amazon = AMZN
- Nvidia = NVDA
- Meta/Facebook = META

**Workflow:**
1. Extract the symbol from the user's request. Convert company names to ticker symbols.
2. Execute: `python3 scripts/get_option_expirations.py [SYMBOL]`
3. Report the available expiration dates to the user.
4. If they want to see the option chain next, use the expiration date with `get_option_chain.py`.

### Get Option Greeks
When the user asks for "option greeks", "delta", "gamma", "theta", "vega", or wants to analyze options:

**Required parameters:**
- One or more OSI option symbols (e.g., AAPL260116C00270000)

**OSI Symbol Format:**
```
AAPL260116C00270000
^^^^------^--------
|   |     |  Strike price ($270.00)
|   |     Call (C) or Put (P)
|   Expiration (Jan 16, 2026 = 260116)
Underlying symbol
```

**Examples:**

Single option:
```bash
python3 scripts/get_option_greeks.py AAPL260116C00270000
```

Multiple options (e.g., call and put at same strike):
```bash
python3 scripts/get_option_greeks.py AAPL260116C00270000 AAPL260116P00270000
```

**Workflow:**
1. Help the user construct the OSI symbol if they provide expiration, strike, and call/put separately.
2. Execute: `python3 scripts/get_option_greeks.py [OSI_SYMBOLS...]`
3. Report the greeks (Delta, Gamma, Theta, Vega, Rho, IV) back to the user with explanations if needed.

### Get Option Chain
When the user asks for "option chain", "options for AAPL", "show me calls and puts", or wants to see available options:

**Required parameters:**
- `symbol`: The underlying symbol (e.g., AAPL)

**Optional parameters:**
- `--expiration`: Expiration date (YYYY-MM-DD). If not provided, uses the nearest expiration.
- `--list-expirations`: List available expiration dates instead of fetching the chain.

**Examples:**

List available expirations:
```bash
python3 scripts/get_option_chain.py AAPL --list-expirations
```

Get option chain for nearest expiration:
```bash
python3 scripts/get_option_chain.py AAPL
```

Get option chain for specific expiration:
```bash
python3 scripts/get_option_chain.py AAPL --expiration 2026-03-20
```

**Workflow:**
1. If the user doesn't specify an expiration, first run with `--list-expirations` to show available dates.
2. Execute: `python3 scripts/get_option_chain.py [SYMBOL] [--expiration DATE]`
3. Report the calls and puts with strike prices, bid/ask, last price, volume, and open interest.

### Set Default Account
When the user asks to "set my default account" or "use account X as default":
1. Save it: `openclaw config set skills.publicdotcom.PUBLIC_COM_ACCOUNT_ID [ACCOUNT_ID]`
2. Confirm to the user that future requests will use this account by default.

### Preflight Calculation
When the user asks to "estimate order cost", "preflight an order", "what would it cost to buy", "check buying power impact", or wants to see the estimated cost and account impact before placing an order:

**Required parameters:**
- `--symbol`: The ticker symbol (e.g., AAPL, BTC, or option symbol like NVDA260213P00177500)
- `--type`: EQUITY, OPTION, or CRYPTO
- `--side`: BUY or SELL
- `--order-type`: LIMIT, MARKET, STOP, or STOP_LIMIT
- `--quantity` OR `--amount`: Number of shares/contracts OR notional dollar amount

**Conditional parameters:**
- `--limit-price`: Required for LIMIT and STOP_LIMIT orders
- `--stop-price`: Required for STOP and STOP_LIMIT orders
- `--session`: CORE (default) or EXTENDED for equity orders
- `--open-close`: OPEN or CLOSE for options orders (OPEN to open a new position, CLOSE to close existing)
- `--time-in-force`: DAY (default) or GTC (Good Till Cancelled)

**Examples:**

Equity limit buy preflight:
```bash
python3 scripts/preflight.py --symbol AAPL --type EQUITY --side BUY --order-type LIMIT --quantity 10 --limit-price 227.50
```

Equity market sell preflight:
```bash
python3 scripts/preflight.py --symbol AAPL --type EQUITY --side SELL --order-type MARKET --quantity 10
```

Crypto buy by amount preflight:
```bash
python3 scripts/preflight.py --symbol BTC --type CRYPTO --side BUY --order-type MARKET --amount 100
```

Option contract buy preflight (opening a new position):
```bash
python3 scripts/preflight.py --symbol NVDA260213P00177500 --type OPTION --side BUY --order-type LIMIT --quantity 1 --limit-price 4.00 --open-close OPEN
```

Option contract sell preflight (closing a position):
```bash
python3 scripts/preflight.py --symbol NVDA260213P00177500 --type OPTION --side SELL --order-type LIMIT --quantity 1 --limit-price 5.00 --open-close CLOSE
```

**Workflow:**
1. Gather the order parameters from the user (symbol, type, side, order type, quantity/amount, prices if needed).
2. Execute: `python3 scripts/preflight.py [OPTIONS]`
3. Report the estimated cost, buying power impact, and any fees to the user.
4. If the user wants to proceed, use the `place_order.py` script with the same parameters.

### Place Order
When the user asks to "buy", "sell", "place an order", or "trade":

**Required parameters:**
- `--symbol`: The ticker symbol (e.g., AAPL, BTC)
- `--type`: EQUITY, OPTION, or CRYPTO
- `--side`: BUY or SELL
- `--order-type`: LIMIT, MARKET, STOP, or STOP_LIMIT
- `--quantity` OR `--amount`: Number of shares OR notional dollar amount

**Conditional parameters:**
- `--limit-price`: Required for LIMIT and STOP_LIMIT orders
- `--stop-price`: Required for STOP and STOP_LIMIT orders
- `--session`: CORE (default) or EXTENDED for equity orders
- `--open-close`: OPEN or CLOSE for options orders
- `--time-in-force`: DAY (default) or GTC (Good Till Cancelled)

**Examples:**

Buy 10 shares of AAPL at limit price $227.50:
```bash
python3 scripts/place_order.py --symbol AAPL --type EQUITY --side BUY --order-type LIMIT --quantity 10 --limit-price 227.50
```

Sell $500 worth of AAPL at market price:
```bash
python3 scripts/place_order.py --symbol AAPL --type EQUITY --side SELL --order-type MARKET --amount 500
```

Buy crypto with extended hours:
```bash
python3 scripts/place_order.py --symbol BTC --type CRYPTO --side BUY --order-type MARKET --amount 100
```

Buy with Good Till Cancelled (GTC) order:
```bash
python3 scripts/place_order.py --symbol AAPL --type EQUITY --side BUY --order-type LIMIT --quantity 10 --limit-price 220.00 --time-in-force GTC
```

**Workflow:**
1. Gather all required information from the user (symbol, side, order type, quantity/amount, prices if needed).
2. Confirm the order details with the user before executing.
3. Execute: `python3 scripts/place_order.py [OPTIONS]`
4. Report the order ID and confirmation back to the user.
5. Remind user that order placement is asynchronous - they can check status later.

### Cancel Order
When the user asks to "cancel order", "cancel my order", or wants to cancel a specific order:

**Required parameters:**
- `--order-id`: The order ID to cancel

**Example:**
```bash
python3 scripts/cancel_order.py --order-id 345d3e58-5ba3-401a-ac89-1b756332cc94
```

With explicit account ID:
```bash
python3 scripts/cancel_order.py --order-id 345d3e58-5ba3-401a-ac89-1b756332cc94 --account-id YOUR_ACCOUNT_ID
```

**Workflow:**
1. If the user doesn't provide an order ID, first run `get_orders.py` to show them their active orders.
2. Confirm with the user which order they want to cancel.
3. Execute: `python3 scripts/cancel_order.py --order-id [ORDER_ID]`
4. Inform the user that cancellation is asynchronous - they should check order status to confirm.

### Options Strategy Guidance
When the user asks about options strategies, how to automate a strategy, which strategy to use for a given scenario, or wants help constructing multi-leg options trades:

1. Read the file `options-automation-library.md` (located in the same directory as this skill) for detailed strategy context.
2. This library contains 35+ options strategies organized by category:
   - **Single-leg strategies**: Long Call, Long Put, Covered Call, Cash-Secured Put
   - **Vertical spreads**: Bull Call, Bear Call, Bull Put, Bear Put
   - **Calendar & diagonal spreads**: Long Calendar, Diagonal Spread
   - **Straddles & strangles**: Long/Short Straddle, Long/Short Strangle
   - **Complex spreads**: Iron Condor, Iron Butterfly, Broken-Wing Butterfly, Jade Lizard, Christmas Tree
   - **Synthetic positions**: Synthetic Long/Short, Synthetic Covered Call, Conversion/Reversal
   - **Income strategies**: Wheel, Poor Man's Covered Call, Ratio Spreads
   - **Advanced/quant strategies**: Box Spread, Risk Reversal, Hedged Iron Fly, Vol Arb, Calendar Strangles
   - **Event-driven workflows**: Earnings IV Crush, Pre-Market IV Expansion, Post-Earnings Drift, Macro/OPEX Gamma
3. Each strategy includes: description, use case with event examples, where the strategy breaks, API workflow steps, and code examples using the Public.com SDK.
4. Use the shared SDK helpers (Setup, Market Data, Preflight, Multi-leg order helpers) from the library when constructing code examples.
5. When recommending a strategy, always include the "Where This Strategy Breaks" context so the user understands the risks.
6. For executable trades, map the library's code patterns to the actual scripts available in this skill (e.g., `get_option_chain.py`, `get_option_expirations.py`, `preflight.py`, `place_order.py`).

## [Additional Markdown]

### options-automation-library.md

# Options Automation Playbook 

Example library for high-volume options traders on how strategies and event-driven workflows can be automated using our API/SDK. The goal is to provide actionable clarity on accelerating activation and translating existing strategies into execution on the API.

Code examples use API order construction, with illustrative helper functions that reflect common trader-side logic layered on top of the API.

Standard structure

1. Description  
2. Use case (includes event examples)  
3. Where the strategy breaks  
4. API workflow  
5. Code example (SDK code, using shared helpers)

---

# Shared SDK helpers (all strategies)

### A) Setup

```py
import os
import uuid
from datetime import datetime, date
from decimal import Decimal

from public_api_sdk import (
    PublicApiClient,
    PublicApiClientConfiguration,
    OrderInstrument,
    InstrumentType,
    OptionExpirationsRequest,
    OptionChainRequest,
    OrderRequest,
    MultilegOrderRequest,
    PreflightRequest,
    PreflightMultiLegRequest,
    OrderExpiration,
    TimeInForce,
    OrderType,
    OrderSide,
    OpenCloseIndicator,
    OrderLegRequest,
    LegInstrument,
    LegInstrumentType,
)
from public_api_sdk.auth_config import ApiKeyAuthConfig


def init_client() -> PublicApiClient:
    return PublicApiClient(
        ApiKeyAuthConfig(api_secret_key=os.environ["PUBLIC_API_SECRET_KEY"]),
        config=PublicApiClientConfiguration(
            default_account_number=os.environ["PUBLIC_DEFAULT_ACCOUNT_NUMBER"],
        ),
    )


client = init_client()
```

### B) Market data helpers

```py
def get_expirations(symbol: str) -> list[str]:
    resp = client.get_option_expirations(
        OptionExpirationsRequest(
            instrument=OrderInstrument(symbol=symbol, type=InstrumentType.EQUITY)
        )
    )
    return list(resp.expirations)


def choose_expiry_min_days_out(symbol: str, min_days_out: int) -> str:
    expirations = get_expirations(symbol)
    today = date.today()

    def days_out(exp: str) -> int:
        return (date.fromisoformat(exp) - today).days

    candidates = [e for e in expirations if days_out(e) >= min_days_out]
    return candidates[0] if candidates else expirations[-1]


def get_chain(symbol: str, expiry: str):
    return client.get_option_chain(
        OptionChainRequest(
            instrument=OrderInstrument(symbol=symbol, type=InstrumentType.EQUITY),
            expiration_date=expiry,
        )
    )


def pick_call_by_strike(chain, strike: float):
    calls = chain.calls
    return min(calls, key=lambda c: abs(float(c.option_details.strike_price) - strike))


def pick_put_by_strike(chain, strike: float):
    puts = chain.puts
    return min(puts, key=lambda p: abs(float(p.option_details.strike_price) - strike))
```

### C) Preflight \+ order helpers (single-leg)

```py
def preflight_single_leg(
    option_osi: str,
    side: OrderSide,
    qty: int,
    limit_price: Decimal,
    open_close: OpenCloseIndicator = OpenCloseIndicator.OPEN,
):
    req = PreflightRequest(
        instrument=OrderInstrument(symbol=option_osi, type=InstrumentType.OPTION),
        order_side=side,
        order_type=OrderType.LIMIT,
        expiration=OrderExpiration(time_in_force=TimeInForce.DAY),
        quantity=str(qty),
        limit_price=str(limit_price),
        open_close_indicator=open_close,
    )
    return client.perform_preflight_calculation(req)


def place_single_leg_limit(
    option_osi: str,
    side: OrderSide,
    qty: int,
    limit_price: Decimal,
    open_close: OpenCloseIndicator = OpenCloseIndicator.OPEN,
):
    req = OrderRequest(
        order_id=str(uuid.uuid4()),
        instrument=OrderInstrument(symbol=option_osi, type=InstrumentType.OPTION),
        order_side=side,
        order_type=OrderType.LIMIT,
        expiration=OrderExpiration(time_in_force=TimeInForce.DAY),
        quantity=str(qty),
        limit_price=str(limit_price),
        open_close_indicator=open_close,
    )
    return client.place_order(req)
```

### D) Preflight \+ order helpers (multi-leg)

```py
def preflight_multi_leg(
    base_symbol: str,
    legs: list[OrderLegRequest],
    qty: int,
    limit_price: Decimal,
):
    req = PreflightMultiLegRequest(
        order_type=OrderType.LIMIT,
        expiration=OrderExpiration(time_in_force=TimeInForce.DAY),
        quantity=str(qty),
        limit_price=str(limit_price),
        legs=legs,
    )
    return client.perform_multi_leg_preflight_calculation(req)


def place_multi_leg_limit(
    legs: list[OrderLegRequest],
    qty: int,
    limit_price: Decimal,
):
    req = MultilegOrderRequest(
        order_id=str(uuid.uuid4()),
        quantity=str(qty),
        type=OrderType.LIMIT,
        limit_price=str(limit_price),
        expiration=OrderExpiration(time_in_force=TimeInForce.DAY),
        legs=legs,
    )
    return client.place_multileg_order(req)


def leg(option_osi: str, side: OrderSide, ratio_qty: int = 1, open_close: OpenCloseIndicator = OpenCloseIndicator.OPEN):
    return OrderLegRequest(
        instrument=LegInstrument(symbol=option_osi, type=LegInstrumentType.OPTION),
        side=side,
        open_close_indicator=open_close,
        ratio_quantity=str(ratio_qty),
    )
```

### E) Rebate visibility (standard print pattern)

```py
def print_preflight_summary(pf):
    # Preflight responses include estimated costs + strategy details; surface rebates consistently.
    print("Estimated cost:", getattr(pf, "estimated_cost", None))
    print("Buying power:", getattr(pf, "buying_power_requirement", None))
    est_rebate = getattr(getattr(pf, "estimated_order_rebate", None), "estimated_option_rebate", None)
    print("Estimated option rebate:", est_rebate)
```

Note: Multi-leg strategies should always run multi-leg preflight first.

---

# SINGLE-LEG STRATEGIES

## **1\. Long Call**

**Description:** Buy a call option to express a bullish directional view with defined risk (maximum loss is premium paid).

**Use case & event examples:** This strategy offers defined downside risk and convex exposure, deployed for expected significant upward momentum. It is typically used after positive events like strong earnings, major announcements, or technical breakouts, suggesting probable sustained follow-through. 

**Where This Strategy Breaks:** Long calls fail when price stagnation allows time decay to erode value, volatility compresses post-entry, or if entered prematurely or too near expiration. The primary failure is paying for unrealized convexity. 

**API workflow**

1. Select symbol and target expiry (e.g., 7–30 days out).  
2. Pull the options chain for that symbol/expiry.  
3. Filter calls by target delta (e.g., 0.40–0.60) or by moneyness (ATM/near-ATM).  
4. Apply entry conditions (signal, event, risk filters).  
5. Place a buy-to-open limit order.  
6. Monitor position P\&L, time-to-expiry, and exit conditions.

**Code example**

```py
symbol = "AAPL"
expiry = choose_expiry(days_out=14)

chain = client.get_chain(symbol, expiry)
call = pick_delta(chain, kind="call", min_delta=0.4, max_delta=0.6)

if entry_signal(symbol):
    order = client.place_order(
        option_symbol=call.symbol,
        side="buy_to_open",
        qty=10,
        order_type="limit",
        limit_price=call.ask,
    )
    client.monitor_single_leg(
        option_symbol=call.symbol,
        take_profit_pct=0.5,
        max_loss_pct=0.5,
        max_holding_days=7,
    )
```

---

## **2\. Long Put**

**Description:** Buy a put option to express a bearish view or to hedge downside risk.

**Use case & event example:** Deployed when a trader anticipates sharp downside or seeks short-term market protection. Common uses include pre-CPI, FOMC, or earnings releases due to asymmetric downside risk, or following a breakdown of key support.

**Where This Strategy Breaks:** Long puts fail if downside is slow or absent. Sideways/grinding markets cause premium drain via time decay. Volatility contraction also pressures the position. Trades often fail when downside is anticipated too early or after the move has passed.

**API workflow**

1. Choose index/ETF or single-name symbol and expiry.  
2. Pull options chain.  
3. Filter puts by target delta (e.g., −0.30 to −0.50).  
4. Confirm bearish/macro risk signal.  
5. Place buy-to-open limit order.  
6. Manage exit before event or by P\&L/time.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry_around_event("CPI")

chain = client.get_chain(symbol, expiry)
put = pick_delta(chain, kind="put", min_delta=-0.5, max_delta=-0.3)

if macro_risk_model(symbol) == "downside":
    client.place_order(
        option_symbol=put.symbol,
        side="buy_to_open",
        qty=20,
        order_type="limit",
        limit_price=put.ask,
    )
    client.monitor_single_leg(
        option_symbol=put.symbol,
        take_profit_pct=1.0,
        max_loss_pct=0.5,
        exit_before_event=True,
        event_time=get_event_time("CPI"),
    )
```

---

## **3\. Covered Call**

**Description:** Sell call options against owned shares to collect premium, typically sacrificing upside above the call strike.

**Use case & event example:** Used by a share-owner anticipating sideways or modestly higher price movement. Often implemented after earnings, when uncertainty has decreased and upside is capped, this strategy monetizes elevated implied volatility through premium collection.

**Where This Strategy Breaks:** Covered calls fail in strong uptrends when the price decisively surpasses the short strike, often due to news or earnings gap-ups, leading to missed upside. Issues also stem from selling calls too close to the spot price or emotional attachment to holding the shares.

**API workflow**

1. Read share position (quantity and cost basis).  
2. Determine maximum number of covered calls (shares // 100).  
3. Pull options chain for target expiry.  
4. Select OTM call by target delta (e.g., 0.15–0.30) or target yield.  
5. Place sell-to-open order for that number of contracts.  
6. Monitor for roll/close triggers (e.g., % of premium captured, days to expiry, underlying price vs strike).

**Code example**

```py
symbol = "MSFT"
shares = client.get_share_position(symbol).quantity
contracts = shares // 100

if contracts > 0:
    expiry = choose_expiry(days_out=30)
    chain = client.get_chain(symbol, expiry)
    short_call = pick_delta(chain, kind="call", min_delta=0.15, max_delta=0.30)

    client.place_order(
        option_symbol=short_call.symbol,
        side="sell_to_open",
        qty=contracts,
        order_type="limit",
        limit_price=short_call.bid,
    )

    client.manage_covered_call(
        short_call_symbol=short_call.symbol,
        take_profit_pct=0.7,       # capture ~70% of premium
        roll_days_before_expiry=5,
        roll_up_if_price_above=short_call.strike,
    )
```

---

## **4\. Cash-Secured Put**

**Description:** Sell a put option while holding enough cash to buy the underlying if assigned. Functions as a limit order to buy stock, plus premium.

**Use case & event example:** Traders use this strategy to accumulate shares cheaply, getting paid while they wait. It is often used during market drops, like selloffs or risk-off days, when volatility is high but long-term confidence in the stock remains.

**Where This Strategy Break:** Cash-secured puts fail when price gaps sharply below the strike, volatility expands post-entry, or if used aggressively in weak markets. Overconcentration is a frequent cause of failure.

**API workflow**

1. Check available cash / buying power.  
2. Pull options chain for target expiry.  
3. Select put strike near desired entry price (via valuation model or support level).  
4. Calculate maximum contracts allowed by cash.  
5. Place sell-to-open order.  
6. Monitor for: profit target, roll opportunity, or assignment; on assignment, hand off to covered call workflow.

**Code example**

```py
symbol = "NVDA"
expiry = choose_expiry(days_out=21)

account = client.get_account()
available_cash = account.cash

chain = client.get_chain(symbol, expiry)

entry_price = fair_value_model(symbol)
short_put = pick_strike_near(chain, kind="put", target_price=entry_price)

contract_notional = short_put.strike * 100
max_contracts = int(available_cash // contract_notional)

if max_contracts > 0 and support_confirmed(symbol, short_put.strike):
    client.place_order(
        option_symbol=short_put.symbol,
        side="sell_to_open",
        qty=max_contracts,
        order_type="limit",
        limit_price=short_put.bid,
    )

    client.monitor_cash_secured_put(
        option_symbol=short_put.symbol,
        take_profit_pct=0.5,
        max_loss_multiple=2.0,
        on_assignment=lambda: client.start_wheel_cycle(symbol),
    )
```

---

# VERTICAL SPREADS

## **5\. Bull Call Spread**

**Description:** Buy a call and sell a higher-strike call in the same expiry to express a bullish view with reduced cost and capped upside.

**Use case & event example:** Used when a trader expects defined upside within a range, this strategy offers cheaper exposure than a naked call. It's common ahead of events like earnings or CPI when high implied volatility makes outright calls expensive.

**Where This Strategy Breaks:** Bull call spreads break when upside stalls below the short strike. Volatility compression can reduce the value of both legs, limiting gains even if price moves higher. These trades also fail when the move happens slower than expected. Short expirations leave little room for recovery.

**API workflow**

1. Select symbol and expiry.  
2. Pull options chain.  
3. Choose long call near ATM or desired delta.  
4. Choose short call at higher strike (spread width based on risk/return preference).  
5. Submit multi-leg debit order.  
6. Manage based on P\&L, time, and event timing.

**Code example**

```py
symbol = "NFLX"
expiry = choose_expiry_around_event(symbol, event="earnings")

chain = client.get_chain(symbol, expiry)

long_call = pick_delta(chain, kind="call", min_delta=0.35, max_delta=0.55)
short_call = pick_above(long_call, width=20)

legs = [
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
]

net_debit = estimate_debit(legs)
client.place_multi_leg_order(symbol, legs, net_price=net_debit)
client.monitor_spread(
    legs=legs,
    take_profit_fraction=0.7,
    max_loss_fraction=0.5,
    exit_before_event=True,
    event_time=get_event_time(symbol, "earnings"),
)
```

---

## **6\. Bear Call Spread**

**Description:** Sell a call and buy a higher-strike call in the same expiry to express a neutral-to-bearish view for a net credit with defined risk.

**Use case & event example:** Used when a trader anticipates a stall or reversal after sharp rallies, failed breakouts, or overextended post-earnings pops, especially in high implied volatility (IV) environments, seeking defined-risk premium collection.

**Where This Strategy Breaks:**  Bear call spreads break in strong upside momentum environments. Volatility expansion can pressure short calls faster than expected. These trades also struggle when resistance levels fail decisively. Tight strike selection leaves little margin for error.

**API workflow**

1. Select symbol/expiry.  
2. Pull options chain.  
3. Select short call in target delta band (e.g., 0.20–0.35).  
4. Select long call at higher strike.  
5. Place multi-leg credit order.  
6. Monitor risk relative to short strike and manage/roll if breached.

**Code example**

```py
symbol = "TSLA"
expiry = choose_expiry(days_out=21)

chain = client.get_chain(symbol, expiry)

short_call = pick_delta(chain, kind="call", min_delta=0.2, max_delta=0.35)
long_call = pick_above(short_call, width=10)

legs = [
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
]

net_credit = estimate_credit(legs)
client.place_multi_leg_order(symbol, legs, net_price=net_credit)

client.monitor_credit_spread(
    legs=legs,
    take_profit_fraction=0.5,
    max_loss_multiple=2.0,
    roll_if_price_above=short_call.strike,
)
```

---

## **7\. Bull Put Spread**

**Description:** Sell a put and buy a lower-strike put in the same expiry, creating a bullish/neutral credit spread with defined downside.

**Use case & event example:** Used when a trader anticipates the price will hold above support, aiming to collect premium with limited downside. Often follows CPI or FOMC results that reduce downside risk, leading to relief rallies without guaranteeing explosive gains.

**Where This Strategy Breaks:** Bull put spreads fail when support breaks and downside accelerates. Rapid drawdowns occur with volatility expansion, especially before macro data or earnings. Selling strikes too close for the market regime is the primary error.

**API workflow**

1. Choose symbol and expiry.  
2. Pull chain.  
3. Select short put with target delta (e.g., −0.35 to −0.20).  
4. Select long put at lower strike.  
5. Place multi-leg credit order.  
6. Monitor price relative to short strike; manage or roll as needed.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=30)

chain = client.get_chain(symbol, expiry)

short_put = pick_delta(chain, kind="put", min_delta=-0.35, max_delta=-0.2)
long_put = pick_below(short_put, width=5)

legs = [
    {"symbol": short_put.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": long_put.symbol,  "side": "buy_to_open",  "qty": 1},
]

net_credit = estimate_credit(legs)
client.place_multi_leg_order(symbol, legs, net_price=net_credit)

client.monitor_credit_spread(
    legs=legs,
    take_profit_fraction=0.5,
    max_loss_multiple=2.0,
    watch_level=short_put.strike,
)
```

---

## **8\. Bear Put Spread**

**Description:** Buy a put and sell a lower-strike put in the same expiry to express a bearish view with limited premium outlay and capped profit.

**Use case & event example:** Used for expected, controlled downside (not a crash). Often deployed ahead of earnings with negative sentiment, guidance risk, or sector weakness, when puts are expensive but downside conviction is high.

**Where This Strategy Breaks:** Bear put spreads fail if downside momentum stalls or price stabilizes. Volatility contraction limits early gains. Entering after the selloff has largely passed hurts performance. Timing is the main risk.

**API workflow**

1. Select symbol and expiry.  
2. Pull chain.  
3. Choose long put near ATM or target delta.  
4. Choose short put at lower strike (spread width sets payoff profile).  
5. Place multi-leg debit order.  
6. Monitor P\&L/time and exit before/after event.

**Code example**

```py
symbol = "QQQ"
expiry = choose_expiry_around_event(symbol, event="earnings_season")

chain = client.get_chain(symbol, expiry)

long_put = pick_delta(chain, kind="put", min_delta=-0.5, max_delta=-0.35)
short_put = pick_below(long_put, width=5)

legs = [
    {"symbol": long_put.symbol,  "side": "buy_to_open", "qty": 1},
    {"symbol": short_put.symbol, "side": "sell_to_open","qty": 1},
]

net_debit = estimate_debit(legs)
client.place_multi_leg_order(symbol, legs, net_price=net_debit)

client.monitor_spread(
    legs=legs,
    max_profit_fraction=0.7,
    max_loss_fraction=0.5,
    exit_on_event_pass=True,
    event_time=get_event_time(symbol, "macro_window"),
)
```

---

# CALENDAR & DIAGONAL SPREADS

## **9\. Long Calendar Spread**

**Description:** Sell a short-term option and buy a longer-term option at the same strike. Profits from short-term time decay and certain volatility dynamics.

**Use case & event example:** Used when near-term implied volatility is high and the price is expected to hold a specific level. Often deployed before earnings, the strategy involves selling the near-dated option and owning longer-dated exposure to profit from IV crush.

**Where This Strategy Breaks:** Long calendar spreads fail due to aggressive early price movement that outpaces front-month decay, large directional moves distorting volatility exposure, or unexpected shifts in volatility term structure (especially back-month IV compression). Entering too close to expiration also minimizes adjustment room.

**API workflow**

1. Select symbol and two expiries (near and far).  
2. Pull chains for both expiries.  
3. Choose common strike (often ATM).  
4. Short near-term option, long further-dated option.  
5. Place multi-leg order.  
6. Manage by rolling/closing the short leg around the event; manage long leg separately.

**Code example**

```py
symbol = "AMZN"
near_expiry = choose_expiry(days_out=7)
far_expiry = choose_expiry(days_out=45)

near_chain = client.get_chain(symbol, near_expiry)
far_chain = client.get_chain(symbol, far_expiry)

strike = estimate_atm_strike(symbol)
short_near = pick_strike(near_chain, kind="call", strike=strike)
long_far   = pick_strike(far_chain, kind="call", strike=strike)

legs = [
    {"symbol": short_near.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": long_far.symbol,   "side": "buy_to_open",  "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_debit(legs))
client.manage_calendar(
    short_symbol=short_near.symbol,
    long_symbol=long_far.symbol,
    roll_short_days_before_expiry=2,
)
```

---

## **10\. Diagonal Spread**

**Description:** Calendar-style spread using different strikes and expiries, adding directional bias (e.g., bullish diagonal with higher short strike).

**Use case & event example:** Used for a medium-term directional view, financed by selling short-dated options. Common post-earnings when longer-term direction is clearer but short-term premium is high.

**Where This Strategy Breaks:** Diagonal spreads fail when rapid price movement toward the short strike reduces time decay advantage, or when a sudden directional move overwhelms the longer-dated option before the front-month decays. Uneven volatility shifts across expirations are also problematic. Misaligned strike placement relative to trend strength is the primary cause of failure.

**API workflow**

1. Select long-dated expiry and shorter-term expiry.  
2. Pull both chains.  
3. Choose long option (often ITM/ATM) in far expiry.  
4. Choose short option (OTM) in near expiry with smaller delta.  
5. Place multi-leg order.  
6. Roll short leg over time; treat long leg as core position.

**Code example**

```py
symbol = "META"
long_expiry = choose_expiry(days_out=120)
short_expiry = choose_expiry(days_out=30)

long_chain = client.get_chain(symbol, long_expiry)
short_chain = client.get_chain(symbol, short_expiry)

long_call = pick_delta(long_chain, kind="call", min_delta=0.6, max_delta=0.8)
short_call = pick_delta(short_chain, kind="call", min_delta=0.2, max_delta=0.3)

legs = [
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_debit(legs))
client.manage_diagonal(
    long_symbol=long_call.symbol,
    short_symbol=short_call.symbol,
    roll_short_on_expiry=True,
)
```

---

# STRADDLES & STRANGLES

## **11\. Long Straddle**

**Description:** Buy an ATM call and an ATM put with the same strike and expiry to profit from large moves in either direction.

**Use case & event example:** Used when a trader expects a large move but is unsure of direction. Classic use case is pre-earnings, FDA decisions, merger announcements, or major macro events, where volatility expansion outweighs directional uncertainty.

**Where This Strategy Breaks:** Long straddles fail when actual price movement is less than the implied volatility at entry. Post-event volatility collapse and price pinning near the strike can erode premium. Entering late into a volatility expansion is the main failure cause.

**API workflow**

1. Select symbol and expiry just beyond event date.  
2. Pull chain.  
3. Identify ATM strike.  
4. Buy call and put at that strike.  
5. Monitor underlying price, IV, and event outcome; exit on move or after event.

**Code example**

```py
symbol = "TSLA"
expiry = choose_expiry_around_event(symbol, "earnings")

chain = client.get_chain(symbol, expiry)
strike = estimate_atm_strike(symbol)

call = pick_strike(chain, kind="call", strike=strike)
put  = pick_strike(chain, kind="put",  strike=strike)

legs = [
    {"symbol": call.symbol, "side": "buy_to_open", "qty": 1},
    {"symbol": put.symbol,  "side": "buy_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=call.ask + put.ask)
client.manage_long_straddle(
    call_symbol=call.symbol,
    put_symbol=put.symbol,
    min_move_pct=0.05,
    exit_after_event=True,
)
```

---

## **12\. Short Straddle**

**Description:** Sell an ATM call and an ATM put at the same strike and expiry to collect premium, betting on limited price movement; risk is large if price moves significantly.

**Use case & event example:** Used by experienced traders expecting minimal movement and volatility collapse, typically deployed after earnings when the implied move has resolved and price is expected to consolidate near a key level.

**Where This Strategy Breaks:** Short straddles fail due to large directional moves or sudden volatility shifts, leading to rapid losses as the price moves from the strike. They are highly vulnerable to unexpected news or macro events. Oversizing and inadequate risk limits are the primary causes of failure.

**API workflow**

1. Select symbol and expiry.  
2. Pull chain and determine ATM strike.  
3. Sell ATM call and ATM put.  
4. Monitor P\&L, delta, and underlying price; optionally hedge or convert to iron fly by adding wings.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=10)

chain = client.get_chain(symbol, expiry)
strike = estimate_atm_strike(symbol)

atm_call = pick_strike(chain, kind="call", strike=strike)
atm_put  = pick_strike(chain, kind="put",  strike=strike)

legs = [
    {"symbol": atm_call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": atm_put.symbol,  "side": "sell_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_credit(legs))
client.manage_short_straddle(
    call_symbol=atm_call.symbol,
    put_symbol=atm_put.symbol,
    max_loss_multiple=3.0,
    convert_to_iron_fly_if_breached=True,
)
```

---

## **13\. Long Strangle**

**Description:** Buy an OTM call and an OTM put with the same expiry but different strikes, seeking convex payoff with lower cost than a straddle.

**Use case & event example:** Traders use this for potential large moves with lower cost than a straddle, often around macro events (like CPI or FOMC) where tail moves are possible but direction is uncertain.

**Where This Strategy Breaks:** Long strangles fail when price stays range-bound, failing to reach the strikes and recoup the premium paid. Losses are compounded by post-entry volatility compression. The most common failures result from strikes being set too far OTM or entering late into a volatility expansion.

**API workflow**

1. Select symbol and expiry.  
2. Pull chain.  
3. Select OTM call in low positive delta band (e.g., 0.10–0.20).  
4. Select OTM put in low negative delta band (e.g., −0.20 to −0.10).  
5. Place multi-leg debit order.  
6. Manage using staged profit targets as price moves.

**Code example**

```py
symbol = "IWM"
expiry = choose_expiry_around_event(symbol, "FOMC")

chain = client.get_chain(symbol, expiry)

call = pick_delta(chain, kind="call", min_delta=0.1, max_delta=0.2)
put  = pick_delta(chain, kind="put",  min_delta=-0.2, max_delta=-0.1)

legs = [
    {"symbol": call.symbol, "side": "buy_to_open", "qty": 1},
    {"symbol": put.symbol,  "side": "buy_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=call.ask + put.ask)
client.manage_long_strangle(
    call_symbol=call.symbol,
    put_symbol=put.symbol,
    profit_targets=[0.5, 1.0, 2.0],
)
```

---

## **14\. Short Strangle**

**Description:** Sell an OTM call and an OTM put with same expiry, collecting premium while betting price stays within a range; risk is large beyond the short strikes.

**Use case & event example:** Used when a trader expects the price to remain widely range-bound. Common post-earnings or during quiet macro weeks, especially when implied volatility is high relative to realized movement.

**Where This Strategy Breaks:** Short strangles fail during strong directional trends and volatility spikes, especially around macro events or earnings. Common causes of failure are oversizing and over-reliance on historical ranges.

**API workflow**

1. Choose symbol/expiry.  
2. Pull chain.  
3. Select OTM call and put at chosen deltas (e.g., ±0.10–0.20).  
4. Place multi-leg credit order.  
5. Monitor P\&L, underlying price bands, and volatility; hedge, adjust, or convert to iron condor as needed.

**Code example**

```py
symbol = "XLF"
expiry = choose_expiry(days_out=30)

chain = client.get_chain(symbol, expiry)

short_call = pick_delta(chain, kind="call", min_delta=0.1, max_delta=0.2)
short_put  = pick_delta(chain, kind="put",  min_delta=-0.2, max_delta=-0.1)

legs = [
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": short_put.symbol,  "side": "sell_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_credit(legs))
client.manage_short_strangle(
    call_symbol=short_call.symbol,
    put_symbol=short_put.symbol,
    price_band=calculate_band(symbol),
    add_wings_if_vol_spikes=True,
)
```

---

# CONDORS, BUTTERFLIES & COMPLEX SPREADS

## **15\. Iron Condor**

**Description:** A combination of a short put spread and a short call spread (four legs) to collect premium while defining risk on both sides.

**Use case & event example:** Used when a trader expects price to range with contracting volatility, typically immediately after earnings or leading into OPEX, when price pinning and IV decay are likely.

**Where This Strategy Breaks:** Iron condors fail when the market leaves a range-bound environment for a sustained directional move. Volatility spikes, often from macro or earnings events, can quickly breach short strikes. Failures are also common when wings are too narrow or position sizing is overly aggressive, essentially from holding the structure through unsuitable conditions. 

**API workflow**

1. Select symbol and expiry.  
2. Pull chain.  
3. Select short put (downside) and long put below it.  
4. Select short call (upside) and long call above it.  
5. Place 4-leg credit order.  
6. Monitor each side separately for adjustments.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=30)
chain = client.get_chain(symbol, expiry)

short_put  = pick_delta(chain, kind="put",  min_delta=-0.2, max_delta=-0.1)
long_put   = pick_below(short_put, width=5)

short_call = pick_delta(chain, kind="call", min_delta=0.1, max_delta=0.2)
long_call  = pick_above(short_call, width=5)

legs = [
    {"symbol": short_put.symbol,  "side": "sell_to_open", "qty": 1},
    {"symbol": long_put.symbol,   "side": "buy_to_open",  "qty": 1},
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_credit(legs))
client.manage_iron_condor(
    short_put_symbol=short_put.symbol,
    short_call_symbol=short_call.symbol,
    take_profit_fraction=0.5,
    max_loss_multiple=2.0,
)
```

---

## **16\. Iron Butterfly**

**Description:** Sell an ATM straddle (ATM call \+ ATM put) and buy OTM wings (call and put) to define risk while concentrating premium around a central strike.

**Use case & event example:** Used when a trader expects strong price pinning around a strike. Often placed near expiration or OPEX, when dealer gamma and positioning suggest price gravitates toward a central level.

**Where This Strategy Breaks:** Iron butterflies break when price moves away from the center strike early in the trade. Volatility expansion can increase losses on both sides before decay has time to work. These structures are especially sensitive to timing and strike placement. Narrow wings leave little room for error once price starts to move.

**API workflow**

1. Pick symbol, expiry, and central strike (often ATM).  
2. Sell ATM call and ATM put.  
3. Buy further OTM call and put as wings.  
4. Place 4-leg credit order.  
5. Manage around central strike and gamma risk.

**Code example**

```py
symbol = "AAPL"
expiry = choose_expiry(days_out=14)
chain = client.get_chain(symbol, expiry)

strike = estimate_atm_strike(symbol)
short_call = pick_strike(chain, kind="call", strike=strike)
short_put  = pick_strike(chain, kind="put",  strike=strike)

long_call  = pick_strike(chain, kind="call", strike=strike + 10)
long_put   = pick_strike(chain, kind="put",  strike=strike - 10)

legs = [
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": short_put.symbol,  "side": "sell_to_open", "qty": 1},
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
    {"symbol": long_put.symbol,   "side": "buy_to_open",  "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_credit(legs))
client.manage_iron_fly(
    center_strike=strike,
    take_profit_fraction=0.5,
)
```

---

## **17\. Broken-Wing Butterfly**

**Description:** A butterfly spread where one wing is further away than the other, skewing risk/reward to one side.

**Use case & event example:** Used by traders with a directional bias seeking low-cost or credit exposure. Common during earnings when skew favors asymmetric structures.

**Where This Strategy Breaks:** Broken wing butterflies fail when price moves sharply toward the unprotected side, with volatility expansion potentially amplifying losses. Failure often stems from misjudged strike placement, directional bias, and concentrating risk on the wrong side.

**API workflow**

1. Choose symbol/expiry and target center strike.  
2. Construct butterfly with unequal wing distances.  
3. Place 3- or 4-leg order depending on construction.  
4. Monitor around target area and manage if price moves into risk zone.

**Code example**

```py
symbol = "QQQ"
expiry = choose_expiry(days_out=30)
chain = client.get_chain(symbol, expiry)

center = choose_target_price(symbol)

lower = center - 5
upper = center + 15

long_call_lower = pick_strike(chain, kind="call", strike=lower)
short_call_mid1 = pick_strike(chain, kind="call", strike=center)
short_call_mid2 = short_call_mid1  # quantity 2
long_call_upper = pick_strike(chain, kind="call", strike=upper)

legs = [
    {"symbol": long_call_lower.symbol, "side": "buy_to_open",  "qty": 1},
    {"symbol": short_call_mid1.symbol, "side": "sell_to_open", "qty": 2},
    {"symbol": long_call_upper.symbol, "side": "buy_to_open",  "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **18\. Jade Lizard**

**Description:** A strategy combining a short put and a short call spread designed so there is no risk on one side if premiums are structured properly.

**Use case & event example:** This strategy seeks short-premium exposure without upside risk. It suits bullish or neutral markets after volatility spikes, especially when upside potential is capped.

**Where This Strategy Breaks:** Jade Lizards fail when strong upside momentum challenges the short call, leading to rapid losses. Though downside risk is capped, rapid upside moves and volatility expansion threaten the position. Selling calls too close to the current price or entering before major events like earnings also causes issues. The main risk is underestimating upside speed.

**API workflow**

1. Select symbol/expiry.  
2. Pull chain.  
3. Sell OTM put.  
4. Sell OTM call and buy further OTM call to cap risk.  
5. Ensure total credit \> width of call spread (for no upside risk construction).  
6. Place 3-leg order.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=30)
chain = client.get_chain(symbol, expiry)

short_put  = pick_delta(chain, kind="put",  min_delta=-0.25, max_delta=-0.15)
short_call = pick_delta(chain, kind="call", min_delta=0.2,   max_delta=0.3)
long_call  = pick_above(short_call, width=5)

legs = [
    {"symbol": short_put.symbol,  "side": "sell_to_open", "qty": 1},
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
]

net_credit = estimate_credit(legs)
assert net_credit > (long_call.strike - short_call.strike) * 100

client.place_multi_leg_order(symbol, legs, net_price=net_credit)
```

---

## **19\. Christmas Tree / Skip-Strike Butterfly**

**Description:** Multi-strike structures that create asymmetric payoff profiles using three or more strikes, often concentrated near a target level with limited tail risk.

**Use case & event example**: Used when a trader seeks a precise price target or narrow expected range, typically near price magnets like round numbers or high open-interest strikes pre-expiration.

**Where This Strategy Breaks:** Christmas Tree Skip Butterflies fail when sharp early price movement exits the profit zone. These structures are sensitive to strike spacing; large directional moves overwhelm the payoff, and volatility expansion distorts expected risk asymmetry. The most common failure is misjudging the likelihood of price pinning near the target strike.

**API workflow**

1. Select symbol, expiry, and desired price range.  
2. Design strikes around target zone.  
3. Build legs according to specific Christmas tree/skip-strike rules.  
4. Place multi-leg order.  
5. Monitor as with other range-focused structures.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=30)
chain = client.get_chain(symbol, expiry)

strikes = design_christmas_tree_strikes(chain, target_range=(low, high))
legs = build_christmas_tree_legs(chain, strikes)

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

# SYNTHETIC POSITIONS

## **20\. Synthetic Long**

**Description:** Replicate long stock using long call \+ short put at the same strike and expiry.

**Use case & event example**: Used as a stock replacement for favorable options margin treatment, often around corporate actions, index rebalances, or tax-sensitive periods when direct stock ownership is undesirable.

**Where This Strategy Breaks:** Synthetic longs fail when volatility drops or execution costs increase, making them less efficient than holding shares. Unexpected behavior can occur around dividends, corporate actions, or early assignment. Risks like slippage and margin requirements, often subtle at entry, can compound due to small, consistent operational inefficiencies.

**API workflow**

1. Select symbol/expiry.  
2. Pull chain.  
3. Choose ATM strike.  
4. Buy ATM call, sell ATM put.  
5. Place 2-leg order.

**Code example**

```py
symbol = "AAPL"
expiry = choose_expiry(days_out=60)
chain = client.get_chain(symbol, expiry)

strike = estimate_atm_strike(symbol)
call = pick_strike(chain, kind="call", strike=strike)
put  = pick_strike(chain, kind="put",  strike=strike)

legs = [
    {"symbol": call.symbol, "side": "buy_to_open",  "qty": 1},
    {"symbol": put.symbol,  "side": "sell_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **21\. Synthetic Short**

**Description:** Replicate short stock using short call \+ long put at the same strike and expiry.

**Use case & event example**: Replicates short stock exposure using options. Typically employed before earnings with strong bearish conviction or when shorting shares is restricted.

**Where This Strategy Breaks:** Synthetic shorts fail during rapid upside moves due to quick loss acceleration. Volatility increases margin requirements and drawdowns. They are also sensitive to assignment risk and execution issues. Sudden reversals are the most common cause of failure.

**API workflow**

1. Select symbol/expiry.  
2. Pull chain.  
3. Choose ATM strike.  
4. Sell ATM call, buy ATM put.  
5. Place 2-leg order.

**Code example**

```py
symbol = "MSFT"
expiry = choose_expiry(days_out=45)
chain = client.get_chain(symbol, expiry)

strike = estimate_atm_strike(symbol)
call = pick_strike(chain, kind="call", strike=strike)
put  = pick_strike(chain, kind="put",  strike=strike)

legs = [
    {"symbol": call.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": put.symbol,  "side": "buy_to_open",  "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **22\. Synthetic Covered Call**

**Description:** Synthetic long position (call \+ short put) plus a short call, creating a payoff similar to a covered call using options only.

**Use case & event example**: Generates income without outright stock ownership. Often employed for high-priced stocks after earnings, prioritizing capital efficiency.

**Where This Strategy Breaks:** Synthetic covered calls are vulnerable when the underlying surges past the short call strike, quickly capping gains. Volatility compression hurts the long option's effectiveness and limits short call premium. High execution costs and assignment risk are also factors. The strategy's main struggle is its tendency to behave like outright short call exposure in rapid markets.

**API workflow**

1. Build synthetic long as above.  
2. Add OTM short call.  
3. Place combined 3-leg order.

**Code example**

```py
# Assuming call, put from synthetic long
otm_call = pick_above(call, width=5)

legs = [
    {"symbol": call.symbol,    "side": "buy_to_open",  "qty": 1},
    {"symbol": put.symbol,     "side": "sell_to_open", "qty": 1},
    {"symbol": otm_call.symbol,"side": "sell_to_open", "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **23\. Conversion / Reversal**

**Description:** Arbitrage-style structures using stock \+ options to exploit put-call parity mispricings (conversions and reversals).

**Use case & event example**: Advanced traders use this to exploit pricing inefficiencies, often occurring around dividends, funding dislocations, or hard-to-borrow stock situations.

**Where This Strategy Breaks:** Conversions and reversals fail when execution costs, slippage, or funding exceed the theoretical edge. Mispricings vanish fast, especially in volatile or illiquid markets, and trades are sensitive to dividends, interest rates, and early assignment. The main failure point is assuming frictionless execution where it doesn't exist.

**API workflow**

1. Detect mispricing vs theoretical parity.  
2. Construct appropriate legs (stock \+ call \+ put).  
3. Place all legs as a coordinated strategy.

**Code example**

```py
symbol = "SPY"
mispricing = detect_parity_mispricing(symbol)

if mispricing:
    legs = build_conversion_or_reversal_legs(symbol, mispricing)
    client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

# INCOME / PREMIUM STRATEGIES

## **24\. Wheel Strategy**

**Description:** A cycle of selling cash-secured puts to acquire shares and then selling covered calls against those shares; repeated over time.

**Use case & event example**: Used for systematic income and accumulation. Commonly run in sideways or gently trending markets, rotating between CSPs and covered calls as volatility ebbs and flows.

**Where This Strategy Breaks:** The wheel strategy fails due to: sustained downtrends causing repeated assignments and concentrated risk; volatility spikes creating poor entries and reducing flexibility; poor position sizing; and, most commonly, passive management instead of active exposure control.

**API workflow**

1. If no shares → run cash-secured put logic.  
2. If assigned → start covered call logic.  
3. Loop per symbol with risk filters.

**Code example**

```py
def run_wheel(symbol: str):
    while True:
        if not client.has_shares(symbol):
            open_csp(symbol)
            wait_for_profit_or_assignment(symbol)
        else:
            open_covered_calls(symbol)
            wait_for_calls_to_resolve(symbol)
```

---

## **25\. Poor Man’s Covered Call (PMCC)**

**Description:** Use a long-dated deep ITM call (LEAP) instead of stock, and sell shorter-dated OTM calls against it.

**Use case & event example**: Used to replicate covered calls with less capital. Often deployed after pullbacks in high-quality names, using long-dated calls paired with short-term premium sales.

**Where This Strategy Breaks:** Poor Man's Covered Calls fail when the underlying stock is choppy instead of trending, causing the long call to decay or suffer volatility compression. Aggressive short call sales can limit upside, and poor selection of the long call's delta or expiration also contributes to failure. The most common issue is a mismatch between the long-term exposure and short-term income.

**API workflow**

1. Select long-dated expiry and deep ITM call (high delta).  
2. Select near-term expiry OTM call to sell.  
3. Place 2-leg order or sequential orders.  
4. Roll short calls over time.

**Code example**

```py
symbol = "AAPL"
long_expiry = choose_expiry(days_out=365)
short_expiry = choose_expiry(days_out=30)

long_chain = client.get_chain(symbol, long_expiry)
short_chain = client.get_chain(symbol, short_expiry)

leap_call = pick_delta(long_chain, kind="call", min_delta=0.8, max_delta=0.95)
short_call = pick_delta(short_chain, kind="call", min_delta=0.2, max_delta=0.3)

client.place_order(leap_call.symbol, side="buy_to_open", qty=1)
client.place_order(short_call.symbol, side="sell_to_open", qty=1)
```

---

## **26\. Ratio Spreads**

**Description:** Buy 1 option and sell 2 or more options at a different strike to shape convexity and risk, often initiated for a small debit or credit.

**Use case & event example**: Used when traders want cheap convexity with conditional risk. Often placed around earnings, when skew allows favorable ratios that benefit from moderate moves.

**Where This Strategy Breaks:** Ratio spreads fail when price sharply moves toward the uncovered short options, with volatility expansion quickly amplifying losses due to the extra short exposure. Sharp directional moves and gaps pose the biggest threat. Failure commonly stems from underestimating tail risk and over-reliance on mean reversion.

**API workflow**

1. Select symbol/expiry.  
2. Pull chain.  
3. Choose long option at one strike.  
4. Choose short options at another strike with higher/lower level, ratio \> 1\.  
5. Place multi-leg order with defined quantities.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=30)
chain = client.get_chain(symbol, expiry)

long_call = pick_delta(chain, kind="call", min_delta=0.25, max_delta=0.35)
short_call = pick_above(long_call, width=5)

legs = [
    {"symbol": long_call.symbol,  "side": "buy_to_open",  "qty": 1},
    {"symbol": short_call.symbol, "side": "sell_to_open", "qty": 2},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

# ADVANCED / QUANT STRATEGIES

## **27\. Box Spread**

**Description:** A combination of a bull call spread and a bear put spread with the same strikes and expiry, synthetically creating a fixed payoff.

**Use case & event example**: Used to create synthetic financing when pricing deviates from theory. Typically appears during rate dislocations or stressed funding environments.

**Where This Strategy Breaks:** Box spreads fail when execution costs (commissions, slippage, financing, margin) negate the theoretical payoff. They are highly sensitive to early assignment, interest rate changes, and liquidity. The main risk is treating the trade as risk-free when operational factors dominate.

**API workflow**

1. Detect pricing suitable for box construction.  
2. Construct 4-leg box.  
3. Place multi-leg order.

**Code example**

```py
symbol = "SPY"
expiry = choose_expiry(days_out=180)
chain = client.get_chain(symbol, expiry)

legs = build_box_spread_legs(chain)
client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **28\. Risk Reversal**

**Description:** Buy an OTM call and sell an OTM put (bullish) or the reverse (bearish); expresses directional view and skew usage.

**Use case & event example**: Used to express directional conviction while leveraging skew. Often deployed after earnings surprises, when traders want upside exposure while accepting downside assignment risk.

**Where This Strategy Breaks:** Risk reversals fail when the underlying asset moves sharply against the trade's bias. Volatility changes can unevenly reprice the legs, skewing exposure. Gaps, earnings, or macro events causing asymmetric moves pose high vulnerability. The most frequent failure is underestimating the rapid acceleration of losses on the short option.

**API workflow**

1. Select symbol/expiry.  
2. Pull chain.  
3. Pick OTM put and OTM call in desired deltas.  
4. Place multi-leg order with appropriate sides.

**Code example**

```py
symbol = "XOM"
expiry = choose_expiry(days_out=45)
chain = client.get_chain(symbol, expiry)

short_put = pick_delta(chain, kind="put",  min_delta=-0.25, max_delta=-0.15)
long_call = pick_delta(chain, kind="call", min_delta=0.2,   max_delta=0.3)

legs = [
    {"symbol": short_put.symbol, "side": "sell_to_open", "qty": 1},
    {"symbol": long_call.symbol, "side": "buy_to_open",  "qty": 1},
]

client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **29\. Hedged Iron Fly Variants**

**Description:** Iron fly structures with additional tail hedges (e.g., extra OTM options) to better control extreme moves.

**Use case & event example**: Used when traders want premium capture with extra tail protection. Often placed around macro weeks, where unexpected volatility spikes remain possible.

**Where This Strategy Breaks:** Hedged iron fly variants fail when price moves sharply away from the center strike before hedges can offset exposure. Volatility spikes may overwhelm the structure, reducing protection. These trades are highly sensitive to timing, and small misalignments increase risk. Operational complexity and execution friction are the most common causes of failure.

**API workflow**

1. Build base iron fly.  
2. Add extra tail hedges.  
3. Place combined multi-leg order.

**Code example**

```py
symbol = "SPY"
base_legs = build_iron_fly_legs(symbol)
tail_hedges = build_tail_hedge_legs(symbol)

legs = base_legs + tail_hedges
client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **30\. Volatility Arbitrage (IV vs HV)**

**Description:** Strategies that go long or short options based on discrepancies between implied volatility (IV) and realized/historical volatility (HV).

**Use case & event example**: Used when implied volatility diverges meaningfully from realized volatility. Common during earnings season or regime shifts, when IV lags actual movement.

**Where This Strategy Breaks:** IV vs. HV arbitrage fails when realized volatility differs from expectation, or when implied volatility shifts unexpectedly during market changes or events. The trade also breaks down if execution costs, hedging slippage, or mistiming negate the theoretical advantage. Over-relying on persistent historical volatility relationships is the main risk.

**API workflow**

1. Compute HV for each symbol.  
2. Compare HV vs IV per strike/expiry.  
3. Build candidate lists for long/short vol.  
4. Place option baskets accordingly.

**Code example**

```py
universe = ["SPY", "QQQ", "IWM"]

for symbol in universe:
    iv_surface = get_iv_surface(symbol)
    hv = compute_realized_vol(symbol)
    candidates = screen_iv_vs_hv(iv_surface, hv)

    for c in candidates:
        legs = build_vol_arb_legs(c)
        client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

## **31\. Calendar Strangles / Diagonal Condors**

**Description:** Hybrids that mix calendar and condor logic: different expiries plus multiple strikes to shape term-structure and range views.

**Use case & event example**: Used to express views on both price range and volatility term structure. Often deployed around earnings cycles, selling near-term volatility while holding longer-dated exposure.

### **Where This Strategy Breaks:** Calendar strangles and diagonal condors fail when early, large directional moves overwhelm longer-dated legs before front-month decay can help. Volatility term structure shifts, particularly unexpected back-month IV compression, also distort exposure. These event-sensitive strategies demand precise strike placement; complexity and leg misalignment are the main failure causes.

**API workflow**

1. Select near and far expiries.  
2. Pull both chains.  
3. Build legs across expiries and strikes.  
4. Place multi-leg order.

**Code example**

```py
symbol = "SPY"
near_exp = choose_expiry(days_out=7)
far_exp  = choose_expiry(days_out=45)

near_chain = client.get_chain(symbol, near_exp)
far_chain  = client.get_chain(symbol, far_exp)

legs = build_calendar_condor_legs(near_chain, far_chain)
client.place_multi_leg_order(symbol, legs, net_price=estimate_combo_price(legs))
```

---

# EVENT-DRIVEN WORKFLOWS

## **32\. Earnings IV Crush Engine**

**Description:** A framework for pre- and post-earnings strategies based on implied move, IV levels, and historical behavior.

**Use case & event example**: Used to systematically trade volatility expansion before earnings and contraction after. Triggered by scheduled earnings releases with historically overstated implied moves.

**Where This Strategy Breaks:** Earnings IV crush trades fail when the actual post-earnings move is larger than implied volatility anticipated. Big gaps or sustained trends can overcome short premium before volatility contraction helps. Trades are also vulnerable when earnings guidance signals a regime change. The most common failure is misjudging the balance of expected move versus tail risk.

**API workflow**

1. Ingest earnings calendar.   
2. For each symbol, detect pre-event and post-event windows.  
3. In pre-window, consider long straddles/strangles or defined-risk plays.  
4. In post-window, evaluate short premium or directional spreads.

**Code example**

```py
def earnings_engine(symbols):
    for symbol in symbols:
        event = get_next_earnings(symbol)
        if not event:
            continue

        if in_pre_event_window(event):
            open_pre_earnings_long_vol(symbol, event)
        elif in_post_event_window(event):
            open_post_earnings_premium_or_trend(symbol, event)
```

---

## **33\. Pre-Market IV Expansion**

**Description:** Workflow to react to overnight IV changes and news.

**Use case & event example**: Used to react to overnight news and volatility repricing. Common after earnings, guidance updates, or geopolitical headlines that shift pre-market option pricing.

**Where This Strategy Breaks:** Pre-market IV expansion trades fail when expected catalysts don't sustain price movement post-open. Rapid volatility compression after the open can quickly erode premium. Low pre-market liquidity causes false signals, and misjudging pre-open risk is the most frequent failure.

**API workflow**

1. Monitor overnight IV and price gaps.  
2. Flag symbols exceeding thresholds.  
3. Open appropriate long/short vol strategies at or near the open.

**Code example**

```py
def premarket_iv_engine(symbols):
    for symbol in symbols:
        iv_change = measure_overnight_iv_change(symbol)
        gap = measure_overnight_gap(symbol)
        if iv_change > threshold or abs(gap) > gap_threshold:
            execute_premarket_strategy(symbol, iv_change, gap)
```

---

## **34\. Post-Earnings Drift Automation**

**Description:** Systematic workflow to trade the tendency of stocks to drift in the direction of the earnings surprise over subsequent days.

**Use case & event example**: Used to capture directional follow-through after earnings surprises. Often applied in growth or momentum stocks, where price trends persist beyond the initial reaction.

**Where This Strategy Breaks:** Post-earnings drift automation fails when initial reactions fully price in information, momentum doesn't follow through, or broader market moves (especially risk-off) overwhelm the single stock. Liquidity dry-up after the event causes slippage. The most common failure is entering too late after the initial reaction.

**API workflow**

1. After earnings, read surprise (EPS, revenue, guidance).  
2. Map surprise to directional bias.  
3. Choose directional strategy (single-leg or spread).  
4. Size and place orders.

**Code example**

```py
def post_earnings_drift_engine(symbols):
    for symbol in symbols:
        if not had_earnings_recently(symbol):
            continue
        surprise = get_earnings_surprise(symbol)
        direction = map_surprise_to_direction(surprise)
        strategy = select_directional_structure(direction)
        execute_directional_trade(symbol, strategy)
```

---

## **35\. Macro Events & OPEX / Gamma Workflows**

**Description:** Frameworks for trading around macro prints (CPI, FOMC, NFP) and options expiration (OPEX) where gamma and positioning can impact price.

**Use case & event example:** Used to trade around positioning-driven price behavior. Common around CPI, FOMC, NFP, and monthly OPEX, when dealer gamma and open interest materially affect price action.

**Where This Strategy Breaks:** Macro and OPEX gamma workflows fail when price action is erratic, not directional or pinned. Sudden liquidity shifts, dealer repositioning, or unexpected macro headlines quickly invalidate gamma assumptions. Timing is crucial; entering too early or late in the OPEX cycle distorts outcomes. Overconfidence in pinning without accounting for regime shifts is the primary failure point.

**API workflow**

1. Ingest macro calendar and OPEX dates.  
2. Classify market regime (high/low vol, positioning, gamma levels).  
3. Select strategy template per event/ regime.  
4. Execute with risk limits.

**Code example**

```py
def macro_and_opex_engine(events):
    for event in events:
        symbols = event.related_symbols
        regime = classify_regime(event)

        for symbol in symbols:
            strategy = pick_strategy_for_event(symbol, event, regime)
            execute_event_strategy(symbol, strategy)
```

---



## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tarricsookdeo",
  "slug": "claw-skill-public-dot-com",
  "displayName": "public-dot-com",
  "latest": {
    "version": "0.1.5",
    "publishedAt": 1770824951168,
    "commit": "https://github.com/openclaw/skills/commit/389392eb4d0cdee303203f455ceba766e427fdcf"
  },
  "history": [
    {
      "version": "0.1.4",
      "publishedAt": 1770574055944,
      "commit": "https://github.com/openclaw/skills/commit/9ee3c5a7ce4c3ce2d615b8d542c2e87f7dbb691a"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1770322792925,
      "commit": "https://github.com/clawdbot/skills/commit/dd65081c4b80e64aab14983a969b086865c0220d"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770239296020,
      "commit": "https://github.com/clawdbot/skills/commit/f2a3da7818d684e0481c2e12440dbf3e996889f7"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770160150757,
      "commit": "https://github.com/clawdbot/skills/commit/70938fb0878e53dc885d9f337955b77f628b283c"
    }
  ]
}
```

### requirements.txt

```text
publicdotcom-py>=0.1.8
```

### scripts/cancel_order.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def cancel_order(order_id, account_id=None):
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(
                default_account_number=account_id
            )
        )

        client.cancel_order(order_id=order_id, account_id=account_id)

        print("=" * 60)
        print("ORDER CANCELLATION REQUESTED")
        print("=" * 60)
        print(f"\n  Order ID: {order_id}")
        print(f"  Account: {account_id}")
        print("\n" + "=" * 60)

        client.close()
    except Exception as e:
        print(f"Error cancelling order: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Cancel an order on your Public.com account")
    parser.add_argument(
        "--order-id",
        required=True,
        help="The order ID to cancel"
    )
    parser.add_argument(
        "--account-id",
        required=False,
        help="Account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)"
    )

    args = parser.parse_args()
    cancel_order(order_id=args.order_id, account_id=args.account_id)
```

### scripts/config.py

```python
"""
Secure config loader for Public.com skill.
Reads API secret and account ID from secure file or environment variables.
"""
import os


def get_api_secret():
    """
    Get PUBLIC_COM_SECRET from secure file or environment.
    Tries in order:
    1. ~/.openclaw/workspace/.secrets/public_com_secret.txt
    2. PUBLIC_COM_SECRET environment variable
    
    Returns the secret string or None if not found.
    """
    # Try secure file first
    secret_file = os.path.expanduser("~/.openclaw/workspace/.secrets/public_com_secret.txt")
    if os.path.exists(secret_file):
        try:
            with open(secret_file, 'r') as f:
                secret = f.read().strip()
                if secret:
                    return secret
        except Exception:
            pass
    
    # Fall back to environment variable
    return os.getenv("PUBLIC_COM_SECRET")


def get_account_id():
    """
    Get PUBLIC_COM_ACCOUNT_ID from secure file or environment.
    Tries in order:
    1. ~/.openclaw/workspace/.secrets/public_com_account.txt
    2. PUBLIC_COM_ACCOUNT_ID environment variable
    
    Returns the account ID string or None if not found.
    """
    # Try secure file first
    account_file = os.path.expanduser("~/.openclaw/workspace/.secrets/public_com_account.txt")
    if os.path.exists(account_file):
        try:
            with open(account_file, 'r') as f:
                account_id = f.read().strip()
                if account_id:
                    return account_id
        except Exception:
            pass
    
    # Fall back to environment variable
    return os.getenv("PUBLIC_COM_ACCOUNT_ID")
```

### scripts/get_accounts.py

```python
import os
import subprocess
import sys

try:
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig

from config import get_api_secret


def get_accounts():
    secret = get_api_secret()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration()
        )

        accounts_response = client.get_accounts()

        print("Your Public.com Accounts:")
        print("-" * 40)
        for account in accounts_response.accounts:
            print(f"Account ID: {account.account_id}")
            print(f"Account Type: {account.account_type}")
            print("-" * 40)

        client.close()
    except Exception as e:
        print(f"Error fetching accounts: {e}")
        sys.exit(1)


if __name__ == "__main__":
    get_accounts()
```

### scripts/get_history.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_history(account_id=None, transaction_type=None, limit=None):
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id),
        )

        history = client.get_history()
        transactions = history.transactions

        # Filter by transaction type if specified
        if transaction_type:
            transactions = [t for t in transactions if t.type.value == transaction_type]

        # Apply limit if specified
        if limit:
            transactions = transactions[:limit]

        if not transactions:
            print("No transactions found.")
            client.close()
            return

        print("=" * 80)
        print(f"TRANSACTION HISTORY - Account: {account_id}")
        print("=" * 80)

        # Group transactions by type for better organization
        trades = [t for t in transactions if t.type.value == "TRADE"]
        money_movements = [t for t in transactions if t.type.value == "MONEY_MOVEMENT"]
        position_adjustments = [t for t in transactions if t.type.value == "POSITION_ADJUSTMENT"]

        def format_amount(amount):
            if amount is None:
                return "N/A"
            sign = "+" if amount >= 0 else ""
            return f"{sign}${amount:,.2f}"

        def format_quantity(qty):
            if qty is None:
                return "N/A"
            return f"{qty:,.5f}".rstrip("0").rstrip(".")

        def print_transaction(t):
            print(f"\n  [{t.timestamp.strftime('%Y-%m-%d %H:%M:%S')}]")
            print(f"  ID: {t.id}")
            print(f"  Description: {t.description}")
            if t.symbol:
                security_type = f" ({t.security_type.value})" if t.security_type else ""
                print(f"  Symbol: {t.symbol}{security_type}")
            if t.side:
                print(f"  Side: {t.side.value}")
            if t.quantity is not None:
                print(f"  Quantity: {format_quantity(t.quantity)}")
            if t.net_amount is not None:
                print(f"  Net Amount: {format_amount(t.net_amount)}")
            if t.principal_amount is not None:
                print(f"  Principal: {format_amount(t.principal_amount)}")
            if t.fees is not None and t.fees != 0:
                print(f"  Fees: ${t.fees:,.2f}")
            if t.direction:
                print(f"  Direction: {t.direction.value}")
            print(f"  Sub-type: {t.sub_type.value}")

        if trades:
            print("\n" + "-" * 80)
            print("📈 TRADES")
            print("-" * 80)
            for t in trades:
                print_transaction(t)

        if money_movements:
            print("\n" + "-" * 80)
            print("💰 MONEY MOVEMENTS")
            print("-" * 80)
            for t in money_movements:
                print_transaction(t)

        if position_adjustments:
            print("\n" + "-" * 80)
            print("🔄 POSITION ADJUSTMENTS")
            print("-" * 80)
            for t in position_adjustments:
                print_transaction(t)

        print("\n" + "=" * 80)
        print(f"Total transactions: {len(transactions)}")
        print(f"  Trades: {len(trades)}")
        print(f"  Money Movements: {len(money_movements)}")
        print(f"  Position Adjustments: {len(position_adjustments)}")
        print("=" * 80)

        client.close()
    except Exception as e:
        print(f"Error fetching history: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Get transaction history from Public.com")
    parser.add_argument(
        "--account-id",
        required=False,
        help="Your Public.com account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)",
    )
    parser.add_argument(
        "--type",
        choices=["TRADE", "MONEY_MOVEMENT", "POSITION_ADJUSTMENT"],
        help="Filter by transaction type",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit number of transactions returned",
    )
    args = parser.parse_args()
    get_history(
        account_id=args.account_id,
        transaction_type=args.type,
        limit=args.limit,
    )
```

### scripts/get_instrument.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        InstrumentType,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        InstrumentType,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_instrument(symbol, instrument_type="EQUITY"):
    """
    Get details for a specific instrument by symbol.

    Args:
        symbol: The ticker symbol (e.g., AAPL, BTC)
        instrument_type: The instrument type (EQUITY, OPTION, CRYPTO)
    """
    secret = get_api_secret()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    instrument_type_map = {
        "EQUITY": InstrumentType.EQUITY,
        "OPTION": InstrumentType.OPTION,
        "CRYPTO": InstrumentType.CRYPTO,
    }

    account_id = get_account_id()

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id)
        )

        inst_type = instrument_type_map.get(instrument_type.upper())
        if not inst_type:
            print(f"Error: Invalid instrument type '{instrument_type}'. Must be EQUITY, OPTION, or CRYPTO.")
            sys.exit(1)

        response = client.get_instrument(symbol=symbol, instrument_type=inst_type)

        print("=" * 70)
        print("INSTRUMENT DETAILS")
        print("=" * 70)

        # Instrument info
        if response.instrument:
            print(f"\n  Symbol: {response.instrument.symbol}")
            print(f"  Type: {response.instrument.type.value}")

        # Trading status
        if response.trading:
            print(f"  Trading: {response.trading.value}")

        # Fractional trading
        if response.fractional_trading:
            print(f"  Fractional Trading: {response.fractional_trading.value}")

        # Option trading
        if response.option_trading:
            print(f"  Option Trading: {response.option_trading.value}")

        # Option spread trading
        if response.option_spread_trading:
            print(f"  Option Spread Trading: {response.option_spread_trading.value}")

        # Instrument details (if available)
        if response.instrument_details:
            print(f"\n  Additional Details:")
            print(f"    {response.instrument_details}")

        print("\n" + "=" * 70)

        client.close()
    except Exception as e:
        print(f"Error fetching instrument: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Get details for a specific instrument from Public.com",
        epilog="Examples:\n"
               "  python3 get_instrument.py --symbol AAPL\n"
               "  python3 get_instrument.py --symbol AAPL --type EQUITY\n"
               "  python3 get_instrument.py --symbol BTC --type CRYPTO",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--symbol",
        required=True,
        help="The ticker symbol (e.g., AAPL, BTC)"
    )
    parser.add_argument(
        "--type",
        choices=["EQUITY", "OPTION", "CRYPTO"],
        default="EQUITY",
        help="Instrument type (default: EQUITY)"
    )

    args = parser.parse_args()

    get_instrument(
        symbol=args.symbol,
        instrument_type=args.type
    )
```

### scripts/get_instruments.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        InstrumentsRequest,
        InstrumentType,
        Trading,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        InstrumentsRequest,
        InstrumentType,
        Trading,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_instruments(instrument_types=None, trading_filter=None, search=None, limit=None):
    """
    Get all available instruments with optional filtering.

    Args:
        instrument_types: List of instrument types to filter (EQUITY, OPTION, CRYPTO)
        trading_filter: List of trading statuses to filter (BUY_AND_SELL, BUY_ONLY, SELL_ONLY, NOT_TRADABLE)
        search: Optional search string to filter by symbol or name
        limit: Optional limit on number of results to display
    """
    secret = get_api_secret()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    # Default to EQUITY if no types specified
    if not instrument_types:
        instrument_types = ["EQUITY"]

    instrument_type_map = {
        "EQUITY": InstrumentType.EQUITY,
        "OPTION": InstrumentType.OPTION,
        "CRYPTO": InstrumentType.CRYPTO,
    }

    trading_map = {
        "BUY_AND_SELL": Trading.BUY_AND_SELL,
    }

    account_id = get_account_id()

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id)
        )

        # Build request
        request_kwargs = {}

        # Add type filter
        type_filters = [instrument_type_map[t] for t in instrument_types]
        request_kwargs["type_filter"] = type_filters

        # Add trading filter if specified
        if trading_filter:
            trade_filters = [trading_map[t] for t in trading_filter]
            request_kwargs["trading_filter"] = trade_filters

        request = InstrumentsRequest(**request_kwargs)
        response = client.get_all_instruments(request)

        # Extract instruments list from response
        instruments_list = response.instruments if hasattr(response, 'instruments') else []

        # Apply search filter if specified
        if search:
            search_lower = search.lower()
            instruments_list = [
                inst for inst in instruments_list
                if search_lower in inst.instrument.symbol.lower()
            ]

        # Apply limit
        if limit and limit > 0:
            instruments_list = instruments_list[:limit]

        print("=" * 70)
        print("AVAILABLE INSTRUMENTS")
        print(f"Filters: Type={instrument_types}" + (f", Trading={trading_filter}" if trading_filter else ""))
        if search:
            print(f"Search: '{search}'")
        print("=" * 70)

        if not instruments_list:
            print("\n  No instruments found matching the criteria.")
            print("\n" + "=" * 70)
            client.close()
            return

        count = 0
        for inst in instruments_list:
            count += 1
            symbol = inst.instrument.symbol
            inst_type = inst.instrument.type.value

            print(f"\n  {symbol} ({inst_type})")

            # Trading status
            if inst.trading:
                print(f"    Trading: {inst.trading.value}")

            # Fractional trading
            if inst.fractional_trading:
                print(f"    Fractional Trading: {inst.fractional_trading.value}")

            # Option trading
            if inst.option_trading:
                print(f"    Option Trading: {inst.option_trading.value}")

            # Option spread trading
            if inst.option_spread_trading:
                print(f"    Option Spread Trading: {inst.option_spread_trading.value}")

        print("\n" + "=" * 70)
        print(f"Total Instruments: {count}")
        print("=" * 70)

        client.close()
    except Exception as e:
        print(f"Error fetching instruments: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Get all available instruments from Public.com",
        epilog="Examples:\n"
               "  python3 get_instruments.py\n"
               "  python3 get_instruments.py --type EQUITY CRYPTO\n"
               "  python3 get_instruments.py --type EQUITY --trading BUY_AND_SELL\n"
               "  python3 get_instruments.py --search AAPL\n"
               "  python3 get_instruments.py --limit 50",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "--type",
        nargs="+",
        choices=["EQUITY", "OPTION", "CRYPTO"],
        default=["EQUITY"],
        help="Instrument type(s) to filter (default: EQUITY)"
    )
    parser.add_argument(
        "--trading",
        nargs="+",
        choices=["BUY_AND_SELL", "BUY_ONLY", "SELL_ONLY", "NOT_TRADABLE"],
        help="Trading status filter"
    )
    parser.add_argument(
        "--search",
        help="Search by symbol or name (case-insensitive)"
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="Limit number of results displayed"
    )

    args = parser.parse_args()

    get_instruments(
        instrument_types=args.type,
        trading_filter=args.trading,
        search=args.search,
        limit=args.limit
    )
```

### scripts/get_option_chain.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderInstrument,
        InstrumentType,
        OptionChainRequest,
        OptionExpirationsRequest,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderInstrument,
        InstrumentType,
        OptionChainRequest,
        OptionExpirationsRequest,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_option_expirations(client, symbol):
    """Get available expiration dates for a symbol."""
    request = OptionExpirationsRequest(
        instrument=OrderInstrument(symbol=symbol, type=InstrumentType.EQUITY)
    )
    response = client.get_option_expirations(request)
    return response.expirations if hasattr(response, 'expirations') else []


def list_expirations(symbol, account_id=None):
    """List available expiration dates for a symbol."""
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id)
        )

        expirations = get_option_expirations(client, symbol)

        print("=" * 50)
        print(f"OPTION EXPIRATIONS - {symbol}")
        print("=" * 50)

        if not expirations:
            print("\n  No expiration dates found.")
        else:
            print(f"\n  Available expiration dates:")
            for i, exp in enumerate(expirations, 1):
                # Format the date nicely if it's a date object
                if hasattr(exp, 'strftime'):
                    date_str = exp.strftime('%Y-%m-%d')
                else:
                    date_str = str(exp)
                print(f"    {i}. {date_str}")

        print("\n" + "=" * 50)
        client.close()
    except Exception as e:
        print(f"Error fetching expirations: {e}")
        sys.exit(1)


def parse_osi_symbol(osi_symbol):
    """
    Parse an OSI option symbol to extract strike price.
    Format: AAPL260204C00175000
    - Last 8 digits are strike * 1000 (00175000 = $175.00)
    """
    try:
        strike_str = osi_symbol[-8:]
        strike = int(strike_str) / 1000
        return strike
    except (ValueError, IndexError):
        return None


def format_decimal(value, prefix="$", default="--"):
    """Format a decimal value for display."""
    if value is None:
        return default
    try:
        from decimal import Decimal
        if isinstance(value, Decimal):
            return f"{prefix}{float(value):,.2f}"
        elif isinstance(value, (int, float)):
            return f"{prefix}{value:,.2f}"
        else:
            return str(value)
    except (ValueError, TypeError):
        return default


def format_int(value, default="--"):
    """Format an integer value for display."""
    if value is None:
        return default
    try:
        return f"{int(value):,}"
    except (ValueError, TypeError):
        return default


def get_option_chain(symbol, expiration_date=None, account_id=None):
    """
    Get option chain for a symbol and expiration date.

    Args:
        symbol: The underlying symbol (e.g., AAPL)
        expiration_date: Expiration date (YYYY-MM-DD). If not provided, uses the nearest expiration.
        account_id: Account ID (optional, uses PUBLIC_COM_ACCOUNT_ID env var if not provided)
    """
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id)
        )

        # If no expiration date provided, get the first available one
        if not expiration_date:
            expirations = get_option_expirations(client, symbol)
            if not expirations:
                print(f"Error: No option expirations found for {symbol}")
                sys.exit(1)
            expiration_date = expirations[0]
            print(f"Using nearest expiration: {expiration_date}")

        # Build the request
        request = OptionChainRequest(
            instrument=OrderInstrument(symbol=symbol, type=InstrumentType.EQUITY),
            expiration_date=expiration_date
        )

        option_chain = client.get_option_chain(request)

        # Get base symbol from response
        base_symbol = getattr(option_chain, 'base_symbol', symbol)

        print("=" * 120)
        print(f"OPTION CHAIN - {base_symbol}")
        print(f"Expiration: {expiration_date}")
        print("=" * 120)

        # Get calls and puts from the response
        calls = getattr(option_chain, 'calls', []) or []
        puts = getattr(option_chain, 'puts', []) or []

        def print_options(options, option_type):
            """Print a list of options (calls or puts)."""
            if not options:
                return

            emoji = "📈" if option_type == "CALLS" else "📉"
            print(f"\n{emoji} {option_type}")
            print("-" * 120)
            print(f"  {'OSI Symbol':<25} {'Strike':>10} {'Bid':>10} {'BidSz':>8} {'Ask':>10} {'AskSz':>8} {'Last':>10} {'Volume':>10} {'OI':>10}")
            print(f"  {'-'*25} {'-'*10} {'-'*10} {'-'*8} {'-'*10} {'-'*8} {'-'*10} {'-'*10} {'-'*10}")

            for opt in options:
                # Get OSI symbol from instrument
                osi_symbol = opt.instrument.symbol if hasattr(opt, 'instrument') else "N/A"

                # Parse strike from OSI symbol
                strike = parse_osi_symbol(osi_symbol)

                # Get quote data
                bid = getattr(opt, 'bid', None)
                bid_size = getattr(opt, 'bid_size', None)
                ask = getattr(opt, 'ask', None)
                ask_size = getattr(opt, 'ask_size', None)
                last = getattr(opt, 'last', None)
                volume = getattr(opt, 'volume', None)
                oi = getattr(opt, 'open_interest', None)

                # Format values
                strike_str = f"${strike:,.2f}" if strike else "--"
                bid_str = format_decimal(bid)
                bid_sz_str = format_int(bid_size)
                ask_str = format_decimal(ask)
                ask_sz_str = format_int(ask_size)
                last_str = format_decimal(last)
                vol_str = format_int(volume)
                oi_str = format_int(oi)

                print(f"  {osi_symbol:<25} {strike_str:>10} {bid_str:>10} {bid_sz_str:>8} {ask_str:>10} {ask_sz_str:>8} {last_str:>10} {vol_str:>10} {oi_str:>10}")

        # Print calls and puts
        print_options(calls, "CALLS")
        print_options(puts, "PUTS")

        if not calls and not puts:
            print("\n  No options data found in the response.")

        print("\n" + "=" * 120)
        print(f"Total: {len(calls)} calls, {len(puts)} puts")
        print("=" * 120)

        client.close()
    except Exception as e:
        print(f"Error fetching option chain: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Get option chain for a symbol",
        epilog="Examples:\n"
               "  python3 get_option_chain.py AAPL --list-expirations\n"
               "  python3 get_option_chain.py AAPL\n"
               "  python3 get_option_chain.py AAPL --expiration 2026-03-20",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "symbol",
        help="The underlying symbol (e.g., AAPL)"
    )
    parser.add_argument(
        "--expiration",
        help="Expiration date (YYYY-MM-DD). If not provided, uses the nearest expiration."
    )
    parser.add_argument(
        "--list-expirations",
        action="store_true",
        help="List available expiration dates instead of fetching the chain"
    )
    parser.add_argument(
        "--account-id",
        required=False,
        help="Account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)"
    )

    args = parser.parse_args()

    if args.list_expirations:
        list_expirations(symbol=args.symbol.upper(), account_id=args.account_id)
    else:
        get_option_chain(
            symbol=args.symbol.upper(),
            expiration_date=args.expiration,
            account_id=args.account_id
        )
```

### scripts/get_option_expirations.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderInstrument,
        InstrumentType,
        OptionExpirationsRequest,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderInstrument,
        InstrumentType,
        OptionExpirationsRequest,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_option_expirations(symbol, account_id=None):
    """
    Get available option expiration dates for a symbol.

    Args:
        symbol: The underlying symbol (e.g., AAPL)
        account_id: Account ID (optional, uses PUBLIC_COM_ACCOUNT_ID env var if not provided)
    """
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id)
        )

        request = OptionExpirationsRequest(
            instrument=OrderInstrument(symbol=symbol, type=InstrumentType.EQUITY)
        )
        response = client.get_option_expirations(request)

        expirations = response.expirations if hasattr(response, 'expirations') else []

        print("=" * 50)
        print(f"OPTION EXPIRATIONS - {symbol}")
        print("=" * 50)

        if not expirations:
            print("\n  No expiration dates found.")
            print("\n" + "=" * 50)
            client.close()
            return

        print(f"\n  Available expiration dates ({len(expirations)} total):")
        print()

        for i, exp in enumerate(expirations, 1):
            # Format the date nicely if it's a date object
            if hasattr(exp, 'strftime'):
                date_str = exp.strftime('%Y-%m-%d (%a, %b %d)')
            else:
                date_str = str(exp)
            print(f"    {i:3}. {date_str}")

        print("\n" + "=" * 50)
        print(f"Use with option chain: python3 scripts/get_option_chain.py {symbol} --expiration YYYY-MM-DD")
        print("=" * 50)

        client.close()
    except Exception as e:
        print(f"Error fetching option expirations: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Get available option expiration dates for a symbol",
        epilog="Examples:\n"
               "  python3 get_option_expirations.py AAPL\n"
               "  python3 get_option_expirations.py TSLA\n"
               "  python3 get_option_expirations.py SPY",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "symbol",
        help="The underlying symbol (e.g., AAPL)"
    )
    parser.add_argument(
        "--account-id",
        required=False,
        help="Account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)"
    )

    args = parser.parse_args()

    get_option_expirations(symbol=args.symbol.upper(), account_id=args.account_id)
```

### scripts/get_option_greeks.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_option_greeks(osi_symbols, account_id=None):
    """
    Get option greeks for one or more OSI option symbols.

    Args:
        osi_symbols: List of OSI option symbols (e.g., AAPL260116C00270000)
        account_id: Account ID (optional, uses PUBLIC_COM_ACCOUNT_ID env var if not provided)
    """
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(
                default_account_number=account_id
            )
        )

        greeks_response = client.get_option_greeks(osi_symbols=osi_symbols)

        print("=" * 70)
        print("OPTION GREEKS")
        print("=" * 70)

        if not greeks_response.greeks:
            print("\n  No greeks data found for the provided symbols.")
            print("\n" + "=" * 70)
            client.close()
            return

        for greek_data in greeks_response.greeks:
            # Get the symbol if available
            symbol = getattr(greek_data, 'osi_symbol', None) or getattr(greek_data, 'symbol', 'Unknown')
            greeks = greek_data.greeks

            print(f"\n  📊 {symbol}")
            print(f"  {'-' * 66}")

            # Delta - measures rate of change of option price with respect to underlying
            if hasattr(greeks, 'delta') and greeks.delta is not None:
                print(f"    Delta:   {greeks.delta:>10.4f}    (Price sensitivity to underlying)")

            # Gamma - rate of change of delta
            if hasattr(greeks, 'gamma') and greeks.gamma is not None:
                print(f"    Gamma:   {greeks.gamma:>10.4f}    (Delta sensitivity to underlying)")

            # Theta - time decay
            if hasattr(greeks, 'theta') and greeks.theta is not None:
                print(f"    Theta:   {greeks.theta:>10.4f}    (Daily time decay)")

            # Vega - sensitivity to volatility
            if hasattr(greeks, 'vega') and greeks.vega is not None:
                print(f"    Vega:    {greeks.vega:>10.4f}    (Volatility sensitivity)")

            # Rho - sensitivity to interest rates
            if hasattr(greeks, 'rho') and greeks.rho is not None:
                print(f"    Rho:     {greeks.rho:>10.4f}    (Interest rate sensitivity)")

            # Implied volatility
            if hasattr(greeks, 'implied_volatility') and greeks.implied_volatility is not None:
                print(f"    IV:      {greeks.implied_volatility:>10.2%}    (Implied volatility)")

        print("\n" + "=" * 70)
        print(f"Total Options: {len(greeks_response.greeks)}")
        print("=" * 70)

        client.close()
    except Exception as e:
        print(f"Error fetching option greeks: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Get option greeks for one or more OSI option symbols",
        epilog="Examples:\n"
               "  python3 get_option_greeks.py AAPL260116C00270000\n"
               "  python3 get_option_greeks.py AAPL260116C00270000 AAPL260116P00270000\n\n"
               "OSI Symbol Format:\n"
               "  AAPL260116C00270000\n"
               "  ^^^^------^--------\n"
               "  |   |     |  Strike price ($270.00)\n"
               "  |   |     Call (C) or Put (P)\n"
               "  |   Expiration (Jan 16, 2026)\n"
               "  Underlying symbol",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "osi_symbols",
        nargs="+",
        help="OSI option symbol(s) (e.g., AAPL260116C00270000)"
    )
    parser.add_argument(
        "--account-id",
        required=False,
        help="Account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)"
    )

    args = parser.parse_args()

    get_option_greeks(osi_symbols=args.osi_symbols, account_id=args.account_id)
```

### scripts/get_orders.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_orders(account_id=None):
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(
                default_account_number=account_id
            )
        )

        portfolio = client.get_portfolio()

        print("=" * 70)
        print(f"ACTIVE ORDERS - Account: {portfolio.account_id}")
        print("=" * 70)

        if not portfolio.orders:
            print("\n  No active orders.")
            print("\n" + "=" * 70)
            client.close()
            return

        for order in portfolio.orders:
            inst = order.instrument
            print(f"\n  📋 Order ID: {order.order_id}")
            print(f"  {'-' * 66}")
            print(f"    Symbol: {inst.symbol} ({inst.type.value})")
            print(f"    Side: {order.side.value}")
            print(f"    Type: {order.type.value}")
            print(f"    Status: {order.status.value}")

            # Quantity or notional
            if order.quantity is not None:
                print(f"    Quantity: {order.quantity}")
            if order.notional_value is not None:
                print(f"    Notional Value: ${order.notional_value:,.2f}")

            # Filled info
            if order.filled_quantity is not None and order.filled_quantity > 0:
                print(f"    Filled: {order.filled_quantity}")
            if order.average_price is not None:
                print(f"    Average Price: ${order.average_price:,.2f}")

            # Prices
            if order.limit_price is not None:
                print(f"    Limit Price: ${order.limit_price:,.2f}")
            if order.stop_price is not None:
                print(f"    Stop Price: ${order.stop_price:,.2f}")

            # Expiration
            if order.expiration:
                exp = order.expiration
                print(f"    Time in Force: {exp.time_in_force.value}")
                if exp.expiration_time:
                    print(f"    Expires: {exp.expiration_time.strftime('%Y-%m-%d %H:%M:%S')}")

            # Options specific
            if order.open_close_indicator is not None:
                print(f"    Open/Close: {order.open_close_indicator.value}")

            # Timestamps
            if order.created_at:
                print(f"    Created: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            if order.closed_at:
                print(f"    Closed: {order.closed_at.strftime('%Y-%m-%d %H:%M:%S')}")

            # Reject reason if any
            if order.reject_reason:
                print(f"    ⚠️  Reject Reason: {order.reject_reason}")

            # Multi-leg orders
            if order.legs:
                print(f"    Legs:")
                for i, leg in enumerate(order.legs, 1):
                    print(f"      {i}. {leg.side.value} {leg.instrument.symbol}")

        print("\n" + "=" * 70)
        print(f"Total Active Orders: {len(portfolio.orders)}")
        print("=" * 70)

        client.close()
    except Exception as e:
        print(f"Error fetching orders: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Get active orders from your Public.com account")
    parser.add_argument(
        "--account-id",
        required=False,
        help="Account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)"
    )

    args = parser.parse_args()
    get_orders(args.account_id)
```

### scripts/get_portfolio.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import PublicApiClient, PublicApiClientConfiguration
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_portfolio(account_id=None):
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(
                default_account_number=account_id
            )
        )

        portfolio = client.get_portfolio()

        # Account Info
        print("=" * 60)
        print(f"PORTFOLIO - Account: {portfolio.account_id} ({portfolio.account_type.value})")
        print("=" * 60)

        # Buying Power
        print("\n📊 BUYING POWER")
        print("-" * 40)
        bp = portfolio.buying_power
        print(f"  Buying Power:         ${bp.buying_power:,.2f}")
        print(f"  Cash Only:            ${bp.cash_only_buying_power:,.2f}")
        print(f"  Options Buying Power: ${bp.options_buying_power:,.2f}")

        # Equity Breakdown
        print("\n💰 EQUITY BREAKDOWN")
        print("-" * 40)
        total_equity = sum(e.value for e in portfolio.equity)
        print(f"  Total Equity: ${total_equity:,.2f}")
        print()
        for eq in portfolio.equity:
            asset_type = eq.type.value.replace("_", " ").title()
            print(f"  {asset_type:20} ${eq.value:>12,.2f}  ({eq.percentage_of_portfolio:>6.2f}%)")

        # Group positions by type
        if portfolio.positions:
            equities = [p for p in portfolio.positions if p.instrument.type.value == "EQUITY"]
            options = [p for p in portfolio.positions if p.instrument.type.value == "OPTION"]
            crypto = [p for p in portfolio.positions if p.instrument.type.value == "CRYPTO"]

            def print_position(pos):
                inst = pos.instrument
                print(f"\n  {inst.name} ({inst.symbol})")
                print(f"    Quantity: {pos.quantity}")
                print(f"    Current Value: ${pos.current_value:,.2f} ({pos.percent_of_portfolio:.2f}% of portfolio)")
                print(f"    Last Price: ${pos.last_price.last_price:,.2f}")

                # Position daily gain
                if pos.position_daily_gain:
                    dg = pos.position_daily_gain
                    gain_sign = "+" if dg.gain_value >= 0 else ""
                    print(f"    Today's Gain: {gain_sign}${dg.gain_value:,.2f} ({gain_sign}{dg.gain_percentage:.2f}%)")

                # Cost basis and total gain
                if pos.cost_basis:
                    cb = pos.cost_basis
                    total_gain_sign = "+" if cb.gain_value >= 0 else ""
                    print(f"    Cost Basis: ${cb.total_cost:,.2f} (${cb.unit_cost:,.2f}/unit)")
                    print(f"    Total Gain: {total_gain_sign}${cb.gain_value:,.2f} ({total_gain_sign}{cb.gain_percentage:.2f}%)")

            if equities:
                print("\n📈 EQUITIES")
                print("-" * 60)
                for pos in equities:
                    print_position(pos)

            if options:
                print("\n📜 OPTIONS")
                print("-" * 60)
                for pos in options:
                    print_position(pos)

            if crypto:
                print("\n🪙 CRYPTO")
                print("-" * 60)
                for pos in crypto:
                    print_position(pos)

        print("\n" + "=" * 60)

        client.close()
    except Exception as e:
        print(f"Error fetching portfolio: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--account-id", required=False, help="Your Public.com account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)")
    args = parser.parse_args()
    get_portfolio(args.account_id)
```

### scripts/get_quotes.py

```python
import argparse
import os
import subprocess
import sys

from config import get_api_secret, get_account_id

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderInstrument,
        InstrumentType,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderInstrument,
        InstrumentType,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig


def get_quotes(symbols, account_id=None):
    """
    Get quotes for one or more instruments.

    Args:
        symbols: List of tuples (symbol, instrument_type)
        account_id: Account ID (optional, uses PUBLIC_COM_ACCOUNT_ID env var if not provided)
    """
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    instrument_type_map = {
        "EQUITY": InstrumentType.EQUITY,
        "OPTION": InstrumentType.OPTION,
        "CRYPTO": InstrumentType.CRYPTO,
    }

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(
                default_account_number=account_id
            )
        )

        # Build list of instruments
        instruments = []
        for symbol, inst_type in symbols:
            instruments.append(
                OrderInstrument(
                    symbol=symbol,
                    type=instrument_type_map[inst_type]
                )
            )

        quotes = client.get_quotes(instruments)

        print("=" * 60)
        print("QUOTES")
        print("=" * 60)

        for quote in quotes:
            inst = quote.instrument
            print(f"\n  {inst.symbol} ({inst.type.value})")
            print(f"    Last Price: ${quote.last:,.2f}")

            if hasattr(quote, 'bid') and quote.bid is not None:
                print(f"    Bid: ${quote.bid:,.2f}")
            if hasattr(quote, 'ask') and quote.ask is not None:
                print(f"    Ask: ${quote.ask:,.2f}")
            if hasattr(quote, 'bid_size') and quote.bid_size is not None:
                print(f"    Bid Size: {quote.bid_size}")
            if hasattr(quote, 'ask_size') and quote.ask_size is not None:
                print(f"    Ask Size: {quote.ask_size}")
            if hasattr(quote, 'volume') and quote.volume is not None:
                print(f"    Volume: {quote.volume:,}")
            if hasattr(quote, 'open') and quote.open is not None:
                print(f"    Open: ${quote.open:,.2f}")
            if hasattr(quote, 'high') and quote.high is not None:
                print(f"    High: ${quote.high:,.2f}")
            if hasattr(quote, 'low') and quote.low is not None:
                print(f"    Low: ${quote.low:,.2f}")
            if hasattr(quote, 'close') and quote.close is not None:
                print(f"    Previous Close: ${quote.close:,.2f}")

        print("\n" + "=" * 60)

        client.close()
    except Exception as e:
        print(f"Error fetching quotes: {e}")
        sys.exit(1)


def parse_symbol_arg(arg):
    """
    Parse a symbol argument in format SYMBOL:TYPE (e.g., AAPL:EQUITY, BTC:CRYPTO)
    If no type specified, defaults to EQUITY.
    """
    if ":" in arg:
        parts = arg.split(":", 1)
        symbol = parts[0].upper()
        inst_type = parts[1].upper()
    else:
        symbol = arg.upper()
        inst_type = "EQUITY"

    if inst_type not in ["EQUITY", "OPTION", "CRYPTO"]:
        print(f"Error: Invalid instrument type '{inst_type}'. Must be EQUITY, OPTION, or CRYPTO.")
        sys.exit(1)

    return (symbol, inst_type)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Get quotes for one or more instruments",
        epilog="Examples:\n"
               "  python3 get_quotes.py AAPL\n"
               "  python3 get_quotes.py AAPL GOOGL MSFT\n"
               "  python3 get_quotes.py AAPL:EQUITY BTC:CRYPTO\n"
               "  python3 get_quotes.py AAPL260320C00280000:OPTION",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "symbols",
        nargs="+",
        help="Symbol(s) to quote in format SYMBOL or SYMBOL:TYPE (TYPE defaults to EQUITY)"
    )
    parser.add_argument(
        "--account-id",
        required=False,
        help="Account ID (uses PUBLIC_COM_ACCOUNT_ID env var if not provided)"
    )

    args = parser.parse_args()

    # Parse all symbol arguments
    parsed_symbols = [parse_symbol_arg(s) for s in args.symbols]

    get_quotes(parsed_symbols, account_id=args.account_id)
```

### scripts/place_order.py

```python
import argparse
import os
import subprocess
import sys
import uuid
from decimal import Decimal

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderRequest,
        OrderInstrument,
        InstrumentType,
        OrderSide,
        OrderType,
        OrderExpirationRequest,
        TimeInForce,
        EquityMarketSession,
        OpenCloseIndicator,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        OrderRequest,
        OrderInstrument,
        InstrumentType,
        OrderSide,
        OrderType,
        OrderExpirationRequest,
        TimeInForce,
        EquityMarketSession,
        OpenCloseIndicator,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig

from config import get_api_secret, get_account_id


def place_order(
    symbol,
    instrument_type,
    side,
    order_type,
    quantity=None,
    amount=None,
    limit_price=None,
    stop_price=None,
    session=None,
    open_close=None,
    time_in_force=None,
    account_id=None,
):
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    # Validate quantity/amount
    if quantity is None and amount is None:
        print("Error: Either --quantity or --amount must be provided.")
        sys.exit(1)

    # Validate limit price for LIMIT/STOP_LIMIT orders
    if order_type in ["LIMIT", "STOP_LIMIT"] and limit_price is None:
        print(f"Error: --limit-price is required for {order_type} orders.")
        sys.exit(1)

    # Validate stop price for STOP/STOP_LIMIT orders
    if order_type in ["STOP", "STOP_LIMIT"] and stop_price is None:
        print(f"Error: --stop-price is required for {order_type} orders.")
        sys.exit(1)

    # Map string values to enums
    instrument_type_map = {
        "EQUITY": InstrumentType.EQUITY,
        "OPTION": InstrumentType.OPTION,
        "CRYPTO": InstrumentType.CRYPTO,
    }
    side_map = {
        "BUY": OrderSide.BUY,
        "SELL": OrderSide.SELL,
    }
    order_type_map = {
        "LIMIT": OrderType.LIMIT,
        "MARKET": OrderType.MARKET,
        "STOP": OrderType.STOP,
        "STOP_LIMIT": OrderType.STOP_LIMIT,
    }
    session_map = {
        "CORE": EquityMarketSession.CORE,
        "EXTENDED": EquityMarketSession.EXTENDED,
    }
    open_close_map = {
        "OPEN": OpenCloseIndicator.OPEN,
        "CLOSE": OpenCloseIndicator.CLOSE,
    }
    time_in_force_map = {
        "DAY": TimeInForce.DAY,
    }

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id),
        )

        # Build order request
        order_kwargs = {
            "order_id": str(uuid.uuid4()),
            "instrument": OrderInstrument(
                symbol=symbol,
                type=instrument_type_map[instrument_type],
            ),
            "order_side": side_map[side],
            "order_type": order_type_map[order_type],
            "expiration": OrderExpirationRequest(time_in_force=time_in_force_map.get(time_in_force, TimeInForce.DAY)),
        }

        # Add quantity or amount
        if quantity is not None:
            order_kwargs["quantity"] = quantity
        if amount is not None:
            order_kwargs["amount"] = Decimal(str(amount))

        # Add limit price if applicable
        if limit_price is not None:
            order_kwargs["limit_price"] = Decimal(str(limit_price))

        # Add stop price if applicable
        if stop_price is not None:
            order_kwargs["stop_price"] = Decimal(str(stop_price))

        # Add session for equity orders
        if session and instrument_type == "EQUITY":
            order_kwargs["equity_market_session"] = session_map[session]

        # Add open/close indicator for options
        if open_close and instrument_type == "OPTION":
            order_kwargs["open_close_indicator"] = open_close_map[open_close]

        order_request = OrderRequest(**order_kwargs)
        order_response = client.place_order(order_request)

        print("Order Placed Successfully!")
        print("-" * 40)
        print(f"Order ID: {order_response.order_id}")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Time In Force: {time_in_force or 'DAY'}")
        if quantity is not None:
            print(f"Quantity: {quantity} shares")
        if amount is not None:
            print(f"Amount: ${amount}")
        if limit_price is not None:
            print(f"Limit Price: ${limit_price}")
        if stop_price is not None:
            print(f"Stop Price: ${stop_price}")
        print("-" * 40)

        client.close()
    except Exception as e:
        print(f"Error placing order: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place an order on Public.com")
    parser.add_argument("--symbol", required=True, help="Stock/crypto/option symbol")
    parser.add_argument(
        "--type",
        required=True,
        choices=["EQUITY", "OPTION", "CRYPTO"],
        help="Instrument type",
    )
    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side",
    )
    parser.add_argument(
        "--order-type",
        required=True,
        choices=["LIMIT", "MARKET", "STOP", "STOP_LIMIT"],
        help="Order type",
    )
    parser.add_argument("--quantity", type=float, help="Number of shares")
    parser.add_argument("--amount", type=float, help="Notional dollar amount")
    parser.add_argument("--limit-price", type=float, help="Limit price (required for LIMIT/STOP_LIMIT)")
    parser.add_argument("--stop-price", type=float, help="Stop price (required for STOP/STOP_LIMIT)")
    parser.add_argument(
        "--session",
        choices=["CORE", "EXTENDED"],
        default="CORE",
        help="Market session (CORE or EXTENDED)",
    )
    parser.add_argument(
        "--open-close",
        choices=["OPEN", "CLOSE"],
        help="Open/Close indicator for options",
    )
    parser.add_argument(
        "--time-in-force",
        choices=["DAY", "GTC"],
        default="DAY",
        help="Time in force: DAY (default) or GTC (Good Till Cancelled)",
    )
    parser.add_argument("--account-id", help="Account ID (uses PUBLIC_COM_ACCOUNT_ID if not provided)")

    args = parser.parse_args()

    place_order(
        symbol=args.symbol,
        instrument_type=args.type,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        amount=args.amount,
        limit_price=args.limit_price,
        stop_price=args.stop_price,
        session=args.session,
        open_close=args.open_close,
        time_in_force=args.time_in_force,
        account_id=args.account_id,
    )
```

### scripts/preflight.py

```python
import argparse
import os
import subprocess
import sys
from decimal import Decimal

try:
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        PreflightRequest,
        OrderInstrument,
        InstrumentType,
        OrderSide,
        OrderType,
        OrderExpirationRequest,
        TimeInForce,
        EquityMarketSession,
        OpenCloseIndicator,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig
except ImportError:
    print("Installing required dependency: publicdotcom-py...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "publicdotcom-py==0.1.8"])
    from public_api_sdk import (
        PublicApiClient,
        PublicApiClientConfiguration,
        PreflightRequest,
        OrderInstrument,
        InstrumentType,
        OrderSide,
        OrderType,
        OrderExpirationRequest,
        TimeInForce,
        EquityMarketSession,
        OpenCloseIndicator,
    )
    from public_api_sdk.auth_config import ApiKeyAuthConfig

from config import get_api_secret, get_account_id


def perform_preflight(
    symbol,
    instrument_type,
    side,
    order_type,
    quantity=None,
    amount=None,
    limit_price=None,
    stop_price=None,
    session=None,
    open_close=None,
    time_in_force=None,
    account_id=None,
):
    """
    Perform a preflight calculation to estimate the cost and account impact of an order.

    Args:
        symbol: The ticker symbol (e.g., AAPL, BTC, NVDA260213P00177500)
        instrument_type: EQUITY, OPTION, or CRYPTO
        side: BUY or SELL
        order_type: LIMIT, MARKET, STOP, or STOP_LIMIT
        quantity: Number of shares/contracts
        amount: Notional dollar amount (alternative to quantity)
        limit_price: Limit price for LIMIT/STOP_LIMIT orders
        stop_price: Stop price for STOP/STOP_LIMIT orders
        session: CORE or EXTENDED (for equity orders)
        open_close: OPEN or CLOSE (for option orders)
        time_in_force: DAY or GTC
        account_id: Account ID (optional if PUBLIC_COM_ACCOUNT_ID is set)
    """
    secret = get_api_secret()
    account_id = account_id or get_account_id()

    if not secret:
        print("Error: PUBLIC_COM_SECRET is not set.")
        sys.exit(1)

    if not account_id:
        print("Error: No account ID provided. Either pass --account-id or set PUBLIC_COM_ACCOUNT_ID.")
        sys.exit(1)

    # Validate quantity/amount
    if quantity is None and amount is None:
        print("Error: Either --quantity or --amount must be provided.")
        sys.exit(1)

    # Validate limit price for LIMIT/STOP_LIMIT orders
    if order_type in ["LIMIT", "STOP_LIMIT"] and limit_price is None:
        print(f"Error: --limit-price is required for {order_type} orders.")
        sys.exit(1)

    # Validate stop price for STOP/STOP_LIMIT orders
    if order_type in ["STOP", "STOP_LIMIT"] and stop_price is None:
        print(f"Error: --stop-price is required for {order_type} orders.")
        sys.exit(1)

    # Map string values to enums
    instrument_type_map = {
        "EQUITY": InstrumentType.EQUITY,
        "OPTION": InstrumentType.OPTION,
        "CRYPTO": InstrumentType.CRYPTO,
    }
    side_map = {
        "BUY": OrderSide.BUY,
        "SELL": OrderSide.SELL,
    }
    order_type_map = {
        "LIMIT": OrderType.LIMIT,
        "MARKET": OrderType.MARKET,
        "STOP": OrderType.STOP,
        "STOP_LIMIT": OrderType.STOP_LIMIT,
    }
    session_map = {
        "CORE": EquityMarketSession.CORE,
        "EXTENDED": EquityMarketSession.EXTENDED,
    }
    open_close_map = {
        "OPEN": OpenCloseIndicator.OPEN,
        "CLOSE": OpenCloseIndicator.CLOSE,
    }
    time_in_force_map = {
        "DAY": TimeInForce.DAY,
    }

    try:
        client = PublicApiClient(
            ApiKeyAuthConfig(api_secret_key=secret),
            config=PublicApiClientConfiguration(default_account_number=account_id),
        )

        # Build preflight request
        preflight_kwargs = {
            "instrument": OrderInstrument(
                symbol=symbol,
                type=instrument_type_map[instrument_type],
            ),
            "order_side": side_map[side],
            "order_type": order_type_map[order_type],
            "expiration": OrderExpirationRequest(time_in_force=time_in_force_map.get(time_in_force, TimeInForce.DAY)),
        }

        # Add quantity or amount
        if quantity is not None:
            preflight_kwargs["quantity"] = Decimal(str(quantity))
        if amount is not None:
            preflight_kwargs["amount"] = Decimal(str(amount))

        # Add limit price if applicable
        if limit_price is not None:
            preflight_kwargs["limit_price"] = Decimal(str(limit_price))

        # Add stop price if applicable
        if stop_price is not None:
            preflight_kwargs["stop_price"] = Decimal(str(stop_price))

        # Add session for equity orders
        if session and instrument_type == "EQUITY":
            preflight_kwargs["equity_market_session"] = session_map[session]

        # Add open/close indicator for options
        if open_close and instrument_type == "OPTION":
            preflight_kwargs["open_close_indicator"] = open_close_map[open_close]

        preflight_request = PreflightRequest(**preflight_kwargs)
        preflight_response = client.perform_preflight_calculation(preflight_request)

        print("=" * 70)
        print("PREFLIGHT CALCULATION RESULT")
        print("=" * 70)

        # Order details
        print("\n  ORDER DETAILS:")
        print(f"    Symbol: {symbol}")
        print(f"    Type: {instrument_type}")
        print(f"    Side: {side}")
        print(f"    Order Type: {order_type}")
        print(f"    Time In Force: {time_in_force or 'DAY'}")
        if quantity is not None:
            print(f"    Quantity: {quantity}")
        if amount is not None:
            print(f"    Amount: ${amount}")
        if limit_price is not None:
            print(f"    Limit Price: ${limit_price}")
        if stop_price is not None:
            print(f"    Stop Price: ${stop_price}")
        if session and instrument_type == "EQUITY":
            print(f"    Session: {session}")
        if open_close and instrument_type == "OPTION":
            print(f"    Open/Close: {open_close}")

        # Preflight response details
        print("\n  ESTIMATED IMPACT:")
        if hasattr(preflight_response, 'estimated_total_cost') and preflight_response.estimated_total_cost is not None:
            print(f"    Estimated Total Cost: ${preflight_response.estimated_total_cost}")
        if hasattr(preflight_response, 'estimated_price') and preflight_response.estimated_price is not None:
            print(f"    Estimated Price: ${preflight_response.estimated_price}")
        if hasattr(preflight_response, 'estimated_quantity') and preflight_response.estimated_quantity is not None:
            print(f"    Estimated Quantity: {preflight_response.estimated_quantity}")
        if hasattr(preflight_response, 'buying_power_impact') and preflight_response.buying_power_impact is not None:
            print(f"    Buying Power Impact: ${preflight_response.buying_power_impact}")
        if hasattr(preflight_response, 'fees') and preflight_response.fees is not None:
            print(f"    Estimated Fees: ${preflight_response.fees}")

        # Print full response for debugging/visibility
        print("\n  FULL RESPONSE:")
        print(f"    {preflight_response}")

        print("\n" + "=" * 70)

        client.close()
    except Exception as e:
        print(f"Error performing preflight calculation: {e}")
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Perform a preflight calculation to estimate order cost and account impact",
        epilog="Examples:\n"
               "  Equity limit buy:\n"
               "    python3 preflight.py --symbol AAPL --type EQUITY --side BUY --order-type LIMIT --quantity 10 --limit-price 227.50\n\n"
               "  Equity market sell:\n"
               "    python3 preflight.py --symbol AAPL --type EQUITY --side SELL --order-type MARKET --quantity 10\n\n"
               "  Crypto buy by amount:\n"
               "    python3 preflight.py --symbol BTC --type CRYPTO --side BUY --order-type MARKET --amount 100\n\n"
               "  Option contract buy:\n"
               "    python3 preflight.py --symbol NVDA260213P00177500 --type OPTION --side BUY --order-type LIMIT --quantity 1 --limit-price 4.00 --open-close OPEN",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--symbol", required=True, help="Stock/crypto/option symbol")
    parser.add_argument(
        "--type",
        required=True,
        choices=["EQUITY", "OPTION", "CRYPTO"],
        help="Instrument type",
    )
    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side",
    )
    parser.add_argument(
        "--order-type",
        required=True,
        choices=["LIMIT", "MARKET", "STOP", "STOP_LIMIT"],
        help="Order type",
    )
    parser.add_argument("--quantity", type=float, help="Number of shares/contracts")
    parser.add_argument("--amount", type=float, help="Notional dollar amount")
    parser.add_argument("--limit-price", type=float, help="Limit price (required for LIMIT/STOP_LIMIT)")
    parser.add_argument("--stop-price", type=float, help="Stop price (required for STOP/STOP_LIMIT)")
    parser.add_argument(
        "--session",
        choices=["CORE", "EXTENDED"],
        default="CORE",
        help="Market session for equity orders (CORE or EXTENDED)",
    )
    parser.add_argument(
        "--open-close",
        choices=["OPEN", "CLOSE"],
        help="Open/Close indicator for options (OPEN to open a new position, CLOSE to close existing)",
    )
    parser.add_argument(
        "--time-in-force",
        choices=["DAY", "GTC"],
        default="DAY",
        help="Time in force: DAY (default) or GTC (Good Till Cancelled)",
    )
    parser.add_argument("--account-id", help="Account ID (uses PUBLIC_COM_ACCOUNT_ID if not provided)")

    args = parser.parse_args()

    perform_preflight(
        symbol=args.symbol,
        instrument_type=args.type,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        amount=args.amount,
        limit_price=args.limit_price,
        stop_price=args.stop_price,
        session=args.session,
        open_close=args.open_close,
        time_in_force=args.time_in_force,
        account_id=args.account_id,
    )
```

