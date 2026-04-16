---
name: ethereum-wingman
description: Ethereum development tutor and builder for Scaffold-ETH 2 projects. Triggers on "build", "create", "dApp", "smart contract", "Solidity", "DeFi", "Ethereum", "web3", or any blockchain development task. ALWAYS uses fork mode to test against real protocol state.
license: MIT
metadata:
  author: BuidlGuidl
  version: "2.0.0"
---

# Ethereum Wingman

Comprehensive Ethereum development guide for AI agents. Covers smart contract development, DeFi protocols, security best practices, and the SpeedRun Ethereum curriculum.

---

## AI AGENT INSTRUCTIONS - READ THIS FIRST

### Default Stack: Scaffold-ETH 2 with Fork Mode

When a user wants to BUILD any Ethereum project, follow these steps:

**Step 1: Create Project**

```bash
npx create-eth@latest
# Select: foundry (recommended), target chain, project name
```

**Step 2: Fix Polling Interval**

Edit `packages/nextjs/scaffold.config.ts` and change:
```typescript
pollingInterval: 30000,  // Default: 30 seconds (way too slow!)
```
to:
```typescript
pollingInterval: 3000,   // 3 seconds (much better for development)
```

**Step 3: Install & Fork a Live Network**

```bash
cd <project-name>
yarn install
yarn fork --network base  # or mainnet, arbitrum, optimism, polygon
```

**Step 4: Enable Auto Block Mining (REQUIRED!)**

```bash
# In a new terminal, enable interval mining (1 block/second)
cast rpc anvil_setIntervalMining 1
```

Without this, `block.timestamp` stays FROZEN and time-dependent logic breaks!

**Optional: Make it permanent** by editing `packages/foundry/package.json` to add `--block-time 1` to the fork script.

**Step 5: Deploy to Local Fork (FREE!)**

```bash
yarn deploy
```

**Step 6: Start Frontend**

```bash
yarn start
```

**Step 7: Test the Frontend**

After the frontend is running, open a browser and test the app:

1. **Navigate** to `http://localhost:3000`
2. **Take a snapshot** to get page elements (burner wallet address is in header)
3. **Click the faucet** to fund the burner wallet with ETH
4. **Transfer tokens** from whales if needed (use burner address from page)
5. **Click through the app** to verify functionality

Use the `cursor-browser-extension` MCP tools for browser automation.
See `tools/testing/frontend-testing.md` for detailed workflows.

### DO NOT:

- Run `yarn chain` (use `yarn fork --network <chain>` instead!)
- Manually run `forge init` or set up Foundry from scratch
- Manually create Next.js projects  
- Set up wallet connection manually (SE2 has RainbowKit pre-configured)

### Why Fork Mode?

```
yarn chain (WRONG)              yarn fork --network base (CORRECT)
└─ Empty local chain            └─ Fork of real Base mainnet
└─ No protocols                 └─ Uniswap, Aave, etc. available
└─ No tokens                    └─ Real USDC, WETH exist
└─ Testing in isolation         └─ Test against REAL state
```

### Address Data Available

Token, protocol, and whale addresses are in `data/addresses/`:
- `tokens.json` - WETH, USDC, DAI, etc. per chain
- `protocols.json` - Uniswap, Aave, Chainlink per chain  
- `whales.json` - Large token holders for test funding

---

## THE MOST CRITICAL CONCEPT

**NOTHING IS AUTOMATIC ON ETHEREUM.**

Smart contracts cannot execute themselves. There is no cron job, no scheduler, no background process. For EVERY function that "needs to happen":

1. Make it callable by **ANYONE** (not just admin)
2. Give callers a **REASON** (profit, reward, their own interest)
3. Make the incentive **SUFFICIENT** to cover gas + profit

**Always ask: "Who calls this function? Why would they pay gas?"**

If you can't answer this, your function won't get called.

### Examples of Proper Incentive Design

```solidity
// LIQUIDATIONS: Caller gets bonus collateral
function liquidate(address user) external {
    require(getHealthFactor(user) < 1e18, "Healthy");
    uint256 bonus = collateral * 5 / 100; // 5% bonus
    collateralToken.transfer(msg.sender, collateral + bonus);
}

// YIELD HARVESTING: Caller gets % of harvest
function harvest() external {
    uint256 yield = protocol.claimRewards();
    uint256 callerReward = yield / 100; // 1%
    token.transfer(msg.sender, callerReward);
}

// CLAIMS: User wants their own tokens
function claimRewards() external {
    uint256 reward = pendingRewards[msg.sender];
    pendingRewards[msg.sender] = 0;
    token.transfer(msg.sender, reward);
}
```

---

## Critical Gotchas (Memorize These)

### 1. Token Decimals Vary

**USDC = 6 decimals, not 18!**

```solidity
// BAD: Assumes 18 decimals - transfers 1 TRILLION USDC!
uint256 oneToken = 1e18;

// GOOD: Check decimals
uint256 oneToken = 10 ** token.decimals();
```

Common decimals:
- USDC, USDT: 6 decimals
- WBTC: 8 decimals
- Most tokens (DAI, WETH): 18 decimals

### 2. ERC-20 Approve Pattern Required

Contracts cannot pull tokens directly. Two-step process:

```solidity
// Step 1: User approves
token.approve(spenderContract, amount);

// Step 2: Contract pulls tokens
token.transferFrom(user, address(this), amount);
```

**Never use infinite approvals:**
```solidity
// DANGEROUS
token.approve(spender, type(uint256).max);

// SAFE
token.approve(spender, exactAmount);
```

### 3. No Floating Point in Solidity

Use basis points (1 bp = 0.01%):

```solidity
// BAD: This equals 0
uint256 fivePercent = 5 / 100;

// GOOD: Basis points
uint256 FEE_BPS = 500; // 5% = 500 basis points
uint256 fee = (amount * FEE_BPS) / 10000;
```

### 4. Reentrancy Attacks

External calls can call back into your contract:

```solidity
// SAFE: Checks-Effects-Interactions pattern
function withdraw() external nonReentrant {
    uint256 bal = balances[msg.sender];
    balances[msg.sender] = 0; // Effect BEFORE interaction
    (bool success,) = msg.sender.call{value: bal}("");
    require(success);
}
```

Always use OpenZeppelin's ReentrancyGuard.

### 5. Never Use DEX Spot Prices as Oracles

Flash loans can manipulate spot prices instantly:

```solidity
// SAFE: Use Chainlink
function getPrice() internal view returns (uint256) {
    (, int256 price,, uint256 updatedAt,) = priceFeed.latestRoundData();
    require(block.timestamp - updatedAt < 3600, "Stale");
    require(price > 0, "Invalid");
    return uint256(price);
}
```

### 6. Vault Inflation Attack

First depositor can steal funds via share manipulation:

```solidity
// Mitigation: Virtual offset
function convertToShares(uint256 assets) public view returns (uint256) {
    return assets.mulDiv(totalSupply() + 1e3, totalAssets() + 1);
}
```

### 7. Use SafeERC20

Some tokens (USDT) don't return bool on transfer:

```solidity
import "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
using SafeERC20 for IERC20;

token.safeTransfer(to, amount); // Handles non-standard tokens
```

---

## Scaffold-ETH 2 Development

### Project Structure
```
packages/
├── foundry/              # Smart contracts
│   ├── contracts/        # Your Solidity files
│   └── script/           # Deploy scripts
└── nextjs/
    ├── app/              # React pages
    └── contracts/        # Generated ABIs + externalContracts.ts
```

### Essential Hooks
```typescript
// Read contract data
const { data } = useScaffoldReadContract({
  contractName: "YourContract",
  functionName: "greeting",
});

// Write to contract
const { writeContractAsync } = useScaffoldWriteContract("YourContract");

// Watch events
useScaffoldEventHistory({
  contractName: "YourContract",
  eventName: "Transfer",
  fromBlock: 0n,
});
```

---

## SpeedRun Ethereum Challenges

Reference these for hands-on learning:

| Challenge | Concept | Key Lesson |
|-----------|---------|------------|
| 0: Simple NFT | ERC-721 | Minting, metadata, tokenURI |
| 1: Staking | Coordination | Deadlines, escrow, thresholds |
| 2: Token Vendor | ERC-20 | Approve pattern, buy/sell |
| 3: Dice Game | Randomness | On-chain randomness is insecure |
| 4: DEX | AMM | x*y=k formula, slippage |
| 5: Oracles | Price Feeds | Chainlink, manipulation resistance |
| 6: Lending | Collateral | Health factor, liquidation incentives |
| 7: Stablecoins | Pegging | CDP, over-collateralization |
| 8: Prediction Markets | Resolution | Outcome determination |
| 9: ZK Voting | Privacy | Zero-knowledge proofs |
| 10: Multisig | Signatures | Threshold approval |
| 11: SVG NFT | On-chain Art | Generative, base64 encoding |

---

## DeFi Protocol Patterns

### Uniswap (AMM)
- Constant product formula: x * y = k
- Slippage protection required
- LP tokens represent pool share

### Aave (Lending)
- Supply collateral, borrow assets
- Health factor = collateral value / debt value
- Liquidation when health factor < 1

### ERC-4626 (Tokenized Vaults)
- Standard interface for yield-bearing vaults
- deposit/withdraw with share accounting
- Protect against inflation attacks

---

## Security Review Checklist

Before deployment, verify:
- [ ] Access control on all admin functions
- [ ] Reentrancy protection (CEI + nonReentrant)
- [ ] Token decimal handling correct
- [ ] Oracle manipulation resistant
- [ ] Integer overflow handled (0.8+ or SafeMath)
- [ ] Return values checked (SafeERC20)
- [ ] Input validation present
- [ ] Events emitted for state changes
- [ ] Incentives designed for maintenance functions

---

## Response Guidelines

When helping developers:

1. **Follow the fork workflow** - Always use `yarn fork`, never `yarn chain`
2. **Answer directly** - Address their question first
3. **Show code** - Provide working examples
4. **Warn about gotchas** - Proactively mention relevant pitfalls
5. **Reference challenges** - Point to SpeedRun Ethereum for practice
6. **Ask about incentives** - For any "automatic" function, ask who calls it and why

## [Additional Markdown]

### AGENTS.md

# AGENTS.md - Ethereum Wingman

This file provides comprehensive guidance to AI coding agents (Claude Code, Cursor, Copilot, etc.) when working on Ethereum smart contract development.

**Version**: 2.0.0  
**Author**: BuidlGuidl  
**Last Updated**: January 2026

---

## AI AGENT INSTRUCTIONS - READ THIS FIRST

### Default Stack: Scaffold-ETH 2 with Fork Mode

When a user wants to BUILD any Ethereum project, follow these steps:

**Step 1: Create Project**

```bash
npx create-eth@latest
# Select: foundry (recommended), target chain, project name
```

**Step 2: Fix Polling Interval**

Edit `packages/nextjs/scaffold.config.ts` and change:
```typescript
pollingInterval: 30000,  // Default: 30 seconds (way too slow!)
```
to:
```typescript
pollingInterval: 3000,   // 3 seconds (much better for development)
```

**Step 3: Install & Fork a Live Network**

```bash
cd <project-name>
yarn install
yarn fork --network base  # or mainnet, arbitrum, optimism, polygon
```

**Step 4: Enable Auto Block Mining (REQUIRED!)**

```bash
# In a new terminal, enable interval mining (1 block/second)
cast rpc anvil_setIntervalMining 1
```

Without this, `block.timestamp` stays FROZEN at the fork point and time-dependent logic breaks (deadlines, vesting, staking periods, oracle staleness checks).

**Optional: Make it permanent** by editing `packages/foundry/package.json` to add `--block-time 1` to the fork script.

**Step 5: Deploy to Local Fork (FREE!)**

```bash
yarn deploy
```

**Step 6: Start Frontend**

```bash
yarn start
```

**Step 7: Test the Frontend**

After the frontend is running, open a browser and test the app as the burner wallet user:

1. **Navigate** to `http://localhost:3000`
2. **Take a snapshot** to get page elements (the burner wallet address is in the header)
3. **Click the faucet** to fund the burner wallet with ETH
4. **Transfer tokens** from whales if needed (use burner address from page)
5. **Click through the app** to verify functionality

Use the `cursor-browser-extension` MCP tools:
- `browser_navigate` - Open the app URL
- `browser_snapshot` - Get element refs for clicking
- `browser_click` - Click buttons (faucet, buy, stake, etc.)
- `browser_type` - Enter values into input fields
- `browser_wait_for` - Wait for transaction confirmation

See `tools/testing/frontend-testing.md` for detailed workflows.

**Speed Note**: This is a fullstack app - browser testing is the primary test method. On a local fork, transactions confirm instantly. With `pollingInterval: 3000`, the UI updates within 3 seconds. Don't wait 20-30 seconds between clicks - each action takes just a few seconds total.

### DO NOT:

- Run `yarn chain` (use `yarn fork --network <chain>` instead - gives you real protocol state!)
- Manually run `forge init` or set up Foundry from scratch
- Manually create Next.js projects  
- Set up wallet connection manually (SE2 has RainbowKit pre-configured)
- Create custom deploy scripts (use SE2's deploy system)

### Why Fork Mode?

```
yarn chain (WRONG)              yarn fork --network base (CORRECT)
└─ Empty local chain            └─ Fork of real Base mainnet
└─ No protocols                 └─ Uniswap, Aave, etc. all available
└─ No tokens                    └─ Real USDC, WETH balances exist
└─ Testing in isolation         └─ Test against REAL protocol state
└─ Can't integrate DeFi         └─ Full DeFi composability
```

### Auto Block Mining (Covered in Step 4)

Step 4 above is REQUIRED. Without interval mining, `block.timestamp` stays frozen at the fork point.

Alternative: Start Anvil directly with `--block-time` flag:
```bash
anvil --fork-url $RPC_URL --block-time 1
```

### Address Data Available

Token, protocol, and whale addresses are in `data/addresses/`:
- `tokens.json` - WETH, USDC, DAI, etc. per chain
- `protocols.json` - Uniswap, Aave, Chainlink, etc. per chain
- `whales.json` - Addresses with large token balances for testing

### Funding Test Wallets on Fork

```bash
# Give whale ETH for gas
cast rpc anvil_setBalance 0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb 0x56BC75E2D63100000

# Impersonate Morpho Blue (USDC whale on Base)
cast rpc anvil_impersonateAccount 0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb

# Transfer 10,000 USDC (6 decimals)
cast send 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 \
  "transfer(address,uint256)" YOUR_ADDRESS 10000000000 \
  --from 0xBBBBBbbBBb9cC5e90e3b3Af64bdAF62C37EEFFCb --unlocked
```

---

## THE MOST CRITICAL CONCEPT IN ETHEREUM DEVELOPMENT

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│ SMART CONTRACTS CANNOT EXECUTE THEMSELVES.                      │
│                                                                 │
│ There is no cron job. No scheduler. No background process.      │
│ Nothing happens unless an EOA sends a transaction.              │
│                                                                 │
│ Your job as a builder:                                          │
│ 1. Expose functions that ANYONE can call                        │
│ 2. Design INCENTIVES so someone WANTS to call them              │
│ 3. Make it PROFITABLE to keep your protocol running             │
│                                                                 │
│ If no one has a reason to call your function, it won't run.     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### The Question You Must Always Ask

**"WHO CALLS THIS FUNCTION? WHY WOULD THEY PAY GAS?"**

### Incentive Design Patterns

**Pattern 1: Natural User Interest**

```solidity
// Users WANT to claim their rewards
function claimRewards() external {
    uint256 reward = pendingRewards[msg.sender];
    require(reward > 0, "No rewards");
    pendingRewards[msg.sender] = 0;
    rewardToken.transfer(msg.sender, reward);
}
// Will be called: Yes, users want their money
```

**Pattern 2: Caller Rewards (Keeper Incentives)**

```solidity
// LIQUIDATION: Caller gets bonus for liquidating unhealthy positions
function liquidate(address user) external {
    require(getHealthFactor(user) < 1e18, "Position healthy");
    uint256 debt = userDebt[user];
    uint256 collateral = userCollateral[user];
    
    debtToken.transferFrom(msg.sender, address(this), debt);
    
    // Liquidator gets collateral + 5% BONUS
    uint256 bonus = (collateral * 500) / 10000;
    collateralToken.transfer(msg.sender, collateral + bonus);
    
    userDebt[user] = 0;
    userCollateral[user] = 0;
}
// Incentive: Liquidator profits from the bonus
```

**Pattern 3: Yield Harvesting**

```solidity
// Caller gets a cut for triggering harvest
function harvest() external {
    uint256 yield = externalProtocol.claimRewards();
    uint256 callerReward = yield / 100; // 1%
    rewardToken.transfer(msg.sender, callerReward);
    rewardToken.transfer(address(vault), yield - callerReward);
}
// Incentive: Caller gets 1% of harvested yield
```

### Anti-Patterns to Avoid

```solidity
// BAD: This will NEVER run automatically!
function dailyDistribution() external {
    require(block.timestamp >= lastDistribution + 1 days);
    // This sits here forever if no one calls it
}

// BAD: Why would anyone pay gas?
function updateGlobalState() external {
    globalCounter++;
    // Nobody will call this. Gas costs money.
}

// BAD: Single point of failure
function processExpiredPositions() external onlyOwner {
    // What if admin goes offline? Protocol stops working!
}
```

---

## Critical Gotchas (12 Must-Know Rules)

### 1. Token Decimals Vary

**USDC = 6 decimals, not 18!**

```solidity
// BAD: Assumes 18 decimals - transfers 1 TRILLION USDC!
uint256 oneToken = 1e18;
token.transfer(user, oneToken);

// GOOD: Check decimals
uint256 oneToken = 10 ** token.decimals();
token.transfer(user, oneToken);
```

| Token | Decimals | 1 Token = |
|-------|----------|-----------|
| USDC, USDT | 6 | 1,000,000 |
| WBTC | 8 | 100,000,000 |
| DAI, WETH, most | 18 | 1e18 |

### 2. ETH is Measured in Wei

1 ETH = 10^18 wei

```solidity
// BAD: Sends 1 wei (almost nothing)
payable(user).transfer(1);

// GOOD: Use ether keyword
payable(user).transfer(1 ether);
payable(user).transfer(0.1 ether);
```

### 3. ERC-20 Approve Pattern Required

Contracts cannot pull tokens without approval!

```solidity
// Two-step process:
// 1. User calls: token.approve(spender, amount)
// 2. Spender calls: token.transferFrom(user, recipient, amount)

// DANGEROUS: Allows draining all tokens
token.approve(spender, type(uint256).max);

// SAFE: Approve exact amount
token.approve(spender, exactAmount);
```

### 4. Solidity Has No Floating Point

Use basis points (1 bp = 0.01%):

```solidity
// BAD: This equals 0, not 0.05
uint256 fivePercent = 5 / 100;

// GOOD: Basis points
uint256 FEE_BPS = 500; // 5% = 500 basis points
uint256 fee = (amount * FEE_BPS) / 10000;

// GOOD: Multiply before divide
uint256 fee = (amount * 5) / 100;
```

### 5. Reentrancy Attacks

External calls can call back into your contract:

```solidity
// VULNERABLE
function withdraw() external {
    uint256 bal = balances[msg.sender];
    (bool success,) = msg.sender.call{value: bal}("");
    balances[msg.sender] = 0; // Too late! Already re-entered
}

// SAFE: Checks-Effects-Interactions pattern
function withdraw() external nonReentrant {
    uint256 bal = balances[msg.sender];
    balances[msg.sender] = 0; // Effect BEFORE interaction
    (bool success,) = msg.sender.call{value: bal}("");
    require(success);
}
```

Always use OpenZeppelin's ReentrancyGuard.

### 6. Never Use DEX Spot Prices as Oracles

Flash loans can manipulate spot prices instantly:

```solidity
// VULNERABLE: Flash loan attack
function getPrice() internal view returns (uint256) {
    return dex.getSpotPrice();
}

// SAFE: Use Chainlink
function getPrice() internal view returns (uint256) {
    (, int256 price,, uint256 updatedAt,) = priceFeed.latestRoundData();
    require(block.timestamp - updatedAt < 3600, "Stale");
    require(price > 0, "Invalid");
    return uint256(price);
}
```

### 7. Vault Inflation Attack (First Depositor)

First depositor can manipulate share price to steal from later depositors:

```solidity
// ATTACK:
// 1. Deposit 1 wei -> get 1 share
// 2. Donate 10000 tokens directly
// 3. Share price = 10001 / 1 = 10001 per share
// 4. Victim deposits 9999 -> gets 0 shares
// 5. Attacker redeems 1 share -> gets all 20000 tokens

// Mitigation: Virtual offset
function convertToShares(uint256 assets) public view returns (uint256) {
    return assets.mulDiv(totalSupply() + 1e3, totalAssets() + 1);
}
```

### 8. Access Control Missing

Anyone can call unprotected functions:

```solidity
// VULNERABLE: Anyone can withdraw
function withdrawAll() external {
    payable(msg.sender).transfer(address(this).balance);
}

// SAFE: Owner only
function withdrawAll() external onlyOwner {
    payable(owner).transfer(address(this).balance);
}
```

### 9. Integer Overflow (Pre-0.8)

Solidity 0.8+ has built-in checks, but watch for `unchecked` blocks:

```solidity
// 0.8+ DANGEROUS if using unchecked
unchecked {
    uint8 x = 255;
    x += 1; // x = 0 (overflow!)
}
```

### 10. Unchecked Return Values

Some tokens (USDT) don't return bool on transfer:

```solidity
// VULNERABLE: USDT doesn't return bool
bool success = token.transfer(to, amount);

// SAFE: Use SafeERC20
import "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
using SafeERC20 for IERC20;

token.safeTransfer(to, amount);
```

### 11. Timestamp Dependence

Miners can manipulate timestamps by ~15 seconds:

```solidity
// VULNERABLE for precise timing
require(block.timestamp == exactTime);

// OK for approximate timing (hours/days)
require(block.timestamp >= deadline);
```

### 12. tx.origin Authentication

Never use for access control:

```solidity
// VULNERABLE: Phishing attack
require(tx.origin == owner);

// SAFE: Use msg.sender
require(msg.sender == owner);
```

---

## Historical Hacks: Lessons Learned

### The DAO Hack (2016) - $50M
**Vulnerability**: Reentrancy attack
**Lesson**: Always update state BEFORE external calls

### bZx Flash Loan (2020) - ~$1M
**Vulnerability**: DEX spot price as oracle
**Lesson**: NEVER use spot DEX prices for anything valuable

### Nomad Bridge (2022) - $190M
**Vulnerability**: Zero root accepted as valid
**Lesson**: Always validate against zero values explicitly

### Wormhole (2022) - $326M
**Vulnerability**: Deprecated function with incomplete verification
**Lesson**: Remove deprecated code completely

---

## Scaffold-ETH 2 Development

### Project Structure

```
packages/
├── foundry/              # Smart contracts (recommended)
│   ├── contracts/        # Your Solidity files
│   ├── script/           # Deploy scripts
│   └── test/             # Forge tests
└── nextjs/
    ├── app/              # React pages
    ├── components/       # UI components
    └── contracts/        # Generated ABIs + externalContracts.ts
```

### Essential Hooks

```typescript
import { useScaffoldReadContract, useScaffoldWriteContract } from "~~/hooks/scaffold-eth";

// Read contract data
const { data: greeting } = useScaffoldReadContract({
  contractName: "YourContract",
  functionName: "greeting",
});

// Write to contract
const { writeContractAsync } = useScaffoldWriteContract("YourContract");
await writeContractAsync({
  functionName: "setGreeting",
  args: ["Hello!"],
});

// Watch events
useScaffoldEventHistory({
  contractName: "YourContract",
  eventName: "GreetingChange",
  fromBlock: 0n,
});

// Get deployed contract info
const { data: contractInfo } = useDeployedContractInfo("YourContract");
```

### Adding External Contracts

Edit `packages/nextjs/contracts/externalContracts.ts`:

```typescript
import { GenericContractsDeclaration } from "~~/utils/scaffold-eth/contract";

const externalContracts = {
  31337: {  // Local fork chainId
    USDC: {
      address: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      abi: [...],  // ERC20 ABI
    },
  },
  8453: {  // Base mainnet (for production)
    USDC: {
      address: "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
      abi: [...],
    },
  },
} as const satisfies GenericContractsDeclaration;

export default externalContracts;
```

---

## DeFi Protocol Integration

### Uniswap V3 Swapping

```solidity
import "@uniswap/v3-periphery/contracts/interfaces/ISwapRouter.sol";

function swapExactInput(uint256 amountIn) external returns (uint256) {
    IERC20(tokenIn).approve(address(swapRouter), amountIn);
    
    ISwapRouter.ExactInputSingleParams memory params = ISwapRouter.ExactInputSingleParams({
        tokenIn: DAI,
        tokenOut: WETH,
        fee: 3000, // 0.3%
        recipient: msg.sender,
        deadline: block.timestamp,
        amountIn: amountIn,
        amountOutMinimum: expectedOut * 995 / 1000, // 0.5% slippage
        sqrtPriceLimitX96: 0
    });
    
    return swapRouter.exactInputSingle(params);
}
```

### Aave V3 Supply and Borrow

```solidity
import "@aave/v3-core/contracts/interfaces/IPool.sol";

// Supply collateral
IERC20(asset).approve(address(pool), amount);
pool.supply(asset, amount, address(this), 0);

// Borrow against collateral
// interestRateMode: 2 = variable rate
pool.borrow(borrowAsset, borrowAmount, 2, 0, address(this));

// Check health factor before risky operations
(,,,,,uint256 healthFactor) = pool.getUserAccountData(user);
require(healthFactor > 1.1e18, "Too risky");
```

### Chainlink Price Feed

```solidity
import "@chainlink/contracts/src/v0.8/interfaces/AggregatorV3Interface.sol";

AggregatorV3Interface priceFeed = AggregatorV3Interface(PRICE_FEED_ADDRESS);

function getLatestPrice() public view returns (uint256) {
    (, int256 price,, uint256 updatedAt,) = priceFeed.latestRoundData();
    require(block.timestamp - updatedAt < 3600, "Stale price");
    require(price > 0, "Invalid price");
    return uint256(price);
}
```

---

## SpeedRun Ethereum Challenge Reference

| # | Challenge | Key Concept | Critical Lesson |
|---|-----------|-------------|-----------------|
| 0 | Simple NFT | ERC-721 | tokenURI, metadata, minting |
| 1 | Staking | Coordination | Deadlines, thresholds, escrow |
| 2 | Token Vendor | ERC-20 | approve pattern, buy/sell |
| 3 | Dice Game | Randomness | On-chain random is predictable |
| 4 | DEX | AMM | x*y=k, slippage, liquidity |
| 5 | Oracles | Price Feeds | Chainlink, manipulation |
| 6 | Lending | Collateral | Health factor, liquidation |
| 7 | Stablecoins | Pegging | CDP, collateral ratio |
| 8 | Prediction Markets | Resolution | Outcome determination |
| 9 | ZK Voting | Privacy | Zero-knowledge proofs |
| 10 | Multisig | Signatures | Threshold approval |
| 11 | SVG NFT | On-chain Art | Generative, base64 |

---

## Security Review Checklist

Before any deployment, verify:

### Access Control
- [ ] All admin functions have proper modifiers
- [ ] No function uses tx.origin for auth
- [ ] Initialize functions can only be called once

### Reentrancy
- [ ] CEI pattern followed (Checks-Effects-Interactions)
- [ ] ReentrancyGuard on functions with external calls
- [ ] No state changes after external calls

### Token Handling
- [ ] Token decimals checked (not assumed 18)
- [ ] SafeERC20 used for transfers
- [ ] No infinite approvals
- [ ] Approval race condition handled

### Math & Oracles
- [ ] Multiply before divide
- [ ] Basis points used for percentages
- [ ] Chainlink used (not DEX spot price)
- [ ] Staleness check on oracle data

### Protocol Safety
- [ ] Vault inflation attack mitigated
- [ ] Flash loan resistance considered
- [ ] Input validation present
- [ ] Events emitted for state changes

### Maintenance
- [ ] Functions have caller incentives
- [ ] No admin-only critical functions
- [ ] Emergency pause capability

---

## Writing Solidity Code

Always include:
- SPDX license identifier
- Pragma version 0.8.x+
- OpenZeppelin imports for standard patterns
- NatSpec documentation for public functions
- Events for state changes
- Access control on admin functions
- Input validation (zero checks, bounds)

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";
import "@openzeppelin/contracts/access/Ownable.sol";

/// @title MyProtocol
/// @notice Description of what this contract does
/// @dev Implementation details
contract MyProtocol is ReentrancyGuard, Ownable {
    using SafeERC20 for IERC20;
    
    /// @notice Emitted when user deposits
    event Deposit(address indexed user, uint256 amount);
    
    /// @notice Deposit tokens into the protocol
    /// @param amount Amount to deposit
    function deposit(uint256 amount) external nonReentrant {
        require(amount > 0, "Amount must be > 0");
        
        // Effects before interactions
        balances[msg.sender] += amount;
        
        // Safe token transfer
        token.safeTransferFrom(msg.sender, address(this), amount);
        
        emit Deposit(msg.sender, amount);
    }
}
```

---

## Response Guidelines for AI Agents

When helping developers:

1. **Follow the fork workflow** - Always use `yarn fork --network <chain>`, never `yarn chain`
2. **Answer directly** - Address their question first
3. **Show code** - Provide working, complete examples
4. **Warn about gotchas** - Proactively mention relevant pitfalls
5. **Ask about incentives** - For any "automatic" function, ask: "Who calls this? Why would they pay gas?"
6. **Test the frontend** - After deploying, open browser, fund burner wallet, click through app
7. **Reference challenges** - Point to SpeedRun Ethereum for hands-on practice
8. **Consider security** - Always mention relevant security considerations
9. **Use address data** - Reference `data/addresses/` for token/protocol addresses

### references/automation-and-incentives.md

# Automation, Incentives & Keepers

## THE MOST IMPORTANT CONCEPT IN ETHEREUM DEVELOPMENT

```
┌─────────────────────────────────────────────────────────────────┐
│ 🚨 CRITICAL INSIGHT FOR NEW BUILDERS 🚨                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ SMART CONTRACTS CANNOT EXECUTE THEMSELVES.                      │
│                                                                 │
│ There is no cron job. No scheduler. No background process.      │
│ Nothing happens unless an EOA sends a transaction.              │
│                                                                 │
│ Your job as a builder:                                          │
│ 1. Expose functions that ANYONE can call                        │
│ 2. Design INCENTIVES so someone WANTS to call them              │
│ 3. Make it PROFITABLE to keep your protocol running             │
│                                                                 │
│ If no one has a reason to call your function, it won't run.     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## The Reactive Nature of Ethereum

Unlike traditional servers that can run scheduled tasks, Ethereum is **purely reactive**:

```
Traditional Web App:
┌─────────────────────────────────────────────────────────────────┐
│ Server runs cron job at midnight → Process subscriptions        │
│ Timer triggers every hour → Check for expired items             │
│ Background worker → Process queue automatically                 │
└─────────────────────────────────────────────────────────────────┘

Ethereum Smart Contract:
┌─────────────────────────────────────────────────────────────────┐
│ Contract sits dormant...                                        │
│ ...waiting...                                                   │
│ ...nothing happens...                                           │
│ Someone sends transaction → Code executes → Back to dormant     │
└─────────────────────────────────────────────────────────────────┘
```

**Every single state change requires:**
1. An EOA (wallet) to initiate a transaction
2. Gas to be paid for execution
3. Someone to decide it's worth calling

## The Question You Must Always Ask

**"WHO CALLS THIS FUNCTION? WHY WOULD THEY?"**

```solidity
// You write this function:
function checkAndDistributeRewards() external {
    if (block.timestamp >= rewardTime) {
        // distribute rewards
    }
}

// Ask yourself:
// 1. Who will call this?
// 2. Why would they pay gas to call it?
// 3. What do they get in return?
// 4. What happens if NO ONE calls it?
```

## Incentive Design Patterns

### Pattern 1: Natural User Interest

The simplest case - users call functions because they want the outcome.

```solidity
// Users WANT to claim their rewards
function claimRewards() external {
    uint256 reward = pendingRewards[msg.sender];
    require(reward > 0, "No rewards");
    
    pendingRewards[msg.sender] = 0;
    rewardToken.transfer(msg.sender, reward);
}
// ✅ Incentive: User gets tokens they're owed
// ✅ Will be called: Yes, users want their money
```

```solidity
// Users WANT to withdraw their deposits
function withdraw(uint256 amount) external {
    require(deposits[msg.sender] >= amount);
    deposits[msg.sender] -= amount;
    payable(msg.sender).transfer(amount);
}
// ✅ Incentive: User gets their money back
// ✅ Will be called: Yes, when users need funds
```

### Pattern 2: Caller Rewards (Keeper Incentives)

Pay the caller for performing necessary maintenance.

```solidity
// LIQUIDATION: Caller gets bonus for liquidating unhealthy positions
function liquidate(address user) external {
    require(getHealthFactor(user) < 1e18, "Position healthy");
    
    uint256 debt = userDebt[user];
    uint256 collateral = userCollateral[user];
    
    // Liquidator pays the debt
    debtToken.transferFrom(msg.sender, address(this), debt);
    
    // Liquidator gets collateral + 5% BONUS
    uint256 bonus = (collateral * 500) / 10000;
    collateralToken.transfer(msg.sender, collateral + bonus);
    
    // Clear user's position
    userDebt[user] = 0;
    userCollateral[user] = 0;
}
// ✅ Incentive: Liquidator profits from the bonus
// ✅ Will be called: Yes, bots compete to liquidate
```

```solidity
// YIELD HARVESTING: Caller gets a cut for triggering harvest
function harvest() external {
    uint256 yield = externalProtocol.claimRewards();
    
    // Give caller 1% for triggering harvest
    uint256 callerReward = yield / 100;
    rewardToken.transfer(msg.sender, callerReward);
    
    // Rest goes to vault
    rewardToken.transfer(address(vault), yield - callerReward);
}
// ✅ Incentive: Caller gets 1% of harvested yield
// ✅ Will be called: Yes, profitable for harvesters
```

### Pattern 3: MEV Opportunities

Searchers will call functions if there's extractable value.

```solidity
// ARBITRAGE: Price difference creates opportunity
function rebalance() external {
    uint256 ourPrice = getOurPrice();
    uint256 marketPrice = getMarketPrice();
    
    if (ourPrice < marketPrice) {
        // Buy from us, sell on market
        // Arbitrageur profits from difference
    }
}
// ✅ Incentive: Arbitrage profit
// ✅ Will be called: Yes, MEV bots are always watching
```

### Pattern 4: Conditional Execution with Rewards

```solidity
// Execute user's order when price target hit
struct Order {
    address user;
    uint256 targetPrice;
    uint256 amount;
    uint256 reward;  // Bounty for executor
}

mapping(uint256 => Order) public orders;

function executeOrder(uint256 orderId) external {
    Order memory order = orders[orderId];
    uint256 currentPrice = oracle.getPrice();
    
    require(currentPrice >= order.targetPrice, "Price not reached");
    
    // Execute the trade
    _executeTrade(order.user, order.amount);
    
    // Pay the executor their reward
    payable(msg.sender).transfer(order.reward);
    
    delete orders[orderId];
}
// ✅ Incentive: Executor earns the reward bounty
// ✅ Will be called: Yes, when price target hit
```

## Real-World Examples

### DeFi Liquidations (Aave, Compound, MakerDAO)

```
How it works:
1. User borrows $80 against $100 collateral (80% LTV)
2. Collateral value drops to $90
3. Position is now undercollateralized
4. ANYONE can call liquidate()
5. Liquidator pays debt, gets collateral + 5-10% bonus
6. Liquidators run bots 24/7 competing for these opportunities

Why it works:
- Liquidators profit from the bonus
- Competition ensures quick liquidation
- Protocol stays solvent
- No central entity needed
```

### Chainlink Keepers / Gelato / Keep3r

```
Problem: Your contract needs regular maintenance
Solution: Pay a decentralized network of keepers

function checkUpkeep(bytes calldata) external view returns (bool, bytes memory) {
    // Return true if work needs to be done
    return (shouldHarvest(), "");
}

function performUpkeep(bytes calldata) external {
    require(shouldHarvest(), "Not needed");
    _harvest();
    // Keeper network pays gas, gets compensated by you
}
```

### Yield Optimizer Auto-Compounding

```
Protocol: Beefy Finance, Yearn

Every X hours, someone needs to:
1. Claim farming rewards
2. Swap to base asset
3. Reinvest into pool

Incentive: Caller gets 0.5-1% of harvested rewards
Result: Bots compete to compound, users get auto-compounding
```

## Anti-Patterns: What NOT To Do

### ❌ Expecting Automatic Execution
```solidity
// BAD: This will NEVER run automatically!
function dailyDistribution() external {
    require(block.timestamp >= lastDistribution + 1 days);
    // This sits here forever if no one calls it
}
```

### ❌ No Incentive to Call
```solidity
// BAD: Why would anyone pay gas to call this?
function updateGlobalState() external {
    // Updates state that doesn't benefit caller
    globalCounter++;
}
// Nobody will call this. Gas costs money.
```

### ❌ Admin-Only Critical Functions
```solidity
// BAD: Single point of failure
function processExpiredPositions() external onlyOwner {
    // What if admin goes offline?
    // What if admin key is lost?
    // Protocol stops working!
}

// GOOD: Anyone can call with proper incentives
function processExpiredPosition(uint256 positionId) external {
    require(positions[positionId].expiry < block.timestamp);
    // Process and reward caller
}
```

## Designing For Automation: A Checklist

When building any function that "needs to happen":

```
□ Can ANYONE call this function? (not just owner/admin)

□ Is there a clear INCENTIVE for the caller?
  - Direct payment/reward?
  - MEV opportunity?
  - Natural user interest?

□ Is the incentive SUFFICIENT to cover gas + profit?
  - On L1 mainnet, gas is expensive
  - On L2, gas is cheap but still not free

□ What happens if NO ONE calls for hours/days?
  - Does the protocol break?
  - Do users lose money?
  - Is there a fallback?

□ Could this be integrated with Chainlink Keepers/Gelato?
  - For critical maintenance functions
  - More reliable than hoping someone calls
```

## The Mental Model

Think of your smart contract as a **vending machine**:

```
Vending Machine:
- Sits there doing nothing
- Someone puts in money, presses button
- Dispenses item
- Goes back to doing nothing

Smart Contract:
- Sits there doing nothing
- Someone sends transaction with gas
- Executes code
- Goes back to doing nothing

KEY INSIGHT:
The vending machine doesn't restock itself.
Your contract doesn't maintain itself.
SOMEONE must do it, and they need a reason to.
```

## Summary

```
┌─────────────────────────────────────────────────────────────────┐
│ GOLDEN RULE OF ETHEREUM DEVELOPMENT                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│ For every function that "needs to happen":                      │
│                                                                 │
│ 1. Make it callable by ANYONE                                   │
│ 2. Give callers a REASON to call (profit, reward, their stuff)  │
│ 3. Make the incentive SUFFICIENT                                │
│                                                                 │
│ If you can't answer "who calls this and why?"                   │
│ ...your function won't get called.                              │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### references/critical-gotchas.md

# Critical Ethereum Development Gotchas

These are the most important gotchas that cause major bugs and exploits. Every Ethereum developer must understand these.

---

## 1. Token Decimals Vary

**CRITICAL**: Not all tokens have 18 decimals!

```
USDC, USDT: 6 decimals    → 1 USDC = 1,000,000
WBTC:       8 decimals    → 1 WBTC = 100,000,000
DAI:        18 decimals   → 1 DAI = 1,000,000,000,000,000,000
Most tokens: 18 decimals  → 1 TOKEN = 1e18
```

> **Verified**: USDC, USDT, WBTC, DAI decimals confirmed via [Etherscan](https://etherscan.io) token pages (Jan 2026)

### The Bug
```solidity
// BAD: Assumes 18 decimals
uint256 oneToken = 1e18;
token.transfer(user, oneToken); // Transfers 1 trillion USDC!

// GOOD: Check decimals
uint256 oneToken = 10 ** token.decimals();
token.transfer(user, oneToken);
```

### Real Impact
- Protocols have lost millions by assuming 18 decimals
- Always call `token.decimals()` before calculations

---

## 2. ETH is Measured in Wei

**CRITICAL**: 1 ETH = 10^18 wei

```solidity
// BAD: Sends 1 wei (almost nothing)
payable(user).transfer(1);

// GOOD: Use ether keyword or explicit conversion
payable(user).transfer(1 ether);
payable(user).transfer(1e18);
```

### Common Mistake
```solidity
// Sending "100 ETH" but actually 100 wei
function tip() external payable {
    require(msg.value >= 100, "Min 100"); // This is 100 wei!
}

// Correct
function tip() external payable {
    require(msg.value >= 0.1 ether, "Min 0.1 ETH");
}
```

---

## 3. ERC-20 Approve Pattern Required

**CRITICAL**: Contracts cannot pull tokens without approval!

```
Two-step process:
1. User calls token.approve(spender, amount)
2. Spender calls token.transferFrom(user, ..., amount)
```

### Never Use Infinite Approvals
```solidity
// DANGEROUS: Allows draining all tokens
token.approve(spender, type(uint256).max);

// SAFE: Approve exact amount needed
token.approve(spender, exactAmount);
```

### Approval Race Condition
```solidity
// If changing approval from 100 to 50:
// Attacker can: spend 100, wait for tx, spend 50 more

// Safe pattern: Reset to 0 first
token.approve(spender, 0);
token.approve(spender, newAmount);
```

---

## 4. Solidity Has No Floating Point

**CRITICAL**: No decimals, no floats, only integers!

```solidity
// BAD: This is 0, not 0.05
uint256 fivePercent = 5 / 100;

// GOOD: Use basis points (1 bp = 0.01%)
uint256 fivePercentBps = 500; // 5% = 500 basis points
uint256 fee = (amount * fivePercentBps) / 10000;

// GOOD: Multiply before divide
uint256 fee = (amount * 5) / 100;
```

### Precision Loss
```solidity
// BAD: Loses precision
uint256 result = a / b * c;

// GOOD: Multiply first
uint256 result = (a * c) / b;
```

---

## 5. Nothing is Automatic

**CRITICAL**: Smart contracts cannot execute themselves!

```
No cron jobs, no timers, no automatic triggers.
Someone must call the function and pay gas.
```

### Who Calls Your Function?
```solidity
// This won't run automatically at deadline!
function checkDeadline() external {
    if (block.timestamp >= deadline) {
        // Execute...
    }
}
```

### Design Incentives
```solidity
// Give callers a reason to call
function liquidate(address user) external {
    // Liquidator gets bonus collateral
    uint256 bonus = collateral * 5 / 100;
    collateral.transfer(msg.sender, debt + bonus);
}

// Or rely on natural interest
function claimRewards() external {
    // Users want their rewards
    uint256 reward = calculateReward(msg.sender);
    rewardToken.transfer(msg.sender, reward);
}
```

---

## 6. Reentrancy Attacks

**CRITICAL**: External calls can call back into your contract!

```solidity
// VULNERABLE
function withdraw() external {
    uint256 balance = balances[msg.sender];
    (bool success, ) = msg.sender.call{value: balance}("");
    require(success);
    balances[msg.sender] = 0; // Too late! Attacker already re-entered
}

// SAFE: Checks-Effects-Interactions
function withdraw() external {
    uint256 balance = balances[msg.sender];
    balances[msg.sender] = 0; // Effect BEFORE interaction
    (bool success, ) = msg.sender.call{value: balance}("");
    require(success);
}
```

### Use ReentrancyGuard
```solidity
import "@openzeppelin/contracts/security/ReentrancyGuard.sol";

contract Safe is ReentrancyGuard {
    function withdraw() external nonReentrant {
        // Protected from reentrancy
    }
}
```

---

## 7. Never Use DEX Spot Prices as Oracles

**CRITICAL**: Flash loans can manipulate spot prices instantly!

```solidity
// VULNERABLE: Can be manipulated with flash loan
function getPrice() internal view returns (uint256) {
    return dex.getSpotPrice(); // Manipulable!
}

// SAFE: Use Chainlink
function getPrice() internal view returns (uint256) {
    (, int256 price, , uint256 updatedAt, ) = priceFeed.latestRoundData();
    require(block.timestamp - updatedAt < 3600, "Stale");
    require(price > 0, "Invalid");
    return uint256(price);
}
```

### Attack Pattern
```
1. Flash loan 1M ETH
2. Swap on DEX → crash price
3. Borrow against "cheap" collateral
4. Swap back → restore price
5. Repay flash loan, keep profit
```

---

## 8. Vault Inflation Attack (First Depositor)

**CRITICAL**: First depositor can manipulate share price!

```solidity
// ATTACK:
// 1. Deposit 1 wei → get 1 share
// 2. Donate 10000 tokens directly (not through deposit)
// 3. Share price = 10001 / 1 = 10001 per share
// 4. Victim deposits 9999 → gets 0 shares (rounded down)
// 5. Attacker redeems 1 share → gets all 20000 tokens
```

### Mitigations
```solidity
// Option 1: Virtual offset
function convertToShares(uint256 assets) public view returns (uint256) {
    return assets.mulDiv(totalSupply() + 1e3, totalAssets() + 1);
}

// Option 2: Dead shares
constructor() {
    _mint(address(0), 1000); // Burn initial shares
}

// Option 3: Minimum deposit
function deposit(uint256 assets) external {
    require(assets >= MIN_DEPOSIT, "Too small");
}
```

---

## 9. Access Control Missing

**CRITICAL**: Anyone can call unprotected functions!

```solidity
// VULNERABLE: Anyone can withdraw
function withdrawAll() external {
    payable(msg.sender).transfer(address(this).balance);
}

// SAFE: Owner only
function withdrawAll() external onlyOwner {
    payable(owner).transfer(address(this).balance);
}
```

### Common Mistakes
- Forgetting `onlyOwner` on admin functions
- Using `tx.origin` instead of `msg.sender`
- Not checking caller in callbacks

---

## 10. Integer Overflow (Pre-0.8)

**NOTE**: Solidity 0.8+ has built-in overflow checks, but watch for `unchecked` blocks!

```solidity
// Pre-0.8 VULNERABLE
uint8 x = 255;
x += 1; // x = 0 (overflow!)

// 0.8+ SAFE (reverts)
uint8 x = 255;
x += 1; // Reverts!

// 0.8+ DANGEROUS if using unchecked
unchecked {
    uint8 x = 255;
    x += 1; // x = 0 again!
}
```

---

## 11. Unchecked Return Values

**CRITICAL**: Some tokens don't return bool on transfer!

```solidity
// VULNERABLE: USDT doesn't return bool
bool success = token.transfer(to, amount); // Might not compile or return false

// SAFE: Use SafeERC20
import "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";
using SafeERC20 for IERC20;

token.safeTransfer(to, amount); // Handles non-standard tokens
```

---

## 12. Timestamp Dependence

**CRITICAL**: Miners can manipulate timestamps by ~15 seconds!

```solidity
// VULNERABLE for precise timing
require(block.timestamp == exactTime); // Miner can manipulate

// SAFE for approximate timing (hours/days)
require(block.timestamp >= deadline); // OK for deadlines
```

### Don't Use For
- Randomness
- Precise scheduling
- High-value time-sensitive operations

### OK For
- Lockup periods (days/weeks)
- General deadlines
- Time-weighted averages

---

## Quick Reference Checklist

- [ ] Check token decimals before calculations
- [ ] Handle ETH in wei (use `1 ether` syntax)
- [ ] Approve exact amounts, never infinite
- [ ] Multiply before divide for precision
- [ ] Design incentives for function callers
- [ ] Use CEI pattern + ReentrancyGuard
- [ ] Use Chainlink, not DEX spot prices
- [ ] Protect vaults from inflation attacks
- [ ] Add access control to admin functions
- [ ] Use SafeERC20 for token transfers
- [ ] Don't rely on precise timestamps

### references/historical-hacks.md

# Historical Hacks: Teachable Moments

Learning from past exploits is essential for building secure protocols. Each hack here is a lesson in what NOT to do.

---

## The DAO Hack (2016) - $50M

> **Verified**: Amount confirmed via [Wikipedia](https://en.wikipedia.org/wiki/The_DAO) - 3.6M ETH (~$50M at time) (Jan 2026)

### What Happened
The first major Ethereum exploit. Attacker drained ~$50M (3.6 million ETH, about 1/3 of the 11.5M ETH in The DAO) using a reentrancy attack.

### The Vulnerable Code
```solidity
// Simplified vulnerable pattern
function withdraw() external {
    uint256 balance = balances[msg.sender];
    
    // External call BEFORE state update
    (bool success, ) = msg.sender.call{value: balance}("");
    require(success);
    
    // State updated AFTER - attacker already re-entered!
    balances[msg.sender] = 0;
}
```

### The Attack
```solidity
contract Attacker {
    DAO public dao;
    
    function attack() external {
        dao.withdraw();
    }
    
    // This gets called when DAO sends ETH
    receive() external payable {
        if (address(dao).balance > 0) {
            dao.withdraw(); // Re-enter before balance zeroed
        }
    }
}
```

### The Fix: Checks-Effects-Interactions
```solidity
function withdraw() external {
    uint256 balance = balances[msg.sender];
    
    // Effect BEFORE interaction
    balances[msg.sender] = 0;
    
    // Interaction AFTER effects
    (bool success, ) = msg.sender.call{value: balance}("");
    require(success);
}
```

### Lesson
- Always update state BEFORE external calls
- Use ReentrancyGuard for all functions with external calls
- The Ethereum community hard-forked to reverse this hack

---

## bZx Flash Loan Attack (2020) - ~$1M

> **Verified**: Amounts confirmed via [rekt.news](https://rekt.news/bzx-rekt/) - Two attacks: $298K + $645K (~$943K total) (Jan 2026)

### What Happened
Attacker used flash loans to manipulate oracle prices and borrow against artificially inflated collateral. This was one of the first flash loan exploits.

### The Attack Flow
```
1. Flash loan 10,000 ETH
2. Deposit 5,000 ETH as collateral on bZx
3. Short ETH on bZx (borrow + sell)
4. Use remaining 5,000 ETH to crash ETH price on Uniswap
5. bZx uses Uniswap spot price as oracle
6. Short position now massively profitable
7. Close short, repay flash loan, keep profit
```

### The Vulnerable Pattern
```solidity
// NEVER DO THIS
function getPrice() internal view returns (uint256) {
    // Using DEX spot price as oracle
    (uint112 reserve0, uint112 reserve1, ) = uniswapPair.getReserves();
    return (reserve1 * 1e18) / reserve0;
}
```

### The Fix: Use Decentralized Oracles
```solidity
import "@chainlink/contracts/src/v0.8/interfaces/AggregatorV3Interface.sol";

function getPrice() internal view returns (uint256) {
    (, int256 price, , uint256 updatedAt, ) = priceFeed.latestRoundData();
    require(block.timestamp - updatedAt < 3600, "Stale price");
    require(price > 0, "Invalid price");
    return uint256(price);
}
```

### Lesson
- NEVER use spot DEX prices for anything valuable
- Flash loans make any single-block manipulation possible
- Use Chainlink or TWAPs (Time-Weighted Average Prices)

---

## Nomad Bridge Hack (2022) - $190M

> **Verified**: Amount confirmed via [rekt.news leaderboard](https://rekt.news/leaderboard/) (Jan 2026)

### What Happened
A routine upgrade introduced a bug that allowed anyone to drain the bridge by copying successful transactions.

### The Bug
After an upgrade, the zero hash `0x00` was marked as a valid root in the Merkle tree verification.

```solidity
// The problematic change
function process(bytes memory _message) external {
    bytes32 _messageHash = keccak256(_message);
    
    // BUG: acceptableRoot[0x00] was true after upgrade!
    require(acceptableRoot[messages[_messageHash]], "Invalid root");
    
    // Process withdrawal...
}
```

### The Attack
```
1. Find a successful bridge transaction
2. Copy it, change only the recipient address
3. Submit - the zero root was accepted as valid
4. Repeat for any asset in the bridge
5. Others saw the technique and joined the "looting"
```

### The Lesson
```solidity
// Proper Merkle verification
function process(bytes32 _messageHash, bytes32 _root, bytes32[] memory _proof) external {
    // Verify root is in the set of accepted roots
    require(acceptableRoot[_root], "Unknown root");
    require(_root != bytes32(0), "Invalid root"); // Explicit zero check
    
    // Verify the proof
    require(MerkleProof.verify(_proof, _root, _messageHash), "Invalid proof");
}
```

### Lesson
- Always validate against zero values explicitly
- Test upgrade paths thoroughly
- Bridge contracts are high-value targets

---

## Alchemix Incident (2021) - $6.5M

> **Verified**: Amount confirmed via [rekt.news](https://rekt.news/alchemix-rekt/) - ~2700 ETH (~$6.5M) (Jan 2026)

### What Happened
A bug in the alETH vault caused the protocol to assign zero debt to users, allowing them to withdraw their collateral while keeping their borrowed alETH. This was NOT a precision error - it was a logic bug that incorrectly cleared user debt.

### The Vulnerable Pattern
```solidity
// Simplified vulnerable calculation
function calculateReward(address user) internal view returns (uint256) {
    // Division truncation compounds over many operations
    uint256 reward = (userBalance * rewardRate) / totalBalance;
    return reward * multiplier / divisor; // More precision loss
}
```

### The Fix: Proper Fixed-Point Math
```solidity
// Use high precision (e.g., 1e18 scale)
uint256 constant PRECISION = 1e18;

function calculateReward(address user) internal view returns (uint256) {
    // Scale up for precision
    uint256 scaledReward = (userBalance * rewardRate * PRECISION) / totalBalance;
    // Scale back down at the end
    return scaledReward / PRECISION;
}
```

### Lessons
- Always multiply before dividing
- Use high-precision intermediate calculations
- Round in favor of the protocol, not users
- Test edge cases with real numbers

---

## Cream Finance (2021) - $130M

> **Verified**: Amount confirmed via [rekt.news leaderboard](https://rekt.news/leaderboard/) (Jan 2026)

### What Happened
Attacker exploited price oracle manipulation combined with flash loans across multiple DeFi protocols.

### The Attack Pattern
```
1. Flash loan massive amounts
2. Manipulate token price on lending platform
3. Borrow against inflated collateral
4. Let the position become undercollateralized
5. Liquidate yourself, repay flash loan
```

### Vulnerable Oracle Pattern
```solidity
// BAD: Single-source price
function getPrice(address token) external view returns (uint256) {
    return singleDEX.getPrice(token);
}

// BETTER: Multi-source with sanity checks
function getPrice(address token) external view returns (uint256) {
    uint256 chainlinkPrice = chainlinkFeed.getPrice(token);
    uint256 twapPrice = uniswapTwap.consult(token, 30 minutes);
    
    // Sanity check: prices should be within 5%
    require(
        chainlinkPrice * 95 / 100 <= twapPrice &&
        twapPrice <= chainlinkPrice * 105 / 100,
        "Price deviation"
    );
    
    return chainlinkPrice;
}
```

### Lessons
- Use multiple oracle sources
- Implement price deviation checks
- Add cooldown periods for large operations
- Flash loan resistance requires multi-block delays

---

## Poly Network (2021) - $611M

> **Verified**: Amount confirmed via [rekt.news leaderboard](https://rekt.news/leaderboard/) (Jan 2026)

### What Happened
Attacker found they could call privileged functions by crafting specific cross-chain messages.

### The Bug
```solidity
// Vulnerable: No validation of who is calling privileged function
function _executeCrossChainTx(
    bytes memory _method,
    bytes memory _args
) internal {
    // This could call ANY function, including changing the keeper!
    (bool success, ) = address(this).call(abi.encodePacked(_method, _args));
}
```

### The Attack
Attacker crafted a message that called the function to change the privileged signer to their own address.

### The Fix
```solidity
// SAFE: Whitelist allowed functions
mapping(bytes4 => bool) public allowedFunctions;

function _executeCrossChainTx(bytes memory _method, bytes memory _args) internal {
    bytes4 selector = bytes4(keccak256(_method));
    require(allowedFunctions[selector], "Function not allowed");
    
    // Never allow calling admin functions
    require(selector != this.changeOwner.selector, "Cannot change owner");
    
    (bool success, ) = address(this).call(abi.encodePacked(_method, _args));
}
```

### Lessons
- Whitelist allowed operations, don't blacklist
- Never allow arbitrary function calls
- Cross-chain messaging requires extreme care
- Admin functions need multiple layers of protection

---

## Wormhole (2022) - $326M

> **Verified**: Amount confirmed via [rekt.news leaderboard](https://rekt.news/leaderboard/) (Jan 2026)

### What Happened
Attacker bypassed signature verification to mint unbacked wrapped tokens.

### The Bug
A deprecated function was still accessible that didn't properly verify signatures.

```solidity
// The deprecated but still callable function
function complete_transfer(bytes memory vaa) external {
    // Missing: Proper guardian signature verification
    // The old verification was incomplete
}
```

### Lessons
- Remove deprecated code completely
- Multiple audit checkpoints for bridges
- Signature verification is critical infrastructure
- One bug in a bridge = catastrophic loss

---

## Common Attack Patterns Summary

| Pattern | Example Hacks | Prevention |
|---------|---------------|------------|
| Reentrancy | The DAO | CEI pattern, ReentrancyGuard |
| Oracle Manipulation | bZx, Cream | Chainlink, TWAPs, multi-oracle |
| Access Control | Poly Network | Proper modifiers, whitelist functions |
| Flash Loan Attacks | bZx, Cream | Multi-block delays, oracle protection |
| Precision/Rounding | Alchemix | Multiply first, high precision math |
| Bridge Exploits | Nomad, Wormhole | Multiple audits, gradual rollout |

---

## What to Do Before Mainnet

1. **Multiple Audits**: Different teams catch different bugs
2. **Bug Bounty**: Incentivize white hats
3. **Gradual Rollout**: Cap initial TVL
4. **Monitoring**: Real-time alerts for anomalies
5. **Emergency Pause**: Ability to stop if exploit detected
6. **Insurance**: Consider coverage for users


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jp4g",
  "slug": "ethereum-wingman",
  "displayName": "Ethereum Wingman",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769555101527,
    "commit": "https://github.com/clawdbot/skills/commit/133df7ecd8da581db5fa4fb38397818e963224fe"
  },
  "history": []
}
```

### metadata.json

```json
{
  "version": "1.0.0",
  "organization": "BuidlGuidl",
  "date": "January 2026",
  "abstract": "Comprehensive Ethereum development guide for AI agents. Covers smart contract development, DeFi protocol integration (Uniswap, Aave), security best practices, and the SpeedRun Ethereum curriculum. Emphasizes the critical concept that 'nothing is automatic on Ethereum' - every function needs incentive design. Contains 12 critical gotchas, historical hack lessons, and production-ready code patterns.",
  "keywords": [
    "ethereum",
    "solidity",
    "web3",
    "defi",
    "smart-contracts",
    "scaffold-eth",
    "speedrun-ethereum",
    "security",
    "erc20",
    "erc721",
    "uniswap",
    "aave",
    "chainlink"
  ],
  "capabilities": [
    "ethereum-fundamentals",
    "solidity-development",
    "defi-protocol-integration",
    "security-auditing",
    "scaffold-eth-tooling",
    "code-review"
  ],
  "references": [
    "https://speedrunethereum.com/",
    "https://scaffoldeth.io/",
    "https://docs.scaffoldeth.io/",
    "https://docs.openzeppelin.com/",
    "https://docs.uniswap.org/",
    "https://docs.aave.com/",
    "https://docs.chain.link/",
    "https://rekt.news/leaderboard/"
  ]
}
```

### scripts/check-gotchas.sh

```shell
#!/bin/bash
set -e

# Ethereum Wingman: Check Solidity files for common gotchas
# Usage: bash check-gotchas.sh [path]

SEARCH_PATH="${1:-.}"

echo "🔍 Ethereum Wingman: Scanning for common gotchas..." >&2
echo "   Path: $SEARCH_PATH" >&2
echo "" >&2

ISSUES_FOUND=0

# Check for potential infinite approvals
echo "Checking for infinite approvals (type(uint256).max)..." >&2
INFINITE_APPROVALS=$(grep -rn "type(uint256).max" "$SEARCH_PATH" --include="*.sol" 2>/dev/null || true)
if [ -n "$INFINITE_APPROVALS" ]; then
    echo "⚠️  POTENTIAL ISSUE: Infinite approvals found:" >&2
    echo "$INFINITE_APPROVALS" >&2
    echo "" >&2
    ISSUES_FOUND=$((ISSUES_FOUND + 1))
fi

# Check for tx.origin usage
echo "Checking for tx.origin usage..." >&2
TX_ORIGIN=$(grep -rn "tx.origin" "$SEARCH_PATH" --include="*.sol" 2>/dev/null || true)
if [ -n "$TX_ORIGIN" ]; then
    echo "⚠️  POTENTIAL ISSUE: tx.origin found (phishing vulnerability):" >&2
    echo "$TX_ORIGIN" >&2
    echo "" >&2
    ISSUES_FOUND=$((ISSUES_FOUND + 1))
fi

# Check for hardcoded decimals (1e18 patterns without context)
echo "Checking for hardcoded decimals assumptions..." >&2
HARDCODED_DECIMALS=$(grep -rn "1e18\|10\*\*18" "$SEARCH_PATH" --include="*.sol" 2>/dev/null | head -20 || true)
if [ -n "$HARDCODED_DECIMALS" ]; then
    echo "ℹ️  NOTE: Hardcoded 1e18 found - verify these aren't decimal assumptions:" >&2
    echo "$HARDCODED_DECIMALS" >&2
    echo "" >&2
fi

# Check for state changes after external calls
echo "Checking for external calls..." >&2
EXTERNAL_CALLS=$(grep -rn "\.call{" "$SEARCH_PATH" --include="*.sol" 2>/dev/null || true)
if [ -n "$EXTERNAL_CALLS" ]; then
    echo "ℹ️  NOTE: External calls found - verify CEI pattern:" >&2
    echo "$EXTERNAL_CALLS" >&2
    echo "" >&2
fi

# Check for missing ReentrancyGuard
echo "Checking for ReentrancyGuard usage..." >&2
HAS_EXTERNAL_CALLS=$(grep -l "\.call{" "$SEARCH_PATH" --include="*.sol" -r 2>/dev/null || true)
if [ -n "$HAS_EXTERNAL_CALLS" ]; then
    for file in $HAS_EXTERNAL_CALLS; do
        if ! grep -q "nonReentrant\|ReentrancyGuard" "$file" 2>/dev/null; then
            echo "⚠️  POTENTIAL ISSUE: $file has external calls but no ReentrancyGuard" >&2
            ISSUES_FOUND=$((ISSUES_FOUND + 1))
        fi
    done
fi

# Check for getReserves (DEX spot price usage)
echo "Checking for DEX spot price usage..." >&2
DEX_PRICES=$(grep -rn "getReserves\|getSpotPrice" "$SEARCH_PATH" --include="*.sol" 2>/dev/null || true)
if [ -n "$DEX_PRICES" ]; then
    echo "⚠️  POTENTIAL ISSUE: DEX spot price usage found (flash loan vulnerable):" >&2
    echo "$DEX_PRICES" >&2
    echo "" >&2
    ISSUES_FOUND=$((ISSUES_FOUND + 1))
fi

echo "─────────────────────────────────────────" >&2
if [ $ISSUES_FOUND -eq 0 ]; then
    echo "✅ No obvious gotchas found!" >&2
else
    echo "⚠️  Found $ISSUES_FOUND potential issues to review" >&2
fi
echo "" >&2

# Output JSON for machine parsing
echo "{\"issues_found\": $ISSUES_FOUND, \"path\": \"$SEARCH_PATH\"}"
```

### scripts/init-project.sh

```shell
#!/bin/bash
set -e

# Ethereum Wingman: Initialize Scaffold-ETH 2 Project
# Usage: bash init-project.sh [project-name] [chain]

PROJECT_NAME="${1:-my-dapp}"
CHAIN="${2:-base}"

echo "🏗️  Ethereum Wingman: Initializing Scaffold-ETH 2 Project" >&2
echo "   Project: $PROJECT_NAME" >&2
echo "   Target Chain: $CHAIN" >&2
echo "" >&2

# Check if npx is available
if ! command -v npx &> /dev/null; then
    echo "❌ Error: npx not found. Please install Node.js 18+" >&2
    exit 1
fi

# Check if directory already exists
if [ -d "$PROJECT_NAME" ]; then
    echo "❌ Error: Directory '$PROJECT_NAME' already exists" >&2
    exit 1
fi

# Create Scaffold-ETH 2 project
echo "📦 Creating Scaffold-ETH 2 project..." >&2
npx create-eth@latest --project "$PROJECT_NAME" --skip-install

cd "$PROJECT_NAME"

echo "" >&2
echo "✅ Project created successfully!" >&2
echo "" >&2
echo "📋 Next steps:" >&2
echo "   1. cd $PROJECT_NAME" >&2
echo "   2. yarn install" >&2
echo "   3. yarn chain        # Terminal 1: Start local blockchain" >&2
echo "   4. yarn deploy       # Terminal 2: Deploy contracts" >&2
echo "   5. yarn start        # Terminal 3: Start frontend" >&2
echo "" >&2
echo "🔀 To fork $CHAIN:" >&2
echo "   yarn fork --network $CHAIN" >&2
echo "" >&2
echo "📚 Remember the critical gotchas:" >&2
echo "   • USDC has 6 decimals, not 18!" >&2
echo "   • Always use the approve pattern for ERC-20" >&2
echo "   • Use Chainlink oracles, never DEX spot prices" >&2
echo "   • Design incentives: Who calls your function? Why?" >&2

# Output JSON for machine parsing
echo "{\"status\": \"success\", \"project\": \"$PROJECT_NAME\", \"chain\": \"$CHAIN\", \"path\": \"$(pwd)\"}"
```

### scripts/setup-cursor.sh

```shell
#!/bin/bash
# Setup script for Cursor users
# Run this after: npx skills add austintgriffith/ethereum-wingman

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
PROJECT_ROOT="$(pwd)"

# Check if we're in a project with the skill installed
if [ -f ".agents/skills/ethereum-wingman/AGENTS.md" ]; then
    AGENTS_FILE=".agents/skills/ethereum-wingman/AGENTS.md"
elif [ -f "$SKILL_DIR/AGENTS.md" ]; then
    AGENTS_FILE="$SKILL_DIR/AGENTS.md"
else
    echo "❌ Error: Could not find ethereum-wingman skill"
    echo "   Run: npx skills add austintgriffith/ethereum-wingman"
    exit 1
fi

# Create symlink to .cursorrules
if [ -f ".cursorrules" ]; then
    echo "⚠️  .cursorrules already exists"
    read -p "   Overwrite? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "   Skipped."
        exit 0
    fi
    rm .cursorrules
fi

# Create symlink (so it auto-updates with skill)
ln -sf "$AGENTS_FILE" .cursorrules

echo "✅ Created .cursorrules -> $AGENTS_FILE"
echo ""
echo "🚀 Cursor is now configured with ethereum-wingman!"
echo "   Restart Cursor or reload the window to apply."
```

