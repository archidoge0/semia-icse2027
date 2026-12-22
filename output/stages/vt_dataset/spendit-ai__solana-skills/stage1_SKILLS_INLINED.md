---
name: solana
description: Solana wallet operations - create wallets, check balances, send SOL/tokens, swap via Jupiter, launch tokens on Pump.fun
triggers:
  - solana
  - wallet
  - sol balance
  - send sol
  - send token
  - swap
  - jupiter
  - pumpfun
  - pump.fun
  - launch token
metadata:
  clawdbot:
    emoji: "◎"
    requires:
      env:
        - SOLANA_PRIVATE_KEY
        - JUPITER_API_KEY
    primaryEnv: SOLANA_PRIVATE_KEY
---

# Solana Wallet ◎

Solana wallet management and token operations for AI agents.

## Setup

```bash
pip install -r requirements.txt
```

## Initialize Wallet

First, create a new wallet and save the private key to your `.env` file:

```bash
python3 {baseDir}/scripts/initialize.py
```

This will:
- Generate a new Solana keypair
- Display the public key (wallet address)
- Save the private key in base58 format to `.env` as `SOLANA_PRIVATE_KEY`

**IMPORTANT**: After running initialize.py, export the private key to your environment:
```bash
export SOLANA_PRIVATE_KEY=$(grep SOLANA_PRIVATE_KEY .env | cut -d '=' -f2)
```

Or source the .env file:
```bash
source .env
```

## Wallet Operations

### Check SOL Balance
```bash
python3 {baseDir}/scripts/wallet.py balance
python3 {baseDir}/scripts/wallet.py balance <wallet_address>
```

### Check Token Balance
```bash
python3 {baseDir}/scripts/wallet.py token-balance <token_mint_address>
python3 {baseDir}/scripts/wallet.py token-balance <token_mint_address> --owner <wallet_address>
```

### Send SOL
```bash
python3 {baseDir}/scripts/wallet.py send <recipient_address> <amount_in_sol>
```

### Send SPL Token
```bash
python3 {baseDir}/scripts/wallet.py send-token <token_mint_address> <recipient_address> <amount>
```

### Get Wallet Address
```bash
python3 {baseDir}/scripts/wallet.py address
```

## Jupiter Swaps

### Get Swap Quote
```bash
python3 {baseDir}/scripts/jup_swap.py quote <input_token> <output_token> <amount>
python3 {baseDir}/scripts/jup_swap.py quote SOL USDC 1
```

### Execute Swap
```bash
python3 {baseDir}/scripts/jup_swap.py swap <input_token> <output_token> <amount>
python3 {baseDir}/scripts/jup_swap.py swap SOL USDC 0.1
```

### List Known Tokens
```bash
python3 {baseDir}/scripts/jup_swap.py tokens
```

Token symbols: SOL, USDC, USDT, BONK, JUP, RAY, PYTH (or use full mint addresses)

## Pump.fun Token Launch

### Launch Token
```bash
python3 {baseDir}/scripts/pumpfun.py launch --name "Token Name" --symbol "TKN" --image ./logo.png
```

### Launch with Dev Buy
```bash
python3 {baseDir}/scripts/pumpfun.py launch --name "Token Name" --symbol "TKN" --image ./logo.png --buy 0.5
```

### Launch with Custom Mint (Vanity Address)
```bash
python3 {baseDir}/scripts/pumpfun.py launch --name "Token Name" --symbol "TKN" --image ./logo.png --mint-key <base58_key>
```

Use vanity addresses ending in 'pump' for more legit-looking tokens. Generate with:
```bash
solana-keygen grind --ends-with pump:1
```

### Options
- `--name` - Token name (required)
- `--symbol` - Token symbol (required)
- `--image` - Path to token image (required)
- `--description` or `-d` - Token description
- `--buy` or `-b` - Dev buy amount in SOL
- `--mint-key` or `-m` - Custom mint private key (base58)

## Network Configuration

By default, wallet operations run on **mainnet**. Use `--network` to switch:

```bash
python3 {baseDir}/scripts/wallet.py balance --network devnet
python3 {baseDir}/scripts/wallet.py balance --network testnet
```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `SOLANA_PRIVATE_KEY` | Base58-encoded private key (required) |
| `JUPITER_API_KEY` | Jupiter API key for swaps (required) |
| `SOLANA_RPC_URL` | Custom RPC endpoint (optional) |

## Examples

```bash
# Initialize new wallet
python3 {baseDir}/scripts/initialize.py

# Check your SOL balance
python3 {baseDir}/scripts/wallet.py balance

# Send 0.1 SOL to another wallet
python3 {baseDir}/scripts/wallet.py send 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU 0.1

# Check USDC balance (mainnet USDC mint)
python3 {baseDir}/scripts/wallet.py token-balance EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v

# Send 10 USDC to another wallet
python3 {baseDir}/scripts/wallet.py send-token EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU 10

# Quote swap: 1 SOL to USDC
python3 {baseDir}/scripts/jup_swap.py quote SOL USDC 1

# Swap 0.5 SOL to USDC
python3 {baseDir}/scripts/jup_swap.py swap SOL USDC 0.5

# Launch token on Pump.fun
python3 {baseDir}/scripts/pumpfun.py launch --name "My Token" --symbol "MTK" --image ./logo.png

# Launch with dev buy
python3 {baseDir}/scripts/pumpfun.py launch --name "My Token" --symbol "MTK" --image ./logo.png --buy 1
```

## Common Token Mints (Mainnet)

| Token | Mint Address |
|-------|--------------|
| USDC | `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v` |
| USDT | `Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB` |
| BONK | `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263` |

## When to Use

- **Create wallets** for new Solana accounts
- **Check balances** of SOL or any SPL token
- **Send SOL** for payments or transfers
- **Send tokens** for SPL token transfers
- **Swap tokens** via Jupiter aggregator
- **Launch tokens** on Pump.fun with custom images and dev buys
- **Devnet testing** with `--network devnet`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spendit-ai",
  "slug": "solana-skills",
  "displayName": "Solana",
  "latest": {
    "version": "0.1.2",
    "publishedAt": 1769437935228,
    "commit": "https://github.com/clawdbot/skills/commit/f7426a85ec90fa336c47c27ef195c1096175eec1"
  },
  "history": [
    {
      "version": "0.1.1",
      "publishedAt": 1769389616647,
      "commit": "https://github.com/clawdbot/skills/commit/ded2f0ec1cb65a12dc1b82e8e4778517db51d329"
    }
  ]
}
```

### requirements.txt

```text
solana>=0.34.0
solders>=0.21.0
base58>=2.1.0
python-dotenv>=1.0.0
aiohttp>=3.9.0
```

### scripts/initialize.py

```python
#!/usr/bin/env python3
"""
Solana Wallet Initialization
Creates a new wallet and saves the private key to .env file
"""

import os
import sys
from pathlib import Path

try:
    from solders.keypair import Keypair
    import base58
except ImportError:
    print("Error: Required packages not installed.")
    print("Run: pip install solana solders base58")
    sys.exit(1)


def create_wallet():
    """Generate a new Solana keypair."""
    keypair = Keypair()
    return keypair


def save_to_env(private_key_base58: str, env_path: Path = None):
    """Save private key to .env file."""
    if env_path is None:
        env_path = Path.cwd() / ".env"
    
    env_content = {}
    
    # Read existing .env if it exists
    if env_path.exists():
        with open(env_path, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    env_content[key] = value
    
    # Update or add SOLANA_PRIVATE_KEY
    env_content["SOLANA_PRIVATE_KEY"] = private_key_base58
    
    # Write back to .env
    with open(env_path, "w") as f:
        for key, value in env_content.items():
            f.write(f"{key}={value}\n")
    
    return env_path


def main():
    print("◎ Solana Wallet Initialization\n")
    
    # Check if wallet already exists
    existing_key = os.environ.get("SOLANA_PRIVATE_KEY")
    env_path = Path.cwd() / ".env"
    
    if env_path.exists():
        with open(env_path, "r") as f:
            content = f.read()
            if "SOLANA_PRIVATE_KEY=" in content:
                print("⚠️  Warning: SOLANA_PRIVATE_KEY already exists in .env")
                response = input("Do you want to create a new wallet? This will overwrite the existing key. (y/N): ")
                if response.lower() != "y":
                    print("Aborted.")
                    sys.exit(0)
    
    # Create new wallet
    keypair = create_wallet()
    
    # Get public key (wallet address)
    public_key = str(keypair.pubkey())
    
    # Get private key as bytes and encode to base58
    # The keypair's secret() returns the full 64-byte secret (32-byte seed + 32-byte public key)
    private_key_bytes = bytes(keypair)
    private_key_base58 = base58.b58encode(private_key_bytes).decode("utf-8")
    
    # Save to .env
    saved_path = save_to_env(private_key_base58, env_path)
    
    print("✅ New wallet created!\n")
    print(f"📍 Public Key (Address): {public_key}")
    print(f"💾 Private key saved to: {saved_path}")
    print()
    print("⚠️  IMPORTANT: Keep your private key safe! Never share it.")
    print()
    print("To use the wallet, export the private key to your environment:")
    print()
    print("  export SOLANA_PRIVATE_KEY=$(grep SOLANA_PRIVATE_KEY .env | cut -d '=' -f2)")
    print()
    print("Or source the .env file:")
    print()
    print("  source .env")
    print()
    print(f"Fund your wallet by sending SOL to: {public_key}")


if __name__ == "__main__":
    main()
```

### scripts/jup_swap.py

```python
#!/usr/bin/env python3
"""
Jupiter Swap Operations
Usage: python3 jup_swap.py <command> [args]

Commands:
  quote <input_mint> <output_mint> <amount>   Get swap quote
  swap <input_mint> <output_mint> <amount>    Execute swap
"""

import os
import sys
import asyncio
import argparse
import base64
from decimal import Decimal
from typing import Optional, Dict, Any

try:
    import aiohttp
    import base58
    from solders.keypair import Keypair
    from solders.pubkey import Pubkey
    from solders.transaction import VersionedTransaction
except ImportError as e:
    print(f"Error: Required packages not installed. Missing: {e.name}")
    print("Run: pip install solana solders base58 aiohttp")
    sys.exit(1)


# Jupiter Ultra API
JUPITER_ULTRA_API_URL = os.environ.get(
    "JUPITER_API_URL", "https://api.jup.ag/ultra/v1")

# Common token mints
TOKENS = {
    # Native
    "SOL": "So11111111111111111111111111111111111111112",
    # Stablecoins
    "USDC": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
    "USDT": "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB",
    "PYUSD": "2b1kV6DkPAnxd5ixfnxCpjxmKwqjjaYmCZfHsFu24GXo",
    "USDS": "USDSwr9ApdHk5bvJKMjzff41FfuX8bSxdKcR81vTwcA",
    "USDG": "2u1tszSeqZ3qBWF3uNGPFc8TzMk2tdiwknnRMWGWjGWH",
    "USD1": "USD1ttGY1N17NEEHLmELoaybftRBUSErhqYiQzvEmuB",
    "CASH": "CASHx9KJUStyftLFWGvEVf59SGeG9sh5FfcnZMVPCASH",
    # Wrapped assets
    "ETH": "7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs",
    "CBBTC": "cbbtcf3aa214zXHbiAZQwf4122FBYbraNdFqgw4iMij",
    # LST
    "JITOSOL": "J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn",
    # DeFi
    "JUP": "JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN",
    "JLP": "27G8MtK7VtTcCHkpASjSDdkWWYfoqT6ggEuKidVJidD4",
    "RAY": "4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R",
    "PYTH": "HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3",
    # Memes
    "PUMP": "pumpCmXqMfrsAkQ5r49WcJnRayYRqmXz6ae8H7H9Dfn",
    "BONK": "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263",
    "FARTCOIN": "9BB6NFEcjBCtnNLFko2FqVQBq8HHM13kCyYcdQbgpump",
    "TRUMP": "6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN",
}

# Token decimals (for display)
TOKEN_DECIMALS = {
    "So11111111111111111111111111111111111111112": 9,   # SOL
    "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v": 6,  # USDC
    "Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB": 6,  # USDT
    "2b1kV6DkPAnxd5ixfnxCpjxmKwqjjaYmCZfHsFu24GXo": 6,  # PYUSD
    "USDSwr9ApdHk5bvJKMjzff41FfuX8bSxdKcR81vTwcA": 6,   # USDS
    "2u1tszSeqZ3qBWF3uNGPFc8TzMk2tdiwknnRMWGWjGWH": 6,  # USDG
    "USD1ttGY1N17NEEHLmELoaybftRBUSErhqYiQzvEmuB": 6,   # USD1
    "CASHx9KJUStyftLFWGvEVf59SGeG9sh5FfcnZMVPCASH": 6,  # CASH
    "7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs": 8,  # ETH
    "cbbtcf3aa214zXHbiAZQwf4122FBYbraNdFqgw4iMij": 8,   # cbBTC
    "J1toso1uCk3RLmjorhTtrVwY9HJ7X8V9yYac6Y7kGCPn": 9,  # JitoSOL
    "JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN": 6,   # JUP
    "27G8MtK7VtTcCHkpASjSDdkWWYfoqT6ggEuKidVJidD4": 6,  # JLP
    "4k3Dyjzvzp8eMZWUXbBCjEvwSkkk59S5iCNLY3QrkX6R": 6,  # RAY
    "HZ1JovNiVvGrGNiiYvEozEVgZ58xaU3RKwX8eACQBCt3": 6,  # PYTH
    "pumpCmXqMfrsAkQ5r49WcJnRayYRqmXz6ae8H7H9Dfn": 6,   # PUMP
    "DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263": 5,  # BONK
    "9BB6NFEcjBCtnNLFko2FqVQBq8HHM13kCyYcdQbgpump": 6,  # Fartcoin
    "6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN": 6,  # TRUMP
}


def check_api_key() -> str:
    """Check Jupiter API key is set."""
    api_key = os.environ.get("JUPITER_API_KEY")
    if not api_key:
        print("Error: JUPITER_API_KEY environment variable not set.")
        print("Get your API key from https://portal.jup.ag/ and export it:")
        print("  export JUPITER_API_KEY=your_api_key_here")
        sys.exit(1)
    return api_key


def get_keypair() -> Keypair:
    """Load keypair from environment variable."""
    private_key = os.environ.get("SOLANA_PRIVATE_KEY")

    if not private_key:
        print("Error: SOLANA_PRIVATE_KEY environment variable not set.")
        print("Run initialize.py first to create a wallet, then export the key:")
        print(
            "  export SOLANA_PRIVATE_KEY=$(grep SOLANA_PRIVATE_KEY .env | cut -d '=' -f2)")
        sys.exit(1)

    try:
        key_bytes = base58.b58decode(private_key)
        return Keypair.from_bytes(key_bytes)
    except Exception as e:
        print(f"Error: Invalid private key format: {e}")
        sys.exit(1)


def resolve_mint(mint_or_symbol: str) -> str:
    """Resolve token symbol to mint address."""
    upper = mint_or_symbol.upper()
    if upper in TOKENS:
        return TOKENS[upper]
    return mint_or_symbol


def get_token_name(mint: str) -> str:
    """Get token symbol from mint address."""
    for symbol, address in TOKENS.items():
        if address == mint:
            return symbol
    return mint[:8] + "..."


def format_amount(amount: int, mint: str) -> str:
    """Format raw amount to human-readable."""
    decimals = TOKEN_DECIMALS.get(mint, 9)
    value = Decimal(amount) / Decimal(10 ** decimals)
    return f"{value:.{decimals}f}".rstrip('0').rstrip('.')


def parse_amount(amount: str, mint: str) -> int:
    """Parse human-readable amount to raw units."""
    decimals = TOKEN_DECIMALS.get(mint, 9)
    value = Decimal(amount)
    return int(value * Decimal(10 ** decimals))


async def get_quote(
    input_mint: str,
    output_mint: str,
    amount: int,
    taker: str
) -> Optional[Dict[str, Any]]:
    """Get swap quote from Jupiter Ultra API."""
    api_key = check_api_key()

    headers = {
        "Accept": "application/json",
        "x-api-key": api_key,
    }

    params = {
        "inputMint": input_mint,
        "outputMint": output_mint,
        "amount": str(amount),
        "taker": taker,
        "swapMode": "ExactIn",
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                f"{JUPITER_ULTRA_API_URL}/order",
                params=params,
                headers=headers
            ) as response:
                if response.status != 200:
                    error_data = await response.text()
                    print(
                        f"Error: Jupiter API error ({response.status}): {error_data}")
                    return None

                data = await response.json()

                if data.get('error') or data.get('errorMessage'):
                    print(
                        f"Error: {data.get('error') or data.get('errorMessage')}")
                    return None

                return data
    except Exception as e:
        print(f"Error: Failed to get quote: {e}")
        return None


async def execute_swap(
    signed_tx: VersionedTransaction,
    request_id: str
) -> Optional[Dict[str, Any]]:
    """Execute signed transaction via Jupiter Ultra API."""
    api_key = check_api_key()

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "x-api-key": api_key,
    }

    serialized_tx = base64.b64encode(bytes(signed_tx)).decode('utf-8')

    payload = {
        "signedTransaction": serialized_tx,
        "requestId": request_id
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                f"{JUPITER_ULTRA_API_URL}/execute",
                json=payload,
                headers=headers
            ) as response:
                if response.status != 200:
                    error_data = await response.text()
                    print(
                        f"Error: Execute failed ({response.status}): {error_data}")
                    return None

                result = await response.json()
                return result
    except Exception as e:
        print(f"Error: Failed to execute: {e}")
        return None


def cmd_quote(args):
    """Get swap quote."""
    input_mint = resolve_mint(args.input_mint)
    output_mint = resolve_mint(args.output_mint)

    # Parse amount
    amount = parse_amount(args.amount, input_mint)

    # Need a taker address for quote
    keypair = get_keypair()
    taker = str(keypair.pubkey())

    print(f"◎ Getting quote...")
    print(f"  Input: {get_token_name(input_mint)}")
    print(f"  Output: {get_token_name(output_mint)}")
    print(f"  Amount: {args.amount}")

    result = asyncio.run(get_quote(input_mint, output_mint, amount, taker))

    if not result:
        sys.exit(1)

    in_amount = int(result.get("inAmount", 0))
    out_amount = int(result.get("outAmount", 0))
    price_impact = result.get("priceImpactPct", "0")

    print(f"\n◎ Quote:")
    print(
        f"  You pay: {format_amount(in_amount, input_mint)} {get_token_name(input_mint)}")
    print(
        f"  You get: {format_amount(out_amount, output_mint)} {get_token_name(output_mint)}")
    print(f"  Price impact: {price_impact}%")
    print(f"  Router: {result.get('router', 'N/A')}")

    # Calculate rate
    if in_amount > 0 and out_amount > 0:
        in_dec = TOKEN_DECIMALS.get(input_mint, 9)
        out_dec = TOKEN_DECIMALS.get(output_mint, 9)
        rate = (Decimal(out_amount) / Decimal(10 ** out_dec)) / \
            (Decimal(in_amount) / Decimal(10 ** in_dec))
        print(
            f"  Rate: 1 {get_token_name(input_mint)} = {rate:.6f} {get_token_name(output_mint)}")


def cmd_swap(args):
    """Execute swap."""
    input_mint = resolve_mint(args.input_mint)
    output_mint = resolve_mint(args.output_mint)

    # Parse amount
    amount = parse_amount(args.amount, input_mint)

    keypair = get_keypair()
    taker = str(keypair.pubkey())

    print(f"◎ Preparing swap...")
    print(f"  From: {keypair.pubkey()}")
    print(f"  Input: {args.amount} {get_token_name(input_mint)}")
    print(f"  Output: {get_token_name(output_mint)}")

    # Get quote and transaction
    result = asyncio.run(get_quote(input_mint, output_mint, amount, taker))

    if not result:
        sys.exit(1)

    if not result.get("transaction"):
        print("Error: No transaction returned from API")
        sys.exit(1)

    out_amount = int(result.get("outAmount", 0))
    price_impact = result.get("priceImpactPct", "0")
    request_id = result.get("requestId")

    print(f"\n◎ Quote:")
    print(
        f"  You get: ~{format_amount(out_amount, output_mint)} {get_token_name(output_mint)}")
    print(f"  Price impact: {price_impact}%")

    # Decode and sign transaction
    try:
        tx_bytes = base64.b64decode(result["transaction"])
        unsigned_tx = VersionedTransaction.from_bytes(tx_bytes)
        signed_tx = VersionedTransaction(unsigned_tx.message, [keypair])
    except Exception as e:
        print(f"Error: Failed to sign transaction: {e}")
        sys.exit(1)

    print("\n◎ Executing swap...")

    # Execute via Jupiter API
    exec_result = asyncio.run(execute_swap(signed_tx, request_id))

    if exec_result and exec_result.get("status") == "Success":
        signature = exec_result.get("signature")
        print(f"\n✅ Swap successful!")
        print(f"◎ Signature: {signature}")
        print(f"◎ Explorer: https://solscan.io/tx/{signature}")
    else:
        error = exec_result.get("error") if exec_result else "Unknown error"
        print(f"\n❌ Swap failed: {error}")
        sys.exit(1)


def cmd_tokens(args):
    """List known tokens."""
    print("◎ Known Tokens:\n")
    print(f"  {'Symbol':<8} {'Mint Address':<50} {'Decimals'}")
    print(f"  {'-'*8} {'-'*50} {'-'*8}")
    for symbol, mint in TOKENS.items():
        decimals = TOKEN_DECIMALS.get(mint, "?")
        print(f"  {symbol:<8} {mint:<50} {decimals}")


def main():
    parser = argparse.ArgumentParser(
        description="Jupiter Swap Operations",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  jup_swap.py quote SOL USDC 1           Quote swapping 1 SOL to USDC
  jup_swap.py quote USDC SOL 100         Quote swapping 100 USDC to SOL
  jup_swap.py swap SOL USDC 0.1          Swap 0.1 SOL to USDC
  jup_swap.py tokens                     List known tokens

Token symbols: SOL, USDC, USDT, ETH, CBBTC, JUP, BONK, TRUMP, etc.
Or use full mint addresses. Run 'tokens' to see all.

Environment variables (required):
  SOLANA_PRIVATE_KEY    Base58 private key
  JUPITER_API_KEY       Jupiter API key (get from https://portal.jup.ag/)
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # quote command
    quote_parser = subparsers.add_parser("quote", help="Get swap quote")
    quote_parser.add_argument(
        "input_mint", help="Input token (symbol or mint)")
    quote_parser.add_argument(
        "output_mint", help="Output token (symbol or mint)")
    quote_parser.add_argument("amount", help="Amount to swap")
    quote_parser.set_defaults(func=cmd_quote)

    # swap command
    swap_parser = subparsers.add_parser("swap", help="Execute swap")
    swap_parser.add_argument("input_mint", help="Input token (symbol or mint)")
    swap_parser.add_argument(
        "output_mint", help="Output token (symbol or mint)")
    swap_parser.add_argument("amount", help="Amount to swap")
    swap_parser.set_defaults(func=cmd_swap)

    # tokens command
    tokens_parser = subparsers.add_parser("tokens", help="List known tokens")
    tokens_parser.set_defaults(func=cmd_tokens)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()
```

### scripts/pumpfun.py

```python
#!/usr/bin/env python3
"""
Pump.fun Token Launch
Usage: python3 pumpfun.py launch --name "Token" --symbol "TKN" --image ./image.png [--buy 0.1]

Commands:
  launch    Launch a new token on pump.fun with optional dev buy
"""

import os
import sys
import asyncio
import argparse
import struct
import json
import mimetypes
from pathlib import Path
from decimal import Decimal
from typing import Optional, Dict, Any, Tuple

try:
    import aiohttp
    import base58
    from solders.keypair import Keypair
    from solders.pubkey import Pubkey
    from solders.instruction import Instruction, AccountMeta
    from solders.system_program import ID as SYSTEM_PROGRAM_ID
    from solders.transaction import VersionedTransaction
    from solders.message import MessageV0
    from solana.rpc.api import Client
    from solana.rpc.commitment import Confirmed
    from solana.rpc.types import TxOpts
    from spl.token.instructions import get_associated_token_address
except ImportError as e:
    print(f"Error: Required packages not installed. Missing: {e.name}")
    print("Run: pip install solana solders base58 aiohttp spl-token")
    sys.exit(1)


# Pump.fun constants
PUMP_PROGRAM_ID = Pubkey.from_string("6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P")
PUMP_GLOBAL = Pubkey.from_string("4wTV1YmiEkRvAtNtsSGPtUrqRYQMe5SKy2uB4Jjaxnjf")
PUMP_FEE_RECIPIENT = Pubkey.from_string("CebN5WGQ4jvEPvsVU4EoHEpgzq1VV7AbicfhtW4xC9iM")
PUMP_EVENT_AUTHORITY = Pubkey.from_string("Ce6TQqeHC9p8KetsN6JsjHK7UTZk7nasjjnr7XxXp9F1")
TOKEN_2022_PROGRAM_ID = Pubkey.from_string("TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb")
ASSOCIATED_TOKEN_PROGRAM_ID = Pubkey.from_string("ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL")
MAYHEM_PROGRAM_ID = Pubkey.from_string("MAyhSmzXzV1pTf7LsNkrNwkWKTo4ougAJ1PPg47MD4e")

# Bonding curve constants
LAMPORTS_PER_SOL = 1_000_000_000
TOKEN_DECIMALS = 1_000_000  # 6 decimals
INITIAL_VIRTUAL_SOL = 30.0

# Discriminators
CREATE_V2_DISCRIMINATOR = bytes([214, 144, 76, 236, 95, 139, 49, 180])
BUY_DISCRIMINATOR = bytes.fromhex("66063d1201daebea")

# RPC
NETWORKS = {
    "mainnet": "https://api.mainnet-beta.solana.com",
    "devnet": "https://api.devnet.solana.com",
}


def get_keypair() -> Keypair:
    """Load keypair from environment variable."""
    private_key = os.environ.get("SOLANA_PRIVATE_KEY")
    if not private_key:
        print("Error: SOLANA_PRIVATE_KEY environment variable not set.")
        sys.exit(1)
    try:
        key_bytes = base58.b58decode(private_key)
        return Keypair.from_bytes(key_bytes)
    except Exception as e:
        print(f"Error: Invalid private key format: {e}")
        sys.exit(1)


def get_client(network: str = "mainnet") -> Client:
    """Get Solana RPC client."""
    rpc_url = os.environ.get("SOLANA_RPC_URL") or NETWORKS.get(network, NETWORKS["mainnet"])
    return Client(rpc_url)


def derive_mint_authority() -> Pubkey:
    """Derive mint authority PDA."""
    pda, _ = Pubkey.find_program_address([b"mint-authority"], PUMP_PROGRAM_ID)
    return pda


def derive_bonding_curve(mint: Pubkey) -> Pubkey:
    """Derive bonding curve PDA."""
    pda, _ = Pubkey.find_program_address([b"bonding-curve", bytes(mint)], PUMP_PROGRAM_ID)
    return pda


def derive_associated_bonding_curve(bonding_curve: Pubkey, mint: Pubkey) -> Pubkey:
    """Derive associated bonding curve (ATA for Token-2022)."""
    pda, _ = Pubkey.find_program_address(
        [bytes(bonding_curve), bytes(TOKEN_2022_PROGRAM_ID), bytes(mint)],
        ASSOCIATED_TOKEN_PROGRAM_ID
    )
    return pda


def derive_event_authority() -> Pubkey:
    """Derive event authority PDA."""
    pda, _ = Pubkey.find_program_address([b"__event_authority"], PUMP_PROGRAM_ID)
    return pda


def derive_global_params() -> Pubkey:
    """Derive global params PDA from Mayhem program."""
    pda, _ = Pubkey.find_program_address([b"global-params"], MAYHEM_PROGRAM_ID)
    return pda


def derive_sol_vault() -> Pubkey:
    """Derive SOL vault PDA from Mayhem program."""
    pda, _ = Pubkey.find_program_address([b"sol-vault"], MAYHEM_PROGRAM_ID)
    return pda


def derive_mayhem_state(mint: Pubkey) -> Pubkey:
    """Derive mayhem state PDA."""
    pda, _ = Pubkey.find_program_address([b"mayhem-state", bytes(mint)], MAYHEM_PROGRAM_ID)
    return pda


def derive_mayhem_token_vault(mayhem_state: Pubkey, mint: Pubkey) -> Pubkey:
    """Derive mayhem token vault ATA."""
    pda, _ = Pubkey.find_program_address(
        [bytes(mayhem_state), bytes(TOKEN_2022_PROGRAM_ID), bytes(mint)],
        ASSOCIATED_TOKEN_PROGRAM_ID
    )
    return pda


def derive_user_ata(user: Pubkey, mint: Pubkey) -> Pubkey:
    """Derive user's ATA for Token-2022."""
    pda, _ = Pubkey.find_program_address(
        [bytes(user), bytes(TOKEN_2022_PROGRAM_ID), bytes(mint)],
        ASSOCIATED_TOKEN_PROGRAM_ID
    )
    return pda


def derive_creator_vault(creator: Pubkey) -> Pubkey:
    """Derive creator vault PDA."""
    pda, _ = Pubkey.find_program_address([b"creator-vault", bytes(creator)], PUMP_PROGRAM_ID)
    return pda


def derive_global_volume_accumulator() -> Pubkey:
    """Return global volume accumulator address."""
    return Pubkey.from_string("Hq2wp8uJ9jCPsYgNHex8RtqdvMPfVGoYwjvF1ATiwn2Y")


def derive_user_volume_accumulator(user: Pubkey) -> Pubkey:
    """Derive user volume accumulator PDA."""
    pda, _ = Pubkey.find_program_address([b"user_volume_accumulator", bytes(user)], PUMP_PROGRAM_ID)
    return pda


def derive_fee_config() -> Pubkey:
    """Return fee config address."""
    return Pubkey.from_string("8Wf5TiAheLUqBrKXeYg2JtAFFMWtKdG2BSFgqUcPVwTt")


def derive_fee_program() -> Pubkey:
    """Return fee program address."""
    return Pubkey.from_string("pfeeUxB6jkeY1Hxd7CsFCAjcbHA9rWtchMGdZ6VojVZ")


def encode_string(s: str) -> bytes:
    """Encode string with length prefix (Borsh format)."""
    encoded = s.encode('utf-8')
    return struct.pack('<I', len(encoded)) + encoded


def create_create_v2_instruction(
    mint: Pubkey,
    user: Pubkey,
    name: str,
    symbol: str,
    uri: str,
    is_mayhem_mode: bool = False
) -> Instruction:
    """Create the createV2 instruction."""
    bonding_curve = derive_bonding_curve(mint)
    associated_bonding_curve = derive_associated_bonding_curve(bonding_curve, mint)
    mayhem_state = derive_mayhem_state(mint)
    mayhem_token_vault = derive_mayhem_token_vault(mayhem_state, mint)
    
    accounts = [
        AccountMeta(pubkey=mint, is_signer=True, is_writable=True),
        AccountMeta(pubkey=derive_mint_authority(), is_signer=False, is_writable=False),
        AccountMeta(pubkey=bonding_curve, is_signer=False, is_writable=True),
        AccountMeta(pubkey=associated_bonding_curve, is_signer=False, is_writable=True),
        AccountMeta(pubkey=PUMP_GLOBAL, is_signer=False, is_writable=False),
        AccountMeta(pubkey=user, is_signer=True, is_writable=True),
        AccountMeta(pubkey=SYSTEM_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=TOKEN_2022_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=ASSOCIATED_TOKEN_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=MAYHEM_PROGRAM_ID, is_signer=False, is_writable=True),
        AccountMeta(pubkey=derive_global_params(), is_signer=False, is_writable=False),
        AccountMeta(pubkey=derive_sol_vault(), is_signer=False, is_writable=True),
        AccountMeta(pubkey=mayhem_state, is_signer=False, is_writable=True),
        AccountMeta(pubkey=mayhem_token_vault, is_signer=False, is_writable=True),
        AccountMeta(pubkey=derive_event_authority(), is_signer=False, is_writable=False),
        AccountMeta(pubkey=PUMP_PROGRAM_ID, is_signer=False, is_writable=False),
    ]
    
    # Build instruction data
    data = bytearray()
    data.extend(CREATE_V2_DISCRIMINATOR)
    data.extend(encode_string(name))
    data.extend(encode_string(symbol))
    data.extend(encode_string(uri))
    data.extend(bytes(user))  # creator pubkey
    data.append(1 if is_mayhem_mode else 0)  # is_mayhem_mode bool
    
    return Instruction(PUMP_PROGRAM_ID, bytes(data), accounts)


def create_ata_instruction(
    payer: Pubkey,
    owner: Pubkey,
    mint: Pubkey
) -> Instruction:
    """Create ATA instruction for Token-2022."""
    ata = derive_user_ata(owner, mint)
    
    accounts = [
        AccountMeta(pubkey=payer, is_signer=True, is_writable=True),
        AccountMeta(pubkey=ata, is_signer=False, is_writable=True),
        AccountMeta(pubkey=owner, is_signer=False, is_writable=False),
        AccountMeta(pubkey=mint, is_signer=False, is_writable=False),
        AccountMeta(pubkey=SYSTEM_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=TOKEN_2022_PROGRAM_ID, is_signer=False, is_writable=False),
    ]
    
    return Instruction(ASSOCIATED_TOKEN_PROGRAM_ID, bytes(), accounts)


def create_buy_instruction(
    user: Keypair,
    mint: Pubkey,
    amount: int,
    max_sol_cost: int
) -> Instruction:
    """Create buy instruction for dev buy."""
    bonding_curve = derive_bonding_curve(mint)
    associated_bonding_curve = derive_associated_bonding_curve(bonding_curve, mint)
    user_ata = derive_user_ata(user.pubkey(), mint)
    creator_vault = derive_creator_vault(user.pubkey())
    
    accounts = [
        AccountMeta(pubkey=PUMP_GLOBAL, is_signer=False, is_writable=False),
        AccountMeta(pubkey=PUMP_FEE_RECIPIENT, is_signer=False, is_writable=True),
        AccountMeta(pubkey=mint, is_signer=False, is_writable=False),
        AccountMeta(pubkey=bonding_curve, is_signer=False, is_writable=True),
        AccountMeta(pubkey=associated_bonding_curve, is_signer=False, is_writable=True),
        AccountMeta(pubkey=user_ata, is_signer=False, is_writable=True),
        AccountMeta(pubkey=user.pubkey(), is_signer=True, is_writable=True),
        AccountMeta(pubkey=SYSTEM_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=TOKEN_2022_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=creator_vault, is_signer=False, is_writable=True),
        AccountMeta(pubkey=PUMP_EVENT_AUTHORITY, is_signer=False, is_writable=False),
        AccountMeta(pubkey=PUMP_PROGRAM_ID, is_signer=False, is_writable=False),
        AccountMeta(pubkey=derive_global_volume_accumulator(), is_signer=False, is_writable=True),
        AccountMeta(pubkey=derive_user_volume_accumulator(user.pubkey()), is_signer=False, is_writable=True),
        AccountMeta(pubkey=derive_fee_config(), is_signer=False, is_writable=False),
        AccountMeta(pubkey=derive_fee_program(), is_signer=False, is_writable=False),
    ]
    
    # Build instruction data
    data = bytearray()
    data.extend(BUY_DISCRIMINATOR)
    data.extend(struct.pack('<Q', amount))  # token amount
    data.extend(struct.pack('<Q', max_sol_cost))  # max SOL cost
    
    return Instruction(PUMP_PROGRAM_ID, bytes(data), accounts)


async def upload_to_ipfs(image_path: str, name: str, symbol: str, description: str) -> str:
    """
    Upload image and metadata to IPFS via pump.fun API.
    Returns the metadata URI.
    """
    print("◎ Uploading to IPFS...")
    
    # Read image file
    image_path = Path(image_path)
    if not image_path.exists():
        raise Exception(f"Image file not found: {image_path}")
    
    mime_type, _ = mimetypes.guess_type(str(image_path))
    if not mime_type or not mime_type.startswith('image/'):
        raise Exception(f"Invalid image file type: {mime_type}")
    
    with open(image_path, 'rb') as f:
        image_data = f.read()
    
    async with aiohttp.ClientSession() as session:
        # Step 1: Get presign URL for image
        print("  Getting presign URL for image...")
        async with session.get("https://pump.fun/api/ipfs-presign") as resp:
            if resp.status != 200:
                raise Exception(f"Failed to get presign URL: {await resp.text()}")
            presign_data = await resp.json()
            image_upload_url = presign_data["data"]
        
        # Step 2: Upload image
        print(f"  Uploading image ({image_path.name})...")
        form = aiohttp.FormData()
        form.add_field('file', image_data, filename=image_path.name, content_type=mime_type)
        form.add_field('network', 'public')
        form.add_field('name', image_path.name)
        
        async with session.post(image_upload_url, data=form, headers={"source": "sdk/file"}) as resp:
            if resp.status != 200:
                raise Exception(f"Failed to upload image: {await resp.text()}")
            image_result = await resp.json()
            image_cid = image_result["data"]["cid"]
            image_ipfs_url = f"https://ipfs.io/ipfs/{image_cid}"
        
        print(f"  Image uploaded: {image_ipfs_url}")
        
        # Step 3: Get presign URL for metadata
        print("  Getting presign URL for metadata...")
        async with session.get("https://pump.fun/api/ipfs-presign") as resp:
            if resp.status != 200:
                raise Exception(f"Failed to get presign URL: {await resp.text()}")
            presign_data = await resp.json()
            metadata_upload_url = presign_data["data"]
        
        # Step 4: Upload metadata JSON
        print("  Uploading metadata...")
        metadata = {
            "name": name,
            "symbol": symbol,
            "description": description,
            "image": image_ipfs_url,
            "showName": True,
            "createdOn": "https://pump.fun"
        }
        metadata_json = json.dumps(metadata)
        
        form = aiohttp.FormData()
        form.add_field('file', metadata_json, filename='data.json', content_type='application/json')
        form.add_field('network', 'public')
        form.add_field('name', 'data.json')
        
        async with session.post(metadata_upload_url, data=form) as resp:
            if resp.status != 200:
                raise Exception(f"Failed to upload metadata: {await resp.text()}")
            metadata_result = await resp.json()
            metadata_cid = metadata_result["data"]["cid"]
            metadata_uri = f"https://ipfs.io/ipfs/{metadata_cid}"
        
        print(f"  Metadata uploaded: {metadata_uri}")
        
    return metadata_uri


def calculate_tokens_for_sol(sol_amount: float) -> int:
    """Calculate expected tokens for SOL amount at initial curve state."""
    # At initial state: virtual_sol = 30, k = 32190005730 * 10^6
    k = 32190005730 * TOKEN_DECIMALS
    initial_tokens = 1073000191 * TOKEN_DECIMALS
    
    current_tokens = initial_tokens - (k / INITIAL_VIRTUAL_SOL)
    new_virtual_sol = INITIAL_VIRTUAL_SOL + sol_amount
    new_tokens = initial_tokens - (k / new_virtual_sol)
    tokens_received = new_tokens - current_tokens
    
    return int(max(0, tokens_received))


def cmd_launch(args):
    """Launch a new token on pump.fun."""
    keypair = get_keypair()
    client = get_client(args.network)
    
    print(f"◎ Pump.fun Token Launch")
    print(f"  Creator: {keypair.pubkey()}")
    print(f"  Name: {args.name}")
    print(f"  Symbol: {args.symbol}")
    print(f"  Image: {args.image}")
    if args.buy:
        print(f"  Dev buy: {args.buy} SOL")
    
    # Upload to IPFS
    try:
        metadata_uri = asyncio.run(upload_to_ipfs(
            args.image,
            args.name,
            args.symbol,
            args.description or ""
        ))
    except Exception as e:
        print(f"\n❌ IPFS upload failed: {e}")
        sys.exit(1)
    
    # Use provided mint key or generate random
    if args.mint_key:
        try:
            mint_keypair = Keypair.from_base58_string(args.mint_key)
            print(f"\n◎ Using custom mint: {mint_keypair.pubkey()}")
        except Exception as e:
            print(f"\n❌ Invalid mint key: {e}")
            sys.exit(1)
    else:
        mint_keypair = Keypair()
        print(f"\n◎ Generated mint: {mint_keypair.pubkey()}")
    
    mint = mint_keypair.pubkey()
    
    # Build instructions
    instructions = []
    
    # Create token instruction
    create_ix = create_create_v2_instruction(
        mint=mint,
        user=keypair.pubkey(),
        name=args.name,
        symbol=args.symbol,
        uri=metadata_uri,
        is_mayhem_mode=False
    )
    instructions.append(create_ix)
    
    # Optional dev buy
    if args.buy and args.buy > 0:
        sol_amount = float(args.buy)
        tokens_expected = calculate_tokens_for_sol(sol_amount)
        max_sol_lamports = int(sol_amount * 1.1 * LAMPORTS_PER_SOL)  # 10% slippage
        
        # Create user's ATA first (required before buy)
        ata_ix = create_ata_instruction(
            payer=keypair.pubkey(),
            owner=keypair.pubkey(),
            mint=mint
        )
        instructions.append(ata_ix)
        
        buy_ix = create_buy_instruction(
            user=keypair,
            mint=mint,
            amount=tokens_expected,
            max_sol_cost=max_sol_lamports
        )
        instructions.append(buy_ix)
        print(f"  Expected tokens: {tokens_expected / TOKEN_DECIMALS:,.0f}")
    
    # Build and send transaction
    print("\n◎ Sending transaction...")
    
    try:
        blockhash_resp = client.get_latest_blockhash(commitment=Confirmed)
        recent_blockhash = blockhash_resp.value.blockhash
        
        msg = MessageV0.try_compile(
            payer=keypair.pubkey(),
            instructions=instructions,
            address_lookup_table_accounts=[],
            recent_blockhash=recent_blockhash,
        )
        
        # Sign with both keypairs
        signers = [keypair, mint_keypair]
        tx = VersionedTransaction(msg, signers)
        
        opts = TxOpts(skip_preflight=True, preflight_commitment=Confirmed)
        result = client.send_transaction(tx, opts=opts)
        signature = result.value
        
        print(f"\n✅ Token launched!")
        print(f"◎ Mint: {mint}")
        print(f"◎ Signature: {signature}")
        print(f"◎ Pump.fun: https://pump.fun/coin/{mint}")
        print(f"◎ Explorer: https://solscan.io/tx/{signature}")
        
    except Exception as e:
        print(f"\n❌ Transaction failed: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Pump.fun Token Launch",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  pumpfun.py launch --name "My Token" --symbol "MTK" --image ./logo.png
  pumpfun.py launch --name "My Token" --symbol "MTK" --image ./logo.png --buy 0.5
  pumpfun.py launch --name "My Token" --symbol "MTK" --image ./logo.png --mint-key <base58_key>

Use --mint-key with a vanity address ending in 'pump' for more legit-looking tokens.
Generate vanity keys with tools like solana-keygen grind.

Environment variables (required):
  SOLANA_PRIVATE_KEY    Base58 private key
  SOLANA_RPC_URL        Custom RPC endpoint (optional, for faster execution)
        """
    )
    
    parser.add_argument(
        "--network", "-n",
        choices=["mainnet", "devnet"],
        default="mainnet",
        help="Solana network (default: mainnet)"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # launch command
    launch_parser = subparsers.add_parser("launch", help="Launch a new token")
    launch_parser.add_argument("--name", required=True, help="Token name")
    launch_parser.add_argument("--symbol", required=True, help="Token symbol")
    launch_parser.add_argument("--image", required=True, help="Path to token image")
    launch_parser.add_argument("--description", "-d", default="", help="Token description")
    launch_parser.add_argument("--buy", "-b", type=float, help="Dev buy amount in SOL (optional)")
    launch_parser.add_argument("--mint-key", "-m", help="Base58 private key for mint (for vanity addresses ending with 'pump')")
    launch_parser.set_defaults(func=cmd_launch)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()
```

### scripts/wallet.py

```python
#!/usr/bin/env python3
"""
Solana Wallet Operations
Usage: python3 wallet.py <command> [args]

Commands:
  address                          Show wallet address
  balance [address]                Check SOL balance
  token-balance <mint> [--owner]   Check SPL token balance
  send <recipient> <amount>        Send SOL
  send-token <mint> <to> <amount>  Send SPL token
"""

import os
import sys
import argparse
from decimal import Decimal

try:
    import base58
    from solders.keypair import Keypair
    from solders.pubkey import Pubkey
    from solders.system_program import TransferParams, transfer
    from solders.transaction import Transaction
    from solders.message import Message
    from solana.rpc.api import Client
    from solana.rpc.commitment import Confirmed
    from solana.rpc.types import TxOpts, TokenAccountOpts
    from spl.token.client import Token
    from spl.token.constants import TOKEN_PROGRAM_ID, ASSOCIATED_TOKEN_PROGRAM_ID, TOKEN_2022_PROGRAM_ID
    from spl.token.instructions import get_associated_token_address, create_associated_token_account
except ImportError as e:
    print(f"Error: Required packages not installed. Missing: {e.name}")
    print("Run: pip install solana solders spl-token base58")
    sys.exit(1)


# Network RPC endpoints
NETWORKS = {
    "mainnet": "https://api.mainnet-beta.solana.com",
    "devnet": "https://api.devnet.solana.com",
    "testnet": "https://api.testnet.solana.com",
}

LAMPORTS_PER_SOL = 1_000_000_000


def get_keypair() -> Keypair:
    """Load keypair from environment variable."""
    private_key = os.environ.get("SOLANA_PRIVATE_KEY")
    
    if not private_key:
        print("Error: SOLANA_PRIVATE_KEY environment variable not set.")
        print("Run initialize.py first to create a wallet, then export the key:")
        print("  export SOLANA_PRIVATE_KEY=$(grep SOLANA_PRIVATE_KEY .env | cut -d '=' -f2)")
        sys.exit(1)
    
    try:
        # Decode base58 private key
        key_bytes = base58.b58decode(private_key)
        return Keypair.from_bytes(key_bytes)
    except Exception as e:
        print(f"Error: Invalid private key format: {e}")
        sys.exit(1)


def get_client(network: str = "mainnet") -> Client:
    """Get Solana RPC client."""
    rpc_url = os.environ.get("SOLANA_RPC_URL") or NETWORKS.get(network, NETWORKS["mainnet"])
    return Client(rpc_url)


def cmd_address(args):
    """Show wallet address."""
    keypair = get_keypair()
    print(f"◎ Wallet Address: {keypair.pubkey()}")


def cmd_balance(args):
    """Check SOL balance."""
    client = get_client(args.network)
    
    if args.address:
        try:
            pubkey = Pubkey.from_string(args.address)
        except Exception as e:
            print(f"Error: Invalid address: {e}")
            sys.exit(1)
    else:
        keypair = get_keypair()
        pubkey = keypair.pubkey()
    
    try:
        response = client.get_balance(pubkey, commitment=Confirmed)
        lamports = response.value
        sol = Decimal(lamports) / Decimal(LAMPORTS_PER_SOL)
        
        print(f"◎ Address: {pubkey}")
        print(f"◎ Balance: {sol:.9f} SOL")
        print(f"◎ Network: {args.network}")
    except Exception as e:
        print(f"Error fetching balance: {e}")
        sys.exit(1)


def cmd_token_balance(args):
    """Check SPL token balance."""
    client = get_client(args.network)
    
    try:
        mint_pubkey = Pubkey.from_string(args.mint)
    except Exception as e:
        print(f"Error: Invalid mint address: {e}")
        sys.exit(1)
    
    if args.owner:
        try:
            owner_pubkey = Pubkey.from_string(args.owner)
        except Exception as e:
            print(f"Error: Invalid owner address: {e}")
            sys.exit(1)
    else:
        keypair = get_keypair()
        owner_pubkey = keypair.pubkey()
    
    try:
        # Get token accounts by owner
        response = client.get_token_accounts_by_owner_json_parsed(
            owner_pubkey,
            TokenAccountOpts(mint=mint_pubkey),
            commitment=Confirmed
        )
        
        if response.value:
            for account in response.value:
                parsed = account.account.data.parsed
                info = parsed["info"]
                amount = info["tokenAmount"]
                
                print(f"◎ Token Mint: {args.mint}")
                print(f"◎ Owner: {owner_pubkey}")
                print(f"◎ Balance: {amount['uiAmountString']} ({amount['amount']} raw)")
                print(f"◎ Decimals: {amount['decimals']}")
                print(f"◎ Network: {args.network}")
        else:
            print(f"◎ Token Mint: {args.mint}")
            print(f"◎ Owner: {owner_pubkey}")
            print(f"◎ Balance: 0 (no token account)")
            print(f"◎ Network: {args.network}")
    except Exception as e:
        print(f"Error fetching token balance: {e}")
        sys.exit(1)


def cmd_send(args):
    """Send SOL to another wallet."""
    client = get_client(args.network)
    keypair = get_keypair()
    
    try:
        recipient = Pubkey.from_string(args.recipient)
    except Exception as e:
        print(f"Error: Invalid recipient address: {e}")
        sys.exit(1)
    
    try:
        amount_sol = Decimal(args.amount)
        if amount_sol <= 0:
            print("Error: Amount must be positive")
            sys.exit(1)
        lamports = int(amount_sol * LAMPORTS_PER_SOL)
    except Exception as e:
        print(f"Error: Invalid amount: {e}")
        sys.exit(1)
    
    print(f"◎ Sending {amount_sol} SOL...")
    print(f"  From: {keypair.pubkey()}")
    print(f"  To: {recipient}")
    print(f"  Network: {args.network}")
    
    try:
        # Get recent blockhash
        blockhash_resp = client.get_latest_blockhash(commitment=Confirmed)
        recent_blockhash = blockhash_resp.value.blockhash
        
        # Create transfer instruction
        transfer_ix = transfer(
            TransferParams(
                from_pubkey=keypair.pubkey(),
                to_pubkey=recipient,
                lamports=lamports
            )
        )
        
        # Create, sign and send transaction using VersionedTransaction
        from solders.transaction import VersionedTransaction
        from solders.message import MessageV0
        
        msg = MessageV0.try_compile(
            payer=keypair.pubkey(),
            instructions=[transfer_ix],
            address_lookup_table_accounts=[],
            recent_blockhash=recent_blockhash,
        )
        tx = VersionedTransaction(msg, [keypair])
        
        # Send transaction (skip preflight to avoid blockhash timing issues)
        opts = TxOpts(skip_preflight=True, preflight_commitment=Confirmed)
        result = client.send_transaction(tx, opts=opts)
        signature = result.value
        
        print(f"\n✅ Transaction sent!")
        print(f"◎ Signature: {signature}")
        print(f"◎ Explorer: https://solscan.io/tx/{signature}" + ("?cluster=devnet" if args.network == "devnet" else ""))
        
    except Exception as e:
        print(f"\n❌ Transaction failed: {e}")
        sys.exit(1)


def cmd_send_token(args):
    """Send SPL token to another wallet."""
    from solders.transaction import VersionedTransaction
    from solders.message import MessageV0
    from spl.token.instructions import transfer_checked, TransferCheckedParams
    
    client = get_client(args.network)
    keypair = get_keypair()
    
    try:
        mint_pubkey = Pubkey.from_string(args.mint)
    except Exception as e:
        print(f"Error: Invalid mint address: {e}")
        sys.exit(1)
    
    try:
        recipient = Pubkey.from_string(args.recipient)
    except Exception as e:
        print(f"Error: Invalid recipient address: {e}")
        sys.exit(1)
    
    try:
        amount = Decimal(args.amount)
        if amount <= 0:
            print("Error: Amount must be positive")
            sys.exit(1)
    except Exception as e:
        print(f"Error: Invalid amount: {e}")
        sys.exit(1)
    
    print(f"◎ Sending {amount} tokens...")
    print(f"  Token: {mint_pubkey}")
    print(f"  From: {keypair.pubkey()}")
    print(f"  To: {recipient}")
    print(f"  Network: {args.network}")
    
    try:
        # Get mint account to determine token program (Token vs Token-2022)
        mint_account = client.get_account_info(mint_pubkey, commitment=Confirmed)
        if not mint_account.value:
            print("Error: Token mint not found")
            sys.exit(1)
        
        # Detect token program from mint account owner
        mint_owner = mint_account.value.owner
        if mint_owner == TOKEN_2022_PROGRAM_ID:
            token_program_id = TOKEN_2022_PROGRAM_ID
            print("  Token type: Token-2022")
        else:
            token_program_id = TOKEN_PROGRAM_ID
            print("  Token type: SPL Token")
        
        # Get mint info for decimals
        mint_info = client.get_account_info_json_parsed(mint_pubkey, commitment=Confirmed)
        decimals = mint_info.value.data.parsed["info"]["decimals"]
        
        # Convert amount to raw units
        raw_amount = int(amount * (10 ** decimals))
        
        # Find sender's token account for this mint
        source_accounts = client.get_token_accounts_by_owner_json_parsed(
            keypair.pubkey(),
            TokenAccountOpts(mint=mint_pubkey, program_id=token_program_id),
            commitment=Confirmed
        )
        
        if not source_accounts.value:
            print("Error: You don't have a token account for this token")
            sys.exit(1)
        
        # Use the first token account found (could be ATA or regular)
        source_ata = source_accounts.value[0].pubkey
        
        # Get destination ATA (recipient's token account) - with correct program ID
        dest_ata = get_associated_token_address(recipient, mint_pubkey, token_program_id)
        
        # Check if destination ATA exists
        dest_info = client.get_account_info(dest_ata, commitment=Confirmed)
        
        # Build instructions
        instructions = []
        
        # If dest ATA doesn't exist, create it
        if not dest_info.value:
            print("  Creating token account for recipient...")
            create_ata_ix = create_associated_token_account(
                payer=keypair.pubkey(),
                owner=recipient,
                mint=mint_pubkey,
                token_program_id=token_program_id
            )
            instructions.append(create_ata_ix)
        
        # Add transfer instruction
        transfer_ix = transfer_checked(
            TransferCheckedParams(
                program_id=token_program_id,
                source=source_ata,
                mint=mint_pubkey,
                dest=dest_ata,
                owner=keypair.pubkey(),
                amount=raw_amount,
                decimals=decimals
            )
        )
        instructions.append(transfer_ix)
        
        # Get recent blockhash
        blockhash_resp = client.get_latest_blockhash(commitment=Confirmed)
        recent_blockhash = blockhash_resp.value.blockhash
        
        # Create, sign and send transaction
        msg = MessageV0.try_compile(
            payer=keypair.pubkey(),
            instructions=instructions,
            address_lookup_table_accounts=[],
            recent_blockhash=recent_blockhash,
        )
        tx = VersionedTransaction(msg, [keypair])
        
        # Send transaction
        opts = TxOpts(skip_preflight=True, preflight_commitment=Confirmed)
        result = client.send_transaction(tx, opts=opts)
        signature = result.value
        
        print(f"\n✅ Token transfer sent!")
        print(f"◎ Signature: {signature}")
        print(f"◎ Explorer: https://solscan.io/tx/{signature}" + ("?cluster=devnet" if args.network == "devnet" else ""))
        
    except Exception as e:
        print(f"\n❌ Transaction failed: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Solana Wallet Operations",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  wallet.py address                     Show your wallet address
  wallet.py balance                     Check SOL balance
  wallet.py balance <address>           Check another wallet's balance
  wallet.py token-balance <mint>        Check token balance
  wallet.py send <recipient> 0.1        Send 0.1 SOL
  wallet.py send-token <mint> <to> 10   Send 10 tokens
        """
    )
    
    parser.add_argument(
        "--network", "-n",
        choices=["mainnet", "devnet", "testnet"],
        default="mainnet",
        help="Solana network (default: mainnet)"
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # address command
    addr_parser = subparsers.add_parser("address", help="Show wallet address")
    addr_parser.set_defaults(func=cmd_address)
    
    # balance command
    bal_parser = subparsers.add_parser("balance", help="Check SOL balance")
    bal_parser.add_argument("address", nargs="?", help="Address to check (default: your wallet)")
    bal_parser.set_defaults(func=cmd_balance)
    
    # token-balance command
    tok_parser = subparsers.add_parser("token-balance", help="Check SPL token balance")
    tok_parser.add_argument("mint", help="Token mint address")
    tok_parser.add_argument("--owner", "-o", help="Owner address (default: your wallet)")
    tok_parser.set_defaults(func=cmd_token_balance)
    
    # send command
    send_parser = subparsers.add_parser("send", help="Send SOL")
    send_parser.add_argument("recipient", help="Recipient address")
    send_parser.add_argument("amount", help="Amount in SOL")
    send_parser.set_defaults(func=cmd_send)
    
    # send-token command
    send_tok_parser = subparsers.add_parser("send-token", help="Send SPL token")
    send_tok_parser.add_argument("mint", help="Token mint address")
    send_tok_parser.add_argument("recipient", help="Recipient address")
    send_tok_parser.add_argument("amount", help="Amount of tokens")
    send_tok_parser.set_defaults(func=cmd_send_token)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()
```

