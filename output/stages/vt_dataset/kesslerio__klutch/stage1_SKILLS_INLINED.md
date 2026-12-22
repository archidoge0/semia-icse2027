---
name: klutch
description: OpenClaw skill for Klutch programmable credit card API integration. View cards, transactions, spending categories, and analyze spending patterns.
metadata:
  openclaw:
    emoji: 💳
    requires:
      env: []
      optional_env:
        - KLUTCH_CLIENT_ID
        - KLUTCH_SECRET_KEY
        - KLUTCH_API_KEY
        - KLUTCH_API_SECRET
        - KLUTCH_1PASSWORD_ITEM
    install:
      - id: pip
        kind: pip
        requirements: requirements.txt
---

# Klutch Skill

OpenClaw skill for Klutch programmable credit card API integration.

## Overview

This skill provides a command-line interface for accessing Klutch credit card data through their GraphQL API. It supports viewing card information, transaction history, spending categories, and spending analysis.

## Prerequisites

1. **Klutch Account**: Active Klutch credit card account
2. **API Credentials**: Client ID and Secret Key from Klutch developer portal
3. **Python 3.10+**: Required for running the scripts

## Configuration

### Environment Variables

Set your Klutch API credentials:

```bash
# Option 1: Direct credentials
export KLUTCH_CLIENT_ID="your-client-id"
export KLUTCH_SECRET_KEY="your-secret-key"

# Option 2: 1Password CLI integration (requires 'op' CLI)
export KLUTCH_1PASSWORD_ITEM="Klutch API Credential"
```

### Configuration File

The skill stores configuration and session tokens in `~/.config/klutch/`:

```bash
~/.config/klutch/
├── config.json      # User preferences
└── token.json       # Cached session token (auto-managed)
```

### Configuration Options

Edit `~/.config/klutch/config.json` to customize:

```json
{
  "api": {
    "endpoint": "https://graphql.klutchcard.com/graphql",
    "timeout": 30
  }
}
```

## Commands Reference

### Balance

```bash
# Check card information
python scripts/klutch.py balance

# Example output:
{
  "cards": [
    {
      "id": "crd_xxx",
      "name": "Martin Kessler",
      "status": "ACTIVE"
    }
  ]
}
```

### Transactions

```bash
# List recent transactions (last 30 days)
python scripts/klutch.py transactions

# Limit results
python scripts/klutch.py transactions --limit 25

# Example output:
{
  "transactions": [
    {
      "id": "txn_xxx",
      "amount": -100.0,
      "merchantName": "Checking",
      "transactionStatus": "SETTLED"
    }
  ]
}
```

### Card Management

#### List Cards

```bash
python scripts/klutch.py card list
```

#### View Categories

```bash
python scripts/klutch.py card categories
```

#### View Spending by Category

```bash
python scripts/klutch.py card spending
```

### Configuration Management

```bash
# Get configuration value
python scripts/klutch.py config get api.timeout

# Set configuration value
python scripts/klutch.py config set api.timeout 60

# View all configuration
python scripts/klutch.py config get
```

## API Endpoints

The skill connects to Klutch's GraphQL API:

| Environment | Endpoint |
|-------------|----------|
| Production | `https://graphql.klutchcard.com/graphql` |
| Sandbox | `https://sandbox.klutchcard.com/graphql` |

## Authentication Flow

The skill uses Klutch's session token authentication:

1. **Initial Request**: Sends `createSessionToken` mutation with Client ID and Secret Key
2. **Token Caching**: Stores the JWT session token in `~/.config/klutch/token.json`
3. **Subsequent Requests**: Uses cached token until it expires
4. **Auto-Refresh**: Creates a new session token when the cached one fails

## Hypothetical Agent Use Cases

The Klutch skill enables agents to handle their own budget or provide personal finance assistance.

*   **Sub-Agent Budgeting**: Create a virtual card for a sub-agent to pay for its own usage (AWS, OpenAI) with a hard limit.
*   **Budget Guardrails**: Monitor spending categories (e.g., 'FOOD') and alert the user if they exceed a monthly budget.
*   **Transaction Alerts**: Watch for specific merchants or unusual activity and notify the user immediately.
*   **Expense Summary**: Summarize monthly spending and categorize transactions for personal journaling.

## Error Handling

The skill handles common error scenarios:

- **Authentication failures**: Prompts to verify credentials
- **Session expiration**: Automatically creates a new session token
- **Network errors**: Clear error messages with retry suggestions
- **GraphQL errors**: Detailed error messages from the API

## Integration with OpenClaw

### Using from OpenClaw Sessions

```bash
# OpenClaw can invoke the skill directly
klutch balance
klutch transactions --limit 5
klutch card list
```

## Troubleshooting

### Authentication Issues

If you receive authentication errors:
1. Verify your credentials with `python scripts/klutch.py config get`
2. Delete `~/.config/klutch/token.json` to force re-authentication
3. Check that your API credentials are correct

### Session Token Issues

Force token refresh:
```bash
rm ~/.config/klutch/token.json
```

## Security Notes

- Never commit credentials to version control
- The skill stores tokens in `~/.config/klutch/token.json`
- Session tokens are refreshed automatically when needed

## [Additional Markdown]

### README.md

# OpenClaw Klutch Skill

💳 OpenClaw skill for Klutch programmable credit card API integration.

## Features

- **Card Info**: View your Klutch card details and status
- **Transaction History**: List recent transactions with merchant details
- **Spending Categories**: View transaction categories and MCC codes
- **Spending Analysis**: Group transactions by category
- **Configuration Management**: Customize API endpoint and timeouts

## Prerequisites

1. **Klutch Account**: Active Klutch credit card account
2. **API Credentials**: Client ID and Secret Key from Klutch developer portal
3. **Python 3.10+**: Required for running the scripts

## Installation

### From Source

```bash
# Clone the repository
git clone https://github.com/kesslerio/openclaw-skill-klutch.git
cd openclaw-skill-klutch

# Install dependencies
pip install -r requirements.txt
```

### Via OpenClaw

```bash
clawhub install klutch
```

## Configuration

### Environment Variables

Set your Klutch API credentials:

```bash
# Direct credentials
export KLUTCH_CLIENT_ID="your-client-id"
export KLUTCH_SECRET_KEY="your-secret-key"

# OR 1Password CLI integration (item must have "api key" and "api secret" fields)
export KLUTCH_1PASSWORD_ITEM="Klutch API Credential"
```

### Configuration File

The skill stores configuration and session tokens in `~/.config/klutch/`:

```bash
~/.config/klutch/
├── config.json      # User preferences
└── token.json       # Cached session token (auto-managed)
```

### API Endpoints

The skill connects to Klutch's GraphQL API:

- **Production:** `https://graphql.klutchcard.com/graphql`
- **Sandbox:** `https://sandbox.klutchcard.com/graphql` (for testing)

## Usage

### Check Card Info

```bash
python scripts/klutch.py balance
```

Output:
```json
{
  "cards": [
    {
      "id": "crd_xxx",
      "name": "Martin Kessler",
      "status": "ACTIVE"
    }
  ]
}
```

### List Transactions

```bash
# Default (last 30 days)
python scripts/klutch.py transactions

# Custom limit
python scripts/klutch.py transactions --limit 20
```

Output:
```json
{
  "transactions": [
    {
      "id": "txn_xxx",
      "amount": -100.0,
      "merchantName": "Checking",
      "transactionStatus": "SETTLED"
    }
  ]
}
```

### Card Management

```bash
# List all cards
python scripts/klutch.py card list

# View transaction categories
python scripts/klutch.py card categories

# View spending by category
python scripts/klutch.py card spending
```

### Configuration Management

```bash
# View all configuration
python scripts/klutch.py config get

# Get specific value
python scripts/klutch.py config get api.timeout

# Set configuration value
python scripts/klutch.py config set api.timeout 60
```

## Troubleshooting

### Authentication Issues

If you receive authentication errors:
1. Verify your credentials are set correctly
2. Delete `~/.config/klutch/token.json` to force re-authentication
3. Check that your API key hasn't expired

### Session Token Expired

The skill automatically creates session tokens. If you encounter issues:
```bash
rm ~/.config/klutch/token.json
```

## Security Notes

- Never commit credentials to version control
- The skill stores tokens in `~/.config/klutch/token.json`
- Session tokens are refreshed automatically when needed
- Consider using 1Password CLI for credential injection (see issue #10)

## Hypothetical Agent Use Cases & Prompts

The Klutch skill enables OpenClaw agents to manage their own financial resources or act as your personal financial assistant.

### 1. Autonomous Sub-Agent Budgeting
Allow a sub-agent to handle its own costs for a specific task.
*   **Prompt:** "Spawn a research agent to analyze this market. Create a Klutch virtual card for it named 'Research Task' with a $20 limit for API and tool access."

### 2. Smart Subscription Monitoring
Monitor recurring charges and alert on changes.
*   **Prompt:** "Check my Klutch transactions every Monday. If my Netflix or AWS subscription cost changes by more than 10%, send me an alert on Telegram."

### 3. Category Spending Analysis
Get insights into where your money is going.
*   **Prompt:** "Summarize my Klutch spending for the 'FOOD' and 'FUN' categories this month. Tell me if I'm on track to stay under my $500 budget."

### 4. Merchant-Locked Security
Automatically secure your online shopping.
*   **Prompt:** "I'm about to buy something from a new store. Create a Klutch virtual card named 'One-time Shop' with a $50 limit and lock it to the merchant name 'CoolGadgets.com'."

### 5. Expense Reporting
Generate automated summaries for your records.
*   **Prompt:** "At the end of every month, list my top 10 Klutch transactions and categorize them into a Markdown table for my journal."

## License

MIT License - see LICENSE file for details.

## Disclaimer

This is an unofficial integration. Use at your own risk. Always verify operations in the official Klutch app.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kesslerio",
  "slug": "klutch",
  "displayName": "Klutch",
  "latest": {
    "version": "0.3.0",
    "publishedAt": 1770196321941,
    "commit": "https://github.com/clawdbot/skills/commit/543fbc202b1aff66c3ad6f43b1b7a5dc46017eab"
  },
  "history": []
}
```

### config/klutch.example.json

```json
{
  "api": {
    "endpoint": "https://graphql.klutchcard.com/graphql",
    "timeout": 30
  }
}
```

### requirements.txt

```text
requests
click
```

### scripts/auth.py

```python
"""Authentication module for Klutch API."""

import json
import os
import subprocess
from pathlib import Path
from typing import Optional, Tuple

import requests

TOKEN_PATH = Path.home() / ".config" / "klutch" / "token.json"


def get_credentials() -> Tuple[str, str]:
    """Get API credentials from 1Password or environment.
    
    Checks in order:
    1. KLUTCH_CLIENT_ID and KLUTCH_SECRET_KEY env vars
    2. KLUTCH_API_KEY and KLUTCH_API_SECRET env vars
    3. 1Password item specified by KLUTCH_1PASSWORD_ITEM
    
    Returns:
        Tuple of (client_id, secret_key)
        
    Raises:
        ValueError: If credentials not found
    """
    client_id = os.environ.get("KLUTCH_CLIENT_ID") or os.environ.get("KLUTCH_API_KEY")
    secret_key = os.environ.get("KLUTCH_SECRET_KEY") or os.environ.get("KLUTCH_API_SECRET")
    
    if client_id and secret_key:
        return client_id, secret_key

    # Try 1Password fallback
    item_name = os.environ.get("KLUTCH_1PASSWORD_ITEM")
    if item_name:
        try:
            # Try to get Client ID
            res_id = subprocess.run(
                ["op", "read", f"op://Clawd/{item_name}/api key"],
                capture_output=True, text=True, check=False
            )
            if res_id.returncode == 0:
                client_id = res_id.stdout.strip()
            
            # Try to get Secret Key
            res_sec = subprocess.run(
                ["op", "read", f"op://Clawd/{item_name}/api secret"],
                capture_output=True, text=True, check=False
            )
            if res_sec.returncode == 0:
                secret_key = res_sec.stdout.strip()
                
            if client_id and secret_key:
                return client_id, secret_key
        except Exception:
            pass
    
    raise ValueError(
        "Klutch API credentials not found. Set KLUTCH_CLIENT_ID and KLUTCH_SECRET_KEY "
        "environment variables or KLUTCH_1PASSWORD_ITEM."
    )


def get_session_token(endpoint: str, client_id: str, secret_key: str, force_refresh: bool = False) -> str:
    """Get or create a session token for Klutch API.
    
    Args:
        endpoint: GraphQL endpoint URL
        client_id: API client ID
        secret_key: API secret key
        force_refresh: Force creation of new token
        
    Returns:
        Session token string
    """
    if not force_refresh and TOKEN_PATH.exists():
        try:
            data = json.loads(TOKEN_PATH.read_text())
            token = data.get("token")
            if token:
                return token
        except (json.JSONDecodeError, IOError):
            pass
    
    query = """
    mutation($clientId: String, $secretKey: String) {
        createSessionToken(clientId: $clientId, secretKey: $secretKey)
    }
    """
    
    try:
        response = requests.post(
            endpoint,
            json={"query": query, "variables": {"clientId": client_id, "secretKey": secret_key}},
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        response.raise_for_status()
        
        result = response.json()
        if "errors" in result:
            raise ValueError(f"GraphQL error: {result['errors']}")
        
        token = result.get("data", {}).get("createSessionToken")
        if not token:
            raise ValueError("Failed to create session token - empty response")
        
        TOKEN_PATH.parent.mkdir(parents=True, exist_ok=True)
        TOKEN_PATH.write_text(json.dumps({"token": token}))
        TOKEN_PATH.chmod(0o600)  # Restrict permissions
        
        return token
    except requests.RequestException as e:
        raise ValueError(f"Authentication request failed: {e}")


def clear_token() -> None:
    """Clear cached token."""
    if TOKEN_PATH.exists():
        TOKEN_PATH.unlink()


def get_token(endpoint: str, force_refresh: bool = False) -> str:
    """Get valid session token (cached or new)."""
    client_id, secret_key = get_credentials()
    return get_session_token(endpoint, client_id, secret_key, force_refresh)
```

### scripts/klutch.py

```python
#!/usr/bin/env python3
"""Klutch CLI - OpenClaw skill for Klutch programmable credit card API."""

from __future__ import annotations

import json
import os
import sys
import time
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Optional

import click
import requests

from auth import get_token, clear_token

CONFIG_PATH = Path.home() / ".config" / "klutch" / "config.json"
TOKEN_PATH = Path.home() / ".config" / "klutch" / "token.json"

DEFAULT_TIMEOUT = 30
DEFAULT_CONFIG: dict[str, Any] = {
    "api": {
        "endpoint": "https://graphql.klutchcard.com/graphql",
        "timeout": DEFAULT_TIMEOUT,
        "max_retries": 2,
    },
    "autonomous": {
        "enabled": False,
        "max_per_card": 200,
        "require_approval_above": 100,
    }
}


@dataclass
class Context:
    yolo: bool


def _deep_update(base_dict: dict, update_with: dict) -> dict:
    """Recursively update a dictionary."""
    for key, value in update_with.items():
        if isinstance(value, dict) and key in base_dict and isinstance(base_dict[key], dict):
            _deep_update(base_dict[key], value)
        else:
            base_dict[key] = value
    return base_dict


def _load_config() -> dict[str, Any]:
    cfg = DEFAULT_CONFIG.copy()
    if CONFIG_PATH.exists():
        try:
            user_cfg = json.loads(CONFIG_PATH.read_text())
            _deep_update(cfg, user_cfg)
        except (json.JSONDecodeError, IOError):
            pass
    return cfg


def _save_config(cfg: dict[str, Any]) -> None:
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2))
    CONFIG_PATH.chmod(0o600)


def _api_request(query: str, endpoint: str, token: str, cfg: dict[str, Any], variables: Optional[dict] = None) -> dict[str, Any]:
    """Make a GraphQL API request to Klutch with retry and refresh logic."""
    timeout = cfg.get("api", {}).get("timeout", DEFAULT_TIMEOUT)
    max_retries = cfg.get("api", {}).get("max_retries", 2)
    
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    payload: dict[str, Any] = {"query": query}
    if variables:
        payload["variables"] = variables
    
    last_error = None
    for attempt in range(max_retries + 1):
        try:
            response = requests.post(endpoint, json=payload, headers=headers, timeout=timeout)
            
            # Handle token expiration (401 Unauthorized)
            if response.status_code == 401:
                if attempt < max_retries:
                    # Clear token and get a new one
                    clear_token()
                    new_token = get_token(endpoint, force_refresh=True)
                    headers["Authorization"] = f"Bearer {new_token}"
                    continue
                else:
                    raise click.ClickException("Authentication failed (401). Please check your credentials.")
            
            if response.status_code >= 400:
                raise click.ClickException(f"API error ({response.status_code}): {response.text}")
            
            try:
                result = response.json()
            except json.JSONDecodeError:
                return {"raw": response.text}
            
            if "errors" in result:
                # Some GraphQL errors might be auth-related
                msg = str(result["errors"])
                if "unauthorized" in msg.lower() or "expired" in msg.lower():
                    if attempt < max_retries:
                        clear_token()
                        new_token = get_token(endpoint, force_refresh=True)
                        headers["Authorization"] = f"Bearer {new_token}"
                        continue
                raise click.ClickException(f"GraphQL error: {result['errors']}")
            
            return result.get("data", {})
            
        except requests.RequestException as e:
            last_error = e
            if attempt < max_retries:
                time.sleep(1)
                continue
            raise click.ClickException(f"Network error: {e}")
            
    raise click.ClickException(f"API request failed after {max_retries} retries: {last_error}")


@click.group()
@click.option("--yolo", is_flag=True, help="Bypass confirmation prompts for autonomous mode.")
@click.pass_context
def cli(ctx: click.Context, yolo: bool) -> None:
    ctx.obj = Context(yolo=yolo)


@cli.command()
@click.pass_obj
def balance(ctx: Context) -> None:
    """Check card information."""
    cfg = _load_config()
    endpoint = cfg["api"]["endpoint"]
    try:
        token = get_token(endpoint)
        
        card_query = "{ cards { id name status } }"
        card_data = _api_request(card_query, endpoint, token, cfg)
        cards = card_data.get("cards", [])
        
        result = {
            "cards": cards,
            "note": "Use 'klutch transactions' for transaction details",
        }
        click.echo(json.dumps(result, indent=2))
    except ValueError as e:
        raise click.ClickException(str(e))


@cli.command()
@click.option("--limit", type=click.IntRange(min=1), default=10, show_default=True)
@click.pass_obj
def transactions(ctx: Context, limit: int) -> None:
    """List recent transactions."""
    cfg = _load_config()
    endpoint = cfg["api"]["endpoint"]
    try:
        token = get_token(endpoint)
        
        query = """
        query($filter: TransactionFilter) {
            transactions(filter: $filter) {
                id
                amount
                merchantName
                transactionStatus
            }
        }
        """
        
        now = datetime.now()
        start_date = (now - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
        end_date = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        
        variables = {
            "filter": {
                "startDate": start_date,
                "endDate": end_date,
                "transactionStatus": ["SETTLED", "PENDING"],
            }
        }
        
        data = _api_request(query, endpoint, token, cfg, variables)
        transactions_list = data.get("transactions", [])
        
        if limit and len(transactions_list) > limit:
            transactions_list = transactions_list[:limit]
        
        click.echo(json.dumps({"transactions": transactions_list}, indent=2))
    except ValueError as e:
        raise click.ClickException(str(e))


@cli.group()
def card() -> None:
    """Manage cards and view card info."""


@card.command("list")
@click.pass_obj
def card_list(ctx: Context) -> None:
    """List all cards."""
    cfg = _load_config()
    endpoint = cfg["api"]["endpoint"]
    try:
        token = get_token(endpoint)
        query = "{ cards { id name status } }"
        data = _api_request(query, endpoint, token, cfg)
        click.echo(json.dumps(data, indent=2))
    except ValueError as e:
        raise click.ClickException(str(e))


@card.command("categories")
@click.pass_obj
def card_categories(ctx: Context) -> None:
    """List transaction categories."""
    cfg = _load_config()
    endpoint = cfg["api"]["endpoint"]
    try:
        token = get_token(endpoint)
        query = "{ transactionCategories { id name mccs } }"
        data = _api_request(query, endpoint, token, cfg)
        click.echo(json.dumps(data, indent=2))
    except ValueError as e:
        raise click.ClickException(str(e))


@card.command("spending")
@click.pass_obj
def card_spending(ctx: Context) -> None:
    """View spending grouped by category."""
    cfg = _load_config()
    endpoint = cfg["api"]["endpoint"]
    try:
        token = get_token(endpoint)
        
        now = datetime.now()
        start_date = now.replace(day=1).strftime("%Y-%m-%dT%H:%M:%SZ")
        end_date = now.strftime("%Y-%m-%dT%H:%M:%SZ")
        
        query = """
        query($filter: TransactionFilter, $groupBy: TransactionGroupByProperty, $operation: GroupByOperation) {
            groupTransactions(filter: $filter, groupByProperty: $groupBy, operation: $operation) {
                key
                value
            }
        }
        """
        
        variables = {
            "filter": {
                "startDate": start_date,
                "endDate": end_date,
                "transactionStatus": ["SETTLED"],
                "transactionTypes": ["CHARGE"],
            },
            "groupBy": "CATEGORY",
            "operation": "SUM",
        }
        
        data = _api_request(query, endpoint, token, cfg, variables)
        click.echo(json.dumps(data, indent=2))
    except ValueError as e:
        raise click.ClickException(str(e))


@cli.group()
def config() -> None:
    """Manage configuration."""


@config.command("get")
@click.argument("key", required=False)
def config_get(key: Optional[str]) -> None:
    """Get configuration value."""
    cfg = _load_config()
    if not key:
        click.echo(json.dumps(cfg, indent=2, sort_keys=True))
        return
    
    keys = key.split(".")
    value = cfg
    for k in keys:
        if isinstance(value, dict) and k in value:
            value = value[k]
        else:
            raise click.ClickException(f"Unknown config key: {key}")
    click.echo(json.dumps(value, indent=2))


@config.command("set")
@click.argument("key")
@click.argument("value")
def config_set(key: str, value: str) -> None:
    """Set configuration value."""
    cfg = _load_config()
    
    if value.lower() == "true":
        parsed_value = True
    elif value.lower() == "false":
        parsed_value = False
    elif value.isdigit():
        parsed_value = int(value)
    else:
        try:
            parsed_value = float(value)
        except ValueError:
            parsed_value = value
    
    keys = key.split(".")
    target = cfg
    for k in keys[:-1]:
        if k not in target:
            target[k] = {}
        target = target[k]
    target[keys[-1]] = parsed_value
    
    _save_config(cfg)
    click.echo(f"Set {key} = {parsed_value}")


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
```

