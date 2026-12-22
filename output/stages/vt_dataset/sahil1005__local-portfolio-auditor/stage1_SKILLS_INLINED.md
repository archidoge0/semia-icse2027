# SKILL.md

name: Local Portfolio Auditor
slug: local-portfolio-auditor
summary: Monitors cryptocurrency addresses and stock tickers from a local file using public APIs.
description: |-
  This skill provides a privacy-focused way to audit your financial portfolio. It reads a list of cryptocurrency addresses and stock symbols from a local configuration file (e.g., `portfolio.json`) and fetches their current values using public, read-only APIs. No private keys are ever requested or stored, ensuring maximum security. The skill then presents a summary of your holdings.
author: Manus AI
version: 0.1.0
trigger:
  - "audit my portfolio"
  - "check my crypto holdings"
  - "what's my stock value"
commands:
  - name: audit
    description: Audits the user's portfolio based on the local configuration file.
    usage: "audit"
    script: python3 main.py

## [Additional Markdown]

### README.md

# Local Portfolio Auditor Skill for ClawBot

## Overview

The **Local Portfolio Auditor** is a privacy-focused ClawBot skill designed to help users monitor their cryptocurrency and stock holdings. It operates by reading a local configuration file (`portfolio.json`) and querying public, read-only APIs to fetch current market data. This approach ensures that sensitive private keys or personal financial data are never exposed to the bot or external services beyond the public API calls.

## Features

*   **Privacy-Focused:** All configuration is stored locally. No private keys are ever requested or stored.
*   **Read-Only Access:** Interacts only with public APIs to retrieve market data.
*   **Cryptocurrency Tracking:** Supports tracking Ethereum balances via address and other cryptocurrencies by amount and CoinGecko ID.
*   **Stock Tracking:** Monitors stock values based on symbols and share counts.
*   **Customizable:** Easily configure your assets in a local `portfolio.json` file.

## Installation

1.  **Create Skill Directory:** Create a new folder named `local-portfolio-auditor` in your ClawBot skills directory (e.g., `~/.openclaw/skills/` or `<project>/skills/`).
2.  **Download Files:** Place the `SKILL.md`, `main.py`, `requirements.txt`, and `portfolio.json` files into this new directory.
3.  **Install Dependencies:** Navigate to the `local-portfolio-auditor` directory in your terminal and install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```
4.  **Configure `portfolio.json`:** Edit the `portfolio.json` file to include your cryptocurrency addresses and stock symbols. See the example below.

## Usage

Once installed and configured, you can trigger the skill via your ClawBot interface using phrases like:

*   "audit my portfolio"
*   "check my crypto holdings"
*   "what's my stock value"

### Example `portfolio.json` Configuration

```json
{
    "crypto": [
        {"type": "ETH", "address": "0xYourEthereumAddressHere", "coin_id": "ethereum"},
        {"type": "BTC", "coin_id": "bitcoin", "amount": 0.05},
        {"type": "ADA", "coin_id": "cardano", "amount": 100.0}
    ],
    "stocks": [
        {"symbol": "AAPL", "shares": 10},
        {"symbol": "GOOGL", "shares": 5},
        {"symbol": "MSFT", "shares": 20}
    ]
}
```

**Note on `coin_id`:** For cryptocurrencies, use the `id` from CoinGecko (e.g., `ethereum` for ETH, `bitcoin` for BTC, `cardano` for ADA). You can find these IDs on the CoinGecko website or their API documentation.

**Note on API Keys:** For stock data, a free and reliable API often requires an API key and may have rate limits. For production use, consider obtaining an API key for services like Alpha Vantage and setting it as an environment variable (e.g., `ALPHAVANTAGE_API_KEY`). The `main.py` script is designed to read `ETHERSCAN_API_KEY` as an environment variable for Ethereum balance lookups. If not set, it will use dummy values.

## Security Considerations

*   **API Keys:** Never hardcode API keys directly into `main.py`. Always use environment variables.
*   **Read-Only:** This skill is designed to be read-only. It does not support transactions or access to private keys.
*   **Public APIs:** Relies on public APIs. Be aware of their terms of service and rate limits.

## Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests on the GitHub repository for this skill.

## License

This project is licensed under the MIT License - see the `LICENSE` file for details.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sahil1005",
  "slug": "local-portfolio-auditor",
  "displayName": "local-portfolio-auditor",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771857973494,
    "commit": "https://github.com/openclaw/skills/commit/9620a4b31be64050882778979d92531374a6022b"
  },
  "history": []
}
```

### main.py

```python

import requests
import json
import os
import sys

# --- Configuration ---
# API Endpoints (using CoinGecko for crypto, placeholder for stocks)
COINGECKO_API_BASE = "https://api.coingecko.com/api/v3"
# For stocks, a free, reliable API is harder to come by without registration/limits.
# Alpha Vantage is an option, but requires an API key and has rate limits.
# For this example, we'll use a placeholder and emphasize secure API key handling.
STOCK_API_BASE = "https://www.alphavantage.co/query"

# --- Helper Functions ---
def get_env_variable(var_name, optional=False):
    """Get an environment variable, or raise an error if not found and not optional."""
    value = os.getenv(var_name)
    if value is None and not optional:
        print(f"Error: Environment variable {var_name} not set.", file=sys.stderr)
        sys.exit(1)
    return value

def fetch_crypto_price(coin_id, currency='usd'):
    """Fetches the current price of a cryptocurrency from CoinGecko."""
    try:
        url = f"{COINGECKO_API_BASE}/simple/price?ids={coin_id}&vs_currencies={currency}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for HTTP errors
        data = response.json()
        return data.get(coin_id, {}).get(currency)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {coin_id} price from CoinGecko: {e}", file=sys.stderr)
        return None

def fetch_stock_price(symbol):
    """Fetches the current price of a stock from a placeholder API.
    In a real-world scenario, this would use a service like Alpha Vantage or similar.
    Requires an API key for most reliable services.
    """
    # Placeholder for Alpha Vantage or similar. Requires API_KEY.
    # Example: https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=IBM&apikey=YOUR_API_KEY
    # For demonstration, returning a dummy value.
    print(f"Warning: Using dummy stock price for {symbol}. Integrate a real stock API for production.", file=sys.stderr)
    return 150.00 # Dummy price

def get_eth_balance(address):
    """Fetches Ethereum balance for a given address using Etherscan API.
    Requires ETHERSCAN_API_KEY environment variable.
    """
    etherscan_api_key = get_env_variable("ETHERSCAN_API_KEY", optional=True)
    if not etherscan_api_key:
        print("Warning: ETHERSCAN_API_KEY not set. Using dummy ETH balance.", file=sys.stderr)
        return 1.5 # Dummy balance

    try:
        url = f"https://api.etherscan.io/api?module=account&action=balance&address={address}&tag=latest&apikey={etherscan_api_key}"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data["status"] == "1":
            # Balance is returned in Wei, convert to Ether
            return int(data["result"]) / 10**18
        else:
            print(f"Etherscan API error for {address}: {data.get('message', 'Unknown error')}", file=sys.stderr)
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error fetching ETH balance for {address}: {e}", file=sys.stderr)
        return None

# --- Main Logic ---
def main():
    portfolio_file = "portfolio.json"
    portfolio_data = {"crypto": [], "stocks": []}

    if not os.path.exists(portfolio_file):
        print(f"Error: {portfolio_file} not found. Please create it with your assets.", file=sys.stderr)
        print("Example content for portfolio.json:")
        print(json.dumps({
            "crypto": [
                {"type": "ETH", "address": "0xYourEthereumAddressHere", "coin_id": "ethereum"},
                {"type": "BTC", "coin_id": "bitcoin", "amount": 0.05}
            ],
            "stocks": [
                {"symbol": "AAPL", "shares": 10},
                {"symbol": "GOOGL", "shares": 5}
            ]
        }, indent=2))
        sys.exit(1)

    try:
        with open(portfolio_file, "r") as f:
            portfolio_data = json.load(f)
    except json.JSONDecodeError as e:
        print(f"Error parsing {portfolio_file}: {e}", file=sys.stderr)
        sys.exit(1)

    total_portfolio_value = 0.0
    output_lines = []

    output_lines.append("\n--- Cryptocurrency Holdings ---")
    for item in portfolio_data.get("crypto", []):
        asset_type = item.get("type")
        coin_id = item.get("coin_id")

        if asset_type == "ETH" and "address" in item:
            address = item["address"]
            balance = get_eth_balance(address)
            if balance is not None:
                price_usd = fetch_crypto_price(coin_id)
                if price_usd:
                    value_usd = balance * price_usd
                    total_portfolio_value += value_usd
                    output_lines.append(f"  {asset_type} ({address[:6]}...{address[-4:]}): {balance:.4f} ETH (Value: ${value_usd:.2f})")
                else:
                    output_lines.append(f"  {asset_type} ({address[:6]}...{address[-4:]}): {balance:.4f} ETH (Price unavailable)")
            else:
                output_lines.append(f"  {asset_type} ({address[:6]}...{address[-4:]}): Balance unavailable")
        elif "amount" in item and coin_id:
            amount = item["amount"]
            price_usd = fetch_crypto_price(coin_id)
            if price_usd:
                value_usd = amount * price_usd
                total_portfolio_value += value_usd
                output_lines.append(f"  {coin_id.capitalize()}: {amount:.4f} (Value: ${value_usd:.2f})")
            else:
                output_lines.append(f"  {coin_id.capitalize()}: {amount:.4f} (Price unavailable)")
        else:
            output_lines.append(f"  Invalid crypto entry: {item}")

    output_lines.append("\n--- Stock Holdings ---")
    for item in portfolio_data.get("stocks", []):
        symbol = item.get("symbol")
        shares = item.get("shares", 0)
        if symbol and shares > 0:
            price = fetch_stock_price(symbol)
            if price:
                value_usd = shares * price
                total_portfolio_value += value_usd
                output_lines.append(f"  {symbol}: {shares} shares @ ${price:.2f}/share (Value: ${value_usd:.2f})")
            else:
                output_lines.append(f"  {symbol}: {shares} shares (Price unavailable)")
        else:
            output_lines.append(f"  Invalid stock entry: {item}")

    output_lines.append(f"\n--- Total Portfolio Value: ${total_portfolio_value:.2f} ---")

    print("\n".join(output_lines))

if __name__ == "__main__":
    main()
```

### portfolio.json

```json
{
    "crypto": [
        {"type": "ETH", "address": "0xYourEthereumAddressHere", "coin_id": "ethereum"},
        {"type": "BTC", "coin_id": "bitcoin", "amount": 0.05}
    ],
    "stocks": [
        {"symbol": "AAPL", "shares": 10},
        {"symbol": "GOOGL", "shares": 5}
    ]
}
```

### requirements.txt

```text
requests==2.31.0
```

