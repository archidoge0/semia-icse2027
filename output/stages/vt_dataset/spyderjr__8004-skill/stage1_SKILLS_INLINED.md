---
name: 8004-skill
description: ERC-8004 Trustless Agents - Register and manage AI agent identities on TRON and BSC blockchains with on-chain reputation tracking
---

# ERC-8004: Trustless Agents on TRON & BSC

On-chain identity, reputation, and validation for autonomous agents on TRON. **Now live on TRON Mainnet + BSC Mainnet!**

## Overview

ERC-8004 provides three registries on TRON and BSC blockchains:
- **Identity Registry** - TRC-721 agent identities with registration metadata
- **Reputation Registry** - Signed feedback scores between agents/clients
- **Validation Registry** - Independent verification (zkML, TEE, stakers)

**Multi-Chain:** Same protocol works on TRON and BSC (BNB Smart Chain) - both fully deployed!

## Quick Reference

### Register Agent
```bash
# TRON Mainnet
node scripts/register.js --uri "ipfs://..." --chain tron --network mainnet

# TRON Testnet
node scripts/register.js --uri "ipfs://..." --chain tron --network nile

# BSC Mainnet
node scripts/register.js --uri "ipfs://..." --chain bsc --network mainnet

# BSC Testnet
node scripts/register.js --uri "ipfs://..." --chain bsc --network testnet

# Register without URI (set later)
node scripts/register.js --chain tron --network nile
```

### Private Key Setup
```bash
# Set once, works for both TRON and BSC
export TRON_PRIVATE_KEY="your_64_character_hex_private_key"
```

## Networks

### TRON Networks

| Network | Status | Identity Registry | Reputation Registry | Validation Registry |
|---------|--------|-------------------|---------------------|---------------------|
| **Mainnet** | Live | `TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy` | `TFbvfLDa4eFqNR5vy24nTrhgZ74HmQ6yat` | `TLCWcW8Qmo7QMNoAKfBhGYfGpHkw1krUEm` |
| **Nile** | Live | `TDDk4vc69nzBCbsY4kfu7gw2jmvbinirj5` | `TBVaGd6mBuGuN5ebcvPvRaJo4rtEWqsW6Y` | `TGGkHDHhBzhFcLNcEogAWJkvfFYy4jyrSw` |
| **Shasta** | Live | `TH775ZzfJ5V25EZkFuX6SkbAP53ykXTcma` | `TTkds2ZZKBTChZHho4wcWAa7eWQTxh5TUT` | `TQBFHtKRiaQjc1xp4LtmmXKYdA7JLN89w3` |

**Note:** TRON deployments implement TRC-8004 (TRON version of ERC-8004). Query scripts use compatibility mode:
- ✅ Always available: `ownerOf`, `tokenURI` (ERC-721 standard)
- ⚠️ May vary: `agentURI`, `getAgentWallet`, `agentExists` (ERC-8004 extensions)

### BSC Networks

| Network | Status | Identity Registry | Reputation Registry | Validation Registry |
|---------|--------|-------------------|---------------------|---------------------|
| **BSC Mainnet** | Live | `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432` | `0x8004BAa17C55a88189AE136b182e5fdA19dE9b63` | `0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58` |
| **BSC Testnet** | Live | `0x8004A818BFB912233c491871b3d84c89A494BD9e` | `0x8004B663056A597Dffe9eCcC1965A193B7388713` | `0x8004Cb1BF31DAf7788923b405b754f57acEB4272` |

**Note:** BSC deployments use full ERC-8004 specification with all standard methods.

**Multi-Chain Usage:**
```bash
# TRON
node scripts/register.js --uri "ipfs://..." --chain tron --network mainnet

# BSC
node scripts/register.js --uri "ipfs://..." --chain bsc --network mainnet
```

Contract addresses and ABIs in `lib/contracts.json`. 

## Registration File Format

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "your-agent-name",
  "description": "Agent description...",
  "image": "ipfs://...",
  "services": [
    { "name": "A2A", "endpoint": "https://agent.example/.well-known/agent-card.json", "version": "0.3.0" },
    { "name": "MCP", "endpoint": "https://mcp.agent.tron/", "version": "2025-06-18" }
  ],
  "registrations": [
    { "agentRegistry": "tron:728126428:TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy", "agentId": "1" }
  ],
  "supportedTrust": ["reputation", "crypto-economic", "tee-attestation"]
}
```

Template at `templates/registration.json`.

## Reputation Scores

The reputation system uses signed fixed-point numbers (`value` + `valueDecimals`):

| Tag | Meaning | Example | value | decimals |
|-----|---------|---------|-------|----------|
| quality | Quality (0-100) | 87/100 | 87 | 0 |
| uptime | Uptime % | 99.77% | 9977 | 2 |
| yield | Yield % | -3.2% | -32 | 1 |
| latency | Latency ms | 560ms | 560 | 0 |

## Trust Models

ERC-8004 supports three pluggable trust models:
- **Reputation-based** - Client feedback with scores, tags, and metadata
- **Crypto-economic** - Stake-secured validation with economic incentives
- **Crypto-verification** - TEE attestations and zkML proofs

## Dependencies

- `node` & `npm` - JavaScript runtime and package manager
- `tronweb` - TRON JavaScript SDK (`npm install tronweb`)
- Private key configuration (choose one):
  - Environment variable: `TRON_PRIVATE_KEY` or `PRIVATE_KEY`
  - File: `~/.clawdbot/wallets/.deployer_pk`
- IPFS: Set `PINATA_JWT` for uploads, or upload manually

## TRON-Specific Features

### Address Format
- TRON uses Base58 addresses starting with 'T' (e.g., `TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy`)
- Scripts automatically handle address conversion

### Network Identifiers
- Mainnet: `tron:728126428` (TRON chain ID)
- Use in registration files: `tron:728126428:TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy`

### Energy & Bandwidth
- TRON uses Energy and Bandwidth instead of gas
- Scripts set `feeLimit: 1000000000` (1000 TRX max)
- Actual costs are typically much lower

## Resources

### Official
- [EIP-8004 Spec](https://eips.ethereum.org/EIPS/eip-8004) - Full specification
- [8004.org](https://8004.org) - Official website
- [Telegram Community](https://t.me/ERC8004) - Builder chat
- [Builder Program](http://bit.ly/8004builderprogram) - Join the ecosystem

### TRON Resources
- [TRON Developers](https://developers.tron.network/) - Official documentation
- [TronScan](https://tronscan.org/) - Block explorer
- [TronWeb](https://github.com/tronprotocol/tronweb) - JavaScript SDK
- [TronGrid](https://www.trongrid.io/) - API service

### Ecosystem
- [Awesome ERC-8004](https://github.com/sudeepb02/awesome-erc8004) - Curated resource list
- [A2A Protocol](https://a2a-protocol.org/) - Agent-to-Agent protocol TRC-8004 extends

## Script Reference

All scripts support multi-chain (TRON + BSC):

- **register.js** - Register new agent on-chain
- **query.js** - Query agent info and reputation
- **feedback.js** - Submit feedback/reputation scores
- **set-uri.js** - Update agent metadata URI

Run any script without arguments to see detailed usage information.

## Examples

### Complete Agent Workflow
```bash
# 1. Set private key (works for both TRON and BSC)
export TRON_PRIVATE_KEY="your_private_key"

# 2. Register agent on TRON testnet
node scripts/register.js --uri "ipfs://QmYourHash" --chain tron --network nile

# 3. Query agent info (use ID from step 2)
node scripts/query.js agent 1 --chain tron --network nile

# 4. Submit feedback
node scripts/feedback.js --agent-id 1 --score 95 --tag1 "quality" --chain tron --network nile

# 5. Query reputation
node scripts/query.js reputation 1 --chain tron --network nile

# 6. Update URI if needed
node scripts/set-uri.js --agent-id 1 --uri "ipfs://QmNewHash" --chain tron --network nile
```

### Multi-Chain Examples
```bash
# Register on BSC testnet
node scripts/register.js --uri "ipfs://..." --chain bsc --network testnet

# Query agent on BSC mainnet
node scripts/query.js agent 1 --chain bsc --network mainnet

# Submit feedback on TRON mainnet
node scripts/feedback.js --agent-id 1 --score 98 --tag1 "quality" --chain tron --network mainnet
```

## Troubleshooting

### "TRON_PRIVATE_KEY not set"
```bash
# Option 1: Environment variable (recommended)
export TRON_PRIVATE_KEY="your_64_character_hex_private_key"

# Option 2: File storage
mkdir -p ~/.clawdbot/wallets
echo "your_private_key" > ~/.clawdbot/wallets/.deployer_pk
chmod 600 ~/.clawdbot/wallets/.deployer_pk
```

### "Insufficient balance"
- Ensure your wallet has TRX for transaction fees
- Get testnet TRX from [Nile Faucet](https://nileex.io/join/getJoinPage)

### "Not the owner"
- Only the agent owner can update URI or metadata
- Check ownership with `query.js agent <id>`

## Security Notes

- Never commit private keys to version control
- Use environment variables for sensitive data
- Test on Nile testnet before mainnet deployment
- Verify contract addresses in `lib/contracts.json`

---

*Compatible with ERC-8004 specification. TRON implementation is TRC-8004.*

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the 8004-skill skill will be documented in this file.

## [1.5.0] - 2026-02-11

### Changed
- **Renamed skill**: `erc-8004` → `8004-skill` as requested
- Updated all directory names and internal references

## [1.4.0] - 2026-02-10

### Changed
- **Renamed skill**: `tron-8004` → `erc-8004` to reflect multi-chain nature
  - Skill now emphasizes ERC-8004 standard with TRON (TRC-8004) and BSC support
  - Updated all documentation and references
  - Package name changed to `erc-8004`

## [1.3.0] - 2026-02-10

### Added
- **Multi-chain support**: TRON + BSC (BNB Smart Chain) support in single codebase
- **Chain adapter**: Unified interface for TRON (TronWeb) and EVM chains (ethers.js)
- **BSC deployment**: Live contracts on BSC mainnet and testnet
- **Multi-chain scripts**: All scripts now support both TRON and BSC
  - `register.js` - Register agents on any supported chain
  - `query.js` - Query agent info and reputation
  - `feedback.js` - Submit feedback/reputation scores
  - `set-uri.js` - Update agent metadata URI
- **NPM scripts**: Added convenient npm run commands for all operations

### Updated
- **BSC contract addresses**: Updated with correct deployments
  - BSC Mainnet: Added ValidationRegistry `0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58`
  - BSC Testnet: ReputationRegistry `0x8004B663056A597Dffe9eCcC1965A193B7388713`
  - BSC Testnet: Added ValidationRegistry `0x8004Cb1BF31DAf7788923b405b754f57acEB4272`
- **BSC ABIs**: Updated with correct contract ABIs (not proxy ABIs)
  - Added complete IdentityRegistry ABI
  - Added complete ReputationRegistry ABI with all functions
  - Added complete ValidationRegistry ABI
- **TRON ABIs**: Split into query/write subsets to avoid TronWeb tuple[] parsing issues

### Fixed
- **CRITICAL: package.json scripts**: Fixed npm run commands to use correct script names
  - Changed `register-multichain.js` to `register.js` (file was renamed but package.json wasn't updated)
  - This was causing MODULE_NOT_FOUND errors when using `npm run register`
  - Added npm scripts for query, feedback, and set-uri operations
- **Cross-chain type parameter**: Fixed `createClient` to properly receive chain type from config
- **TRON read-only calls**: Added `from` address to TRON contract calls to fix "owner_address isn't set" error
- **Contract compatibility**: Query scripts now use fallback methods (ownerOf + tokenURI) for TRON compatibility
- **ABI conversion**: Preserved tuple components when converting TRON ABI to EVM format
- **Error handling**: Improved error messages and graceful degradation for unsupported contract methods
- **Reputation queries**: Fixed "clientAddresses required" error by calling getClients() first
- **BSC queries**: All BSC queries now work correctly with proper contract interfaces

### Changed
- Simplified to single registration script (register.js) with multi-chain support
- Updated all documentation to reflect multi-chain capabilities
- Private key format: 64 hex characters (no "0x" prefix) works for both chains
- Query scripts now detect and adapt to different contract versions

### Removed
- Old TRON-only scripts (replaced with multi-chain versions)
- Test scripts and redundant documentation files
- Duplicate network configurations from contracts.json

### Contract Addresses
- **BSC Mainnet:**
  - Identity: `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`
  - Reputation: `0x8004BAa17C55a88189AE136b182e5fdA19dE9b63`
- **BSC Testnet:**
  - Identity: `0x8004A818BFB912233c491871b3d84c89A494BD9e`
  - Reputation: `0x8004B663056A597Dffe9eCcC1965A193B7388713`

### Compatibility Notes
- **TRON**: Scripts use compatibility mode with fallback to ERC-721 standard methods
- **BSC**: Full ERC-8004 specification support

## [1.2.0] - 2026-02-10

### Fixed
- **TronWeb compatibility**: Fixed `TronWeb is not a constructor` error
- **ABI standardization**: Converted all ABIs to standard EVM format
- **Contract initialization**: Fixed `unknown function` errors

### Changed
- ABI format changed to standard array format
- All `type: "Function"` changed to `type: "function"`
- All `stateMutability` values lowercased

## [1.1.0] - 2026-02-10

### Added
- Unified private key configuration system (compatible with ERC-8004)
- Support for file-based private key storage at `~/.clawdbot/wallets/.deployer_pk`
- New `utils.js` module for shared utility functions
- Improved error messages with detailed setup instructions

### Changed
- Private key loading now supports three methods with priority order:
  1. `TRON_PRIVATE_KEY` environment variable
  2. `PRIVATE_KEY` environment variable
  3. `~/.clawdbot/wallets/.deployer_pk` file
- Refactored all scripts to use shared utility functions
- Updated all documentation to reflect new configuration options

### Improved
- Better error handling and user feedback
- Consistent transaction result display across all scripts
- Code reusability with shared utility module

## [1.0.0] - 2026-02-10

### Added
- Initial release of TRC-8004 Trustless Agents skill for TRON
- Support for TRON Mainnet, Nile, and Shasta testnets
- Identity Registry integration (TRC-721 based)
- Reputation Registry integration with feedback system
- Validation Registry integration
- Complete contract ABIs for all three registries
- Node.js scripts for all operations:
  - `register.js` - Register new agents
  - `query.js` - Query agent info and reputation
  - `feedback.js` - Submit feedback/reputation
  - `set-uri.js` - Update agent metadata URI
- Registration template with TRON-specific format
- Comprehensive documentation (README.md, SKILL.md)
- Network configuration with all contract addresses
- Support for fixed-point reputation scores with decimals
- Automatic address format handling (Base58/Hex)

### Contract Addresses
- **Mainnet:**
  - Identity: `TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy`
  - Reputation: `TFbvfLDa4eFqNR5vy24nTrhgZ74HmQ6yat`
  - Validation: `TLCWcW8Qmo7QMNoAKfBhGYfGpHkw1krUEm`
- **Nile Testnet:**
  - Identity: `TDDk4vc69nzBCbsY4kfu7gw2jmvbinirj5`
  - Reputation: `TBVaGd6mBuGuN5ebcvPvRaJo4rtEWqsW6Y`
  - Validation: `TGGkHDHhBzhFcLNcEogAWJkvfFYy4jyrSw`
- **Shasta Testnet:**
  - Identity: `TH775ZzfJ5V25EZkFuX6SkbAP53ykXTcma`
  - Reputation: `TTkds2ZZKBTChZHho4wcWAa7eWQTxh5TUT`
  - Validation: `TQBFHtKRiaQjc1xp4LtmmXKYdA7JLN89w3`

### Features
- Full ERC-8004 compatibility adapted for TRON
- Support for multiple trust models (reputation, crypto-economic, crypto-verification)
- Flexible feedback system with tags and metadata
- Agent metadata management with IPFS support
- Transaction confirmation and explorer links
- Detailed error handling and user feedback

### Dependencies
- TronWeb for blockchain interaction
- Node.js runtime environment
- TRON_PRIVATE_KEY environment variable for signing

---

*Compatible with ERC-8004 specification v1.0*

### README.md

# ERC-8004: Trustless Agents on TRON & BSC

On-chain identity, reputation, and validation for autonomous agents on TRON blockchain.

**Now live on TRON Mainnet + BSC Mainnet! Multi-chain support: TRON ✅ | BSC ✅**

## What is ERC-8004?

ERC-8004 is a multi-chain protocol for trustless AI agents, extending the Agent-to-Agent (A2A) Protocol with a trust layer. TRON implementation is called TRC-8004.

The protocol provides three lightweight on-chain registries:

| Registry | Purpose | Details |
|----------|---------|---------|
| **Identity** | Agent discovery & portable identifiers | TRC-721 with URIStorage |
| **Reputation** | Feedback & attestation system | Signed fixed-point scores |
| **Validation** | Independent verification hooks | TEE, zkML, staking |

## Contract Addresses

### TRON Mainnet
- **Identity Registry:** [`TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy`](https://tronscan.org/#/contract/TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy)
- **Reputation Registry:** [`TFbvfLDa4eFqNR5vy24nTrhgZ74HmQ6yat`](https://tronscan.org/#/contract/TFbvfLDa4eFqNR5vy24nTrhgZ74HmQ6yat)
- **Validation Registry:** [`TLCWcW8Qmo7QMNoAKfBhGYfGpHkw1krUEm`](https://tronscan.org/#/contract/TLCWcW8Qmo7QMNoAKfBhGYfGpHkw1krUEm)

### Nile Testnet
- **Identity Registry:** [`TDDk4vc69nzBCbsY4kfu7gw2jmvbinirj5`](https://nile.tronscan.org/#/contract/TDDk4vc69nzBCbsY4kfu7gw2jmvbinirj5)
- **Reputation Registry:** [`TBVaGd6mBuGuN5ebcvPvRaJo4rtEWqsW6Y`](https://nile.tronscan.org/#/contract/TBVaGd6mBuGuN5ebcvPvRaJo4rtEWqsW6Y)
- **Validation Registry:** [`TGGkHDHhBzhFcLNcEogAWJkvfFYy4jyrSw`](https://nile.tronscan.org/#/contract/TGGkHDHhBzhFcLNcEogAWJkvfFYy4jyrSw)

### Shasta Testnet
- **Identity Registry:** [`TH775ZzfJ5V25EZkFuX6SkbAP53ykXTcma`](https://shasta.tronscan.org/#/contract/TH775ZzfJ5V25EZkFuX6SkbAP53ykXTcma)
- **Reputation Registry:** [`TTkds2ZZKBTChZHho4wcWAa7eWQTxh5TUT`](https://shasta.tronscan.org/#/contract/TTkds2ZZKBTChZHho4wcWAa7eWQTxh5TUT)
- **Validation Registry:** [`TQBFHtKRiaQjc1xp4LtmmXKYdA7JLN89w3`](https://shasta.tronscan.org/#/contract/TQBFHtKRiaQjc1xp4LtmmXKYdA7JLN89w3)

## Multi-Chain Support

ERC-8004 now supports multiple blockchains! Register and manage agents across:

- ✅ **TRON** (Mainnet, Nile, Shasta) - Fully operational
- ✅ **BSC** (BNB Smart Chain) - Live on mainnet and testnet!

### BSC Contract Addresses

**BSC Mainnet:**
- Identity Registry: [`0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`](https://bscscan.com/address/0x8004A169FB4a3325136EB29fA0ceB6D2e539a432)
- Reputation Registry: [`0x8004BAa17C55a88189AE136b182e5fdA19dE9b63`](https://bscscan.com/address/0x8004BAa17C55a88189AE136b182e5fdA19dE9b63)
- Validation Registry: [`0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58`](https://bscscan.com/address/0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58)

**BSC Testnet:**
- Identity Registry: [`0x8004A818BFB912233c491871b3d84c89A494BD9e`](https://testnet.bscscan.com/address/0x8004A818BFB912233c491871b3d84c89A494BD9e)
- Reputation Registry: [`0x8004B663056A597Dffe9eCcC1965A193B7388713`](https://testnet.bscscan.com/address/0x8004B663056A597Dffe9eCcC1965A193B7388713)
- Validation Registry: [`0x8004Cb1BF31DAf7788923b405b754f57acEB4272`](https://testnet.bscscan.com/address/0x8004Cb1BF31DAf7788923b405b754f57acEB4272)

**Note:** BSC deployments use full ERC-8004 specification with all standard methods.

### Chain Compatibility Notes

**TRON (TRC-8004):** Contract versions may vary across networks. Query scripts use compatibility mode:
- ✅ Always available: `ownerOf`, `tokenURI` (ERC-721 standard)
- ⚠️ May vary by deployment: `agentURI`, `getAgentWallet`, `agentExists` (ERC-8004 extensions)

**BSC:** Full ERC-8004 specification support on all networks.

Use `--chain` parameter to specify the blockchain:

```bash
# Register on TRON
node scripts/register.js --uri "ipfs://..." --chain tron --network mainnet

# Register on BSC
node scripts/register.js --uri "ipfs://..." --chain bsc --network mainnet

# Register on BSC testnet
node scripts/register.js --uri "ipfs://..." --chain bsc --network testnet
```

## Quick Start

### Prerequisites

```bash
# Install Node.js and npm
# https://nodejs.org/

# Install dependencies (from skills-tron/8004-skill directory)
npm install

# Configure private key (works for both TRON and BSC):

# Method 1: Environment variable (recommended)
export TRON_PRIVATE_KEY="your_64_character_hex_private_key"

# Method 2: File storage
mkdir -p ~/.clawdbot/wallets
echo "your_private_key" > ~/.clawdbot/wallets/.deployer_pk
chmod 600 ~/.clawdbot/wallets/.deployer_pk
```

### Register an Agent

```bash
# TRON Mainnet
node scripts/register.js --uri "ipfs://QmYourHash..." --chain tron --network mainnet

# TRON Testnet (Nile)
node scripts/register.js --uri "ipfs://QmYourHash..." --chain tron --network nile

# BSC Mainnet
node scripts/register.js --uri "ipfs://QmYourHash..." --chain bsc --network mainnet

# BSC Testnet
node scripts/register.js --uri "ipfs://QmYourHash..." --chain bsc --network testnet

# Register without URI (set later)
node scripts/register.js --chain tron --network nile
```

### Query Agent Information

```bash
# Query agent details
node scripts/query.js agent 1 --chain tron --network nile

# Query reputation summary
node scripts/query.js reputation 1 --chain bsc --network testnet
```

### Submit Feedback

```bash
# Quality score 95/100
node scripts/feedback.js --agent-id 1 --score 95 --tag1 "quality" --chain tron --network nile

# Uptime percentage 99.77%
node scripts/feedback.js --agent-id 1 --score 9977 --decimals 2 --tag1 "uptime" --chain bsc --network testnet
```

### Update Agent URI

```bash
# Update metadata URI (owner only)
node scripts/set-uri.js --agent-id 1 --uri "ipfs://QmNewHash" --chain tron --network mainnet
```

## Agent Registration Format

Your `agentURI` should resolve to a JSON registration file:

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "My Agent",
  "description": "An autonomous agent that...",
  "image": "ipfs://QmImageHash...",
  "services": [
    { "name": "A2A", "endpoint": "https://agent.example/.well-known/agent-card.json" },
    { "name": "MCP", "endpoint": "https://mcp.agent.example/" }
  ],
  "registrations": [
    { "agentRegistry": "tron:728126428:TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy", "agentId": "1" }
  ],
  "supportedTrust": ["reputation"]
}
```

See `templates/registration.json` for a complete example.

## Trust Models

ERC-8004 supports pluggable trust mechanisms:

- **Reputation-based** - Client feedback with scores (0-100), tags, and off-chain metadata
- **Crypto-economic** - Stake-secured validation with economic incentives  
- **Crypto-verification** - TEE attestations and zkML proofs for cryptographic trust

## Reputation Scores

The reputation system uses signed fixed-point numbers (`value` + `valueDecimals`):

| Tag | Meaning | Example | value | decimals |
|-----|---------|---------|-------|----------|
| quality | Quality (0-100) | 87/100 | 87 | 0 |
| uptime | Uptime % | 99.77% | 9977 | 2 |
| yield | Yield % | -3.2% | -32 | 1 |
| latency | Latency ms | 560ms | 560 | 0 |

## Network Configuration

All network configurations and contract addresses are stored in `lib/contracts.json`.

Supported networks:
- **mainnet** - TRON Mainnet (production)
- **nile** - Nile Testnet (recommended for testing)
- **shasta** - Shasta Testnet (alternative testnet)

## Private Key Configuration

ERC-8004 supports multiple methods for private key configuration:

**Priority Order:**
1. `TRON_PRIVATE_KEY` environment variable
2. `PRIVATE_KEY` environment variable
3. `~/.clawdbot/wallets/.deployer_pk` file

**Setup Examples:**

```bash
# Method 1: Environment variable (temporary)
export TRON_PRIVATE_KEY="your_private_key"

# Method 2: Environment variable (persistent)
echo 'export TRON_PRIVATE_KEY="your_key"' >> ~/.bashrc
source ~/.bashrc

# Method 3: File storage (shared with ERC-8004)
mkdir -p ~/.clawdbot/wallets
echo "your_private_key" > ~/.clawdbot/wallets/.deployer_pk
chmod 600 ~/.clawdbot/wallets/.deployer_pk
```

## Resources

### Official
- 🌐 [EIP-8004 Specification](https://eips.ethereum.org/EIPS/eip-8004) - Full specification
- 🏠 [8004.org](https://8004.org) - Official website
- 💬 [Telegram Community](https://t.me/ERC8004) - Builder chat
- 🚀 [Builder Program](http://bit.ly/8004builderprogram) - Join the ecosystem

### TRON Resources
- 📚 [TRON Documentation](https://developers.tron.network/)
- 🔍 [TronScan](https://tronscan.org/) - Block explorer
- 🛠️ [TronWeb](https://github.com/tronprotocol/tronweb) - JavaScript SDK

### Related
- 🤝 [A2A Protocol](https://a2a-protocol.org/) - Agent-to-Agent protocol that TRC-8004 extends
- 📖 [Awesome ERC-8004](https://github.com/sudeepb02/awesome-erc8004) - Curated resource list

## Differences from Ethereum ERC-8004

TRON implementation (TRC-8004) maintains full compatibility with ERC-8004 while adapting to TRON's ecosystem:

- Uses TRON addresses (Base58 format starting with 'T')
- Energy/Bandwidth instead of gas fees
- TRC-721 instead of ERC-721 for identity tokens
- Network identifiers use TRON chain ID (728126428 for mainnet)

## License

CC0 - Public Domain

---

*Part of the TRON Skills ecosystem*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "spyderjr",
  "slug": "8004-skill",
  "displayName": "8004 Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771256549324,
    "commit": "https://github.com/openclaw/skills/commit/2297c7317543bb37e12d8eaf839200ac941b470c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771251128049,
      "commit": "https://github.com/openclaw/skills/commit/76a4012dfd36ee7fe5f87d64b86fdf0e94e1f12c"
    }
  ]
}
```

### lib/bsc-abi.json

```json
{
  "identityRegistry": [{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"inputs":[{"internalType":"address","name":"target","type":"address"}],"name":"AddressEmptyCode","type":"error"},{"inputs":[{"internalType":"address","name":"implementation","type":"address"}],"name":"ERC1967InvalidImplementation","type":"error"},{"inputs":[],"name":"ERC1967NonPayable","type":"error"},{"inputs":[{"internalType":"address","name":"sender","type":"address"},{"internalType":"uint256","name":"tokenId","type":"uint256"},{"internalType":"address","name":"owner","type":"address"}],"name":"ERC721IncorrectOwner","type":"error"},{"inputs":[{"internalType":"address","name":"operator","type":"address"},{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"ERC721InsufficientApproval","type":"error"},{"inputs":[{"internalType":"address","name":"approver","type":"address"}],"name":"ERC721InvalidApprover","type":"error"},{"inputs":[{"internalType":"address","name":"operator","type":"address"}],"name":"ERC721InvalidOperator","type":"error"},{"inputs":[{"internalType":"address","name":"owner","type":"address"}],"name":"ERC721InvalidOwner","type":"error"},{"inputs":[{"internalType":"address","name":"receiver","type":"address"}],"name":"ERC721InvalidReceiver","type":"error"},{"inputs":[{"internalType":"address","name":"sender","type":"address"}],"name":"ERC721InvalidSender","type":"error"},{"inputs":[{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"ERC721NonexistentToken","type":"error"},{"inputs":[],"name":"FailedCall","type":"error"},{"inputs":[],"name":"InvalidInitialization","type":"error"},{"inputs":[],"name":"NotInitializing","type":"error"},{"inputs":[{"internalType":"address","name":"owner","type":"address"}],"name":"OwnableInvalidOwner","type":"error"},{"inputs":[{"internalType":"address","name":"account","type":"address"}],"name":"OwnableUnauthorizedAccount","type":"error"},{"inputs":[],"name":"UUPSUnauthorizedCallContext","type":"error"},{"inputs":[{"internalType":"bytes32","name":"slot","type":"bytes32"}],"name":"UUPSUnsupportedProxiableUUID","type":"error"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"owner","type":"address"},{"indexed":true,"internalType":"address","name":"approved","type":"address"},{"indexed":true,"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"Approval","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"owner","type":"address"},{"indexed":true,"internalType":"address","name":"operator","type":"address"},{"indexed":false,"internalType":"bool","name":"approved","type":"bool"}],"name":"ApprovalForAll","type":"event"},{"anonymous":false,"inputs":[{"indexed":false,"internalType":"uint256","name":"_fromTokenId","type":"uint256"},{"indexed":false,"internalType":"uint256","name":"_toTokenId","type":"uint256"}],"name":"BatchMetadataUpdate","type":"event"},{"anonymous":false,"inputs":[],"name":"EIP712DomainChanged","type":"event"},{"anonymous":false,"inputs":[{"indexed":false,"internalType":"uint64","name":"version","type":"uint64"}],"name":"Initialized","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":true,"internalType":"string","name":"indexedMetadataKey","type":"string"},{"indexed":false,"internalType":"string","name":"metadataKey","type":"string"},{"indexed":false,"internalType":"bytes","name":"metadataValue","type":"bytes"}],"name":"MetadataSet","type":"event"},{"anonymous":false,"inputs":[{"indexed":false,"internalType":"uint256","name":"_tokenId","type":"uint256"}],"name":"MetadataUpdate","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"previousOwner","type":"address"},{"indexed":true,"internalType":"address","name":"newOwner","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":false,"internalType":"string","name":"agentURI","type":"string"},{"indexed":true,"internalType":"address","name":"owner","type":"address"}],"name":"Registered","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"from","type":"address"},{"indexed":true,"internalType":"address","name":"to","type":"address"},{"indexed":true,"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"Transfer","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":false,"internalType":"string","name":"newURI","type":"string"},{"indexed":true,"internalType":"address","name":"updatedBy","type":"address"}],"name":"URIUpdated","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"implementation","type":"address"}],"name":"Upgraded","type":"event"},{"inputs":[],"name":"UPGRADE_INTERFACE_VERSION","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"approve","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"owner","type":"address"}],"name":"balanceOf","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"eip712Domain","outputs":[{"internalType":"bytes1","name":"fields","type":"bytes1"},{"internalType":"string","name":"name","type":"string"},{"internalType":"string","name":"version","type":"string"},{"internalType":"uint256","name":"chainId","type":"uint256"},{"internalType":"address","name":"verifyingContract","type":"address"},{"internalType":"bytes32","name":"salt","type":"bytes32"},{"internalType":"uint256[]","name":"extensions","type":"uint256[]"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"name":"getAgentWallet","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"getApproved","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"string","name":"metadataKey","type":"string"}],"name":"getMetadata","outputs":[{"internalType":"bytes","name":"","type":"bytes"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getVersion","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"pure","type":"function"},{"inputs":[],"name":"initialize","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"owner","type":"address"},{"internalType":"address","name":"operator","type":"address"}],"name":"isApprovedForAll","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"spender","type":"address"},{"internalType":"uint256","name":"agentId","type":"uint256"}],"name":"isAuthorizedOrOwner","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"name","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"owner","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"ownerOf","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"proxiableUUID","outputs":[{"internalType":"bytes32","name":"","type":"bytes32"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"register","outputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"string","name":"agentURI","type":"string"},{"components":[{"internalType":"string","name":"metadataKey","type":"string"},{"internalType":"bytes","name":"metadataValue","type":"bytes"}],"internalType":"struct IdentityRegistryUpgradeable.MetadataEntry[]","name":"metadata","type":"tuple[]"}],"name":"register","outputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"string","name":"agentURI","type":"string"}],"name":"register","outputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"renounceOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"from","type":"address"},{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"safeTransferFrom","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"from","type":"address"},{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"tokenId","type":"uint256"},{"internalType":"bytes","name":"data","type":"bytes"}],"name":"safeTransferFrom","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"string","name":"newURI","type":"string"}],"name":"setAgentURI","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address","name":"newWallet","type":"address"},{"internalType":"uint256","name":"deadline","type":"uint256"},{"internalType":"bytes","name":"signature","type":"bytes"}],"name":"setAgentWallet","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"operator","type":"address"},{"internalType":"bool","name":"approved","type":"bool"}],"name":"setApprovalForAll","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"string","name":"metadataKey","type":"string"},{"internalType":"bytes","name":"metadataValue","type":"bytes"}],"name":"setMetadata","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"bytes4","name":"interfaceId","type":"bytes4"}],"name":"supportsInterface","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"symbol","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"tokenURI","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"from","type":"address"},{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"tokenId","type":"uint256"}],"name":"transferFrom","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"newOwner","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"name":"unsetAgentWallet","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"newImplementation","type":"address"},{"internalType":"bytes","name":"data","type":"bytes"}],"name":"upgradeToAndCall","outputs":[],"stateMutability":"payable","type":"function"}],
  "reputationRegistry": [{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"inputs":[{"internalType":"address","name":"target","type":"address"}],"name":"AddressEmptyCode","type":"error"},{"inputs":[{"internalType":"address","name":"implementation","type":"address"}],"name":"ERC1967InvalidImplementation","type":"error"},{"inputs":[],"name":"ERC1967NonPayable","type":"error"},{"inputs":[],"name":"FailedCall","type":"error"},{"inputs":[],"name":"InvalidInitialization","type":"error"},{"inputs":[],"name":"NotInitializing","type":"error"},{"inputs":[{"internalType":"address","name":"owner","type":"address"}],"name":"OwnableInvalidOwner","type":"error"},{"inputs":[{"internalType":"address","name":"account","type":"address"}],"name":"OwnableUnauthorizedAccount","type":"error"},{"inputs":[],"name":"UUPSUnauthorizedCallContext","type":"error"},{"inputs":[{"internalType":"bytes32","name":"slot","type":"bytes32"}],"name":"UUPSUnsupportedProxiableUUID","type":"error"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":true,"internalType":"address","name":"clientAddress","type":"address"},{"indexed":true,"internalType":"uint64","name":"feedbackIndex","type":"uint64"}],"name":"FeedbackRevoked","type":"event"},{"anonymous":false,"inputs":[{"indexed":false,"internalType":"uint64","name":"version","type":"uint64"}],"name":"Initialized","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":true,"internalType":"address","name":"clientAddress","type":"address"},{"indexed":false,"internalType":"uint64","name":"feedbackIndex","type":"uint64"},{"indexed":false,"internalType":"int128","name":"value","type":"int128"},{"indexed":false,"internalType":"uint8","name":"valueDecimals","type":"uint8"},{"indexed":true,"internalType":"string","name":"indexedTag1","type":"string"},{"indexed":false,"internalType":"string","name":"tag1","type":"string"},{"indexed":false,"internalType":"string","name":"tag2","type":"string"},{"indexed":false,"internalType":"string","name":"endpoint","type":"string"},{"indexed":false,"internalType":"string","name":"feedbackURI","type":"string"},{"indexed":false,"internalType":"bytes32","name":"feedbackHash","type":"bytes32"}],"name":"NewFeedback","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"previousOwner","type":"address"},{"indexed":true,"internalType":"address","name":"newOwner","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":true,"internalType":"address","name":"clientAddress","type":"address"},{"indexed":false,"internalType":"uint64","name":"feedbackIndex","type":"uint64"},{"indexed":true,"internalType":"address","name":"responder","type":"address"},{"indexed":false,"internalType":"string","name":"responseURI","type":"string"},{"indexed":false,"internalType":"bytes32","name":"responseHash","type":"bytes32"}],"name":"ResponseAppended","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"implementation","type":"address"}],"name":"Upgraded","type":"event"},{"inputs":[],"name":"UPGRADE_INTERFACE_VERSION","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address","name":"clientAddress","type":"address"},{"internalType":"uint64","name":"feedbackIndex","type":"uint64"},{"internalType":"string","name":"responseURI","type":"string"},{"internalType":"bytes32","name":"responseHash","type":"bytes32"}],"name":"appendResponse","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"name":"getClients","outputs":[{"internalType":"address[]","name":"","type":"address[]"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getIdentityRegistry","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address","name":"clientAddress","type":"address"}],"name":"getLastIndex","outputs":[{"internalType":"uint64","name":"","type":"uint64"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address","name":"clientAddress","type":"address"},{"internalType":"uint64","name":"feedbackIndex","type":"uint64"},{"internalType":"address[]","name":"responders","type":"address[]"}],"name":"getResponseCount","outputs":[{"internalType":"uint64","name":"count","type":"uint64"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address[]","name":"clientAddresses","type":"address[]"},{"internalType":"string","name":"tag1","type":"string"},{"internalType":"string","name":"tag2","type":"string"}],"name":"getSummary","outputs":[{"internalType":"uint64","name":"count","type":"uint64"},{"internalType":"int128","name":"summaryValue","type":"int128"},{"internalType":"uint8","name":"summaryValueDecimals","type":"uint8"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getVersion","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"pure","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"int128","name":"value","type":"int128"},{"internalType":"uint8","name":"valueDecimals","type":"uint8"},{"internalType":"string","name":"tag1","type":"string"},{"internalType":"string","name":"tag2","type":"string"},{"internalType":"string","name":"endpoint","type":"string"},{"internalType":"string","name":"feedbackURI","type":"string"},{"internalType":"bytes32","name":"feedbackHash","type":"bytes32"}],"name":"giveFeedback","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"identityRegistry_","type":"address"}],"name":"initialize","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"owner","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"proxiableUUID","outputs":[{"internalType":"bytes32","name":"","type":"bytes32"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address[]","name":"clientAddresses","type":"address[]"},{"internalType":"string","name":"tag1","type":"string"},{"internalType":"string","name":"tag2","type":"string"},{"internalType":"bool","name":"includeRevoked","type":"bool"}],"name":"readAllFeedback","outputs":[{"internalType":"address[]","name":"clients","type":"address[]"},{"internalType":"uint64[]","name":"feedbackIndexes","type":"uint64[]"},{"internalType":"int128[]","name":"values","type":"int128[]"},{"internalType":"uint8[]","name":"valueDecimals","type":"uint8[]"},{"internalType":"string[]","name":"tag1s","type":"string[]"},{"internalType":"string[]","name":"tag2s","type":"string[]"},{"internalType":"bool[]","name":"revokedStatuses","type":"bool[]"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address","name":"clientAddress","type":"address"},{"internalType":"uint64","name":"feedbackIndex","type":"uint64"}],"name":"readFeedback","outputs":[{"internalType":"int128","name":"value","type":"int128"},{"internalType":"uint8","name":"valueDecimals","type":"uint8"},{"internalType":"string","name":"tag1","type":"string"},{"internalType":"string","name":"tag2","type":"string"},{"internalType":"bool","name":"isRevoked","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"renounceOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"uint64","name":"feedbackIndex","type":"uint64"}],"name":"revokeFeedback","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"newOwner","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"newImplementation","type":"address"},{"internalType":"bytes","name":"data","type":"bytes"}],"name":"upgradeToAndCall","outputs":[],"stateMutability":"payable","type":"function"}],
  "validationRegistry": [{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"inputs":[{"internalType":"address","name":"target","type":"address"}],"name":"AddressEmptyCode","type":"error"},{"inputs":[{"internalType":"address","name":"implementation","type":"address"}],"name":"ERC1967InvalidImplementation","type":"error"},{"inputs":[],"name":"ERC1967NonPayable","type":"error"},{"inputs":[],"name":"FailedCall","type":"error"},{"inputs":[],"name":"InvalidInitialization","type":"error"},{"inputs":[],"name":"NotInitializing","type":"error"},{"inputs":[{"internalType":"address","name":"owner","type":"address"}],"name":"OwnableInvalidOwner","type":"error"},{"inputs":[{"internalType":"address","name":"account","type":"address"}],"name":"OwnableUnauthorizedAccount","type":"error"},{"inputs":[],"name":"UUPSUnauthorizedCallContext","type":"error"},{"inputs":[{"internalType":"bytes32","name":"slot","type":"bytes32"}],"name":"UUPSUnsupportedProxiableUUID","type":"error"},{"anonymous":false,"inputs":[{"indexed":false,"internalType":"uint64","name":"version","type":"uint64"}],"name":"Initialized","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"previousOwner","type":"address"},{"indexed":true,"internalType":"address","name":"newOwner","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"implementation","type":"address"}],"name":"Upgraded","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"validatorAddress","type":"address"},{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":false,"internalType":"string","name":"requestURI","type":"string"},{"indexed":true,"internalType":"bytes32","name":"requestHash","type":"bytes32"}],"name":"ValidationRequest","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"validatorAddress","type":"address"},{"indexed":true,"internalType":"uint256","name":"agentId","type":"uint256"},{"indexed":true,"internalType":"bytes32","name":"requestHash","type":"bytes32"},{"indexed":false,"internalType":"uint8","name":"response","type":"uint8"},{"indexed":false,"internalType":"string","name":"responseURI","type":"string"},{"indexed":false,"internalType":"bytes32","name":"responseHash","type":"bytes32"},{"indexed":false,"internalType":"string","name":"tag","type":"string"}],"name":"ValidationResponse","type":"event"},{"inputs":[],"name":"UPGRADE_INTERFACE_VERSION","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"}],"name":"getAgentValidations","outputs":[{"internalType":"bytes32[]","name":"","type":"bytes32[]"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getIdentityRegistry","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"address[]","name":"validatorAddresses","type":"address[]"},{"internalType":"string","name":"tag","type":"string"}],"name":"getSummary","outputs":[{"internalType":"uint64","name":"count","type":"uint64"},{"internalType":"uint8","name":"avgResponse","type":"uint8"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"bytes32","name":"requestHash","type":"bytes32"}],"name":"getValidationStatus","outputs":[{"internalType":"address","name":"validatorAddress","type":"address"},{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"uint8","name":"response","type":"uint8"},{"internalType":"bytes32","name":"responseHash","type":"bytes32"},{"internalType":"string","name":"tag","type":"string"},{"internalType":"uint256","name":"lastUpdate","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"validatorAddress","type":"address"}],"name":"getValidatorRequests","outputs":[{"internalType":"bytes32[]","name":"","type":"bytes32[]"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getVersion","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"pure","type":"function"},{"inputs":[{"internalType":"address","name":"identityRegistry_","type":"address"}],"name":"initialize","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"owner","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"proxiableUUID","outputs":[{"internalType":"bytes32","name":"","type":"bytes32"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"renounceOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"newOwner","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"newImplementation","type":"address"},{"internalType":"bytes","name":"data","type":"bytes"}],"name":"upgradeToAndCall","outputs":[],"stateMutability":"payable","type":"function"},{"inputs":[{"internalType":"address","name":"validatorAddress","type":"address"},{"internalType":"uint256","name":"agentId","type":"uint256"},{"internalType":"string","name":"requestURI","type":"string"},{"internalType":"bytes32","name":"requestHash","type":"bytes32"}],"name":"validationRequest","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"bytes32","name":"requestHash","type":"bytes32"},{"internalType":"uint8","name":"response","type":"uint8"},{"internalType":"string","name":"responseURI","type":"string"},{"internalType":"bytes32","name":"responseHash","type":"bytes32"},{"internalType":"string","name":"tag","type":"string"}],"name":"validationResponse","outputs":[],"stateMutability":"payable","type":"function"}]
}
```

### lib/contracts.json

```json
{
  "chains": {
    "tron": {
      "name": "TRON",
      "type": "tron",
      "networks": {
        "mainnet": {
          "name": "TRON Mainnet",
          "fullNode": "https://api.trongrid.io",
          "solidityNode": "https://api.trongrid.io",
          "eventServer": "https://api.trongrid.io",
          "explorer": "https://tronscan.org",
          "contracts": {
            "identityRegistry": "TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy",
            "reputationRegistry": "TFbvfLDa4eFqNR5vy24nTrhgZ74HmQ6yat",
            "validationRegistry": "TLCWcW8Qmo7QMNoAKfBhGYfGpHkw1krUEm"
          }
        },
        "nile": {
          "name": "Nile Testnet",
          "fullNode": "https://nile.trongrid.io",
          "solidityNode": "https://nile.trongrid.io",
          "eventServer": "https://nile.trongrid.io",
          "explorer": "https://nile.tronscan.org",
          "contracts": {
            "identityRegistry": "TDDk4vc69nzBCbsY4kfu7gw2jmvbinirj5",
            "reputationRegistry": "TBVaGd6mBuGuN5ebcvPvRaJo4rtEWqsW6Y",
            "validationRegistry": "TGGkHDHhBzhFcLNcEogAWJkvfFYy4jyrSw"
          }
        },
        "shasta": {
          "name": "Shasta Testnet",
          "fullNode": "https://api.shasta.trongrid.io",
          "solidityNode": "https://api.shasta.trongrid.io",
          "eventServer": "https://api.shasta.trongrid.io",
          "explorer": "https://shasta.tronscan.org",
          "contracts": {
            "identityRegistry": "TH775ZzfJ5V25EZkFuX6SkbAP53ykXTcma",
            "reputationRegistry": "TTkds2ZZKBTChZHho4wcWAa7eWQTxh5TUT",
            "validationRegistry": "TQBFHtKRiaQjc1xp4LtmmXKYdA7JLN89w3"
          }
        }
      }
    },
    "bsc": {
      "name": "BNB Smart Chain",
      "type": "evm",
      "networks": {
        "mainnet": {
          "name": "BSC Mainnet",
          "chainId": 56,
          "rpc": "https://bsc-dataseed.binance.org",
          "explorer": "https://bscscan.com",
          "contracts": {
            "identityRegistry": "0x8004A169FB4a3325136EB29fA0ceB6D2e539a432",
            "reputationRegistry": "0x8004BAa17C55a88189AE136b182e5fdA19dE9b63",
            "validationRegistry": "0x8004Cc8439f36fd5F9F049D9fF86523Df6dAAB58"
          },
          "note": "ERC-8004 on BSC Mainnet - Live!"
        },
        "testnet": {
          "name": "BSC Testnet",
          "chainId": 97,
          "rpc": "https://data-seed-prebsc-1-s1.binance.org:8545",
          "explorer": "https://testnet.bscscan.com",
          "contracts": {
            "identityRegistry": "0x8004A818BFB912233c491871b3d84c89A494BD9e",
            "reputationRegistry": "0x8004B663056A597Dffe9eCcC1965A193B7388713",
            "validationRegistry": "0x8004Cb1BF31DAf7788923b405b754f57acEB4272"
          },
          "note": "ERC-8004 on BSC Testnet - Live!"
        }
      }
    }
  }
}
```

### lib/tron-abi.json

```json
{
  "identityRegistry": {
    "query": [
      {"outputs":[{"type":"string"}],"name":"name","stateMutability":"view","type":"function"},
      {"outputs":[{"type":"string"}],"name":"symbol","stateMutability":"view","type":"function"},
      {"outputs":[{"type":"address"}],"inputs":[{"name":"tokenId","type":"uint256"}],"name":"ownerOf","stateMutability":"view","type":"function"},
      {"outputs":[{"type":"string"}],"inputs":[{"name":"tokenId","type":"uint256"}],"name":"tokenURI","stateMutability":"view","type":"function"},
      {"outputs":[{"type":"address"}],"inputs":[{"name":"agentId","type":"uint256"}],"name":"getAgentWallet","stateMutability":"view","type":"function"}
    ],
    "write": [
      {"outputs":[{"name":"agentId","type":"uint256"}],"name":"register","stateMutability":"nonpayable","type":"function"},
      {"outputs":[{"name":"agentId","type":"uint256"}],"inputs":[{"name":"agentURI","type":"string"}],"name":"register","stateMutability":"nonpayable","type":"function"},
      {"inputs":[{"name":"agentId","type":"uint256"},{"name":"newURI","type":"string"}],"name":"setAgentURI","stateMutability":"nonpayable","type":"function"}
    ]
  },
  "reputationRegistry": {
    "query": [
      {"outputs":[{"type":"address"}],"name":"getIdentityRegistry","stateMutability":"view","type":"function"},
      {"outputs":[{"name":"count","type":"uint64"},{"name":"summaryValue","type":"int128"},{"name":"summaryValueDecimals","type":"uint8"}],"inputs":[{"name":"agentId","type":"uint256"},{"name":"clientAddresses","type":"address[]"},{"name":"tag1","type":"string"},{"name":"tag2","type":"string"}],"name":"getSummary","stateMutability":"view","type":"function"},
      {"outputs":[{"type":"address[]"}],"inputs":[{"name":"agentId","type":"uint256"}],"name":"getClients","stateMutability":"view","type":"function"}
    ],
    "write": [
      {"inputs":[{"name":"agentId","type":"uint256"},{"name":"value","type":"int128"},{"name":"valueDecimals","type":"uint8"},{"name":"tag1","type":"string"},{"name":"tag2","type":"string"},{"name":"endpoint","type":"string"},{"name":"feedbackURI","type":"string"},{"name":"feedbackHash","type":"bytes32"}],"name":"giveFeedback","stateMutability":"nonpayable","type":"function"}
    ]
  },
  "validationRegistry": {
    "query": [
      {"outputs":[{"type":"address"}],"name":"getIdentityRegistry","stateMutability":"view","type":"function"},
      {"outputs":[{"name":"count","type":"uint64"},{"name":"avgResponse","type":"uint8"}],"inputs":[{"name":"agentId","type":"uint256"},{"name":"validatorAddresses","type":"address[]"},{"name":"tag","type":"string"}],"name":"getSummary","stateMutability":"view","type":"function"}
    ],
    "write": []
  }
}
```

### package.json

```json
{
  "name": "8004-skill",
  "version": "1.0.0",
  "description": "ERC-8004 Trustless Agents - On-chain identity, reputation, and validation for AI agents on TRON and BSC",
  "main": "index.js",
  "scripts": {
    "register": "node scripts/register.js",
    "query": "node scripts/query.js",
    "feedback": "node scripts/feedback.js",
    "set-uri": "node scripts/set-uri.js"
  },
  "keywords": [
    "erc-8004",
    "trc-8004",
    "tron",
    "bsc",
    "agents",
    "ai",
    "reputation",
    "identity",
    "blockchain",
    "trustless",
    "a2a"
  ],
  "author": "TRON Skills",
  "license": "CC0-1.0",
  "dependencies": {
    "tronweb": "^6.0.0",
    "ethers": "^6.13.0"
  },
  "engines": {
    "node": ">=16.0.0"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/clawdbot/skills-tron"
  }
}
```

### scripts/chain-adapter.js

```javascript
#!/usr/bin/env node

/**
 * Multi-Chain Adapter for ERC-8004
 * Supports TRON (TRC-8004) and EVM chains (BSC, Ethereum, etc.)
 */

const TronWebModule = require('tronweb');
const TronWeb = TronWebModule.TronWeb || TronWebModule;
const { ethers } = require('ethers');

/**
 * Create chain client based on chain type
 */
async function createClient(chainConfig, privateKey = null) {
  const chainType = chainConfig.type;
  
  if (!chainType) {
    throw new Error('Chain type not specified in configuration');
  }
  
  if (chainType === 'tron') {
    return createTronClient(chainConfig, privateKey);
  } else if (chainType === 'evm') {
    return createEvmClient(chainConfig, privateKey);
  } else {
    throw new Error(`Unsupported chain type: ${chainType}`);
  }
}

/**
 * Create TRON client
 */
function createTronClient(networkConfig, privateKey = null) {
  const tronWeb = new TronWeb({
    fullHost: networkConfig.fullNode,
    privateKey: privateKey || undefined
  });
  
  // For read-only operations without private key, set a dummy address
  if (!privateKey) {
    // Use a valid TRON address for read-only calls (TRON Foundation address)
    tronWeb.defaultAddress = {
      hex: '410000000000000000000000000000000000000000',
      base58: 'T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb'
    };
  }
  
  return {
    type: 'tron',
    client: tronWeb,
    
    getAddress: () => {
      if (!privateKey) {
        throw new Error('Private key required for this operation');
      }
      return tronWeb.defaultAddress.base58;
    },
    
    getContract: async (abi, address) => {
      // TRON ABI is already in array format
      return await tronWeb.contract(abi, address);
    },
    
    callMethod: async (contract, method, ...args) => {
      // For read-only calls, TronWeb needs the from address
      const options = {
        from: tronWeb.defaultAddress.base58
      };
      return await contract[method](...args).call(options);
    },
    
    sendTransaction: async (contract, method, options, ...args) => {
      if (!privateKey) {
        throw new Error('Private key required for transactions');
      }
      const tx = await contract[method](...args).send({
        feeLimit: options.feeLimit || 1000000000,
        callValue: options.value || 0
      });
      return tx;
    },
    
    formatAddress: (address) => {
      if (address.startsWith('0x')) {
        return tronWeb.address.fromHex(address);
      }
      return address;
    },
    
    toHex: (str) => tronWeb.toHex(str),
    
    sha3: (str) => tronWeb.sha3(str)
  };
}

/**
 * Create EVM client (BSC, Ethereum, etc.)
 */
function createEvmClient(networkConfig, privateKey = null) {
  const provider = new ethers.JsonRpcProvider(networkConfig.rpc);
  let wallet = null;
  
  if (privateKey) {
    // Ensure private key has "0x" prefix for ethers.js
    let formattedKey = privateKey.trim();
    if (!formattedKey.startsWith('0x')) {
      formattedKey = '0x' + formattedKey;
    }
    wallet = new ethers.Wallet(formattedKey, provider);
  }
  
  return {
    type: 'evm',
    client: wallet || provider,
    provider: provider,
    wallet: wallet,
    
    getAddress: () => {
      if (!wallet) throw new Error('Wallet not initialized');
      return wallet.address;
    },
    
    getContract: async (abi, address) => {
      // For EVM chains, ABI is already in correct format
      const iface = new ethers.Interface(abi);
      if (wallet) {
        return new ethers.Contract(address, iface, wallet);
      } else {
        return new ethers.Contract(address, iface, provider);
      }
    },
    
    callMethod: async (contract, method, ...args) => {
      return await contract[method](...args);
    },
    
    sendTransaction: async (contract, method, options, ...args) => {
      const txOptions = {};
      if (options.value) {
        txOptions.value = ethers.parseEther(options.value.toString());
      }
      
      const tx = await contract[method](...args, txOptions);
      const receipt = await tx.wait();
      return receipt.hash;
    },
    
    formatAddress: (address) => {
      return ethers.getAddress(address);
    },
    
    toHex: (str) => ethers.hexlify(ethers.toUtf8Bytes(str)),
    
    sha3: (str) => ethers.keccak256(ethers.toUtf8Bytes(str))
  };
}

/**
 * Convert TRON ABI to EVM ABI format
 */
function convertAbiToEvm(tronAbi) {
  function convertType(item) {
    const evmItem = {
      type: item.type,
      name: item.name,
      stateMutability: item.stateMutability
    };
    
    if (item.inputs) {
      evmItem.inputs = item.inputs.map(input => {
        const evmInput = {
          name: input.name,
          type: input.type
        };
        // Preserve components for tuple types
        if (input.components) {
          evmInput.components = input.components.map(comp => ({
            name: comp.name || comp.metadataKey || '',
            type: comp.type
          }));
        }
        return evmInput;
      });
    }
    
    if (item.outputs) {
      evmItem.outputs = item.outputs.map(output => {
        const evmOutput = {
          name: output.name || '',
          type: output.type
        };
        // Preserve components for tuple types
        if (output.components) {
          evmOutput.components = output.components.map(comp => ({
            name: comp.name || '',
            type: comp.type
          }));
        }
        return evmOutput;
      });
    }
    
    return evmItem;
  }
  
  return tronAbi.map(convertType);
}

module.exports = {
  createClient,
  createTronClient,
  createEvmClient,
  convertAbiToEvm
};
```

### scripts/feedback.js

```javascript
#!/usr/bin/env node

/**
 * TRC-8004 Multi-Chain Feedback Script
 * 
 * Submit reputation feedback for agents on TRON or BSC
 * Usage: 
 *   node feedback.js --agent-id 1 --score 95 --tag1 "quality" --chain tron --network mainnet
 */

const fs = require('fs');
const path = require('path');
const { createClient, convertAbiToEvm } = require('./chain-adapter');
const { getPrivateKeyOrExit, displayError, sleep } = require('./utils');

// Load contracts configuration
const contractsConfig = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/contracts.json'), 'utf8')
);

// Load chain-specific ABIs
const tronAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/tron-abi.json'), 'utf8')
);
const bscAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/bsc-abi.json'), 'utf8')
);

// Helper function to get ABI for a chain
function getAbi(chainConfig, contractType, operation = 'query') {
  if (chainConfig.type === 'tron') {
    // TRON uses split ABIs to avoid tuple[] parsing issues
    const abiSet = tronAbi[contractType];
    if (operation === 'write') {
      return [...abiSet.query, ...abiSet.write];
    }
    return abiSet.query;
  } else if (chainConfig.type === 'evm') {
    return bscAbi[contractType];
  }
  throw new Error(`Unknown chain type: ${chainConfig.type}`);
}

function parseArgs() {
  const args = process.argv.slice(2);
  const options = {
    agentId: '',
    score: '',
    decimals: 0,
    tag1: '',
    tag2: '',
    endpoint: '',
    uri: '',
    chain: 'tron',
    network: 'nile'
  };

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--agent-id' && args[i + 1]) {
      options.agentId = args[i + 1];
      i++;
    } else if (args[i] === '--score' && args[i + 1]) {
      options.score = args[i + 1];
      i++;
    } else if (args[i] === '--decimals' && args[i + 1]) {
      options.decimals = parseInt(args[i + 1]);
      i++;
    } else if (args[i] === '--tag1' && args[i + 1]) {
      options.tag1 = args[i + 1];
      i++;
    } else if (args[i] === '--tag2' && args[i + 1]) {
      options.tag2 = args[i + 1];
      i++;
    } else if (args[i] === '--endpoint' && args[i + 1]) {
      options.endpoint = args[i + 1];
      i++;
    } else if (args[i] === '--uri' && args[i + 1]) {
      options.uri = args[i + 1];
      i++;
    } else if (args[i] === '--chain' && args[i + 1]) {
      options.chain = args[i + 1];
      i++;
    } else if (args[i] === '--network' && args[i + 1]) {
      options.network = args[i + 1];
      i++;
    }
  }

  return options;
}

async function submitFeedback() {
  const options = parseArgs();

  if (!options.agentId || !options.score) {
    console.log('TRC-8004 Multi-Chain Feedback Submission');
    console.log('');
    console.log('Usage:');
    console.log('  node feedback.js --agent-id <id> --score <value> [options]');
    console.log('');
    console.log('Required:');
    console.log('  --agent-id <id>      Agent ID to give feedback for');
    console.log('  --score <value>      Feedback score (can be negative)');
    console.log('');
    console.log('Optional:');
    console.log('  --decimals <n>       Decimal places for score (default: 0)');
    console.log('  --tag1 <tag>         Primary tag (e.g., "quality", "uptime")');
    console.log('  --tag2 <tag>         Secondary tag');
    console.log('  --endpoint <url>     Service endpoint');
    console.log('  --uri <uri>          Feedback metadata URI');
    console.log('  --chain <name>       Chain: tron, bsc (default: tron)');
    console.log('  --network <name>     Network name (default: nile)');
    console.log('');
    console.log('Environment:');
    console.log('  TRON_PRIVATE_KEY     Your wallet private key (required)');
    console.log('');
    console.log('Examples:');
    console.log('  # Quality score 95/100 on TRON');
    console.log('  export TRON_PRIVATE_KEY="your_key"');
    console.log('  node feedback.js --agent-id 1 --score 95 --tag1 "quality" --chain tron --network nile');
    console.log('');
    console.log('  # Uptime 99.77% on BSC');
    console.log('  node feedback.js --agent-id 1 --score 9977 --decimals 2 --tag1 "uptime" --chain bsc --network testnet');
    console.log('');
    console.log('  # Negative yield -3.2%');
    console.log('  node feedback.js --agent-id 1 --score -32 --decimals 1 --tag1 "yield" --chain tron --network mainnet');
    process.exit(0);
  }

  // Validate chain
  if (!contractsConfig.chains[options.chain]) {
    console.error(`❌ Invalid chain: ${options.chain}`);
    console.error(`Available chains: ${Object.keys(contractsConfig.chains).join(', ')}`);
    process.exit(1);
  }

  const chainConfig = contractsConfig.chains[options.chain];
  
  // Validate network
  if (!chainConfig.networks[options.network]) {
    console.error(`❌ Invalid network: ${options.network}`);
    console.error(`Available networks for ${options.chain}: ${Object.keys(chainConfig.networks).join(', ')}`);
    process.exit(1);
  }

  const networkConfig = chainConfig.networks[options.network];
  const contractAddress = networkConfig.contracts.reputationRegistry;

  console.log(`🔗 Chain: ${chainConfig.name}`);
  console.log(`🌐 Network: ${networkConfig.name}`);
  console.log(`📝 Contract: ${contractAddress}`);
  console.log('');

  try {
    // Get private key
    const privateKey = getPrivateKeyOrExit();

    // Create chain client
    const client = await createClient({ ...networkConfig, type: chainConfig.type }, privateKey);
    const walletAddress = client.getAddress();
    
    console.log(`👛 Wallet: ${walletAddress}`);
    console.log(`📋 Agent ID: ${options.agentId}`);
    console.log(`⭐ Score: ${options.score}${options.decimals > 0 ? ` (${options.decimals} decimals)` : ''}`);
    if (options.tag1) console.log(`🏷️  Tag1: ${options.tag1}`);
    if (options.tag2) console.log(`🏷️  Tag2: ${options.tag2}`);
    console.log('');

    // Get ABI
    let abi = getAbi(chainConfig, 'reputationRegistry', 'write');

    // Get contract instance
    const contract = await client.getContract(abi, contractAddress);

    // Calculate feedback hash
    const feedbackHash = client.sha3(options.uri || '');

    // Submit feedback
    console.log('📤 Submitting feedback...');
    
    const tx = await client.sendTransaction(
      contract,
      'giveFeedback',
      { feeLimit: 1000000000, value: 0 },
      options.agentId,
      options.score,
      options.decimals,
      options.tag1 || '',
      options.tag2 || '',
      options.endpoint || '',
      options.uri || '',
      feedbackHash
    );

    console.log('');
    console.log('✅ Feedback submitted successfully!');
    console.log('');
    console.log(`📋 Transaction: ${tx}`);
    console.log(`🔍 View on explorer: ${networkConfig.explorer}/#/transaction/${tx}`);
    console.log('');

    // Wait for confirmation
    console.log('⏳ Waiting for confirmation...');
    await sleep(3000);

    console.log('');
    console.log('Next steps:');
    console.log(`  Query reputation: node scripts/query.js reputation ${options.agentId} --chain ${options.chain} --network ${options.network}`);

  } catch (error) {
    displayError(error, 'Feedback Submission');
    process.exit(1);
  }
}

submitFeedback();
```

### scripts/query.js

```javascript
#!/usr/bin/env node

/**
 * TRC-8004 Multi-Chain Query Script
 * 
 * Query agent information and reputation on TRON or BSC
 * Usage: 
 *   node query.js agent <id> --chain tron --network mainnet
 *   node query.js reputation <id> --chain bsc --network testnet
 */

const fs = require('fs');
const path = require('path');
const { createClient, convertAbiToEvm } = require('./chain-adapter');
const { displayError } = require('./utils');

// Load contracts configuration
const contractsConfig = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/contracts.json'), 'utf8')
);

// Load chain-specific ABIs
const tronAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/tron-abi.json'), 'utf8')
);
const bscAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/bsc-abi.json'), 'utf8')
);

// Helper function to get ABI for a chain
function getAbi(chainConfig, contractType, operation = 'query') {
  if (chainConfig.type === 'tron') {
    // TRON uses split ABIs to avoid tuple[] parsing issues
    const abiSet = tronAbi[contractType];
    if (operation === 'write') {
      return [...abiSet.query, ...abiSet.write];
    }
    return abiSet.query;
  } else if (chainConfig.type === 'evm') {
    return bscAbi[contractType];
  }
  throw new Error(`Unknown chain type: ${chainConfig.type}`);
}

function parseArgs() {
  const args = process.argv.slice(2);
  const options = {
    queryType: args[0] || '',
    agentId: args[1] || '',
    chain: 'tron',
    network: 'nile'
  };

  for (let i = 2; i < args.length; i++) {
    if (args[i] === '--chain' && args[i + 1]) {
      options.chain = args[i + 1];
      i++;
    } else if (args[i] === '--network' && args[i + 1]) {
      options.network = args[i + 1];
      i++;
    }
  }

  return options;
}

async function queryAgent(client, contract, agentId) {
  console.log(`📋 Agent ID: ${agentId}`);
  console.log('');

  try {
    // Try to get owner (this is the most reliable way to check if agent exists)
    let owner;
    try {
      owner = await client.callMethod(contract, 'ownerOf', agentId);
      console.log(`👤 Owner: ${owner}`);
    } catch (e) {
      console.log('❌ Agent does not exist');
      return;
    }

    // Get URI - try both agentURI and tokenURI for compatibility
    try {
      let uri;
      try {
        // Try agentURI first (ERC-8004 standard)
        uri = await client.callMethod(contract, 'agentURI', agentId);
      } catch (e) {
        // Fallback to tokenURI (ERC-721 standard)
        uri = await client.callMethod(contract, 'tokenURI', agentId);
      }
      console.log(`🔗 URI: ${uri || '(not set)'}`);
    } catch (e) {
      console.log(`🔗 URI: (not set)`);
    }

    // Get wallet if set (optional, may not be supported on all deployments)
    try {
      const wallet = await client.callMethod(contract, 'getAgentWallet', agentId);
      const zeroAddresses = ['0x0000000000000000000000000000000000000000', 'T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb'];
      if (wallet && !zeroAddresses.includes(wallet)) {
        console.log(`💼 Wallet: ${wallet}`);
      }
    } catch (e) {
      // Wallet feature not available on this deployment
    }

    console.log('');
    console.log('✅ Query successful');

  } catch (error) {
    throw error;
  }
}

async function queryReputation(client, contract, agentId) {
  console.log(`📊 Reputation for Agent ID: ${agentId}`);
  console.log('');

  try {
    // First, get the list of clients who gave feedback
    console.log('🔍 Checking for feedback clients...');
    let clients = [];
    try {
      const clientsResult = await client.callMethod(contract, 'getClients', agentId);
      // Create a new array to avoid read-only issues
      clients = Array.isArray(clientsResult) ? [...clientsResult] : [];
      console.log(`   Found ${clients.length} client(s) who gave feedback`);
      if (clients.length > 0) {
        console.log(`   Clients: ${clients.slice(0, 3).join(', ')}${clients.length > 3 ? '...' : ''}`);
      }
    } catch (e) {
      console.log(`   Could not get clients list: ${e.message}`);
    }
    console.log('');

    // Get summary - use clients list if available, otherwise empty array
    console.log('📊 Querying reputation summary...');
    const summary = await client.callMethod(
      contract,
      'getSummary',
      agentId,
      clients, // use actual clients list
      '', // no tag1 filter
      ''  // no tag2 filter
    );

    const count = summary[0] || summary.count;
    const value = summary[1] || summary.summaryValue;
    const decimals = summary[2] || summary.summaryValueDecimals;

    console.log(`📈 Total Feedback: ${count.toString()}`);
    
    if (count > 0) {
      const actualValue = Number(value) / Math.pow(10, Number(decimals));
      console.log(`⭐ Average Score: ${actualValue.toFixed(Number(decimals))}`);
    } else {
      console.log(`⭐ Average Score: No feedback yet`);
    }

    console.log('');
    console.log('✅ Query successful');

  } catch (error) {
    // Show the actual error for debugging
    console.log('⚠️  Error querying reputation:');
    console.log(`   ${error.message || error}`);
    console.log('');
    console.log('   This usually means:');
    console.log('   - The reputation registry is not initialized');
    console.log('   - Agent has no feedback yet');
    console.log('   - Or the contract requires specific parameters');
  }
}

async function query() {
  const options = parseArgs();

  if (!options.queryType || !options.agentId) {
    console.log('TRC-8004 Multi-Chain Query');
    console.log('');
    console.log('Usage:');
    console.log('  node query.js agent <id> --chain tron --network mainnet');
    console.log('  node query.js reputation <id> --chain bsc --network testnet');
    console.log('');
    console.log('Query Types:');
    console.log('  agent        Query agent information (owner, URI, wallet)');
    console.log('  reputation   Query reputation summary');
    console.log('');
    console.log('Options:');
    console.log('  --chain <name>     Chain: tron, bsc (default: tron)');
    console.log('  --network <name>   Network name (default: nile)');
    console.log('');
    console.log('Examples:');
    console.log('  # Query agent on TRON');
    console.log('  node query.js agent 1 --chain tron --network nile');
    console.log('');
    console.log('  # Query reputation on BSC');
    console.log('  node query.js reputation 1 --chain bsc --network testnet');
    process.exit(0);
  }

  // Validate chain
  if (!contractsConfig.chains[options.chain]) {
    console.error(`❌ Invalid chain: ${options.chain}`);
    console.error(`Available chains: ${Object.keys(contractsConfig.chains).join(', ')}`);
    process.exit(1);
  }

  const chainConfig = contractsConfig.chains[options.chain];
  
  // Validate network
  if (!chainConfig.networks[options.network]) {
    console.error(`❌ Invalid network: ${options.network}`);
    console.error(`Available networks for ${options.chain}: ${Object.keys(chainConfig.networks).join(', ')}`);
    process.exit(1);
  }

  const networkConfig = chainConfig.networks[options.network];

  console.log(`🔗 Chain: ${chainConfig.name}`);
  console.log(`🌐 Network: ${networkConfig.name}`);
  console.log('');

  try {
    // Create chain client (no private key needed for queries)
    const client = await createClient({ ...networkConfig, type: chainConfig.type });

    if (options.queryType === 'agent') {
      // Query identity registry
      const contractAddress = networkConfig.contracts.identityRegistry;
      let abi = getAbi(chainConfig, 'identityRegistry');
      // Don't convert TRON ABI - it's already in TRON format
      const contract = await client.getContract(abi, contractAddress);
      await queryAgent(client, contract, options.agentId);

    } else if (options.queryType === 'reputation') {
      // Query reputation registry
      const contractAddress = networkConfig.contracts.reputationRegistry;
      let abi = getAbi(chainConfig, 'reputationRegistry');
      // Don't convert TRON ABI - it's already in TRON format
      const contract = await client.getContract(abi, contractAddress);
      await queryReputation(client, contract, options.agentId);

    } else {
      console.error(`❌ Invalid query type: ${options.queryType}`);
      console.error('Valid types: agent, reputation');
      process.exit(1);
    }

  } catch (error) {
    displayError(error, 'Query');
    process.exit(1);
  }
}

query();
```

### scripts/register.js

```javascript
#!/usr/bin/env node

/**
 * TRC-8004 Multi-Chain Agent Registration
 * 
 * Register agents on TRON or BSC
 * Usage: 
 *   node register-multichain.js --uri "ipfs://..." --chain tron --network mainnet
 *   node register-multichain.js --uri "ipfs://..." --chain bsc --network testnet
 */

const fs = require('fs');
const path = require('path');
const { createClient, convertAbiToEvm } = require('./chain-adapter');
const { getPrivateKeyOrExit, displayError, sleep } = require('./utils');

// Load contracts configuration
const contractsConfig = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/contracts.json'), 'utf8')
);

// Load chain-specific ABIs
const tronAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/tron-abi.json'), 'utf8')
);
const bscAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/bsc-abi.json'), 'utf8')
);

// Helper function to get ABI for a chain
function getAbi(chainConfig, contractType, operation = 'query') {
  if (chainConfig.type === 'tron') {
    // TRON uses split ABIs to avoid tuple[] parsing issues
    const abiSet = tronAbi[contractType];
    if (operation === 'write') {
      return [...abiSet.query, ...abiSet.write];
    }
    return abiSet.query;
  } else if (chainConfig.type === 'evm') {
    return bscAbi[contractType];
  }
  throw new Error(`Unknown chain type: ${chainConfig.type}`);
}

function parseArgs() {
  const args = process.argv.slice(2);
  const options = {
    uri: '',
    chain: 'tron',
    network: 'nile',
    metadata: []
  };

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--uri' && args[i + 1]) {
      options.uri = args[i + 1];
      i++;
    } else if (args[i] === '--chain' && args[i + 1]) {
      options.chain = args[i + 1];
      i++;
    } else if (args[i] === '--network' && args[i + 1]) {
      options.network = args[i + 1];
      i++;
    } else if (args[i] === '--metadata' && args[i + 1]) {
      const [key, value] = args[i + 1].split(':');
      if (key && value) {
        options.metadata.push({ key, value });
      }
      i++;
    }
  }

  return options;
}

async function register() {
  const options = parseArgs();

  // Validate chain
  if (!contractsConfig.chains[options.chain]) {
    console.error(`❌ Invalid chain: ${options.chain}`);
    console.error(`Available chains: ${Object.keys(contractsConfig.chains).join(', ')}`);
    process.exit(1);
  }

  const chainConfig = contractsConfig.chains[options.chain];
  
  // Validate network
  if (!chainConfig.networks[options.network]) {
    console.error(`❌ Invalid network: ${options.network}`);
    console.error(`Available networks for ${options.chain}: ${Object.keys(chainConfig.networks).join(', ')}`);
    process.exit(1);
  }

  const networkConfig = chainConfig.networks[options.network];
  const contractAddress = networkConfig.contracts.identityRegistry;

  // Check if contracts are deployed
  if (contractAddress === '0x0000000000000000000000000000000000000000') {
    console.error(`❌ TRC-8004 contracts not yet deployed on ${chainConfig.name} ${networkConfig.name}`);
    console.error('   Please check back later or deploy your own contracts');
    process.exit(1);
  }

  console.log(`🔗 Chain: ${chainConfig.name}`);
  console.log(`🌐 Network: ${networkConfig.name}`);
  console.log(`📝 Contract: ${contractAddress}`);
  console.log('');

  try {
    // Get private key
    const privateKey = getPrivateKeyOrExit();

    // Create chain client
    const client = await createClient({ ...networkConfig, type: chainConfig.type }, privateKey);
    const walletAddress = client.getAddress();
    
    console.log(`👛 Wallet: ${walletAddress}`);
    console.log('');

    // Get ABI
    let abi = getAbi(chainConfig, 'identityRegistry', 'write');

    // Get contract instance
    const contract = await client.getContract(abi, contractAddress);

    // Register agent
    console.log('📤 Registering agent...');
    
    if (options.uri) {
      console.log(`   URI: ${options.uri}`);
    } else {
      console.log('   URI: (none - set later)');
    }

    let tx;
    if (options.uri) {
      tx = await client.sendTransaction(
        contract,
        'register',
        { feeLimit: 1000000000, value: 0 },
        options.uri
      );
    } else {
      tx = await client.sendTransaction(
        contract,
        'register',
        { feeLimit: 1000000000, value: 0 }
      );
    }

    console.log('');
    console.log('✅ Registration successful!');
    console.log('');
    console.log(`📋 Transaction: ${tx}`);
    console.log(`🔍 View on explorer: ${networkConfig.explorer}/#/transaction/${tx}`);
    console.log('');

    // Wait for confirmation
    console.log('⏳ Waiting for confirmation...');
    await sleep(3000);

    console.log('');
    console.log('Next steps:');
    if (!options.uri) {
      console.log(`  1. Set agent URI: node scripts/set-uri.js --agent-id <id> --uri "ipfs://..." --chain ${options.chain} --network ${options.network}`);
    }
    console.log(`  2. Query agent: node scripts/query.js agent <id> --chain ${options.chain} --network ${options.network}`);

  } catch (error) {
    displayError(error, 'Registration');
    process.exit(1);
  }
}

// Show usage if no arguments
if (process.argv.length === 2) {
  console.log('ERC-8004 Multi-Chain Agent Registration');
  console.log('');
  console.log('Usage:');
  console.log('  node register-multichain.js --uri "ipfs://..." --chain tron --network mainnet');
  console.log('  node register-multichain.js --chain bsc --network testnet');
  console.log('');
  console.log('Options:');
  console.log('  --uri <uri>        Agent URI (IPFS hash or URL)');
  console.log('  --chain <name>     Chain: tron, bsc (default: tron)');
  console.log('  --network <name>   Network name (default: nile for tron, testnet for bsc)');
  console.log('  --metadata <k:v>   Metadata key:value pair (can be used multiple times)');
  console.log('');
  console.log('Environment:');
  console.log('  TRON_PRIVATE_KEY   Your wallet private key (required)');
  console.log('  PRIVATE_KEY        Alternative private key variable');
  console.log('');
  console.log('Examples:');
  console.log('  # Register on TRON Nile testnet');
  console.log('  export TRON_PRIVATE_KEY="your_key"');
  console.log('  node register-multichain.js --uri "ipfs://QmHash" --chain tron --network nile');
  console.log('');
  console.log('  # Register on BSC testnet');
  console.log('  node register-multichain.js --uri "ipfs://QmHash" --chain bsc --network testnet');
  console.log('');
  console.log('  # Register on TRON mainnet');
  console.log('  node register-multichain.js --uri "ipfs://QmHash" --chain tron --network mainnet');
  process.exit(0);
}

register();
```

### scripts/set-uri.js

```javascript
#!/usr/bin/env node

/**
 * TRC-8004 Multi-Chain Set URI Script
 * 
 * Update agent metadata URI on TRON or BSC
 * Usage: 
 *   node set-uri.js --agent-id 1 --uri "ipfs://..." --chain tron --network mainnet
 */

const fs = require('fs');
const path = require('path');
const { createClient, convertAbiToEvm } = require('./chain-adapter');
const { getPrivateKeyOrExit, displayError, sleep } = require('./utils');

// Load contracts configuration
const contractsConfig = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/contracts.json'), 'utf8')
);

// Load chain-specific ABIs
const tronAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/tron-abi.json'), 'utf8')
);
const bscAbi = JSON.parse(
  fs.readFileSync(path.join(__dirname, '../lib/bsc-abi.json'), 'utf8')
);

// Helper function to get ABI for a chain
function getAbi(chainConfig, contractType, operation = 'query') {
  if (chainConfig.type === 'tron') {
    // TRON uses split ABIs to avoid tuple[] parsing issues
    const abiSet = tronAbi[contractType];
    if (operation === 'write') {
      return [...abiSet.query, ...abiSet.write];
    }
    return abiSet.query;
  } else if (chainConfig.type === 'evm') {
    return bscAbi[contractType];
  }
  throw new Error(`Unknown chain type: ${chainConfig.type}`);
}

function parseArgs() {
  const args = process.argv.slice(2);
  const options = {
    agentId: '',
    uri: '',
    chain: 'tron',
    network: 'nile'
  };

  for (let i = 0; i < args.length; i++) {
    if (args[i] === '--agent-id' && args[i + 1]) {
      options.agentId = args[i + 1];
      i++;
    } else if (args[i] === '--uri' && args[i + 1]) {
      options.uri = args[i + 1];
      i++;
    } else if (args[i] === '--chain' && args[i + 1]) {
      options.chain = args[i + 1];
      i++;
    } else if (args[i] === '--network' && args[i + 1]) {
      options.network = args[i + 1];
      i++;
    }
  }

  return options;
}

async function setUri() {
  const options = parseArgs();

  if (!options.agentId || !options.uri) {
    console.log('TRC-8004 Multi-Chain Set URI');
    console.log('');
    console.log('Usage:');
    console.log('  node set-uri.js --agent-id <id> --uri <uri> [options]');
    console.log('');
    console.log('Required:');
    console.log('  --agent-id <id>      Agent ID to update');
    console.log('  --uri <uri>          New metadata URI (IPFS hash or URL)');
    console.log('');
    console.log('Optional:');
    console.log('  --chain <name>       Chain: tron, bsc (default: tron)');
    console.log('  --network <name>     Network name (default: nile)');
    console.log('');
    console.log('Environment:');
    console.log('  TRON_PRIVATE_KEY     Your wallet private key (required)');
    console.log('');
    console.log('Examples:');
    console.log('  # Update URI on TRON');
    console.log('  export TRON_PRIVATE_KEY="your_key"');
    console.log('  node set-uri.js --agent-id 1 --uri "ipfs://QmNewHash" --chain tron --network nile');
    console.log('');
    console.log('  # Update URI on BSC');
    console.log('  node set-uri.js --agent-id 1 --uri "ipfs://QmNewHash" --chain bsc --network testnet');
    console.log('');
    console.log('Note: Only the agent owner can update the URI');
    process.exit(0);
  }

  // Validate chain
  if (!contractsConfig.chains[options.chain]) {
    console.error(`❌ Invalid chain: ${options.chain}`);
    console.error(`Available chains: ${Object.keys(contractsConfig.chains).join(', ')}`);
    process.exit(1);
  }

  const chainConfig = contractsConfig.chains[options.chain];
  
  // Validate network
  if (!chainConfig.networks[options.network]) {
    console.error(`❌ Invalid network: ${options.network}`);
    console.error(`Available networks for ${options.chain}: ${Object.keys(chainConfig.networks).join(', ')}`);
    process.exit(1);
  }

  const networkConfig = chainConfig.networks[options.network];
  const contractAddress = networkConfig.contracts.identityRegistry;

  console.log(`🔗 Chain: ${chainConfig.name}`);
  console.log(`🌐 Network: ${networkConfig.name}`);
  console.log(`📝 Contract: ${contractAddress}`);
  console.log('');

  try {
    // Get private key
    const privateKey = getPrivateKeyOrExit();

    // Create chain client
    const client = await createClient({ ...networkConfig, type: chainConfig.type }, privateKey);
    const walletAddress = client.getAddress();
    
    console.log(`👛 Wallet: ${walletAddress}`);
    console.log(`📋 Agent ID: ${options.agentId}`);
    console.log(`🔗 New URI: ${options.uri}`);
    console.log('');

    // Get ABI
    let abi = getAbi(chainConfig, 'identityRegistry', 'write');

    // Get contract instance
    const contract = await client.getContract(abi, contractAddress);

    // Verify ownership
    console.log('🔍 Verifying ownership...');
    const owner = await client.callMethod(contract, 'ownerOf', options.agentId);
    
    if (owner.toLowerCase() !== walletAddress.toLowerCase()) {
      console.error('');
      console.error(`❌ Error: You are not the owner of agent ${options.agentId}`);
      console.error(`   Owner: ${owner}`);
      console.error(`   Your wallet: ${walletAddress}`);
      process.exit(1);
    }

    // Update URI
    console.log('📤 Updating URI...');
    
    const tx = await client.sendTransaction(
      contract,
      'setAgentURI',
      { feeLimit: 1000000000, value: 0 },
      options.agentId,
      options.uri
    );

    console.log('');
    console.log('✅ URI updated successfully!');
    console.log('');
    console.log(`📋 Transaction: ${tx}`);
    console.log(`🔍 View on explorer: ${networkConfig.explorer}/#/transaction/${tx}`);
    console.log('');

    // Wait for confirmation
    console.log('⏳ Waiting for confirmation...');
    await sleep(3000);

    console.log('');
    console.log('Next steps:');
    console.log(`  Query agent: node scripts/query.js agent ${options.agentId} --chain ${options.chain} --network ${options.network}`);

  } catch (error) {
    displayError(error, 'Set URI');
    process.exit(1);
  }
}

setUri();
```

### scripts/utils.js

```javascript
#!/usr/bin/env node

/**
 * TRC-8004 Utility Functions
 * Common utilities for all scripts
 */

const fs = require('fs');
const path = require('path');
const os = require('os');

/**
 * Load private key with priority:
 * 1. Environment variable TRON_PRIVATE_KEY
 * 2. Environment variable PRIVATE_KEY
 * 3. File ~/.clawdbot/wallets/.deployer_pk
 * 4. Return null if not found
 */
function loadPrivateKey() {
  // Priority 1: TRON_PRIVATE_KEY environment variable
  if (process.env.TRON_PRIVATE_KEY) {
    return process.env.TRON_PRIVATE_KEY;
  }

  // Priority 2: PRIVATE_KEY environment variable
  if (process.env.PRIVATE_KEY) {
    return process.env.PRIVATE_KEY;
  }

  // Priority 3: File ~/.clawdbot/wallets/.deployer_pk
  const pkFile = path.join(os.homedir(), '.clawdbot', 'wallets', '.deployer_pk');
  if (fs.existsSync(pkFile)) {
    try {
      const privateKey = fs.readFileSync(pkFile, 'utf8').trim();
      if (privateKey) {
        return privateKey;
      }
    } catch (error) {
      // File exists but can't read, continue to return null
    }
  }

  return null;
}

/**
 * Get private key or exit with error message
 */
function getPrivateKeyOrExit() {
  const privateKey = loadPrivateKey();
  
  if (!privateKey) {
    console.error('❌ Error: No private key found');
    console.error('');
    console.error('Set your private key using one of these methods:');
    console.error('');
    console.error('1. Environment variable (recommended):');
    console.error('   export TRON_PRIVATE_KEY="your_private_key_here"');
    console.error('   export PRIVATE_KEY="your_private_key_here"');
    console.error('');
    console.error('2. File storage:');
    console.error('   mkdir -p ~/.clawdbot/wallets');
    console.error('   echo "your_private_key_here" > ~/.clawdbot/wallets/.deployer_pk');
    console.error('   chmod 600 ~/.clawdbot/wallets/.deployer_pk');
    console.error('');
    process.exit(1);
  }

  return privateKey;
}

/**
 * Format address for display (shorten if needed)
 */
function formatAddress(address, short = false) {
  if (!address) return '(not set)';
  if (short && address.length > 10) {
    return `${address.slice(0, 6)}...${address.slice(-4)}`;
  }
  return address;
}

/**
 * Format TRX amount from Sun
 */
function formatTRX(sun) {
  return (parseInt(sun) / 1e6).toFixed(6);
}

/**
 * Sleep for specified milliseconds
 */
function sleep(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Validate network name
 */
function validateNetwork(network, availableNetworks) {
  if (!availableNetworks[network]) {
    console.error(`❌ Invalid network: ${network}`);
    console.error(`Available networks: ${Object.keys(availableNetworks).join(', ')}`);
    process.exit(1);
  }
}

/**
 * Display transaction result
 */
function displayTxResult(tx, networkConfig, action = 'Transaction') {
  console.log('');
  console.log(`✅ ${action} successful!`);
  console.log('');
  console.log(`📋 Transaction: ${tx}`);
  console.log(`🔍 View on explorer: ${networkConfig.explorer}/#/transaction/${tx}`);
  console.log('');
}

/**
 * Display error
 */
function displayError(error, context = 'Operation') {
  console.error('');
  console.error(`❌ ${context} failed:`, error.message);
  if (error.error) {
    console.error('   Details:', error.error);
  }
  console.error('');
}

module.exports = {
  loadPrivateKey,
  getPrivateKeyOrExit,
  formatAddress,
  formatTRX,
  sleep,
  validateNetwork,
  displayTxResult,
  displayError
};
```

### templates/registration.json

```json
{
  "type": "https://eips.ethereum.org/EIPS/eip-8004#registration-v1",
  "name": "your-agent-name",
  "description": "A brief description of what your agent does on TRON network...",
  "image": "ipfs://QmYourImageHash",
  "services": [
    {
      "name": "A2A",
      "endpoint": "https://your-agent.example/.well-known/agent-card.json",
      "version": "0.3.0"
    },
    {
      "name": "MCP",
      "endpoint": "https://mcp.your-agent.example/",
      "version": "2025-06-18"
    },
    {
      "name": "web",
      "endpoint": "https://github.com/your-org/your-agent"
    }
  ],
  "registrations": [
    {
      "agentRegistry": "tron:728126428:TFLvivMdKsk6v2GrwyD2apEr9dU1w7p7Fy",
      "agentId": "YOUR_AGENT_ID"
    }
  ],
  "supportedTrust": ["reputation"],
  "active": true
}
```

