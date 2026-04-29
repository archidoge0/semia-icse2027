---
name: massive-api
description: Access Massive(Polygon) stock, crypto, forex, options, indices, futures, market data, and news APIs via CLI.
metadata:
  openclaw:
    requires:
      bins: ["npx"]
      env: ["MASSIVE_API_KEY"]
    primaryEnv: "MASSIVE_API_KEY"
---

# Massive(Polygon) Market Data Skill

A CLI tool and JS client wrapper for the [Massive(Polygon)](https://massive.com) financial data APIs. Covers stocks, crypto, forex, options, indices, futures, market status, news, and reference data.

## CLI Usage

```bash
npx --yes massive <command> [options]
```

All commands output JSON to stdout. Use `--help` for a list of commands or `<command> --help` for command-specific options.

### Stocks

See [Stocks Commands Reference](references/stocks_commands.md) for full details on all stock commands and parameters.

### Crypto

See [Crypto Commands Reference](references/crypto_commands.md) for full details on all crypto commands and parameters.

### Forex

See [Forex Commands Reference](references/forex_commands.md) for full details on all forex commands and parameters.

### Options

See [Options Commands Reference](references/options_commands.md) for full details on all options commands and parameters.

### Indices

See [Indices Commands Reference](references/indices_commands.md) for full details on all indices commands and parameters.

### Reference Data

See [Reference Data Commands Reference](references/reference_commands.md) for full details on all reference data commands and parameters.

### Market

See [Market Commands Reference](references/market_commands.md) for full details on all market commands and parameters.

### News

See [News Commands Reference](references/news_commands.md) for full details on all news commands and parameters.

## [Additional Markdown]

### references/crypto_commands.md

# Crypto Commands Reference

This document provides details on the parameters and enums used in the Polygon/Massive Crypto CLI commands.

## Enums

### Timespans
Used in `crypto-aggs`, `crypto-sma`, `crypto-ema`, `crypto-rsi`, `crypto-macd`:
- **GetCryptoAggregatesTimespanEnum**: `second`, `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`
- **GetCryptoSMATimespanEnum**: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`
- **GetCryptoEMATimespanEnum**: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`
- **GetCryptoRSITimespanEnum**: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`
- **GetCryptoMACDTimespanEnum**: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`

### Series Type
Used in technical indicators (`crypto-sma`, `crypto-ema`, `crypto-rsi`, `crypto-macd`) to specify which price to use:
- `open`, `high`, `low`, `close`

### Order / Sort
- **Sort**: `asc` (ascending), `desc` (descending)
- **Order**: `asc`, `desc`
- **Crypto Trades Sort**: `timestamp`

### Snapshot Direction
- `gainers`, `losers`

## Commands and Parameters

### `crypto-aggs`
- `ticker` (string, required): Crypto ticker (e.g., X:BTCUSD)
- `multiplier` (number): Timespan multiplier (default 1)
- `timespan` (enum): See Timespans above (default 'day')
- `from` (string, required): Start date (YYYY-MM-DD)
- `to` (string, required): End date (YYYY-MM-DD)
- `adjusted` (boolean): Adjust for splits (default true)
- `sort` (enum): Sort order (default 'asc')
- `limit` (number): Max results (default 120)

**Example**:
```bash
npx --yes massive crypto-aggs --ticker X:BTCUSD --from 2023-01-01 --to 2023-01-31 --timespan day
```

### `crypto-trades`
- `ticker` (string, required): Crypto ticker
- `timestamp` (string): Specific timestamp
- `timestamp-gte`, `timestamp-gt`, `timestamp-lte`, `timestamp-lt`: Timestamp range filters
- `order` (enum): Order of results
- `limit` (number): Max results
- `sort` (enum): Sort field

**Example**:
```bash
npx --yes massive crypto-trades --ticker X:BTCUSD --limit 5
```

### `crypto-snapshot`
- `ticker` (string, required): Crypto ticker

**Example**:
```bash
npx --yes massive crypto-snapshot --ticker X:BTCUSD
```

### `crypto-snapshot-direction`
- `direction` (enum, required): `gainers` or `losers`

**Example**:
```bash
npx --yes massive crypto-snapshot-direction --direction gainers
```

### `crypto-snapshot-tickers`
- `tickers` (comma-separated strings): List of tickers

**Example**:
```bash
npx --yes massive crypto-snapshot-tickers --tickers X:BTCUSD,X:ETHUSD
```

### `crypto-open-close`
- `from` (string, required): From symbol (e.g., BTC)
- `to` (string, required): To symbol (e.g., USD)
- `date` (string, required): Date (YYYY-MM-DD)
- `adjusted` (boolean): Adjust for splits

**Example**:
```bash
npx --yes massive crypto-open-close --from BTC --to USD --date 2023-01-01
```

### `crypto-previous`
- `ticker` (string, required): Crypto ticker
- `adjusted` (boolean): Adjust for splits

**Example**:
```bash
npx --yes massive crypto-previous --ticker X:BTCUSD
```

### `crypto-grouped`
- `date` (string, required): Date (YYYY-MM-DD)
- `adjusted` (boolean): Adjust for splits

**Example**:
```bash
npx --yes massive crypto-grouped --date 2023-01-01
```

### Technical Indicators (`crypto-sma`, `crypto-ema`, `crypto-rsi`, `crypto-macd`)
Common parameters:
- `ticker` (string, required)
- `timespan` (enum)
- `window` (number)
- `series-type` (enum)
- `expand-underlying` (boolean)
- `order` (enum)
- `limit` (number)
- Timestamp filters: `timestamp`, `timestamp-gte`, `timestamp-gt`, `timestamp-lte`, `timestamp-lt`

Specific to `crypto-macd`:
- `short-window` (number)
- `long-window` (number)
- `signal-window` (number)

**Example**:
```bash
# SMA
npx --yes massive crypto-sma --ticker X:BTCUSD --timespan day --window 50

# MACD
npx --yes massive crypto-macd --ticker X:BTCUSD --timespan day --short-window 12 --long-window 26 --signal-window 9
```

### `last-crypto-trade`
- `from` (string, required)
- `to` (string, required)

**Example**:
```bash
npx --yes massive last-crypto-trade --from BTC --to USD
```

### references/forex_commands.md

# Forex Commands Reference

This document provides a reference for the forex-related commands available in the Polygon CLI.

## Commands

### forex-aggs
Get aggregate bars (OHLCV) for a forex pair over a given date range.

**Usage:**
```bash
npx --yes massive forex-aggs --ticker <ticker> --from <YYYY-MM-DD> --to <YYYY-MM-DD> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol (e.g., C:EURUSD).
- `--from` (required): Start date (YYYY-MM-DD).
- `--to` (required): End date (YYYY-MM-DD).
- `--multiplier` (number): Timespan multiplier (default: 1).
- `--timespan` (string): Timespan unit (default: 'day'). Values: `second`, `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--sort` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 120).

**Example:**
```bash
npx --yes massive forex-aggs --ticker C:EURUSD --from 2025-01-01 --to 2025-01-31 --timespan day --limit 10
```

### forex-quotes
Get quotes for a forex pair.

**Usage:**
```bash
npx --yes massive forex-quotes --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--limit` (number): Max results (default: 10).
- `--sort` (string): Sort field (default: 'timestamp'). Values: `timestamp`.
- `--order` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.

**Example:**
```bash
npx --yes massive forex-quotes --ticker C:EURUSD --limit 5
```

### forex-snapshot
Get the most recent snapshot for a forex pair.

**Usage:**
```bash
npx --yes massive forex-snapshot --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.

**Example:**
```bash
npx --yes massive forex-snapshot --ticker C:EURUSD
```

### forex-previous
Get the previous day's open, high, low, and close (OHLC) for a forex pair.

**Usage:**
```bash
npx --yes massive forex-previous --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).

**Example:**
```bash
npx --yes massive forex-previous --ticker C:EURUSD
```

### forex-grouped
Get the daily open, high, low, and close (OHLC) for the entire forex market.

**Usage:**
```bash
npx --yes massive forex-grouped --date <YYYY-MM-DD> [options]
```

**Parameters:**
- `--date` (required): Date of the requested aggregates (YYYY-MM-DD).
- `--adjusted` (boolean): Whether to adjust for splits (default: true).

**Example:**
```bash
npx --yes massive forex-grouped --date 2025-01-15
```

### forex-sma
Get Simple Moving Average (SMA) for a forex pair.

**Usage:**
```bash
npx --yes massive forex-sma --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive forex-sma --ticker C:EURUSD --window 50
```

### forex-ema
Get Exponential Moving Average (EMA) for a forex pair.

**Usage:**
```bash
npx --yes massive forex-ema --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive forex-ema --ticker C:EURUSD --window 50
```

### forex-rsi
Get Relative Strength Index (RSI) for a forex pair.

**Usage:**
```bash
npx --yes massive forex-rsi --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 14).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive forex-rsi --ticker C:EURUSD --window 14
```

### forex-macd
Get Moving Average Convergence/Divergence (MACD) for a forex pair.

**Usage:**
```bash
npx --yes massive forex-macd --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Forex ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--short-window` (number): Short window size.
- `--long-window` (number): Long window size.
- `--signal-window` (number): Signal window size.
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive forex-macd --ticker C:EURUSD
```

### currency-conversion
Get currency conversion.

**Usage:**
```bash
npx --yes massive currency-conversion --from <currency> --to <currency> [options]
```

**Parameters:**
- `--from` (required): From currency (e.g., USD).
- `--to` (required): To currency (e.g., EUR).
- `--amount` (number): Amount to convert.
- `--precision` (number): Decimal precision.

**Example:**
```bash
npx --yes massive currency-conversion --from USD --to EUR --amount 100
```

### last-forex-quote
Get the last quote for a forex pair.

**Usage:**
```bash
npx --yes massive last-forex-quote --from <currency> --to <currency>
```

**Parameters:**
- `--from` (required): From currency (e.g., EUR).
- `--to` (required): To currency (e.g., USD).

**Example:**
```bash
npx --yes massive last-forex-quote --from EUR --to USD
```

### references/indices_commands.md

# Indices Commands Reference

This document provides a reference for the indices-related commands available in the Polygon CLI.

## Commands

### indices-aggs
Get aggregate bars (OHLCV) for an index over a given date range.

**Usage:**
```bash
npx --yes massive indices-aggs --ticker <ticker> --from <YYYY-MM-DD> --to <YYYY-MM-DD> [options]
```

**Parameters:**
- `--ticker` (required): Index ticker symbol (e.g., I:SPX).
- `--from` (required): Start date (YYYY-MM-DD).
- `--to` (required): End date (YYYY-MM-DD).
- `--multiplier` (number): Timespan multiplier (default: 1).
- `--timespan` (string): Timespan unit (default: 'day'). Values: `second`, `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--sort` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 120).

**Example:**
```bash
npx --yes massive indices-aggs --ticker I:SPX --from 2025-01-01 --to 2025-01-31 --timespan day --limit 10
```

### indices-open-close
Get the daily open, close, and after-hours prices for an index on a specific date.

**Usage:**
```bash
npx --yes massive indices-open-close --ticker <ticker> --date <YYYY-MM-DD>
```

**Parameters:**
- `--ticker` (required): Index ticker symbol.
- `--date` (required): Date of the requested open/close (YYYY-MM-DD).

**Example:**
```bash
npx --yes massive indices-open-close --ticker I:SPX --date 2025-01-15
```

### indices-snapshot
Get the most recent snapshot for an index.

**Usage:**
```bash
npx --yes massive indices-snapshot [--ticker <ticker>]
```

**Parameters:**
- `--ticker`: Index ticker symbol (e.g., I:SPX).

**Example:**
```bash
npx --yes massive indices-snapshot --ticker I:SPX
```

### indices-previous
Get the previous day's open, high, low, and close (OHLC) for an index.

**Usage:**
```bash
npx --yes massive indices-previous --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): Index ticker symbol.

**Example:**
```bash
npx --yes massive indices-previous --ticker I:SPX
```

### indices-sma
Get Simple Moving Average (SMA) for an index.

**Usage:**
```bash
npx --yes massive indices-sma --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Index ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive indices-sma --ticker I:SPX --window 50
```

### indices-ema
Get Exponential Moving Average (EMA) for an index.

**Usage:**
```bash
npx --yes massive indices-ema --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Index ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive indices-ema --ticker I:SPX --window 50
```

### indices-rsi
Get Relative Strength Index (RSI) for an index.

**Usage:**
```bash
npx --yes massive indices-rsi --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Index ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 14).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive indices-rsi --ticker I:SPX --window 14
```

### indices-macd
Get Moving Average Convergence/Divergence (MACD) for an index.

**Usage:**
```bash
npx --yes massive indices-macd --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Index ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--short-window` (number): Short window size.
- `--long-window` (number): Long window size.
- `--signal-window` (number): Signal window size.
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive indices-macd --ticker I:SPX
```

### references/market_commands.md

# Market Data Commands Reference

This document provides a reference for the market data commands available in the Polygon CLI.

## Commands

### market-status
Get the prompt status of the market.

**Usage:**
```bash
npx --yes massive market-status
```

**Parameters:**
None.

**Example:**
```bash
npx --yes massive market-status
```

### market-holidays
Get upcoming market holidays.

**Usage:**
```bash
npx --yes massive market-holidays
```

**Parameters:**
None.

**Example:**
```bash
npx --yes massive market-holidays
```

### references/news_commands.md

# News Commands Reference

This document provides a reference for the news commands available in the Polygon CLI.

## Commands

### news
Get the most recent news articles relating to a stock ticker symbol, including a summary of the article and a link to the original source.

**Usage:**
```bash
npx --yes massive news [options]
```

**Parameters:**
- `--ticker` (string): Filter by ticker.
- `--published-utc` (string): Filter by publication date.
- `--ticker-gte` (string): Range by ticker.
- `--ticker-gt` (string): Range by ticker.
- `--ticker-lte` (string): Range by ticker.
- `--ticker-lt` (string): Range by ticker.
- `--published-utc-gte` (string): Range by publication date.
- `--published-utc-gt` (string): Range by publication date.
- `--published-utc-lte` (string): Range by publication date.
- `--published-utc-lt` (string): Range by publication date.
- `--sort` (string): Sort field.
- `--order` (string): Sort order.
- `--limit` (number): Max results.

**Example:**
```bash
npx --yes massive news --ticker AAPL --limit 5
```

### references/options_commands.md

# Options Commands Reference

This document provides a reference for the options-related commands available in the Polygon CLI.

## Commands

### options-aggs
Get aggregate bars (OHLCV) for an options contract over a given date range.

**Usage:**
```bash
npx --yes massive options-aggs --ticker <ticker> --from <YYYY-MM-DD> --to <YYYY-MM-DD> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol (e.g., O:AAPL230616C00150000).
- `--from` (required): Start date (YYYY-MM-DD).
- `--to` (required): End date (YYYY-MM-DD).
- `--multiplier` (number): Timespan multiplier (default: 1).
- `--timespan` (string): Timespan unit (default: 'day'). Values: `second`, `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--sort` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 120).

**Example:**
```bash
npx --yes massive options-aggs --ticker O:AAPL230616C00150000 --from 2025-01-01 --to 2025-01-31 --timespan day --limit 10
```

### options-trades
Get trades for an options contract.

**Usage:**
```bash
npx --yes massive options-trades --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--limit` (number): Max results (default: 10).
- `--sort` (string): Sort field (default: 'timestamp'). Values: `timestamp`.
- `--order` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.

**Example:**
```bash
npx --yes massive options-trades --ticker O:AAPL230616C00150000 --limit 5
```

### options-quotes
Get quotes for an options contract.

**Usage:**
```bash
npx --yes massive options-quotes --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--limit` (number): Max results (default: 10).
- `--sort` (string): Sort field (default: 'timestamp'). Values: `timestamp`.
- `--order` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.

**Example:**
```bash
npx --yes massive options-quotes --ticker O:AAPL230616C00150000 --limit 5
```

### options-open-close
Get the daily open, close, and after-hours prices for an options contract on a specific date.

**Usage:**
```bash
npx --yes massive options-open-close --ticker <ticker> --date <YYYY-MM-DD> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--date` (required): Date of the requested open/close (YYYY-MM-DD).
- `--adjusted` (boolean): Whether to adjust for splits (default: true).

**Example:**
```bash
npx --yes massive options-open-close --ticker O:AAPL230616C00150000 --date 2025-01-15
```

### options-chain
Get a snapshot of options chain for an underlying asset.

**Usage:**
```bash
npx --yes massive options-chain --underlying <ticker> [options]
```

**Parameters:**
- `--underlying` (required): Underlying ticker symbol (e.g., AAPL).
- `--strike` (number): Strike price.
- `--expiration` (string): Expiration date (YYYY-MM-DD).
- `--type` (string): Contract type. Values: `call`, `put`.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).
- `--sort` (string): Sort field.

**Example:**
```bash
npx --yes massive options-chain --underlying AAPL --type call
```

### options-contract
Get details for a specific options contract.

**Usage:**
```bash
npx --yes massive options-contract --underlying <ticker> --contract <contract_id>
```

**Parameters:**
- `--underlying` (required): Underlying ticker symbol.
- `--contract` (required): Options contract identifier (e.g., O:AAPL230616C00150000).

**Example:**
```bash
npx --yes massive options-contract --underlying AAPL --contract O:AAPL230616C00150000
```

### options-previous
Get the previous day's open, high, low, and close (OHLC) for an options contract.

**Usage:**
```bash
npx --yes massive options-previous --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).

**Example:**
```bash
npx --yes massive options-previous --ticker O:AAPL230616C00150000
```

### options-sma
Get Simple Moving Average (SMA) for an options contract.

**Usage:**
```bash
npx --yes massive options-sma --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive options-sma --ticker O:AAPL230616C00150000 --window 50
```

### options-ema
Get Exponential Moving Average (EMA) for an options contract.

**Usage:**
```bash
npx --yes massive options-ema --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive options-ema --ticker O:AAPL230616C00150000 --window 50
```

### options-rsi
Get Relative Strength Index (RSI) for an options contract.

**Usage:**
```bash
npx --yes massive options-rsi --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 14).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive options-rsi --ticker O:AAPL230616C00150000 --window 14
```

### options-macd
Get Moving Average Convergence/Divergence (MACD) for an options contract.

**Usage:**
```bash
npx --yes massive options-macd --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--short-window` (number): Short window size.
- `--long-window` (number): Long window size.
- `--signal-window` (number): Signal window size.
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive options-macd --ticker O:AAPL230616C00150000
```

### last-options-trade
Get the most recent trade for an options contract.

**Usage:**
```bash
npx --yes massive last-options-trade --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): Options ticker symbol.

**Example:**
```bash
npx --yes massive last-options-trade --ticker O:AAPL230616C00150000
```

### references/reference_commands.md

# Reference Data Commands Reference

This document provides a reference for the reference data commands available in the Polygon CLI.

## Commands

### tickers
Query all ticker symbols which are supported by Polygon.io.

**Usage:**
```bash
npx --yes massive tickers [options]
```

**Parameters:**
- `--ticker` (string): Specify a ticker symbol.
- `--type` (string): Specify the type of the tickers (e.g., CS, ETF).
- `--market` (string): Filter by market type (stocks, crypto, fx, otc, indices).
- `--exchange` (string): Specify the primary exchange MIC.
- `--cusip` (string): Search by CUSIP.
- `--cik` (string): Search by CIK.
- `--date` (string): Specify a date for the ticker search (YYYY-MM-DD).
- `--search` (string): Search for terms within the ticker and/or company name.
- `--active` (boolean): Filter for active/inactive tickers (default: true).
- `--sort` (string): Sort field (ticker, type).
- `--order` (string): Sort order (asc, desc).
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive tickers --search apple --market stocks --active true
```

### ticker-details
Get a single ticker supported by Polygon.io.

**Usage:**
```bash
npx --yes massive ticker-details --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): The ticker symbol.
- `--date` (string): Specify a point in time for the ticker details (YYYY-MM-DD).

**Example:**
```bash
npx --yes massive ticker-details --ticker AAPL
```

### ticker-types
Get a mapping of ticker types to their type code.

**Usage:**
```bash
npx --yes massive ticker-types [options]
```

**Parameters:**
- `--asset-class` (string): Filter by asset class (stocks, options, crypto, fx, indices).
- `--locale` (string): Filter by locale (us, global).

**Example:**
```bash
npx --yes massive ticker-types --asset-class stocks
```

### exchanges
List all exchanges that Polygon.io knows about.

**Usage:**
```bash
npx --yes massive exchanges [options]
```

**Parameters:**
- `--asset-class` (string): Filter by asset class.
- `--locale` (string): Filter by locale.

**Example:**
```bash
npx --yes massive exchanges --asset-class stocks
```

### conditions
List all conditions that Polygon.io uses.

**Usage:**
```bash
npx --yes massive conditions [options]
```

**Parameters:**
- `--asset-class` (string): Filter by asset class.
- `--data-type` (string): Filter by data type (trade, bbo, nbbo).
- `--id` (number): Filter by condition ID.
- `--sip` (string): Filter by SIP (CTA, UTP, OPRA).
- `--sort` (string): Sort field.
- `--order` (string): Sort order.
- `--limit` (number): Max results.

**Example:**
```bash
npx --yes massive conditions --asset-class stocks
```

### dividends
Get a list of historical cash dividends, including the ticker symbol, declaration date, ex-dividend date, record date, pay date, frequency, and amount.

**Usage:**
```bash
npx --yes massive dividends [options]
```

**Parameters:**
- `--ticker` (string): Filter by ticker.
- `--ex-dividend-date` (string): Query by ex-dividend date.
- `--record-date` (string): Query by record date.
- `--declaration-date` (string): Query by declaration date.
- `--pay-date` (string): Query by pay date.
- `--frequency` (number): Frequency (0=one-time, 1=annually, 4=quarterly, etc.).
- `--cash-amount` (number): Query by cash amount.
- `--dividend-type` (string): Query by dividend type (CD, SC, LT, etc.).
- `--sort` (string): Sort field.
- `--order` (string): Sort order.
- `--limit` (number): Max results.

**Example:**
```bash
npx --yes massive dividends --ticker AAPL
```

### stock-splits
Get a list of historical stock splits, including the ticker symbol, the execution date, and the split ratio.

**Usage:**
```bash
npx --yes massive stock-splits [options]
```

**Parameters:**
- `--ticker` (string): Filter by ticker.
- `--execution-date` (string): Query by execution date.
- `--reverse-split` (boolean): Filter for reverse splits.
- `--sort` (string): Sort field.
- `--order` (string): Sort order.
- `--limit` (number): Max results.

**Example:**
```bash
npx --yes massive stock-splits --ticker AAPL
```

### financials
Get historical financial data for a stock ticker.

**Usage:**
```bash
npx --yes massive financials [options]
```

**Parameters:**
- `--ticker` (string): Query by ticker.
- `--cik` (string): Query by CIK.
- `--company-name` (string): Query by company name.
- `--sic` (string): Query by SIC.
- `--filing-date` (string): Query by filing date.
- `--period-of-report-date` (string): Query by period of report date.
- `--timeframe` (string): internal.
- `--include-sources` (boolean): Include sources.
- `--sort` (string): Sort field.
- `--order` (string): Sort order.
- `--limit` (number): Max results.

**Example:**
```bash
npx --yes massive financials --ticker AAPL
```

### ipos
Get a list of upcoming IPOs.

**Usage:**
```bash
npx --yes massive ipos [options]
```

**Parameters:**
- `--ticker` (string): Filter by ticker.
- `--us-code` (string): Filter by US Code.
- `--isin` (string): Filter by ISIN.
- `--listing-date` (string): Filter by listing date.
- `--sort` (string): Sort field.
- `--order` (string): Sort order.
- `--limit` (number): Max results.

**Example:**
```bash
npx --yes massive ipos --limit 5
```

### related-companies
Get a list of tickers that are related to the given ticker.

**Usage:**
```bash
npx --yes massive related-companies --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): The ticker symbol.

**Example:**
```bash
npx --yes massive related-companies --ticker AAPL
```

### references/stocks_commands.md

# Stocks Commands Reference

This document provides a reference for the stock-related commands available in the Polygon CLI.

## Commands

### stocks-aggs
Get aggregate bars (OHLCV) for a stock over a given date range.

**Usage:**
```bash
npx --yes massive stocks-aggs --ticker <ticker> --from <YYYY-MM-DD> --to <YYYY-MM-DD> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol (e.g., AAPL).
- `--from` (required): Start date (YYYY-MM-DD).
- `--to` (required): End date (YYYY-MM-DD).
- `--multiplier` (number): Timespan multiplier (default: 1).
- `--timespan` (string): Timespan unit (default: 'day'). Values: `second`, `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--sort` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 120).

**Example:**
```bash
npx --yes massive stocks-aggs --ticker AAPL --from 2023-01-01 --to 2023-01-31 --timespan day --limit 10
```

### stocks-trades
Get trades for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-trades --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--limit` (number): Max results (default: 10).
- `--sort` (string): Sort field (default: 'timestamp'). Values: `timestamp`.
- `--order` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.

**Example:**
```bash
npx --yes massive stocks-trades --ticker AAPL --limit 5
```

### stocks-quotes
Get NBBO quotes for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-quotes --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--limit` (number): Max results (default: 10).
- `--sort` (string): Sort field (default: 'timestamp'). Values: `timestamp`.
- `--order` (string): Sort order (default: 'asc'). Values: `asc`, `desc`.

**Example:**
```bash
npx --yes massive stocks-quotes --ticker AAPL --limit 5
```

### stocks-snapshot
Get the most recent snapshot for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-snapshot --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.

**Example:**
```bash
npx --yes massive stocks-snapshot --ticker AAPL
```

### stocks-open-close
Get the daily open, close, and after-hours prices for a stock ticker on a specific date.

**Usage:**
```bash
npx --yes massive stocks-open-close --ticker <ticker> --date <YYYY-MM-DD> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--date` (required): Date of the requested open/close (YYYY-MM-DD).
- `--adjusted` (boolean): Whether to adjust for splits (default: true).

**Example:**
```bash
npx --yes massive stocks-open-close --ticker AAPL --date 2023-01-15
```

### stocks-previous
Get the previous day's open, high, low, and close (OHLC) for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-previous --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).

**Example:**
```bash
npx --yes massive stocks-previous --ticker AAPL
```

### stocks-grouped
Get the daily open, high, low, and close (OHLC) for the entire stocks market.

**Usage:**
```bash
npx --yes massive stocks-grouped --date <YYYY-MM-DD> [options]
```

**Parameters:**
- `--date` (required): Date of the requested aggregates (YYYY-MM-DD).
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--include-otc` (boolean): Include OTC securities (default: false).

**Example:**
```bash
npx --yes massive stocks-grouped --date 2023-01-15
```

### stocks-sma
Get Simple Moving Average (SMA) for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-sma --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive stocks-sma --ticker AAPL --window 50
```

### stocks-ema
Get Exponential Moving Average (EMA) for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-ema --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 50).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive stocks-ema --ticker AAPL --window 50
```

### stocks-rsi
Get Relative Strength Index (RSI) for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-rsi --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--window` (number): Window size (default: 14).
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive stocks-rsi --ticker AAPL --window 14
```

### stocks-macd
Get Moving Average Convergence/Divergence (MACD) for a stock ticker.

**Usage:**
```bash
npx --yes massive stocks-macd --ticker <ticker> [options]
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.
- `--timestamp` (string): Query by specific timestamp.
- `--timestamp-gte`, `--timestamp-gt`, `--timestamp-lte`, `--timestamp-lt` (string): Timestamp range filters.
- `--timespan` (string): Timespan unit (default: 'day'). Values: `minute`, `hour`, `day`, `week`, `month`, `quarter`, `year`.
- `--adjusted` (boolean): Whether to adjust for splits (default: true).
- `--short-window` (number): Short window size.
- `--long-window` (number): Long window size.
- `--signal-window` (number): Signal window size.
- `--series-type` (string): Price type to use. Values: `open`, `high`, `low`, `close`.
- `--expand-underlying` (boolean): Include underlying aggregates.
- `--order` (string): Sort order. Values: `asc`, `desc`.
- `--limit` (number): Max results (default: 10).

**Example:**
```bash
npx --yes massive stocks-macd --ticker AAPL
```

### last-trade
Get the most recent trade for a stock ticker.

**Usage:**
```bash
npx --yes massive last-trade --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.

**Example:**
```bash
npx --yes massive last-trade --ticker AAPL
```

### last-quote
Get the most recent quote (NBBO) for a stock ticker.

**Usage:**
```bash
npx --yes massive last-quote --ticker <ticker>
```

**Parameters:**
- `--ticker` (required): Stock ticker symbol.

**Example:**
```bash
npx --yes massive last-quote --ticker AAPL
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bruce-shi",
  "slug": "massive-skill",
  "displayName": "Massive(Polygon)",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771352319098,
    "commit": "https://github.com/openclaw/skills/commit/b08f88a21174f72c4574ae367fe1308312898698"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771275424613,
      "commit": "https://github.com/openclaw/skills/commit/fe750247dba9004cdfab6a31411722d53683478f"
    }
  ]
}
```

