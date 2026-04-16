---
name: polygon-pos-dev
description: Comprehensive guide for Polygon PoS blockchain development. Use when deploying smart contracts to Polygon, testing on Amoy testnet, getting test tokens from faucets, or verifying contracts on Polygonscan. Supports Foundry framework with deployment scripts and testing strategies.
---

# Polygon PoS Development

End-to-end guide for developing and deploying smart contracts on Polygon PoS blockchain using Foundry.

## Overview

Polygon PoS is an EVM-compatible Proof-of-Stake sidechain for Ethereum with:
- Low transaction costs (fraction of a cent)
- Fast block times (~2 seconds)
- High throughput (65,000+ TPS theoretical)
- Full Ethereum tooling compatibility
- POL token for gas fees

**Default Network**: Amoy Testnet (Chain ID: 80002) - Use for all testing before mainnet.

---

## 🚀 Quick Navigation

**For Agents/Fast Deployment**: Jump to [Quick Start Path](#quick-start-path) (5-10 min)

**For Production/Thorough Testing**: Jump to [Complete Development Path](#complete-development-path) (30-60 min)

**For Reference**: See sections below for [Network Configuration](#network-configuration), [Faucets](#getting-testnet-tokens), [Troubleshooting](#troubleshooting)

---

## Two Development Paths

Choose based on your needs:

| Aspect | Quick Start Path | Complete Development Path |
|--------|------------------|---------------------------|
| **Time** | 5-10 minutes | 30-60 minutes |
| **Best for** | Prototypes, demos, simple contracts | Production, complex systems, mainnet |
| **Testing** | Basic compilation check | Unit tests, integration tests, fork tests |
| **Scripts Used** | None (direct forge commands) | Direct forge commands with all options |
| **Documentation** | Minimal | Full reference guides |
| **Verification** | Automatic during deploy | Multiple methods with troubleshooting |
| **Agent-Friendly** | ✅ Optimized for speed | ⚠️ Comprehensive but slower |

### Path 1: Quick Start (Minimal Time - Agent-Friendly)
**Best for**: Fast deployment, simple contracts, prototyping
**Time**: 5-10 minutes
**What you get**: Contract deployed and verified on testnet

Skip to [Quick Start Path](#quick-start-path) below.

### Path 2: Complete Guide (Full Development Workflow)
**Best for**: Production contracts, complex systems, thorough testing
**Time**: 30-60 minutes
**What you get**: Fully tested, optimized, and production-ready deployment

Skip to [Complete Development Path](#complete-development-path) below.

---

## Quick Start Path

**Goal**: Deploy a contract to Polygon Amoy testnet in minimal steps.

### Prerequisites

- Foundry installed: `curl -L https://foundry.paradigm.xyz | bash && foundryup`
- Wallet with private key
- Polygonscan API key (get from https://polygonscan.com/myapikey)

### Step 1: Create Project (30 seconds)

```bash
forge init my-polygon-project
cd my-polygon-project
```

### Step 2: Configure Environment (1 minute)

Create `.env` file:
```bash
PRIVATE_KEY=your_private_key_without_0x_prefix
```

### Step 3: Get Testnet Tokens (2 minutes)

Visit: https://www.alchemy.com/faucets/polygon-amoy
- Paste your wallet address
- Claim 0.2-0.5 POL (no signup needed)

### Step 4: Deploy (1 minute)

```bash
# Deploy to Amoy testnet
forge script script/Counter.s.sol:CounterScript \
    --rpc-url https://rpc-amoy.polygon.technology \
    --private-key $PRIVATE_KEY \
    --broadcast
```

**Done!** Your contract is deployed and verified on Amoy testnet.

View at: `https://amoy.polygonscan.com/address/YOUR_CONTRACT_ADDRESS`

---

## Complete Development Path

**Goal**: Production-ready deployment with comprehensive testing and optimization.

### Phase 1: Setup (5 minutes)

1. **Install Foundry**:
```bash
curl -L https://foundry.paradigm.xyz | bash
foundryup
```

2. **Initialize Project**:
```bash
forge init my-polygon-project
cd my-polygon-project
```

3. **Configure for Polygon**:

Update `foundry.toml` with Polygon settings:
```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc_version = "0.8.24"
optimizer = true
optimizer_runs = 200

[rpc_endpoints]
amoy = "https://rpc-amoy.polygon.technology"
polygon = "https://polygon-rpc.com"

[etherscan]
amoy = { key = "${POLYGONSCAN_API_KEY}", url = "https://api-amoy.polygonscan.com/api" }
polygon = { key = "${POLYGONSCAN_API_KEY}", url = "https://api.polygonscan.com/api" }
```

4. **Setup Environment**:

Create `.env` file:
```bash
PRIVATE_KEY=your_private_key
WALLET_ADDRESS=0xYourAddress
POLYGONSCAN_API_KEY=your_api_key
```

### Phase 2: Write & Test Contracts (10-20 minutes)

1. **Write Contract** (or use `assets/sample-contracts/HelloWorld.sol` as template)

2. **Write Tests**:
```solidity
// test/MyContract.t.sol
import "forge-std/Test.sol";
import "../src/MyContract.sol";

contract MyContractTest is Test {
    MyContract public myContract;
    
    function setUp() public {
        myContract = new MyContract();
    }
    
    function testDeployment() public {
        assertEq(myContract.owner(), address(this));
    }
}
```

3. **Run Tests**:
```bash
forge test -vvv                    # Run tests
forge test --gas-report            # Check gas usage
forge coverage                     # Check coverage
```

4. **Fork Testing** (optional):
```bash
# Test against real Polygon state
forge test --fork-url https://polygon-rpc.com
```

See `references/testing-strategies.md` for comprehensive testing patterns.

### Phase 3: Get Testnet Tokens (2-5 minutes)

Visit one of these faucets:

**Alchemy** (recommended - no auth): https://www.alchemy.com/faucets/polygon-amoy
**QuickNode**: https://faucet.quicknode.com/polygon/amoy
**GetBlock**: https://getblock.io/faucet/matic-amoy/
**Chainlink**: https://faucets.chain.link/polygon-amoy
**LearnWeb3**: https://learnweb3.io/faucets/polygon_amoy/

### Phase 4: Deploy to Testnet (2-5 minutes)
```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

Create a deployment script in `script/Deploy.s.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Script.sol";
import "../src/YourContract.sol";

contract DeployScript is Script {
    function run() external {
        uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");
        
        vm.startBroadcast(deployerPrivateKey);
        
        // Deploy your contract
        YourContract yourContract = new YourContract();
        
        vm.stopBroadcast();
        
        console.log("Contract deployed to:", address(yourContract));
    }
}
```

See `references/foundry-deployment.md` for advanced deployment patterns.

### Phase 5: Verify Contract (1-2 minutes)

If not verified during deployment:
```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

See `references/contract-verification.md` for troubleshooting verification issues.

### Phase 6: Test on Testnet (5-10 minutes)

1. **View on Explorer**: https://amoy.polygonscan.com/address/CONTRACT_ADDRESS
2. **Interact with Contract**: Use cast or web interface
3. **Test All Functions**: Verify behavior matches expectations
4. **Monitor Gas Costs**: Check if optimization needed

### Phase 7: Deploy to Mainnet (5 minutes)

**⚠️ IMPORTANT: Complete mainnet deployment checklist first!**

See [Mainnet Deployment Checklist](#mainnet-deployment-checklist) below.

```bash
forge script script/Deploy.s.sol \
    --rpc-url polygon \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

**End of Complete Development Path** ✅

## Network Configuration

### Amoy Testnet (Recommended for Testing)

| Property | Value |
|----------|-------|
| Network Name | Polygon Amoy |
| Chain ID | 80002 |
| Currency | POL |
| RPC URL | https://rpc-amoy.polygon.technology |
| WebSocket | wss://polygon-amoy.drpc.org |
| Explorer | https://amoy.polygonscan.com |
| Faucets | Multiple (see below) |

### Polygon Mainnet

| Property | Value |
|----------|-------|
| Network Name | Polygon |
| Chain ID | 137 |
| Currency | POL |
| RPC URL | https://polygon-rpc.com |
| WebSocket | wss://polygon.drpc.org |
| Explorer | https://polygonscan.com |

## Getting Testnet Tokens

Multiple faucets available for Amoy testnet POL tokens.

### Quick Access

Run the faucet helper script:
```bash
./scripts/get-testnet-tokens.sh
```

### Available Faucets

**Alchemy Faucet** (Recommended - No auth required)
- URL: https://www.alchemy.com/faucets/polygon-amoy
- Amount: 0.5 POL/day (with account), 0.2 POL/day (without)
- Requirements: None

**QuickNode Faucet**
- URL: https://faucet.quicknode.com/polygon/amoy
- Amount: 0.1 POL/day (2x with tweet)
- Requirements: Connect wallet

**GetBlock Faucet**
- URL: https://getblock.io/faucet/matic-amoy/
- Amount: 0.1 POL/day
- Requirements: Login

**Chainlink Faucet**
- URL: https://faucets.chain.link/polygon-amoy
- Amount: 0.1 POL/day
- Requirements: GitHub auth

**LearnWeb3 Faucet**
- URL: https://learnweb3.io/faucets/polygon_amoy/
- Amount: 0.1 POL/day
- Requirements: GitHub auth

**Tips:**
- Most faucets limit to 1 request per 24 hours
- If rate-limited, try a different faucet
- Some offer bonus tokens for tweeting

## Deployment Workflow

### Environment Setup

Create `.env` file (see `assets/sample-contracts/.env.example`):
```bash
PRIVATE_KEY=your_private_key_here
WALLET_ADDRESS=0xYourAddress
POLYGONSCAN_API_KEY=your_api_key_here
```

Add to `.gitignore`:
```
.env
broadcast/
deployments/
```

### Deploy to Testnet

**Option 1: Use helper script** (recommended)
```bash
./scripts/deploy-foundry.sh
```

**Option 2: Manual deployment**
```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify
```

**Option 3: Deploy without verification**
```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast
```

### Deploy to Mainnet

**⚠️ IMPORTANT: Test thoroughly on Amoy first!**

```bash
# Use deployment script and select mainnet option
./scripts/deploy-foundry.sh
```

For detailed deployment patterns, see `references/foundry-deployment.md`.

## Testing Strategies

### Local Testing

Write tests in `test/` directory:
```solidity
// test/MyContract.t.sol
import "forge-std/Test.sol";
import "../src/MyContract.sol";

contract MyContractTest is Test {
    MyContract public myContract;
    
    function setUp() public {
        myContract = new MyContract();
    }
    
    function testFunction() public {
        // Test logic
    }
}
```

Run tests:
```bash
forge test              # Run all tests
forge test -vvv         # Verbose output
forge test --gas-report # Show gas usage
```

### Fork Testing

Test against real Polygon state:
```bash
forge test --fork-url https://polygon-rpc.com
```

### Testnet Testing

Deploy to Amoy and test with real transactions. See `references/testing-strategies.md` for comprehensive testing patterns.

## Contract Verification

Verification makes your contract code public and trustworthy.

### During Deployment (Recommended)

```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

### After Deployment

**Option 1: Use helper script**
```bash
./scripts/verify-contract.sh
```

**Option 2: Manual verification**
```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --verifier-url https://api-amoy.polygonscan.com/api
```

### With Constructor Arguments

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --constructor-args $(cast abi-encode "constructor(address,uint256)" 0x123... 1000)
```

For troubleshooting verification issues, see `references/contract-verification.md`.

## Common Workflows

### Which Path Should I Use?

**Use Quick Start Path when**:
- You need fast deployment (prototyping, demos)
- Contract is simple and low-risk
- You're an AI agent with limited time
- Testing is minimal or done elsewhere

**Use Complete Development Path when**:
- Deploying to mainnet
- Contract handles real value
- Complex logic requiring thorough testing
- Team collaboration and code review needed
- Security is critical

### Mainnet Deployment Checklist

Before deploying to mainnet:
- [ ] All tests passing (`forge test`)
- [ ] Deployed and tested on Amoy testnet
- [ ] Contract verified on Amoy
- [ ] Security review completed
- [ ] Gas optimization done
- [ ] Documentation complete
- [ ] Constructor arguments double-checked
- [ ] Sufficient POL in wallet for gas
- [ ] Deployment script tested
- [ ] Team notified of deployment

## Sample Contract Pattern

Example smart contract structure for Polygon:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

contract HelloWorld {
    address public owner;
    string public message;
    uint256 public updateCount;
    
    event MessageUpdated(address indexed updater, string newMessage);
    
    error NotOwner();
    error EmptyMessage();
    
    constructor(string memory initialMessage) {
        owner = msg.sender;
        message = initialMessage;
    }
    
    modifier onlyOwner() {
        if (msg.sender != owner) revert NotOwner();
        _;
    }
    
    function setMessage(string calldata newMessage) external {
        if (bytes(newMessage).length == 0) revert EmptyMessage();
        message = newMessage;
        updateCount++;
        emit MessageUpdated(msg.sender, newMessage);
    }
}
```

**Key patterns:**
- Use custom errors instead of require strings (gas-efficient)
- Emit events for important state changes
- Use modifiers for access control
- Optimize for Polygon's low gas costs

## Safety Rules

1. **Test First**: Always test on Amoy before mainnet
2. **Never Commit Keys**: Add .env to .gitignore
3. **Verify Contracts**: Always verify for transparency
4. **Check Network**: Double-check chain ID before deployment
5. **Sufficient Balance**: Ensure enough POL for gas
6. **Save Addresses**: Document deployed contract addresses
7. **Audit Code**: Security review before mainnet
8. **Use Scripts**: Automate deployments to reduce errors
9. **Backup Keys**: Securely backup private keys
10. **Test Verification**: Verify contracts on testnet first

## Troubleshooting

### Insufficient Funds for Gas

**Error**: `insufficient funds for gas * price + value`

**Solution**: Get testnet POL from faucets (run `./scripts/get-testnet-tokens.sh`)

### Contract Not Found

**Error**: `src/MyContract.sol:MyContract not found`

**Solution**: Check file path and contract name match exactly

### RPC Connection Issues

**Error**: `failed to get chain id`

**Solution**: 
- Check internet connection
- Try alternative RPC URL
- Use dedicated RPC provider (Alchemy, QuickNode)

### Verification Failed

**Error**: `bytecode does not match`

**Solution**:
- Wait 1-2 minutes for contract to be indexed
- Check constructor arguments are correct
- Verify compiler settings match deployment

### Gas Estimation Failed

**Error**: `gas estimation failed`

**Solution**:
- Check contract logic for reverts
- Ensure sufficient balance
- Check function parameters

## Resources

**Foundry Documentation**
- Book: https://book.getfoundry.sh/
- GitHub: https://github.com/foundry-rs/foundry

**Polygon Documentation**
- Docs: https://docs.polygon.technology/
- Gas Station: https://gasstation.polygon.technology/
- Faucets: https://faucet.polygon.technology/

**Block Explorers**
- Amoy: https://amoy.polygonscan.com
- Mainnet: https://polygonscan.com

**RPC Providers**
- Alchemy: https://www.alchemy.com/
- QuickNode: https://www.quicknode.com/
- Infura: https://infura.io/

**Community**
- Discord: https://discord.com/invite/0xPolygonCommunity
- Telegram: https://t.me/polygonhq

## Reference Files

For detailed information:
- `references/foundry-deployment.md` - Complete deployment guide
- `references/testing-strategies.md` - Testing best practices
- `references/contract-verification.md` - Verification troubleshooting

## Scripts


## [Additional Markdown]

### references/contract-verification.md

# Contract Verification on Polygonscan

Complete guide for verifying smart contracts on Polygonscan (Amoy testnet and Polygon mainnet).

## Why Verify Contracts

**Transparency**: Users can read your contract code before interacting.

**Trust**: Verified contracts show you have nothing to hide.

**Integration**: Many dApps and tools require verified contracts.

**Debugging**: Easier to debug transactions on block explorers.

**Standards**: Required for token listings and DEX integration.

## Prerequisites

### Get Polygonscan API Key

1. Visit https://polygonscan.com/register (or https://amoy.polygonscan.com for testnet)
2. Create account
3. Navigate to API Keys section
4. Generate new API key
5. Add to `.env`:

```bash
POLYGONSCAN_API_KEY=your_api_key_here
```

### Verify Foundry Setup

```bash
forge --version
```

## Verification Methods

### Method 1: Verify During Deployment (Recommended)

Deploy and verify in one command:

```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

This is the easiest method - verification happens automatically after deployment.

### Method 2: Verify After Deployment

Using helper script:
```bash
./scripts/verify-contract.sh
```

Or manually:

**Without Constructor Arguments:**
```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --verifier-url https://api-amoy.polygonscan.com/api
```

**With Constructor Arguments:**
```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --verifier-url https://api-amoy.polygonscan.com/api \
    --constructor-args $(cast abi-encode "constructor(address,uint256)" 0x1234... 1000000)
```

### Method 3: Manual Verification via UI

1. Go to contract page: `https://amoy.polygonscan.com/address/CONTRACT_ADDRESS`
2. Click "Contract" tab
3. Click "Verify and Publish"
4. Select verification method
5. Fill in details

## Network-Specific Configuration

### Amoy Testnet

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --verifier-url https://api-amoy.polygonscan.com/api
```

Explorer: https://amoy.polygonscan.com

### Polygon Mainnet

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 137 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --verifier-url https://api.polygonscan.com/api
```

Explorer: https://polygonscan.com

## Handling Constructor Arguments

### Simple Arguments

Encode with cast:
```bash
cast abi-encode "constructor(address,uint256)" 0x1234... 1000000
```

Use output with `--constructor-args`.

### Complex Arguments

For structs or arrays:

```solidity
// Contract constructor
constructor(
    address _owner,
    uint256[] memory _values,
    Config memory _config
) { ... }
```

Encode:
```bash
cast abi-encode \
    "constructor(address,uint256[],tuple(uint256,bool))" \
    0x1234... \
    "[100,200,300]" \
    "(1000,true)"
```

### Get Constructor Args from Deployment

From broadcast file:
```bash
cat broadcast/Deploy.s.sol/80002/run-latest.json | jq '.transactions[0].arguments'
```

## Multi-File Contracts

Foundry automatically handles imports - no need to flatten.

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --watch
```

The `--watch` flag polls until verification completes.

## Verification with Libraries

If your contract uses libraries:

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --libraries src/MyLibrary.sol:MyLibrary:LIBRARY_ADDRESS
```

Multiple libraries:
```bash
--libraries \
    src/LibA.sol:LibA:0x123... \
    src/LibB.sol:LibB:0x456...
```

## Verification Status

### Check Via CLI

```bash
forge verify-check \
    VERIFICATION_GUID \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

### Check Via Browser

Visit:
```
https://amoy.polygonscan.com/address/CONTRACT_ADDRESS#code
```

Status will show:
- ✅ "Contract Source Code Verified"
- ⏳ "Pending in queue"
- ❌ "Verification failed"

## Advanced Verification

### Via IR Compilation

If you used `via_ir = true` in foundry.toml:

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --via-ir
```

### Specific Compiler Version

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --compiler-version v0.8.24+commit.e11b9ed9
```

### Custom Optimizer Runs

```bash
forge verify-contract \
    CONTRACT_ADDRESS \
    src/MyContract.sol:MyContract \
    --chain-id 80002 \
    --etherscan-api-key $POLYGONSCAN_API_KEY \
    --num-of-optimizations 200
```

## Troubleshooting

### Error: "Contract not yet indexed"

**Solution**: Wait 1-5 minutes after deployment for the contract to be indexed by Polygonscan.

### Error: "Bytecode does not match"

**Causes**:
- Constructor arguments incorrect
- Compiler version mismatch
- Optimizer settings mismatch
- Using wrong contract source

**Solutions**:
1. Verify compiler settings match foundry.toml
2. Check constructor arguments are ABI-encoded correctly
3. Ensure you're verifying the right contract file
4. Check optimizer runs match deployment

### Error: "Already verified"

Contract already verified. Visit explorer to see.

### Error: "Rate limit exceeded"

**Solution**: Wait a few minutes between verification attempts. Free API keys have rate limits.

### Error: "Invalid API key"

**Solution**: 
- Check `.env` file has correct API key
- Ensure no extra spaces in API key
- Verify API key is for the correct network (testnet vs mainnet)

### Constructor Arguments Not Working

Get the exact arguments from deployment:

```bash
# From broadcast file
cast to-hex $(cast abi-encode "constructor(...)" args)

# Or extract from transaction
cast run TX_HASH --rpc-url amoy
```

## Verification Best Practices

1. **Verify Immediately**: Verify right after deployment while settings are fresh
2. **Save Verification Info**: Keep verification GUID for tracking
3. **Use --watch**: Add `--watch` flag to wait for verification to complete
4. **Document Constructor Args**: Save constructor arguments in deployment logs
5. **Test on Testnet First**: Verify process on Amoy before mainnet
6. **Use Scripts**: Automate verification with deployment scripts
7. **Keep Config**: Maintain consistent foundry.toml settings

## Verification Checklist

Before verifying:
- [ ] Contract deployed successfully
- [ ] Have contract address
- [ ] Have Polygonscan API key in .env
- [ ] Know compiler version used
- [ ] Have constructor arguments (if any)
- [ ] Know optimizer settings used
- [ ] Contract has been indexed (wait 1-2 minutes)

## Batch Verification

Verify multiple contracts:

```bash
#!/bin/bash
contracts=(
    "0x1234:MyContractA"
    "0x5678:MyContractB"
    "0xabcd:MyContractC"
)

for contract in "${contracts[@]}"; do
    IFS=':' read -r address name <<< "$contract"
    
    forge verify-contract \
        $address \
        src/$name.sol:$name \
        --chain-id 80002 \
        --etherscan-api-key $POLYGONSCAN_API_KEY
    
    sleep 10  # Rate limit protection
done
```

## Alternative: Hardhat Verification

If using Hardhat alongside Foundry:

```bash
npx hardhat verify --network polygonAmoy CONTRACT_ADDRESS "Constructor Arg 1" "Constructor Arg 2"
```

## Resources

- Foundry Verification Docs: https://book.getfoundry.sh/reference/forge/forge-verify-contract
- Polygonscan API: https://docs.polygonscan.com/
- Block Explorer:
  - Testnet: https://amoy.polygonscan.com
  - Mainnet: https://polygonscan.com

### references/foundry-deployment.md

# Foundry Deployment Guide for Polygon PoS

Comprehensive guide for deploying smart contracts to Polygon PoS using Foundry.

## Installation and Setup

### Install Foundry

```bash
curl -L https://foundry.paradigm.xyz | bash
foundryup
```

Verify installation:
```bash
forge --version
cast --version
```

### Initialize New Project

```bash
forge init my-project
cd my-project
```

This creates:
- `src/` - Smart contracts
- `test/` - Test files
- `script/` - Deployment scripts
- `lib/` - Dependencies
- `foundry.toml` - Configuration

## Project Configuration

### foundry.toml for Polygon

Create or update `foundry.toml`:

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc_version = "0.8.24"
optimizer = true
optimizer_runs = 200
via_ir = false

[rpc_endpoints]
amoy = "https://rpc-amoy.polygon.technology"
polygon = "https://polygon-rpc.com"

[etherscan]
amoy = { key = "${POLYGONSCAN_API_KEY}", url = "https://api-amoy.polygonscan.com/api" }
polygon = { key = "${POLYGONSCAN_API_KEY}", url = "https://api.polygonscan.com/api" }

# Amoy testnet profile
[profile.amoy]
eth_rpc_url = "https://rpc-amoy.polygon.technology"
etherscan_api_key = "${POLYGONSCAN_API_KEY}"

# Polygon mainnet profile
[profile.polygon]
eth_rpc_url = "https://polygon-rpc.com"
etherscan_api_key = "${POLYGONSCAN_API_KEY}"
```

### Environment Variables

Create `.env` file (never commit this):

```bash
PRIVATE_KEY=your_private_key_here
POLYGONSCAN_API_KEY=your_polygonscan_api_key
WALLET_ADDRESS=your_wallet_address

# RPC URLs (optional - can use foundry.toml)
AMOY_RPC_URL=https://rpc-amoy.polygon.technology
POLYGON_RPC_URL=https://polygon-rpc.com
```

Add to `.gitignore`:
```
.env
broadcast/
deployments/
```

## Writing Deployment Scripts

### Basic Deployment Script

Create `script/Deploy.s.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Script.sol";
import "../src/MyContract.sol";

contract DeployScript is Script {
    function run() external {
        uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");
        
        vm.startBroadcast(deployerPrivateKey);
        
        MyContract myContract = new MyContract();
        
        vm.stopBroadcast();
        
        console.log("MyContract deployed to:", address(myContract));
    }
}
```

### Deployment with Constructor Arguments

```solidity
contract DeployScript is Script {
    function run() external {
        uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");
        
        // Constructor arguments
        address owner = vm.envAddress("WALLET_ADDRESS");
        uint256 initialSupply = 1_000_000 * 10**18;
        
        vm.startBroadcast(deployerPrivateKey);
        
        MyToken token = new MyToken(owner, initialSupply);
        
        vm.stopBroadcast();
        
        console.log("Token deployed to:", address(token));
        console.log("Owner:", owner);
        console.log("Initial supply:", initialSupply);
    }
}
```

### Multi-Contract Deployment

```solidity
contract DeployScript is Script {
    function run() external {
        uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");
        
        vm.startBroadcast(deployerPrivateKey);
        
        // Deploy in order
        TokenA tokenA = new TokenA();
        console.log("TokenA:", address(tokenA));
        
        TokenB tokenB = new TokenB();
        console.log("TokenB:", address(tokenB));
        
        // Deploy contract that depends on others
        Exchange exchange = new Exchange(
            address(tokenA),
            address(tokenB)
        );
        console.log("Exchange:", address(exchange));
        
        vm.stopBroadcast();
    }
}
```

## Deployment Process

### 1. Compile Contracts

```bash
forge build
```

Check for errors and warnings.

### 2. Dry Run (Simulation)

Test deployment without broadcasting:

```bash
forge script script/Deploy.s.sol --rpc-url amoy
```

### 3. Deploy to Testnet

```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast
```

Or using the helper script:
```bash
./scripts/deploy-foundry.sh
```

### 4. Deploy with Verification

Deploy and verify in one command:

```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

### 5. Deploy to Mainnet

**IMPORTANT: Test thoroughly on Amoy first!**

```bash
forge script script/Deploy.s.sol \
    --rpc-url polygon \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --verify \
    --etherscan-api-key $POLYGONSCAN_API_KEY
```

## Gas Optimization

### Optimizer Settings

For Polygon (cheap gas), balance between deployment and runtime:

```toml
[profile.default]
optimizer = true
optimizer_runs = 200  # Standard

[profile.production]
optimizer = true
optimizer_runs = 1000  # More runtime optimization
```

### Gas Estimation

Check gas before deployment:

```bash
forge test --gas-report
```

### Priority Fee

For faster transactions on mainnet:

```bash
forge script script/Deploy.s.sol \
    --rpc-url polygon \
    --private-key $PRIVATE_KEY \
    --broadcast \
    --priority-gas-price 50  # in gwei
```

## Deployment Tracking

### Save Deployment Info

Foundry saves broadcasts to `broadcast/` directory:
- Transaction details
- Contract addresses
- ABI

### Manual Tracking

Create `deployments/` directory:

```bash
mkdir deployments
echo "MyContract=0xABCD..." > deployments/amoy.txt
```

Or use JSON:

```json
{
  "network": "amoy",
  "chainId": 80002,
  "contracts": {
    "MyContract": "0xABCD...",
    "MyToken": "0xDEF..."
  },
  "timestamp": "2026-02-05T10:30:00Z"
}
```

## Advanced Features

### Deploy from Specific Account

```solidity
// Use different account than PRIVATE_KEY
address deployer = 0x1234...;
vm.startBroadcast(deployer);
```

### Conditional Deployment

```solidity
function run() external {
    uint256 deployerPrivateKey = vm.envUint("PRIVATE_KEY");
    uint256 chainId = block.chainid;
    
    vm.startBroadcast(deployerPrivateKey);
    
    if (chainId == 80002) {
        // Amoy testnet specific
        MyContract myContract = new MyContract(true); // debug mode
    } else if (chainId == 137) {
        // Mainnet specific
        MyContract myContract = new MyContract(false); // production
    }
    
    vm.stopBroadcast();
}
```

### Using Create2 for Deterministic Addresses

```solidity
bytes32 salt = keccak256("my-salt");
MyContract myContract = new MyContract{salt: salt}();
```

## Troubleshooting

### Insufficient Funds

```
Error: insufficient funds for gas * price + value
```

Get testnet tokens from faucets (see `scripts/get-testnet-tokens.sh`).

### Nonce Issues

```
Error: nonce too low
```

Reset nonce or wait for pending transactions to complete.

### RPC Rate Limiting

Use dedicated RPC provider:
- Alchemy: https://www.alchemy.com/
- QuickNode: https://www.quicknode.com/
- Infura: https://infura.io/

### Verification Failed

- Wait a few minutes for contract to be indexed
- Check constructor arguments are ABI-encoded correctly
- Ensure compilation settings match exactly

## Best Practices

1. **Test First**: Always deploy to Amoy before mainnet
2. **Use .env**: Never hardcode private keys
3. **Verify Contracts**: Always verify for transparency
4. **Gas Estimation**: Check gas costs before deployment
5. **Save Addresses**: Track deployed contract addresses
6. **Use Profiles**: Separate testnet/mainnet configs
7. **Incremental**: Deploy one contract at a time for complex systems
8. **Audit**: Get security audit before mainnet deployment

## Resources

- Foundry Book: https://book.getfoundry.sh/
- Polygon Docs: https://docs.polygon.technology/
- Foundry Scripts: https://book.getfoundry.sh/tutorials/solidity-scripting

### references/testing-strategies.md

# Testing Strategies for Polygon PoS

Comprehensive testing guide for smart contracts deploying to Polygon PoS.

## Testing Hierarchy

1. **Unit Tests** - Test individual functions (local)
2. **Integration Tests** - Test contract interactions (local/fork)
3. **Testnet Deployment** - Test on Amoy testnet (real network)
4. **Mainnet** - Production deployment

## Local Testing with Forge

### Writing Tests

Create test file `test/MyContract.t.sol`:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "forge-std/Test.sol";
import "../src/MyContract.sol";

contract MyContractTest is Test {
    MyContract public myContract;
    address public owner;
    address public user1;
    
    function setUp() public {
        owner = address(this);
        user1 = address(0x1);
        
        myContract = new MyContract();
    }
    
    function testInitialState() public {
        assertEq(myContract.owner(), owner);
    }
    
    function testSetValue() public {
        myContract.setValue(42);
        assertEq(myContract.getValue(), 42);
    }
    
    function testFailUnauthorized() public {
        vm.prank(user1); // Call as user1
        myContract.ownerOnlyFunction(); // Should fail
    }
    
    function testRevertWithMessage() public {
        vm.expectRevert("Not authorized");
        vm.prank(user1);
        myContract.ownerOnlyFunction();
    }
}
```

### Running Tests

Basic test run:
```bash
forge test
```

Verbose output:
```bash
forge test -vvv
```

Test specific contract:
```bash
forge test --match-contract MyContractTest
```

Test specific function:
```bash
forge test --match-test testSetValue
```

### Gas Reporting

```bash
forge test --gas-report
```

Output shows gas usage per function.

### Coverage

```bash
forge coverage
```

Generate detailed coverage report:
```bash
forge coverage --report lcov
```

## Advanced Testing Patterns

### Testing Events

```solidity
function testEventEmission() public {
    vm.expectEmit(true, true, false, true);
    emit ValueChanged(owner, 42);
    
    myContract.setValue(42);
}
```

### Testing Time-Dependent Logic

```solidity
function testTimelock() public {
    myContract.lock();
    
    // Fast forward 1 day
    vm.warp(block.timestamp + 1 days);
    
    myContract.unlock();
}
```

### Testing with Different Senders

```solidity
function testMultipleUsers() public {
    address alice = address(0x1);
    address bob = address(0x2);
    
    vm.prank(alice);
    myContract.deposit{value: 1 ether}();
    
    vm.prank(bob);
    myContract.deposit{value: 2 ether}();
    
    assertEq(myContract.balanceOf(alice), 1 ether);
    assertEq(myContract.balanceOf(bob), 2 ether);
}
```

### Fuzzing Tests

```solidity
function testFuzz_SetValue(uint256 x) public {
    // Forge will test with random values
    vm.assume(x < 1000000); // Add constraints
    
    myContract.setValue(x);
    assertEq(myContract.getValue(), x);
}
```

### Invariant Testing

```solidity
contract InvariantTest is Test {
    MyContract public myContract;
    
    function setUp() public {
        myContract = new MyContract();
    }
    
    function invariant_TotalSupplyNeverExceeds() public {
        assertLe(myContract.totalSupply(), 1000000 * 10**18);
    }
}
```

Run invariant tests:
```bash
forge test --match-contract InvariantTest
```

## Fork Testing

Test against mainnet state without deploying.

### Setup Fork

```solidity
contract ForkTest is Test {
    uint256 polygonFork;
    
    function setUp() public {
        polygonFork = vm.createFork("https://polygon-rpc.com");
        vm.selectFork(polygonFork);
    }
    
    function testOnFork() public {
        // Test against real Polygon state
        address usdcAddress = 0x2791Bca1f2de4661ED88A30C99A7a9449Aa84174;
        IERC20 usdc = IERC20(usdcAddress);
        
        uint256 balance = usdc.balanceOf(someAddress);
        console.log("USDC Balance:", balance);
    }
}
```

### Fork from Specific Block

```solidity
uint256 polygonFork = vm.createFork(
    "https://polygon-rpc.com",
    12345678  // block number
);
```

### Test Interactions with Real Contracts

```solidity
function testSwapOnUniswap() public {
    // Fork mainnet
    uint256 fork = vm.createFork("https://polygon-rpc.com");
    vm.selectFork(fork);
    
    // Interact with real Uniswap contracts
    IUniswapV2Router router = IUniswapV2Router(0x...");
    
    // Test your contract's interaction
    myContract.swapTokens(router, ...);
}
```

## Testnet Testing (Amoy)

### Prerequisites

1. Get testnet POL from faucets:
```bash
./scripts/get-testnet-tokens.sh
```

2. Configure `.env`:
```
PRIVATE_KEY=your_private_key
WALLET_ADDRESS=your_address
```

### Deploy to Testnet

```bash
forge script script/Deploy.s.sol \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY \
    --broadcast
```

Or use helper:
```bash
./scripts/deploy-foundry.sh
```

### Interact with Deployed Contract

Using cast:
```bash
# Read function
cast call CONTRACT_ADDRESS "getValue()" --rpc-url amoy

# Write function
cast send CONTRACT_ADDRESS \
    "setValue(uint256)" 42 \
    --rpc-url amoy \
    --private-key $PRIVATE_KEY
```

### Monitor Transactions

Check on Polygonscan:
```
https://amoy.polygonscan.com/tx/TX_HASH
```

### Test Checklist for Testnet

- [ ] Deploy contract successfully
- [ ] Verify contract on Polygonscan
- [ ] Test all write functions
- [ ] Test access control (owner vs user)
- [ ] Test edge cases (zero values, max values)
- [ ] Test error conditions
- [ ] Test event emission
- [ ] Monitor gas costs
- [ ] Test with multiple accounts
- [ ] Test contract upgrades (if applicable)

## Integration Testing

Test multiple contracts working together.

```solidity
contract IntegrationTest is Test {
    TokenA public tokenA;
    TokenB public tokenB;
    Exchange public exchange;
    
    address public user1;
    address public user2;
    
    function setUp() public {
        user1 = address(0x1);
        user2 = address(0x2);
        
        tokenA = new TokenA();
        tokenB = new TokenB();
        exchange = new Exchange(address(tokenA), address(tokenB));
        
        // Fund users
        tokenA.mint(user1, 1000 * 10**18);
        tokenB.mint(user2, 1000 * 10**18);
    }
    
    function testCompleteSwap() public {
        // User1 approves exchange
        vm.prank(user1);
        tokenA.approve(address(exchange), 100 * 10**18);
        
        // User2 approves exchange
        vm.prank(user2);
        tokenB.approve(address(exchange), 100 * 10**18);
        
        // Execute swap
        vm.prank(user1);
        exchange.swap(100 * 10**18);
        
        // Verify balances changed correctly
        assertEq(tokenA.balanceOf(user1), 900 * 10**18);
        assertEq(tokenB.balanceOf(user1), 100 * 10**18);
    }
}
```

## Gas Optimization Testing

### Compare Gas Usage

```solidity
function testGasComparison() public {
    uint256 gasBefore = gasleft();
    myContract.functionV1();
    uint256 gasUsedV1 = gasBefore - gasleft();
    
    gasBefore = gasleft();
    myContract.functionV2();
    uint256 gasUsedV2 = gasBefore - gasleft();
    
    console.log("V1 gas:", gasUsedV1);
    console.log("V2 gas:", gasUsedV2);
    assertLt(gasUsedV2, gasUsedV1, "V2 should use less gas");
}
```

### Gas Snapshots

Create baseline:
```bash
forge snapshot
```

Compare after changes:
```bash
forge snapshot --diff
```

## CI/CD Integration

### GitHub Actions Example

`.github/workflows/test.yml`:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
        with:
          submodules: recursive
      
      - name: Install Foundry
        uses: foundry-rs/foundry-toolchain@v1
      
      - name: Run tests
        run: forge test -vvv
      
      - name: Check coverage
        run: forge coverage
```

## Security Testing

### Slither Static Analysis

Install:
```bash
pip3 install slither-analyzer
```

Run:
```bash
slither .
```

### Mythril

```bash
docker run -v $(pwd):/tmp mythril/myth analyze /tmp/src/MyContract.sol
```

## Best Practices

1. **Test Coverage**: Aim for >90% code coverage
2. **Test Edge Cases**: Zero values, max values, overflows
3. **Test Access Control**: Ensure only authorized users can call functions
4. **Test Events**: Verify events are emitted correctly
5. **Gas Tests**: Monitor and optimize gas usage
6. **Fork Testing**: Test integrations with real contracts
7. **Testnet First**: Always test on Amoy before mainnet
8. **Regression Tests**: Add tests when bugs are found
9. **Fuzz Testing**: Use fuzzing for numeric inputs
10. **Integration Tests**: Test full user flows

## Troubleshooting

### Test Fails Locally But Passes in CI

- Check Foundry versions match
- Verify submodules are updated
- Check environment variables

### Fork Tests Fail

- RPC provider rate limiting (use dedicated provider)
- Block number changed (pin to specific block)
- Contract state changed (use older block)

### Gas Discrepancies

- Testnet vs mainnet gas prices differ
- Network congestion affects gas
- Use gas snapshots for consistent comparison

## Resources

- Foundry Testing: https://book.getfoundry.sh/forge/tests
- Forge Std: https://github.com/foundry-rs/forge-std
- Polygon Testnet: https://docs.polygon.technology/


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "akshatgada",
  "slug": "polygon-pos-dev",
  "displayName": "Polygon PoS Development",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770288151744,
    "commit": "https://github.com/clawdbot/skills/commit/035194a8b1d407b07d1fb12d2fc0f0867022daff"
  },
  "history": []
}
```

