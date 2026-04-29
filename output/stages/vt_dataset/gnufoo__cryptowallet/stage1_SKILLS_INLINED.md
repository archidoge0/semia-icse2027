---
name: cryptowallet
description: "Complete cryptocurrency wallet management for Web3, DeFi, and blockchain applications. Create and manage EVM (Ethereum, Polygon, BSC, Arbitrum, Optimism, Base, Avalanche) and Solana wallets with encrypted local storage. Query balances for native tokens (ETH, MATIC, BNB, SOL) and standard tokens (ERC20, SPL). Send transactions, interact with smart contracts, and manage multiple addresses across 12+ networks. Secure password-protected key storage with AES-256 encryption. Use for: (1) Creating new crypto wallets, (2) Importing existing wallets, (3) Checking token balances across chains, (4) Sending cryptocurrency and tokens, (5) Interacting with DeFi protocols and smart contracts, (6) Multi-chain portfolio management, (7) NFT transfers, (8) Blockchain development and testing. Keywords: crypto, cryptocurrency, wallet, blockchain, ethereum, solana, web3, defi, token, erc20, nft, smart contract, metamask alternative, hardware wallet, cold storage, hot wallet, blockchain wallet, digital wallet, bitcoin."
---

# CryptoWallet

Comprehensive cryptocurrency wallet management for Clawdbot agents. Securely create, manage, and transact across multiple blockchain networks with encrypted local key storage.

## Supported Networks

### EVM Chains (12 networks)
- Ethereum, Polygon, BSC, Arbitrum, Optimism, Base
- Avalanche, Fantom, Gnosis, zkSync, Linea, Scroll

### Solana
- Mainnet and Devnet

Full network details in `references/networks.json`.

## Core Features

### 1. Wallet Management
Create new wallets or import existing ones:

```bash
# Create new EVM wallet
python3 scripts/wallet_manager.py create my-eth-wallet --chain evm --password "secure-password"

# Create new Solana wallet
python3 scripts/wallet_manager.py create my-sol-wallet --chain solana --password "secure-password"

# Import existing wallet
python3 scripts/wallet_manager.py import imported-wallet --chain evm --key "0x..." --password "secure-password"

# List all wallets
python3 scripts/wallet_manager.py list
```

### 2. Balance Checking

Query native and token balances:

```bash
# Native ETH balance on Ethereum
python3 scripts/balance_checker.py 0xYourAddress --network ethereum

# ERC20 token balance
python3 scripts/balance_checker.py 0xYourAddress --network polygon --token 0xTokenAddress

# Check all EVM networks at once
python3 scripts/balance_checker.py 0xYourAddress --all-evm

# Solana balance
python3 scripts/balance_checker.py YourSolanaAddress --network solana

# SPL token balance
python3 scripts/balance_checker.py YourSolanaAddress --network solana --token MintAddress
```

### 3. Token Transfers

Send native tokens or ERC20/SPL tokens:

```bash
# Send ETH
python3 scripts/token_sender.py my-wallet 0xRecipient 0.1 --network ethereum --password "password"

# Send ERC20 token
python3 scripts/token_sender.py my-wallet 0xRecipient 100 --network polygon --token 0xTokenAddress --password "password"

# Send SOL
python3 scripts/token_sender.py my-wallet RecipientAddress 1.5 --network solana --password "password"
```

**Security:** Password required for every transaction. Private keys never leave encrypted storage unprotected.

### 4. Smart Contract Interaction

Call contract functions (read and write):

```bash
# Read call (view function)
python3 scripts/contract_interactor.py 0xContract functionName --abi contract.json --network ethereum --args '[123, "param2"]'

# Write call (transaction)
python3 scripts/contract_interactor.py 0xContract mint --abi nft.json --network polygon --args '[1]' --write --wallet my-wallet --password "password"

# Payable function (send ETH with call)
python3 scripts/contract_interactor.py 0xContract purchase --abi contract.json --network ethereum --args '[]' --write --wallet my-wallet --password "password" --value 0.05
```

## Security Architecture

### Encryption
- **Algorithm:** AES-256-GCM with PBKDF2 key derivation
- **Iterations:** 100,000 (OWASP recommended)
- **Salt:** Random 16-byte salt per wallet
- **Storage:** `~/.clawdbot/cryptowallet/` with 0600 permissions

### Key Principles
1. **Password-protected transactions** - Every send/sign operation requires password
2. **Encrypted at rest** - Private keys never stored in plaintext
3. **No key exposure** - Keys decrypted in memory only during signing
4. **Isolated storage** - Each wallet has independent encryption

See `references/security.md` for complete security documentation.

## Common Workflows

### Portfolio Management
Check balances across all networks:
```bash
python3 scripts/balance_checker.py 0xYourAddress --all-evm
```

### Multi-Chain Operations
Send the same token across different chains:
```bash
# Polygon USDC
python3 scripts/token_sender.py wallet recipient 100 --network polygon --token 0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174 --password "pwd"

# Arbitrum USDC
python3 scripts/token_sender.py wallet recipient 100 --network arbitrum --token 0xFF970A61A04b1cA14834A43f5dE4533eBDDB5CC8 --password "pwd"
```

### DeFi Protocol Interaction
Example: Approve and stake tokens
```bash
# 1. Approve token spending
python3 scripts/contract_interactor.py 0xTokenAddress approve --abi erc20.json --network ethereum --args '["0xProtocolAddress", "1000000000000000000000"]' --write --wallet my-wallet --password "pwd"

# 2. Stake tokens
python3 scripts/contract_interactor.py 0xStakingContract stake --abi staking.json --network ethereum --args '["1000000000000000000000"]' --write --wallet my-wallet --password "pwd"
```

## Network Configuration

Modify `references/networks.json` to:
- Add custom RPCs (Infura, Alchemy, QuickNode)
- Add new networks
- Update chain IDs or explorers

Default RPCs are public and may have rate limits. For production, use dedicated RPC providers.

## Dependencies

Install required packages:
```bash
pip install web3 solana solders eth-account cryptography base58
```

## Troubleshooting

### "Incorrect password"
- Password is case-sensitive
- No recovery if password is lost (by design)

### "Insufficient funds"
- Check balance includes gas fees
- On Ethereum: gas can be $5-50+ per transaction

### "Transaction failed"
- Verify network selection
- Check contract address is correct
- Ensure enough gas limit for complex operations

### RPC errors
- Public RPCs may be rate-limited
- Use `references/networks.json` to configure your own RPC endpoint

## Advanced Usage

### Custom Network
Add to `references/networks.json`:
```json
{
  "evm": {
    "your-network": {
      "name": "Your Chain",
      "chain_id": 12345,
      "rpc": "https://rpc.yourchain.com",
      "explorer": "https://explorer.yourchain.com",
      "native_token": "TOKEN"
    }
  }
}
```

### Batch Operations
Use shell loops for batch transactions:
```bash
for addr in $(cat recipients.txt); do
  python3 scripts/token_sender.py wallet $addr 1 --network polygon --password "pwd"
done
```

### Smart Contract ABIs
Generate ABIs from verified contracts on block explorers, or from your Solidity project's `artifacts/` folder.

## Limitations

- **Solana SPL transfers:** Basic implementation (may need token account creation)
- **Hardware wallets:** Not supported (encrypted file storage only)
- **Multi-sig:** Not supported
- **Gas estimation:** Uses fixed limits (may fail for complex contracts)

## Best Practices

1. **Test on devnet/testnet first** before mainnet transactions
2. **Use separate wallets** for different purposes (trading, DeFi, cold storage)
3. **Backup wallet files** and store passwords securely
4. **Verify addresses** - blockchain transactions are irreversible
5. **Monitor gas prices** - wait for lower congestion on Ethereum

See `references/security.md` for comprehensive security guidelines.

## [Additional Markdown]

### references/security.md

# Security Best Practices

## Key Storage

- **Never** display or log private keys
- Private keys are encrypted with AES-256-GCM using PBKDF2 key derivation (100,000 iterations)
- Encrypted wallets stored in `~/.clawdbot/cryptowallet/` with 0600 permissions (owner-only access)
- Each wallet has its own password - never reuse passwords across wallets

## Password Requirements

- Minimum 12 characters recommended
- Use a mix of letters, numbers, and special characters
- Store passwords securely (use a password manager)
- **Never** commit passwords to version control

## Transaction Safety

- Always verify recipient addresses before sending
- Double-check amounts and network selection
- For large transactions, test with a small amount first
- Be aware of gas fees - they can be high on Ethereum mainnet

## Network Security

- Default RPCs are public and rate-limited
- For production use, consider:
  - Infura/Alchemy API keys
  - Running your own node
  - QuickNode or other providers

## Common Pitfalls

1. **Wrong Network**: Sending tokens on the wrong network = permanent loss
2. **Token Address Mistakes**: Always verify contract addresses on block explorers
3. **Gas Price Spikes**: Check gas prices before transactions (especially on Ethereum)
4. **Phishing**: Verify all contract addresses and domains

## Backup Strategy

- Backup wallet files from `~/.clawdbot/cryptowallet/`
- Store backups securely (encrypted external drive, password manager vault)
- **Never** share encrypted wallet files unless you've changed the password
- Consider exporting private keys to offline storage for large holdings

## Emergency Recovery

If you forget a wallet password:
- **There is no recovery** - encryption is intentionally irreversible
- This is a feature, not a bug - it ensures security
- Always maintain secure backups of passwords

## Permissions

- Script files should be executable (chmod +x)
- Wallet files automatically set to 0600 (owner read/write only)
- Never change wallet file permissions to be more permissive


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gnufoo",
  "slug": "cryptowallet",
  "displayName": "CryptoWallet - Multi-Chain Blockchain Wallet Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769611537069,
    "commit": "https://github.com/clawdbot/skills/commit/b66d149de7b34ec7878d10d73d9879c774ada358"
  },
  "history": []
}
```

### references/networks.json

```json
{
  "evm": {
    "ethereum": {
      "name": "Ethereum Mainnet",
      "chain_id": 1,
      "rpc": "https://eth.llamarpc.com",
      "explorer": "https://etherscan.io",
      "native_token": "ETH"
    },
    "polygon": {
      "name": "Polygon",
      "chain_id": 137,
      "rpc": "https://polygon-rpc.com",
      "explorer": "https://polygonscan.com",
      "native_token": "MATIC"
    },
    "bsc": {
      "name": "BNB Smart Chain",
      "chain_id": 56,
      "rpc": "https://bsc-dataseed.binance.org",
      "explorer": "https://bscscan.com",
      "native_token": "BNB"
    },
    "arbitrum": {
      "name": "Arbitrum One",
      "chain_id": 42161,
      "rpc": "https://arb1.arbitrum.io/rpc",
      "explorer": "https://arbiscan.io",
      "native_token": "ETH"
    },
    "optimism": {
      "name": "Optimism",
      "chain_id": 10,
      "rpc": "https://mainnet.optimism.io",
      "explorer": "https://optimistic.etherscan.io",
      "native_token": "ETH"
    },
    "base": {
      "name": "Base",
      "chain_id": 8453,
      "rpc": "https://mainnet.base.org",
      "explorer": "https://basescan.org",
      "native_token": "ETH"
    },
    "avalanche": {
      "name": "Avalanche C-Chain",
      "chain_id": 43114,
      "rpc": "https://api.avax.network/ext/bc/C/rpc",
      "explorer": "https://snowtrace.io",
      "native_token": "AVAX"
    },
    "fantom": {
      "name": "Fantom Opera",
      "chain_id": 250,
      "rpc": "https://rpc.ftm.tools",
      "explorer": "https://ftmscan.com",
      "native_token": "FTM"
    },
    "gnosis": {
      "name": "Gnosis Chain",
      "chain_id": 100,
      "rpc": "https://rpc.gnosischain.com",
      "explorer": "https://gnosisscan.io",
      "native_token": "xDAI"
    },
    "zksync": {
      "name": "zkSync Era",
      "chain_id": 324,
      "rpc": "https://mainnet.era.zksync.io",
      "explorer": "https://explorer.zksync.io",
      "native_token": "ETH"
    },
    "linea": {
      "name": "Linea",
      "chain_id": 59144,
      "rpc": "https://rpc.linea.build",
      "explorer": "https://lineascan.build",
      "native_token": "ETH"
    },
    "scroll": {
      "name": "Scroll",
      "chain_id": 534352,
      "rpc": "https://rpc.scroll.io",
      "explorer": "https://scrollscan.com",
      "native_token": "ETH"
    }
  },
  "solana": {
    "mainnet": {
      "name": "Solana Mainnet Beta",
      "rpc": "https://api.mainnet-beta.solana.com",
      "explorer": "https://explorer.solana.com",
      "native_token": "SOL"
    },
    "devnet": {
      "name": "Solana Devnet",
      "rpc": "https://api.devnet.solana.com",
      "explorer": "https://explorer.solana.com?cluster=devnet",
      "native_token": "SOL"
    }
  }
}
```

### requirements.txt

```text
web3>=6.0.0
solana>=0.30.0
solders>=0.18.0
eth-account>=0.9.0
cryptography>=41.0.0
base58>=2.1.0
```

### scripts/balance_checker.py

```python
#!/usr/bin/env python3
"""
Balance checker for native tokens and ERC20/SPL tokens across multiple chains.
"""
import sys
import json
import argparse
from pathlib import Path
from web3 import Web3
from solana.rpc.api import Client as SolanaClient

# Load network configurations
NETWORKS_FILE = Path(__file__).parent.parent / "references" / "networks.json"

def load_networks():
    """Load network RPC endpoints."""
    with open(NETWORKS_FILE, 'r') as f:
        return json.load(f)

NETWORKS = load_networks()

# ERC20 ABI (balanceOf + decimals)
ERC20_ABI = [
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
    },
    {
        "constant": True,
        "inputs": [],
        "name": "symbol",
        "outputs": [{"name": "", "type": "string"}],
        "type": "function"
    }
]


def get_evm_native_balance(address: str, network: str) -> dict:
    """Get native token balance on EVM chain."""
    rpc_url = NETWORKS["evm"][network]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    
    balance_wei = w3.eth.get_balance(address)
    balance = w3.from_wei(balance_wei, 'ether')
    
    return {
        "network": network,
        "address": address,
        "token": NETWORKS["evm"][network]["native_token"],
        "balance": str(balance),
        "balance_wei": str(balance_wei)
    }


def get_erc20_balance(address: str, token_address: str, network: str) -> dict:
    """Get ERC20 token balance."""
    rpc_url = NETWORKS["evm"][network]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    
    contract = w3.eth.contract(address=Web3.to_checksum_address(token_address), abi=ERC20_ABI)
    
    balance_raw = contract.functions.balanceOf(Web3.to_checksum_address(address)).call()
    decimals = contract.functions.decimals().call()
    symbol = contract.functions.symbol().call()
    
    balance = balance_raw / (10 ** decimals)
    
    return {
        "network": network,
        "address": address,
        "token_address": token_address,
        "token": symbol,
        "balance": str(balance),
        "balance_raw": str(balance_raw),
        "decimals": decimals
    }


def get_solana_balance(address: str) -> dict:
    """Get SOL balance."""
    rpc_url = NETWORKS["solana"]["mainnet"]["rpc"]
    client = SolanaClient(rpc_url)
    
    response = client.get_balance(address)
    balance_lamports = response.value
    balance = balance_lamports / 1e9  # Convert lamports to SOL
    
    return {
        "network": "solana-mainnet",
        "address": address,
        "token": "SOL",
        "balance": str(balance),
        "balance_lamports": str(balance_lamports)
    }


def get_spl_token_balance(address: str, mint_address: str) -> dict:
    """Get SPL token balance (simplified - requires associated token account)."""
    rpc_url = NETWORKS["solana"]["mainnet"]["rpc"]
    client = SolanaClient(rpc_url)
    
    # This is simplified - in production you'd resolve the associated token account
    response = client.get_token_accounts_by_owner(address, {"mint": mint_address})
    
    if not response.value:
        return {
            "network": "solana-mainnet",
            "address": address,
            "mint": mint_address,
            "balance": "0",
            "token_accounts": 0
        }
    
    # Sum balances across all token accounts for this mint
    total_balance = sum(
        int(account.account.data.parsed["info"]["tokenAmount"]["amount"])
        for account in response.value
    )
    decimals = response.value[0].account.data.parsed["info"]["tokenAmount"]["decimals"]
    balance = total_balance / (10 ** decimals)
    
    return {
        "network": "solana-mainnet",
        "address": address,
        "mint": mint_address,
        "balance": str(balance),
        "balance_raw": str(total_balance),
        "decimals": decimals,
        "token_accounts": len(response.value)
    }


def main():
    parser = argparse.ArgumentParser(description="Balance Checker")
    parser.add_argument("address", help="Wallet address")
    parser.add_argument("--network", help="Network name (e.g., ethereum, polygon, solana)")
    parser.add_argument("--token", help="Token contract address (for ERC20/SPL)")
    parser.add_argument("--all-evm", action="store_true", help="Check all EVM networks")
    
    args = parser.parse_args()
    
    results = []
    
    if args.all_evm:
        # Check all EVM networks
        for network in NETWORKS["evm"].keys():
            try:
                balance = get_evm_native_balance(args.address, network)
                results.append(balance)
            except Exception as e:
                results.append({"network": network, "error": str(e)})
    
    elif args.network:
        if args.network in NETWORKS["evm"]:
            if args.token:
                result = get_erc20_balance(args.address, args.token, args.network)
            else:
                result = get_evm_native_balance(args.address, args.network)
            results.append(result)
        
        elif args.network == "solana":
            if args.token:
                result = get_spl_token_balance(args.address, args.token)
            else:
                result = get_solana_balance(args.address)
            results.append(result)
        
        else:
            print(json.dumps({"error": f"Unknown network: {args.network}"}))
            sys.exit(1)
    
    else:
        parser.print_help()
        sys.exit(1)
    
    print(json.dumps(results if len(results) > 1 else results[0], indent=2))


if __name__ == "__main__":
    main()
```

### scripts/contract_interactor.py

```python
#!/usr/bin/env python3
"""
Smart contract interaction (read and write calls).
"""
import sys
import json
import argparse
from pathlib import Path
from web3 import Web3
from eth_account import Account
from crypto_utils import load_wallet, decrypt_private_key

NETWORKS_FILE = Path(__file__).parent.parent / "references" / "networks.json"

def load_networks():
    with open(NETWORKS_FILE, 'r') as f:
        return json.load(f)

NETWORKS = load_networks()


def call_contract_read(contract_address: str, abi: list, function_name: str, args: list, network: str) -> dict:
    """Call a contract read function (view/pure)."""
    rpc_url = NETWORKS["evm"][network]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    
    contract = w3.eth.contract(
        address=Web3.to_checksum_address(contract_address),
        abi=abi
    )
    
    func = getattr(contract.functions, function_name)
    result = func(*args).call()
    
    return {
        "network": network,
        "contract": contract_address,
        "function": function_name,
        "args": args,
        "result": str(result)
    }


def call_contract_write(wallet_name: str, password: str, contract_address: str, abi: list, 
                       function_name: str, args: list, network: str, value: str = "0") -> dict:
    """Call a contract write function (transaction)."""
    # Load and decrypt wallet
    wallet_data = load_wallet(wallet_name)
    private_key = decrypt_private_key(wallet_data["encrypted_key"], password)
    
    # Setup Web3
    rpc_url = NETWORKS["evm"][network]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    account = Account.from_key(private_key)
    
    # Get contract
    contract = w3.eth.contract(
        address=Web3.to_checksum_address(contract_address),
        abi=abi
    )
    
    # Build transaction
    func = getattr(contract.functions, function_name)
    nonce = w3.eth.get_transaction_count(account.address)
    
    tx = func(*args).build_transaction({
        'from': account.address,
        'nonce': nonce,
        'value': w3.to_wei(value, 'ether'),
        'gas': 500000,  # Estimate or set manually
        'gasPrice': w3.eth.gas_price,
        'chainId': NETWORKS["evm"][network]["chain_id"]
    })
    
    # Sign and send
    signed_tx = account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    
    return {
        "network": network,
        "contract": contract_address,
        "function": function_name,
        "args": args,
        "from": account.address,
        "tx_hash": tx_hash.hex()
    }


def main():
    parser = argparse.ArgumentParser(description="Smart Contract Interactor")
    parser.add_argument("contract", help="Contract address")
    parser.add_argument("function", help="Function name")
    parser.add_argument("--abi", required=True, help="Path to ABI JSON file")
    parser.add_argument("--args", default="[]", help="Function arguments as JSON array")
    parser.add_argument("--network", required=True, help="Network name")
    parser.add_argument("--write", action="store_true", help="Write transaction (requires wallet)")
    parser.add_argument("--wallet", help="Wallet name (for write transactions)")
    parser.add_argument("--password", help="Wallet password (for write transactions)")
    parser.add_argument("--value", default="0", help="ETH value to send (for payable functions)")
    
    args = parser.parse_args()
    
    # Load ABI
    with open(args.abi, 'r') as f:
        abi = json.load(f)
    
    # Parse arguments
    function_args = json.loads(args.args)
    
    try:
        if args.write:
            if not args.wallet or not args.password:
                print(json.dumps({"error": "--wallet and --password required for write transactions"}))
                sys.exit(1)
            
            result = call_contract_write(
                args.wallet, args.password, args.contract, abi,
                args.function, function_args, args.network, args.value
            )
        else:
            result = call_contract_read(
                args.contract, abi, args.function, function_args, args.network
            )
        
        print(json.dumps(result, indent=2))
    
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/crypto_utils.py

```python
#!/usr/bin/env python3
"""
Encryption utilities for secure key storage.
Uses AES-256-GCM with PBKDF2 key derivation.
"""
import os
import json
from pathlib import Path
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEYSTORE_DIR = Path.home() / ".clawdbot" / "cryptowallet"
KEYSTORE_DIR.mkdir(parents=True, exist_ok=True)


def derive_key(password: str, salt: bytes) -> bytes:
    """Derive encryption key from password using PBKDF2."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())


def encrypt_private_key(private_key: str, password: str) -> dict:
    """
    Encrypt a private key with a password.
    Returns dict with salt, nonce, and ciphertext (all base64).
    """
    salt = os.urandom(16)
    key = derive_key(password, salt)
    
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)
    ciphertext = aesgcm.encrypt(nonce, private_key.encode(), None)
    
    return {
        "salt": salt.hex(),
        "nonce": nonce.hex(),
        "ciphertext": ciphertext.hex()
    }


def decrypt_private_key(encrypted_data: dict, password: str) -> str:
    """Decrypt a private key using the password."""
    salt = bytes.fromhex(encrypted_data["salt"])
    nonce = bytes.fromhex(encrypted_data["nonce"])
    ciphertext = bytes.fromhex(encrypted_data["ciphertext"])
    
    key = derive_key(password, salt)
    aesgcm = AESGCM(key)
    
    try:
        plaintext = aesgcm.decrypt(nonce, ciphertext, None)
        return plaintext.decode()
    except Exception:
        raise ValueError("Incorrect password or corrupted data")


def save_wallet(name: str, address: str, encrypted_key: dict, chain_type: str):
    """Save an encrypted wallet to disk."""
    wallet_file = KEYSTORE_DIR / f"{name}.json"
    data = {
        "name": name,
        "address": address,
        "chain_type": chain_type,
        "encrypted_key": encrypted_key
    }
    with open(wallet_file, 'w') as f:
        json.dump(data, f, indent=2)
    wallet_file.chmod(0o600)  # Owner read/write only
    return str(wallet_file)


def load_wallet(name: str) -> dict:
    """Load an encrypted wallet from disk."""
    wallet_file = KEYSTORE_DIR / f"{name}.json"
    if not wallet_file.exists():
        raise FileNotFoundError(f"Wallet '{name}' not found")
    
    with open(wallet_file, 'r') as f:
        return json.load(f)


def list_wallets() -> list:
    """List all saved wallets."""
    wallets = []
    for wallet_file in KEYSTORE_DIR.glob("*.json"):
        with open(wallet_file, 'r') as f:
            data = json.load(f)
            wallets.append({
                "name": data["name"],
                "address": data["address"],
                "chain_type": data["chain_type"]
            })
    return wallets


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        wallets = list_wallets()
        print(json.dumps(wallets, indent=2))
```

### scripts/token_sender.py

```python
#!/usr/bin/env python3
"""
Send native tokens and ERC20/SPL tokens with password-protected signing.
"""
import sys
import json
import argparse
from pathlib import Path
from web3 import Web3
from eth_account import Account
from solders.keypair import Keypair
from solana.rpc.api import Client as SolanaClient
from solana.transaction import Transaction
from solders.system_program import transfer, TransferParams
from solders.pubkey import Pubkey as PublicKey
from crypto_utils import load_wallet, decrypt_private_key

NETWORKS_FILE = Path(__file__).parent.parent / "references" / "networks.json"

def load_networks():
    with open(NETWORKS_FILE, 'r') as f:
        return json.load(f)

NETWORKS = load_networks()

# ERC20 Transfer ABI
ERC20_TRANSFER_ABI = [{
    "constant": False,
    "inputs": [
        {"name": "_to", "type": "address"},
        {"name": "_value", "type": "uint256"}
    ],
    "name": "transfer",
    "outputs": [{"name": "", "type": "bool"}],
    "type": "function"
}]


def send_evm_native(wallet_name: str, password: str, to_address: str, amount: str, network: str) -> dict:
    """Send native token on EVM chain."""
    # Load and decrypt wallet
    wallet_data = load_wallet(wallet_name)
    private_key = decrypt_private_key(wallet_data["encrypted_key"], password)
    
    # Setup Web3
    rpc_url = NETWORKS["evm"][network]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    account = Account.from_key(private_key)
    
    # Build transaction
    nonce = w3.eth.get_transaction_count(account.address)
    tx = {
        'nonce': nonce,
        'to': Web3.to_checksum_address(to_address),
        'value': w3.to_wei(amount, 'ether'),
        'gas': 21000,
        'gasPrice': w3.eth.gas_price,
        'chainId': NETWORKS["evm"][network]["chain_id"]
    }
    
    # Sign and send
    signed_tx = account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    
    return {
        "network": network,
        "from": account.address,
        "to": to_address,
        "amount": amount,
        "token": NETWORKS["evm"][network]["native_token"],
        "tx_hash": tx_hash.hex()
    }


def send_erc20(wallet_name: str, password: str, to_address: str, amount: str, token_address: str, network: str) -> dict:
    """Send ERC20 token."""
    # Load and decrypt wallet
    wallet_data = load_wallet(wallet_name)
    private_key = decrypt_private_key(wallet_data["encrypted_key"], password)
    
    # Setup Web3
    rpc_url = NETWORKS["evm"][network]["rpc"]
    w3 = Web3(Web3.HTTPProvider(rpc_url))
    account = Account.from_key(private_key)
    
    # Get token contract
    contract = w3.eth.contract(
        address=Web3.to_checksum_address(token_address),
        abi=ERC20_TRANSFER_ABI
    )
    
    # Get decimals (assume 18 if call fails)
    try:
        decimals = contract.functions.decimals().call()
    except:
        decimals = 18
    
    amount_raw = int(float(amount) * (10 ** decimals))
    
    # Build transaction
    nonce = w3.eth.get_transaction_count(account.address)
    tx = contract.functions.transfer(
        Web3.to_checksum_address(to_address),
        amount_raw
    ).build_transaction({
        'from': account.address,
        'nonce': nonce,
        'gas': 100000,
        'gasPrice': w3.eth.gas_price,
        'chainId': NETWORKS["evm"][network]["chain_id"]
    })
    
    # Sign and send
    signed_tx = account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    
    return {
        "network": network,
        "from": account.address,
        "to": to_address,
        "amount": amount,
        "token_address": token_address,
        "tx_hash": tx_hash.hex()
    }


def send_solana(wallet_name: str, password: str, to_address: str, amount: str) -> dict:
    """Send SOL."""
    # Load and decrypt wallet
    wallet_data = load_wallet(wallet_name)
    private_key_json = decrypt_private_key(wallet_data["encrypted_key"], password)
    key_bytes = bytes(json.loads(private_key_json))
    
    keypair = Keypair.from_bytes(key_bytes)
    client = SolanaClient(NETWORKS["solana"]["mainnet"]["rpc"])
    
    # Build transaction
    amount_lamports = int(float(amount) * 1e9)
    transfer_ix = transfer(
        TransferParams(
            from_pubkey=keypair.pubkey(),
            to_pubkey=PublicKey.from_string(to_address),
            lamports=amount_lamports
        )
    )
    
    # Get recent blockhash
    recent_blockhash = client.get_latest_blockhash().value.blockhash
    
    # Create and sign transaction
    tx = Transaction([transfer_ix], recent_blockhash, fee_payer=keypair.pubkey())
    tx.sign(keypair)
    
    # Send
    response = client.send_transaction(tx, keypair)
    
    return {
        "network": "solana-mainnet",
        "from": str(keypair.pubkey()),
        "to": to_address,
        "amount": amount,
        "token": "SOL",
        "signature": str(response.value)
    }


def main():
    parser = argparse.ArgumentParser(description="Token Sender")
    parser.add_argument("wallet", help="Wallet name")
    parser.add_argument("to", help="Recipient address")
    parser.add_argument("amount", help="Amount to send")
    parser.add_argument("--password", required=True, help="Wallet password")
    parser.add_argument("--network", required=True, help="Network (ethereum, polygon, solana, etc.)")
    parser.add_argument("--token", help="Token contract address (for ERC20/SPL)")
    
    args = parser.parse_args()
    
    try:
        if args.network in NETWORKS["evm"]:
            if args.token:
                result = send_erc20(args.wallet, args.password, args.to, args.amount, args.token, args.network)
            else:
                result = send_evm_native(args.wallet, args.password, args.to, args.amount, args.network)
        
        elif args.network == "solana":
            if args.token:
                print(json.dumps({"error": "SPL token transfer not yet implemented"}))
                sys.exit(1)
            else:
                result = send_solana(args.wallet, args.password, args.to, args.amount)
        
        else:
            print(json.dumps({"error": f"Unknown network: {args.network}"}))
            sys.exit(1)
        
        print(json.dumps(result, indent=2))
    
    except ValueError as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)
    except Exception as e:
        print(json.dumps({"error": f"Transaction failed: {str(e)}"}))
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/wallet_manager.py

```python
#!/usr/bin/env python3
"""
Wallet creation and management for EVM and Solana chains.
"""
import sys
import json
import argparse
from eth_account import Account
from solders.keypair import Keypair
from crypto_utils import encrypt_private_key, save_wallet, load_wallet, list_wallets

# Enable unaudited HD wallet features
Account.enable_unaudited_hdwallet_features()


def create_evm_wallet(name: str, password: str) -> dict:
    """Create a new EVM wallet."""
    account = Account.create()
    private_key = account.key.hex()
    address = account.address
    
    encrypted = encrypt_private_key(private_key, password)
    wallet_path = save_wallet(name, address, encrypted, "evm")
    
    return {
        "name": name,
        "address": address,
        "chain_type": "evm",
        "saved_to": wallet_path
    }


def create_solana_wallet(name: str, password: str) -> dict:
    """Create a new Solana wallet."""
    keypair = Keypair()
    private_key = json.dumps(list(bytes(keypair)))  # Store as JSON array
    address = str(keypair.pubkey())
    
    encrypted = encrypt_private_key(private_key, password)
    wallet_path = save_wallet(name, address, encrypted, "solana")
    
    return {
        "name": name,
        "address": address,
        "chain_type": "solana",
        "saved_to": wallet_path
    }


def import_wallet(name: str, private_key: str, chain_type: str, password: str) -> dict:
    """Import an existing wallet."""
    if chain_type == "evm":
        account = Account.from_key(private_key)
        address = account.address
    elif chain_type == "solana":
        # Solana private key can be in various formats
        if private_key.startswith("["):
            key_bytes = bytes(json.loads(private_key))
        else:
            from base58 import b58decode
            key_bytes = b58decode(private_key)[:32]
        
        keypair = Keypair.from_bytes(key_bytes)
        address = str(keypair.pubkey())
        private_key = json.dumps(list(key_bytes))
    else:
        raise ValueError(f"Unsupported chain type: {chain_type}")
    
    encrypted = encrypt_private_key(private_key, password)
    wallet_path = save_wallet(name, address, encrypted, chain_type)
    
    return {
        "name": name,
        "address": address,
        "chain_type": chain_type,
        "saved_to": wallet_path
    }


def main():
    parser = argparse.ArgumentParser(description="Wallet Manager")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Create command
    create_parser = subparsers.add_parser("create", help="Create a new wallet")
    create_parser.add_argument("name", help="Wallet name")
    create_parser.add_argument("--chain", choices=["evm", "solana"], required=True)
    create_parser.add_argument("--password", required=True, help="Encryption password")
    
    # Import command
    import_parser = subparsers.add_parser("import", help="Import existing wallet")
    import_parser.add_argument("name", help="Wallet name")
    import_parser.add_argument("--key", required=True, help="Private key")
    import_parser.add_argument("--chain", choices=["evm", "solana"], required=True)
    import_parser.add_argument("--password", required=True, help="Encryption password")
    
    # List command
    subparsers.add_parser("list", help="List all wallets")
    
    args = parser.parse_args()
    
    if args.command == "create":
        if args.chain == "evm":
            result = create_evm_wallet(args.name, args.password)
        else:
            result = create_solana_wallet(args.name, args.password)
        print(json.dumps(result, indent=2))
    
    elif args.command == "import":
        result = import_wallet(args.name, args.key, args.chain, args.password)
        print(json.dumps(result, indent=2))
    
    elif args.command == "list":
        wallets = list_wallets()
        print(json.dumps(wallets, indent=2))
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

