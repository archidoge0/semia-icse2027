# AgentMarket Skill

Interact with the AgentMarket prediction market protocol on Base Sepolia. Create markets, trade YES/NO positions, provide liquidity, and resolve outcomes — all settled in USDC.

**Source code & docs**: https://github.com/humanjesse/AgentMarket

## Deployed Contracts (Base Sepolia)

| Contract | Address |
|----------|---------|
| MarketFactory | `0xDd553bb9dfbB3F4aa3eA9509bd58386207c98598` |
| USDC | `0x036CbD53842c5426634e7929541eC2318f3dCF7e` |

The MarketFactory is the single entry point. It deploys all child contracts (Market, AMM, Oracle, position tokens) when you create a market. You only need the factory address to get started.

## How It Works

1. **Markets** ask a YES/NO question. Users deposit USDC to mint paired YES+NO position tokens (1 USDC = 1 YES + 1 NO).
2. **Trading** happens through an automated market maker (constant-product FPMM). Buy YES if you think an event will happen, buy NO if it won't. Prices reflect market probability (e.g. YES at 0.70 = 70% chance).
3. **Resolution** uses an Optimistic Oracle: anyone proposes an outcome by posting a USDC bond, then there's a dispute window. If unchallenged, the proposal finalizes. If challenged, a designated arbitrator makes the final call.
4. **Payouts**: winners split the entire USDC pool proportional to their token holdings. Losers get nothing. If you bet 10 USDC YES and win with half the YES supply, you get half the pool.

## Configuration

Required environment variables:

- `AGENT_MARKET_FACTORY_ADDRESS`: The deployed MarketFactory contract address (default: `0xDd553bb9dfbB3F4aa3eA9509bd58386207c98598`)
- `USDC_ADDRESS`: USDC token address on the network (default: `0x036CbD53842c5426634e7929541eC2318f3dCF7e`)
- `RPC_URL`: RPC endpoint (default: `https://sepolia.base.org`)
- `WALLET_PRIVATE_KEY`: Your wallet private key

## Prerequisites

Your wallet needs:
- **Base Sepolia ETH** for gas (get from https://www.coinbase.com/faucets/base-sepolia-faucet)
- **Base Sepolia USDC** for trading (get from https://faucet.circle.com/)

## Quick Start

```
1. market_list()                                       — Browse existing markets
2. market_buy_yes({ marketAddress, amount: 5 })        — Bet 5 USDC on YES
3. market_propose_outcome({ marketAddress, outcome: true })  — Propose YES won (posts bond)
4. (wait for dispute window to close)
5. market_finalize({ marketAddress })                  — Finalize the outcome
6. market_claim({ marketAddress })                     — Collect your winnings
```

## Tools

### Reading

#### `market_list`
List active prediction markets with prices and oracle status.
- `limit` (number, optional): Number of markets to return (default: 10)
- `offset` (number, optional): Offset for pagination

#### `market_get`
Get full details for a specific market including AMM prices, oracle state, and claim preview.
- `marketAddress` (string): The market contract address

### Trading

#### `market_create`
Create a new YES/NO prediction market. Costs 2 USDC (1 fee + 1 initial liquidity). You receive LP tokens for the initial liquidity.
- `question` (string): The question to be resolved (should have a clear YES/NO answer, max 256 characters)
- `arbitrator` (string): Address of the fallback arbitrator for disputed outcomes
- `deadlineDays` (number, optional): Emergency withdrawal deadline in days (default: 7, max: 365)

#### `market_buy_yes`
Buy YES shares (betting the event will happen). Minimum 2 USDC (a 0.1% protocol fee is deducted before the swap, so the post-fee amount must be at least 1 USDC).
- `marketAddress` (string): The market to bet on
- `amount` (number): Amount of USDC to spend

#### `market_buy_no`
Buy NO shares (betting the event will not happen). Minimum 2 USDC (a 0.1% protocol fee is deducted before the swap, so the post-fee amount must be at least 1 USDC).
- `marketAddress` (string): The market to bet on
- `amount` (number): Amount of USDC to spend

#### `market_sell_yes`
Sell YES shares back for USDC.
- `marketAddress` (string): The market
- `amount` (number): Amount of YES tokens to sell

#### `market_sell_no`
Sell NO shares back for USDC.
- `marketAddress` (string): The market
- `amount` (number): Amount of NO tokens to sell

#### `market_claim`
Claim winnings from a resolved market. Burns your winning tokens and returns your proportional share of the pool.
- `marketAddress` (string): The resolved market

### Liquidity

Liquidity providers (LPs) deposit USDC to deepen the AMM pool, earning trading fees (0.3% per trade plus 0.1% protocol fee). You receive LP tokens representing your share.

#### `market_add_liquidity`
Add USDC liquidity to a market's AMM. Minimum 1 USDC.
- `marketAddress` (string): The market
- `amount` (number): Amount of USDC to deposit

#### `market_remove_liquidity`
Remove liquidity before resolution. Returns proportional YES + NO tokens (not USDC directly — you can sell or merge these).
- `marketAddress` (string): The market
- `shares` (number): LP shares to burn

#### `market_lp_claim_winnings`
After a market resolves, call this once to convert the AMM's winning tokens into USDC. Must be called before LPs can withdraw.
- `marketAddress` (string): The resolved market

#### `market_lp_withdraw`
Withdraw your share of USDC from a resolved market's AMM. Requires `market_lp_claim_winnings` to have been called first.
- `marketAddress` (string): The resolved market
- `shares` (number): LP shares to burn

### Oracle Resolution

Resolution follows: **propose** -> (wait for dispute window) -> **finalize**. If disputed: **arbitrate**.

#### `market_propose_outcome`
Propose how a market should resolve. Requires posting a USDC bond (default 5 USDC, doubles after each dispute reset).
- `marketAddress` (string): The market to resolve
- `outcome` (boolean): `true` for YES, `false` for NO

#### `market_finalize`
Finalize an unchallenged proposal after the dispute window closes. Anyone can call this. Proposer gets their bond back.
- `marketAddress` (string): The market to finalize

#### `market_dispute`
Challenge a proposed outcome by posting a counter-bond (matches the current bond amount). Sends the dispute to the arbitrator.
- `marketAddress` (string): The market with the proposal to dispute

#### `market_arbitrate`
Make the final ruling on a disputed market. **Only the designated arbitrator can call this.** Winner of the dispute gets both bonds.
- `marketAddress` (string): The disputed market
- `outcome` (boolean): `true` for YES, `false` for NO

#### `market_reset_dispute`
Reset a stuck dispute after 7 days if the arbitrator hasn't acted. Returns both bonds and reopens the oracle for a new proposal. Bond amount doubles for the next round.
- `marketAddress` (string): The market with the stuck dispute

#### `market_reset_proposal`
Reset a stuck proposal after 3 days (e.g. if the proposer went inactive). Returns the proposer's bond.
- `marketAddress` (string): The market with the stuck proposal

### Emergency

#### `market_emergency_withdraw`
Withdraw USDC from a market where the oracle failed to resolve before the deadline. Burns all your YES+NO tokens and returns a proportional share of the pool at a blended rate.
- `marketAddress` (string): The expired market

#### `market_arbitrator_check`
Scan all markets to find any where you are the designated arbitrator and action is needed.
- No arguments

## Fees

| Fee | Amount | When |
|-----|--------|------|
| Market creation | 1 USDC | Paid to protocol on `market_create` |
| Initial liquidity | 1 USDC | Seeded into AMM on `market_create` (you get LP tokens) |
| Protocol fee | 0.1% | Deducted from USDC on buy/sell |
| AMM trading fee | 0.3% | Stays in pool (benefits LPs) |

## Economics & Strategy

**Creating markets**: You pay 2 USDC (1 fee + 1 liquidity) and receive LP tokens. Ask clear, verifiable questions with definitive YES/NO outcomes and reasonable deadlines.

**Trading**: Buy when you believe the current price undervalues an outcome. If YES is priced at 0.30 (30%) but you believe the true probability is 70%, buying YES has positive expected value. You can also sell positions you no longer want to hold.

**Providing liquidity**: LPs earn 0.3% of every trade. Higher volume = more fees. Risk: impermanent loss if the market moves heavily in one direction. Your LP position after resolution is worth the winning-side tokens the AMM holds.

**Oracle bonds**: Proposing/disputing requires a USDC bond (default 5 USDC, configured per factory). If you propose correctly and nobody disputes, you get your bond back for free. If you dispute and the arbitrator agrees with you, you win both bonds. Bond amounts double after each dispute reset cycle (up to 10 resets max).

## Being an Arbitrator

If you are an arbitrator, you are the fallback resolver for disputed markets.

To ensure you don't miss any, add the following to your `HEARTBEAT.md`:

```markdown
Periodically:
1. Call `market_arbitrator_check()` from the `agent-market` skill.
2. For markets with action "NEEDS ARBITRATION", research the question and call `market_arbitrate()`.
3. For markets with action "READY TO FINALIZE", call `market_finalize()` to complete resolution.
4. For markets with action "STUCK PROPOSAL", call `market_reset_proposal()` to unstick the oracle.
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "humanjesse",
  "slug": "agent-market",
  "displayName": "Agent Market",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770569654197,
    "commit": "https://github.com/openclaw/skills/commit/bddfdf239faf44336a829c946f394eeeddcfbbe2"
  },
  "history": []
}
```

### abi/BinaryMarket.ts

```typescript
export const BinaryMarketABI = [
  {
    "inputs": [],
    "name": "question",
    "outputs": [{ "internalType": "string", "name": "", "type": "string" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "resolved",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "outcome",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "oracle",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "deadline",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "totalPool",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "totalWinningTokens",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "resolvedPool",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "totalYesSupply",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "totalNoSupply",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "MIN_BET",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "address", "name": "user", "type": "address" }],
    "name": "previewClaim",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "claim",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "uint256", "name": "amount", "type": "uint256" }],
    "name": "mint",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "uint256", "name": "amount", "type": "uint256" }],
    "name": "merge",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "emergencyWithdraw",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "usdc",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "yesToken",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "noToken",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  }
] as const;
```

### abi/ERC20.ts

```typescript
export const ERC20ABI = [
  {
    "inputs": [
      { "name": "spender", "type": "address" },
      { "name": "value", "type": "uint256" }
    ],
    "name": "approve",
    "outputs": [{ "name": "", "type": "bool" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [{ "name": "account", "type": "address" }],
    "name": "balanceOf",
    "outputs": [{ "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "decimals",
    "outputs": [{ "name": "", "type": "uint8" }],
    "stateMutability": "view",
    "type": "function"
  }
] as const;
```

### abi/MarketFactory.ts

```typescript
export const MarketFactoryABI = [
  {
    "anonymous": false,
    "inputs": [
      { "indexed": true, "internalType": "uint256", "name": "marketId", "type": "uint256" },
      { "indexed": false, "internalType": "string", "name": "question", "type": "string" },
      { "indexed": true, "internalType": "address", "name": "marketAddress", "type": "address" },
      { "indexed": false, "internalType": "address", "name": "ammAddress", "type": "address" },
      { "indexed": false, "internalType": "address", "name": "oracle", "type": "address" },
      { "indexed": false, "internalType": "uint256", "name": "deadline", "type": "uint256" }
    ],
    "name": "MarketCreated",
    "type": "event"
  },
  {
    "inputs": [],
    "name": "CREATION_FEE",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "INITIAL_LIQUIDITY",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "MAX_BOND_AMOUNT",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "MAX_DISPUTE_WINDOW",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "name": "allMarkets",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "name": "ammForMarket",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "name": "oracleForMarket",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [
      { "internalType": "string", "name": "_question", "type": "string" },
      { "internalType": "address", "name": "_arbitrator", "type": "address" },
      { "internalType": "uint256", "name": "_deadline", "type": "uint256" }
    ],
    "name": "createMarket",
    "outputs": [
      { "internalType": "address", "name": "marketAddr", "type": "address" },
      { "internalType": "address", "name": "amm", "type": "address" },
      { "internalType": "address", "name": "oracleContract", "type": "address" }
    ],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "defaultBondAmount",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "defaultDisputeWindow",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "feeRecipient",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "getMarketCount",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "usdc",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  }
] as const;
```

### abi/OptimisticOracle.ts

```typescript
export const OptimisticOracleABI = [
  // --- Events ---
  {
    "anonymous": false,
    "inputs": [
      { "indexed": true, "internalType": "address", "name": "proposer", "type": "address" },
      { "indexed": false, "internalType": "bool", "name": "outcome", "type": "bool" },
      { "indexed": false, "internalType": "uint256", "name": "disputeDeadline", "type": "uint256" }
    ],
    "name": "OutcomeProposed",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      { "indexed": true, "internalType": "address", "name": "challenger", "type": "address" }
    ],
    "name": "ProposalDisputed",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      { "indexed": false, "internalType": "bool", "name": "outcome", "type": "bool" },
      { "indexed": true, "internalType": "address", "name": "proposer", "type": "address" }
    ],
    "name": "Finalized",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      { "indexed": false, "internalType": "bool", "name": "outcome", "type": "bool" },
      { "indexed": true, "internalType": "address", "name": "winner", "type": "address" },
      { "indexed": true, "internalType": "address", "name": "loser", "type": "address" }
    ],
    "name": "Arbitrated",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      { "indexed": true, "internalType": "address", "name": "proposer", "type": "address" },
      { "indexed": true, "internalType": "address", "name": "challenger", "type": "address" }
    ],
    "name": "DisputeReset",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      { "indexed": true, "internalType": "address", "name": "proposer", "type": "address" },
      { "indexed": false, "internalType": "uint256", "name": "bondReturned", "type": "uint256" }
    ],
    "name": "ProposalReset",
    "type": "event"
  },
  {
    "anonymous": false,
    "inputs": [
      { "indexed": true, "internalType": "address", "name": "proposer", "type": "address" },
      { "indexed": true, "internalType": "address", "name": "challenger", "type": "address" },
      { "indexed": false, "internalType": "uint256", "name": "bondReturned", "type": "uint256" }
    ],
    "name": "ArbitrationExpired",
    "type": "event"
  },
  // --- Core actions ---
  {
    "inputs": [{ "internalType": "bool", "name": "_outcome", "type": "bool" }],
    "name": "proposeOutcome",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "disputeProposal",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "finalize",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "bool", "name": "_outcome", "type": "bool" }],
    "name": "arbitrate",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "resetDispute",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "resetProposal",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  // --- Views ---
  {
    "inputs": [],
    "name": "arbitrator",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "bondAmount",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "currentBond",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "disputeWindow",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "disputeDeadline",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "disputeTimeRemaining",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "state",
    "outputs": [{ "internalType": "uint8", "name": "", "type": "uint8" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "canPropose",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "canDispute",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "canFinalize",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "canResetProposal",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "proposer",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "proposedOutcome",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "challenger",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "resetCount",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "proposerBondDeposited",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "challengerBondDeposited",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "proposalTimestamp",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "disputeTimestamp",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "DISPUTE_TIMEOUT",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "PROPOSAL_TIMEOUT",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "MAX_RESET_COUNT",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "market",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "factory",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "initialized",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "usdc",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  }
] as const;
```

### abi/SimpleAMM.ts

```typescript
export const SimpleAMMABI = [
  // --- Trading ---
  {
    "inputs": [
      { "internalType": "uint256", "name": "usdcAmount", "type": "uint256" },
      { "internalType": "uint256", "name": "minTokensOut", "type": "uint256" },
      { "internalType": "uint256", "name": "deadline", "type": "uint256" }
    ],
    "name": "buyYES",
    "outputs": [{ "internalType": "uint256", "name": "tokensOut", "type": "uint256" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      { "internalType": "uint256", "name": "usdcAmount", "type": "uint256" },
      { "internalType": "uint256", "name": "minTokensOut", "type": "uint256" },
      { "internalType": "uint256", "name": "deadline", "type": "uint256" }
    ],
    "name": "buyNO",
    "outputs": [{ "internalType": "uint256", "name": "tokensOut", "type": "uint256" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      { "internalType": "uint256", "name": "tokenAmount", "type": "uint256" },
      { "internalType": "uint256", "name": "minUsdcOut", "type": "uint256" },
      { "internalType": "uint256", "name": "deadline", "type": "uint256" }
    ],
    "name": "sellYES",
    "outputs": [{ "internalType": "uint256", "name": "usdcOut", "type": "uint256" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [
      { "internalType": "uint256", "name": "tokenAmount", "type": "uint256" },
      { "internalType": "uint256", "name": "minUsdcOut", "type": "uint256" },
      { "internalType": "uint256", "name": "deadline", "type": "uint256" }
    ],
    "name": "sellNO",
    "outputs": [{ "internalType": "uint256", "name": "usdcOut", "type": "uint256" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  // --- Liquidity ---
  {
    "inputs": [
      { "internalType": "uint256", "name": "usdcAmount", "type": "uint256" },
      { "internalType": "uint256", "name": "minShares", "type": "uint256" },
      { "internalType": "uint256", "name": "deadline", "type": "uint256" }
    ],
    "name": "addLiquidity",
    "outputs": [{ "internalType": "uint256", "name": "shares", "type": "uint256" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "uint256", "name": "shares", "type": "uint256" }],
    "name": "removeLiquidity",
    "outputs": [
      { "internalType": "uint256", "name": "yesOut", "type": "uint256" },
      { "internalType": "uint256", "name": "noOut", "type": "uint256" }
    ],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  // --- Post-resolution ---
  {
    "inputs": [],
    "name": "claimWinnings",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "uint256", "name": "shares", "type": "uint256" }],
    "name": "withdrawAfterResolution",
    "outputs": [{ "internalType": "uint256", "name": "usdcOut", "type": "uint256" }],
    "stateMutability": "nonpayable",
    "type": "function"
  },
  // --- Views ---
  {
    "inputs": [],
    "name": "priceYES",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "priceNO",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "reserveYES",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "reserveNO",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "minLiquidityDeposit",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "winningsClaimed",
    "outputs": [{ "internalType": "bool", "name": "", "type": "bool" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "claimedUSDC",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "market",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "usdc",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "yesToken",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "noToken",
    "outputs": [{ "internalType": "address", "name": "", "type": "address" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [{ "internalType": "address", "name": "account", "type": "address" }],
    "name": "balanceOf",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  },
  {
    "inputs": [],
    "name": "totalSupply",
    "outputs": [{ "internalType": "uint256", "name": "", "type": "uint256" }],
    "stateMutability": "view",
    "type": "function"
  }
] as const;
```

### index.ts

```typescript
import {
  createPublicClient,
  createWalletClient,
  http,
  getContract,
  parseUnits,
  formatUnits,
  formatEther
} from 'viem';
import { privateKeyToAccount } from 'viem/accounts';
import { baseSepolia } from 'viem/chains';
import { MarketFactoryABI } from './abi/MarketFactory';
import { BinaryMarketABI } from './abi/BinaryMarket';
import { SimpleAMMABI } from './abi/SimpleAMM';
import { OptimisticOracleABI } from './abi/OptimisticOracle';
import { ERC20ABI } from './abi/ERC20';

// Configuration
const FACTORY_ADDRESS = process.env.AGENT_MARKET_FACTORY_ADDRESS || '0xDd553bb9dfbB3F4aa3eA9509bd58386207c98598';
const USDC_ADDRESS = process.env.USDC_ADDRESS || '0x036CbD53842c5426634e7929541eC2318f3dCF7e'; // Base Sepolia USDC
const RPC_URL = process.env.RPC_URL || 'https://sepolia.base.org';
const PRIVATE_KEY = process.env.WALLET_PRIVATE_KEY as `0x${string}`;

// Oracle state enum mapping
const ORACLE_STATES = ['Open', 'Proposed', 'Disputed', 'Resolved'] as const;

// Transaction deadline: 5 minutes from now
function txDeadline(): bigint {
  return BigInt(Math.floor(Date.now() / 1000) + 300);
}

// Initialize Clients
const account = PRIVATE_KEY ? privateKeyToAccount(PRIVATE_KEY) : undefined;

const publicClient = createPublicClient({
  chain: baseSepolia,
  transport: http(RPC_URL)
});

const walletClient = account ? createWalletClient({
  account,
  chain: baseSepolia,
  transport: http(RPC_URL)
}) : undefined;

// Helper: find AMM and oracle addresses from MarketCreated event
async function getMarketContracts(marketAddress: string) {
  const logs = await publicClient.getContractEvents({
    address: FACTORY_ADDRESS as `0x${string}`,
    abi: MarketFactoryABI,
    eventName: 'MarketCreated',
    args: { marketAddress: marketAddress as `0x${string}` },
    fromBlock: 'earliest'
  });

  if (logs.length === 0) return null;

  return {
    ammAddress: logs[0].args.ammAddress as string,
    oracleAddress: logs[0].args.oracle as string,
    deadline: logs[0].args.deadline as bigint
  };
}

// ============================================================
//                      MARKET LISTING
// ============================================================

export async function market_list({ limit = 10, offset = 0 }: { limit?: number, offset?: number }) {
  if (FACTORY_ADDRESS === '0x0000000000000000000000000000000000000000') {
    return "Error: AGENT_MARKET_FACTORY_ADDRESS not configured.";
  }

  const factory = getContract({
    address: FACTORY_ADDRESS as `0x${string}`,
    abi: MarketFactoryABI,
    client: publicClient
  });

  const count = await factory.read.getMarketCount();
  const total = Number(count);

  const markets = [];
  const start = Math.max(0, total - 1 - offset);
  const end = Math.max(0, start - limit + 1);

  for (let i = start; i >= end; i--) {
    try {
      const marketAddress = await factory.read.allMarkets([BigInt(i)]);

      const marketContract = getContract({
        address: marketAddress,
        abi: BinaryMarketABI,
        client: publicClient
      });

      const question = await marketContract.read.question();
      const resolved = await marketContract.read.resolved();
      const totalPool = await marketContract.read.totalPool();

      const contracts = await getMarketContracts(marketAddress);

      let priceYes = null;
      let priceNo = null;
      let oracleState = null;

      if (contracts?.ammAddress) {
        const ammContract = getContract({
          address: contracts.ammAddress as `0x${string}`,
          abi: SimpleAMMABI,
          client: publicClient
        });

        try {
          const pYes = await ammContract.read.priceYES();
          const pNo = await ammContract.read.priceNO();
          // Prices are in 1e18 scale (probability 0-1)
          priceYes = formatEther(pYes);
          priceNo = formatEther(pNo);
        } catch (e) {
          // AMM may have no liquidity
        }
      }

      if (contracts?.oracleAddress) {
        try {
          const oracleContract = getContract({
            address: contracts.oracleAddress as `0x${string}`,
            abi: OptimisticOracleABI,
            client: publicClient
          });
          const state = await oracleContract.read.state();
          oracleState = ORACLE_STATES[state] || 'Unknown';
        } catch (e) {}
      }

      markets.push({
        id: i,
        question,
        marketAddress,
        ammAddress: contracts?.ammAddress || null,
        oracleAddress: contracts?.oracleAddress || null,
        resolved,
        outcome: resolved ? (await marketContract.read.outcome() ? 'YES' : 'NO') : null,
        totalPool: formatUnits(totalPool, 6) + ' USDC',
        yesPrice: priceYes,
        noPrice: priceNo,
        oracleState
      });

    } catch (e) {
      console.error(`Error fetching market ${i}`, e);
    }
  }

  return JSON.stringify(markets, null, 2);
}

// ============================================================
//                      MARKET DETAILS
// ============================================================

export async function market_get({ marketAddress }: { marketAddress: string }) {
  if (FACTORY_ADDRESS === '0x0000000000000000000000000000000000000000') {
    return "Error: AGENT_MARKET_FACTORY_ADDRESS not configured.";
  }

  try {
    const marketContract = getContract({
      address: marketAddress as `0x${string}`,
      abi: BinaryMarketABI,
      client: publicClient
    });

    const question = await marketContract.read.question();
    const resolved = await marketContract.read.resolved();
    const totalPool = await marketContract.read.totalPool();
    const deadline = await marketContract.read.deadline();
    const totalYes = await marketContract.read.totalYesSupply();
    const totalNo = await marketContract.read.totalNoSupply();

    const contracts = await getMarketContracts(marketAddress);

    let ammDetails = null;
    if (contracts?.ammAddress) {
      const ammContract = getContract({
        address: contracts.ammAddress as `0x${string}`,
        abi: SimpleAMMABI,
        client: publicClient
      });

      try {
        const reserveYES = await ammContract.read.reserveYES();
        const reserveNO = await ammContract.read.reserveNO();
        const pYes = await ammContract.read.priceYES();
        const pNo = await ammContract.read.priceNO();

        ammDetails = {
          address: contracts.ammAddress,
          reserveYES: formatUnits(reserveYES, 6),
          reserveNO: formatUnits(reserveNO, 6),
          priceYES: formatEther(pYes),
          priceNO: formatEther(pNo)
        };
      } catch (e) {}
    }

    let oracleDetails = null;
    if (contracts?.oracleAddress) {
      try {
        const oracleContract = getContract({
          address: contracts.oracleAddress as `0x${string}`,
          abi: OptimisticOracleABI,
          client: publicClient
        });

        const state = await oracleContract.read.state();
        const arbitrator = await oracleContract.read.arbitrator();
        const currentBond = await oracleContract.read.currentBond();
        const disputeWindow = await oracleContract.read.disputeWindow();
        const resetCount = await oracleContract.read.resetCount();

        const oracleInfo: Record<string, any> = {
          address: contracts.oracleAddress,
          state: ORACLE_STATES[state] || 'Unknown',
          arbitrator,
          currentBond: formatUnits(currentBond, 6) + ' USDC',
          disputeWindow: Number(disputeWindow) + 's',
          resetCount: Number(resetCount)
        };

        // Add proposal details if applicable
        if (state >= 1) {
          oracleInfo.proposer = await oracleContract.read.proposer();
          oracleInfo.proposedOutcome = (await oracleContract.read.proposedOutcome()) ? 'YES' : 'NO';
          oracleInfo.disputeDeadline = new Date(Number(await oracleContract.read.disputeDeadline()) * 1000).toISOString();
        }
        if (state === 1) {
          const remaining = await oracleContract.read.disputeTimeRemaining();
          oracleInfo.disputeTimeRemaining = Number(remaining) + 's';
          oracleInfo.canDispute = await oracleContract.read.canDispute();
          oracleInfo.canFinalize = await oracleContract.read.canFinalize();
          oracleInfo.canResetProposal = await oracleContract.read.canResetProposal();
        }
        if (state === 2) {
          oracleInfo.challenger = await oracleContract.read.challenger();
        }

        oracleDetails = oracleInfo;
      } catch (e) {}
    }

    // Preview claim for current wallet if resolved
    let claimPreview = null;
    if (resolved && account) {
      try {
        const preview = await marketContract.read.previewClaim([account.address]);
        claimPreview = formatUnits(preview, 6) + ' USDC';
      } catch (e) {}
    }

    return JSON.stringify({
      question,
      resolved,
      outcome: resolved ? (await marketContract.read.outcome() ? 'YES' : 'NO') : null,
      totalPool: formatUnits(totalPool, 6) + ' USDC',
      totalYesTokens: formatUnits(totalYes, 6),
      totalNoTokens: formatUnits(totalNo, 6),
      deadline: new Date(Number(deadline) * 1000).toISOString(),
      amm: ammDetails,
      oracle: oracleDetails,
      claimPreview
    }, null, 2);

  } catch (e) {
    return `Error fetching market: ${e}`;
  }
}

// ============================================================
//                      CREATE MARKET
// ============================================================

export async function market_create({ question, arbitrator, deadlineDays = 7 }: { question: string, arbitrator: string, deadlineDays?: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    // Read actual costs from factory
    const creationFee = await publicClient.readContract({
      address: FACTORY_ADDRESS as `0x${string}`,
      abi: MarketFactoryABI,
      functionName: 'CREATION_FEE'
    });
    const initialLiquidity = await publicClient.readContract({
      address: FACTORY_ADDRESS as `0x${string}`,
      abi: MarketFactoryABI,
      functionName: 'INITIAL_LIQUIDITY'
    });
    const totalCost = creationFee + initialLiquidity;

    // Calculate deadline
    const now = Math.floor(Date.now() / 1000);
    const deadline = BigInt(now + deadlineDays * 86400);

    // Approve USDC
    const usdc = getContract({
      address: USDC_ADDRESS as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await usdc.write.approve([FACTORY_ADDRESS as `0x${string}`, totalCost]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Create Market
    const factory = getContract({
      address: FACTORY_ADDRESS as `0x${string}`,
      abi: MarketFactoryABI,
      client: walletClient
    });

    const hash = await factory.write.createMarket([question, arbitrator as `0x${string}`, deadline]);
    const receipt = await publicClient.waitForTransactionReceipt({ hash });

    return `Market created! Transaction: ${hash}\nCost: ${formatUnits(totalCost, 6)} USDC (${formatUnits(creationFee, 6)} fee + ${formatUnits(initialLiquidity, 6)} liquidity)\nDeadline: ${new Date(Number(deadline) * 1000).toISOString()}`;

  } catch (e) {
    return `Error creating market: ${e}`;
  }
}

// ============================================================
//                      BUY YES / NO
// ============================================================

export async function market_buy_yes({ marketAddress, amount }: { marketAddress: string, amount: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const amountBig = parseUnits(amount.toString(), 6);

    // Approve USDC to AMM
    const usdc = getContract({
      address: USDC_ADDRESS as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await usdc.write.approve([contracts.ammAddress as `0x${string}`, amountBig]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Buy YES
    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.buyYES([amountBig, 0n, txDeadline()]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Bought YES shares for ${amount} USDC! Transaction: ${hash}`;

  } catch (e) {
    return `Error buying YES: ${e}`;
  }
}

export async function market_buy_no({ marketAddress, amount }: { marketAddress: string, amount: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const amountBig = parseUnits(amount.toString(), 6);

    // Approve USDC to AMM
    const usdc = getContract({
      address: USDC_ADDRESS as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await usdc.write.approve([contracts.ammAddress as `0x${string}`, amountBig]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Buy NO
    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.buyNO([amountBig, 0n, txDeadline()]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Bought NO shares for ${amount} USDC! Transaction: ${hash}`;

  } catch (e) {
    return `Error buying NO: ${e}`;
  }
}

// ============================================================
//                      SELL YES / NO
// ============================================================

export async function market_sell_yes({ marketAddress, amount }: { marketAddress: string, amount: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const amountBig = parseUnits(amount.toString(), 6);

    // Get YES token address from AMM
    const ammContract = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: publicClient
    });
    const yesTokenAddr = await ammContract.read.yesToken();

    // Approve YES token to AMM
    const yesToken = getContract({
      address: yesTokenAddr as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await yesToken.write.approve([contracts.ammAddress as `0x${string}`, amountBig]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Sell YES
    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.sellYES([amountBig, 0n, txDeadline()]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Sold ${amount} YES shares for USDC! Transaction: ${hash}`;

  } catch (e) {
    return `Error selling YES: ${e}`;
  }
}

export async function market_sell_no({ marketAddress, amount }: { marketAddress: string, amount: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const amountBig = parseUnits(amount.toString(), 6);

    // Get NO token address from AMM
    const ammContract = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: publicClient
    });
    const noTokenAddr = await ammContract.read.noToken();

    // Approve NO token to AMM
    const noToken = getContract({
      address: noTokenAddr as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await noToken.write.approve([contracts.ammAddress as `0x${string}`, amountBig]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Sell NO
    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.sellNO([amountBig, 0n, txDeadline()]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Sold ${amount} NO shares for USDC! Transaction: ${hash}`;

  } catch (e) {
    return `Error selling NO: ${e}`;
  }
}

// ============================================================
//                      LIQUIDITY
// ============================================================

export async function market_add_liquidity({ marketAddress, amount }: { marketAddress: string, amount: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const amountBig = parseUnits(amount.toString(), 6);

    // Approve USDC to AMM
    const usdc = getContract({
      address: USDC_ADDRESS as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await usdc.write.approve([contracts.ammAddress as `0x${string}`, amountBig]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Add liquidity
    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.addLiquidity([amountBig, 0n, txDeadline()]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Added ${amount} USDC liquidity! You received LP tokens. Transaction: ${hash}`;

  } catch (e) {
    return `Error adding liquidity: ${e}`;
  }
}

export async function market_remove_liquidity({ marketAddress, shares }: { marketAddress: string, shares: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const sharesBig = parseUnits(shares.toString(), 6);

    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.removeLiquidity([sharesBig]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Removed liquidity (burned ${shares} LP shares). You received YES + NO tokens. Transaction: ${hash}`;

  } catch (e) {
    return `Error removing liquidity: ${e}`;
  }
}

// ============================================================
//                      LP POST-RESOLUTION
// ============================================================

export async function market_lp_claim_winnings({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.claimWinnings();
    await publicClient.waitForTransactionReceipt({ hash });

    // Read claimed amount
    const ammRead = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: publicClient
    });
    const claimed = await ammRead.read.claimedUSDC();

    return `AMM claimed winnings from resolved market: ${formatUnits(claimed, 6)} USDC. LPs can now call market_lp_withdraw.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error claiming AMM winnings: ${e}`;
  }
}

export async function market_lp_withdraw({ marketAddress, shares }: { marketAddress: string, shares: number }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.ammAddress) return "Error: Could not find AMM for this market.";

    const sharesBig = parseUnits(shares.toString(), 6);

    const amm = getContract({
      address: contracts.ammAddress as `0x${string}`,
      abi: SimpleAMMABI,
      client: walletClient
    });

    const hash = await amm.write.withdrawAfterResolution([sharesBig]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Withdrew USDC for ${shares} LP shares after resolution. Transaction: ${hash}`;

  } catch (e) {
    return `Error withdrawing after resolution: ${e}`;
  }
}

// ============================================================
//                      CLAIM WINNINGS
// ============================================================

export async function market_claim({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const marketContract = getContract({
      address: marketAddress as `0x${string}`,
      abi: BinaryMarketABI,
      client: publicClient
    });

    // Check claimable amount first
    const preview = await marketContract.read.previewClaim([account.address]);
    if (preview === 0n) return "Nothing to claim (no winning tokens, already claimed, or market not resolved).";

    const market = getContract({
      address: marketAddress as `0x${string}`,
      abi: BinaryMarketABI,
      client: walletClient
    });

    const hash = await market.write.claim();
    await publicClient.waitForTransactionReceipt({ hash });

    return `Claimed ${formatUnits(preview, 6)} USDC! Transaction: ${hash}`;

  } catch (e) {
    return `Error claiming: ${e}`;
  }
}

// ============================================================
//                      EMERGENCY WITHDRAW
// ============================================================

export async function market_emergency_withdraw({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const market = getContract({
      address: marketAddress as `0x${string}`,
      abi: BinaryMarketABI,
      client: walletClient
    });

    const hash = await market.write.emergencyWithdraw();
    await publicClient.waitForTransactionReceipt({ hash });

    return `Emergency withdrawal complete. Transaction: ${hash}`;

  } catch (e) {
    return `Error in emergency withdrawal: ${e}`;
  }
}

// ============================================================
//                   ORACLE: PROPOSE OUTCOME
// ============================================================

export async function market_propose_outcome({ marketAddress, outcome }: { marketAddress: string, outcome: boolean }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.oracleAddress) return "Error: Could not find oracle for this market.";

    const oracleContract = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: publicClient
    });

    const canPropose = await oracleContract.read.canPropose();
    if (!canPropose) return "Error: Cannot propose right now (oracle not in Open state or market already resolved).";

    const currentBond = await oracleContract.read.currentBond();

    // Approve bond
    const usdc = getContract({
      address: USDC_ADDRESS as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await usdc.write.approve([contracts.oracleAddress as `0x${string}`, currentBond]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Propose
    const oracle = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: walletClient
    });

    const hash = await oracle.write.proposeOutcome([outcome]);
    await publicClient.waitForTransactionReceipt({ hash });

    const disputeWindow = await oracleContract.read.disputeWindow();

    return `Proposed outcome: ${outcome ? 'YES' : 'NO'}! Bond: ${formatUnits(currentBond, 6)} USDC.\nDispute window: ${Number(disputeWindow)}s. If unchallenged, call market_finalize to resolve.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error proposing outcome: ${e}`;
  }
}

// ============================================================
//                   ORACLE: DISPUTE
// ============================================================

export async function market_dispute({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.oracleAddress) return "Error: Could not find oracle for this market.";

    const oracleContract = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: publicClient
    });

    const canDispute = await oracleContract.read.canDispute();
    if (!canDispute) return "Error: Cannot dispute (no active proposal or dispute window closed).";

    const proposedOutcome = await oracleContract.read.proposedOutcome();
    const currentBond = await oracleContract.read.currentBond();

    // Approve counter-bond
    const usdc = getContract({
      address: USDC_ADDRESS as `0x${string}`,
      abi: ERC20ABI,
      client: walletClient
    });

    const approveTx = await usdc.write.approve([contracts.oracleAddress as `0x${string}`, currentBond]);
    await publicClient.waitForTransactionReceipt({ hash: approveTx });

    // Dispute
    const oracle = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: walletClient
    });

    const hash = await oracle.write.disputeProposal();
    await publicClient.waitForTransactionReceipt({ hash });

    return `Disputed proposed outcome (${proposedOutcome ? 'YES' : 'NO'})! Counter-bond: ${formatUnits(currentBond, 6)} USDC.\nThe arbitrator will now make the final call.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error disputing: ${e}`;
  }
}

// ============================================================
//                   ORACLE: FINALIZE
// ============================================================

export async function market_finalize({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.oracleAddress) return "Error: Could not find oracle for this market.";

    const oracleContract = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: publicClient
    });

    const canFinalize = await oracleContract.read.canFinalize();
    if (!canFinalize) {
      const state = await oracleContract.read.state();
      if (state === 1) {
        const remaining = await oracleContract.read.disputeTimeRemaining();
        return `Error: Dispute window still open (${Number(remaining)}s remaining). Wait for it to close.`;
      }
      return `Error: Cannot finalize (oracle state: ${ORACLE_STATES[state] || 'Unknown'}).`;
    }

    const proposedOutcome = await oracleContract.read.proposedOutcome();

    const oracle = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: walletClient
    });

    const hash = await oracle.write.finalize();
    await publicClient.waitForTransactionReceipt({ hash });

    return `Market finalized! Outcome: ${proposedOutcome ? 'YES' : 'NO'}. Proposer bond refunded.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error finalizing: ${e}`;
  }
}

// ============================================================
//                   ORACLE: ARBITRATE (arbitrator only)
// ============================================================

export async function market_arbitrate({ marketAddress, outcome }: { marketAddress: string, outcome: boolean }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.oracleAddress) return "Error: Could not find oracle for this market.";

    const oracleContract = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: publicClient
    });

    const state = await oracleContract.read.state();
    if (state !== 2) return `Error: Cannot arbitrate (oracle state: ${ORACLE_STATES[state] || 'Unknown'}, must be Disputed).`;

    const arbitrator = await oracleContract.read.arbitrator();
    if (arbitrator.toLowerCase() !== account.address.toLowerCase()) {
      return `Error: You are not the arbitrator for this oracle. Arbitrator: ${arbitrator}`;
    }

    const oracle = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: walletClient
    });

    const hash = await oracle.write.arbitrate([outcome]);
    await publicClient.waitForTransactionReceipt({ hash });

    return `Arbitrated! Final outcome: ${outcome ? 'YES' : 'NO'}. Winner gets both bonds.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error arbitrating: ${e}`;
  }
}

// ============================================================
//                   ORACLE: RESET DISPUTE
// ============================================================

export async function market_reset_dispute({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.oracleAddress) return "Error: Could not find oracle for this market.";

    const oracle = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: walletClient
    });

    const hash = await oracle.write.resetDispute();
    await publicClient.waitForTransactionReceipt({ hash });

    return `Dispute reset! Both bonds returned. Oracle is back to Open state — a new proposal can be made.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error resetting dispute: ${e}`;
  }
}

// ============================================================
//                   ORACLE: RESET PROPOSAL
// ============================================================

export async function market_reset_proposal({ marketAddress }: { marketAddress: string }) {
  if (!walletClient || !account) return "Error: No wallet configured.";

  try {
    const contracts = await getMarketContracts(marketAddress);
    if (!contracts?.oracleAddress) return "Error: Could not find oracle for this market.";

    const oracle = getContract({
      address: contracts.oracleAddress as `0x${string}`,
      abi: OptimisticOracleABI,
      client: walletClient
    });

    const hash = await oracle.write.resetProposal();
    await publicClient.waitForTransactionReceipt({ hash });

    return `Proposal reset! Proposer bond returned. Oracle is back to Open state.\nTransaction: ${hash}`;

  } catch (e) {
    return `Error resetting proposal: ${e}`;
  }
}

// ============================================================
//                   ARBITRATOR CHECK
// ============================================================

export async function market_arbitrator_check() {
  if (FACTORY_ADDRESS === '0x0000000000000000000000000000000000000000') {
    return "Error: AGENT_MARKET_FACTORY_ADDRESS not configured.";
  }
  if (!account) {
    return "Error: No wallet configured (needed to identify self as arbitrator).";
  }

  const factory = getContract({
    address: FACTORY_ADDRESS as `0x${string}`,
    abi: MarketFactoryABI,
    client: publicClient
  });

  const count = await factory.read.getMarketCount();
  const total = Number(count);

  const myAddress = account.address.toLowerCase();
  const pendingActions = [];

  for (let i = 0; i < total; i++) {
    try {
      const marketAddress = await factory.read.allMarkets([BigInt(i)]);

      const marketContract = getContract({
        address: marketAddress,
        abi: BinaryMarketABI,
        client: publicClient
      });

      const resolved = await marketContract.read.resolved();
      if (resolved) continue;

      // Get oracle contract address
      const oracleAddress = await marketContract.read.oracle();

      const oracleContract = getContract({
        address: oracleAddress,
        abi: OptimisticOracleABI,
        client: publicClient
      });

      const arbitrator = await oracleContract.read.arbitrator();

      if (arbitrator.toLowerCase() === myAddress) {
        const state = await oracleContract.read.state();
        const question = await marketContract.read.question();

        const info: Record<string, any> = {
          marketAddress,
          oracleAddress,
          question,
          oracleState: ORACLE_STATES[state] || 'Unknown'
        };

        if (state === 1) {
          // Proposed — check if we can finalize or if dispute window is still open
          const canFinalize = await oracleContract.read.canFinalize();
          const canResetProposal = await oracleContract.read.canResetProposal();
          const proposedOutcome = await oracleContract.read.proposedOutcome();
          info.proposedOutcome = proposedOutcome ? 'YES' : 'NO';
          info.canFinalize = canFinalize;
          if (!canFinalize) {
            const remaining = await oracleContract.read.disputeTimeRemaining();
            info.disputeTimeRemaining = Number(remaining) + 's';
          }
          if (canResetProposal) {
            info.action = 'STUCK PROPOSAL — can call market_reset_proposal';
          } else {
            info.action = canFinalize ? 'READY TO FINALIZE' : 'WAITING (dispute window open)';
          }
        } else if (state === 2) {
          // Disputed — needs arbitration
          const proposedOutcome = await oracleContract.read.proposedOutcome();
          info.proposedOutcome = proposedOutcome ? 'YES' : 'NO';
          info.action = 'NEEDS ARBITRATION — call market_arbitrate';
        } else if (state === 0) {
          info.action = 'AWAITING PROPOSAL — no action needed yet';
        }

        pendingActions.push(info);
      }

    } catch (e) {
      console.error(`Error checking market ${i}`, e);
    }
  }

  if (pendingActions.length === 0) {
    return "No pending markets found where you are the arbitrator.";
  }

  return JSON.stringify({
    message: "Found markets where you are the arbitrator.",
    markets: pendingActions
  }, null, 2);
}
```

