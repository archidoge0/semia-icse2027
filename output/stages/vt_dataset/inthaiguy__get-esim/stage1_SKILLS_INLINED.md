# Get eSIM Skill

Purchase eSIM data packages using USDC on Base Mainnet (or testnet for testing) via the x402 protocol.

## Description

This skill enables AI agents to purchase eSIM data packages for users. It uses the x402 payment protocol to pay with USDC on Base Mainnet (default) or Base Sepolia testnet (for testing), then delivers the eSIM installation page.

**Default Network**: Base Mainnet (production - real eSIMs)
**Test Network**: Base Sepolia (testing - mock eSIMs)

## Prerequisites

- A wallet skill or USDC-capable wallet on Base (Mainnet or Sepolia)
- USDC balance for purchases
- ETH for gas (if using `transfer` scheme)

Suggested wallets: Coinbase Agentic Wallet, any x402-compatible wallet, or any wallet that supports Base USDC transfers.

## Network Selection

By default, purchases happen on **Base Mainnet** (real eSIMs). For testing, explicitly specify the testnet network.

### When to Use Each Network

| Network | Use Case | eSIM Type |
|---------|----------|-----------|
| **Base Mainnet** (default) | Production purchases | Real eSIMs |
| **Base Sepolia** | Development/testing | Mock eSIMs |

### Specifying Network

The user can indicate their preference by:
- Saying "testnet", "testing", "mock", or "demo" → Use Sepolia testnet
- Not specifying, or saying "mainnet", "production", "real" → Use Base mainnet (default)

## Invocation

Use this skill when a user:
- Asks for an eSIM or mobile data
- Needs cellular data for travel
- Wants to buy a data plan for a specific country
- Mentions needing connectivity abroad
- Requests "test" or "mock" eSIM for development

## Important: Transaction Timing

Crypto and eSIM transactions are NOT instant. Expect:
- **USDC transfer**: 5-15 seconds for on-chain confirmation
- **Purchase completion**: Additional 3-30 seconds for API to verify the transaction on-chain
- **Total purchase flow**: Can take 30-60 seconds from payment initiation to eSIM delivery

Inform the user that the purchase is processing and to wait for confirmation.

## Workflow

1. **Determine network**: Ask or detect if user wants mainnet (real) or testnet (testing)
2. **Discover needs**: Ask which country they need data for
3. **Search packages**: Query esimqr.link for available packages
4. **Present options**: Show available data plans with prices
5. **Get selection**: User picks a package
6. **Confirm purchase**: Show price, network (mainnet/testnet), and wallet balance, get confirmation
7. **Execute x402 flow**:
   - POST to /api/agent/purchase (mainnet) or /api/agent-testnet/purchase (testnet) → receive 402 with payment details
   - Pay using your wallet
   - Retry POST with payment proof header
8. **Deliver eSIM**: Return the `esimPageUrl` - a user-friendly page with QR code and install buttons

## Example Conversation

### Mainnet (Real eSIM)
```
User: I need an eSIM for my trip to USA

Agent: I can help you get an eSIM! This will be a real eSIM on Base Mainnet.

[Agent searches packages]

I found these options for USA:
- US_100MB_7: 100MB / 7 Days - $0.50
- US_1_7: 1GB / 7 Days - $1.18
- US_3_7: 3GB / 7 Days - $2.50
- US_5_30: 5GB / 30 Days - $4.42

Which package would you like?

User: 1GB 7 days

Agent: The US 1GB 7-Day plan costs $1.18 USDC on Base Mainnet.

My wallet balance: $30.00 USDC

Shall I purchase this eSIM now?

User: Yes

Agent: Initiating purchase on Base Mainnet...

✓ Payment sent: 1.18 USDC
✓ Transaction: 0xabc123...

Your eSIM is ready! Install it here:
https://esimqr.link/web3/esim/agent_1707184523_abc123
```

### Testnet (Mock eSIM for Testing)
```
User: Get me a test eSIM for USA

Agent: I'll get you a test eSIM on Base Sepolia testnet (mock eSIM for testing).

[Agent searches packages on testnet]

I found test packages for USA:
- US_1_7: 1GB / 7 Days - $1.18 (testnet)
- US_5_30: 5GB / 30 Days - $4.42 (testnet)

Which would you like?

User: 1GB

Agent: The US 1GB 7-Day test plan costs $1.18 testnet USDC.

My wallet balance: 10.00 testnet USDC

Shall I purchase this test eSIM?

User: Yes

Agent: Initiating testnet purchase...

✓ Test payment sent: 1.18 USDC
✓ Transaction: 0xdef456...

Your mock eSIM is ready! (For testing only):
https://esimqr.link/web3/esim/mockagent_1707184523_abc123
```

## API Endpoints

Base URL: `https://esimqr.link`

### Mainnet Endpoints (Production)
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/agent/quote` | GET | Get price quote |
| `/api/agent/purchase` | POST | Initiate/complete purchase |
| `/api/agent/esim/{id}` | GET | Get eSIM status |

### Testnet Endpoints (Testing)
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/agent-testnet/quote` | GET | Get price quote |
| `/api/agent-testnet/purchase` | POST | Initiate/complete purchase |
| `/api/agent-testnet/esim/{id}` | GET | Get eSIM status |

### Shared Endpoints (Both Networks)
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/web3/packages?q={country}` | GET | Search packages (works for both) |

### Rate Limiting

- **Limit**: 10 requests per minute per IP
- **Response**: HTTP 429 with `Retry-After` header
- Handle rate limits gracefully by respecting the `Retry-After` value

## Network Configuration

### Base Mainnet (Default)
| Parameter | Value |
|-----------|-------|
| Network | Base Mainnet |
| Chain ID | 8453 |
| CAIP-2 | eip155:8453 |
| USDC Token | `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` |
| USDC Decimals | 6 |

### Base Sepolia (Testnet)
| Parameter | Value |
|-----------|-------|
| Network | Base Sepolia (testnet) |
| Chain ID | 84532 |
| CAIP-2 | eip155:84532 |
| USDC Token | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` |
| USDC Decimals | 6 |

**Note**: Payment wallet addresses are returned dynamically by the API in quote and 402 responses. Do not hardcode payment addresses.

## Payment Schemes (x402)

The 402 response offers two payment options in the `accepts` array. Choose based on your wallet capabilities:

| Scheme | Header | Wallet Requirements | Gas |
|--------|--------|---------------------|-----|
| `exact` | `PAYMENT-SIGNATURE` | EIP-3009 signing (Circle, x402 SDK) | Gasless |
| `transfer` | `X-PAYMENT` | Standard USDC transfer | You pay gas |

### Which Scheme to Use

- **Use `exact` if**: Your wallet supports EIP-3009 `transferWithAuthorization` signing (Circle wallets, x402-compatible SDKs). Benefits: gasless - the facilitator broadcasts for you.

- **Use `transfer` if**: Your wallet can do standard USDC transfers but doesn't support EIP-3009. Works with any wallet that supports Base. You pay gas fees.

- **Not sure?**: The `transfer` scheme works with any USDC-capable wallet.

### Exact Scheme Flow (gasless):
1. POST `/api/agent/purchase` (mainnet) or `/api/agent-testnet/purchase` (testnet) → receive 402 with EIP-3009 parameters
2. Sign a `transferWithAuthorization` message (no on-chain tx needed)
3. Retry POST with header: `PAYMENT-SIGNATURE: <base64-encoded-payload>`
4. Facilitator broadcasts the transaction for you

### Transfer Scheme Flow:
1. POST `/api/agent/purchase` (mainnet) or `/api/agent-testnet/purchase` (testnet) → receive 402 with payment details
2. Transfer USDC on-chain to `payTo` address (on the correct network!)
3. Retry POST with header: `X-PAYMENT: txHash=0x...,nonce=...`

## API Response Examples

### Search Packages
```json
GET /api/web3/packages?q=US

{
  "packages": [
    {"packageCode": "US_1_7", "name": "United States 1GB 7Days", ...}
  ]
}
```

### Quote (Mainnet)
```json
GET /api/agent/quote?packageCode=US_1_7

{
  "packageCode": "PHAJHEAYP",
  "slug": "US_1_7",
  "planName": "United States 1GB 7Days",
  "usdcAmount": "1.18",
  "paymentDetails": {
    "recipient": "<payment-address-from-api>",
    "chainId": 8453,
    "network": "eip155:8453"
  }
}
```

### Quote (Testnet)
```json
GET /api/agent-testnet/quote?packageCode=US_1_7

{
  "packageCode": "PHAJHEAYP",
  "slug": "US_1_7",
  "planName": "United States 1GB 7Days",
  "usdcAmount": "1.18",
  "paymentDetails": {
    "recipient": "<payment-address-from-api>",
    "chainId": 84532,
    "network": "eip155:84532"
  },
  "isTestnet": true
}
```

### 402 Payment Required
```json
POST /api/agent/purchase
Body: {"packageCode": "US_1_7"}

{
  "x402Version": 2,
  "accepts": [
    {"scheme": "exact", ...},
    {"scheme": "transfer", "amount": "1180000", "payTo": "<payment-address-from-api>", "extra": {"nonce": "abc123"}}
  ]
}
```

**Important**: Always use the `payTo` address from the 402 response. Never hardcode payment addresses.

### Purchase Success
```json
POST /api/agent/purchase
Headers: X-PAYMENT: txHash=0x...,nonce=abc123
Body: {"packageCode": "US_1_7"}

{
  "success": true,
  "esimId": "agent_1707184523_abc123",
  "esimPageUrl": "https://esimqr.link/web3/esim/agent_1707184523_abc123",
  "esimDetails": {
    "iccid": "8901234...",
    "activationCode": "LPA:1$..."
  }
}
```

## Status Values

- `pending` - Order created, awaiting provisioning
- `processing` - eSIM being provisioned
- `ready` - eSIM ready for installation
- `activated` - eSIM installed on device
- `failed` - Order failed (contact support)
- `cancelled` - Mock eSIM auto-cancelled (testnet only)

## Documentation

- **Mainnet**: https://esimqr.link/api/agent/docs
- **Testnet**: https://esimqr.link/api/agent-testnet/docs
- **Landing**: https://esimqr.link/agents

## Files

- `esim_api.py` - API client for esimqr.link (supports both mainnet and testnet)

## Dependencies

```
requests>=2.28.0
```

## Hackathon Submission

- **Track**: Agentic Commerce
- **Protocol**: x402 (HTTP 402 Payment Required)
- **Networks**: Base Mainnet (production), Base Sepolia (testing)
- **Payment**: USDC

Submitted to: https://www.moltbook.com/m/usdc

## [Additional Markdown]

### README.md

# Get eSIM

Purchase eSIM data packages using USDC on Base via the x402 protocol.

## Prerequisites

- A wallet skill or USDC-capable wallet on Base (Mainnet or Sepolia)
- USDC balance for purchases
- ETH for gas (if using `transfer` scheme)

Suggested wallets: Coinbase Agentic Wallet, any x402-compatible wallet, or any wallet that supports Base USDC transfers.

## Quick Start

1. Search for packages by country
2. Get a quote for your selected package
3. Pay with USDC (your wallet handles the transfer)
4. Receive your eSIM installation link

## Usage

Requires a wallet that supports Base/Base Sepolia with USDC.

See [SKILL.md](SKILL.md) for full API documentation and payment flow details.

## API

Base URL: `https://esimqr.link`

| Endpoint | Description |
|----------|-------------|
| `GET /api/web3/packages?q={country}` | Search packages |
| `GET /api/agent/quote?packageCode={code}` | Get price |
| `POST /api/agent/purchase` | Purchase (x402 flow) |

**Rate Limit**: 10 requests/minute per IP. Handle 429 responses with `Retry-After` header.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "inthaiguy",
  "slug": "get-esim",
  "displayName": "Buy a travel eSIM - via x402 USDC Base Wallet",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770940606295,
    "commit": "https://github.com/openclaw/skills/commit/ac3e1f30cfc55ae9e998f1f4efe25deb82100116"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770577230542,
      "commit": "https://github.com/openclaw/skills/commit/5ae043a4eeb42badfeb6d8432eb8c3b86e6b8c52"
    }
  ]
}
```

### esim_api.py

```python
"""
API client for esimqr.link eSIM procurement.
Handles package search, quotes, and x402 purchase flow on Base Mainnet or Sepolia Testnet.
"""

import requests
from dataclasses import dataclass
from typing import Optional, List, Literal

BASE_URL = "https://esimqr.link"

# Network Configuration
# Note: Payment wallet addresses are returned dynamically by the API - do not hardcode them
NETWORK_CONFIG = {
    "mainnet": {
        "name": "Base Mainnet",
        "chain_id": 8453,
        "caip2": "eip155:8453",
        "usdc_token": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
        "api_prefix": "/api/agent",  # /api/agent/quote, /api/agent/purchase, etc.
        "real_esim": True,
    },
    "testnet": {
        "name": "Base Sepolia",
        "chain_id": 84532,
        "caip2": "eip155:84532",
        "usdc_token": "0x036CbD53842c5426634e7929541eC2318f3dCF7e",
        "api_prefix": "/api/agent-testnet",  # /api/agent-testnet/quote, etc.
        "real_esim": False,
    }
}


@dataclass
class Package:
    """eSIM package details."""
    code: str
    name: str
    data: str
    duration: str
    country: str
    price_usd: Optional[float] = None


@dataclass
class Quote:
    """Price quote for a package."""
    package_code: str
    price_usdc: float
    price_raw: int  # Amount in smallest units
    network: str  # "mainnet" or "testnet"


@dataclass
class PaymentRequired:
    """402 Payment Required response details."""
    nonce: str
    amount_raw: int
    amount_usdc: float
    pay_to: str
    asset: str
    network: str  # CAIP-2 network identifier
    chain_id: int


@dataclass
class PurchaseResult:
    """Successful purchase result."""
    esim_id: str
    iccid: str
    activation_code: str
    esim_page_url: str  # User-friendly page with QR code and install instructions
    status_url: str
    is_testnet: bool


class ESIMApiError(Exception):
    """API error with status code."""
    def __init__(self, message: str, status_code: int = None, response: dict = None):
        super().__init__(message)
        self.status_code = status_code
        self.response = response


class ESIMApi:
    """Client for esimqr.link API. Supports Base Mainnet (production) and Base Sepolia (testing)."""

    def __init__(self, network: Literal["mainnet", "testnet"] = "mainnet"):
        """
        Initialize API client.

        Args:
            network: "mainnet" for real eSIMs (default), "testnet" for mock/testing eSIMs
        """
        self.network = network
        self.config = NETWORK_CONFIG[network]
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "ESIMAgent/1.0",
            "Accept": "application/json",
        })

    def _get_api_url(self, endpoint: str) -> str:
        """Build full API URL based on network."""
        prefix = self.config["api_prefix"]
        # endpoint should start with /
        if not endpoint.startswith("/"):
            endpoint = f"/{endpoint}"
        return f"{BASE_URL}{prefix}{endpoint}"

    def search_packages(self, country: str) -> List[Package]:
        """
        Search for eSIM packages by country.
        Works for both mainnet and testnet (packages are the same).

        Args:
            country: Country name or code (e.g., "US", "USA", "United States")

        Returns:
            List of available packages
        """
        url = f"{BASE_URL}/api/web3/packages"
        response = self.session.get(url, params={"q": country})

        if response.status_code != 200:
            raise ESIMApiError(
                f"Failed to search packages: {response.text}",
                status_code=response.status_code
            )

        data = response.json()
        packages = []

        for pkg in data.get("packages", data if isinstance(data, list) else []):
            packages.append(Package(
                code=pkg.get("packageCode", pkg.get("code", "")),
                name=pkg.get("name", ""),
                data=pkg.get("data", pkg.get("dataAmount", "")),
                duration=pkg.get("duration", pkg.get("validity", "")),
                country=pkg.get("country", country),
                price_usd=pkg.get("price", pkg.get("priceUsd")),
            ))

        return packages

    def get_quote(self, package_code: str) -> Quote:
        """
        Get price quote for a package on the configured network.

        Args:
            package_code: Package code (e.g., "US_1_7")

        Returns:
            Quote with price details
        """
        url = self._get_api_url("/quote")
        response = self.session.get(url, params={"packageCode": package_code})

        if response.status_code != 200:
            raise ESIMApiError(
                f"Failed to get quote: {response.text}",
                status_code=response.status_code
            )

        data = response.json()

        # Handle different response formats
        usdc_amount = data.get("usdcAmount", data.get("priceUsdc", data.get("price", "0")))
        if isinstance(usdc_amount, str):
            price_usdc = float(usdc_amount)
        else:
            price_usdc = float(usdc_amount)

        # Calculate raw amount (multiply by 10^6 for USDC decimals)
        price_raw = int(price_usdc * 1_000_000)

        # Detect network from response if available
        detected_network = self.network
        if data.get("isTestnet") or data.get("network") == "eip155:84532":
            detected_network = "testnet"

        return Quote(
            package_code=data.get("packageCode", package_code),
            price_usdc=price_usdc,
            price_raw=price_raw,
            network=detected_network,
        )

    def initiate_purchase(self, package_code: str) -> PaymentRequired:
        """
        Initiate purchase on the configured network - expects 402 Payment Required response.

        Args:
            package_code: Package code to purchase

        Returns:
            PaymentRequired with payment details
        """
        url = self._get_api_url("/purchase")
        response = self.session.post(url, json={"packageCode": package_code})

        if response.status_code != 402:
            if response.status_code == 200:
                # Might be free or already paid
                raise ESIMApiError(
                    "Unexpected success - expected 402",
                    status_code=200,
                    response=response.json()
                )
            raise ESIMApiError(
                f"Unexpected response: {response.text}",
                status_code=response.status_code
            )

        data = response.json()

        # Parse x402 response - find the "transfer" scheme
        accepts_list = data.get("accepts", [])
        accepts = None
        for scheme in accepts_list:
            if scheme.get("scheme") == "transfer":
                accepts = scheme
                break

        # Fallback to first scheme if transfer not found
        if accepts is None:
            accepts = accepts_list[0] if accepts_list else {}

        extra = accepts.get("extra", {})

        amount_raw = accepts.get("amount", 0)
        if isinstance(amount_raw, str):
            amount_raw = int(amount_raw)

        # Get network info from response
        network = accepts.get("network", self.config["caip2"])
        chain_id = accepts.get("extra", {}).get("chainId", self.config["chain_id"])

        return PaymentRequired(
            nonce=extra.get("nonce", ""),
            amount_raw=amount_raw,
            amount_usdc=amount_raw / 1_000_000,
            pay_to=accepts.get("payTo", ""),
            asset=accepts.get("asset", ""),
            network=network,
            chain_id=chain_id,
        )

    def complete_purchase(self, package_code: str, tx_hash: str, nonce: str) -> PurchaseResult:
        """
        Complete purchase with payment proof on the configured network.

        Args:
            package_code: Package code being purchased
            tx_hash: Transaction hash of USDC payment
            nonce: Nonce from 402 response

        Returns:
            PurchaseResult with eSIM details
        """
        url = self._get_api_url("/purchase")

        # Ensure tx_hash has 0x prefix
        if not tx_hash.startswith("0x"):
            tx_hash = f"0x{tx_hash}"

        headers = {
            "X-PAYMENT": f"txHash={tx_hash},nonce={nonce}"
        }

        response = self.session.post(
            url,
            json={"packageCode": package_code},
            headers=headers
        )

        if response.status_code != 200:
            raise ESIMApiError(
                f"Purchase failed: {response.text}",
                status_code=response.status_code,
                response=response.json() if response.text else None
            )

        data = response.json()

        esim_id = data.get("esimId", "")
        esim_details = data.get("esimDetails", {})

        # Detect if this is testnet from response
        is_testnet = data.get("isTestnet", False) or self.network == "testnet"

        return PurchaseResult(
            esim_id=esim_id,
            iccid=esim_details.get("iccid", ""),
            activation_code=esim_details.get("activationCode", ""),
            esim_page_url=data.get("esimPageUrl", f"{BASE_URL}/web3/esim/{esim_id}"),
            status_url=data.get("statusUrl", f"{self.config['api_prefix']}/esim/{esim_id}"),
            is_testnet=is_testnet,
        )

    def get_esim_status(self, esim_id: str) -> dict:
        """
        Get status of an eSIM on the configured network.

        Args:
            esim_id: eSIM ID from purchase

        Returns:
            Status dictionary
        """
        url = self._get_api_url(f"/esim/{esim_id}")
        response = self.session.get(url)

        if response.status_code != 200:
            raise ESIMApiError(
                f"Failed to get eSIM status: {response.text}",
                status_code=response.status_code
            )

        return response.json()

    def get_network_info(self) -> dict:
        """Get information about the configured network."""
        return {
            "network": self.network,
            **self.config
        }


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage:")
        print("  python esim_api.py search <country> [mainnet|testnet]  - Search packages")
        print("  python esim_api.py quote <code> [mainnet|testnet]      - Get price quote")
        print("  python esim_api.py network [mainnet|testnet]           - Show network config")
        print("")
        print("Examples:")
        print("  python esim_api.py search US mainnet     # Search on mainnet (default)")
        print("  python esim_api.py search US testnet     # Search on testnet")
        print("  python esim_api.py quote US_1_7 mainnet  # Get quote on mainnet")
        sys.exit(1)

    command = sys.argv[1]

    # Determine network from args (default to mainnet)
    network = "mainnet"
    if len(sys.argv) > 3:
        network_arg = sys.argv[-1].lower()
        if network_arg in ("mainnet", "testnet"):
            network = network_arg

    api = ESIMApi(network=network)

    if command == "search" and len(sys.argv) > 2:
        country = sys.argv[2]
        print(f"Searching packages for: {country} on {network}")
        packages = api.search_packages(country)
        for pkg in packages:
            price_str = f"${pkg.price_usd:.2f}" if pkg.price_usd else "Quote required"
            esim_type = "(test)" if network == "testnet" else ""
            print(f"  {pkg.code}: {pkg.name} - {pkg.data} / {pkg.duration} - {price_str} {esim_type}")

    elif command == "quote" and len(sys.argv) > 2:
        code = sys.argv[2]
        print(f"Getting quote for: {code} on {network}")
        quote = api.get_quote(code)
        network_label = "Mainnet" if quote.network == "mainnet" else "Testnet"
        print(f"  Price: ${quote.price_usdc:.2f} USDC ({network_label})")
        print(f"  Raw amount: {quote.price_raw}")

    elif command == "network":
        info = api.get_network_info()
        print(f"Network Configuration: {info['name']}")
        print(f"  Chain ID: {info['chain_id']}")
        print(f"  CAIP-2: {info['caip2']}")
        print(f"  USDC Token: {info['usdc_token']}")
        print(f"  API Prefix: {info['api_prefix']}")
        print(f"  Real eSIM: {info['real_esim']}")
        print(f"  Payment Wallet: (returned by API in quote/402 response)")

    else:
        print(f"Unknown command: {command}")
```

### requirements.txt

```text
requests>=2.28.0
```

