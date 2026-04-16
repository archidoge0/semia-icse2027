---
name: kaspa-dev
description: "Comprehensive Kaspa blockchain development toolkit for building transactions, integrating wallets, creating dApps, block explorers, and interacting with the Kaspa network. Use when working with Kaspa blockchain development including: (1) Building and broadcasting transactions, (2) Generating addresses and managing wallets, (3) Creating dApps or block explorers, (4) Integrating Kaspa into existing applications (RainbowKit, OisyWallet, etc.), (5) Working with KRC20 tokens, (6) Setting up Kaspa nodes, (7) Using Kaspa SDKs (Rust, Go, JavaScript/TypeScript, Python, WASM). Supports Rust, Go, JavaScript/TypeScript, Python, and Motoko (Internet Computer) development."
---

# Kaspa Development

## Overview

This skill provides comprehensive support for Kaspa blockchain development across multiple programming languages and use cases. Whether you're building a simple wallet integration, a full dApp, a block explorer, or working with KRC20 tokens, this skill provides the patterns, SDK references, and boilerplate code you need.

## Quick Start

### Choose Your SDK

Kaspa provides official SDKs for multiple languages:

- **JavaScript/TypeScript**: `kaspa-wasm` - WebAssembly-based SDK for browser and Node.js
- **Rust**: `kaspa-rpc-client` and `kaspa-wallet-core` - Native Rust SDK
- **Go**: `github.com/kaspanet/kaspad` - Official Go implementation
- **Python**: Community SDKs available via PyPI
- **Motoko**: `kaspa` package on Mops for Internet Computer integration

### Common Tasks

#### Generate a Kaspa Address

**JavaScript/TypeScript:**
```javascript
import { PrivateKey, NetworkType } from 'kaspa-wasm';

const privateKey = PrivateKey.random(NetworkType.Mainnet);
const publicKey = privateKey.toPublicKey();
const address = publicKey.toAddress(NetworkType.Mainnet);

console.log('Address:', address.toString());
console.log('Private Key:', privateKey.toString());
```

**Rust:**
```rust
use kaspa_wallet_core::keys::{PrivateKey, PublicKey};
use kaspa_consensus_core::network::NetworkType;

let private_key = PrivateKey::random(NetworkType::Mainnet);
let public_key = private_key.to_public_key();
let address = public_key.to_address(NetworkType::Mainnet);

println!("Address: {}", address.to_string());
```

**Go:**
```go
import (
    "github.com/kaspanet/kaspad/domain/consensus/model/externalapi"
    "github.com/kaspanet/kaspad/util"
)

privateKey, _ := util.GeneratePrivateKey()
publicKey := privateKey.PublicKey()
address, _ := util.NewAddressPublicKey(publicKey.Serialize(), util.Bech32PrefixKaspaMain)

fmt.Printf("Address: %s\n", address.String())
```

#### Build and Broadcast a Transaction

**JavaScript/TypeScript:**
```javascript
import { Transaction, RpcClient, NetworkType } from 'kaspa-wasm';

const rpc = new RpcClient({
  url: 'wss://api.kaspa.org',
  network: NetworkType.Mainnet
});

await rpc.connect();

// Get UTXOs for the sender address
const utxos = await rpc.getUtxosByAddresses([senderAddress]);

// Build transaction
const tx = new Transaction({
  version: 0,
  inputs: utxos.map(utxo => ({
    previousOutpoint: utxo.outpoint,
    signatureScript: '', // Will be filled after signing
    sequence: 0,
    sigOpCount: 1
  })),
  outputs: [{
    amount: amount,
    scriptPublicKey: recipientScriptPublicKey
  }],
  lockTime: 0,
  subnetworkId: '00000000000000000000000000000000'
});

// Sign transaction
const signedTx = await signTransaction(tx, privateKey);

// Broadcast
const txId = await rpc.submitTransaction(signedTx);
console.log('Transaction ID:', txId);
```

## SDK References

For detailed SDK documentation and examples:

- **JavaScript/TypeScript (WASM)**: See [references/kaspa-wasm-sdk.md](references/kaspa-wasm-sdk.md)
- **Rust SDK**: See [references/kaspa-rust-sdk.md](references/kaspa-rust-sdk.md)
- **Go SDK**: See [references/kaspa-go-sdk.md](references/kaspa-go-sdk.md)
- **Python SDK**: See [references/kaspa-python-sdk.md](references/kaspa-python-sdk.md)
- **API Reference**: See [references/api-reference.md](references/api-reference.md) for Kaspa Developer Platform API

## Integration Guides

### Wallet Integration

For integrating Kaspa into wallets like RainbowKit, OisyWallet, or custom wallets:

See [references/wallet-integration.md](references/wallet-integration.md) for:
- Wallet connection patterns
- Transaction signing flows
- Address management
- Network switching

### Node Operations

For setting up and operating Kaspa nodes:

See [references/node-operations.md](references/node-operations.md) for:
- Docker deployment
- Binary installation
- Building from source
- Configuration options
- RPC node setup
- Monitoring and maintenance

### dApp Development

When building a Kaspa dApp:

1. **Setup**: Use the WASM SDK for browser compatibility
2. **Wallet Connection**: Implement wallet adapter pattern
3. **State Management**: Track balances, transactions, and UTXOs
4. **Transaction Building**: Use UTXO selection algorithms
5. **Error Handling**: Handle network failures and reorgs

### Block Explorer

To build a block explorer:

1. **Data Source**: Use Kaspa Developer Platform API or run your own node
2. **Indexing**: Index blocks, transactions, and addresses
3. **API Layer**: Build REST/GraphQL API for frontend
4. **Frontend**: Display blocks, transactions, addresses, and network stats

See API reference for available endpoints.

## KRC20 Tokens

Kaspa supports KRC20 tokens (similar to ERC20 on Ethereum). For token development:

See [references/krc20-tokens.md](references/krc20-tokens.md) for:
- Token contract structure
- Transfer and approval mechanisms
- Token metadata
- Integration patterns

## Network Types

Kaspa has three network types:

- **Mainnet**: Production network (prefix: `kaspa:`)
- **Testnet**: Testing network (prefix: `kaspatest:`)
- **Devnet**: Development network (prefix: `kaspadev:`)

Always use the correct network type for your use case.

## Address Formats

Kaspa uses Bech32 encoding for addresses:

- Mainnet: `kaspa:qqkqkzjvr7zwxxmjxjkmxx` (62 characters total)
- Testnet: `kaspatest:qqkqkzjvr7zwxxmjxjkmxx`
- Devnet: `kaspadev:qqkqkzjvr7zwxxmjxjkmxx`

## Scripts and Utilities

The `scripts/` directory contains utility scripts:

- `generate-address.py`: Generate Kaspa addresses
- `build-transaction.py`: Build and sign transactions
- `monitor-address.py`: Monitor address for incoming transactions

## Resources

### References

- **api-reference.md**: Kaspa Developer Platform API documentation
- **kaspa-wasm-sdk.md**: JavaScript/TypeScript WASM SDK guide
- **kaspa-rust-sdk.md**: Rust SDK documentation
- **kaspa-go-sdk.md**: Go SDK documentation
- **kaspa-python-sdk.md**: Python SDK documentation
- **krc20-tokens.md**: KRC20 token standard documentation
- **wallet-integration.md**: Wallet integration patterns and examples
- **node-operations.md**: Complete guide for running Kaspa nodes

### Assets

The `assets/` directory contains boilerplate templates:

- `dapp-template/`: React/Next.js dApp starter
- `explorer-template/`: Block explorer starter
- `wallet-adapter/`: Wallet adapter implementation

## Best Practices

1. **Always validate addresses** before using them
2. **Handle UTXO selection** carefully to avoid dust outputs
3. **Implement proper error handling** for network failures
4. **Test on testnet** before mainnet deployment
5. **Monitor for chain reorganizations** when confirming transactions
6. **Use fee estimation** for timely transaction confirmation
7. **Secure private keys** - never expose them in client-side code

## Getting Help

- **Documentation**: https://docs.kas.fyi/
- **GitHub**: https://github.com/kaspanet
- **Developer Platform**: https://kas.fyi/
- **Motoko Package**: https://mops.one/kaspa

## [Additional Markdown]

### references/api-reference.md

# Kaspa Developer Platform API Reference

Base URL: `https://api.kaspa.org`

## Authentication

API requests require an API key passed in the header:

```
Authorization: Bearer YOUR_API_KEY
```

Get an API key at: https://kas.fyi/

## Rate Limits

- Standard tier: 100 requests/minute
- Pro tier: 1000 requests/minute
- Enterprise: Custom limits

## Core RPC Endpoints

### Get Balance by Address

Retrieve the balance for a specific Kaspa address.

**Endpoint:** `POST /api/v1/rpc/get-balance-by-address`

**Request Body:**
```json
{
  "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx"
}
```

**Response:**
```json
{
  "balance": 1000000000,
  "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx"
}
```

### Get Balances by Addresses

Retrieve balances for multiple addresses (batch request).

**Endpoint:** `POST /api/v1/rpc/get-balances-by-addresses`

**Request Body:**
```json
{
  "addresses": [
    "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
    "kaspa:qqkqkzjvr7zwxxmjxjkmxy"
  ]
}
```

**Response:**
```json
{
  "entries": [
    {
      "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
      "balance": 1000000000
    },
    {
      "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxy",
      "balance": 500000000
    }
  ]
}
```

### Get UTXOs by Addresses

Retrieve UTXOs associated with specific addresses.

**Endpoint:** `POST /api/v1/rpc/get-utxos-by-addresses`

**Request Body:**
```json
{
  "addresses": ["kaspa:qqkqkzjvr7zwxxmjxjkmxx"]
}
```

**Response:**
```json
{
  "entries": [
    {
      "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
      "outpoint": {
        "transactionId": "abcd1234...",
        "index": 0
      },
      "utxoEntry": {
        "amount": 1000000000,
        "scriptPublicKey": "...",
        "blockDaaScore": 12345678,
        "isCoinbase": false
      }
    }
  ]
}
```

### Submit Transaction

Submit a signed transaction to the network.

**Endpoint:** `POST /api/v1/rpc/submit-transaction`

**Request Body:**
```json
{
  "transaction": {
    "version": 0,
    "inputs": [
      {
        "previousOutpoint": {
          "transactionId": "abcd1234...",
          "index": 0
        },
        "signatureScript": "483045022100...",
        "sequence": 0,
        "sigOpCount": 1
      }
    ],
    "outputs": [
      {
        "amount": 900000000,
        "scriptPublicKey": "76a914..."
      }
    ],
    "lockTime": 0,
    "subnetworkId": "00000000000000000000000000000000"
  }
}
```

**Response:**
```json
{
  "transactionId": "efgh5678..."
}
```

### Get Fee Estimate

Retrieve fee estimation data from the node.

**Endpoint:** `POST /api/v1/rpc/get-fee-estimate`

**Response:**
```json
{
  "priorityBucket": {
    "feeRate": 1000,
    "estimatedSeconds": 1
  },
  "normalBucket": {
    "feeRate": 100,
    "estimatedSeconds": 10
  },
  "lowBucket": {
    "feeRate": 10,
    "estimatedSeconds": 60
  }
}
```

### Get Block DAG Info

Provides information about the DAG structure.

**Endpoint:** `POST /api/v1/rpc/get-block-dag-info`

**Response:**
```json
{
  "networkName": "mainnet",
  "blockCount": 12345678,
  "headerCount": 12345678,
  "tipHashes": ["abcd1234..."],
  "difficulty": 123456789012345,
  "pastMedianTime": 1704067200000,
  "virtualParentHashes": ["efgh5678..."],
  "virtualDaaScore": 12345678,
  "sink": "ijkl9012...",
  "sinkBlueScore": 12345678
}
```

### Get Block

Retrieve a specific block by hash.

**Endpoint:** `POST /api/v1/rpc/get-block`

**Request Body:**
```json
{
  "hash": "abcd1234...",
  "includeTransactions": true
}
```

**Response:**
```json
{
  "block": {
    "header": {
      "version": 0,
      "hash": "abcd1234...",
      "hashMerkleRoot": "efgh5678...",
      "acceptedIdMerkleRoot": "ijkl9012...",
      "utxoCommitment": "mnop3456...",
      "timestamp": 1704067200000,
      "bits": 486604799,
      "nonce": 1234567890,
      "daaScore": 12345678,
      "blueScore": 12345678,
      "blueWork": "1234567890abcdef",
      "pruningPoint": "qrst7890..."
    },
    "transactions": [...]
  }
}
```

### Get Blocks

Retrieve multiple blocks by criteria.

**Endpoint:** `POST /api/v1/rpc/get-blocks`

**Request Body:**
```json
{
  "lowHash": "0000000000000000000000000000000000000000000000000000000000000000",
  "includeBlocks": true,
  "includeTransactions": false
}
```

### Get Sink

Retrieve the hash of the sink block (tip of the virtual chain).

**Endpoint:** `POST /api/v1/rpc/get-sink`

**Response:**
```json
{
  "sink": "abcd1234..."
}
```

### Get Sink Blue Score

Retrieve the blue score of the sink block.

**Endpoint:** `POST /api/v1/rpc/get-sink-blue-score`

**Response:**
```json
{
  "blueScore": 12345678
}
```

### Get Coin Supply

Returns the total current coin supply.

**Endpoint:** `POST /api/v1/rpc/get-coin-supply`

**Response:**
```json
{
  "circulatingSupply": 23000000000000000,
  "totalSupply": 28700000000000000,
  "maxSupply": 28700000000000000
}
```

### Get Current Network

Retrieve the current network identifier.

**Endpoint:** `POST /api/v1/rpc/get-current-network`

**Response:**
```json
{
  "network": "mainnet"
}
```

### Get Mempool Entries

Retrieve all mempool entries.

**Endpoint:** `POST /api/v1/rpc/get-mempool-entries`

**Request Body:**
```json
{
  "includeOrphanPool": false,
  "filterTransactionPool": false
}
```

### Get Mempool Entry

Retrieve a specific mempool entry by transaction ID.

**Endpoint:** `POST /api/v1/rpc/get-mempool-entry`

**Request Body:**
```json
{
  "transactionId": "abcd1234...",
  "includeOrphanPool": false
}
```

### Get Mempool Entries by Addresses

Retrieve mempool entries for specific addresses.

**Endpoint:** `POST /api/v1/rpc/get-mempool-entries-by-addresses`

**Request Body:**
```json
{
  "addresses": ["kaspa:qqkqkzjvr7zwxxmjxjkmxx"],
  "includeOrphanPool": false,
  "filterTransactionPool": false
}
```

### Estimate Network Hashes Per Second

Estimate the network hash rate.

**Endpoint:** `POST /api/v1/rpc/estimate-network-hashes-per-second`

**Request Body:**
```json
{
  "windowSize": 1000
}
```

**Response:**
```json
{
  "networkHashesPerSecond": "12345678901234567890"
}
```

## Block Endpoints

### Get Block Details

Retrieve details for a specific block.

**Endpoint:** `GET /api/v1/blocks/{hash}`

**Response:**
```json
{
  "hash": "abcd1234...",
  "version": 0,
  "hashMerkleRoot": "efgh5678...",
  "acceptedIdMerkleRoot": "ijkl9012...",
  "utxoCommitment": "mnop3456...",
  "timestamp": 1704067200000,
  "bits": 486604799,
  "nonce": 1234567890,
  "daaScore": 12345678,
  "blueScore": 12345678,
  "blueWork": "1234567890abcdef",
  "pruningPoint": "qrst7890...",
  "transactionCount": 5,
  "transactions": [...]
}
```

### Get Blocks by Blue Score Range

Retrieve blocks within a blue score range.

**Endpoint:** `GET /api/v1/blocks?startBlueScore={start}&endBlueScore={end}`

**Parameters:**
- `startBlueScore`: Starting blue score (inclusive)
- `endBlueScore`: Ending blue score (inclusive)
- Max range: 100 blocks per request

### Get Blocks by DAA Score Range

Retrieve blocks within a DAA score range.

**Endpoint:** `GET /api/v1/blocks/daa?startDaaScore={start}&endDaaScore={end}`

**Parameters:**
- `startDaaScore`: Starting DAA score (inclusive)
- `endDaaScore`: Ending DAA score (inclusive)
- Max range: 100 blocks per request

## Address Endpoints

### Get Address Tag

Retrieve address tag and metadata.

**Endpoint:** `GET /api/v1/addresses/{address}/tag`

**Response:**
```json
{
  "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
  "tag": "Exchange Name",
  "type": "exchange"
}
```

### Get Address Transactions

Retrieve paginated transactions for an address.

**Endpoint:** `GET /api/v1/addresses/{address}/transactions`

**Query Parameters:**
- `limit`: Number of results (default: 50, max: 500)
- `cursor`: Pagination cursor
- `acceptedOnly`: Filter to accepted transactions only
- `includePayload`: Include transaction payload

**Response:**
```json
{
  "transactions": [...],
  "cursor": "next_cursor",
  "hasMore": true
}
```

## Transaction Endpoints

### Get Transaction

Retrieve a transaction by ID.

**Endpoint:** `GET /api/v1/transactions/{transactionId}`

**Response:**
```json
{
  "transactionId": "abcd1234...",
  "version": 0,
  "inputs": [...],
  "outputs": [...],
  "lockTime": 0,
  "subnetworkId": "00000000000000000000000000000000",
  "gas": 0,
  "payload": "",
  "blockHash": "efgh5678...",
  "blockTime": 1704067200000,
  "isAccepted": true,
  "acceptingBlockHash": "ijkl9012...",
  "acceptingBlockBlueScore": 12345678
}
```

### Get Multiple Transactions

Retrieve multiple transactions in a single request.

**Endpoint:** `POST /api/v1/transactions`

**Request Body:**
```json
{
  "transactionIds": ["abcd1234...", "efgh5678..."]
}
```

**Max:** 500 transactions per request

### Get Transaction Outputs

Retrieve specific transaction outputs.

**Endpoint:** `GET /api/v1/transactions/{transactionId}/outputs/{index}`

**Response:**
```json
{
  "transactionId": "abcd1234...",
  "index": 0,
  "amount": 1000000000,
  "scriptPublicKey": "76a914...",
  "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
  "isSpent": false,
  "acceptingBlockHash": "efgh5678..."
}
```

### Create Transaction Acceptance

Retrieve acceptance data for multiple transactions.

**Endpoint:** `POST /api/v1/transactions/acceptance`

**Request Body:**
```json
{
  "transactionIds": ["abcd1234...", "efgh5678..."]
}
```

**Max:** 500 transactions per request

## Token Endpoints (KRC20)

### Get Token Metadata

Retrieve metadata for a KRC20 token.

**Endpoint:** `GET /api/v1/tokens/{ticker}/metadata`

**Response:**
```json
{
  "ticker": "KASPER",
  "name": "Kasper Token",
  "decimals": 8,
  "maxSupply": "100000000000000000",
  "minted": "50000000000000000",
  "holders": 1234,
  "transactions": 5678
}
```

### Get Token Market Data

Retrieve market data for KRC20 tokens.

**Endpoint:** `GET /api/v1/tokens/market-data`

**Query Parameters:**
- `tickers`: Comma-separated list of token tickers

### Get Token Chart Data

Retrieve chart data for a KRC20 token.

**Endpoint:** `GET /api/v1/tokens/{ticker}/chart`

**Query Parameters:**
- `interval`: Time interval (1h, 1d, 1w, 1m)
- `from`: Start timestamp
- `to`: End timestamp

## Data Types

### Address

Kaspa addresses use Bech32 encoding:
- Mainnet: `kaspa:qqkqkzjvr7zwxxmjxjkmxx`
- Testnet: `kaspatest:qqkqkzjvr7zwxxmjxjkmxx`
- Devnet: `kaspadev:qqkqkzjvr7zwxxmjxjkmxx`

### Transaction ID

32-byte hex string representing a transaction hash.

### Block Hash

32-byte hex string representing a block hash.

### Amount

Amounts are represented in sompi (1 KAS = 100,000,000 sompi).

### Blue Score

Kaspa's metric for measuring block depth in the DAG. Higher blue score = more confirmations.

### DAA Score

Difficulty Adjustment Algorithm score, used for difficulty calculations.

## Error Handling

### HTTP Status Codes

- `200`: Success
- `400`: Bad Request - Invalid parameters
- `401`: Unauthorized - Invalid API key
- `404`: Not Found - Resource doesn't exist
- `429`: Rate Limited - Too many requests
- `500`: Internal Server Error

### Error Response Format

```json
{
  "error": {
    "code": "INVALID_ADDRESS",
    "message": "The provided address is invalid"
  }
}
```

### Common Error Codes

- `INVALID_ADDRESS`: Address format is incorrect
- `INVALID_TRANSACTION_ID`: Transaction ID format is incorrect
- `INVALID_BLOCK_HASH`: Block hash format is incorrect
- `TRANSACTION_NOT_FOUND`: Transaction not found
- `BLOCK_NOT_FOUND`: Block not found
- `RATE_LIMIT_EXCEEDED`: Too many requests
- `INVALID_PARAMETERS`: Request parameters are invalid

## Pagination

Cursor-based pagination is used for list endpoints.

**Request:**
```
GET /api/v1/addresses/{address}/transactions?limit=50&cursor=abc123
```

**Response:**
```json
{
  "transactions": [...],
  "cursor": "next_cursor",
  "hasMore": true
}
```

Use the `cursor` from the response to fetch the next page. When `hasMore` is false, you've reached the end.

## Code Examples

### JavaScript/TypeScript

```typescript
import axios from 'axios';

const client = axios.create({
  baseURL: 'https://api.kaspa.org',
  headers: {
    'Authorization': 'Bearer YOUR_API_KEY'
  }
});

// Get balance
const getBalance = async (address: string) => {
  const response = await client.post('/api/v1/rpc/get-balance-by-address', {
    address
  });
  return response.data;
};

// Get transactions
const getTransactions = async (address: string, cursor?: string) => {
  const response = await client.get(`/api/v1/addresses/${address}/transactions`, {
    params: { limit: 50, cursor }
  });
  return response.data;
};
```

### Python

```python
import requests

BASE_URL = 'https://api.kaspa.org'
HEADERS = {
    'Authorization': 'Bearer YOUR_API_KEY'
}

# Get balance
def get_balance(address):
    response = requests.post(
        f'{BASE_URL}/api/v1/rpc/get-balance-by-address',
        json={'address': address},
        headers=HEADERS
    )
    return response.json()

# Get transactions
def get_transactions(address, cursor=None):
    params = {'limit': 50}
    if cursor:
        params['cursor'] = cursor
    
    response = requests.get(
        f'{BASE_URL}/api/v1/addresses/{address}/transactions',
        params=params,
        headers=HEADERS
    )
    return response.json()
```

### Go

```go
package main

import (
    "bytes"
    "encoding/json"
    "fmt"
    "net/http"
)

const baseURL = "https://api.kaspa.org"

func getBalance(apiKey, address string) (map[string]interface{}, error) {
    payload := map[string]string{"address": address}
    jsonData, _ := json.Marshal(payload)
    
    req, _ := http.NewRequest("POST", baseURL+"/api/v1/rpc/get-balance-by-address", bytes.NewBuffer(jsonData))
    req.Header.Set("Authorization", "Bearer "+apiKey)
    req.Header.Set("Content-Type", "application/json")
    
    client := &http.Client{}
    resp, err := client.Do(req)
    if err != nil {
        return nil, err
    }
    defer resp.Body.Close()
    
    var result map[string]interface{}
    json.NewDecoder(resp.Body).Decode(&result)
    return result, nil
}
```

### references/kaspa-go-sdk.md

# Kaspa Go SDK

The Kaspa Go SDK is the official Go implementation of the Kaspa protocol. It includes the full node implementation and client libraries.

## Installation

```bash
go get github.com/kaspanet/kaspad
```

## Core Packages

### Addresses

```go
import (
    "github.com/kaspanet/kaspad/util"
    "github.com/kaspanet/kaspad/domain/consensus/utils/txscript"
)

// Generate new address
func generateAddress() (*util.Address, error) {
    // Generate private key
    privateKey, err := util.GeneratePrivateKey()
    if err != nil {
        return nil, err
    }
    
    // Get public key
    publicKey := privateKey.PubKey()
    
    // Create address
    address, err := util.NewAddressPublicKey(
        publicKey.SerializeCompressed(),
        util.Bech32PrefixKaspaMain,
    )
    if err != nil {
        return nil, err
    }
    
    return address, nil
}

// Validate address
func validateAddress(addressStr string) (*util.Address, error) {
    address, err := util.DecodeAddress(addressStr, util.Bech32PrefixKaspaMain)
    if err != nil {
        return nil, err
    }
    return address, nil
}

// Get address string
addressString := address.String()
```

### Private Keys

```go
import "github.com/kaspanet/kaspad/util"

// Generate random private key
privateKey, err := util.GeneratePrivateKey()
if err != nil {
    log.Fatal(err)
}

// Get WIF
wif, err := util.NewWIF(privateKey, util.Bech32PrefixKaspaMain, true)
if err != nil {
    log.Fatal(err)
}
wifString := wif.String()

// Import from WIF
wif, err = util.DecodeWIF(wifString)
if err != nil {
    log.Fatal(err)
}
privateKey = wif.PrivKey
```

### Transactions

```go
import (
    "github.com/kaspanet/kaspad/domain/consensus/model/externalapi"
    "github.com/kaspanet/kaspad/domain/consensus/utils/transactionid"
)

// Create transaction
func createTransaction(inputs []*externalapi.DomainTransactionInput, 
    outputs []*externalapi.DomainTransactionOutput) *externalapi.DomainTransaction {
    
    return &externalapi.DomainTransaction{
        Version:      0,
        Inputs:       inputs,
        Outputs:      outputs,
        LockTime:     0,
        SubnetworkID: externalapi.DomainSubnetworkID{},
        Gas:          0,
        Payload:      nil,
    }
}

// Get transaction ID
func getTransactionID(tx *externalapi.DomainTransaction) *externalapi.DomainTransactionID {
    return consensushashing.TransactionID(tx)
}
```

### Transaction Input

```go
import "github.com/kaspanet/kaspad/domain/consensus/model/externalapi"

func createInput(txID *externalapi.DomainTransactionID, index uint32, 
    signatureScript []byte) *externalapi.DomainTransactionInput {
    
    return &externalapi.DomainTransactionInput{
        PreviousOutpoint: externalapi.DomainOutpoint{
            TransactionID: *txID,
            Index:         index,
        },
        SignatureScript: signatureScript,
        Sequence:        0,
        SigOpCount:      1,
    }
}
```

### Transaction Output

```go
import (
    "github.com/kaspanet/kaspad/domain/consensus/model/externalapi"
    "github.com/kaspanet/kaspad/domain/consensus/utils/txscript"
)

func createOutput(address *util.Address, amount uint64) (*externalapi.DomainTransactionOutput, error) {
    // Create script
    script, err := txscript.PayToAddrScript(address)
    if err != nil {
        return nil, err
    }
    
    return &externalapi.DomainTransactionOutput{
        Value:           amount,
        ScriptPublicKey: script,
    }, nil
}
```

## RPC Client

### Connecting to Node

```go
import (
    "context"
    "github.com/kaspanet/kaspad/infrastructure/network/rpcclient"
)

func connectToNode() (*rpcclient.RPCClient, error) {
    config := &rpcclient.Config{
        URL:      "wss://api.kaspa.org",
        Username: "",
        Password: "",
    }
    
    client, err := rpcclient.NewRPCClient(config)
    if err != nil {
        return nil, err
    }
    
    return client, nil
}
```

### Balance Operations

```go
import (
    "context"
    "github.com/kaspanet/kaspad/app/rpc/rpccontext"
)

// Get balance for address
func getBalance(client *rpcclient.RPCClient, address string) (uint64, error) {
    response, err := client.GetBalanceByAddress(context.Background(), 
        &rpccontext.GetBalanceByAddressRequestMessage{
            Address: address,
        })
    if err != nil {
        return 0, err
    }
    
    return response.Balance, nil
}

// Get balances for multiple addresses
func getBalances(client *rpcclient.RPCClient, addresses []string) (map[string]uint64, error) {
    response, err := client.GetBalancesByAddresses(context.Background(),
        &rpccontext.GetBalancesByAddressesRequestMessage{
            Addresses: addresses,
        })
    if err != nil {
        return nil, err
    }
    
    balances := make(map[string]uint64)
    for _, entry := range response.Entries {
        balances[entry.Address] = entry.Balance
    }
    
    return balances, nil
}
```

### UTXO Operations

```go
// Get UTXOs for addresses
func getUTXOs(client *rpcclient.RPCClient, addresses []string) ([]*externalapi.DomainUtxo, error) {
    response, err := client.GetUtxosByAddresses(context.Background(),
        &rpccontext.GetUtxosByAddressesRequestMessage{
            Addresses: addresses,
        })
    if err != nil {
        return nil, err
    }
    
    return response.Entries, nil
}
```

### Transaction Operations

```go
// Submit transaction
func submitTransaction(client *rpcclient.RPCClient, 
    tx *externalapi.DomainTransaction) (*externalapi.DomainTransactionID, error) {
    
    response, err := client.SubmitTransaction(context.Background(),
        &rpccontext.SubmitTransactionRequestMessage{
            Transaction:     tx,
            AllowOrphan:     false,
        })
    if err != nil {
        return nil, err
    }
    
    return response.TransactionID, nil
}

// Get mempool entries
func getMempoolEntries(client *rpcclient.RPCClient) ([]*externalapi.DomainTransaction, error) {
    response, err := client.GetMempoolEntries(context.Background(),
        &rpccontext.GetMempoolEntriesRequestMessage{
            IncludeOrphanPool:     false,
            FilterTransactionPool: false,
        })
    if err != nil {
        return nil, err
    }
    
    return response.Entries, nil
}

// Get mempool entry
func getMempoolEntry(client *rpcclient.RPCClient, 
    txID *externalapi.DomainTransactionID) (*externalapi.DomainTransaction, error) {
    
    response, err := client.GetMempoolEntry(context.Background(),
        &rpccontext.GetMempoolEntryRequestMessage{
            TransactionID:     txID,
            IncludeOrphanPool: false,
        })
    if err != nil {
        return nil, err
    }
    
    return response.Entry, nil
}
```

### Block Operations

```go
// Get block by hash
func getBlock(client *rpcclient.RPCClient, 
    blockHash *externalapi.DomainHash) (*externalapi.DomainBlock, error) {
    
    response, err := client.GetBlock(context.Background(),
        &rpccontext.GetBlockRequestMessage{
            Hash:                blockHash,
            IncludeTransactions: true,
        })
    if err != nil {
        return nil, err
    }
    
    return response.Block, nil
}

// Get blocks
func getBlocks(client *rpcclient.RPCClient, 
    lowHash *externalapi.DomainHash) ([]*externalapi.DomainBlock, error) {
    
    response, err := client.GetBlocks(context.Background(),
        &rpccontext.GetBlocksRequestMessage{
            LowHash:             lowHash,
            IncludeBlocks:       true,
            IncludeTransactions: false,
        })
    if err != nil {
        return nil, err
    }
    
    return response.Blocks, nil
}

// Get block DAG info
func getBlockDAGInfo(client *rpcclient.RPCClient) (*rpccontext.GetBlockDAGInfoResponseMessage, error) {
    return client.GetBlockDAGInfo(context.Background(),
        &rpccontext.GetBlockDAGInfoRequestMessage{})
}

// Get sink (tip)
func getSink(client *rpcclient.RPCClient) (*externalapi.DomainHash, error) {
    response, err := client.GetSink(context.Background(),
        &rpccontext.GetSinkRequestMessage{})
    if err != nil {
        return nil, err
    }
    
    return response.Sink, nil
}

// Get sink blue score
func getSinkBlueScore(client *rpcclient.RPCClient) (uint64, error) {
    response, err := client.GetSinkBlueScore(context.Background(),
        &rpccontext.GetSinkBlueScoreRequestMessage{})
    if err != nil {
        return 0, err
    }
    
    return response.BlueScore, nil
}
```

### Fee Estimation

```go
// Get fee estimate
func getFeeEstimate(client *rpcclient.RPCClient) (*rpccontext.GetFeeEstimateResponseMessage, error) {
    return client.GetFeeEstimate(context.Background(),
        &rpccontext.GetFeeEstimateRequestMessage{})
}
```

### Network Info

```go
// Get current network
func getCurrentNetwork(client *rpcclient.RPCClient) (string, error) {
    response, err := client.GetCurrentNetwork(context.Background(),
        &rpccontext.GetCurrentNetworkRequestMessage{})
    if err != nil {
        return "", err
    }
    
    return response.Network, nil
}

// Get coin supply
func getCoinSupply(client *rpcclient.RPCClient) (*rpccontext.GetCoinSupplyResponseMessage, error) {
    return client.GetCoinSupply(context.Background(),
        &rpccontext.GetCoinSupplyRequestMessage{})
}
```

## Transaction Building

### Complete Example

```go
func sendKaspa(
    client *rpcclient.RPCClient,
    senderKey *btcec.PrivateKey,
    recipientAddress *util.Address,
    amount uint64,
) (*externalapi.DomainTransactionID, error) {
    ctx := context.Background()
    
    // Get sender address
    senderPubKey := senderKey.PubKey()
    senderAddress, err := util.NewAddressPublicKey(
        senderPubKey.SerializeCompressed(),
        util.Bech32PrefixKaspaMain,
    )
    if err != nil {
        return nil, err
    }
    
    // Get UTXOs
    utxosResponse, err := client.GetUtxosByAddresses(ctx,
        &rpccontext.GetUtxosByAddressesRequestMessage{
            Addresses: []string{senderAddress.String()},
        })
    if err != nil {
        return nil, err
    }
    
    // Select UTXOs
    var totalInput uint64
    var selectedUtxos []*externalapi.DomainUtxo
    
    for _, utxo := range utxosResponse.Entries {
        selectedUtxos = append(selectedUtxos, utxo)
        totalInput += utxo.Entry.Amount()
        
        if totalInput >= amount {
            break
        }
    }
    
    if totalInput < amount {
        return nil, errors.New("insufficient funds")
    }
    
    // Get fee estimate
    feeEstimate, err := client.GetFeeEstimate(ctx,
        &rpccontext.GetFeeEstimateRequestMessage{})
    if err != nil {
        return nil, err
    }
    
    // Calculate fee
    estimatedSize := uint64(200 + len(selectedUtxos)*150 + 35)
    fee := feeEstimate.NormalBucket.FeeRate * estimatedSize
    
    // Create outputs
    recipientScript, err := txscript.PayToAddrScript(recipientAddress)
    if err != nil {
        return nil, err
    }
    
    outputs := []*externalapi.DomainTransactionOutput{
        {
            Value:           amount,
            ScriptPublicKey: recipientScript,
        },
    }
    
    // Add change output
    change := totalInput - amount - fee
    if change > 546 {
        senderScript, err := txscript.PayToAddrScript(senderAddress)
        if err != nil {
            return nil, err
        }
        outputs = append(outputs, &externalapi.DomainTransactionOutput{
            Value:           change,
            ScriptPublicKey: senderScript,
        })
    }
    
    // Create inputs
    inputs := make([]*externalapi.DomainTransactionInput, len(selectedUtxos))
    for i, utxo := range selectedUtxos {
        inputs[i] = &externalapi.DomainTransactionInput{
            PreviousOutpoint: utxo.Outpoint,
            SignatureScript:  nil,
            Sequence:         0,
            SigOpCount:       1,
        }
    }
    
    // Create transaction
    tx := &externalapi.DomainTransaction{
        Version:      0,
        Inputs:       inputs,
        Outputs:      outputs,
        LockTime:     0,
        SubnetworkID: externalapi.DomainSubnetworkID{},
        Gas:          0,
        Payload:      nil,
    }
    
    // Sign transaction
    signedTx, err := signTransaction(tx, senderKey)
    if err != nil {
        return nil, err
    }
    
    // Submit
    response, err := client.SubmitTransaction(ctx,
        &rpccontext.SubmitTransactionRequestMessage{
            Transaction: signedTx,
            AllowOrphan: false,
        })
    if err != nil {
        return nil, err
    }
    
    return response.TransactionID, nil
}

func signTransaction(tx *externalapi.DomainTransaction, 
    privateKey *btcec.PrivateKey) (*externalapi.DomainTransaction, error) {
    
    for i := range tx.Inputs {
        // Calculate signature hash
        sighash, err := txscript.CalcSignatureHash(
            tx.Outputs[tx.Inputs[i].PreviousOutpoint.Index].ScriptPublicKey,
            txscript.SigHashAll,
            tx,
            i,
        )
        if err != nil {
            return nil, err
        }
        
        // Sign
        signature, err := privateKey.Sign(sighash[:])
        if err != nil {
            return nil, err
        }
        
        // Create signature script
        sigScript, err := txscript.NewScriptBuilder().
            AddData(append(signature.Serialize(), byte(txscript.SigHashAll))).
            AddData(privateKey.PubKey().SerializeCompressed()).
            Script()
        if err != nil {
            return nil, err
        }
        
        tx.Inputs[i].SignatureScript = sigScript
    }
    
    return tx, nil
}
```

## Script Operations

### Pay to Address Script

```go
import "github.com/kaspanet/kaspad/domain/consensus/utils/txscript"

script, err := txscript.PayToAddrScript(address)
if err != nil {
    log.Fatal(err)
}
```

### Script Builder

```go
import "github.com/kaspanet/kaspad/domain/consensus/utils/txscript"

script, err := txscript.NewScriptBuilder().
    AddOp(txscript.OpDup).
    AddOp(txscript.OpHash160).
    AddData(publicKeyHash).
    AddOp(txscript.OpEqualVerify).
    AddOp(txscript.OpCheckSig).
    Script()
```

## Error Handling

```go
import (
    "errors"
    "github.com/kaspanet/kaspad/infrastructure/network/rpcclient"
)

func handleError(err error) {
    if err == nil {
        return
    }
    
    var rpcErr *rpcclient.RPCError
    if errors.As(err, &rpcErr) {
        switch rpcErr.Code {
        case rpcclient.ErrRPCInvalidAddressOrKey:
            log.Printf("Invalid address or key: %s", rpcErr.Message)
        case rpcclient.ErrRPCInvalidParameter:
            log.Printf("Invalid parameter: %s", rpcErr.Message)
        case rpcclient.ErrRPCClientNotConnected:
            log.Printf("Client not connected: %s", rpcErr.Message)
        default:
            log.Printf("RPC error %d: %s", rpcErr.Code, rpcErr.Message)
        }
    } else {
        log.Printf("Error: %v", err)
    }
}
```

## Best Practices

1. **Use context for cancellation** in all RPC calls
2. **Implement retry logic** for transient failures
3. **Validate all inputs** before sending to RPC
4. **Use proper UTXO selection** to minimize fees
5. **Implement fee estimation** for timely confirmations
6. **Secure private keys** using proper key management
7. **Test on testnet** before mainnet deployment

## Resources

- **GitHub**: https://github.com/kaspanet/kaspad
- **Documentation**: https://pkg.go.dev/github.com/kaspanet/kaspad
- **Go Report Card**: https://goreportcard.com/report/github.com/kaspanet/kaspad

### references/kaspa-python-sdk.md

# Kaspa Python SDK

Python SDKs for Kaspa blockchain development. While there isn't an official Python implementation, several community libraries are available.

## Installation

### Option 1: kaspa-python (Community)

```bash
pip install kaspa-python
```

### Option 2: Using WebAssembly

You can use the WASM SDK through Python's wasmtime or wasmer:

```bash
pip install wasmtime
```

### Option 3: REST API Client

```bash
pip install requests
```

## REST API Client

### Basic Client Setup

```python
import requests
from typing import Optional, Dict, Any, List

class KaspaClient:
    def __init__(self, api_key: str, base_url: str = "https://api.kaspa.org"):
        self.api_key = api_key
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def _post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        response = requests.post(
            f"{self.base_url}{endpoint}",
            json=data,
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def _get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        response = requests.get(
            f"{self.base_url}{endpoint}",
            params=params,
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
```

### Balance Operations

```python
class KaspaClient:
    # ... previous code ...
    
    def get_balance(self, address: str) -> int:
        """Get balance for a single address."""
        response = self._post("/api/v1/rpc/get-balance-by-address", {
            "address": address
        })
        return response["balance"]
    
    def get_balances(self, addresses: List[str]) -> Dict[str, int]:
        """Get balances for multiple addresses."""
        response = self._post("/api/v1/rpc/get-balances-by-addresses", {
            "addresses": addresses
        })
        return {
            entry["address"]: entry["balance"]
            for entry in response["entries"]
        }
```

### UTXO Operations

```python
class KaspaClient:
    # ... previous code ...
    
    def get_utxos(self, addresses: List[str]) -> List[Dict[str, Any]]:
        """Get UTXOs for addresses."""
        response = self._post("/api/v1/rpc/get-utxos-by-addresses", {
            "addresses": addresses
        })
        return response["entries"]
```

### Transaction Operations

```python
class KaspaClient:
    # ... previous code ...
    
    def submit_transaction(self, transaction: Dict[str, Any]) -> str:
        """Submit a signed transaction."""
        response = self._post("/api/v1/rpc/submit-transaction", {
            "transaction": transaction
        })
        return response["transactionId"]
    
    def get_transaction(self, tx_id: str) -> Dict[str, Any]:
        """Get transaction details."""
        return self._get(f"/api/v1/transactions/{tx_id}")
    
    def get_transactions(self, tx_ids: List[str]) -> List[Dict[str, Any]]:
        """Get multiple transactions."""
        response = self._post("/api/v1/transactions", {
            "transactionIds": tx_ids
        })
        return response["transactions"]
```

### Block Operations

```python
class KaspaClient:
    # ... previous code ...
    
    def get_block(self, block_hash: str, include_transactions: bool = True) -> Dict[str, Any]:
        """Get block by hash."""
        return self._get(f"/api/v1/blocks/{block_hash}")
    
    def get_block_dag_info(self) -> Dict[str, Any]:
        """Get block DAG information."""
        return self._post("/api/v1/rpc/get-block-dag-info", {})
    
    def get_sink(self) -> str:
        """Get sink block hash."""
        response = self._post("/api/v1/rpc/get-sink", {})
        return response["sink"]
```

### Fee Estimation

```python
class KaspaClient:
    # ... previous code ...
    
    def get_fee_estimate(self) -> Dict[str, Any]:
        """Get fee estimate."""
        return self._post("/api/v1/rpc/get-fee-estimate", {})
```

## Address Generation

### Using bech32 Library

```python
import bech32
import hashlib
import secrets
from typing import Tuple

def generate_private_key() -> bytes:
    """Generate a random 32-byte private key."""
    return secrets.token_bytes(32)

def private_key_to_public_key(private_key: bytes) -> bytes:
    """
    Convert private key to public key.
    Note: This requires secp256k1 library.
    """
    import secp256k1
    
    privkey = secp256k1.PrivateKey(private_key)
    pubkey = privkey.pubkey
    return pubkey.serialize()

def public_key_to_address(public_key: bytes, network: str = "mainnet") -> str:
    """Convert public key to Kaspa address."""
    # Calculate hash160
    sha256_hash = hashlib.sha256(public_key).digest()
    ripemd160 = hashlib.new('ripemd160')
    ripemd160.update(sha256_hash)
    hash160 = ripemd160.digest()
    
    # Encode with bech32
    prefix = "kaspa" if network == "mainnet" else f"kaspa{network}"
    converted = bech32.convertbits(hash160, 8, 5)
    address = bech32.bech32_encode(prefix, converted)
    
    return address

def validate_address(address: str) -> bool:
    """Validate a Kaspa address."""
    try:
        prefix, data = bech32.bech32_decode(address)
        if prefix not in ["kaspa", "kaspatest", "kaspadev"]:
            return False
        if data is None:
            return False
        return True
    except:
        return False

# Example usage
if __name__ == "__main__":
    # Generate new address
    private_key = generate_private_key()
    public_key = private_key_to_public_key(private_key)
    address = public_key_to_address(public_key)
    
    print(f"Address: {address}")
    print(f"Private Key: {private_key.hex()}")
```

## Transaction Building

### Transaction Structure

```python
from dataclasses import dataclass
from typing import List, Optional
import json

@dataclass
class Outpoint:
    transaction_id: str
    index: int
    
    def to_dict(self) -> dict:
        return {
            "transactionId": self.transaction_id,
            "index": self.index
        }

@dataclass
class TransactionInput:
    previous_outpoint: Outpoint
    signature_script: str
    sequence: int = 0
    sig_op_count: int = 1
    
    def to_dict(self) -> dict:
        return {
            "previousOutpoint": self.previous_outpoint.to_dict(),
            "signatureScript": self.signature_script,
            "sequence": self.sequence,
            "sigOpCount": self.sig_op_count
        }

@dataclass
class ScriptPublicKey:
    version: int
    script: str
    
    def to_dict(self) -> dict:
        return {
            "version": self.version,
            "script": self.script
        }

@dataclass
class TransactionOutput:
    amount: int
    script_public_key: ScriptPublicKey
    
    def to_dict(self) -> dict:
        return {
            "amount": self.amount,
            "scriptPublicKey": self.script_public_key.to_dict()
        }

@dataclass
class Transaction:
    version: int
    inputs: List[TransactionInput]
    outputs: List[TransactionOutput]
    lock_time: int = 0
    subnetwork_id: str = "00000000000000000000000000000000"
    gas: int = 0
    payload: str = ""
    
    def to_dict(self) -> dict:
        return {
            "version": self.version,
            "inputs": [inp.to_dict() for inp in self.inputs],
            "outputs": [out.to_dict() for out in self.outputs],
            "lockTime": self.lock_time,
            "subnetworkId": self.subnetwork_id,
            "gas": self.gas,
            "payload": self.payload
        }
    
    def to_json(self) -> str:
        return json.dumps(self.to_dict())
```

### Building a Transaction

```python
class TransactionBuilder:
    def __init__(self, client: KaspaClient):
        self.client = client
    
    def build_transaction(
        self,
        sender_address: str,
        recipient_address: str,
        amount: int,
        private_key: bytes
    ) -> Transaction:
        """Build a simple transaction."""
        # Get UTXOs
        utxos = self.client.get_utxos([sender_address])
        
        # Select UTXOs
        selected_utxos = []
        total_input = 0
        
        for utxo in utxos:
            selected_utxos.append(utxo)
            total_input += utxo["utxoEntry"]["amount"]
            
            if total_input >= amount:
                break
        
        if total_input < amount:
            raise ValueError("Insufficient funds")
        
        # Get fee estimate
        fee_estimate = self.client.get_fee_estimate()
        fee_rate = fee_estimate["normalBucket"]["feeRate"]
        
        # Calculate fee
        estimated_size = 200 + len(selected_utxos) * 150 + 35
        fee = fee_rate * estimated_size
        
        # Create recipient output
        recipient_script = self._address_to_script(recipient_address)
        outputs = [
            TransactionOutput(
                amount=amount,
                script_public_key=ScriptPublicKey(
                    version=0,
                    script=recipient_script
                )
            )
        ]
        
        # Add change output
        change = total_input - amount - fee
        if change > 546:  # Dust threshold
            sender_script = self._address_to_script(sender_address)
            outputs.append(
                TransactionOutput(
                    amount=change,
                    script_public_key=ScriptPublicKey(
                        version=0,
                        script=sender_script
                    )
                )
            )
        
        # Create inputs
        inputs = []
        for utxo in selected_utxos:
            inputs.append(
                TransactionInput(
                    previous_outpoint=Outpoint(
                        transaction_id=utxo["outpoint"]["transactionId"],
                        index=utxo["outpoint"]["index"]
                    ),
                    signature_script=""  # Will be filled after signing
                )
            )
        
        return Transaction(
            version=0,
            inputs=inputs,
            outputs=outputs
        )
    
    def _address_to_script(self, address: str) -> str:
        """Convert address to script public key."""
        # This is a simplified version
        # In production, use proper script generation
        import hashlib
        import bech32
        
        prefix, data = bech32.bech32_decode(address)
        hash160 = bytes(bech32.convertbits(data, 5, 8, False))
        
        # P2PKH script: OP_DUP OP_HASH160 <pubKeyHash> OP_EQUALVERIFY OP_CHECKSIG
        script = f"76a914{hash160.hex()}88ac"
        return script
```

## Mnemonic and HD Wallets

### BIP39 Implementation

```python
import hashlib
import hmac
import secrets
from typing import List

# BIP39 English word list (first 10 words as example)
WORD_LIST = [
    "abandon", "ability", "able", "about", "above", "absent", "absorb", "abstract",
    "absurd", "abuse", "access", "accident", "account", "accuse", "achieve", "acid",
    # ... full word list would be here
]

def generate_mnemonic(strength: int = 256) -> List[str]:
    """Generate BIP39 mnemonic phrase."""
    # Generate entropy
    entropy = secrets.token_bytes(strength // 8)
    
    # Calculate checksum
    checksum_length = strength // 32
    checksum = hashlib.sha256(entropy).digest()
    checksum_bits = bin(checksum[0])[2:].zfill(8)[:checksum_length]
    
    # Convert to binary string
    entropy_bits = ''.join(format(b, '08b') for b in entropy)
    bits = entropy_bits + checksum_bits
    
    # Split into 11-bit groups
    words = []
    for i in range(0, len(bits), 11):
        index = int(bits[i:i+11], 2)
        words.append(WORD_LIST[index])
    
    return words

def mnemonic_to_seed(mnemonic: List[str], passphrase: str = "") -> bytes:
    """Convert mnemonic to seed."""
    mnemonic_str = " ".join(mnemonic)
    salt = ("mnemonic" + passphrase).encode()
    
    # PBKDF2
    seed = hashlib.pbkdf2_hmac(
        'sha512',
        mnemonic_str.encode(),
        salt,
        2048
    )
    
    return seed
```

### BIP32 HD Wallet

```python
import hmac
import hashlib
import struct
from typing import Tuple

class HDKey:
    def __init__(self, key: bytes, chain_code: bytes, depth: int = 0, 
                 index: int = 0, parent_fingerprint: bytes = b'\x00\x00\x00\x00'):
        self.key = key
        self.chain_code = chain_code
        self.depth = depth
        self.index = index
        self.parent_fingerprint = parent_fingerprint
    
    def derive_child(self, index: int) -> 'HDKey':
        """Derive child key at given index."""
        # Data to HMAC
        if index >= 0x80000000:  # Hardened
            data = b'\x00' + self.key + struct.pack('>I', index)
        else:
            # Get public key
            public_key = self._private_to_public(self.key)
            data = public_key + struct.pack('>I', index)
        
        # HMAC-SHA512
        hmac_result = hmac.new(self.chain_code, data, hashlib.sha512).digest()
        
        # Split result
        left = hmac_result[:32]
        right = hmac_result[32:]
        
        # Calculate child key
        child_key = (int.from_bytes(left, 'big') + 
                    int.from_bytes(self.key, 'big')) % (2**256)
        child_key_bytes = child_key.to_bytes(32, 'big')
        
        # Fingerprint
        public_key = self._private_to_public(self.key)
        fingerprint = hashlib.new('ripemd160', 
                                 hashlib.sha256(public_key).digest()).digest()[:4]
        
        return HDKey(
            key=child_key_bytes,
            chain_code=right,
            depth=self.depth + 1,
            index=index,
            parent_fingerprint=fingerprint
        )
    
    def derive_path(self, path: str) -> 'HDKey':
        """Derive key from path string (e.g., "m/44'/111111'/0'/0/0")."""
        indices = path.replace("m/", "").split("/")
        key = self
        
        for index_str in indices:
            if "'" in index_str:
                index = int(index_str.replace("'", "")) + 0x80000000
            else:
                index = int(index_str)
            key = key.derive_child(index)
        
        return key
    
    def _private_to_public(self, private_key: bytes) -> bytes:
        """Convert private key to public key."""
        import secp256k1
        privkey = secp256k1.PrivateKey(private_key)
        return privkey.pubkey.serialize()
    
    @classmethod
    def from_seed(cls, seed: bytes) -> 'HDKey':
        """Create master key from seed."""
        hmac_result = hmac.new(b'Bitcoin seed', seed, hashlib.sha512).digest()
        return cls(key=hmac_result[:32], chain_code=hmac_result[32:])
```

## Error Handling

```python
class KaspaError(Exception):
    """Base exception for Kaspa operations."""
    pass

class InsufficientFundsError(KaspaError):
    """Raised when there are insufficient funds."""
    pass

class InvalidAddressError(KaspaError):
    """Raised when address is invalid."""
    pass

class TransactionError(KaspaError):
    """Raised when transaction fails."""
    pass

class RPCError(KaspaError):
    """Raised when RPC call fails."""
    def __init__(self, message: str, code: int = None):
        super().__init__(message)
        self.code = code
```

## Complete Example

```python
#!/usr/bin/env python3
"""
Complete example of using Kaspa Python SDK
"""

from kaspa_client import KaspaClient
from transaction import TransactionBuilder
from address import generate_private_key, private_key_to_public_key, public_key_to_address
from mnemonic import generate_mnemonic, mnemonic_to_seed
from hd_wallet import HDKey

def main():
    # Initialize client
    client = KaspaClient(api_key="your-api-key")
    
    # Generate mnemonic
    mnemonic = generate_mnemonic(24)
    print(f"Mnemonic: {' '.join(mnemonic)}")
    
    # Generate seed
    seed = mnemonic_to_seed(mnemonic)
    
    # Create HD wallet
    master_key = HDKey.from_seed(seed)
    
    # Derive Kaspa address (coin type 111111)
    kaspa_key = master_key.derive_path("m/44'/111111'/0'/0/0")
    
    # Get address
    public_key = kaspa_key._private_to_public(kaspa_key.key)
    address = public_key_to_address(public_key)
    print(f"Address: {address}")
    
    # Check balance
    balance = client.get_balance(address)
    print(f"Balance: {balance} sompi")
    
    # Build transaction (if balance > 0)
    if balance > 0:
        builder = TransactionBuilder(client)
        
        tx = builder.build_transaction(
            sender_address=address,
            recipient_address="kaspa:recipient_address_here",
            amount=1000000,  # 0.01 KAS
            private_key=kaspa_key.key
        )
        
        print(f"Transaction: {tx.to_json()}")
        
        # Submit transaction
        # tx_id = client.submit_transaction(tx.to_dict())
        # print(f"Transaction ID: {tx_id}")

if __name__ == "__main__":
    main()
```

## Best Practices

1. **Use environment variables** for API keys
2. **Validate all addresses** before using them
3. **Implement proper error handling** for all operations
4. **Use testnet** for development and testing
5. **Secure private keys** - never hardcode them
6. **Use proper UTXO selection** algorithms
7. **Implement fee estimation** for timely confirmations

## Resources

- **PyPI**: Search for `kaspa-python` or related packages
- **GitHub**: https://github.com/kaspanet (for reference implementations)
- **Documentation**: https://docs.kas.fyi/
- **Bech32**: https://github.com/sipa/bech32 (for address encoding)
- **secp256k1**: https://github.com/ludbb/secp256k1-py

## Dependencies

```txt
requests>=2.28.0
bech32>=1.2.0
secp256k1>=0.14.0
```

### references/kaspa-rust-sdk.md

# Kaspa Rust SDK

The Kaspa Rust SDK provides native Rust bindings for interacting with the Kaspa blockchain. This is the primary implementation used by the Kaspa network itself.

## Installation

Add to your `Cargo.toml`:

```toml
[dependencies]
kaspa-rpc-client = "0.14"
kaspa-wallet-core = "0.14"
kaspa-consensus-core = "0.14"
kaspa-addresses = "0.14"
kaspa-txscript = "0.14"
kaspa-utils = "0.14"
```

## Core Modules

### Addresses

```rust
use kaspa_addresses::{Address, Prefix};
use kaspa_consensus_core::network::NetworkType;

// Create address from string
let address = Address::try_from("kaspa:qqkqkzjvr7zwxxmjxjkmxx")?;

// Create address from public key hash
let address = Address::new(
    Prefix::Mainnet,
    Version::PubKey,
    &public_key_hash
);

// Validate address
let is_valid = Address::try_from("kaspa:qqkqkzjvr7zwxxmjxjkmxx").is_ok();

// Get string representation
let address_string = address.to_string();
```

### Private Keys

```rust
use kaspa_wallet_core::keys::{PrivateKey, PublicKey};
use kaspa_consensus_core::network::NetworkType;

// Generate random private key
let private_key = PrivateKey::random(NetworkType::Mainnet);

// Import from WIF
let private_key = PrivateKey::from_wif("Kx...", NetworkType::Mainnet)?;

// Get public key
let public_key = private_key.to_public_key();

// Export to WIF
let wif = private_key.to_wif();
```

### Transactions

```rust
use kaspa_consensus_core::tx::{Transaction, TransactionInput, TransactionOutput};
use kaspa_consensus_core::subnetwork::SubnetworkId;

// Create transaction
let tx = Transaction::new(
    0, // version
    vec![input], // inputs
    vec![output], // outputs
    0, // lock_time
    SubnetworkId::from_bytes([0; 32]),
    0, // gas
    vec![], // payload
);

// Get transaction ID
let tx_id = tx.id();

// Serialize
let serialized = tx.serialize();
```

### Transaction Input

```rust
use kaspa_consensus_core::tx::{TransactionInput, TransactionOutpoint};

let input = TransactionInput::new(
    TransactionOutpoint::new(tx_id, index),
    signature_script,
    sequence,
    sig_op_count,
);
```

### Transaction Output

```rust
use kaspa_consensus_core::tx::{TransactionOutput, ScriptPublicKey};

let output = TransactionOutput::new(
    amount,
    ScriptPublicKey::new(version, script),
);
```

## RPC Client

### Connecting to Node

```rust
use kaspa_rpc_client::Client;
use kaspa_consensus_core::network::NetworkType;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    // Create client
    let client = Client::new(
        "wss://api.kaspa.org",
        NetworkType::Mainnet,
    ).await?;
    
    // Connect
    client.connect().await?;
    
    // Use client...
    
    // Disconnect
    client.disconnect().await?;
    
    Ok(())
}
```

### Balance Operations

```rust
use kaspa_rpc_client::GetBalanceByAddressRequest;

// Get balance for single address
let request = GetBalanceByAddressRequest {
    address: "kaspa:qqkqkzjvr7zwxxmjxjkmxx".into(),
};

let response = client.get_balance_by_address(request).await?;
println!("Balance: {}", response.balance);

// Get balances for multiple addresses
use kaspa_rpc_client::GetBalancesByAddressesRequest;

let request = GetBalancesByAddressesRequest {
    addresses: vec![
        "kaspa:qqkqkzjvr7zwxxmjxjkmxx".into(),
        "kaspa:qqkqkzjvr7zwxxmjxjkmxy".into(),
    ],
};

let response = client.get_balances_by_addresses(request).await?;
for entry in response.entries {
    println!("{}: {}", entry.address, entry.balance);
}
```

### UTXO Operations

```rust
use kaspa_rpc_client::GetUtxosByAddressesRequest;

let request = GetUtxosByAddressesRequest {
    addresses: vec!["kaspa:qqkqkzjvr7zwxxmjxjkmxx".into()],
};

let response = client.get_utxos_by_addresses(request).await?;

for entry in response.entries {
    println!("UTXO: {}:{}", 
        entry.outpoint.transaction_id,
        entry.outpoint.index
    );
    println!("  Amount: {}", entry.utxo_entry.amount);
    println!("  Is Coinbase: {}", entry.utxo_entry.is_coinbase);
}
```

### Transaction Operations

```rust
use kaspa_rpc_client::SubmitTransactionRequest;

// Submit transaction
let request = SubmitTransactionRequest {
    transaction: signed_tx,
    allow_orphan: false,
};

let response = client.submit_transaction(request).await?;
println!("Transaction ID: {}", response.transaction_id);

// Get mempool entries
use kaspa_rpc_client::GetMempoolEntriesRequest;

let request = GetMempoolEntriesRequest {
    include_orphan_pool: false,
    filter_transaction_pool: false,
};

let response = client.get_mempool_entries(request).await?;

// Get mempool entry
use kaspa_rpc_client::GetMempoolEntryRequest;

let request = GetMempoolEntryRequest {
    transaction_id: tx_id,
    include_orphan_pool: false,
};

let response = client.get_mempool_entry(request).await?;
```

### Block Operations

```rust
use kaspa_rpc_client::{GetBlockRequest, GetBlocksRequest, GetBlockDagInfoRequest};

// Get block by hash
let request = GetBlockRequest {
    hash: block_hash,
    include_transactions: true,
};

let response = client.get_block(request).await?;

// Get blocks
let request = GetBlocksRequest {
    low_hash: Some(low_hash),
    include_blocks: true,
    include_transactions: false,
};

let response = client.get_blocks(request).await?;

// Get block DAG info
let response = client.get_block_dag_info(GetBlockDagInfoRequest {}).await?;
println!("Block count: {}", response.block_count);
println!("Tip hashes: {:?}", response.tip_hashes);

// Get sink (tip)
use kaspa_rpc_client::GetSinkRequest;
let response = client.get_sink(GetSinkRequest {}).await?;

// Get sink blue score
use kaspa_rpc_client::GetSinkBlueScoreRequest;
let response = client.get_sink_blue_score(GetSinkBlueScoreRequest {}).await?;
```

### Fee Estimation

```rust
use kaspa_rpc_client::GetFeeEstimateRequest;

let response = client.get_fee_estimate(GetFeeEstimateRequest {}).await?;

println!("Priority fee rate: {}", response.priority_bucket.fee_rate);
println!("Normal fee rate: {}", response.normal_bucket.fee_rate);
println!("Low fee rate: {}", response.low_bucket.fee_rate);
```

### Network Info

```rust
use kaspa_rpc_client::{GetCurrentNetworkRequest, GetCoinSupplyRequest};

// Get current network
let response = client.get_current_network(GetCurrentNetworkRequest {}).await?;

// Get coin supply
let response = client.get_coin_supply(GetCoinSupplyRequest {}).await?;
println!("Circulating: {}", response.circulating_supply);
println!("Total: {}", response.total_supply);
```

## Transaction Building

### Complete Example

```rust
use kaspa_wallet_core::tx::{Generator, PaymentOutput, Fees};
use kaspa_wallet_core::utxo::UtxoEntryReference;
use kaspa_consensus_core::tx::{Transaction, TransactionInput, TransactionOutput};
use kaspa_txscript::pay_to_address_script;

async fn send_kaspa(
    client: &Client,
    sender_key: &PrivateKey,
    recipient_address: &Address,
    amount: u64,
) -> Result<String, Box<dyn std::error::Error>> {
    // Get sender address
    let sender_public_key = sender_key.to_public_key();
    let sender_address = sender_public_key.to_address(NetworkType::Mainnet);
    
    // Get UTXOs
    let utxos_response = client
        .get_utxos_by_addresses(GetUtxosByAddressesRequest {
            addresses: vec![sender_address.to_string()],
        })
        .await?;
    
    // Convert UTXOs
    let utxos: Vec<UtxoEntryReference> = utxos_response
        .entries
        .into_iter()
        .map(|e| UtxoEntryReference::from(e))
        .collect();
    
    // Get fee estimate
    let fee_estimate = client
        .get_fee_estimate(GetFeeEstimateRequest {})
        .await?;
    
    // Create payment outputs
    let outputs = vec![PaymentOutput {
        address: recipient_address.clone(),
        amount,
    }];
    
    // Create generator
    let generator = Generator::new(
        utxos,
        outputs,
        Fees::new(fee_estimate.normal_bucket.fee_rate),
        Some(sender_address),
    )?;
    
    // Generate transaction
    let tx = generator.generate()?;
    
    // Sign transaction
    let signed_tx = sign_transaction(tx, sender_key)?;
    
    // Submit
    let response = client
        .submit_transaction(SubmitTransactionRequest {
            transaction: signed_tx,
            allow_orphan: false,
        })
        .await?;
    
    Ok(response.transaction_id.to_string())
}

fn sign_transaction(
    mut tx: Transaction,
    private_key: &PrivateKey,
) -> Result<Transaction, Box<dyn std::error::Error>> {
    // Sign each input
    for i in 0..tx.inputs.len() {
        let sighash = tx.signature_hash(i, SigHashType::All)?;
        let signature = private_key.sign_schnorr(&sighash)?;
        
        tx.inputs[i].signature_script = create_signature_script(&signature, &private_key.to_public_key());
    }
    
    Ok(tx)
}
```

## Mnemonic and HD Wallets

### BIP39 Mnemonic

```rust
use kaspa_wallet_core::mnemonic::Mnemonic;

// Generate new mnemonic
let mnemonic = Mnemonic::random(24, Default::default())?;
let phrase = mnemonic.phrase();

// Validate mnemonic
let is_valid = Mnemonic::validate(phrase, Default::default()).is_ok();

// Generate seed
let seed = mnemonic.to_seed("optional_password");
```

### BIP32 HD Wallet

```rust
use kaspa_wallet_core::derivation::DerivationPath;
use kaspa_wallet_core::xprv::XPrv;
use kaspa_wallet_core::xpub::XPub;

// Create extended private key from seed
let xprv = XPrv::from_seed(&seed)?;

// Derivation path for Kaspa (coin type 111111)
let path = DerivationPath::from_str("m/44'/111111'/0'/0/0")?;

// Derive child key
let child_xprv = xprv.derive_path(&path)?;

// Get private key
let private_key = child_xprv.to_private_key();

// Get extended public key
let xpub = xprv.to_xpub();

// Derive addresses from xpub (watch-only)
let child_xpub = xpub.derive_path(&path)?;
let public_key = child_xpub.to_public_key();
let address = public_key.to_address(NetworkType::Mainnet);
```

## Script Operations

### Pay to Address Script

```rust
use kaspa_txscript::pay_to_address_script;

let script = pay_to_address_script(&address);
```

### Script Builder

```rust
use kaspa_txscript::builder::ScriptBuilder;
use kaspa_txscript::opcodes::OpCodes;

let script = ScriptBuilder::new()
    .add_op(OpCodes::OpDup)?
    .add_op(OpCodes::OpHash160)?
    .add_data(&public_key_hash)?
    .add_op(OpCodes::OpEqualVerify)?
    .add_op(OpCodes::OpCheckSig)?
    .build()?;
```

## Error Handling

```rust
use kaspa_rpc_client::Error;

match result {
    Ok(response) => {
        // Handle success
    }
    Err(Error::Connection(e)) => {
        eprintln!("Connection error: {}", e);
    }
    Err(Error::Rpc(e)) => {
        eprintln!("RPC error: {} - {}", e.code, e.message);
    }
    Err(Error::Serialization(e)) => {
        eprintln!("Serialization error: {}", e);
    }
    Err(e) => {
        eprintln!("Unknown error: {}", e);
    }
}
```

## Async Runtime

The Kaspa Rust SDK requires an async runtime. Use Tokio:

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    // Your async code here
    Ok(())
}
```

Or with custom runtime:

```rust
use tokio::runtime::Runtime;

let rt = Runtime::new()?;
rt.block_on(async {
    // Your async code here
});
```

## Best Practices

1. **Use connection pooling** for high-throughput applications
2. **Implement retry logic** for transient failures
3. **Validate all inputs** before sending to RPC
4. **Use proper UTXO management** to avoid dust outputs
5. **Implement fee estimation** for timely confirmations
6. **Secure private keys** using proper key management
7. **Test on testnet** before mainnet deployment

## Resources

- **Crates.io**: https://crates.io/crates/kaspa-rpc-client
- **GitHub**: https://github.com/kaspanet/rusty-kaspa
- **Documentation**: https://docs.rs/kaspa-rpc-client/

### references/kaspa-wasm-sdk.md

# Kaspa WASM SDK (JavaScript/TypeScript)

The Kaspa WASM SDK provides a WebAssembly-based interface for interacting with the Kaspa blockchain in JavaScript and TypeScript environments.

## Installation

```bash
npm install kaspa-wasm
# or
yarn add kaspa-wasm
```

## Network Types

```typescript
import { NetworkType } from 'kaspa-wasm';

NetworkType.Mainnet  // Production network
NetworkType.Testnet  // Test network
NetworkType.Devnet   // Development network
```

## Core Classes

### PrivateKey

Represents a private key for signing transactions.

```typescript
import { PrivateKey, NetworkType } from 'kaspa-wasm';

// Generate a random private key
const privateKey = PrivateKey.random(NetworkType.Mainnet);

// Import from WIF (Wallet Import Format)
const privateKeyFromWif = PrivateKey.fromWif('Kx...', NetworkType.Mainnet);

// Get public key
const publicKey = privateKey.toPublicKey();

// Export to WIF
const wif = privateKey.toWif();
```

### PublicKey

Represents a public key derived from a private key.

```typescript
import { PublicKey, NetworkType } from 'kaspa-wasm';

// From private key
const publicKey = privateKey.toPublicKey();

// Generate address
const address = publicKey.toAddress(NetworkType.Mainnet);

// Serialize
const serialized = publicKey.toString();
```

### Address

Represents a Kaspa address.

```typescript
import { Address, NetworkType } from 'kaspa-wasm';

// From string
const address = Address.fromString('kaspa:qqkqkzjvr7zwxxmjxjkmxx');

// Validate
const isValid = Address.validate('kaspa:qqkqkzjvr7zwxxmjxjkmxx', NetworkType.Mainnet);

// Get string representation
const addressString = address.toString();

// Get version
const version = address.getVersion();

// Get prefix
const prefix = address.getPrefix();
```

### Transaction

Represents a Kaspa transaction.

```typescript
import { Transaction } from 'kaspa-wasm';

// Create a new transaction
const tx = new Transaction({
  version: 0,
  inputs: [],
  outputs: [],
  lockTime: 0,
  subnetworkId: '00000000000000000000000000000000',
  gas: 0,
  payload: ''
});

// Get transaction ID
const txId = tx.id();

// Serialize
const serialized = tx.serialize();

// Deserialize
const txFromBytes = Transaction.deserialize(serialized);
```

### TransactionInput

Represents a transaction input (spending a UTXO).

```typescript
import { TransactionInput, Outpoint } from 'kaspa-wasm';

const input = new TransactionInput({
  previousOutpoint: new Outpoint({
    transactionId: 'abcd1234...',
    index: 0
  }),
  signatureScript: '',
  sequence: 0,
  sigOpCount: 1
});
```

### TransactionOutput

Represents a transaction output (creating a UTXO).

```typescript
import { TransactionOutput, ScriptPublicKey } from 'kaspa-wasm';

const output = new TransactionOutput({
  value: 1000000000n, // Amount in sompi
  scriptPublicKey: new ScriptPublicKey({
    version: 0,
    script: '76a914...' // hex-encoded script
  })
});
```

### Outpoint

References a specific output in a transaction.

```typescript
import { Outpoint } from 'kaspa-wasm';

const outpoint = new Outpoint({
  transactionId: 'abcd1234...',
  index: 0
});
```

### ScriptPublicKey

Represents the locking script for an output.

```typescript
import { ScriptPublicKey, Address, NetworkType } from 'kaspa-wasm';

// Create from address
const address = Address.fromString('kaspa:qqkqkzjvr7zwxxmjxjkmxx');
const scriptPublicKey = address.toScriptPublicKey();

// Or manually
const script = new ScriptPublicKey({
  version: 0,
  script: '76a914...'
});
```

## RPC Client

### RpcClient

WebSocket-based RPC client for interacting with Kaspa nodes.

```typescript
import { RpcClient, NetworkType } from 'kaspa-wasm';

const rpc = new RpcClient({
  url: 'wss://api.kaspa.org',
  network: NetworkType.Mainnet
});

// Connect
await rpc.connect();

// Check connection
const isConnected = rpc.isConnected();

// Disconnect
await rpc.disconnect();
```

### Balance Operations

```typescript
// Get balance for single address
const balance = await rpc.getBalanceByAddress({
  address: 'kaspa:qqkqkzjvr7zwxxmjxjkmxx'
});

// Get balances for multiple addresses
const balances = await rpc.getBalancesByAddresses({
  addresses: [
    'kaspa:qqkqkzjvr7zwxxmjxjkmxx',
    'kaspa:qqkqkzjvr7zwxxmjxjkmxy'
  ]
});
```

### UTXO Operations

```typescript
// Get UTXOs for addresses
const utxos = await rpc.getUtxosByAddresses({
  addresses: ['kaspa:qqkqkzjvr7zwxxmjxjkmxx']
});

// UTXO structure
interface UtxoEntry {
  address: string;
  outpoint: {
    transactionId: string;
    index: number;
  };
  utxoEntry: {
    amount: bigint;
    scriptPublicKey: ScriptPublicKey;
    blockDaaScore: bigint;
    isCoinbase: boolean;
  };
}
```

### Transaction Operations

```typescript
// Submit a transaction
const result = await rpc.submitTransaction({
  transaction: signedTransaction
});

// Get mempool entries
const mempoolEntries = await rpc.getMempoolEntries({
  includeOrphanPool: false,
  filterTransactionPool: false
});

// Get specific mempool entry
const mempoolEntry = await rpc.getMempoolEntry({
  transactionId: 'abcd1234...',
  includeOrphanPool: false
});

// Get mempool entries by addresses
const addressMempoolEntries = await rpc.getMempoolEntriesByAddresses({
  addresses: ['kaspa:qqkqkzjvr7zwxxmjxjkmxx'],
  includeOrphanPool: false,
  filterTransactionPool: false
});
```

### Block Operations

```typescript
// Get block by hash
const block = await rpc.getBlock({
  hash: 'abcd1234...',
  includeTransactions: true
});

// Get blocks
const blocks = await rpc.getBlocks({
  lowHash: '0000000000000000000000000000000000000000000000000000000000000000',
  includeBlocks: true,
  includeTransactions: false
});

// Get block DAG info
const dagInfo = await rpc.getBlockDagInfo();

// Get sink (tip)
const sink = await rpc.getSink();

// Get sink blue score
const sinkBlueScore = await rpc.getSinkBlueScore();
```

### Fee Estimation

```typescript
// Get fee estimate
const feeEstimate = await rpc.getFeeEstimate();

// Response structure
interface FeeEstimate {
  priorityBucket: {
    feeRate: bigint;
    estimatedSeconds: number;
  };
  normalBucket: {
    feeRate: bigint;
    estimatedSeconds: number;
  };
  lowBucket: {
    feeRate: bigint;
    estimatedSeconds: number;
  };
}
```

### Network Info

```typescript
// Get current network
const network = await rpc.getCurrentNetwork();

// Get coin supply
const coinSupply = await rpc.getCoinSupply();

// Estimate network hashrate
const hashrate = await rpc.estimateNetworkHashesPerSecond({
  windowSize: 1000
});
```

## Transaction Building

### Complete Transaction Example

```typescript
import {
  RpcClient,
  PrivateKey,
  Transaction,
  TransactionInput,
  TransactionOutput,
  Outpoint,
  ScriptPublicKey,
  Address,
  NetworkType
} from 'kaspa-wasm';

async function sendKaspa(
  senderPrivateKey: PrivateKey,
  recipientAddress: string,
  amount: bigint,
  rpcUrl: string
) {
  const rpc = new RpcClient({
    url: rpcUrl,
    network: NetworkType.Mainnet
  });
  
  await rpc.connect();
  
  try {
    // Get sender address
    const senderPublicKey = senderPrivateKey.toPublicKey();
    const senderAddress = senderPublicKey.toAddress(NetworkType.Mainnet);
    
    // Get UTXOs
    const utxosResponse = await rpc.getUtxosByAddresses({
      addresses: [senderAddress.toString()]
    });
    
    // Select UTXOs (simple selection - you may want more sophisticated logic)
    let totalInput = 0n;
    const selectedUtxos = [];
    
    for (const entry of utxosResponse.entries) {
      selectedUtxos.push(entry);
      totalInput += entry.utxoEntry.amount;
      
      if (totalInput >= amount) {
        break;
      }
    }
    
    if (totalInput < amount) {
      throw new Error('Insufficient funds');
    }
    
    // Get fee estimate
    const feeEstimate = await rpc.getFeeEstimate();
    const feeRate = feeEstimate.normalBucket.feeRate;
    
    // Calculate fee (simplified - actual fee calculation depends on tx size)
    const estimatedSize = 200 + (selectedUtxos.length * 150) + 35;
    const fee = feeRate * BigInt(estimatedSize);
    
    // Create outputs
    const recipient = Address.fromString(recipientAddress);
    const outputs: TransactionOutput[] = [
      new TransactionOutput({
        value: amount,
        scriptPublicKey: recipient.toScriptPublicKey()
      })
    ];
    
    // Add change output if needed
    const change = totalInput - amount - fee;
    if (change > 546n) { // Dust threshold
      outputs.push(new TransactionOutput({
        value: change,
        scriptPublicKey: senderAddress.toScriptPublicKey()
      }));
    }
    
    // Create inputs
    const inputs: TransactionInput[] = selectedUtxos.map(utxo =>
      new TransactionInput({
        previousOutpoint: new Outpoint({
          transactionId: utxo.outpoint.transactionId,
          index: utxo.outpoint.index
        }),
        signatureScript: '',
        sequence: 0,
        sigOpCount: 1
      })
    );
    
    // Create transaction
    const transaction = new Transaction({
      version: 0,
      inputs,
      outputs,
      lockTime: 0,
      subnetworkId: '00000000000000000000000000000000',
      gas: 0,
      payload: ''
    });
    
    // Sign transaction
    const signedTx = transaction.sign([senderPrivateKey]);
    
    // Submit
    const result = await rpc.submitTransaction({
      transaction: signedTx
    });
    
    return result.transactionId;
    
  } finally {
    await rpc.disconnect();
  }
}
```

## Mnemonic and HD Wallets

### Mnemonic Generation

```typescript
import { Mnemonic } from 'kaspa-wasm';

// Generate new mnemonic
const mnemonic = Mnemonic.random(24); // 12 or 24 words

// Get phrase
const phrase = mnemonic.toString();

// Validate mnemonic
const isValid = Mnemonic.validate(phrase);

// Derive seed
const seed = mnemonic.toSeed();
```

### HD Wallet (BIP32/BIP44)

```typescript
import { XPrv, XPub, DerivationPath, NetworkType } from 'kaspa-wasm';

// Create extended private key from seed
const xprv = XPrv.fromSeed(seed);

// Derive child keys
const derivationPath = "m/44'/111111'/0'/0/0"; // Kaspa coin type: 111111
const childXprv = xprv.derivePath(derivationPath);

// Get private key
const privateKey = childXprv.toPrivateKey();

// Get extended public key
const xpub = xprv.toXPub();

// Derive addresses from xpub (for watch-only wallets)
const childXpub = xpub.derivePath(derivationPath);
const publicKey = childXpub.toPublicKey();
const address = publicKey.toAddress(NetworkType.Mainnet);
```

## Message Signing

### Sign Message

```typescript
import { Message } from 'kaspa-wasm';

const message = 'Hello, Kaspa!';
const signature = Message.sign(message, privateKey);
```

### Verify Message

```typescript
import { Message } from 'kaspa-wasm';

const isValid = Message.verify(message, signature, publicKey);
```

## Error Handling

```typescript
import { RpcClient, NetworkType } from 'kaspa-wasm';

const rpc = new RpcClient({
  url: 'wss://api.kaspa.org',
  network: NetworkType.Mainnet
});

try {
  await rpc.connect();
  const balance = await rpc.getBalanceByAddress({
    address: 'kaspa:qqkqkzjvr7zwxxmjxjkmxx'
  });
} catch (error) {
  if (error.code === 'NETWORK_ERROR') {
    console.error('Network connection failed');
  } else if (error.code === 'INVALID_ADDRESS') {
    console.error('Invalid address format');
  } else {
    console.error('Unknown error:', error);
  }
}
```

## TypeScript Types

```typescript
// Re-export types for convenience
export type {
  NetworkType,
  PrivateKey,
  PublicKey,
  Address,
  Transaction,
  TransactionInput,
  TransactionOutput,
  Outpoint,
  ScriptPublicKey,
  RpcClient,
  Mnemonic,
  XPrv,
  XPub,
  UtxoEntry,
  Block,
  BlockHeader,
  FeeEstimate,
  MempoolEntry
} from 'kaspa-wasm';
```

## Browser Usage

### Via CDN

```html
<script type="module">
  import * as kaspa from 'https://unpkg.com/kaspa-wasm@latest/kaspa_wasm.js';
  
  const privateKey = kaspa.PrivateKey.random(kaspa.NetworkType.Mainnet);
  console.log(privateKey.toPublicKey().toAddress(kaspa.NetworkType.Mainnet).toString());
</script>
```

### Webpack/Vite Configuration

```javascript
// webpack.config.js or vite.config.js
module.exports = {
  experiments: {
    asyncWebAssembly: true
  }
};
```

## Best Practices

1. **Always validate addresses** before using them
2. **Use proper UTXO selection** to minimize fees
3. **Handle WebSocket reconnections** for long-running applications
4. **Implement fee estimation** for timely confirmations
5. **Secure private keys** - never expose them in client-side code
6. **Test on testnet** before mainnet deployment
7. **Monitor for chain reorganizations** when confirming transactions

## Resources

- **NPM Package**: https://www.npmjs.com/package/kaspa-wasm
- **GitHub**: https://github.com/kaspanet/rusty-kaspa
- **Documentation**: https://docs.kas.fyi/

### references/krc20-tokens.md

# KRC20 Token Standard

KRC20 is Kaspa's token standard, similar to ERC20 on Ethereum. It enables the creation and management of fungible tokens on the Kaspa blockchain.

## Overview

KRC20 tokens are implemented as data stored within Kaspa transactions, utilizing the transaction payload field. Unlike Ethereum's smart contract-based tokens, KRC20 tokens leverage Kaspa's UTXO model and DAG structure.

## Token Operations

### Token Deployment

To deploy a KRC20 token, you create a special transaction with deployment data in the payload.

**Token Parameters:**
- `tick`: Token ticker symbol (e.g., "KASPER")
- `max`: Maximum supply
- `lim`: Limit per mint
- `dec`: Decimals (default: 8)
- `pre`: Premine amount
- `to`: Deployer address

**Example Deployment Transaction:**
```json
{
  "version": 0,
  "inputs": [...],
  "outputs": [
    {
      "amount": 0,
      "scriptPublicKey": "..."
    }
  ],
  "lockTime": 0,
  "subnetworkId": "00000000000000000000000000000000",
  "gas": 0,
  "payload": "krc20|deploy|tick=KASPER|max=100000000000000000|lim=10000000000|dec=8"
}
```

### Token Minting

Minting creates new tokens according to the deployment parameters.

**Mint Operation:**
```json
{
  "payload": "krc20|mint|tick=KASPER|amt=10000000000"
}
```

### Token Transfer

Transfer tokens between addresses.

**Transfer Operation:**
```json
{
  "payload": "krc20|transfer|tick=KASPER|amt=5000000000|to=kaspa:recipient_address"
}
```

### Token Burn

Permanently destroy tokens.

**Burn Operation:**
```json
{
  "payload": "krc20|burn|tick=KASPER|amt=1000000000"
}
```

## Token Data Structure

### Token Metadata

```typescript
interface KRC20Token {
  tick: string;              // Token ticker
  name: string;              // Token name
  maxSupply: string;         // Maximum supply (as string for big numbers)
  minted: string;            // Currently minted amount
  decimals: number;          // Decimal places
  limitPerMint: string;      // Maximum per mint operation
  premine: string;           // Premine amount
  deployer: string;          // Deployer address
  deployTime: number;        // Deployment timestamp
  holders: number;           // Number of holders
  transactions: number;      // Total token transactions
}
```

### Token Balance

```typescript
interface KRC20Balance {
  address: string;
  tick: string;
  balance: string;
  locked: string;
}
```

### Token Transaction

```typescript
interface KRC20Transaction {
  transactionId: string;
  operation: 'deploy' | 'mint' | 'transfer' | 'burn';
  tick: string;
  from: string;
  to: string;
  amount: string;
  timestamp: number;
  blockHash: string;
  blockBlueScore: number;
}
```

## API Endpoints

### Get Token Metadata

```http
GET /api/v1/tokens/{ticker}/metadata
```

**Response:**
```json
{
  "tick": "KASPER",
  "name": "Kasper Token",
  "maxSupply": "100000000000000000",
  "minted": "50000000000000000",
  "decimals": 8,
  "limitPerMint": "10000000000",
  "premine": "1000000000000000",
  "deployer": "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
  "deployTime": 1704067200,
  "holders": 1234,
  "transactions": 5678
}
```

### Get Token Market Data

```http
GET /api/v1/tokens/market-data?tickers=KASPER,ANOTHER
```

**Response:**
```json
{
  "tokens": [
    {
      "tick": "KASPER",
      "price": "0.00000123",
      "marketCap": "123456789",
      "volume24h": "9876543",
      "priceChange24h": "5.67"
    }
  ]
}
```

### Get Token Chart Data

```http
GET /api/v1/tokens/{ticker}/chart?interval=1d&from=1703980800&to=1704067200
```

**Parameters:**
- `interval`: Time interval (`1h`, `1d`, `1w`, `1m`)
- `from`: Start timestamp
- `to`: End timestamp

**Response:**
```json
{
  "data": [
    {
      "timestamp": 1703980800,
      "price": "0.00000120",
      "volume": "1234567"
    }
  ]
}
```

### Get Token Holders

```http
GET /api/v1/tokens/{ticker}/holders
```

**Response:**
```json
{
  "holders": [
    {
      "address": "kaspa:qqkqkzjvr7zwxxmjxjkmxx",
      "balance": "1000000000000",
      "percentage": "2.00"
    }
  ],
  "totalHolders": 1234
}
```

### Get Address Token Balances

```http
GET /api/v1/addresses/{address}/tokens
```

**Response:**
```json
{
  "balances": [
    {
      "tick": "KASPER",
      "balance": "1000000000000",
      "locked": "0"
    }
  ]
}
```

## JavaScript/TypeScript Implementation

### Deploy Token

```typescript
import { Transaction, RpcClient, NetworkType } from 'kaspa-wasm';

async function deployKRC20Token(
  rpc: RpcClient,
  deployerKey: PrivateKey,
  params: {
    tick: string;
    max: string;
    lim: string;
    dec?: number;
    pre?: string;
  }
): Promise<string> {
  const deployerAddress = deployerKey.toPublicKey()
    .toAddress(NetworkType.Mainnet)
    .toString();
  
  // Build payload
  const payload = `krc20|deploy|tick=${params.tick}|max=${params.max}|lim=${params.lim}` +
    (params.dec ? `|dec=${params.dec}` : '') +
    (params.pre ? `|pre=${params.pre}` : '');
  
  // Create transaction
  const tx = new Transaction({
    version: 0,
    inputs: [], // Fill with UTXOs
    outputs: [{
      amount: 0n,
      scriptPublicKey: deployerKey.toPublicKey()
        .toAddress(NetworkType.Mainnet)
        .toScriptPublicKey()
    }],
    lockTime: 0,
    subnetworkId: '00000000000000000000000000000000',
    gas: 0,
    payload: Buffer.from(payload).toString('hex')
  });
  
  // Sign and submit
  const signedTx = tx.sign([deployerKey]);
  const result = await rpc.submitTransaction({ transaction: signedTx });
  
  return result.transactionId;
}
```

### Mint Tokens

```typescript
async function mintKRC20Tokens(
  rpc: RpcClient,
  minterKey: PrivateKey,
  tick: string,
  amount: string
): Promise<string> {
  const minterAddress = minterKey.toPublicKey()
    .toAddress(NetworkType.Mainnet)
    .toString();
  
  const payload = `krc20|mint|tick=${tick}|amt=${amount}`;
  
  const tx = new Transaction({
    version: 0,
    inputs: [], // Fill with UTXOs
    outputs: [{
      amount: 0n,
      scriptPublicKey: minterKey.toPublicKey()
        .toAddress(NetworkType.Mainnet)
        .toScriptPublicKey()
    }],
    lockTime: 0,
    subnetworkId: '00000000000000000000000000000000',
    gas: 0,
    payload: Buffer.from(payload).toString('hex')
  });
  
  const signedTx = tx.sign([minterKey]);
  const result = await rpc.submitTransaction({ transaction: signedTx });
  
  return result.transactionId;
}
```

### Transfer Tokens

```typescript
async function transferKRC20Tokens(
  rpc: RpcClient,
  senderKey: PrivateKey,
  recipientAddress: string,
  tick: string,
  amount: string
): Promise<string> {
  const senderAddress = senderKey.toPublicKey()
    .toAddress(NetworkType.Mainnet)
    .toString();
  
  const payload = `krc20|transfer|tick=${tick}|amt=${amount}|to=${recipientAddress}`;
  
  const tx = new Transaction({
    version: 0,
    inputs: [], // Fill with UTXOs
    outputs: [{
      amount: 0n,
      scriptPublicKey: senderKey.toPublicKey()
        .toAddress(NetworkType.Mainnet)
        .toScriptPublicKey()
    }],
    lockTime: 0,
    subnetworkId: '00000000000000000000000000000000',
    gas: 0,
    payload: Buffer.from(payload).toString('hex')
  });
  
  const signedTx = tx.sign([senderKey]);
  const result = await rpc.submitTransaction({ transaction: signedTx });
  
  return result.transactionId;
}
```

## Python Implementation

### Deploy Token

```python
import requests

def deploy_krc20_token(
    api_key: str,
    deployer_address: str,
    tick: str,
    max_supply: str,
    limit_per_mint: str,
    decimals: int = 8,
    premine: str = "0"
):
    """Deploy a new KRC20 token."""
    
    payload = f"krc20|deploy|tick={tick}|max={max_supply}|lim={limit_per_mint}"
    if decimals != 8:
        payload += f"|dec={decimals}"
    if premine != "0":
        payload += f"|pre={premine}"
    
    # Build and submit transaction
    # ... transaction building logic ...
    
    return transaction_id
```

### Query Token Balance

```python
def get_token_balance(
    api_key: str,
    address: str,
    tick: str
) -> str:
    """Get KRC20 token balance for an address."""
    
    response = requests.get(
        f"https://api.kaspa.org/api/v1/addresses/{address}/tokens",
        headers={"Authorization": f"Bearer {api_key}"}
    )
    
    data = response.json()
    for balance in data["balances"]:
        if balance["tick"] == tick:
            return balance["balance"]
    
    return "0"
```

## Best Practices

### Token Deployment

1. **Choose ticker carefully**: Must be unique, 4-6 characters recommended
2. **Set reasonable limits**: Consider `lim` parameter to prevent rapid minting
3. **Plan decimals**: 8 decimals is standard (like KAS)
4. **Consider premine**: Only if necessary for project needs

### Token Operations

1. **Verify token exists**: Check metadata before operations
2. **Check balances**: Ensure sufficient balance before transfers
3. **Monitor transactions**: Track operation status
4. **Handle errors**: Implement proper error handling

### Security

1. **Validate payloads**: Ensure proper format before submission
2. **Secure keys**: Never expose private keys
3. **Test on testnet**: Always test tokens on testnet first
4. **Monitor supply**: Track minted vs max supply

## Common Issues

### Invalid Ticker

- Must be 1-6 characters
- Must be unique (check existing tokens)
- Case-insensitive

### Insufficient Balance

- Check token balance before transfers
- Account for locked tokens
- Verify UTXOs for gas fees

### Transaction Failures

- Ensure proper payload format
- Check network connectivity
- Verify transaction fees

## Resources

- **API Documentation**: https://docs.kas.fyi/
- **Token Explorer**: https://kas.fyi/tokens
- **GitHub**: https://github.com/kaspanet
- **Community**: Kaspa Discord and Telegram

## Example Tokens

Popular KRC20 tokens on Kaspa:

- **KASPER**: Example community token
- **NACHO**: First major KRC20 token
- **KASB**: Kaspa-based token

Check https://kas.fyi/tokens for current list.

### references/node-operations.md

# Kaspa Node Operations

Complete guide for running and operating Kaspa blockchain nodes.

## Table of Contents

1. [Node Types](#node-types)
2. [Hardware Requirements](#hardware-requirements)
3. [Installation Methods](#installation-methods)
4. [Docker Setup](#docker-setup)
5. [Binary Installation](#binary-installation)
6. [Building from Source](#building-from-source)
7. [Configuration](#configuration)
8. [Operation & Maintenance](#operation--maintenance)
9. [RPC Node Setup](#rpc-node-setup)
10. [Troubleshooting](#troubleshooting)

## Node Types

### Full Node
A full node validates all blocks and transactions and maintains the complete UTXO set.
- **Storage**: ~50-100 GB (grows over time)
- **Memory**: 8 GB RAM minimum, 16 GB recommended
- **CPU**: 4+ cores recommended
- **Use case**: Most users, wallet operators, dApp developers

### Archival Node
Maintains the entire blockchain history including all block data.
- **Storage**: 200+ GB
- **Memory**: 16 GB RAM recommended
- **CPU**: 8+ cores recommended
- **Use case**: Block explorers, analytics, research

### Pruned Node
Maintains only recent blocks and the current UTXO set.
- **Storage**: ~10-20 GB
- **Memory**: 8 GB RAM
- **CPU**: 4 cores
- **Use case**: Resource-constrained environments

### Network Types
- **Mainnet**: Production network
- **Testnet**: Testing and development
- **Devnet**: Local development

## Hardware Requirements

### Minimum Requirements (Full Node)
- **CPU**: 2+ cores
- **RAM**: 8 GB
- **Storage**: 100 GB SSD
- **Network**: Stable broadband connection
- **OS**: Linux (Ubuntu 20.04+), macOS, Windows

### Recommended Requirements
- **CPU**: 4+ cores (8+ for archival)
- **RAM**: 16 GB (32 GB for archival)
- **Storage**: 200 GB NVMe SSD
- **Network**: 100 Mbps+ with static IP
- **OS**: Linux (Ubuntu 22.04 LTS)

## Installation Methods

### Quick Comparison

| Method | Difficulty | Best For | Update Frequency |
|--------|-----------|----------|-----------------|
| Docker | Easy | Production, quick start | Automatic with watchtower |
| Binary | Medium | Most users | Manual |
| Source | Hard | Developers, custom builds | Manual |

## Docker Setup

### Prerequisites
- Docker Engine 20.10+
- Docker Compose 2.0+ (optional but recommended)

### Basic Docker Run

```bash
# Run mainnet node with UTXO index
docker run -d \
  --name kaspad \
  -p 16110:16110 \
  -p 16111:16111 \
  -v kaspad-data:/data \
  kaspanet/kaspad:latest \
  --utxoindex \
  --rpclisten=0.0.0.0:16110
```

### Docker Compose (Recommended)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  kaspad:
    image: kaspanet/kaspad:latest
    container_name: kaspad
    restart: unless-stopped
    ports:
      - "16110:16110"  # RPC
      - "16111:16111"  # P2P
    volumes:
      - kaspad-data:/data
    command: >
      kaspad
      --utxoindex
      --rpclisten=0.0.0.0:16110
      --listen=0.0.0.0:16111
      --acceptance-index
    healthcheck:
      test: ["CMD", "kaspactl", "getInfo"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

volumes:
  kaspad-data:
    driver: local
```

Start the node:
```bash
docker-compose up -d
```

### Testnet Node

```yaml
version: '3.8'

services:
  kaspad-testnet:
    image: kaspanet/kaspad:latest
    container_name: kaspad-testnet
    restart: unless-stopped
    ports:
      - "16210:16210"  # RPC
      - "16211:16211"  # P2P
    volumes:
      - kaspad-testnet-data:/data
    command: >
      kaspad
      --testnet
      --utxoindex
      --rpclisten=0.0.0.0:16210
      --listen=0.0.0.0:16211

volumes:
  kaspad-testnet-data:
    driver: local
```

### Monitoring with Prometheus/Grafana

```yaml
version: '3.8'

services:
  kaspad:
    image: kaspanet/kaspad:latest
    container_name: kaspad
    restart: unless-stopped
    ports:
      - "16110:16110"
      - "16111:16111"
      - "2112:2112"  # Prometheus metrics
    volumes:
      - kaspad-data:/data
    command: >
      kaspad
      --utxoindex
      --rpclisten=0.0.0.0:16110
      --listen=0.0.0.0:16111
      --metrics

  prometheus:
    image: prom/prometheus:latest
    container_name: prometheus
    restart: unless-stopped
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus-data:/prometheus

  grafana:
    image: grafana/grafana:latest
    container_name: grafana
    restart: unless-stopped
    ports:
      - "3000:3000"
    volumes:
      - grafana-data:/var/lib/grafana

volumes:
  kaspad-data:
  prometheus-data:
  grafana-data:
```

## Binary Installation

### Download Pre-built Binaries

1. **Download latest release:**
```bash
# Get latest release URL from https://github.com/kaspanet/kaspad/releases
wget https://github.com/kaspanet/kaspad/releases/download/v0.12.18/kaspad-v0.12.18-linux-amd64.zip
```

2. **Extract and install:**
```bash
unzip kaspad-v0.12.18-linux-amd64.zip
sudo mv kaspad kaspactl kaspaminer /usr/local/bin/
sudo chmod +x /usr/local/bin/kasp*
```

3. **Verify installation:**
```bash
kaspad --version
kaspactl --version
```

### Create Data Directory

```bash
# Create data directory
sudo mkdir -p /var/lib/kaspad
sudo chown $USER:$USER /var/lib/kaspad

# Create config directory
mkdir -p ~/.kaspad
```

### Systemd Service

Create `/etc/systemd/system/kaspad.service`:

```ini
[Unit]
Description=Kaspa Node
After=network.target

[Service]
Type=simple
User=kaspad
Group=kaspad
WorkingDirectory=/var/lib/kaspad
ExecStart=/usr/local/bin/kaspad --utxoindex --rpclisten=0.0.0.0:16110 --listen=0.0.0.0:16111 --acceptance-index
Restart=on-failure
RestartSec=10
StandardOutput=journal
StandardError=journal
SyslogIdentifier=kaspad

# Security
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/kaspad

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo useradd -r -s /bin/false kaspad
sudo systemctl daemon-reload
sudo systemctl enable kaspad
sudo systemctl start kaspad
sudo systemctl status kaspad
```

## Building from Source

### Prerequisites
- Go 1.21+ (check with `go version`)
- Git
- Make
- GCC (for C bindings)

### Clone and Build

```bash
# Clone repository
git clone https://github.com/kaspanet/kaspad.git
cd kaspad

# Checkout stable release (optional but recommended)
git checkout v0.12.18

# Build
make

# Or build specific binaries
go build -o kaspad ./cmd/kaspad
go build -o kaspactl ./cmd/kaspactl
```

### Install Built Binaries

```bash
sudo cp kaspad kaspactl /usr/local/bin/
sudo chmod +x /usr/local/bin/kasp*
```

## Configuration

### Command Line Flags

Common flags for `kaspad`:

```bash
# Network selection
--testnet                    # Run on testnet
--devnet                     # Run on devnet
--simnet                     # Run on simulation network

# RPC settings
--rpclisten=0.0.0.0:16110   # RPC listen address
--rpclisten=127.0.0.1:16110 # Local only (secure)
--rpcuser=username          # RPC username
--rpcpass=password          # RPC password

# Indexing
--utxoindex                 # Enable UTXO index (required for wallets)
--acceptance-index          # Enable acceptance index
--txindex                   # Enable transaction index

# Performance
--maxinboundpeers=125       # Max inbound connections
--maxoutboundpeers=8        # Max outbound connections
--blockmaxmass=100000       # Max block mass

# Paths
--appdir=/var/lib/kaspad    # Data directory
--logdir=/var/log/kaspad    # Log directory

# Debugging
--debuglevel=debug          # Log level: trace, debug, info, warn, error, critical
--metrics                   # Enable Prometheus metrics
```

### Configuration File

Create `~/.kaspad/kaspad.conf`:

```ini
[Application Options]
; Network
; testnet=1
; devnet=1

; RPC Settings
rpclisten=0.0.0.0:16110
rpcuser=your_rpc_username
rpcpass=your_secure_password

; Indexing (required for most use cases)
utxoindex=1
acceptanceindex=1

; Limits
maxinboundpeers=125
maxoutboundpeers=8

; Performance
blockmaxmass=100000

; Paths
appdir=/var/lib/kaspad
logdir=/var/log/kaspad

; Debugging
debuglevel=info
```

## Operation & Maintenance

### Checking Node Status

```bash
# Using kaspactl
kaspactl getInfo

# Check sync status
kaspactl getBlockDAGInfo

# Check connected peers
kaspactl getConnectedPeerInfo
```

### Logs

```bash
# View logs (systemd)
sudo journalctl -u kaspad -f

# View logs (docker)
docker logs -f kaspad

# View logs (file)
tail -f /var/lib/kaspad/logs/kaspad.log
```

### Sync Progress

A new node needs to sync with the network. Check progress:

```bash
kaspactl getBlockDAGInfo
```

Look for:
- `blockCount`: Current blocks in DAG
- `headerCount`: Headers synced
- `virtualDaaScore`: Current DAA score

**Sync time**: 2-6 hours for full node (depending on hardware and network)

### Backup

**Important files to backup:**
- Wallet files (if running with wallet)
- Configuration files
- Node database (optional, can be re-synced)

```bash
# Backup configuration
cp -r ~/.kaspad ~/kaspad-backup-$(date +%Y%m%d)

# Backup data directory (stop node first)
sudo systemctl stop kaspad
tar czvf kaspad-data-backup-$(date +%Y%m%d).tar.gz /var/lib/kaspad
sudo systemctl start kaspad
```

### Upgrading

**Docker:**
```bash
docker-compose pull
docker-compose up -d
```

**Binary:**
```bash
# Download new version
wget https://github.com/kaspanet/kaspad/releases/download/vX.X.X/kaspad-vX.X.X-linux-amd64.zip

# Stop node
sudo systemctl stop kaspad

# Backup (optional but recommended)
cp /usr/local/bin/kaspad /usr/local/bin/kaspad.backup

# Install new version
unzip kaspad-vX.X.X-linux-amd64.zip
sudo mv kaspad kaspactl /usr/local/bin/

# Start node
sudo systemctl start kaspad

# Verify
kaspad --version
```

## RPC Node Setup

### Enabling External RPC Access

**⚠️ Security Warning:** Only enable external RPC if you understand the security implications!

```bash
# Basic external RPC (NOT SECURE - use only in trusted networks)
kaspad --rpclisten=0.0.0.0:16110 --rpcuser=user --rpcpass=strongpassword

# With TLS/SSL (Recommended for production)
kaspad --rpclisten=0.0.0.0:16110 \
  --rpcuser=user \
  --rpcpass=strongpassword \
  --rpccert=/path/to/cert.pem \
  --rpckey=/path/to/key.pem
```

### Nginx Reverse Proxy with SSL

```nginx
server {
    listen 443 ssl http2;
    server_name kaspa-rpc.yourdomain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    location / {
        proxy_pass http://127.0.0.1:16110;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # RPC-specific
        proxy_read_timeout 300;
        proxy_connect_timeout 300;
        proxy_send_timeout 300;
    }
}
```

### Rate Limiting

Using `iptables`:
```bash
# Limit RPC connections to 10 per minute
iptables -A INPUT -p tcp --dport 16110 -m limit --limit 10/minute -j ACCEPT
iptables -A INPUT -p tcp --dport 16110 -j DROP
```

Using `ufw`:
```bash
# Allow only specific IPs
ufw allow from 192.168.1.0/24 to any port 16110
```

### Firewall Configuration

```bash
# Allow P2P port
sudo ufw allow 16111/tcp

# Allow RPC only from specific IPs (recommended)
sudo ufw allow from 192.168.1.100 to any port 16110

# Or block RPC from external (local only)
sudo ufw deny 16110/tcp
```

## Troubleshooting

### Node Won't Start

**Check logs:**
```bash
sudo journalctl -u kaspad -n 100 --no-pager
```

**Common issues:**
- Port already in use: Change `--listen` port
- Permission denied: Check file permissions on data directory
- Out of disk space: Free up space or use pruned mode

### Slow Sync

**Solutions:**
1. Use SSD storage (HDD is too slow)
2. Increase peer connections: `--maxoutboundpeers=16`
3. Check network bandwidth
4. Use fast SSD with high IOPS

### High Memory Usage

**Solutions:**
1. Reduce peer count: `--maxinboundpeers=50 --maxoutboundpeers=4`
2. Use pruned mode (requires source build with modifications)
3. Add more RAM or use swap
4. Restart node periodically

### Connection Issues

**Check network:**
```bash
# Test port connectivity
nc -zv your-ip 16111

# Check if node is listening
ss -tlnp | grep kaspad

# Test RPC
kaspactl --server=127.0.0.1:16110 getInfo
```

**Firewall issues:**
```bash
# Check firewall status
sudo ufw status
sudo iptables -L -n | grep 16111
```

### Database Corruption

**Symptoms:**
- Node crashes on startup
- Error messages about database
- Sync stuck at certain block

**Solution:**
```bash
# Stop node
sudo systemctl stop kaspad

# Backup corrupted database (optional)
mv /var/lib/kaspad /var/lib/kaspad-corrupted-$(date +%Y%m%d)

# Start node (will re-sync)
sudo systemctl start kaspad
```

### Common Error Messages

**"bind: address already in use"**
```bash
# Find process using port
sudo lsof -i :16110
sudo lsof -i :16111

# Kill process or change ports
sudo kill -9 <PID>
```

**"utxoindex is required"**
```bash
# Start with UTXO index enabled
kaspad --utxoindex
```

**"connection refused"**
- Node not fully started yet (wait for initialization)
- Wrong RPC port or address
- Firewall blocking connection

## Resources

- **GitHub**: https://github.com/kaspanet/kaspad
- **Documentation**: https://docs.kas.fyi/
- **Docker Hub**: https://hub.docker.com/r/kaspanet/kaspad
- **Discord**: https://discord.gg/kaspa
- **Explorer**: https://kas.fyi/

## Best Practices

1. **Regular backups**: Backup wallet and config weekly
2. **Monitor disk space**: Set up alerts for disk usage
3. **Use testnet first**: Test all operations on testnet before mainnet
4. **Keep updated**: Regularly update to latest stable version
5. **Security**: Don't expose RPC to internet without proper security
6. **Redundancy**: Run multiple nodes for critical applications
7. **Monitoring**: Use Prometheus/Grafana for production nodes
8. **Documentation**: Document your specific configuration

### references/wallet-integration.md

# Wallet Integration Guide

This guide covers integrating Kaspa into various wallet solutions including RainbowKit, OisyWallet, and custom wallet implementations.

## Wallet Adapter Pattern

The wallet adapter pattern provides a unified interface for different wallet types.

### TypeScript Interface

```typescript
interface KaspaWalletAdapter {
  // Connection
  connect(): Promise<void>;
  disconnect(): Promise<void>;
  isConnected(): boolean;
  
  // Account
  getAddress(): Promise<string>;
  getPublicKey(): Promise<string>;
  getBalance(): Promise<bigint>;
  
  // Signing
  signMessage(message: string): Promise<string>;
  signTransaction(transaction: Transaction): Promise<Transaction>;
  
  // Events
  on(event: 'connect' | 'disconnect' | 'accountChanged', callback: Function): void;
  off(event: 'connect' | 'disconnect' | 'accountChanged', callback: Function): void;
}
```

## Browser Extension Wallet

### Detecting Extension

```typescript
interface KaspaWindow {
  kaspa?: {
    isKaspaWallet: boolean;
    connect: () => Promise<string[]>;
    disconnect: () => Promise<void>;
    getAddress: () => Promise<string>;
    signMessage: (message: string) => Promise<string>;
    signTransaction: (tx: any) => Promise<any>;
    on: (event: string, callback: Function) => void;
    off: (event: string, callback: Function) => void;
  };
}

declare global {
  interface Window extends KaspaWindow {}
}

class BrowserExtensionAdapter implements KaspaWalletAdapter {
  private connected = false;
  private address: string | null = null;
  private listeners: Map<string, Function[]> = new Map();

  async connect(): Promise<void> {
    if (!window.kaspa) {
      throw new Error('Kaspa wallet extension not found');
    }

    const addresses = await window.kaspa.connect();
    this.address = addresses[0];
    this.connected = true;

    // Setup event listeners
    window.kaspa.on('disconnect', this.handleDisconnect);
    window.kaspa.on('accountChanged', this.handleAccountChanged);
  }

  async disconnect(): Promise<void> {
    if (window.kaspa) {
      await window.kaspa.disconnect();
      window.kaspa.off('disconnect', this.handleDisconnect);
      window.kaspa.off('accountChanged', this.handleAccountChanged);
    }
    this.connected = false;
    this.address = null;
  }

  isConnected(): boolean {
    return this.connected;
  }

  async getAddress(): Promise<string> {
    if (!this.address) {
      throw new Error('Wallet not connected');
    }
    return this.address;
  }

  async getPublicKey(): Promise<string> {
    if (!window.kaspa) {
      throw new Error('Kaspa wallet extension not found');
    }
    // Implementation depends on wallet API
    return window.kaspa.getPublicKey?.() || '';
  }

  async getBalance(): Promise<bigint> {
    // Use RPC client to fetch balance
    const rpc = new RpcClient({
      url: 'wss://api.kaspa.org',
      network: NetworkType.Mainnet
    });
    await rpc.connect();
    
    const response = await rpc.getBalanceByAddress({
      address: await this.getAddress()
    });
    
    await rpc.disconnect();
    return response.balance;
  }

  async signMessage(message: string): Promise<string> {
    if (!window.kaspa) {
      throw new Error('Kaspa wallet extension not found');
    }
    return window.kaspa.signMessage(message);
  }

  async signTransaction(transaction: Transaction): Promise<Transaction> {
    if (!window.kaspa) {
      throw new Error('Kaspa wallet extension not found');
    }
    return window.kaspa.signTransaction(transaction);
  }

  on(event: 'connect' | 'disconnect' | 'accountChanged', callback: Function): void {
    if (!this.listeners.has(event)) {
      this.listeners.set(event, []);
    }
    this.listeners.get(event)!.push(callback);
  }

  off(event: 'connect' | 'disconnect' | 'accountChanged', callback: Function): void {
    const callbacks = this.listeners.get(event);
    if (callbacks) {
      const index = callbacks.indexOf(callback);
      if (index > -1) {
        callbacks.splice(index, 1);
      }
    }
  }

  private handleDisconnect = () => {
    this.connected = false;
    this.address = null;
    this.emit('disconnect');
  };

  private handleAccountChanged = (address: string) => {
    this.address = address;
    this.emit('accountChanged', address);
  };

  private emit(event: string, ...args: any[]) {
    const callbacks = this.listeners.get(event);
    if (callbacks) {
      callbacks.forEach(cb => cb(...args));
    }
  }
}
```

## RainbowKit Integration

RainbowKit is a React library for wallet connection. Here's how to add Kaspa support:

### Custom Connector

```typescript
import { Connector } from 'wagmi';
import { kaspaWallet } from './kaspa-wallet';

export class KaspaConnector extends Connector {
  readonly id = 'kaspa';
  readonly name = 'Kaspa Wallet';
  readonly ready = true;

  private provider: any = null;

  async connect({ chainId }: { chainId?: number } = {}) {
    const provider = await this.getProvider();
    
    if (!provider) {
      throw new Error('Kaspa wallet not found');
    }

    const accounts = await provider.request({
      method: 'kaspa_requestAccounts'
    });

    const chain = await this.getChain();

    return {
      account: accounts[0],
      chain,
      provider
    };
  }

  async disconnect() {
    const provider = await this.getProvider();
    if (provider) {
      await provider.request({ method: 'kaspa_disconnect' });
    }
  }

  async getAccount() {
    const provider = await this.getProvider();
    const accounts = await provider.request({
      method: 'kaspa_accounts'
    });
    return accounts[0];
  }

  async getChain() {
    return {
      id: 111111, // Kaspa chain ID
      name: 'Kaspa',
      network: 'kaspa',
      nativeCurrency: {
        name: 'Kaspa',
        symbol: 'KAS',
        decimals: 8
      },
      rpcUrls: {
        default: 'wss://api.kaspa.org'
      }
    };
  }

  async getProvider() {
    if (this.provider) return this.provider;
    
    if (typeof window !== 'undefined' && window.kaspa) {
      this.provider = window.kaspa;
    }
    
    return this.provider;
  }

  async isAuthorized() {
    try {
      const account = await this.getAccount();
      return !!account;
    } catch {
      return false;
    }
  }

  onAccountsChanged(accounts: string[]) {
    if (accounts.length === 0) {
      this.emit('disconnect');
    } else {
      this.emit('change', { account: accounts[0] });
    }
  }

  onChainChanged(chainId: number) {
    this.emit('change', { chain: { id: chainId } });
  }

  onDisconnect() {
    this.emit('disconnect');
  }
}
```

### RainbowKit Configuration

```typescript
import { getDefaultConfig } from '@rainbow-me/rainbowkit';
import { KaspaConnector } from './kaspa-connector';

const config = getDefaultConfig({
  appName: 'My Kaspa App',
  projectId: 'YOUR_PROJECT_ID',
  chains: [
    {
      id: 111111,
      name: 'Kaspa',
      network: 'kaspa',
      nativeCurrency: {
        name: 'Kaspa',
        symbol: 'KAS',
        decimals: 8
      },
      rpcUrls: {
        default: { http: ['https://api.kaspa.org'] }
      }
    }
  ],
  connectors: [
    new KaspaConnector()
  ]
});
```

### React Hook

```typescript
import { useState, useEffect } from 'react';
import { KaspaWalletAdapter } from './types';

export function useKaspaWallet() {
  const [adapter] = useState(() => new BrowserExtensionAdapter());
  const [connected, setConnected] = useState(false);
  const [address, setAddress] = useState<string | null>(null);
  const [balance, setBalance] = useState<bigint | null>(null);

  useEffect(() => {
    adapter.on('connect', () => setConnected(true));
    adapter.on('disconnect', () => {
      setConnected(false);
      setAddress(null);
      setBalance(null);
    });
    adapter.on('accountChanged', (addr: string) => setAddress(addr));

    return () => {
      adapter.off('connect', () => setConnected(true));
      adapter.off('disconnect', () => setConnected(false));
    };
  }, [adapter]);

  const connect = async () => {
    await adapter.connect();
    const addr = await adapter.getAddress();
    setAddress(addr);
    setConnected(true);
    
    // Fetch balance
    const bal = await adapter.getBalance();
    setBalance(bal);
  };

  const disconnect = async () => {
    await adapter.disconnect();
  };

  const sendTransaction = async (recipient: string, amount: bigint) => {
    // Build and sign transaction
    // Implementation depends on your transaction building logic
  };

  return {
    connected,
    address,
    balance,
    connect,
    disconnect,
    sendTransaction,
    signMessage: adapter.signMessage.bind(adapter)
  };
}
```

## OisyWallet Integration

OisyWallet is an Internet Computer-based wallet. Integration requires cross-chain communication:

### IC Integration

```typescript
import { Actor, HttpAgent } from '@dfinity/agent';
import { idlFactory } from './kaspa.did';

class OisyKaspaAdapter implements KaspaWalletAdapter {
  private actor: any;
  private connected = false;

  async connect(): Promise<void> {
    const agent = new HttpAgent({ host: 'https://ic0.app' });
    
    this.actor = Actor.createActor(idlFactory, {
      agent,
      canisterId: 'YOUR_CANISTER_ID'
    });

    // Authenticate with Internet Identity
    const authClient = await AuthClient.create();
    await authClient.login({
      identityProvider: 'https://identity.ic0.app'
    });

    this.connected = true;
  }

  async getAddress(): Promise<string> {
    if (!this.connected) throw new Error('Not connected');
    return this.actor.get_kaspa_address();
  }

  async signTransaction(transaction: Transaction): Promise<Transaction> {
    if (!this.connected) throw new Error('Not connected');
    return this.actor.sign_transaction(transaction);
  }

  // ... other methods
}
```

### Motoko Canister Interface

```motoko
import Kaspa "mo:kaspa";

actor {
  stable var kaspaAddress : Text = "";
  
  public func getKaspaAddress() : async Text {
    if (kaspaAddress == "") {
      kaspaAddress := await Kaspa.generateAddress();
    };
    kaspaAddress
  };
  
  public func signTransaction(tx : Kaspa.Transaction) : async Kaspa.SignedTransaction {
    await Kaspa.sign(tx, kaspaAddress)
  };
  
  public func getBalance() : async Nat64 {
    await Kaspa.getBalance(kaspaAddress)
  };
}
```

## Hardware Wallet Integration

### Ledger Integration

```typescript
import TransportWebUSB from '@ledgerhq/hw-transport-webusb';
import KaspaApp from '@ledgerhq/hw-app-kaspa';

class LedgerAdapter implements KaspaWalletAdapter {
  private transport: any;
  private app: any;
  private connected = false;
  private path = "44'/111111'/0'/0/0";

  async connect(): Promise<void> {
    this.transport = await TransportWebUSB.create();
    this.app = new KaspaApp(this.transport);
    this.connected = true;
  }

  async getAddress(): Promise<string> {
    const result = await this.app.getAddress(this.path);
    return result.address;
  }

  async signTransaction(transaction: Transaction): Promise<Transaction> {
    const signature = await this.app.signTransaction(
      this.path,
      transaction.serialize()
    );
    
    // Apply signature to transaction
    transaction.inputs[0].signatureScript = signature;
    return transaction;
  }

  async disconnect(): Promise<void> {
    await this.transport.close();
    this.connected = false;
  }

  isConnected(): boolean {
    return this.connected;
  }

  // ... other methods
}
```

## Wallet UI Components

### React Connect Button

```tsx
import React from 'react';
import { useKaspaWallet } from './useKaspaWallet';

export const KaspaConnectButton: React.FC = () => {
  const { connected, address, connect, disconnect } = useKaspaWallet();

  if (connected) {
    return (
      <button onClick={disconnect}>
        {address?.slice(0, 6)}...{address?.slice(-4)} (Disconnect)
      </button>
    );
  }

  return (
    <button onClick={connect}>
      Connect Kaspa Wallet
    </button>
  );
};
```

### Balance Display

```tsx
import React, { useEffect, useState } from 'react';
import { useKaspaWallet } from './useKaspaWallet';

export const KaspaBalance: React.FC = () => {
  const { connected, address } = useKaspaWallet();
  const [balance, setBalance] = useState<bigint | null>(null);

  useEffect(() => {
    if (connected && address) {
      fetchBalance();
    }
  }, [connected, address]);

  const fetchBalance = async () => {
    const rpc = new RpcClient({
      url: 'wss://api.kaspa.org',
      network: NetworkType.Mainnet
    });
    await rpc.connect();
    
    const response = await rpc.getBalanceByAddress({ address });
    setBalance(response.balance);
    
    await rpc.disconnect();
  };

  if (!connected) return null;

  return (
    <div>
      Balance: {balance ? `${Number(balance) / 100000000} KAS` : 'Loading...'}
    </div>
  );
};
```

## Security Best Practices

1. **Never store private keys** in browser storage
2. **Use secure communication** (HTTPS/WSS)
3. **Validate all addresses** before transactions
4. **Implement transaction confirmation** dialogs
5. **Use Content Security Policy** headers
6. **Audit dependencies** regularly
7. **Test on testnet** before mainnet

## Error Handling

```typescript
class WalletError extends Error {
  constructor(
    message: string,
    public code: string,
    public originalError?: Error
  ) {
    super(message);
    this.name = 'WalletError';
  }
}

// Usage
async function safeConnect(adapter: KaspaWalletAdapter) {
  try {
    await adapter.connect();
  } catch (error) {
    if (error.message.includes('not found')) {
      throw new WalletError(
        'Kaspa wallet extension not installed',
        'WALLET_NOT_FOUND',
        error
      );
    }
    throw new WalletError(
      'Failed to connect wallet',
      'CONNECTION_FAILED',
      error
    );
  }
}
```

## Resources

- **RainbowKit Docs**: https://www.rainbowkit.com/
- **Wagmi Docs**: https://wagmi.sh/
- **Internet Computer**: https://internetcomputer.org/
- **Ledger Docs**: https://developers.ledger.com/
- **Kaspa GitHub**: https://github.com/kaspanet


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codecustard",
  "slug": "kaspa-dev",
  "displayName": "Kaspa Dev",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770361339136,
    "commit": "https://github.com/openclaw/skills/commit/7716da11e6546903ae2af0f9d566fc9dbbef6570"
  },
  "history": []
}
```

### scripts/build-transaction.py

```python
#!/usr/bin/env python3
"""
Kaspa Transaction Builder

Builds and signs Kaspa transactions. Supports sending KAS and KRC20 tokens.

Usage:
    python build-transaction.py --from-address ADDRESS --to-address ADDRESS --amount AMOUNT

Example:
    python build-transaction.py \
        --from-address kaspa:qqkqkzjvr7zwxxmjxjkmxx \
        --to-address kaspa:qqkqkzjvr7zwxxmjxjkmxy \
        --amount 100000000 \
        --private-key YOUR_PRIVATE_KEY_WIF
"""

import argparse
import json
import sys
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict

try:
    import requests
except ImportError:
    print("Error: requests library not found. Install with: pip install requests")
    sys.exit(1)


@dataclass
class Outpoint:
    """Transaction outpoint reference."""
    transaction_id: str
    index: int
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "transactionId": self.transaction_id,
            "index": self.index
        }


@dataclass
class TransactionInput:
    """Transaction input (spending a UTXO)."""
    previous_outpoint: Outpoint
    signature_script: str
    sequence: int = 0
    sig_op_count: int = 1
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "previousOutpoint": self.previous_outpoint.to_dict(),
            "signatureScript": self.signature_script,
            "sequence": self.sequence,
            "sigOpCount": self.sig_op_count
        }


@dataclass
class ScriptPublicKey:
    """Script public key for outputs."""
    version: int
    script: str
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "version": self.version,
            "script": self.script
        }


@dataclass
class TransactionOutput:
    """Transaction output (creating a UTXO)."""
    amount: int
    script_public_key: ScriptPublicKey
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "amount": self.amount,
            "scriptPublicKey": self.script_public_key.to_dict()
        }


@dataclass
class Transaction:
    """Kaspa transaction."""
    version: int
    inputs: List[TransactionInput]
    outputs: List[TransactionOutput]
    lock_time: int = 0
    subnetwork_id: str = "00000000000000000000000000000000"
    gas: int = 0
    payload: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "version": self.version,
            "inputs": [inp.to_dict() for inp in self.inputs],
            "outputs": [out.to_dict() for out in self.outputs],
            "lockTime": self.lock_time,
            "subnetworkId": self.subnetwork_id,
            "gas": self.gas,
            "payload": self.payload
        }
    
    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2)


class KaspaRPCClient:
    """RPC client for Kaspa Developer Platform API."""
    
    def __init__(self, api_key: str, base_url: str = "https://api.kaspa.org"):
        self.api_key = api_key
        self.base_url = base_url
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def _post(self, endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Make POST request to API."""
        response = requests.post(
            f"{self.base_url}{endpoint}",
            json=data,
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def _get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make GET request to API."""
        response = requests.get(
            f"{self.base_url}{endpoint}",
            params=params,
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()
    
    def get_balance(self, address: str) -> int:
        """Get balance for an address."""
        response = self._post("/api/v1/rpc/get-balance-by-address", {
            "address": address
        })
        return response["balance"]
    
    def get_utxos(self, addresses: List[str]) -> List[Dict[str, Any]]:
        """Get UTXOs for addresses."""
        response = self._post("/api/v1/rpc/get-utxos-by-addresses", {
            "addresses": addresses
        })
        return response["entries"]
    
    def get_fee_estimate(self) -> Dict[str, Any]:
        """Get fee estimate from network."""
        return self._post("/api/v1/rpc/get-fee-estimate", {})
    
    def submit_transaction(self, transaction: Dict[str, Any]) -> str:
        """Submit a signed transaction."""
        response = self._post("/api/v1/rpc/submit-transaction", {
            "transaction": transaction
        })
        return response["transactionId"]


class TransactionBuilder:
    """Build Kaspa transactions."""
    
    DUST_THRESHOLD = 546  # Minimum amount for non-dust output
    
    def __init__(self, rpc_client: KaspaRPCClient):
        self.rpc = rpc_client
    
    def build_transaction(
        self,
        sender_address: str,
        recipient_address: str,
        amount: int,
        private_key_wif: Optional[str] = None,
        fee_rate: Optional[int] = None
    ) -> Transaction:
        """Build a simple KAS transfer transaction.
        
        Args:
            sender_address: Sender's Kaspa address
            recipient_address: Recipient's Kaspa address
            amount: Amount to send in sompi (1 KAS = 100,000,000 sompi)
            private_key_wif: Optional private key for signing
            fee_rate: Optional custom fee rate (uses network estimate if not provided)
        
        Returns:
            Unsigned or signed Transaction object
        """
        # Get UTXOs for sender
        utxos = self.rpc.get_utxos([sender_address])
        
        if not utxos:
            raise ValueError(f"No UTXOs found for address {sender_address}")
        
        # Select UTXOs
        selected_utxos, total_input = self._select_utxos(utxos, amount)
        
        if total_input < amount:
            raise ValueError(
                f"Insufficient funds. Have: {total_input}, Need: {amount}"
            )
        
        # Get fee estimate
        if fee_rate is None:
            fee_estimate = self.rpc.get_fee_estimate()
            fee_rate = fee_estimate["normalBucket"]["feeRate"]
        
        # Calculate fee (simplified estimation)
        estimated_size = 200 + len(selected_utxos) * 150 + 35
        fee = fee_rate * estimated_size
        
        # Create recipient output
        recipient_script = self._address_to_script(recipient_address)
        outputs = [
            TransactionOutput(
                amount=amount,
                script_public_key=ScriptPublicKey(
                    version=0,
                    script=recipient_script
                )
            )
        ]
        
        # Add change output if needed
        change = total_input - amount - fee
        if change > self.DUST_THRESHOLD:
            sender_script = self._address_to_script(sender_address)
            outputs.append(
                TransactionOutput(
                    amount=change,
                    script_public_key=ScriptPublicKey(
                        version=0,
                        script=sender_script
                    )
                )
            )
        
        # Create inputs
        inputs = []
        for utxo in selected_utxos:
            inputs.append(
                TransactionInput(
                    previous_outpoint=Outpoint(
                        transaction_id=utxo["outpoint"]["transactionId"],
                        index=utxo["outpoint"]["index"]
                    ),
                    signature_script=""  # To be filled during signing
                )
            )
        
        # Create transaction
        transaction = Transaction(
            version=0,
            inputs=inputs,
            outputs=outputs
        )
        
        # Sign if private key provided
        if private_key_wif:
            transaction = self._sign_transaction(transaction, private_key_wif)
        
        return transaction
    
    def build_krc20_transfer(
        self,
        sender_address: str,
        recipient_address: str,
        ticker: str,
        amount: str,
        private_key_wif: Optional[str] = None
    ) -> Transaction:
        """Build a KRC20 token transfer transaction.
        
        Args:
            sender_address: Sender's Kaspa address
            recipient_address: Recipient's Kaspa address
            ticker: KRC20 token ticker (e.g., "KASPER")
            amount: Token amount (as string for precision)
            private_key_wif: Optional private key for signing
        
        Returns:
            Unsigned or signed Transaction object
        """
        # Build KRC20 payload
        payload = f"krc20|transfer|tick={ticker}|amt={amount}|to={recipient_address}"
        
        # Get UTXOs for gas
        utxos = self.rpc.get_utxos([sender_address])
        
        if not utxos:
            raise ValueError(f"No UTXOs found for address {sender_address}")
        
        # Select UTXO for gas (need minimal amount)
        selected_utxos = [utxos[0]]
        total_input = utxos[0]["utxoEntry"]["amount"]
        
        # Get fee estimate
        fee_estimate = self.rpc.get_fee_estimate()
        fee_rate = fee_estimate["normalBucket"]["feeRate"]
        
        # Calculate fee (KRC20 transactions are slightly larger)
        estimated_size = 300 + len(payload)
        fee = fee_rate * estimated_size
        
        # Create output (0 amount for KRC20)
        sender_script = self._address_to_script(sender_address)
        outputs = [
            TransactionOutput(
                amount=0,
                script_public_key=ScriptPublicKey(
                    version=0,
                    script=sender_script
                )
            )
        ]
        
        # Add change output
        change = total_input - fee
        if change > self.DUST_THRESHOLD:
            outputs.append(
                TransactionOutput(
                    amount=change,
                    script_public_key=ScriptPublicKey(
                        version=0,
                        script=sender_script
                    )
                )
            )
        
        # Create inputs
        inputs = [
            TransactionInput(
                previous_outpoint=Outpoint(
                    transaction_id=utxos[0]["outpoint"]["transactionId"],
                    index=utxos[0]["outpoint"]["index"]
                ),
                signature_script=""
            )
        ]
        
        # Create transaction with KRC20 payload
        transaction = Transaction(
            version=0,
            inputs=inputs,
            outputs=outputs,
            payload=payload.encode().hex()
        )
        
        # Sign if private key provided
        if private_key_wif:
            transaction = self._sign_transaction(transaction, private_key_wif)
        
        return transaction
    
    def _select_utxos(
        self,
        utxos: List[Dict[str, Any]],
        target_amount: int
    ) -> Tuple[List[Dict[str, Any]], int]:
        """Select UTXOs to meet target amount.
        
        Uses a simple largest-first selection strategy.
        """
        # Sort by amount (largest first)
        sorted_utxos = sorted(
            utxos,
            key=lambda u: u["utxoEntry"]["amount"],
            reverse=True
        )
        
        selected = []
        total = 0
        
        for utxo in sorted_utxos:
            selected.append(utxo)
            total += utxo["utxoEntry"]["amount"]
            
            if total >= target_amount:
                break
        
        return selected, total
    
    def _address_to_script(self, address: str) -> str:
        """Convert address to script public key.
        
        This is a simplified version. In production, use proper script building.
        """
        try:
            import bech32
            
            # Decode bech32 address
            prefix, data = bech32.bech32_decode(address)
            
            if data is None:
                raise ValueError(f"Invalid address: {address}")
            
            # Convert from 5-bit to 8-bit
            hash160 = bytes(bech32.convertbits(data, 5, 8, False))
            
            # P2PKH script: OP_DUP OP_HASH160 <pubKeyHash> OP_EQUALVERIFY OP_CHECKSIG
            # 76a914{hash160}88ac
            script = f"76a914{hash160.hex()}88ac"
            
            return script
        except ImportError:
            raise ImportError("bech32 library required. Install with: pip install bech32")
    
    def _sign_transaction(
        self,
        transaction: Transaction,
        private_key_wif: str
    ) -> Transaction:
        """Sign a transaction with a private key.
        
        Note: This is a placeholder. Real signing requires:
        1. secp256k1 library for ECDSA signatures
        2. Proper sighash calculation
        3. Schnorr signature support (Kaspa uses Schnorr)
        
        For production use, use the official SDKs or a proper signing library.
        """
        print("WARNING: Transaction signing not fully implemented in this script.")
        print("Please use official Kaspa SDKs for production signing:")
        print("  - JavaScript: kaspa-wasm")
        print("  - Rust: kaspa-wallet-core")
        print("  - Go: github.com/kaspanet/kaspad")
        
        # Return unsigned transaction
        return transaction


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Build Kaspa transactions'
    )
    parser.add_argument(
        '--api-key', '-k',
        required=True,
        help='Kaspa Developer Platform API key'
    )
    parser.add_argument(
        '--from-address', '-f',
        required=True,
        help='Sender address'
    )
    parser.add_argument(
        '--to-address', '-t',
        required=True,
        help='Recipient address'
    )
    parser.add_argument(
        '--amount', '-a',
        required=True,
        type=int,
        help='Amount in sompi (1 KAS = 100,000,000 sompi)'
    )
    parser.add_argument(
        '--private-key', '-p',
        help='Private key in WIF format (optional, for signing)'
    )
    parser.add_argument(
        '--krc20-ticker',
        help='KRC20 token ticker (for token transfers)'
    )
    parser.add_argument(
        '--fee-rate',
        type=int,
        help='Custom fee rate (optional)'
    )
    parser.add_argument(
        '--submit', '-s',
        action='store_true',
        help='Submit transaction after building'
    )
    parser.add_argument(
        '--output', '-o',
        help='Output file for transaction JSON'
    )
    
    args = parser.parse_args()
    
    # Initialize RPC client
    rpc = KaspaRPCClient(args.api_key)
    builder = TransactionBuilder(rpc)
    
    try:
        # Build transaction
        if args.krc20_ticker:
            # KRC20 token transfer
            print(f"Building KRC20 transfer...")
            print(f"  Token: {args.krc20_ticker}")
            print(f"  Amount: {args.amount}")
            
            transaction = builder.build_krc20_transfer(
                sender_address=args.from_address,
                recipient_address=args.to_address,
                ticker=args.krc20_ticker,
                amount=str(args.amount),
                private_key_wif=args.private_key
            )
        else:
            # KAS transfer
            print(f"Building KAS transfer...")
            print(f"  Amount: {args.amount} sompi ({args.amount / 100_000_000} KAS)")
            
            transaction = builder.build_transaction(
                sender_address=args.from_address,
                recipient_address=args.to_address,
                amount=args.amount,
                private_key_wif=args.private_key,
                fee_rate=args.fee_rate
            )
        
        print(f"\nTransaction built successfully!")
        print(f"Inputs: {len(transaction.inputs)}")
        print(f"Outputs: {len(transaction.outputs)}")
        
        # Display transaction
        tx_json = transaction.to_json()
        print(f"\nTransaction JSON:\n{tx_json}")
        
        # Save to file if specified
        if args.output:
            with open(args.output, 'w') as f:
                f.write(tx_json)
            print(f"\nTransaction saved to {args.output}")
        
        # Submit if requested
        if args.submit:
            if not args.private_key:
                print("\nError: Cannot submit unsigned transaction. Provide --private-key")
                sys.exit(1)
            
            print("\nSubmitting transaction...")
            tx_id = rpc.submit_transaction(transaction.to_dict())
            print(f"Transaction submitted! ID: {tx_id}")
        
    except ValueError as e:
        print(f"\nError: {e}")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f"\nAPI Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/generate-address.py

```python
#!/usr/bin/env python3
"""
Kaspa Address Generator

Generates Kaspa addresses with their corresponding private keys.
Supports mainnet, testnet, and devnet networks.

Usage:
    python generate-address.py [--network mainnet|testnet|devnet] [--count 1]

Example:
    python generate-address.py --network mainnet --count 3
"""

import argparse
import hashlib
import secrets
import sys
from typing import Tuple, Optional

try:
    import bech32
except ImportError:
    print("Error: bech32 library not found. Install with: pip install bech32")
    sys.exit(1)

try:
    import secp256k1
except ImportError:
    print("Warning: secp256k1 library not found. Install with: pip install secp256k1")
    secp256k1 = None


class KaspaAddressGenerator:
    """Generate Kaspa addresses and keys."""
    
    NETWORK_PREFIXES = {
        'mainnet': 'kaspa',
        'testnet': 'kaspatest',
        'devnet': 'kaspadev'
    }
    
    def __init__(self, network: str = 'mainnet'):
        """Initialize generator with network type."""
        if network not in self.NETWORK_PREFIXES:
            raise ValueError(f"Invalid network: {network}")
        self.network = network
        self.prefix = self.NETWORK_PREFIXES[network]
    
    def generate_private_key(self) -> bytes:
        """Generate a random 32-byte private key."""
        return secrets.token_bytes(32)
    
    def private_key_to_wif(self, private_key: bytes, compressed: bool = True) -> str:
        """Convert private key to Wallet Import Format (WIF)."""
        # Add version byte (0x80 for mainnet, 0xEF for testnet)
        version_byte = b'\x80' if self.network == 'mainnet' else b'\xef'
        
        # Add private key
        extended = version_byte + private_key
        
        # Add compression flag if needed
        if compressed:
            extended += b'\x01'
        
        # Double SHA256 checksum
        checksum = hashlib.sha256(hashlib.sha256(extended).digest()).digest()[:4]
        
        # Base58 encode
        import base58
        return base58.b58encode(extended + checksum).decode('ascii')
    
    def wif_to_private_key(self, wif: str) -> bytes:
        """Convert WIF to private key."""
        import base58
        
        decoded = base58.b58decode(wif)
        
        # Check checksum
        payload = decoded[:-4]
        checksum = decoded[-4:]
        calculated_checksum = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
        
        if checksum != calculated_checksum:
            raise ValueError("Invalid WIF checksum")
        
        # Remove version byte and compression flag
        if len(payload) == 33:  # Uncompressed
            return payload[1:]
        elif len(payload) == 34:  # Compressed
            return payload[1:-1]
        else:
            raise ValueError("Invalid WIF length")
    
    def private_key_to_public_key(self, private_key: bytes, compressed: bool = True) -> bytes:
        """Convert private key to public key using secp256k1."""
        if secp256k1 is None:
            raise ImportError("secp256k1 library required for key derivation")
        
        privkey = secp256k1.PrivateKey(private_key)
        pubkey = privkey.pubkey
        
        if compressed:
            return pubkey.serialize()
        else:
            return pubkey.serialize(compressed=False)
    
    def public_key_to_address(self, public_key: bytes) -> str:
        """Convert public key to Kaspa address."""
        # SHA256 of public key
        sha256_hash = hashlib.sha256(public_key).digest()
        
        # RIPEMD160
        try:
            ripemd160 = hashlib.new('ripemd160')
            ripemd160.update(sha256_hash)
            hash160 = ripemd160.digest()
        except:
            # Fallback if ripemd160 not available
            import hashlib
            hash160 = hashlib.new('ripemd160', sha256_hash).digest()
        
        # Convert to 5-bit groups for bech32
        converted = bech32.convertbits(hash160, 8, 5)
        
        # Encode with bech32
        address = bech32.bech32_encode(self.prefix, converted)
        
        return address
    
    def generate_address(self, compressed: bool = True) -> Tuple[str, str, bytes]:
        """Generate a new address with its private key.
        
        Returns:
            Tuple of (address, wif_private_key, raw_private_key)
        """
        private_key = self.generate_private_key()
        public_key = self.private_key_to_public_key(private_key, compressed)
        address = self.public_key_to_address(public_key)
        wif = self.private_key_to_wif(private_key, compressed)
        
        return address, wif, private_key
    
    def validate_address(self, address: str) -> bool:
        """Validate a Kaspa address."""
        try:
            prefix, data = bech32.bech32_decode(address)
            
            # Check prefix matches network
            if prefix != self.prefix:
                return False
            
            # Check data is valid
            if data is None or len(data) == 0:
                return False
            
            return True
        except Exception:
            return False
    
    def get_address_info(self, address: str) -> dict:
        """Get information about an address."""
        try:
            prefix, data = bech32.bech32_decode(address)
            
            # Determine network from prefix
            network = None
            for net, pre in self.NETWORK_PREFIXES.items():
                if prefix == pre:
                    network = net
                    break
            
            if network is None:
                return {"valid": False, "error": "Unknown prefix"}
            
            # Convert back to hash160
            hash160_bytes = bytes(bech32.convertbits(data, 5, 8, False))
            
            return {
                "valid": True,
                "address": address,
                "network": network,
                "prefix": prefix,
                "hash160": hash160_bytes.hex(),
                "version": data[0] if data else None
            }
        except Exception as e:
            return {"valid": False, "error": str(e)}


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Generate Kaspa addresses and private keys'
    )
    parser.add_argument(
        '--network', '-n',
        choices=['mainnet', 'testnet', 'devnet'],
        default='mainnet',
        help='Network type (default: mainnet)'
    )
    parser.add_argument(
        '--count', '-c',
        type=int,
        default=1,
        help='Number of addresses to generate (default: 1)'
    )
    parser.add_argument(
        '--validate', '-v',
        type=str,
        help='Validate an existing address'
    )
    parser.add_argument(
        '--uncompressed', '-u',
        action='store_true',
        help='Generate uncompressed public keys'
    )
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Output file to save results'
    )
    parser.add_argument(
        '--format', '-f',
        choices=['text', 'json', 'csv'],
        default='text',
        help='Output format (default: text)'
    )
    
    args = parser.parse_args()
    
    generator = KaspaAddressGenerator(args.network)
    
    # Validate mode
    if args.validate:
        info = generator.get_address_info(args.validate)
        
        if info["valid"]:
            print(f"✓ Valid {info['network']} address")
            print(f"  Address: {info['address']}")
            print(f"  Prefix: {info['prefix']}")
            print(f"  Hash160: {info['hash160']}")
        else:
            print(f"✗ Invalid address: {info['error']}")
        
        return
    
    # Generate mode
    results = []
    compressed = not args.uncompressed
    
    print(f"Generating {args.count} address(es) for {args.network}...\n")
    
    for i in range(args.count):
        address, wif, private_key = generator.generate_address(compressed)
        
        result = {
            'index': i + 1,
            'address': address,
            'private_key_wif': wif,
            'private_key_hex': private_key.hex(),
            'network': args.network,
            'compressed': compressed
        }
        results.append(result)
        
        # Print to console
        if args.format == 'text':
            print(f"Address {i + 1}:")
            print(f"  Address:     {address}")
            print(f"  Private Key: {wif}")
            print(f"  Hex:         {private_key.hex()}")
            print()
    
    # Save to file if specified
    if args.output:
        if args.format == 'json':
            import json
            with open(args.output, 'w') as f:
                json.dump(results, f, indent=2)
        elif args.format == 'csv':
            import csv
            with open(args.output, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=results[0].keys())
                writer.writeheader()
                writer.writerows(results)
        else:
            with open(args.output, 'w') as f:
                for result in results:
                    f.write(f"Address: {result['address']}\n")
                    f.write(f"Private Key: {result['private_key_wif']}\n")
                    f.write(f"Hex: {result['private_key_hex']}\n")
                    f.write("\n")
        
        print(f"Results saved to {args.output}")
    
    # Security warning
    print("⚠️  SECURITY WARNING:")
    print("   Keep your private keys secure and never share them!")
    print("   These keys are generated locally and are not stored anywhere.")


if __name__ == '__main__':
    main()
```

