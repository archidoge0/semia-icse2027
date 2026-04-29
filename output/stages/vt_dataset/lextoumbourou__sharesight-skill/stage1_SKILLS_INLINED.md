---
name: sharesight
version: 1.0.0
description: Manage Sharesight portfolios, holdings, and custom investments via the API
metadata: {"openclaw": {"category": "finance", "requires": {"env": ["SHARESIGHT_CLIENT_ID", "SHARESIGHT_CLIENT_SECRET"]}, "optional_env": ["SHARESIGHT_ALLOW_WRITES"]}}
---

# Sharesight Skill

Manage Sharesight portfolios, holdings, custom investments, prices, and coupon rates. Supports full CRUD operations.

## Prerequisites

Set these environment variables:
- `SHARESIGHT_CLIENT_ID` - Your Sharesight API client ID
- `SHARESIGHT_CLIENT_SECRET` - Your Sharesight API client secret
- `SHARESIGHT_ALLOW_WRITES` - Set to `true` to enable create, update, and delete operations (disabled by default for safety)

## Commands

### Authentication

```bash
# Authenticate (required before first use)
sharesight auth login

# Check authentication status
sharesight auth status

# Clear saved token
sharesight auth clear
```

### Portfolios

```bash
# List all portfolios
sharesight portfolios list
sharesight portfolios list --consolidated

# Get portfolio details
sharesight portfolios get <portfolio_id>

# List holdings in a portfolio
sharesight portfolios holdings <portfolio_id>

# Get performance report
sharesight portfolios performance <portfolio_id>
sharesight portfolios performance <portfolio_id> --start-date 2024-01-01 --end-date 2024-12-31
sharesight portfolios performance <portfolio_id> --grouping market --include-sales

# Get performance chart data
sharesight portfolios chart <portfolio_id>
sharesight portfolios chart <portfolio_id> --benchmark SPY.NYSE
```

### Holdings

```bash
# List all holdings across portfolios
sharesight holdings list

# Get holding details
sharesight holdings get <holding_id>
sharesight holdings get <holding_id> --avg-price --cost-base
sharesight holdings get <holding_id> --values-over-time true

# Update holding DRP settings
sharesight holdings update <holding_id> --enable-drp true --drp-mode up
# drp-mode options: up, down, half, down_track

# Delete a holding
sharesight holdings delete <holding_id>
```

### Custom Investments

```bash
# List custom investments
sharesight investments list
sharesight investments list --portfolio-id <portfolio_id>

# Get custom investment details
sharesight investments get <investment_id>

# Create a custom investment
sharesight investments create --code TEST --name "Test Investment" --country AU --type ORDINARY
# type options: ORDINARY, TERM_DEPOSIT, FIXED_INTEREST, PROPERTY, ORDINARY_UNLISTED, OTHER

# Update a custom investment
sharesight investments update <investment_id> --name "New Name"

# Delete a custom investment
sharesight investments delete <investment_id>
```

### Prices (Custom Investment Prices)

```bash
# List prices for a custom investment
sharesight prices list <instrument_id>
sharesight prices list <instrument_id> --start-date 2024-01-01 --end-date 2024-12-31

# Create a price
sharesight prices create <instrument_id> --price 100.50 --date 2024-01-15

# Update a price
sharesight prices update <price_id> --price 101.00

# Delete a price
sharesight prices delete <price_id>
```

### Coupon Rates (Fixed Interest)

```bash
# List coupon rates for a fixed interest investment
sharesight coupon-rates list <instrument_id>
sharesight coupon-rates list <instrument_id> --start-date 2024-01-01

# Create a coupon rate
sharesight coupon-rates create <instrument_id> --rate 5.5 --date 2024-01-01

# Update a coupon rate
sharesight coupon-rates update <coupon_rate_id> --rate 5.75

# Delete a coupon rate
sharesight coupon-rates delete <coupon_rate_id>
```

### Reference Data

```bash
# List country codes
sharesight countries
sharesight countries --supported
```

## Output Format

All commands output JSON. Example portfolio list response:

```json
{
  "portfolios": [
    {
      "id": 12345,
      "name": "My Portfolio",
      "currency_code": "AUD",
      "country_code": "AU"
    }
  ]
}
```

## Date Format

All dates use `YYYY-MM-DD` format (e.g., `2024-01-15`).

## Grouping Options

Performance reports support these grouping options:
- `country` - Group by country
- `currency` - Group by currency
- `market` - Group by market (default)
- `portfolio` - Group by portfolio
- `sector_classification` - Group by sector
- `industry_classification` - Group by industry
- `investment_type` - Group by investment type
- `ungrouped` - No grouping

## Write Protection

Write operations (create, update, delete) are **disabled by default** for safety. To enable them:

```bash
export SHARESIGHT_ALLOW_WRITES=true
```

Without this, write commands will fail with:

```json
{"error": "Write operations are disabled by default. Set SHARESIGHT_ALLOW_WRITES=true to enable create, update, and delete operations.", "hint": "export SHARESIGHT_ALLOW_WRITES=true"}
```

## Common Workflows

### View Portfolio Performance

```bash
# Get current year performance
sharesight portfolios performance 12345 --start-date 2024-01-01

# Compare against S&P 500
sharesight portfolios chart 12345 --benchmark SPY.NYSE
```

### Analyze Holdings

```bash
# List all holdings with cost information
sharesight holdings get 67890 --avg-price --cost-base
```

### Track Custom Investments

```bash
# Create a custom investment for tracking unlisted assets
sharesight investments create --code REALESTATE --name "Property Investment" --country AU --type PROPERTY

# Add price history for the investment
sharesight prices create 123456 --price 500000.00 --date 2024-01-01
sharesight prices create 123456 --price 520000.00 --date 2024-06-01
```

### Manage Fixed Interest Investments

```bash
# Create a term deposit
sharesight investments create --code TD001 --name "Term Deposit ANZ" --country AU --type TERM_DEPOSIT

# Set the coupon rate
sharesight coupon-rates create 123456 --rate 4.5 --date 2024-01-01

# Update rate when it changes
sharesight coupon-rates update 789 --rate 4.75
```

### Configure Dividend Reinvestment

```bash
# Enable DRP and round up purchases
sharesight holdings update 67890 --enable-drp true --drp-mode up

# Disable DRP
sharesight holdings update 67890 --enable-drp false
```

## [Additional Markdown]

### README.md

# Sharesight Skill for OpenClaw

> Manage Sharesight portfolios, holdings, trades, and custom investments via the API.

## Features

- **Portfolios** - List, view, and analyze portfolio performance
- **Holdings** - View, update DRP settings, delete holdings
- **Trades** - Create, view, update, and delete trades
- **Custom Investments** - Full CRUD for custom investments, prices, and coupon rates
- **Write Protection** - Safe by default, write operations require explicit opt-in

## Installation

### Manual Installation

```bash
# Clone into your skills directory
cd ~/.claude/skills  # or your preferred skills location
git clone https://github.com/your-username/sharesight-skill.git sharesight

# Install dependencies
cd sharesight
uv sync
```

### Verify Installation

```bash
cd ~/.claude/skills/sharesight
uv run sharesight --help
```

## Setup

### 1. Get Sharesight API Credentials

1. Email Sharesight to request API access (see [Getting Started](https://portfolio.sharesight.com/api/))
2. Once enabled, find your credentials under **Account** > **Sharesight API**
3. Copy your **Client ID** and **Client Secret**

### 2. Set Environment Variables

For OpenClaw, add to `~/.openclaw/.env`:

```bash
SHARESIGHT_CLIENT_ID=your_client_id
SHARESIGHT_CLIENT_SECRET=your_client_secret
```

Or add to `~/.openclaw/openclaw.json`:

```json
{
  "env": {
    "SHARESIGHT_CLIENT_ID": "your_client_id",
    "SHARESIGHT_CLIENT_SECRET": "your_client_secret"
  }
}
```

See [OpenClaw Environment Configuration](https://docs.openclaw.ai/environment) for more options.

For shell usage, add to `~/.bashrc` or `~/.zshrc`:

```bash
export SHARESIGHT_CLIENT_ID="your_client_id"
export SHARESIGHT_CLIENT_SECRET="your_client_secret"
```

### 3. Enable Write Operations (Optional)

Write operations (create, update, delete) are disabled by default for safety. To enable, add to your environment:

For OpenClaw (`~/.openclaw/.env`):

```bash
SHARESIGHT_ALLOW_WRITES=true
```

For shell:

```bash
export SHARESIGHT_ALLOW_WRITES=true
```

### 4. Authenticate

```bash
uv run sharesight auth login
```

## Usage

### CLI Commands

```bash
# List portfolios
uv run sharesight portfolios list

# Get portfolio performance
uv run sharesight portfolios performance 12345 --start-date 2024-01-01

# List holdings
uv run sharesight holdings list

# Create a trade (requires SHARESIGHT_ALLOW_WRITES=true)
uv run sharesight trades create 12345 --symbol AAPL --market NASDAQ --date 2024-01-15 --quantity 10 --price 185.50

# Create a custom investment
uv run sharesight investments create --code XTM --name "MinoTari" --country US --type ORDINARY --portfolio-id 12345

# Get help
uv run sharesight --help
```

### In OpenClaw/Claude

Just ask naturally:

- "Show me my Sharesight portfolios"
- "What's the performance of my crypto portfolio this year?"
- "Add a buy trade for 100 shares of AAPL at $150"
- "Create a custom investment for XTM Tari"

## API Reference

See [SKILL.md](./SKILL.md) for complete API documentation.

## Output

All commands output JSON to stdout. Errors are written to stderr.

## Token Storage

Access tokens are cached in `~/.config/sharesight-cli/config.json` and automatically refreshed when expired (tokens are valid for 30 minutes).

## Development

```bash
# Install dev dependencies
uv sync --extra dev

# Run tests
uv run pytest tests/ -v

# Run directly
uv run sharesight portfolios list
```

## Troubleshooting

| Error | Solution |
|-------|----------|
| `Missing credentials` | Set `SHARESIGHT_CLIENT_ID` and `SHARESIGHT_CLIENT_SECRET` |
| `Write operations disabled` | Set `SHARESIGHT_ALLOW_WRITES=true` |
| `401 Unauthorized` | Run `sharesight auth login` to refresh token |
| `404 Not Found` | Check the resource ID exists |

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lextoumbourou",
  "slug": "sharesight-skill",
  "displayName": "Sharesight Skill for OpenClaw",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770148989030,
    "commit": "https://github.com/clawdbot/skills/commit/3cffc62d5e6a88a776ee93e0b8196bbfaa4501b0"
  },
  "history": []
}
```

### pyproject.toml

```toml
[project]
name = "sharesight-cli"
version = "1.0.0"
description = "CLI tool for accessing Sharesight portfolio data via the API"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "httpx>=0.27.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-httpx>=0.30.0",
]

[project.scripts]
sharesight = "sharesight.cli:main"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/sharesight"]
```

### sharesight/__init__.py

```python
"""Sharesight CLI - Access Sharesight portfolio data via the API."""

__version__ = "1.0.0"
```

### sharesight/__main__.py

```python
"""Entry point for running as python -m sharesight."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
```

### sharesight/api.py

```python
"""Sharesight API endpoint methods."""

from typing import Any, Optional

from .client import SharesightClient


class SharesightAPI:
    """High-level API for Sharesight operations."""

    def __init__(self, client: Optional[SharesightClient] = None):
        self._client = client or SharesightClient()
        self._owns_client = client is None

    def close(self) -> None:
        """Close the API client if we own it."""
        if self._owns_client:
            self._client.close()

    def __enter__(self) -> "SharesightAPI":
        return self

    def __exit__(self, *args) -> None:
        self.close()

    # -------------------------------------------------------------------------
    # Portfolios
    # -------------------------------------------------------------------------

    def list_portfolios(self, consolidated: bool = False) -> dict[str, Any]:
        """List all portfolios for the authenticated user.

        Args:
            consolidated: Set to True to see consolidated portfolio views.

        Returns:
            API response with portfolios list.
        """
        params = {}
        if consolidated:
            params["consolidated"] = "true"
        return self._client.get("/portfolios", params=params if params else None)

    def get_portfolio(self, portfolio_id: int, consolidated: bool = False) -> dict[str, Any]:
        """Get a specific portfolio by ID.

        Args:
            portfolio_id: The portfolio ID.
            consolidated: Set to True if the portfolio is consolidated.

        Returns:
            API response with portfolio details.
        """
        params = {}
        if consolidated:
            params["consolidated"] = "true"
        return self._client.get(f"/portfolios/{portfolio_id}", params=params if params else None)

    def list_portfolio_holdings(self, portfolio_id: int, consolidated: bool = False) -> dict[str, Any]:
        """List holdings for a specific portfolio.

        Args:
            portfolio_id: The portfolio ID.
            consolidated: True if a consolidated view is requested.

        Returns:
            API response with holdings list.
        """
        params = {}
        if consolidated:
            params["consolidated"] = "true"
        return self._client.get(f"/portfolios/{portfolio_id}/holdings", params=params if params else None)

    def get_portfolio_performance(
        self,
        portfolio_id: int,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        consolidated: bool = False,
        include_sales: bool = False,
        grouping: Optional[str] = None,
    ) -> dict[str, Any]:
        """Get performance report for a portfolio.

        Args:
            portfolio_id: The portfolio ID.
            start_date: Start date in YYYY-MM-DD format.
            end_date: End date in YYYY-MM-DD format.
            consolidated: Set to True for consolidated portfolio views.
            include_sales: Pass True to include sales.
            grouping: Group by attribute (country, currency, market, etc.).

        Returns:
            API response with performance report.
        """
        params = {}
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
        if consolidated:
            params["consolidated"] = "true"
        if include_sales:
            params["include_sales"] = "true"
        if grouping:
            params["grouping"] = grouping
        return self._client.get(f"/portfolios/{portfolio_id}/performance", params=params if params else None)

    def get_portfolio_performance_chart(
        self,
        portfolio_id: int,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        consolidated: bool = False,
        grouping: Optional[str] = None,
        benchmark_code: Optional[str] = None,
    ) -> dict[str, Any]:
        """Get performance index chart data for a portfolio.

        Args:
            portfolio_id: The portfolio ID.
            start_date: Start date in YYYY-MM-DD format.
            end_date: End date in YYYY-MM-DD format.
            consolidated: True if a consolidated view is requested.
            grouping: Group by attribute (country, currency, market, etc.).
            benchmark_code: Benchmark code and market (e.g., SPY.NYSE).

        Returns:
            API response with chart data.
        """
        params = {}
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
        if consolidated:
            params["consolidated"] = "true"
        if grouping:
            params["grouping"] = grouping
        if benchmark_code:
            params["benchmark_code"] = benchmark_code
        return self._client.get(
            f"/portfolios/{portfolio_id}/performance_index_chart", params=params if params else None
        )

    # -------------------------------------------------------------------------
    # Holdings
    # -------------------------------------------------------------------------

    def list_holdings(self) -> dict[str, Any]:
        """List all holdings across all portfolios.

        Returns:
            API response with holdings list.
        """
        return self._client.get("/holdings")

    def get_holding(
        self,
        holding_id: int,
        average_purchase_price: bool = False,
        cost_base: bool = False,
        values_over_time: Optional[str] = None,
    ) -> dict[str, Any]:
        """Get a specific holding by ID.

        Args:
            holding_id: The holding ID.
            average_purchase_price: Include average purchase price.
            cost_base: Include cost base.
            values_over_time: 'true' for values from inception, or a date string.

        Returns:
            API response with holding details.
        """
        params = {}
        if average_purchase_price:
            params["average_purchase_price"] = "true"
        if cost_base:
            params["cost_base"] = "true"
        if values_over_time:
            params["values_over_time"] = values_over_time
        return self._client.get(f"/holdings/{holding_id}", params=params if params else None)

    def update_holding(
        self,
        holding_id: int,
        enable_drp: Optional[bool] = None,
        drp_mode_setting: Optional[str] = None,
    ) -> dict[str, Any]:
        """Update a holding's DRP settings.

        Args:
            holding_id: The holding ID.
            enable_drp: Set to True to enable DRP, False to disable.
            drp_mode_setting: DRP mode: 'up', 'down', 'half', 'down_track'.

        Returns:
            API response with updated holding.
        """
        data = {}
        if enable_drp is not None:
            data["enable_drp"] = enable_drp
        if drp_mode_setting:
            data["drp_mode_setting"] = drp_mode_setting
        return self._client.put(f"/holdings/{holding_id}", json_data=data if data else None)

    def delete_holding(self, holding_id: int) -> dict[str, Any]:
        """Delete a holding.

        Args:
            holding_id: The holding ID.

        Returns:
            API response confirming deletion.
        """
        return self._client.delete(f"/holdings/{holding_id}")

    # -------------------------------------------------------------------------
    # Custom Investments
    # -------------------------------------------------------------------------

    def list_custom_investments(self, portfolio_id: Optional[int] = None) -> dict[str, Any]:
        """List custom investments.

        Args:
            portfolio_id: Optional portfolio ID to filter by.

        Returns:
            API response with custom investments list.
        """
        params = {}
        if portfolio_id:
            params["portfolio_id"] = str(portfolio_id)
        return self._client.get("/custom_investments", params=params if params else None)

    def get_custom_investment(self, investment_id: int) -> dict[str, Any]:
        """Get a specific custom investment.

        Args:
            investment_id: The custom investment ID.

        Returns:
            API response with custom investment details.
        """
        return self._client.get(f"/custom_investments/{investment_id}")

    def create_custom_investment(
        self,
        code: str,
        name: str,
        country_code: str,
        investment_type: str,
        portfolio_id: Optional[int] = None,
        face_value: Optional[float] = None,
        interest_rate: Optional[float] = None,
        income_type: Optional[str] = None,
        payment_frequency: Optional[str] = None,
        first_payment_date: Optional[str] = None,
        maturity_date: Optional[str] = None,
        auto_calc_income: bool = False,
    ) -> dict[str, Any]:
        """Create a custom investment.

        Args:
            code: Investment code.
            name: Investment name.
            country_code: ISO country code (e.g., 'AU', 'NZ').
            investment_type: Type: ORDINARY, WARRANT, SHAREFUND, PROPFUND, PREFERENCE,
                           STAPLEDSEC, OPTIONS, RIGHTS, MANAGED_FUND, FIXED_INTEREST, PIE.
            portfolio_id: Optional portfolio ID to associate with.
            face_value: Face value per unit (FIXED_INTEREST only).
            interest_rate: Initial interest rate (FIXED_INTEREST only).
            income_type: 'DIVIDEND' or 'INTEREST' (FIXED_INTEREST only).
            payment_frequency: ON_MATURITY, YEARLY, TWICE_YEARLY, QUARTERLY, MONTHLY.
            first_payment_date: First payment date YYYY-MM-DD (FIXED_INTEREST only).
            maturity_date: Maturity date YYYY-MM-DD (FIXED_INTEREST only).
            auto_calc_income: Auto-calculate income payments (FIXED_INTEREST only).

        Returns:
            API response with created custom investment.
        """
        data: dict[str, Any] = {
            "code": code,
            "name": name,
            "country_code": country_code,
            "investment_type": investment_type,
        }
        if portfolio_id:
            data["portfolio_id"] = portfolio_id
        if face_value is not None:
            data["face_value"] = face_value
        if interest_rate is not None:
            data["interest_rate"] = interest_rate
        if income_type:
            data["income_type"] = income_type
        if payment_frequency:
            data["payment_frequency"] = payment_frequency
        if first_payment_date:
            data["first_payment_date"] = first_payment_date
        if maturity_date:
            data["maturity_date"] = maturity_date
        if auto_calc_income:
            data["auto_calc_income"] = auto_calc_income
        return self._client.post("/custom_investments", json_data=data)

    def update_custom_investment(
        self,
        investment_id: int,
        code: Optional[str] = None,
        name: Optional[str] = None,
        portfolio_id: Optional[int] = None,
        face_value: Optional[float] = None,
        interest_rate: Optional[float] = None,
        income_type: Optional[str] = None,
        payment_frequency: Optional[str] = None,
        first_payment_date: Optional[str] = None,
        maturity_date: Optional[str] = None,
        auto_calc_income: Optional[bool] = None,
    ) -> dict[str, Any]:
        """Update a custom investment.

        Args:
            investment_id: The custom investment ID.
            code: Investment code.
            name: Investment name.
            portfolio_id: Portfolio ID to associate with.
            face_value: Face value per unit (FIXED_INTEREST only).
            interest_rate: Interest rate (FIXED_INTEREST only).
            income_type: 'DIVIDEND' or 'INTEREST' (FIXED_INTEREST only).
            payment_frequency: ON_MATURITY, YEARLY, TWICE_YEARLY, QUARTERLY, MONTHLY.
            first_payment_date: First payment date YYYY-MM-DD.
            maturity_date: Maturity date YYYY-MM-DD.
            auto_calc_income: Auto-calculate income payments.

        Returns:
            API response with updated custom investment.
        """
        data: dict[str, Any] = {}
        if code:
            data["code"] = code
        if name:
            data["name"] = name
        if portfolio_id:
            data["portfolio_id"] = portfolio_id
        if face_value is not None:
            data["face_value"] = face_value
        if interest_rate is not None:
            data["interest_rate"] = interest_rate
        if income_type:
            data["income_type"] = income_type
        if payment_frequency:
            data["payment_frequency"] = payment_frequency
        if first_payment_date:
            data["first_payment_date"] = first_payment_date
        if maturity_date:
            data["maturity_date"] = maturity_date
        if auto_calc_income is not None:
            data["auto_calc_income"] = auto_calc_income
        return self._client.put(f"/custom_investments/{investment_id}", json_data=data if data else None)

    def delete_custom_investment(self, investment_id: int) -> dict[str, Any]:
        """Delete a custom investment.

        Args:
            investment_id: The custom investment ID.

        Returns:
            API response confirming deletion.
        """
        return self._client.delete(f"/custom_investments/{investment_id}")

    # -------------------------------------------------------------------------
    # Custom Investment Prices
    # -------------------------------------------------------------------------

    def list_prices(
        self,
        instrument_id: int,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[str] = None,
        per_page: Optional[int] = None,
    ) -> dict[str, Any]:
        """List prices for a custom investment.

        Args:
            instrument_id: The custom investment instrument ID.
            start_date: Start date YYYY-MM-DD.
            end_date: End date YYYY-MM-DD.
            page: Pagination cursor.
            per_page: Items per page (max 100).

        Returns:
            API response with prices list.
        """
        params: dict[str, Any] = {}
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
        if page:
            params["page"] = page
        if per_page:
            params["per_page"] = str(per_page)
        return self._client.get(f"/custom_investment/{instrument_id}/prices.json", params=params if params else None)

    def create_price(
        self,
        instrument_id: int,
        price: float,
        date: str,
    ) -> dict[str, Any]:
        """Create a price entry for a custom investment.

        Args:
            instrument_id: The custom investment instrument ID.
            price: The price in instrument currency.
            date: Price date YYYY-MM-DD.

        Returns:
            API response with created price.
        """
        data = {
            "last_traded_price": price,
            "last_traded_on": date,
        }
        return self._client.post(f"/custom_investment/{instrument_id}/prices.json", json_data=data)

    def update_price(
        self,
        price_id: int,
        price: Optional[float] = None,
        date: Optional[str] = None,
    ) -> dict[str, Any]:
        """Update a price entry.

        Args:
            price_id: The price ID.
            price: The price in instrument currency.
            date: Price date YYYY-MM-DD.

        Returns:
            API response with updated price.
        """
        data: dict[str, Any] = {}
        if price is not None:
            data["last_traded_price"] = price
        if date:
            data["last_traded_on"] = date
        return self._client.put(f"/prices/{price_id}.json", json_data=data if data else None)

    def delete_price(self, price_id: int) -> dict[str, Any]:
        """Delete a price entry.

        Args:
            price_id: The price ID.

        Returns:
            API response confirming deletion.
        """
        return self._client.delete(f"/prices/{price_id}.json")

    # -------------------------------------------------------------------------
    # Coupon Rates
    # -------------------------------------------------------------------------

    def list_coupon_rates(
        self,
        instrument_id: int,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        page: Optional[str] = None,
        per_page: Optional[int] = None,
    ) -> dict[str, Any]:
        """List coupon rates for a fixed interest custom investment.

        Args:
            instrument_id: The custom investment instrument ID.
            start_date: Start date YYYY-MM-DD.
            end_date: End date YYYY-MM-DD.
            page: Pagination cursor.
            per_page: Items per page (max 100).

        Returns:
            API response with coupon rates list.
        """
        params: dict[str, Any] = {}
        if start_date:
            params["start_date"] = start_date
        if end_date:
            params["end_date"] = end_date
        if page:
            params["page"] = page
        if per_page:
            params["per_page"] = str(per_page)
        return self._client.get(
            f"/custom_investments/{instrument_id}/coupon_rates", params=params if params else None
        )

    def create_coupon_rate(
        self,
        instrument_id: int,
        interest_rate: float,
        date: str,
    ) -> dict[str, Any]:
        """Create a coupon rate for a fixed interest custom investment.

        Args:
            instrument_id: The custom investment instrument ID.
            interest_rate: Interest rate as percentage.
            date: Date from which rate applies YYYY-MM-DD.

        Returns:
            API response with created coupon rate.
        """
        data = {
            "coupon_rate": {
                "interest_rate": interest_rate,
                "date": date,
            }
        }
        return self._client.post(f"/custom_investments/{instrument_id}/coupon_rates", json_data=data)

    def update_coupon_rate(
        self,
        coupon_rate_id: int,
        interest_rate: Optional[float] = None,
        date: Optional[str] = None,
    ) -> dict[str, Any]:
        """Update a coupon rate.

        Args:
            coupon_rate_id: The coupon rate ID.
            interest_rate: Interest rate as percentage.
            date: Date from which rate applies YYYY-MM-DD.

        Returns:
            API response with updated coupon rate.
        """
        coupon_rate: dict[str, Any] = {}
        if interest_rate is not None:
            coupon_rate["interest_rate"] = interest_rate
        if date:
            coupon_rate["date"] = date
        data = {"coupon_rate": coupon_rate} if coupon_rate else None
        return self._client.put(f"/coupon_rates/{coupon_rate_id}", json_data=data)

    def delete_coupon_rate(self, coupon_rate_id: int) -> dict[str, Any]:
        """Delete a coupon rate.

        Args:
            coupon_rate_id: The coupon rate ID.

        Returns:
            API response confirming deletion.
        """
        return self._client.delete(f"/coupon_rates/{coupon_rate_id}")

    # -------------------------------------------------------------------------
    # Trades
    # -------------------------------------------------------------------------

    def create_trade(
        self,
        portfolio_id: int,
        symbol: str,
        market: str,
        transaction_date: str,
        quantity: float,
        price: float,
        transaction_type: str = "BUY",
        exchange_rate: Optional[float] = None,
        brokerage: Optional[float] = None,
        brokerage_currency_code: Optional[str] = None,
        comments: Optional[str] = None,
        unique_identifier: Optional[str] = None,
        holding_id: Optional[int] = None,
    ) -> dict[str, Any]:
        """Create a trade in a portfolio (uses v2 API).

        Args:
            portfolio_id: The portfolio ID.
            symbol: Instrument symbol/code.
            market: Market code (e.g., 'NYSE', 'ASX').
            transaction_date: Trade date YYYY-MM-DD.
            quantity: Number of units.
            price: Price per unit in instrument currency.
            transaction_type: 'BUY', 'SELL', 'SPLIT', 'BONUS', etc.
            exchange_rate: Exchange rate if different from market rate.
            brokerage: Brokerage/commission amount.
            brokerage_currency_code: Currency for brokerage.
            comments: Optional comments.
            unique_identifier: Unique ID for idempotency.
            holding_id: Optional holding ID (alternative to symbol/market).

        Returns:
            API response with created trade.
        """
        data: dict[str, Any] = {
            "portfolio_id": portfolio_id,
            "transaction_date": transaction_date,
            "quantity": quantity,
            "price": price,
            "transaction_type": transaction_type,
        }
        if holding_id:
            data["holding_id"] = holding_id
        else:
            data["symbol"] = symbol
            data["market"] = market
        if exchange_rate is not None:
            data["exchange_rate"] = exchange_rate
        if brokerage is not None:
            data["brokerage"] = brokerage
        if brokerage_currency_code:
            data["brokerage_currency_code"] = brokerage_currency_code
        if comments:
            data["comments"] = comments
        if unique_identifier:
            data["unique_identifier"] = unique_identifier
        # Trades use v2 API
        return self._client.post_v2("/trades.json", json_data={"trade": data})

    def get_trade(self, trade_id: int) -> dict[str, Any]:
        """Get a specific trade.

        Args:
            trade_id: The trade ID.

        Returns:
            API response with trade details.
        """
        return self._client.get(f"/trades/{trade_id}.json")

    def update_trade(
        self,
        trade_id: int,
        trade_date: Optional[str] = None,
        quantity: Optional[float] = None,
        price: Optional[float] = None,
        exchange_rate: Optional[float] = None,
        brokerage: Optional[float] = None,
        comments: Optional[str] = None,
    ) -> dict[str, Any]:
        """Update a trade.

        Args:
            trade_id: The trade ID.
            trade_date: Trade date YYYY-MM-DD.
            quantity: Number of units.
            price: Price per unit.
            exchange_rate: Exchange rate.
            brokerage: Brokerage amount.
            comments: Comments.

        Returns:
            API response with updated trade.
        """
        data: dict[str, Any] = {}
        if trade_date:
            data["trade_date"] = trade_date
        if quantity is not None:
            data["quantity"] = quantity
        if price is not None:
            data["price"] = price
        if exchange_rate is not None:
            data["exchange_rate"] = exchange_rate
        if brokerage is not None:
            data["brokerage"] = brokerage
        if comments is not None:
            data["comments"] = comments
        return self._client.put(f"/trades/{trade_id}.json", json_data={"trade": data} if data else None)

    def delete_trade(self, trade_id: int) -> dict[str, Any]:
        """Delete a trade.

        Args:
            trade_id: The trade ID.

        Returns:
            API response confirming deletion.
        """
        return self._client.delete(f"/trades/{trade_id}.json")

    # -------------------------------------------------------------------------
    # Reference Data
    # -------------------------------------------------------------------------

    def list_countries(self, supported: Optional[bool] = None) -> dict[str, Any]:
        """Get list of country definitions.

        Args:
            supported: Filter by supported status if specified.

        Returns:
            API response with countries list.
        """
        params = {}
        if supported is not None:
            params["supported"] = "true" if supported else "false"
        return self._client.get("/countries", params=params if params else None)
```

### sharesight/auth.py

```python
"""OAuth 2.0 Client Credentials authentication for Sharesight API."""

import json
import os
import time
from pathlib import Path
from typing import Optional

import httpx

TOKEN_URL = "https://api.sharesight.com/oauth2/token"
CONFIG_DIR = Path.home() / ".config" / "sharesight-cli"
CONFIG_FILE = CONFIG_DIR / "config.json"


def get_credentials() -> tuple[str, str]:
    """Get client credentials from environment variables."""
    client_id = os.environ.get("SHARESIGHT_CLIENT_ID")
    client_secret = os.environ.get("SHARESIGHT_CLIENT_SECRET")

    if not client_id or not client_secret:
        raise ValueError(
            "Missing credentials. Set SHARESIGHT_CLIENT_ID and SHARESIGHT_CLIENT_SECRET environment variables."
        )

    return client_id, client_secret


def load_config() -> dict:
    """Load saved configuration from disk."""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE) as f:
            return json.load(f)
    return {}


def save_config(config: dict) -> None:
    """Save configuration to disk."""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=2)
    # Set restrictive permissions
    CONFIG_FILE.chmod(0o600)


def get_token(force_refresh: bool = False) -> str:
    """Get a valid access token, refreshing if necessary.

    Args:
        force_refresh: Force a new token request even if cached token is valid.

    Returns:
        A valid access token.
    """
    config = load_config()

    # Check if we have a valid cached token
    if not force_refresh and config.get("access_token"):
        expires_at = config.get("expires_at", 0)
        # Add 60 second buffer before expiry
        if time.time() < expires_at - 60:
            return config["access_token"]

    # Request new token using client credentials
    client_id, client_secret = get_credentials()

    response = httpx.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": client_id,
            "client_secret": client_secret,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )

    if response.status_code != 200:
        raise ValueError(f"Failed to get access token: {response.status_code} - {response.text}")

    token_data = response.json()
    access_token = token_data["access_token"]
    expires_in = token_data.get("expires_in", 1800)  # Default 30 minutes

    # Save token with expiry time
    config["access_token"] = access_token
    config["expires_at"] = time.time() + expires_in
    config["token_type"] = token_data.get("token_type", "Bearer")
    save_config(config)

    return access_token


def clear_token() -> None:
    """Clear saved token from config."""
    config = load_config()
    config.pop("access_token", None)
    config.pop("expires_at", None)
    config.pop("token_type", None)
    save_config(config)


def is_authenticated() -> bool:
    """Check if we have valid credentials and a token."""
    try:
        get_credentials()
        config = load_config()
        if config.get("access_token"):
            expires_at = config.get("expires_at", 0)
            return time.time() < expires_at - 60
        return False
    except ValueError:
        return False
```

### sharesight/cli.py

```python
"""CLI interface for Sharesight API using argparse."""

import argparse
import functools
import json
import os
import sys
from typing import Any, Callable

from . import __version__
from .api import SharesightAPI
from .auth import get_token, is_authenticated, clear_token
from .client import APIError


class WritesDisabledError(Exception):
    """Raised when write operations are attempted without SHARESIGHT_ALLOW_WRITES=true."""

    def __init__(self):
        super().__init__(
            "Write operations are disabled by default. "
            "Set SHARESIGHT_ALLOW_WRITES=true to enable create, update, and delete operations."
        )


def requires_write_permission(func: Callable) -> Callable:
    """Decorator that checks if write operations are allowed before executing."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if os.environ.get("SHARESIGHT_ALLOW_WRITES", "").lower() != "true":
            raise WritesDisabledError()
        return func(*args, **kwargs)
    return wrapper


def print_json(data: Any) -> None:
    """Print data as formatted JSON."""
    print(json.dumps(data, indent=2))


# -----------------------------------------------------------------------------
# Auth commands
# -----------------------------------------------------------------------------


def cmd_auth(args: argparse.Namespace) -> int:
    """Authenticate with Sharesight API."""
    try:
        get_token(force_refresh=True)
        print(json.dumps({"status": "authenticated", "message": "Successfully authenticated with Sharesight API"}))
        return 0
    except ValueError as e:
        print(json.dumps({"status": "error", "message": str(e)}), file=sys.stderr)
        return 1


def cmd_auth_status(args: argparse.Namespace) -> int:
    """Check authentication status."""
    authenticated = is_authenticated()
    print(json.dumps({"authenticated": authenticated}))
    return 0 if authenticated else 1


def cmd_auth_clear(args: argparse.Namespace) -> int:
    """Clear saved authentication token."""
    clear_token()
    print(json.dumps({"status": "success", "message": "Token cleared"}))
    return 0


# -----------------------------------------------------------------------------
# Portfolio commands
# -----------------------------------------------------------------------------


def cmd_portfolios_list(args: argparse.Namespace) -> int:
    """List all portfolios."""
    with SharesightAPI() as api:
        result = api.list_portfolios(consolidated=args.consolidated)
        print_json(result)
    return 0


def cmd_portfolios_get(args: argparse.Namespace) -> int:
    """Get a specific portfolio."""
    with SharesightAPI() as api:
        result = api.get_portfolio(args.id, consolidated=args.consolidated)
        print_json(result)
    return 0


def cmd_portfolios_holdings(args: argparse.Namespace) -> int:
    """List holdings for a portfolio."""
    with SharesightAPI() as api:
        result = api.list_portfolio_holdings(args.id, consolidated=args.consolidated)
        print_json(result)
    return 0


def cmd_portfolios_performance(args: argparse.Namespace) -> int:
    """Get performance report for a portfolio."""
    with SharesightAPI() as api:
        result = api.get_portfolio_performance(
            args.id,
            start_date=args.start_date,
            end_date=args.end_date,
            consolidated=args.consolidated,
            include_sales=args.include_sales,
            grouping=args.grouping,
        )
        print_json(result)
    return 0


def cmd_portfolios_chart(args: argparse.Namespace) -> int:
    """Get performance index chart data."""
    with SharesightAPI() as api:
        result = api.get_portfolio_performance_chart(
            args.id,
            start_date=args.start_date,
            end_date=args.end_date,
            consolidated=args.consolidated,
            grouping=args.grouping,
            benchmark_code=args.benchmark,
        )
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Holdings commands
# -----------------------------------------------------------------------------


def cmd_holdings_list(args: argparse.Namespace) -> int:
    """List all holdings."""
    with SharesightAPI() as api:
        result = api.list_holdings()
        print_json(result)
    return 0


def cmd_holdings_get(args: argparse.Namespace) -> int:
    """Get a specific holding."""
    with SharesightAPI() as api:
        result = api.get_holding(
            args.id,
            average_purchase_price=args.avg_price,
            cost_base=args.cost_base,
            values_over_time=args.values_over_time,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_holdings_update(args: argparse.Namespace) -> int:
    """Update a holding's DRP settings."""
    with SharesightAPI() as api:
        result = api.update_holding(
            args.id,
            enable_drp=args.enable_drp,
            drp_mode_setting=args.drp_mode,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_holdings_delete(args: argparse.Namespace) -> int:
    """Delete a holding."""
    with SharesightAPI() as api:
        result = api.delete_holding(args.id)
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Custom Investments commands
# -----------------------------------------------------------------------------


def cmd_investments_list(args: argparse.Namespace) -> int:
    """List custom investments."""
    with SharesightAPI() as api:
        result = api.list_custom_investments(portfolio_id=args.portfolio_id)
        print_json(result)
    return 0


def cmd_investments_get(args: argparse.Namespace) -> int:
    """Get a custom investment."""
    with SharesightAPI() as api:
        result = api.get_custom_investment(args.id)
        print_json(result)
    return 0


@requires_write_permission
def cmd_investments_create(args: argparse.Namespace) -> int:
    """Create a custom investment."""
    with SharesightAPI() as api:
        result = api.create_custom_investment(
            code=args.code,
            name=args.name,
            country_code=args.country,
            investment_type=args.type,
            portfolio_id=args.portfolio_id,
            face_value=args.face_value,
            interest_rate=args.interest_rate,
            income_type=args.income_type,
            payment_frequency=args.payment_frequency,
            first_payment_date=args.first_payment_date,
            maturity_date=args.maturity_date,
            auto_calc_income=args.auto_calc_income,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_investments_update(args: argparse.Namespace) -> int:
    """Update a custom investment."""
    with SharesightAPI() as api:
        result = api.update_custom_investment(
            args.id,
            code=args.code,
            name=args.name,
            portfolio_id=args.portfolio_id,
            face_value=args.face_value,
            interest_rate=args.interest_rate,
            income_type=args.income_type,
            payment_frequency=args.payment_frequency,
            first_payment_date=args.first_payment_date,
            maturity_date=args.maturity_date,
            auto_calc_income=args.auto_calc_income,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_investments_delete(args: argparse.Namespace) -> int:
    """Delete a custom investment."""
    with SharesightAPI() as api:
        result = api.delete_custom_investment(args.id)
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Prices commands
# -----------------------------------------------------------------------------


def cmd_prices_list(args: argparse.Namespace) -> int:
    """List prices for a custom investment."""
    with SharesightAPI() as api:
        result = api.list_prices(
            args.instrument_id,
            start_date=args.start_date,
            end_date=args.end_date,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_prices_create(args: argparse.Namespace) -> int:
    """Create a price entry."""
    with SharesightAPI() as api:
        result = api.create_price(
            args.instrument_id,
            price=args.price,
            date=args.date,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_prices_update(args: argparse.Namespace) -> int:
    """Update a price entry."""
    with SharesightAPI() as api:
        result = api.update_price(
            args.id,
            price=args.price,
            date=args.date,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_prices_delete(args: argparse.Namespace) -> int:
    """Delete a price entry."""
    with SharesightAPI() as api:
        result = api.delete_price(args.id)
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Coupon Rates commands
# -----------------------------------------------------------------------------


def cmd_coupon_rates_list(args: argparse.Namespace) -> int:
    """List coupon rates for a custom investment."""
    with SharesightAPI() as api:
        result = api.list_coupon_rates(
            args.instrument_id,
            start_date=args.start_date,
            end_date=args.end_date,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_coupon_rates_create(args: argparse.Namespace) -> int:
    """Create a coupon rate."""
    with SharesightAPI() as api:
        result = api.create_coupon_rate(
            args.instrument_id,
            interest_rate=args.rate,
            date=args.date,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_coupon_rates_update(args: argparse.Namespace) -> int:
    """Update a coupon rate."""
    with SharesightAPI() as api:
        result = api.update_coupon_rate(
            args.id,
            interest_rate=args.rate,
            date=args.date,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_coupon_rates_delete(args: argparse.Namespace) -> int:
    """Delete a coupon rate."""
    with SharesightAPI() as api:
        result = api.delete_coupon_rate(args.id)
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Trades commands
# -----------------------------------------------------------------------------


@requires_write_permission
def cmd_trades_create(args: argparse.Namespace) -> int:
    """Create a trade."""
    with SharesightAPI() as api:
        result = api.create_trade(
            portfolio_id=args.portfolio_id,
            symbol=args.symbol,
            market=args.market,
            transaction_date=args.date,
            quantity=args.quantity,
            price=args.price,
            transaction_type=args.type,
            brokerage=args.brokerage,
            comments=args.comments,
        )
        print_json(result)
    return 0


def cmd_trades_get(args: argparse.Namespace) -> int:
    """Get a trade."""
    with SharesightAPI() as api:
        result = api.get_trade(args.id)
        print_json(result)
    return 0


@requires_write_permission
def cmd_trades_update(args: argparse.Namespace) -> int:
    """Update a trade."""
    with SharesightAPI() as api:
        result = api.update_trade(
            args.id,
            trade_date=args.date,
            quantity=args.quantity,
            price=args.price,
            brokerage=args.brokerage,
            comments=args.comments,
        )
        print_json(result)
    return 0


@requires_write_permission
def cmd_trades_delete(args: argparse.Namespace) -> int:
    """Delete a trade."""
    with SharesightAPI() as api:
        result = api.delete_trade(args.id)
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Countries command
# -----------------------------------------------------------------------------


def cmd_countries(args: argparse.Namespace) -> int:
    """List country definitions."""
    with SharesightAPI() as api:
        supported = None
        if args.supported:
            supported = True
        elif args.unsupported:
            supported = False
        result = api.list_countries(supported=supported)
        print_json(result)
    return 0


# -----------------------------------------------------------------------------
# Parser
# -----------------------------------------------------------------------------


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser."""
    parser = argparse.ArgumentParser(
        prog="sharesight",
        description="CLI for accessing Sharesight portfolio data via the API",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # -------------------------------------------------------------------------
    # Auth commands
    # -------------------------------------------------------------------------
    auth_parser = subparsers.add_parser("auth", help="Authentication commands")
    auth_subparsers = auth_parser.add_subparsers(dest="auth_command")

    auth_subparsers.add_parser("login", help="Authenticate with Sharesight API")
    auth_subparsers.add_parser("status", help="Check authentication status")
    auth_subparsers.add_parser("clear", help="Clear saved authentication token")

    # -------------------------------------------------------------------------
    # Portfolios commands
    # -------------------------------------------------------------------------
    portfolios_parser = subparsers.add_parser("portfolios", help="Portfolio commands")
    portfolios_subparsers = portfolios_parser.add_subparsers(dest="portfolios_command")

    p_list = portfolios_subparsers.add_parser("list", help="List all portfolios")
    p_list.add_argument("--consolidated", action="store_true", help="Show consolidated portfolio views")

    p_get = portfolios_subparsers.add_parser("get", help="Get a specific portfolio")
    p_get.add_argument("id", type=int, help="Portfolio ID")
    p_get.add_argument("--consolidated", action="store_true", help="Portfolio is consolidated")

    p_holdings = portfolios_subparsers.add_parser("holdings", help="List holdings for a portfolio")
    p_holdings.add_argument("id", type=int, help="Portfolio ID")
    p_holdings.add_argument("--consolidated", action="store_true", help="Consolidated view")

    p_perf = portfolios_subparsers.add_parser("performance", help="Get performance report")
    p_perf.add_argument("id", type=int, help="Portfolio ID")
    p_perf.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    p_perf.add_argument("--end-date", help="End date (YYYY-MM-DD)")
    p_perf.add_argument("--consolidated", action="store_true", help="Consolidated view")
    p_perf.add_argument("--include-sales", action="store_true", help="Include sales")
    p_perf.add_argument(
        "--grouping",
        choices=["country", "currency", "market", "portfolio", "sector_classification", "industry_classification", "investment_type", "ungrouped"],
        help="Group holdings by attribute",
    )

    p_chart = portfolios_subparsers.add_parser("chart", help="Get performance index chart data")
    p_chart.add_argument("id", type=int, help="Portfolio ID")
    p_chart.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    p_chart.add_argument("--end-date", help="End date (YYYY-MM-DD)")
    p_chart.add_argument("--consolidated", action="store_true", help="Consolidated view")
    p_chart.add_argument("--grouping", help="Group by attribute")
    p_chart.add_argument("--benchmark", help="Benchmark code (e.g., SPY.NYSE)")

    # -------------------------------------------------------------------------
    # Holdings commands
    # -------------------------------------------------------------------------
    holdings_parser = subparsers.add_parser("holdings", help="Holdings commands")
    holdings_subparsers = holdings_parser.add_subparsers(dest="holdings_command")

    holdings_subparsers.add_parser("list", help="List all holdings")

    h_get = holdings_subparsers.add_parser("get", help="Get a specific holding")
    h_get.add_argument("id", type=int, help="Holding ID")
    h_get.add_argument("--avg-price", action="store_true", help="Include average purchase price")
    h_get.add_argument("--cost-base", action="store_true", help="Include cost base")
    h_get.add_argument("--values-over-time", help="'true' or start date for values over time")

    h_update = holdings_subparsers.add_parser("update", help="Update holding DRP settings")
    h_update.add_argument("id", type=int, help="Holding ID")
    h_update.add_argument("--enable-drp", type=lambda x: x.lower() == "true", help="Enable DRP (true/false)")
    h_update.add_argument("--drp-mode", choices=["up", "down", "half", "down_track"], help="DRP mode")

    h_delete = holdings_subparsers.add_parser("delete", help="Delete a holding")
    h_delete.add_argument("id", type=int, help="Holding ID")

    # -------------------------------------------------------------------------
    # Custom Investments commands
    # -------------------------------------------------------------------------
    investments_parser = subparsers.add_parser("investments", help="Custom investments commands")
    investments_subparsers = investments_parser.add_subparsers(dest="investments_command")

    i_list = investments_subparsers.add_parser("list", help="List custom investments")
    i_list.add_argument("--portfolio-id", type=int, help="Filter by portfolio ID")

    i_get = investments_subparsers.add_parser("get", help="Get a custom investment")
    i_get.add_argument("id", type=int, help="Custom investment ID")

    i_create = investments_subparsers.add_parser("create", help="Create a custom investment")
    i_create.add_argument("--code", required=True, help="Investment code")
    i_create.add_argument("--name", required=True, help="Investment name")
    i_create.add_argument("--country", required=True, help="Country code (e.g., AU, NZ)")
    i_create.add_argument(
        "--type", required=True,
        choices=["ORDINARY", "WARRANT", "SHAREFUND", "PROPFUND", "PREFERENCE", "STAPLEDSEC", "OPTIONS", "RIGHTS", "MANAGED_FUND", "FIXED_INTEREST", "PIE"],
        help="Investment type",
    )
    i_create.add_argument("--portfolio-id", type=int, help="Portfolio ID")
    i_create.add_argument("--face-value", type=float, help="Face value (FIXED_INTEREST)")
    i_create.add_argument("--interest-rate", type=float, help="Interest rate (FIXED_INTEREST)")
    i_create.add_argument("--income-type", choices=["DIVIDEND", "INTEREST"], help="Income type (FIXED_INTEREST)")
    i_create.add_argument("--payment-frequency", choices=["ON_MATURITY", "YEARLY", "TWICE_YEARLY", "QUARTERLY", "MONTHLY"], help="Payment frequency")
    i_create.add_argument("--first-payment-date", help="First payment date YYYY-MM-DD")
    i_create.add_argument("--maturity-date", help="Maturity date YYYY-MM-DD")
    i_create.add_argument("--auto-calc-income", action="store_true", help="Auto-calculate income")

    i_update = investments_subparsers.add_parser("update", help="Update a custom investment")
    i_update.add_argument("id", type=int, help="Custom investment ID")
    i_update.add_argument("--code", help="Investment code")
    i_update.add_argument("--name", help="Investment name")
    i_update.add_argument("--portfolio-id", type=int, help="Portfolio ID")
    i_update.add_argument("--face-value", type=float, help="Face value")
    i_update.add_argument("--interest-rate", type=float, help="Interest rate")
    i_update.add_argument("--income-type", choices=["DIVIDEND", "INTEREST"], help="Income type")
    i_update.add_argument("--payment-frequency", choices=["ON_MATURITY", "YEARLY", "TWICE_YEARLY", "QUARTERLY", "MONTHLY"], help="Payment frequency")
    i_update.add_argument("--first-payment-date", help="First payment date YYYY-MM-DD")
    i_update.add_argument("--maturity-date", help="Maturity date YYYY-MM-DD")
    i_update.add_argument("--auto-calc-income", type=lambda x: x.lower() == "true", help="Auto-calculate income (true/false)")

    i_delete = investments_subparsers.add_parser("delete", help="Delete a custom investment")
    i_delete.add_argument("id", type=int, help="Custom investment ID")

    # -------------------------------------------------------------------------
    # Prices commands
    # -------------------------------------------------------------------------
    prices_parser = subparsers.add_parser("prices", help="Custom investment prices commands")
    prices_subparsers = prices_parser.add_subparsers(dest="prices_command")

    pr_list = prices_subparsers.add_parser("list", help="List prices for a custom investment")
    pr_list.add_argument("instrument_id", type=int, help="Custom investment instrument ID")
    pr_list.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    pr_list.add_argument("--end-date", help="End date (YYYY-MM-DD)")

    pr_create = prices_subparsers.add_parser("create", help="Create a price entry")
    pr_create.add_argument("instrument_id", type=int, help="Custom investment instrument ID")
    pr_create.add_argument("--price", type=float, required=True, help="Price value")
    pr_create.add_argument("--date", required=True, help="Price date (YYYY-MM-DD)")

    pr_update = prices_subparsers.add_parser("update", help="Update a price entry")
    pr_update.add_argument("id", type=int, help="Price ID")
    pr_update.add_argument("--price", type=float, help="Price value")
    pr_update.add_argument("--date", help="Price date (YYYY-MM-DD)")

    pr_delete = prices_subparsers.add_parser("delete", help="Delete a price entry")
    pr_delete.add_argument("id", type=int, help="Price ID")

    # -------------------------------------------------------------------------
    # Coupon Rates commands
    # -------------------------------------------------------------------------
    coupon_parser = subparsers.add_parser("coupon-rates", help="Coupon rates commands")
    coupon_subparsers = coupon_parser.add_subparsers(dest="coupon_command")

    cr_list = coupon_subparsers.add_parser("list", help="List coupon rates for a custom investment")
    cr_list.add_argument("instrument_id", type=int, help="Custom investment instrument ID")
    cr_list.add_argument("--start-date", help="Start date (YYYY-MM-DD)")
    cr_list.add_argument("--end-date", help="End date (YYYY-MM-DD)")

    cr_create = coupon_subparsers.add_parser("create", help="Create a coupon rate")
    cr_create.add_argument("instrument_id", type=int, help="Custom investment instrument ID")
    cr_create.add_argument("--rate", type=float, required=True, help="Interest rate percentage")
    cr_create.add_argument("--date", required=True, help="Effective date (YYYY-MM-DD)")

    cr_update = coupon_subparsers.add_parser("update", help="Update a coupon rate")
    cr_update.add_argument("id", type=int, help="Coupon rate ID")
    cr_update.add_argument("--rate", type=float, help="Interest rate percentage")
    cr_update.add_argument("--date", help="Effective date (YYYY-MM-DD)")

    cr_delete = coupon_subparsers.add_parser("delete", help="Delete a coupon rate")
    cr_delete.add_argument("id", type=int, help="Coupon rate ID")

    # -------------------------------------------------------------------------
    # Trades commands
    # -------------------------------------------------------------------------
    trades_parser = subparsers.add_parser("trades", help="Trade commands")
    trades_subparsers = trades_parser.add_subparsers(dest="trades_command")

    tr_create = trades_subparsers.add_parser("create", help="Create a trade")
    tr_create.add_argument("portfolio_id", type=int, help="Portfolio ID")
    tr_create.add_argument("--symbol", required=True, help="Instrument symbol/code")
    tr_create.add_argument("--market", required=True, help="Market code (e.g., NYSE, ASX)")
    tr_create.add_argument("--date", required=True, help="Trade date (YYYY-MM-DD)")
    tr_create.add_argument("--quantity", type=float, required=True, help="Number of units")
    tr_create.add_argument("--price", type=float, required=True, help="Price per unit")
    tr_create.add_argument("--type", default="BUY", choices=["BUY", "SELL", "SPLIT", "BONUS", "CONSOLD", "CANCEL", "CAPITAL_RETURN", "OPENING_BALANCE"], help="Transaction type")
    tr_create.add_argument("--brokerage", type=float, help="Brokerage/commission amount")
    tr_create.add_argument("--comments", help="Comments")

    tr_get = trades_subparsers.add_parser("get", help="Get a trade")
    tr_get.add_argument("id", type=int, help="Trade ID")

    tr_update = trades_subparsers.add_parser("update", help="Update a trade")
    tr_update.add_argument("id", type=int, help="Trade ID")
    tr_update.add_argument("--date", help="Trade date (YYYY-MM-DD)")
    tr_update.add_argument("--quantity", type=float, help="Number of units")
    tr_update.add_argument("--price", type=float, help="Price per unit")
    tr_update.add_argument("--brokerage", type=float, help="Brokerage amount")
    tr_update.add_argument("--comments", help="Comments")

    tr_delete = trades_subparsers.add_parser("delete", help="Delete a trade")
    tr_delete.add_argument("id", type=int, help="Trade ID")

    # -------------------------------------------------------------------------
    # Countries command
    # -------------------------------------------------------------------------
    countries_parser = subparsers.add_parser("countries", help="List country definitions")
    countries_parser.add_argument("--supported", action="store_true", help="Only show supported countries")
    countries_parser.add_argument("--unsupported", action="store_true", help="Only show unsupported countries")

    return parser


def main() -> int:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    try:
        # Auth commands
        if args.command == "auth":
            if args.auth_command == "login" or args.auth_command is None:
                return cmd_auth(args)
            elif args.auth_command == "status":
                return cmd_auth_status(args)
            elif args.auth_command == "clear":
                return cmd_auth_clear(args)

        # Portfolios commands
        elif args.command == "portfolios":
            if args.portfolios_command == "list" or args.portfolios_command is None:
                return cmd_portfolios_list(args)
            elif args.portfolios_command == "get":
                return cmd_portfolios_get(args)
            elif args.portfolios_command == "holdings":
                return cmd_portfolios_holdings(args)
            elif args.portfolios_command == "performance":
                return cmd_portfolios_performance(args)
            elif args.portfolios_command == "chart":
                return cmd_portfolios_chart(args)

        # Holdings commands
        elif args.command == "holdings":
            if args.holdings_command == "list" or args.holdings_command is None:
                return cmd_holdings_list(args)
            elif args.holdings_command == "get":
                return cmd_holdings_get(args)
            elif args.holdings_command == "update":
                return cmd_holdings_update(args)
            elif args.holdings_command == "delete":
                return cmd_holdings_delete(args)

        # Investments commands
        elif args.command == "investments":
            if args.investments_command == "list" or args.investments_command is None:
                return cmd_investments_list(args)
            elif args.investments_command == "get":
                return cmd_investments_get(args)
            elif args.investments_command == "create":
                return cmd_investments_create(args)
            elif args.investments_command == "update":
                return cmd_investments_update(args)
            elif args.investments_command == "delete":
                return cmd_investments_delete(args)

        # Prices commands
        elif args.command == "prices":
            if args.prices_command == "list":
                return cmd_prices_list(args)
            elif args.prices_command == "create":
                return cmd_prices_create(args)
            elif args.prices_command == "update":
                return cmd_prices_update(args)
            elif args.prices_command == "delete":
                return cmd_prices_delete(args)

        # Coupon rates commands
        elif args.command == "coupon-rates":
            if args.coupon_command == "list":
                return cmd_coupon_rates_list(args)
            elif args.coupon_command == "create":
                return cmd_coupon_rates_create(args)
            elif args.coupon_command == "update":
                return cmd_coupon_rates_update(args)
            elif args.coupon_command == "delete":
                return cmd_coupon_rates_delete(args)

        # Trades commands
        elif args.command == "trades":
            if args.trades_command == "create":
                return cmd_trades_create(args)
            elif args.trades_command == "get":
                return cmd_trades_get(args)
            elif args.trades_command == "update":
                return cmd_trades_update(args)
            elif args.trades_command == "delete":
                return cmd_trades_delete(args)

        # Countries command
        elif args.command == "countries":
            return cmd_countries(args)

        parser.print_help()
        return 0

    except WritesDisabledError as e:
        print(json.dumps({"error": str(e), "hint": "export SHARESIGHT_ALLOW_WRITES=true"}), file=sys.stderr)
        return 1
    except APIError as e:
        print(json.dumps({"error": e.message, "status_code": e.status_code}), file=sys.stderr)
        return 1
    except ValueError as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        return 1
    except Exception as e:
        print(json.dumps({"error": str(e)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### sharesight/client.py

```python
"""HTTP client for Sharesight API with automatic token management."""

from typing import Any, Optional

import httpx

from .auth import get_token, clear_token

BASE_URL = "https://api.sharesight.com/api/v3"
BASE_URL_V2 = "https://api.sharesight.com/api/v2"


class SharesightClient:
    """HTTP client for the Sharesight API."""

    def __init__(self):
        self._client: Optional[httpx.Client] = None

    def _get_client(self) -> httpx.Client:
        """Get or create the HTTP client."""
        if self._client is None:
            self._client = httpx.Client(
                base_url=BASE_URL,
                timeout=30.0,
            )
        return self._client

    def _get_headers(self) -> dict[str, str]:
        """Get request headers with current access token."""
        token = get_token()
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def _request(
        self,
        method: str,
        path: str,
        params: Optional[dict[str, Any]] = None,
        json_data: Optional[dict[str, Any]] = None,
        retry_on_401: bool = True,
    ) -> dict[str, Any]:
        """Make an authenticated request to the API.

        Args:
            method: HTTP method (GET, POST, etc.)
            path: API path (e.g., "/portfolios")
            params: Query parameters
            json_data: JSON body data
            retry_on_401: Whether to retry with fresh token on 401

        Returns:
            JSON response data
        """
        client = self._get_client()
        headers = self._get_headers()

        response = client.request(
            method=method,
            url=path,
            params=params,
            json=json_data,
            headers=headers,
        )

        # Handle 401 by refreshing token and retrying once
        if response.status_code == 401 and retry_on_401:
            clear_token()
            headers = self._get_headers()
            response = client.request(
                method=method,
                url=path,
                params=params,
                json=json_data,
                headers=headers,
            )

        if response.status_code >= 400:
            error_detail = response.text
            try:
                error_json = response.json()
                if "reason" in error_json:
                    error_detail = error_json["reason"]
                elif "error" in error_json:
                    error_detail = error_json["error"]
            except Exception:
                pass
            raise APIError(response.status_code, error_detail)

        return response.json()

    def _request_v2(
        self,
        method: str,
        path: str,
        params: Optional[dict[str, Any]] = None,
        json_data: Optional[dict[str, Any]] = None,
        retry_on_401: bool = True,
    ) -> dict[str, Any]:
        """Make an authenticated request to the v2 API."""
        headers = self._get_headers()

        # Use v2 base URL directly
        url = BASE_URL_V2 + path

        response = httpx.request(
            method=method,
            url=url,
            params=params,
            json=json_data,
            headers=headers,
            timeout=30.0,
        )

        # Handle 401 by refreshing token and retrying once
        if response.status_code == 401 and retry_on_401:
            clear_token()
            headers = self._get_headers()
            response = httpx.request(
                method=method,
                url=url,
                params=params,
                json=json_data,
                headers=headers,
                timeout=30.0,
            )

        if response.status_code >= 400:
            error_detail = response.text
            try:
                error_json = response.json()
                if "reason" in error_json:
                    error_detail = error_json["reason"]
                elif "error" in error_json:
                    error_detail = error_json["error"]
            except Exception:
                pass
            raise APIError(response.status_code, error_detail)

        return response.json()

    def get(self, path: str, params: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        """Make a GET request."""
        return self._request("GET", path, params=params)

    def post(
        self, path: str, json_data: Optional[dict[str, Any]] = None, params: Optional[dict[str, Any]] = None
    ) -> dict[str, Any]:
        """Make a POST request."""
        return self._request("POST", path, params=params, json_data=json_data)

    def post_v2(
        self, path: str, json_data: Optional[dict[str, Any]] = None, params: Optional[dict[str, Any]] = None
    ) -> dict[str, Any]:
        """Make a POST request to v2 API."""
        return self._request_v2("POST", path, params=params, json_data=json_data)

    def put(
        self, path: str, json_data: Optional[dict[str, Any]] = None, params: Optional[dict[str, Any]] = None
    ) -> dict[str, Any]:
        """Make a PUT request."""
        return self._request("PUT", path, params=params, json_data=json_data)

    def delete(self, path: str, params: Optional[dict[str, Any]] = None) -> dict[str, Any]:
        """Make a DELETE request."""
        return self._request("DELETE", path, params=params)

    def close(self) -> None:
        """Close the HTTP client."""
        if self._client:
            self._client.close()
            self._client = None

    def __enter__(self) -> "SharesightClient":
        return self

    def __exit__(self, *args) -> None:
        self.close()


class APIError(Exception):
    """API error with status code and message."""

    def __init__(self, status_code: int, message: str):
        self.status_code = status_code
        self.message = message
        super().__init__(f"API Error {status_code}: {message}")
```

