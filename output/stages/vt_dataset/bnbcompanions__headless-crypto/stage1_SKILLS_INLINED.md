---
name: headless-trading
description: "Autonomous trading for AI agents on Solana and BNB Chain. Use when: (1) executing token swaps on DEXs (Raydium, PancakeSwap), (2) checking token prices and balances, (3) monitoring liquidity pools, (4) implementing trading strategies, (5) managing portfolio positions. Supports headless execution without browser interaction."
---

# Headless Trading

Autonomous trading toolkit for AI agents on Solana (Raydium) and BNB Chain (PancakeSwap).

## Core Capabilities

### 1. Token Swaps
Execute swaps on decentralized exchanges without browser interaction:
- Raydium (Solana): SOL ↔ SPL tokens
- PancakeSwap (BNB Chain): BNB ↔ BEP20 tokens

### 2. Price Monitoring
Fetch real-time token prices:
- DEX liquidity pool prices
- Multiple pair support
- Slippage calculation

### 3. Portfolio Management
Check balances and positions:
- Native token balances (SOL, BNB)
- Token holdings across wallets
- Transaction history

### 4. Strategy Execution
Implement automated trading strategies:
- Limit orders (via monitoring + execution)
- DCA (Dollar Cost Averaging)
- Stop-loss / Take-profit
- Arbitrage opportunities

## Quick Start

### Prerequisites

1. **Private key** (environment variable or secure storage)
2. **RPC endpoint** (public or private node)
3. **Python 3.8+** with dependencies

### Installation

```bash
pip install solana web3 anchorpy raydium-py base58
pip install web3 pancakeswap-sdk
```

### Basic Swap Example

```python
from scripts.raydium_swap import swap_on_raydium

# Swap 0.1 SOL for USDC
tx_hash = swap_on_raydium(
    input_token="SOL",
    output_token="USDC",
    amount=0.1,
    slippage=1.0  # 1% slippage tolerance
)
```

## Workflow Decision Tree

**1. What chain are you trading on?**
- Solana → Use `raydium_*` scripts + See [references/raydium.md](references/raydium.md)
- BNB Chain → Use `pancakeswap_*` scripts + See [references/pancakeswap.md](references/pancakeswap.md)

**2. What operation do you need?**
- Get token price → `get_price.py`
- Check wallet balance → `get_balance.py`
- Execute swap → `swap.py`
- Monitor liquidity → `monitor_pool.py`

**3. What strategy are you implementing?**
- One-time trade → Direct swap
- Automated strategy → See [references/strategies.md](references/strategies.md)

## Trading Operations

### Get Token Price

```python
from scripts.get_price import get_token_price

# Get current price of a token
price = get_token_price(
    chain="solana",
    token_address="EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",  # USDC
    quote_token="SOL"
)
print(f"Price: {price} SOL")
```

### Check Wallet Balance

```python
from scripts.get_balance import get_balance

# Check SOL balance
balance = get_balance(
    chain="solana",
    wallet_address="YOUR_WALLET_ADDRESS"
)
print(f"Balance: {balance} SOL")
```

### Execute Swap

```python
from scripts.swap import execute_swap

# Swap tokens with slippage protection
result = execute_swap(
    chain="solana",
    input_token="SOL",
    output_token="USDC",
    amount=0.5,
    slippage=1.0,
    private_key="YOUR_PRIVATE_KEY"  # Use env var in production
)
```

### Monitor Liquidity Pool

```python
from scripts.monitor_pool import get_pool_info

# Get liquidity pool stats
pool_info = get_pool_info(
    chain="solana",
    token_a="SOL",
    token_b="USDC"
)
print(f"Liquidity: ${pool_info['liquidity']}")
print(f"24h Volume: ${pool_info['volume_24h']}")
```

## Security Best Practices

### 1. Private Key Management

**NEVER hardcode private keys.** Use environment variables or secure vaults:

```python
import os

PRIVATE_KEY = os.getenv("TRADING_PRIVATE_KEY")
if not PRIVATE_KEY:
    raise ValueError("TRADING_PRIVATE_KEY not set")
```

### 2. Slippage Protection

Always set reasonable slippage limits:
- Stablecoins: 0.1-0.5%
- Blue chips: 0.5-1%
- Low liquidity: 1-3% (risky)

### 3. Transaction Simulation

Test swaps on devnet/testnet first:

```python
result = execute_swap(
    chain="solana",
    input_token="SOL",
    output_token="USDC",
    amount=0.01,  # Small test amount
    slippage=1.0,
    simulate=True  # Dry run
)
```

### 4. Rate Limiting

Respect RPC rate limits:
- Public RPCs: ~5 req/sec
- Private RPCs: Check provider limits

### 5. Error Handling

Always handle transaction failures:

```python
try:
    tx_hash = execute_swap(...)
    print(f"Success: {tx_hash}")
except InsufficientFundsError:
    print("Not enough balance")
except SlippageExceededError:
    print("Price moved too much")
except RPCError as e:
    print(f"RPC failed: {e}")
```

## Common Patterns

### Pattern 1: Price Monitoring Bot

Monitor token prices and execute when conditions are met:

```python
from scripts.get_price import get_token_price
from scripts.swap import execute_swap
import time

TARGET_PRICE = 100  # USDC per token
CHECK_INTERVAL = 60  # seconds

while True:
    price = get_token_price(chain="solana", token_address="...", quote_token="USDC")
    
    if price <= TARGET_PRICE:
        execute_swap(
            chain="solana",
            input_token="USDC",
            output_token="TARGET_TOKEN",
            amount=100,
            slippage=1.0
        )
        break
    
    time.sleep(CHECK_INTERVAL)
```

### Pattern 2: DCA (Dollar Cost Averaging)

Buy fixed amounts at regular intervals:

```python
import schedule

def dca_buy():
    execute_swap(
        chain="solana",
        input_token="SOL",
        output_token="BTC",
        amount=0.1,  # 0.1 SOL every day
        slippage=1.0
    )

# Run daily at 9 AM
schedule.every().day.at("09:00").do(dca_buy)
```

### Pattern 3: Stop-Loss

Sell when price drops below threshold:

```python
ENTRY_PRICE = 100
STOP_LOSS_PERCENT = 10  # 10% loss

while True:
    current_price = get_token_price(...)
    loss_percent = ((ENTRY_PRICE - current_price) / ENTRY_PRICE) * 100
    
    if loss_percent >= STOP_LOSS_PERCENT:
        execute_swap(...)  # Sell position
        break
    
    time.sleep(60)
```

## Resources

### scripts/

Executable Python scripts for trading operations:

- `get_price.py` - Fetch token prices from DEXs
- `get_balance.py` - Check wallet balances
- `swap.py` - Execute token swaps
- `monitor_pool.py` - Get liquidity pool info
- `raydium_swap.py` - Raydium-specific swap implementation
- `pancakeswap_swap.py` - PancakeSwap-specific swap implementation

### references/

- `raydium.md` - Raydium DEX API reference and pool addresses
- `pancakeswap.md` - PancakeSwap DEX API reference
- `strategies.md` - Detailed trading strategy implementations
- `rpc_endpoints.md` - List of public/private RPC providers

## Limitations

- **Gas fees**: Transactions require native tokens (SOL, BNB)
- **Slippage**: High volatility can cause failed transactions
- **RPC reliability**: Public RPCs may be slow/unstable
- **MEV**: Transactions may be frontrun on popular pairs

## Troubleshooting

### "Insufficient funds"
- Check wallet balance with `get_balance.py`
- Ensure enough native token for gas fees

### "Slippage exceeded"
- Increase slippage tolerance (carefully)
- Wait for lower volatility
- Split large orders into smaller ones

### "Transaction failed"
- Check RPC endpoint is responsive
- Verify token addresses are correct
- Ensure wallet has approval for token spend

### "Rate limited"
- Switch to private RPC
- Add delays between requests
- Use multiple RPC endpoints

## [Additional Markdown]

### references/pancakeswap.md

# PancakeSwap DEX Reference

PancakeSwap is the leading DEX on BNB Chain, offering AMM trading for BEP20 tokens.

## Smart Contract Addresses

### PancakeSwap V2 (Recommended)

- **Router:** `0x10ED43C718714eb63d5aA57B78B54704E256024E`
- **Factory:** `0xcA143Ce32Fe78f1f7019d7d551a6402fC5350c73`
- **WBNB:** `0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c`

### PancakeSwap V3

- **Router:** `0x13f4EA83D0bd40E75C8222255bc855a974568Dd4`
- **Factory:** `0x0BFbCF9fa4f9C56B0F40a671Ad40E0805A091865`

## Common Token Addresses

### Stablecoins

- **BUSD:** `0xe9e7CEA3DedcA5984780Bafc599bD69ADd087D56`
- **USDT:** `0x55d398326f99059fF775485246999027B3197955`
- **USDC:** `0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d`

### Major Tokens

- **CAKE:** `0x0E09FaBB73Bd3Ade0a17ECC321fD13a19e81cE82`
- **ETH:** `0x2170Ed0880ac9A755fd29B2688956BD959F933F8`
- **BTC:** `0x7130d2A12B9BCbFAe4f2634d864A1Ee1Ce3Ead9c`

## Router ABI (Essential Functions)

```json
[
  {
    "name": "swapExactTokensForTokens",
    "inputs": [
      {"name": "amountIn", "type": "uint256"},
      {"name": "amountOutMin", "type": "uint256"},
      {"name": "path", "type": "address[]"},
      {"name": "to", "type": "address"},
      {"name": "deadline", "type": "uint256"}
    ],
    "outputs": [{"name": "amounts", "type": "uint256[]"}]
  },
  {
    "name": "swapExactBNBForTokens",
    "inputs": [
      {"name": "amountOutMin", "type": "uint256"},
      {"name": "path", "type": "address[]"},
      {"name": "to", "type": "address"},
      {"name": "deadline", "type": "uint256"}
    ],
    "outputs": [{"name": "amounts", "type": "uint256[]"}],
    "payable": true
  },
  {
    "name": "getAmountsOut",
    "inputs": [
      {"name": "amountIn", "type": "uint256"},
      {"name": "path", "type": "address[]"}
    ],
    "outputs": [{"name": "amounts", "type": "uint256[]"}]
  }
]
```

## Swap Flow

### 1. Approve Token Spending

Before swapping, approve the router to spend your tokens:

```python
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("https://bsc-dataseed1.binance.org"))

# ERC20 approve ABI
approve_abi = [{
    "name": "approve",
    "inputs": [
        {"name": "spender", "type": "address"},
        {"name": "amount", "type": "uint256"}
    ],
    "outputs": [{"name": "", "type": "bool"}]
}]

token_contract = w3.eth.contract(address=TOKEN_ADDRESS, abi=approve_abi)

# Approve max amount
tx = token_contract.functions.approve(
    ROUTER_ADDRESS,
    2**256 - 1  # Max uint256
).build_transaction({
    'from': account.address,
    'gas': 100000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account.address)
})

signed = account.sign_transaction(tx)
tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
```

### 2. Get Quote

```python
# Get expected output amount
amounts_out = router.functions.getAmountsOut(
    amount_in,
    [token_in, token_out]
).call()

expected_out = amounts_out[-1]
```

### 3. Execute Swap

```python
import time

deadline = int(time.time()) + 300  # 5 minutes

tx = router.functions.swapExactTokensForTokens(
    amount_in,
    min_amount_out,  # With slippage
    [token_in, token_out],
    recipient_address,
    deadline
).build_transaction({
    'from': account.address,
    'gas': 200000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account.address)
})

signed = account.sign_transaction(tx)
tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
```

## Transaction Fees

- **Network fee:** Variable (0.0003-0.001 BNB typically)
- **PancakeSwap fee:** 0.25% of swap amount (V2)
- **Priority:** Gas price affects speed

## Slippage Calculation

```python
# Get quote
expected_output = router.functions.getAmountsOut(
    input_amount,
    [input_token, output_token]
).call()[-1]

# Apply slippage tolerance
slippage_percent = 1.0  # 1%
min_output = int(expected_output * (1 - slippage_percent / 100))
```

## Gas Optimization

### Estimate Gas

```python
gas_estimate = router.functions.swapExactTokensForTokens(
    amount_in,
    min_amount_out,
    path,
    recipient,
    deadline
).estimate_gas({'from': account.address})

# Add 20% buffer
safe_gas_limit = int(gas_estimate * 1.2)
```

### Get Current Gas Price

```python
# Current gas price
current_gas = w3.eth.gas_price

# Fast gas (1.2x current)
fast_gas = int(current_gas * 1.2)

# Use in transaction
tx = {..., 'gasPrice': fast_gas}
```

## Multi-Hop Swaps

For tokens without direct pairs, route through WBNB:

```python
# Swap TOKEN_A -> WBNB -> TOKEN_B
path = [TOKEN_A, WBNB, TOKEN_B]

amounts_out = router.functions.getAmountsOut(
    amount_in,
    path
).call()

# Execute
router.functions.swapExactTokensForTokens(
    amount_in,
    min_amount_out,
    path,  # Multi-hop path
    recipient,
    deadline
).transact()
```

## Error Handling

### Common Errors

**"PancakeRouter: INSUFFICIENT_OUTPUT_AMOUNT"**
- Slippage too low
- Pool liquidity changed
- Increase slippage or retry

**"PancakeRouter: EXPIRED"**
- Deadline passed
- Set longer deadline (e.g., +10 minutes)

**"execution reverted"**
- Token not approved
- Insufficient balance
- Check allowance and balance

### Check Allowance

```python
# Check current allowance
allowance = token_contract.functions.allowance(
    account.address,
    ROUTER_ADDRESS
).call()

if allowance < amount_to_swap:
    # Need to approve first
    approve_tx = token_contract.functions.approve(...)
```

## API Endpoints

### PancakeSwap Info API

**Base URL:** `https://api.pancakeswap.info/api/v2`

- `GET /tokens` - All tokens
- `GET /tokens/{address}` - Token info
- `GET /pairs` - All pairs
- `GET /pairs/{address}` - Pair info

### The Graph (Subgraph)

**Endpoint:** `https://api.thegraph.com/subgraphs/name/pancakeswap/exchange-v2`

Query pairs and pools with GraphQL.

## Testing on Testnet

**BSC Testnet:**
- RPC: `https://data-seed-prebsc-1-s1.binance.org:8545`
- Chain ID: 97
- Faucet: https://testnet.binance.org/faucet-smart

## Resources

- **PancakeSwap Docs:** https://docs.pancakeswap.finance
- **BSC Docs:** https://docs.bnbchain.org
- **Web3.py Docs:** https://web3py.readthedocs.io

### references/raydium.md

# Raydium DEX Reference

Raydium is the leading AMM on Solana, providing liquidity and trading for SPL tokens.

## API Endpoints

### Jupiter Aggregator (Recommended)

Jupiter routes through Raydium and other DEXs for best prices.

**Base URL:** `https://quote-api.jup.ag/v6`

**Endpoints:**

- `GET /quote` - Get swap quote
- `POST /swap` - Get swap transaction
- `GET /tokens` - List supported tokens

### Raydium API v3

**Base URL:** `https://api-v3.raydium.io`

**Endpoints:**

- `GET /pools/info/ids?ids={pool_id}` - Pool info
- `GET /main/pairs` - All trading pairs
- `GET /main/price` - Token prices

## Common Token Addresses

### Stablecoins

- **USDC:** `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`
- **USDT:** `Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB`

### Major Tokens

- **SOL (wrapped):** `So11111111111111111111111111111111111111112`
- **RAY:** `4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R`
- **mSOL:** `mSoLzYCxHdYgdzU16g5QSh3i5K3z3KZK7ytfqcJm7So`

### Popular Memecoins

- **BONK:** `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263`
- **WIF:** `EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm`

## Pool Structures

Raydium V4 pools have this structure:

```
Pool {
  id: PublicKey,
  base_mint: PublicKey,
  quote_mint: PublicKey,
  lp_mint: PublicKey,
  base_vault: PublicKey,
  quote_vault: PublicKey,
  open_orders: PublicKey,
  target_orders: PublicKey,
  withdraw_queue: PublicKey,
  lp_vault: PublicKey,
  market: PublicKey,
  market_program: PublicKey,
  market_authority: PublicKey
}
```

## Swap Flow

1. **Get pool info** - Find the pool for your pair
2. **Calculate amounts** - Determine input/output with slippage
3. **Build transaction** - Create swap instruction
4. **Sign & send** - Submit to network
5. **Confirm** - Wait for confirmation

## Slippage Calculation

```python
# Get quote from Jupiter
quote_response = requests.get(
    "https://quote-api.jup.ag/v6/quote",
    params={
        "inputMint": input_token,
        "outputMint": output_token,
        "amount": amount_lamports,
        "slippageBps": slippage * 100  # Convert % to basis points
    }
)

# Expected output
expected_out = quote_response["outAmount"]

# Minimum output (with slippage)
min_out = expected_out * (1 - slippage / 100)
```

## Transaction Fees

- **Network fee:** ~0.000005 SOL per transaction
- **Priority fee:** Optional (0.0001-0.001 SOL for faster execution)
- **Raydium fee:** 0.25% of swap amount

## Rate Limits

### Public RPCs

- **Solana mainnet:** ~10 req/sec
- **Helius:** 50 req/sec (free tier)
- **QuickNode:** 25 req/sec (free tier)

### Jupiter API

- **Quote endpoint:** 600 req/min
- **Swap endpoint:** 120 req/min

## Example: Direct Pool Swap

```python
from solana.rpc.api import Client
from solana.transaction import Transaction

# Connect to Solana
client = Client("https://api.mainnet-beta.solana.com")

# Build swap instruction
swap_instruction = raydium.swap(
    pool_id="POOL_ADDRESS",
    user_source="USER_TOKEN_ACCOUNT",
    user_destination="USER_TOKEN_ACCOUNT",
    amount_in=1000000,  # 1 USDC (6 decimals)
    minimum_amount_out=900000  # With slippage
)

# Create transaction
transaction = Transaction()
transaction.add(swap_instruction)

# Sign and send
response = client.send_transaction(transaction, signer)
```

## Troubleshooting

### "Program failed to complete"

- Increase compute units
- Add priority fee
- Check token account exists

### "Slippage tolerance exceeded"

- Pool has low liquidity
- High volatility
- Increase slippage or wait

### "Insufficient SOL for fee"

- Need at least 0.001 SOL for transaction
- Keep buffer for rent exemption

## Resources

- **Raydium Docs:** https://docs.raydium.io
- **Jupiter Docs:** https://docs.jup.ag
- **Solana Cookbook:** https://solanacookbook.com

### references/rpc_endpoints.md

# RPC Endpoints Reference

List of RPC providers for Solana and BNB Chain trading.

## Solana RPCs

### Public (Free)

**Solana Foundation**
- URL: `https://api.mainnet-beta.solana.com`
- Rate Limit: ~10 req/sec
- Reliability: Medium
- Best For: Testing, low-frequency queries

**Solana Devnet** (Testing)
- URL: `https://api.devnet.solana.com`
- Rate Limit: ~10 req/sec
- Free: Yes

### Private (Paid)

**Helius**
- Website: https://helius.dev
- Free Tier: 50 req/sec
- Paid Plans: $99-$999/month
- Features: Enhanced APIs, webhooks, NFT data
- Reliability: High
- Best For: Production bots

**QuickNode**
- Website: https://quicknode.com
- Free Tier: 25 req/sec (limited)
- Paid Plans: $49-$299/month
- Features: Global endpoints, analytics
- Reliability: High
- Best For: Low-latency trading

**Alchemy**
- Website: https://alchemy.com
- Free Tier: Limited requests
- Paid Plans: Custom pricing
- Features: Enhanced APIs, debugging
- Reliability: High

**Ankr**
- Website: https://ankr.com
- Free Tier: 500 req/day
- Paid Plans: $50+/month
- Features: Multi-chain support
- Reliability: Medium

**GenesysGo (Closed beta)**
- Website: https://genesysgo.com
- Features: Premium Solana RPC
- Reliability: Very High

### Configuration Example

```python
import os

# Use environment variable
RPC_URL = os.getenv(
    "SOLANA_RPC_URL",
    "https://api.mainnet-beta.solana.com"  # Fallback
)

# For production, use private RPC
if os.getenv("ENV") == "production":
    RPC_URL = "https://rpc.helius.xyz/?api-key=YOUR_KEY"
```

---

## BNB Chain RPCs

### Public (Free)

**Binance Official**
- Primary: `https://bsc-dataseed1.binance.org`
- Backup 1: `https://bsc-dataseed2.binance.org`
- Backup 2: `https://bsc-dataseed3.binance.org`
- Backup 3: `https://bsc-dataseed4.binance.org`
- Rate Limit: Variable (throttled)
- Reliability: Medium-High

**Community Nodes**
- `https://bsc-dataseed1.defibit.io`
- `https://bsc-dataseed1.ninicoin.io`
- Rate Limit: Variable
- Reliability: Medium

**Testnet**
- URL: `https://data-seed-prebsc-1-s1.binance.org:8545`
- Chain ID: 97
- Free: Yes

### Private (Paid)

**QuickNode**
- Website: https://quicknode.com
- Paid Plans: $49-$299/month
- Features: Global endpoints, BSC archive nodes
- Reliability: High
- Best For: Low-latency trading

**Ankr**
- Website: https://ankr.com
- Free Tier: 500 req/day
- Paid Plans: $50+/month
- Features: Multi-chain, load balancing
- Reliability: Medium-High

**GetBlock**
- Website: https://getblock.io
- Free Tier: 40k req/day
- Paid Plans: $50-$500/month
- Features: Shared & dedicated nodes
- Reliability: High

**NodeReal**
- Website: https://nodereal.io
- Free Tier: Limited
- Paid Plans: Custom
- Features: MegaNode (enhanced BSC RPC)
- Reliability: Very High

### Configuration Example

```python
import os
from web3 import Web3

# RPC rotation for reliability
BSC_RPCS = [
    "https://bsc-dataseed1.binance.org",
    "https://bsc-dataseed2.binance.org",
    "https://bsc-dataseed3.binance.org"
]

def get_web3():
    """Get Web3 instance with RPC rotation."""
    for rpc in BSC_RPCS:
        try:
            w3 = Web3(Web3.HTTPProvider(rpc, request_kwargs={'timeout': 10}))
            if w3.is_connected():
                return w3
        except Exception:
            continue
    
    raise RuntimeError("All RPCs failed")
```

---

## Rate Limiting Best Practices

### 1. Implement Retry Logic

```python
import time
from functools import wraps

def retry_on_rpc_error(max_retries=3, delay=1):
    """Retry decorator for RPC calls."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        raise
                    print(f"RPC error, retrying... ({attempt + 1}/{max_retries})")
                    time.sleep(delay * (attempt + 1))
        return wrapper
    return decorator

@retry_on_rpc_error(max_retries=3)
def get_token_price(token):
    # RPC call here
    pass
```

### 2. Use Request Pooling

```python
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry
import requests

def get_session():
    """Get requests session with retry strategy."""
    session = requests.Session()
    
    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[500, 502, 503, 504]
    )
    
    adapter = HTTPAdapter(max_retries=retry, pool_connections=10, pool_maxsize=20)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    
    return session

session = get_session()
response = session.get("https://api.mainnet-beta.solana.com", json={...})
```

### 3. Caching

```python
from functools import lru_cache
import time

@lru_cache(maxsize=100)
def get_token_price_cached(token, timestamp):
    """Cache prices for 60 seconds."""
    return get_token_price(token)

# Use with current minute as cache key
current_minute = int(time.time() / 60)
price = get_token_price_cached("TOKEN_ADDRESS", current_minute)
```

---

## Monitoring RPC Health

```python
def check_rpc_health(rpc_url: str, chain: str) -> dict:
    """
    Check RPC endpoint health.
    
    Returns:
        dict with latency, block height, status
    """
    import time
    
    start = time.time()
    
    try:
        if chain == "solana":
            from solana.rpc.api import Client
            client = Client(rpc_url, timeout=5)
            slot = client.get_slot().value
            latency = (time.time() - start) * 1000
            
            return {
                "status": "healthy",
                "latency_ms": latency,
                "block_height": slot,
                "url": rpc_url
            }
        
        elif chain == "bnb":
            from web3 import Web3
            w3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs={'timeout': 5}))
            block = w3.eth.block_number
            latency = (time.time() - start) * 1000
            
            return {
                "status": "healthy",
                "latency_ms": latency,
                "block_height": block,
                "url": rpc_url
            }
    
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "url": rpc_url
        }

# Monitor multiple RPCs
rpcs = [
    "https://api.mainnet-beta.solana.com",
    "https://rpc.helius.xyz/?api-key=KEY"
]

for rpc in rpcs:
    health = check_rpc_health(rpc, "solana")
    print(f"{rpc}: {health['status']} ({health.get('latency_ms', 'N/A')}ms)")
```

---

## Cost Comparison

### Solana RPCs (Monthly Cost)

| Provider | Free Tier | Paid Tier | Req/Month (Paid) |
|----------|-----------|-----------|------------------|
| Solana Public | ✅ Limited | N/A | ~1M |
| Helius | 50 req/sec | $99 | ~130M |
| QuickNode | 25 req/sec | $49-$299 | ~65M-250M |
| Ankr | 500/day | $50 | ~1.3M |

### BNB Chain RPCs (Monthly Cost)

| Provider | Free Tier | Paid Tier | Req/Month (Paid) |
|----------|-----------|-----------|------------------|
| Binance Public | ✅ Throttled | N/A | Variable |
| QuickNode | ❌ | $49-$299 | ~65M-250M |
| Ankr | 500/day | $50 | ~1.3M |
| GetBlock | 40k/day | $50-$500 | ~1.2M-15M |

---

## Recommendations

### For Development/Testing
- Solana: Public RPC or Helius free tier
- BNB: Binance public RPCs

### For Low-Frequency Trading
- Solana: Helius ($99/month)
- BNB: QuickNode ($49/month)

### For High-Frequency Trading
- Solana: QuickNode or GenesysGo
- BNB: NodeReal MegaNode

### For Production Bots
- Use at least 2 RPC providers (failover)
- Monitor latency and health
- Set up alerts for downtime

### references/strategies.md

# Trading Strategies Reference

Detailed implementation guides for automated trading strategies.

## Table of Contents

1. [Limit Orders](#limit-orders)
2. [Dollar Cost Averaging (DCA)](#dollar-cost-averaging-dca)
3. [Stop-Loss / Take-Profit](#stop-loss--take-profit)
4. [Arbitrage](#arbitrage)
5. [Grid Trading](#grid-trading)
6. [Momentum Trading](#momentum-trading)

---

## Limit Orders

Execute trades when price reaches target levels.

### Buy Limit

```python
from scripts.get_price import get_token_price
from scripts.swap import execute_swap
import time

def buy_limit(
    chain: str,
    token: str,
    target_price: float,
    amount: float,
    quote_token: str = "native",
    check_interval: int = 60
):
    """
    Buy when price drops to or below target.
    """
    print(f"🎯 Buy limit order: {token} at {target_price} {quote_token}")
    
    while True:
        current_price = get_token_price(chain, token, quote_token)
        print(f"Current: {current_price} | Target: {target_price}")
        
        if current_price <= target_price:
            print(f"✅ Target reached! Executing buy...")
            result = execute_swap(
                chain=chain,
                input_token=quote_token,
                output_token=token,
                amount=amount,
                slippage=1.0
            )
            
            if result and result["success"]:
                print(f"🎉 Buy executed: {result['output_amount']} {token}")
                return result
            else:
                print("❌ Buy failed, retrying...")
        
        time.sleep(check_interval)
```

### Sell Limit

```python
def sell_limit(
    chain: str,
    token: str,
    target_price: float,
    amount: float,
    quote_token: str = "native",
    check_interval: int = 60
):
    """
    Sell when price rises to or above target.
    """
    print(f"🎯 Sell limit order: {token} at {target_price} {quote_token}")
    
    while True:
        current_price = get_token_price(chain, token, quote_token)
        print(f"Current: {current_price} | Target: {target_price}")
        
        if current_price >= target_price:
            print(f"✅ Target reached! Executing sell...")
            result = execute_swap(
                chain=chain,
                input_token=token,
                output_token=quote_token,
                amount=amount,
                slippage=1.0
            )
            
            if result and result["success"]:
                print(f"🎉 Sold: {result['output_amount']} {quote_token}")
                return result
            else:
                print("❌ Sell failed, retrying...")
        
        time.sleep(check_interval)
```

---

## Dollar Cost Averaging (DCA)

Buy fixed amounts at regular intervals.

### Simple DCA

```python
import schedule
import time

def dca_strategy(
    chain: str,
    token: str,
    amount_per_buy: float,
    quote_token: str = "SOL",
    frequency: str = "daily",
    time_of_day: str = "09:00"
):
    """
    Buy fixed amount on schedule.
    
    Args:
        frequency: "daily", "weekly", or "hourly"
        time_of_day: Time to execute (for daily/weekly)
    """
    def execute_dca():
        print(f"💰 DCA Buy: {amount_per_buy} {quote_token} → {token}")
        result = execute_swap(
            chain=chain,
            input_token=quote_token,
            output_token=token,
            amount=amount_per_buy,
            slippage=1.0
        )
        
        if result and result["success"]:
            print(f"✅ Bought {result['output_amount']} {token}")
        else:
            print("❌ DCA failed")
    
    # Schedule based on frequency
    if frequency == "daily":
        schedule.every().day.at(time_of_day).do(execute_dca)
    elif frequency == "weekly":
        schedule.every().monday.at(time_of_day).do(execute_dca)
    elif frequency == "hourly":
        schedule.every().hour.do(execute_dca)
    
    print(f"📅 DCA scheduled: {frequency} at {time_of_day}")
    
    while True:
        schedule.run_pending()
        time.sleep(60)
```

### Smart DCA (Price-Based)

```python
def smart_dca(
    chain: str,
    token: str,
    base_amount: float,
    moving_average_days: int = 7,
    check_interval: int = 3600  # 1 hour
):
    """
    Buy more when price is below moving average.
    """
    price_history = []
    
    while True:
        current_price = get_token_price(chain, token)
        price_history.append(current_price)
        
        # Keep only last N days
        max_samples = moving_average_days * 24  # Hourly samples
        if len(price_history) > max_samples:
            price_history = price_history[-max_samples:]
        
        # Calculate moving average
        if len(price_history) >= 24:  # At least 1 day of data
            ma = sum(price_history) / len(price_history)
            
            # Buy more if price is below MA
            if current_price < ma:
                discount = ((ma - current_price) / ma) * 100
                buy_amount = base_amount * (1 + discount / 100)
                
                print(f"📉 Price {discount:.1f}% below MA, buying {buy_amount}")
                execute_swap(chain, "SOL", token, buy_amount, 1.0)
            else:
                print(f"📈 Price above MA, buying base amount {base_amount}")
                execute_swap(chain, "SOL", token, base_amount, 1.0)
        
        time.sleep(check_interval)
```

---

## Stop-Loss / Take-Profit

Automatically exit positions at target levels.

### Stop-Loss

```python
def stop_loss(
    chain: str,
    token: str,
    entry_price: float,
    stop_loss_percent: float,
    amount: float,
    check_interval: int = 60
):
    """
    Sell when price drops below threshold.
    """
    stop_price = entry_price * (1 - stop_loss_percent / 100)
    print(f"🛡️ Stop-loss at {stop_price} ({stop_loss_percent}% below entry)")
    
    while True:
        current_price = get_token_price(chain, token)
        loss_percent = ((entry_price - current_price) / entry_price) * 100
        
        print(f"Price: {current_price} | Loss: {loss_percent:.2f}%")
        
        if current_price <= stop_price:
            print(f"🚨 Stop-loss triggered! Selling...")
            result = execute_swap(chain, token, "USDC", amount, 2.0)
            
            if result and result["success"]:
                print(f"🛑 Position closed: {result['output_amount']} USDC")
                return result
        
        time.sleep(check_interval)
```

### Take-Profit

```python
def take_profit(
    chain: str,
    token: str,
    entry_price: float,
    take_profit_percent: float,
    amount: float,
    check_interval: int = 60
):
    """
    Sell when price rises to profit target.
    """
    target_price = entry_price * (1 + take_profit_percent / 100)
    print(f"🎯 Take-profit at {target_price} ({take_profit_percent}% profit)")
    
    while True:
        current_price = get_token_price(chain, token)
        profit_percent = ((current_price - entry_price) / entry_price) * 100
        
        print(f"Price: {current_price} | Profit: {profit_percent:.2f}%")
        
        if current_price >= target_price:
            print(f"🎉 Take-profit triggered! Selling...")
            result = execute_swap(chain, token, "USDC", amount, 1.0)
            
            if result and result["success"]:
                print(f"💰 Profit taken: {result['output_amount']} USDC")
                return result
        
        time.sleep(check_interval)
```

### Combined Stop-Loss + Take-Profit

```python
def bracket_order(
    chain: str,
    token: str,
    entry_price: float,
    stop_loss_percent: float,
    take_profit_percent: float,
    amount: float
):
    """
    Exit position at either stop-loss or take-profit.
    """
    import threading
    
    result = {"executed": False}
    
    def monitor_stop_loss():
        stop_price = entry_price * (1 - stop_loss_percent / 100)
        while not result["executed"]:
            price = get_token_price(chain, token)
            if price <= stop_price:
                result["executed"] = True
                execute_swap(chain, token, "USDC", amount, 2.0)
                print(f"🛑 Stop-loss triggered at {price}")
                break
            time.sleep(30)
    
    def monitor_take_profit():
        target_price = entry_price * (1 + take_profit_percent / 100)
        while not result["executed"]:
            price = get_token_price(chain, token)
            if price >= target_price:
                result["executed"] = True
                execute_swap(chain, token, "USDC", amount, 1.0)
                print(f"🎉 Take-profit triggered at {price}")
                break
            time.sleep(30)
    
    # Run both monitors concurrently
    threading.Thread(target=monitor_stop_loss).start()
    threading.Thread(target=monitor_take_profit).start()
```

---

## Arbitrage

Profit from price differences across DEXs or chains.

### Cross-DEX Arbitrage (Same Chain)

```python
def arbitrage_opportunity(
    chain: str,
    token: str,
    dex_a_price: float,
    dex_b_price: float,
    min_profit_percent: float = 1.0
):
    """
    Check if arbitrage is profitable.
    """
    price_diff = abs(dex_a_price - dex_b_price)
    profit_percent = (price_diff / min(dex_a_price, dex_b_price)) * 100
    
    # Account for fees (0.25% per swap × 2 = 0.5%)
    net_profit = profit_percent - 0.5
    
    return net_profit >= min_profit_percent
```

---

## Grid Trading

Place buy/sell orders at fixed price intervals.

### Simple Grid

```python
def grid_trading(
    chain: str,
    token: str,
    base_price: float,
    grid_levels: int = 5,
    grid_spacing: float = 2.0,  # % between levels
    order_size: float = 10.0
):
    """
    Grid trading: buy low, sell high at intervals.
    """
    # Create grid
    buy_levels = []
    sell_levels = []
    
    for i in range(1, grid_levels + 1):
        buy_price = base_price * (1 - (grid_spacing * i / 100))
        sell_price = base_price * (1 + (grid_spacing * i / 100))
        buy_levels.append(buy_price)
        sell_levels.append(sell_price)
    
    print(f"📊 Grid Trading Setup:")
    print(f"Buy levels: {buy_levels}")
    print(f"Sell levels: {sell_levels}")
    
    filled_orders = set()
    
    while True:
        current_price = get_token_price(chain, token)
        
        # Check buy levels
        for level in buy_levels:
            if current_price <= level and level not in filled_orders:
                print(f"💚 Buy at {level}")
                execute_swap(chain, "USDC", token, order_size, 1.0)
                filled_orders.add(level)
        
        # Check sell levels
        for level in sell_levels:
            if current_price >= level and level not in filled_orders:
                print(f"💰 Sell at {level}")
                execute_swap(chain, token, "USDC", order_size, 1.0)
                filled_orders.add(level)
        
        time.sleep(60)
```

---

## Momentum Trading

Follow price trends.

### Simple Momentum

```python
def momentum_strategy(
    chain: str,
    token: str,
    lookback_hours: int = 24,
    momentum_threshold: float = 5.0,  # % gain to trigger
    amount: float = 10.0
):
    """
    Buy when momentum is positive above threshold.
    """
    price_history = []
    
    while True:
        current_price = get_token_price(chain, token)
        price_history.append(current_price)
        
        # Keep only lookback period
        max_samples = lookback_hours
        if len(price_history) > max_samples:
            price_history = price_history[-max_samples:]
        
        if len(price_history) >= 2:
            start_price = price_history[0]
            momentum = ((current_price - start_price) / start_price) * 100
            
            print(f"📈 Momentum: {momentum:.2f}%")
            
            if momentum >= momentum_threshold:
                print(f"🚀 Strong momentum! Buying...")
                execute_swap(chain, "USDC", token, amount, 1.0)
                
                # Reset after buy
                price_history = []
        
        time.sleep(3600)  # Check every hour
```

---

## Best Practices

### Risk Management

1. **Position Sizing:** Never risk more than 1-2% per trade
2. **Diversification:** Don't put all capital in one token
3. **Stop-Losses:** Always use protective stops
4. **Slippage:** Account for fees and slippage in profit calculations

### Monitoring

```python
def log_trade(trade_result: dict):
    """Log all trades to file."""
    import json
    from datetime import datetime
    
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "trade": trade_result
    }
    
    with open("trades.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")
```

### Backtesting

Test strategies on historical data before live trading:

```python
def backtest_strategy(
    historical_prices: list,
    strategy_func,
    initial_capital: float = 100.0
):
    """
    Simulate strategy on historical data.
    """
    capital = initial_capital
    
    for i, price in enumerate(historical_prices):
        # Simulate strategy logic
        # Track P&L
        pass
    
    return capital - initial_capital  # Total profit/loss
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bnbcompanions",
  "slug": "headless-crypto",
  "displayName": "Headless  Crypto trading for agents",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771545366909,
    "commit": "https://github.com/openclaw/skills/commit/6f605558dd6d9bf7f064677310bae7a224a56a77"
  },
  "history": []
}
```

### scripts/get_balance.py

```python
#!/usr/bin/env python3
"""
Check wallet balances on Solana and BNB Chain.
Supports native tokens (SOL, BNB) and token balances.
"""

import sys
from typing import Optional


def get_balance_solana(wallet_address: str, token_mint: Optional[str] = None) -> float:
    """
    Get wallet balance on Solana.
    
    Args:
        wallet_address: Solana wallet public key
        token_mint: Optional SPL token mint address (None = SOL balance)
    
    Returns:
        Balance in tokens
    """
    from solana.rpc.api import Client
    
    # Use public RPC (replace with private for production)
    rpc_url = "https://api.mainnet-beta.solana.com"
    client = Client(rpc_url)
    
    try:
        if token_mint is None:
            # Get SOL balance
            response = client.get_balance(wallet_address)
            balance_lamports = response.value
            return balance_lamports / 1e9  # Convert lamports to SOL
        else:
            # Get SPL token balance
            from solana.rpc.types import TokenAccountOpts
            
            response = client.get_token_accounts_by_owner(
                wallet_address,
                TokenAccountOpts(mint=token_mint)
            )
            
            if response.value:
                # Sum all token accounts
                total = 0
                for account in response.value:
                    account_data = account.account.data
                    # Parse token amount (simplified)
                    # In production, use proper SPL token parsing
                    total += float(account_data.get("amount", 0))
                return total
            else:
                return 0.0
    
    except Exception as e:
        raise RuntimeError(f"Failed to get Solana balance: {e}")


def get_balance_bnb(wallet_address: str, token_address: Optional[str] = None) -> float:
    """
    Get wallet balance on BNB Chain.
    
    Args:
        wallet_address: BNB Chain wallet address
        token_address: Optional BEP20 token address (None = BNB balance)
    
    Returns:
        Balance in tokens
    """
    from web3 import Web3
    
    # Use public RPC (replace with private for production)
    rpc_url = "https://bsc-dataseed1.binance.org"
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    
    try:
        if token_address is None:
            # Get BNB balance
            balance_wei = w3.eth.get_balance(wallet_address)
            return w3.from_wei(balance_wei, 'ether')
        else:
            # Get BEP20 token balance
            # Standard ERC20 ABI (balanceOf function)
            abi = [
                {
                    "constant": True,
                    "inputs": [{"name": "_owner", "type": "address"}],
                    "name": "balanceOf",
                    "outputs": [{"name": "balance", "type": "uint256"}],
                    "type": "function"
                },
                {
                    "constant": True,
                    "inputs": [],
                    "name": "decimals",
                    "outputs": [{"name": "", "type": "uint8"}],
                    "type": "function"
                }
            ]
            
            contract = w3.eth.contract(address=token_address, abi=abi)
            balance = contract.functions.balanceOf(wallet_address).call()
            decimals = contract.functions.decimals().call()
            
            return balance / (10 ** decimals)
    
    except Exception as e:
        raise RuntimeError(f"Failed to get BNB balance: {e}")


def get_balance(
    chain: str,
    wallet_address: str,
    token_address: Optional[str] = None
) -> Optional[float]:
    """
    Get wallet balance across chains.
    
    Args:
        chain: Blockchain (solana, bnb)
        wallet_address: Wallet public address
        token_address: Optional token address (None = native token)
    
    Returns:
        Balance or None if failed
    """
    chain = chain.lower()
    
    try:
        if chain == "solana":
            return get_balance_solana(wallet_address, token_address)
        elif chain in ["bnb", "bsc", "bnb-chain"]:
            return get_balance_bnb(wallet_address, token_address)
        else:
            raise ValueError(f"Unsupported chain: {chain}")
    
    except Exception as e:
        print(f"Error getting balance: {e}", file=sys.stderr)
        return None


def main():
    """CLI interface for get_balance."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Check wallet balance")
    parser.add_argument("--chain", required=True, help="Chain (solana, bnb)")
    parser.add_argument("--wallet", required=True, help="Wallet address")
    parser.add_argument("--token", help="Token address (optional, default: native)")
    
    args = parser.parse_args()
    
    balance = get_balance(args.chain, args.wallet, args.token)
    
    if balance is not None:
        token_name = args.token or ("SOL" if args.chain == "solana" else "BNB")
        print(f"Balance: {balance} {token_name}")
        sys.exit(0)
    else:
        print("Failed to get balance", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/get_price.py

```python
#!/usr/bin/env python3
"""
Get token price from DEX liquidity pools.
Supports Solana (Raydium) and BNB Chain (PancakeSwap).
"""

import sys
import requests
from typing import Optional


def get_token_price_solana(token_address: str, quote_token: str = "SOL") -> float:
    """
    Get token price on Solana via Jupiter API.
    
    Args:
        token_address: Token mint address
        quote_token: Quote currency (SOL, USDC, etc.)
    
    Returns:
        Price in quote token
    """
    # Jupiter Price API
    url = f"https://price.jup.ag/v4/price?ids={token_address}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if token_address in data.get("data", {}):
            price_data = data["data"][token_address]
            return float(price_data.get("price", 0))
        else:
            raise ValueError(f"Token {token_address} not found")
    
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch price: {e}")


def get_token_price_bnb(token_address: str, quote_token: str = "BNB") -> float:
    """
    Get token price on BNB Chain via PancakeSwap API.
    
    Args:
        token_address: Token contract address
        quote_token: Quote currency (BNB, BUSD, etc.)
    
    Returns:
        Price in quote token
    """
    # PancakeSwap API v2
    url = f"https://api.pancakeswap.info/api/v2/tokens/{token_address}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if "data" in data and "price" in data["data"]:
            return float(data["data"]["price"])
        else:
            raise ValueError(f"Token {token_address} not found")
    
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch price: {e}")


def get_token_price(
    chain: str,
    token_address: str,
    quote_token: str = "native"
) -> Optional[float]:
    """
    Get token price across chains.
    
    Args:
        chain: Blockchain (solana, bnb)
        token_address: Token address/mint
        quote_token: Quote currency (native uses SOL/BNB)
    
    Returns:
        Token price or None if failed
    """
    chain = chain.lower()
    
    if quote_token == "native":
        quote_token = "SOL" if chain == "solana" else "BNB"
    
    try:
        if chain == "solana":
            return get_token_price_solana(token_address, quote_token)
        elif chain in ["bnb", "bsc", "bnb-chain"]:
            return get_token_price_bnb(token_address, quote_token)
        else:
            raise ValueError(f"Unsupported chain: {chain}")
    
    except Exception as e:
        print(f"Error getting price: {e}", file=sys.stderr)
        return None


def main():
    """CLI interface for get_price."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Get token price from DEX")
    parser.add_argument("--chain", required=True, help="Chain (solana, bnb)")
    parser.add_argument("--token", required=True, help="Token address/mint")
    parser.add_argument("--quote", default="native", help="Quote token (default: native)")
    
    args = parser.parse_args()
    
    price = get_token_price(args.chain, args.token, args.quote)
    
    if price is not None:
        print(f"Price: {price} {args.quote}")
        sys.exit(0)
    else:
        print("Failed to get price", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/monitor_pool.py

```python
#!/usr/bin/env python3
"""
Monitor liquidity pools on DEXs.
Get pool stats, liquidity, volume, and APY.
"""

import sys
import requests
from typing import Dict, Any, Optional


def get_pool_info_solana(token_a: str, token_b: str) -> Dict[str, Any]:
    """
    Get liquidity pool info on Solana (Raydium).
    
    Args:
        token_a: First token mint address
        token_b: Second token mint address
    
    Returns:
        Pool stats dictionary
    """
    # Use DexScreener API for pool data
    url = f"https://api.dexscreener.com/latest/dex/tokens/{token_a},{token_b}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        pairs = data.get("pairs", [])
        if not pairs:
            raise ValueError("No pool found for this pair")
        
        # Get the largest pool by liquidity
        pool = max(pairs, key=lambda p: float(p.get("liquidity", {}).get("usd", 0)))
        
        return {
            "pool_address": pool.get("pairAddress"),
            "dex": pool.get("dexId"),
            "liquidity": float(pool.get("liquidity", {}).get("usd", 0)),
            "volume_24h": float(pool.get("volume", {}).get("h24", 0)),
            "price_usd": float(pool.get("priceUsd", 0)),
            "price_change_24h": float(pool.get("priceChange", {}).get("h24", 0)),
            "txns_24h": pool.get("txns", {}).get("h24", {}),
            "fdv": float(pool.get("fdv", 0))
        }
    
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch pool info: {e}")


def get_pool_info_bnb(token_a: str, token_b: str) -> Dict[str, Any]:
    """
    Get liquidity pool info on BNB Chain (PancakeSwap).
    
    Args:
        token_a: First token address
        token_b: Second token address
    
    Returns:
        Pool stats dictionary
    """
    # Use DexScreener API
    url = f"https://api.dexscreener.com/latest/dex/tokens/{token_a},{token_b}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        pairs = data.get("pairs", [])
        if not pairs:
            raise ValueError("No pool found for this pair")
        
        # Filter for BSC/BNB Chain
        bsc_pairs = [p for p in pairs if p.get("chainId") == "bsc"]
        
        if not bsc_pairs:
            raise ValueError("No BSC pool found for this pair")
        
        pool = max(bsc_pairs, key=lambda p: float(p.get("liquidity", {}).get("usd", 0)))
        
        return {
            "pool_address": pool.get("pairAddress"),
            "dex": pool.get("dexId"),
            "liquidity": float(pool.get("liquidity", {}).get("usd", 0)),
            "volume_24h": float(pool.get("volume", {}).get("h24", 0)),
            "price_usd": float(pool.get("priceUsd", 0)),
            "price_change_24h": float(pool.get("priceChange", {}).get("h24", 0)),
            "txns_24h": pool.get("txns", {}).get("h24", {}),
            "fdv": float(pool.get("fdv", 0))
        }
    
    except requests.RequestException as e:
        raise RuntimeError(f"Failed to fetch pool info: {e}")


def get_pool_info(
    chain: str,
    token_a: str,
    token_b: str
) -> Optional[Dict[str, Any]]:
    """
    Get liquidity pool info across chains.
    
    Args:
        chain: Blockchain (solana, bnb)
        token_a: First token address
        token_b: Second token address
    
    Returns:
        Pool stats or None if failed
    """
    chain = chain.lower()
    
    try:
        if chain == "solana":
            return get_pool_info_solana(token_a, token_b)
        elif chain in ["bnb", "bsc", "bnb-chain"]:
            return get_pool_info_bnb(token_a, token_b)
        else:
            raise ValueError(f"Unsupported chain: {chain}")
    
    except Exception as e:
        print(f"Error getting pool info: {e}", file=sys.stderr)
        return None


def main():
    """CLI interface for monitor_pool."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Monitor liquidity pool")
    parser.add_argument("--chain", required=True, help="Chain (solana, bnb)")
    parser.add_argument("--token-a", required=True, help="First token address")
    parser.add_argument("--token-b", required=True, help="Second token address")
    
    args = parser.parse_args()
    
    pool_info = get_pool_info(args.chain, args.token_a, args.token_b)
    
    if pool_info:
        print(f"\n📊 Pool Info ({args.chain.upper()})")
        print(f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        print(f"DEX: {pool_info['dex']}")
        print(f"Pool Address: {pool_info['pool_address']}")
        print(f"\n💰 Liquidity: ${pool_info['liquidity']:,.2f}")
        print(f"📈 24h Volume: ${pool_info['volume_24h']:,.2f}")
        print(f"💵 Price: ${pool_info['price_usd']:.6f}")
        print(f"📊 24h Change: {pool_info['price_change_24h']:.2f}%")
        
        txns = pool_info.get('txns_24h', {})
        if txns:
            print(f"\n🔄 24h Transactions:")
            print(f"  Buys: {txns.get('buys', 0)}")
            print(f"  Sells: {txns.get('sells', 0)}")
        
        if pool_info.get('fdv'):
            print(f"\n💎 FDV: ${pool_info['fdv']:,.2f}")
        
        sys.exit(0)
    else:
        print("❌ Failed to get pool info", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/pancakeswap_swap.py

```python
#!/usr/bin/env python3
"""
PancakeSwap-specific swap implementation.
Direct integration with PancakeSwap V2 router.
"""

import sys
from typing import Dict, Any
from swap import swap_bnb


def swap_on_pancakeswap(
    input_token: str,
    output_token: str,
    amount: float,
    slippage: float = 1.0,
    private_key: str = None,
    simulate: bool = False
) -> Dict[str, Any]:
    """
    Execute swap on PancakeSwap DEX.
    
    Wrapper around generic BNB swap with PancakeSwap-specific optimizations.
    
    Args:
        input_token: Input token address or symbol
        output_token: Output token address or symbol
        amount: Amount to swap
        slippage: Slippage tolerance (percentage)
        private_key: Wallet private key
        simulate: If True, only simulate
    
    Returns:
        Transaction result
    """
    # Use generic BNB swap (targets PancakeSwap router)
    return swap_bnb(
        input_token=input_token,
        output_token=output_token,
        amount=amount,
        slippage=slippage,
        private_key=private_key,
        simulate=simulate
    )


def main():
    """CLI interface for PancakeSwap swap."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Execute swap on PancakeSwap")
    parser.add_argument("--input", required=True, help="Input token address/symbol")
    parser.add_argument("--output", required=True, help="Output token address/symbol")
    parser.add_argument("--amount", type=float, required=True, help="Amount to swap")
    parser.add_argument("--slippage", type=float, default=1.0, help="Slippage (%)")
    parser.add_argument("--simulate", action="store_true", help="Simulate only")
    
    args = parser.parse_args()
    
    try:
        result = swap_on_pancakeswap(
            input_token=args.input,
            output_token=args.output,
            amount=args.amount,
            slippage=args.slippage,
            simulate=args.simulate
        )
        
        if result and result["success"]:
            print(f"✅ PancakeSwap swap successful!")
            print(f"Input: {result['input_amount']} {args.input}")
            print(f"Output: {result['output_amount']} {args.output}")
            
            if not args.simulate:
                print(f"Transaction: {result['hash']}")
            
            sys.exit(0)
        else:
            print("❌ Swap failed", file=sys.stderr)
            sys.exit(1)
    
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/raydium_swap.py

```python
#!/usr/bin/env python3
"""
Raydium-specific swap implementation.
Direct integration with Raydium AMM pools.
"""

import sys
from typing import Dict, Any
from swap import swap_solana


def swap_on_raydium(
    input_token: str,
    output_token: str,
    amount: float,
    slippage: float = 1.0,
    private_key: str = None,
    simulate: bool = False
) -> Dict[str, Any]:
    """
    Execute swap on Raydium DEX.
    
    Wrapper around generic Solana swap with Raydium-specific optimizations.
    
    Args:
        input_token: Input token mint or symbol
        output_token: Output token mint or symbol
        amount: Amount to swap
        slippage: Slippage tolerance (percentage)
        private_key: Wallet private key
        simulate: If True, only simulate
    
    Returns:
        Transaction result
    """
    # Use generic Solana swap (Jupiter routes through Raydium)
    return swap_solana(
        input_token=input_token,
        output_token=output_token,
        amount=amount,
        slippage=slippage,
        private_key=private_key,
        simulate=simulate
    )


def main():
    """CLI interface for Raydium swap."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Execute swap on Raydium")
    parser.add_argument("--input", required=True, help="Input token mint/symbol")
    parser.add_argument("--output", required=True, help="Output token mint/symbol")
    parser.add_argument("--amount", type=float, required=True, help="Amount to swap")
    parser.add_argument("--slippage", type=float, default=1.0, help="Slippage (%)")
    parser.add_argument("--simulate", action="store_true", help="Simulate only")
    
    args = parser.parse_args()
    
    try:
        result = swap_on_raydium(
            input_token=args.input,
            output_token=args.output,
            amount=args.amount,
            slippage=args.slippage,
            simulate=args.simulate
        )
        
        if result and result["success"]:
            print(f"✅ Raydium swap successful!")
            print(f"Input: {result['input_amount']} {args.input}")
            print(f"Output: {result['output_amount']} {args.output}")
            
            if not args.simulate:
                print(f"Signature: {result['signature']}")
            
            sys.exit(0)
        else:
            print("❌ Swap failed", file=sys.stderr)
            sys.exit(1)
    
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/swap.py

```python
#!/usr/bin/env python3
"""
Execute token swaps on DEXs.
Supports Solana (Raydium/Jupiter) and BNB Chain (PancakeSwap).
"""

import sys
import os
from typing import Optional, Dict, Any


class InsufficientFundsError(Exception):
    """Raised when wallet has insufficient balance."""
    pass


class SlippageExceededError(Exception):
    """Raised when price slippage exceeds tolerance."""
    pass


class RPCError(Exception):
    """Raised when RPC request fails."""
    pass


def swap_solana(
    input_token: str,
    output_token: str,
    amount: float,
    slippage: float,
    private_key: str,
    simulate: bool = False
) -> Dict[str, Any]:
    """
    Execute swap on Solana via Jupiter aggregator.
    
    Args:
        input_token: Input token mint or symbol (SOL, USDC, etc.)
        output_token: Output token mint or symbol
        amount: Amount to swap (in input token)
        slippage: Slippage tolerance (percentage)
        private_key: Wallet private key (base58)
        simulate: If True, only simulate (don't execute)
    
    Returns:
        Transaction result with signature
    """
    import requests
    from solana.rpc.api import Client
    from solana.transaction import Transaction
    import base58
    
    # Jupiter API
    JUPITER_API = "https://quote-api.jup.ag/v6"
    RPC_URL = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")
    
    client = Client(RPC_URL)
    
    try:
        # 1. Get quote
        quote_params = {
            "inputMint": input_token,
            "outputMint": output_token,
            "amount": int(amount * 1e9),  # Convert to lamports/smallest unit
            "slippageBps": int(slippage * 100)  # Convert to basis points
        }
        
        quote_response = requests.get(f"{JUPITER_API}/quote", params=quote_params, timeout=10)
        quote_response.raise_for_status()
        quote = quote_response.json()
        
        if "error" in quote:
            raise ValueError(f"Quote error: {quote['error']}")
        
        # 2. Get swap transaction
        swap_payload = {
            "quoteResponse": quote,
            "userPublicKey": base58.b58decode(private_key).hex(),
            "wrapUnwrapSOL": True
        }
        
        swap_response = requests.post(f"{JUPITER_API}/swap", json=swap_payload, timeout=10)
        swap_response.raise_for_status()
        swap_data = swap_response.json()
        
        if "error" in swap_data:
            raise ValueError(f"Swap error: {swap_data['error']}")
        
        # 3. Simulate or execute
        if simulate:
            return {
                "success": True,
                "simulated": True,
                "input_amount": amount,
                "output_amount": float(quote.get("outAmount", 0)) / 1e9,
                "price_impact": quote.get("priceImpactPct", 0)
            }
        
        # Decode and sign transaction
        tx_data = swap_data["swapTransaction"]
        transaction = Transaction.deserialize(bytes.fromhex(tx_data))
        
        # Send transaction
        response = client.send_transaction(transaction, private_key)
        signature = response.value
        
        return {
            "success": True,
            "signature": signature,
            "input_amount": amount,
            "output_amount": float(quote.get("outAmount", 0)) / 1e9
        }
    
    except requests.RequestException as e:
        raise RPCError(f"RPC request failed: {e}")
    except Exception as e:
        raise RuntimeError(f"Swap failed: {e}")


def swap_bnb(
    input_token: str,
    output_token: str,
    amount: float,
    slippage: float,
    private_key: str,
    simulate: bool = False
) -> Dict[str, Any]:
    """
    Execute swap on BNB Chain via PancakeSwap.
    
    Args:
        input_token: Input token address or symbol (BNB, BUSD, etc.)
        output_token: Output token address or symbol
        amount: Amount to swap (in input token)
        slippage: Slippage tolerance (percentage)
        private_key: Wallet private key (hex)
        simulate: If True, only simulate (don't execute)
    
    Returns:
        Transaction result with hash
    """
    from web3 import Web3
    
    RPC_URL = os.getenv("BNB_RPC_URL", "https://bsc-dataseed1.binance.org")
    ROUTER_ADDRESS = "0x10ED43C718714eb63d5aA57B78B54704E256024E"  # PancakeSwap V2
    
    w3 = Web3(Web3.HTTPProvider(RPC_URL))
    
    # PancakeSwap Router ABI (simplified)
    ROUTER_ABI = [
        {
            "inputs": [
                {"name": "amountIn", "type": "uint256"},
                {"name": "amountOutMin", "type": "uint256"},
                {"name": "path", "type": "address[]"},
                {"name": "to", "type": "address"},
                {"name": "deadline", "type": "uint256"}
            ],
            "name": "swapExactTokensForTokens",
            "outputs": [{"name": "amounts", "type": "uint256[]"}],
            "type": "function"
        },
        {
            "inputs": [
                {"name": "amountIn", "type": "uint256"},
                {"name": "path", "type": "address[]"}
            ],
            "name": "getAmountsOut",
            "outputs": [{"name": "amounts", "type": "uint256[]"}],
            "type": "function"
        }
    ]
    
    try:
        router = w3.eth.contract(address=ROUTER_ADDRESS, abi=ROUTER_ABI)
        account = w3.eth.account.from_key(private_key)
        
        # Build swap path
        path = [input_token, output_token]
        amount_in = w3.to_wei(amount, 'ether')
        
        # Get expected output
        amounts_out = router.functions.getAmountsOut(amount_in, path).call()
        expected_output = amounts_out[-1]
        
        # Calculate minimum output with slippage
        min_output = int(expected_output * (1 - slippage / 100))
        
        if simulate:
            return {
                "success": True,
                "simulated": True,
                "input_amount": amount,
                "output_amount": w3.from_wei(expected_output, 'ether'),
                "min_output": w3.from_wei(min_output, 'ether')
            }
        
        # Build transaction
        import time
        deadline = int(time.time()) + 300  # 5 minutes
        
        tx = router.functions.swapExactTokensForTokens(
            amount_in,
            min_output,
            path,
            account.address,
            deadline
        ).build_transaction({
            'from': account.address,
            'gas': 200000,
            'gasPrice': w3.eth.gas_price,
            'nonce': w3.eth.get_transaction_count(account.address)
        })
        
        # Sign and send
        signed_tx = w3.eth.account.sign_transaction(tx, private_key)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
        
        return {
            "success": True,
            "hash": tx_hash.hex(),
            "input_amount": amount,
            "output_amount": w3.from_wei(expected_output, 'ether')
        }
    
    except Exception as e:
        raise RuntimeError(f"Swap failed: {e}")


def execute_swap(
    chain: str,
    input_token: str,
    output_token: str,
    amount: float,
    slippage: float = 1.0,
    private_key: Optional[str] = None,
    simulate: bool = False
) -> Optional[Dict[str, Any]]:
    """
    Execute swap across chains.
    
    Args:
        chain: Blockchain (solana, bnb)
        input_token: Input token address/symbol
        output_token: Output token address/symbol
        amount: Amount to swap
        slippage: Slippage tolerance (percentage, default 1%)
        private_key: Wallet private key (from env if not provided)
        simulate: If True, only simulate
    
    Returns:
        Transaction result or None if failed
    """
    chain = chain.lower()
    
    # Get private key from env if not provided
    if private_key is None:
        env_var = "SOLANA_PRIVATE_KEY" if chain == "solana" else "BNB_PRIVATE_KEY"
        private_key = os.getenv(env_var)
        
        if not private_key:
            raise ValueError(f"Private key not provided and {env_var} not set")
    
    try:
        if chain == "solana":
            return swap_solana(input_token, output_token, amount, slippage, private_key, simulate)
        elif chain in ["bnb", "bsc", "bnb-chain"]:
            return swap_bnb(input_token, output_token, amount, slippage, private_key, simulate)
        else:
            raise ValueError(f"Unsupported chain: {chain}")
    
    except Exception as e:
        print(f"Error executing swap: {e}", file=sys.stderr)
        return None


def main():
    """CLI interface for swap."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Execute token swap on DEX")
    parser.add_argument("--chain", required=True, help="Chain (solana, bnb)")
    parser.add_argument("--input", required=True, help="Input token address/symbol")
    parser.add_argument("--output", required=True, help="Output token address/symbol")
    parser.add_argument("--amount", type=float, required=True, help="Amount to swap")
    parser.add_argument("--slippage", type=float, default=1.0, help="Slippage tolerance (%%)")
    parser.add_argument("--simulate", action="store_true", help="Simulate only (dry run)")
    
    args = parser.parse_args()
    
    result = execute_swap(
        args.chain,
        args.input,
        args.output,
        args.amount,
        args.slippage,
        simulate=args.simulate
    )
    
    if result and result["success"]:
        print(f"✅ Swap successful!")
        print(f"Input: {result['input_amount']} {args.input}")
        print(f"Output: {result['output_amount']} {args.output}")
        
        if not args.simulate:
            sig_key = "signature" if args.chain == "solana" else "hash"
            print(f"Transaction: {result.get(sig_key)}")
        
        sys.exit(0)
    else:
        print("❌ Swap failed", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

