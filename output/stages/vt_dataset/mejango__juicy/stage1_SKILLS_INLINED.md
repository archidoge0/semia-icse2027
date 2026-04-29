---
name: juicebox-v5
description: Complete Juicebox V5 protocol skills collection. Build, deploy, and interact with Juicebox projects, revnets, hooks, and omnichain deployments. Includes API reference, implementation details, UI generation, and GraphQL queries.
---

# Juicebox V5 Skills Collection

A comprehensive set of skills for building on the Juicebox V5 protocol.

## Included Skills

### Core Protocol
- **jb-v5-api** - Function signatures and API reference for all contracts
- **jb-v5-impl** - Deep implementation details, edge cases, and tradeoffs
- **jb-v5-currency-types** - Currency system with real-world and token-derived types
- **jb-v5-v51-contracts** - V5 vs V5.1 contract version separation

### Project Management
- **jb-project** - Create and configure Juicebox V5 projects
- **jb-ruleset** - Configure rulesets with rates, splits, and constraints
- **jb-query** - Query project state from the blockchain
- **jb-decode** - Decode transaction calldata and analyze history

### Hooks
- **jb-pay-hook** - Generate custom pay hooks from specifications
- **jb-cash-out-hook** - Generate custom cash out hooks
- **jb-split-hook** - Generate custom split hooks

### UI Generation
- **jb-deploy-ui** - Generate deployment frontends
- **jb-interact-ui** - Generate project interaction frontends
- **jb-explorer-ui** - Etherscan-like contract explorer
- **jb-event-explorer-ui** - Browse and decode project events
- **jb-nft-gallery-ui** - NFT gallery for 721 hooks
- **jb-ruleset-timeline-ui** - Visual timeline for ruleset history
- **jb-hook-deploy-ui** - Deploy custom hooks from browser

### Financial
- **jb-cash-out-curve** - Bonding curve redemption calculations
- **jb-fund-access-limits** - Query payout limits and surplus allowances
- **jb-protocol-fees** - Fee structures and calculations
- **jb-multi-currency** - Handle ETH vs USDC accounting
- **jb-terminal-selection** - Dynamic terminal selection for payments
- **jb-terminal-wrapper** - Terminal wrapper pattern for extending functionality
- **jb-permit2-metadata** - Encode Permit2 metadata for gasless payments

### Revnets
- **revnet-economics** - Academic findings and economic thresholds
- **revnet-modeler** - Simulate and plan revnet token dynamics
- **jb-revloans** - REVLoans contract mechanics
- **jb-loan-queries** - Query loan data via Bendystraw

### Omnichain
- **jb-omnichain-ui** - Build omnichain UIs for cross-chain projects
- **jb-omnichain-payout-limits** - Per-chain payout limit constraints
- **jb-suckers** - Cross-chain token bridging

### Data & APIs
- **jb-bendystraw** - GraphQL API for cross-chain project data
- **jb-relayr** - Multi-chain transaction bundling API
- **jb-docs** - Query Juicebox V5 documentation

### Patterns & Best Practices
- **jb-patterns** - Common design patterns for vesting, treasuries, yield
- **jb-simplify** - Checklist to reduce custom contract needs
- **jbx-fee-flows** - JBX ecosystem fee flows and revenue streams

## [Additional Markdown]

### jb-bendystraw/SKILL.md

---
name: jb-bendystraw
description: Bendystraw GraphQL API reference for querying Juicebox project data across all chains. Get project stats, payments, token holders, loans, NFT tiers, unified activity feeds, historical snapshots, and cross-chain aggregations.
---

# Bendystraw: Cross-Chain Juicebox Data API

Bendystraw is a GraphQL indexer for Juicebox V5 events across all supported chains. It aggregates data and provides unified cross-chain queries for projects, payments, token holders, and NFTs.

## API Base URLs

```
Production: https://bendystraw.xyz/{API_KEY}/graphql
Testnet: https://testnet.bendystraw.xyz/{API_KEY}/graphql
Playground: https://bendystraw.xyz (browser-based GraphQL explorer)
```

## Authentication

**API key required.** Contact [@peripheralist](https://x.com/peripheralist) on Twitter/X to get one.

```javascript
const response = await fetch(`https://bendystraw.xyz/${API_KEY}/graphql`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    query: '...',
    variables: { ... }
  })
});
```

**Important:** Never expose API keys in frontend code. Use a server-side proxy.

---

## Supported Chains

| Chain | Chain ID | Network |
|-------|----------|---------|
| Ethereum | 1 | Mainnet |
| Optimism | 10 | Mainnet |
| Base | 8453 | Mainnet |
| Arbitrum | 42161 | Mainnet |
| Sepolia | 11155111 | Testnet |

---

## GraphQL Schema Reference

### Project Entity

```graphql
type Project {
  # Identifiers
  id: String!                    # "{chainId}-{projectId}-{version}"
  projectId: Int!
  chainId: Int!
  version: Int!                  # Protocol version (4 or 5)

  # Metadata
  handle: String
  name: String
  description: String
  logoUri: String
  infoUri: String
  owner: String!
  deployer: String

  # Financial
  balance: String!               # Current balance (wei)
  volume: String!                # Total received (wei)
  volumeUsd: String              # USD equivalent
  redeemVolume: String!          # Total redeemed (wei)
  redeemVolumeUsd: String

  # Tokens
  tokenSupply: String!           # Total token supply
  token: String                  # ERC20 address if deployed
  tokenSymbol: String

  # Activity counts
  paymentsCount: Int!
  redeemCount: Int!
  contributorsCount: Int!
  nftsMintedCount: Int!

  # Trending (7-day window)
  trendingScore: Float
  trendingVolume: String
  trendingPaymentsCount: Int

  # Omnichain
  suckerGroupId: String          # Linked cross-chain group

  # Timestamps
  createdAt: Int!
  deployedAt: Int
}
```

### SuckerGroup Entity (Omnichain Projects)

```graphql
type SuckerGroup {
  id: String!                    # Unique group identifier
  projects: [String!]!           # Array of project IDs

  # Aggregated totals across all chains
  volume: String!
  volumeUsd: String
  balance: String!
  tokenSupply: String!
  paymentsCount: Int!
  contributorsCount: Int!

  # Related projects (expanded)
  projects_rel: [Project!]!
}
```

### Participant Entity (Token Holders)

```graphql
type Participant {
  id: String!                    # "{chainId}-{projectId}-{address}"
  address: String!
  projectId: Int!
  chainId: Int!

  # Balances
  balance: String!               # Total balance (credits + ERC20)
  creditBalance: String!         # Unclaimed credits
  erc20Balance: String!          # Claimed ERC20 tokens

  # Activity
  volume: String!                # Total contributed
  volumeUsd: String
  paymentsCount: Int!
  redeemCount: Int!

  # Timestamps
  lastPaidAt: Int
  firstPaidAt: Int
}
```

### PayEvent Entity

```graphql
type PayEvent {
  id: String!
  projectId: Int!
  chainId: Int!
  rulesetId: Int!

  # Transaction
  txHash: String!
  timestamp: Int!
  logIndex: Int!
  blockNumber: Int!

  # Payment details
  from: String!                  # Payer address
  beneficiary: String!           # Token recipient
  amount: String!                # Payment amount (wei)
  amountUsd: String
  distributionFromPayAmount: String!

  # Tokens
  newlyIssuedTokenCount: String!
  beneficiaryTokenCount: String!

  # Metadata
  memo: String
  feeFromPayAmount: String
}
```

### CashOutEvent Entity

```graphql
type CashOutEvent {
  id: String!
  projectId: Int!
  chainId: Int!
  rulesetId: Int!

  # Transaction
  txHash: String!
  timestamp: Int!

  # Redemption details
  holder: String!
  beneficiary: String!
  cashOutCount: String!          # Tokens burned
  reclaimAmount: String!         # ETH received
  reclaimAmountUsd: String
  metadata: String
}
```

### NFT Entity

```graphql
type NFT {
  id: String!
  tokenId: Int!
  projectId: Int!
  chainId: Int!
  hook: String!                  # 721 hook address

  # Tier
  tierId: Int!
  tierCategory: Int

  # Ownership
  owner: String!
  createdAt: Int!

  # Metadata
  tokenUri: String
}
```

### ActivityEvent Entity (Unified Activity Feed)

A polymorphic event type that provides a unified view of all project activity. Query this instead of individual event types when building activity feeds.

```graphql
type ActivityEvent {
  id: String!
  chainId: Int!
  projectId: Int!
  suckerGroupId: String
  version: Int!

  # Transaction
  txHash: String!
  timestamp: Int!
  from: String!

  # Event type discriminator
  type: ActivityEventType!       # Determines which embedded event is populated

  # Embedded events (one will be non-null based on type)
  payEvent: PayEvent
  cashOutTokensEvent: CashOutTokensEvent
  mintNftEvent: MintNftEvent
  sendPayoutsEvent: SendPayoutsEvent
  sendPayoutToSplitEvent: SendPayoutToSplitEvent
  borrowLoanEvent: BorrowLoanEvent
  repayLoanEvent: RepayLoanEvent
  liquidateLoanEvent: LiquidateLoanEvent
  deployErc20Event: DeployErc20Event
  burnEvent: BurnEvent
  mintTokensEvent: MintTokensEvent
  projectCreateEvent: ProjectCreateEvent
  addToBalanceEvent: AddToBalanceEvent
  useAllowanceEvent: UseAllowanceEvent
  decorateBannyEvent: DecorateBannyEvent
  # ... and more

  # Relations
  project: Project
  suckerGroup: SuckerGroup
}

enum ActivityEventType {
  payEvent
  cashOutTokensEvent
  mintNftEvent
  sendPayoutsEvent
  sendPayoutToSplitEvent
  borrowLoanEvent
  repayLoanEvent
  liquidateLoanEvent
  reallocateLoanEvent
  deployErc20Event
  burnEvent
  mintTokensEvent
  manualMintTokensEvent
  manualBurnEvent
  autoIssueEvent
  projectCreateEvent
  addToBalanceEvent
  useAllowanceEvent
  sendReservedTokensToSplitEvent
  sendReservedTokensToSplitsEvent
  decorateBannyEvent
}
```

### Loan Entity (RevLoans)

Active loan state from the RevLoans protocol.

```graphql
type Loan {
  id: BigInt!                    # Loan ID (NFT token ID)
  projectId: Int!
  chainId: Int!
  version: Int!
  createdAt: Int!

  # Loan terms
  borrowAmount: BigInt!          # Amount borrowed (wei)
  collateral: BigInt!            # Collateral locked (project tokens)
  sourceFeeAmount: BigInt!       # Fee amount
  prepaidDuration: Int!          # Prepaid period in seconds
  prepaidFeePercent: Int!        # Fee percent (basis points)

  # Addresses
  beneficiary: String!           # Who receives borrowed funds
  owner: String!                 # Loan NFT owner
  token: String!                 # Collateral token address
  terminal: String!              # Terminal address

  # Metadata
  tokenUri: String               # Loan NFT metadata URI

  # Relations
  project: Project
  participant: Participant
  wallet: Wallet
}
```

### Wallet Entity

Wallet-level aggregation across all project participations.

```graphql
type Wallet {
  address: String!               # Wallet address

  # Aggregated stats
  volume: BigInt!                # Total volume across all projects
  volumeUsd: BigInt!             # USD equivalent (18 decimals)
  lastPaidTimestamp: Int         # Most recent payment timestamp

  # Relations
  participants: ParticipantPage  # All project participations
  nfts: NFTPage                  # All owned NFTs
}
```

### NFTTier Entity

NFT tier configuration with pricing and supply.

```graphql
type NFTTier {
  chainId: Int!
  projectId: Int!
  version: Int!
  tierId: Int!

  # Pricing
  price: BigInt!                 # Price in terminal token (wei)

  # Supply
  initialSupply: Int!            # Original supply
  remainingSupply: Int!          # Current available

  # Configuration
  allowOwnerMint: Boolean!       # Owner can mint without payment
  cannotBeRemoved: Boolean!      # Tier is permanent
  transfersPausable: Boolean!    # Transfers can be paused
  votingUnits: BigInt!           # Governance weight per NFT
  category: Int                  # Tier category
  reserveFrequency: Int          # Reserve rate
  reserveBeneficiary: String     # Reserve recipient

  # Metadata
  encodedIpfsUri: String         # IPFS hash (encoded)
  resolvedUri: String            # Full resolved URI
  metadata: JSON                 # Parsed metadata
  svg: String                    # SVG content if available

  createdAt: Int!

  # Relations
  hook: NFTHook
  nfts: NFTPage                  # Minted NFTs in this tier
  project: Project
}
```

### NFTHook Entity

721 hook contract configuration.

```graphql
type NFTHook {
  chainId: Int!
  projectId: Int!
  version: Int!
  createdAt: Int!

  address: String!               # Hook contract address
  name: String                   # Collection name
  symbol: String                 # Collection symbol

  # Relations
  nfts: NFTPage
  nftTiers: NFTTierPage
  project: Project
}
```

### ProjectMoment Entity (Historical Snapshots)

Point-in-time snapshots of project state. Useful for historical charts and analytics.

```graphql
type ProjectMoment {
  projectId: Int!
  chainId: Int!
  version: Int!

  # Snapshot point
  block: Int!                    # Block number
  timestamp: Int!                # Unix timestamp

  # State at snapshot
  volume: BigInt!
  volumeUsd: BigInt!
  balance: BigInt!
  trendingScore: BigInt!

  # Relations
  project: Project
}
```

### SuckerGroupMoment Entity

Point-in-time snapshots of cross-chain aggregated state.

```graphql
type SuckerGroupMoment {
  suckerGroupId: String!

  # Snapshot point
  block: Int!
  timestamp: Int!

  # Aggregated state
  volume: BigInt!
  volumeUsd: BigInt!
  balance: BigInt!
  tokenSupply: BigInt!

  # Relations
  suckerGroup: SuckerGroup
}
```

### SuckerTransaction Entity (Cross-Chain Bridging)

Token bridging transactions between chains via suckers.

```graphql
type SuckerTransaction {
  index: Int!                    # Transaction index
  projectId: Int!
  chainId: Int!                  # Source chain
  version: Int!
  suckerGroupId: String!
  createdAt: Int!

  # Bridge details
  token: String!                 # Token being bridged
  sucker: String!                # Source sucker address
  peer: String!                  # Destination sucker address
  peerChainId: Int!              # Destination chain
  beneficiary: String!           # Recipient address

  # Amounts
  projectTokenCount: BigInt!     # Project tokens bridged
  terminalTokenAmount: BigInt!   # Terminal tokens (if any)

  # State
  root: String                   # Merkle root
  status: SuckerTransactionStatus!

  # Relations
  suckerGroup: SuckerGroup
}

enum SuckerTransactionStatus {
  pending
  completed
  failed
}
```

### SendPayoutsEvent Entity

Payout distribution events from the terminal.

```graphql
type SendPayoutsEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  logIndex: Int!

  # Payout details
  caller: String!                # Who triggered payout
  from: String!                  # Source address
  rulesetId: Int!
  rulesetCycleNumber: Int!

  # Amounts
  amount: BigInt!                # Total payout amount
  amountUsd: BigInt!
  amountPaidOut: BigInt!         # Actually distributed
  amountPaidOutUsd: BigInt!
  netLeftoverPayoutAmount: BigInt!  # Remaining after splits
  fee: BigInt!                   # Protocol fee
  feeUsd: BigInt!

  # Relations
  project: Project
}
```

### UseAllowanceEvent Entity

Surplus allowance usage events.

```graphql
type UseAllowanceEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!

  # Transaction
  txHash: String!
  timestamp: Int!

  # Allowance details
  caller: String!
  beneficiary: String!           # Who receives funds
  rulesetId: Int!
  rulesetCycleNumber: Int!

  # Amounts
  amount: BigInt!                # Amount used
  amountUsd: BigInt!
  netAmount: BigInt!             # After fees
  netAmountUsd: BigInt!

  # Relations
  project: Project
}
```

### PermissionHolder Entity

Operator permissions granted to accounts.

```graphql
type PermissionHolder {
  chainId: Int!
  projectId: Int!
  version: Int!

  account: String!               # Account with permissions
  operator: String!              # Operator address
  permissions: [Int!]!           # Permission IDs granted
  isRevnetOperator: Boolean!     # Is a revnet operator

  # Relations
  project: Project
}
```

### BorrowLoanEvent Entity

Loan creation events from RevLoans.

```graphql
type BorrowLoanEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Loan details
  borrowAmount: BigInt!          # Amount borrowed
  collateral: BigInt!            # Collateral locked
  sourceFeeAmount: BigInt!       # Fee paid
  prepaidDuration: Int!          # Prepaid period (seconds)
  prepaidFeePercent: Int!        # Fee percent (basis points)
  beneficiary: String!           # Loan recipient
  token: String!                 # Collateral token
  terminal: String!              # Terminal address

  # Relations
  project: Project
}
```

### RepayLoanEvent Entity

Loan repayment events.

```graphql
type RepayLoanEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Repayment details
  loanId: BigInt!                # Loan being repaid
  paidOffLoanId: BigInt          # If fully paid off
  repayBorrowAmount: BigInt!     # Amount repaid
  collateralCountToReturn: BigInt!  # Collateral returned

  # Relations
  project: Project
}
```

### LiquidateLoanEvent Entity

Loan liquidation events.

```graphql
type LiquidateLoanEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Liquidation details
  borrowAmount: BigInt!          # Outstanding borrow
  collateral: BigInt!            # Collateral seized

  # Relations
  project: Project
}
```

### ReallocateLoanEvent Entity

Loan reallocation events (moving collateral between loans).

```graphql
type ReallocateLoanEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Reallocation details
  loanId: BigInt!                # Source loan
  reallocatedLoanId: BigInt!     # Target loan
  removedCollateralCount: BigInt!  # Collateral moved

  # Relations
  project: Project
}
```

### BurnEvent Entity

Token burn events (from cash outs).

```graphql
type BurnEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  from: String!

  # Burn details
  amount: BigInt!                # Total burned
  creditAmount: BigInt!          # Credits burned
  erc20Amount: BigInt!           # ERC20 burned

  # Relations
  project: Project
}
```

### MintTokensEvent Entity

Token minting events (from payments).

```graphql
type MintTokensEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Mint details
  beneficiary: String!           # Token recipient
  beneficiaryTokenCount: BigInt! # Tokens to beneficiary
  reservedPercent: BigInt!       # Reserved rate
  tokenCount: BigInt!            # Total minted
  memo: String                   # Payment memo

  # Relations
  project: Project
}
```

### ManualMintTokensEvent Entity

Manual token minting by project owner.

```graphql
type ManualMintTokensEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Mint details
  beneficiary: String!
  beneficiaryTokenCount: BigInt!
  reservedPercent: BigInt!
  tokenCount: BigInt!
  memo: String

  # Relations
  project: Project
}
```

### ManualBurnEvent Entity

Manual token burning.

```graphql
type ManualBurnEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  from: String!

  # Burn details
  amount: BigInt!
  creditAmount: BigInt!
  erc20Amount: BigInt!

  # Relations
  project: Project
}
```

### MintNftEvent Entity

NFT minting events.

```graphql
type MintNftEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Mint details
  hook: String!                  # 721 hook address
  beneficiary: String!           # NFT recipient
  tierId: Int!                   # Tier minted
  tokenId: BigInt!               # Token ID
  totalAmountPaid: BigInt!       # Amount paid

  # Relations
  project: Project
  tier: NFTTier
  nft: NFT
}
```

### DeployErc20Event Entity

ERC20 token deployment events.

```graphql
type DeployErc20Event {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Token details
  symbol: String!                # Token symbol
  name: String!                  # Token name
  token: String!                 # Token address

  # Relations
  project: Project
}
```

### ProjectCreateEvent Entity

Project creation events.

```graphql
type ProjectCreateEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Relations
  project: Project
}
```

### AddToBalanceEvent Entity

Direct balance addition events.

```graphql
type AddToBalanceEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Details
  amount: BigInt!                # Amount added
  memo: String                   # Memo
  metadata: String               # Additional metadata
  returnedFees: BigInt           # Fees returned

  # Relations
  project: Project
}
```

### SendPayoutToSplitEvent Entity

Individual split payout events.

```graphql
type SendPayoutToSplitEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Split details
  rulesetId: Int!
  group: BigInt!                 # Split group
  beneficiary: String!           # Split recipient
  splitProjectId: Int            # If split to project
  hook: String                   # Split hook if any

  # Amounts
  amount: BigInt!                # Gross amount
  netAmount: BigInt!             # After fees
  amountUsd: BigInt!
  percent: Int!                  # Split percent
  lockedUntil: BigInt            # Lock timestamp
  preferAddToBalance: Boolean!   # Add to balance vs pay

  # Relations
  project: Project
}
```

### SendReservedTokensToSplitEvent Entity

Reserved token distribution to individual split.

```graphql
type SendReservedTokensToSplitEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Split details
  rulesetId: Int!
  groupId: BigInt!
  beneficiary: String!
  splitProjectId: Int
  hook: String
  tokenCount: BigInt!            # Tokens sent
  percent: Int!
  lockedUntil: BigInt
  preferAddToBalance: Boolean!

  # Relations
  project: Project
}
```

### SendReservedTokensToSplitsEvent Entity

Batch reserved token distribution event.

```graphql
type SendReservedTokensToSplitsEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!
  suckerGroupId: String

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Distribution details
  rulesetId: Int!
  rulesetCycleNumber: Int!
  owner: String!                 # Project owner
  tokenCount: BigInt!            # Total distributed
  leftoverAmount: BigInt!        # Remaining after splits

  # Relations
  project: Project
}
```

### AutoIssueEvent Entity

Auto-issuance events (revnet stage transitions).

```graphql
type AutoIssueEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Issuance details
  stageId: BigInt!               # Revnet stage
  beneficiary: String!           # Token recipient
  count: BigInt!                 # Tokens issued

  # Relations
  project: Project
}
```

### StoreAutoIssuanceAmountEvent Entity

Auto-issuance configuration events.

```graphql
type StoreAutoIssuanceAmountEvent {
  id: String!
  chainId: Int!
  version: Int!
  projectId: Int!

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Config details
  stageId: BigInt!               # Revnet stage
  beneficiary: String!           # Configured recipient
  count: BigInt!                 # Amount to auto-issue

  # Relations
  project: Project
}
```

### DecorateBannyEvent Entity

Banny NFT decoration events.

```graphql
type DecorateBannyEvent {
  id: String!
  chainId: Int!
  version: Int!

  # Transaction
  txHash: String!
  timestamp: Int!
  caller: String!
  from: String!
  logIndex: Int!

  # Decoration details
  bannyBodyId: BigInt!           # Banny being decorated
  outfitIds: [BigInt!]!          # Outfit NFT IDs
  backgroundId: BigInt           # Background NFT ID
  tokenUri: String               # Updated token URI
  tokenUriMetadata: JSON         # Parsed metadata

  # Relations
  bannyNft: NFT
}
```

### CashOutTaxSnapshot Entity

Historical cash-out tax rate snapshots.

```graphql
type CashOutTaxSnapshot {
  chainId: Int!
  projectId: Int!
  suckerGroupId: String
  version: Int!

  # Snapshot period
  start: BigInt!                 # Period start timestamp
  duration: BigInt!              # Period duration
  rulesetId: BigInt!             # Ruleset ID

  # Tax rate
  cashOutTax: Int!               # Tax rate (basis points)
}
```

### ParticipantSnapshot Entity (GraphQL)

Historical participant balance snapshots via GraphQL (alternative to REST endpoint).

```graphql
type ParticipantSnapshot {
  chainId: Int!
  projectId: Int!
  suckerGroupId: String
  version: Int!

  # Snapshot point
  block: Int!
  timestamp: Int!

  # Participant
  address: String!

  # Balances at snapshot
  balance: BigInt!
  creditBalance: BigInt!
  erc20Balance: BigInt!
  volume: BigInt!
  volumeUsd: BigInt!
}
```

---

## Critical Concepts

### Project Identity

**A Juicebox project is uniquely identified by three fields: `projectId + chainId + version`.**

This is crucial because:
- **V4 and V5 are completely different protocols.** Project #64 on Ethereum V4 is NOT the same project as Project #64 on Ethereum V5.
- The same projectId can exist on multiple chains (via suckers/omnichain), but those ARE the same project.
- Always include `version` when querying or displaying projects.

```javascript
// WRONG: Groups V4 and V5 together
const groupKey = `${project.projectId}-${project.chainId}`;

// CORRECT: Keeps V4 and V5 separate
const groupKey = `${project.projectId}-v${project.version}`;
```

### Multi-Chain Grouping

When displaying "top projects" or aggregating stats:
- **Same projectId + version across chains** → Group together (same project via suckers)
- **Same projectId, different version** → Keep separate (completely different projects)

```javascript
// Group projects by projectId + version (V4 and V5 are different projects!)
const grouped = new Map();

for (const project of projects) {
  const groupKey = `${project.projectId}-v${project.version || 4}`;
  const existing = grouped.get(groupKey);

  if (existing) {
    // Add chain to existing group
    if (!existing.chainIds.includes(project.chainId)) {
      existing.chainIds.push(project.chainId);
    }
    // Sum volumes
    existing.totalVolumeUsd += parseFloat(project.volumeUsd || '0');
  } else {
    grouped.set(groupKey, {
      ...project,
      chainIds: [project.chainId],
      totalVolumeUsd: parseFloat(project.volumeUsd || '0')
    });
  }
}
```

### USD Value Formatting

The `volumeUsd`, `amountUsd`, and similar fields use **18 decimal format** (like wei). You must convert properly:

```javascript
function formatVolumeUsd(volumeUsd) {
  if (!volumeUsd || volumeUsd === '0') return '$0';

  try {
    // volumeUsd comes in 18 decimal format
    // Use BigInt to avoid precision loss on large numbers
    const raw = BigInt(volumeUsd.split('.')[0]);
    const usd = Number(raw / BigInt(1e12)) / 1e6; // Divide in steps

    if (usd >= 1_000_000) return `$${(usd / 1_000_000).toFixed(1)}M`;
    if (usd >= 1_000) return `$${(usd / 1_000).toFixed(1)}k`;
    if (usd >= 1) return `$${usd.toFixed(0)}`;
    return `$${usd.toFixed(2)}`;
  } catch {
    return '$0';
  }
}
```

**Warning:** Do NOT use `parseFloat()` directly on volumeUsd for large values—JavaScript loses precision beyond ~15 digits.

### Filtering by Version

When querying projects, filter by version to avoid mixing V4 and V5 data:

```graphql
# Get only V5 projects
query V5Projects($limit: Int!) {
  projects(
    where: { version: 5 }
    orderBy: "volumeUsd"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      projectId
      chainId
      version
      name
      volumeUsd
    }
  }
}
```

To display both versions, query them separately and handle grouping in your application.

---

## Query Examples

### Get Single Project

```graphql
query GetProject($projectId: Int!, $chainId: Int!) {
  project(projectId: $projectId, chainId: $chainId) {
    id
    name
    handle
    owner
    balance
    volume
    volumeUsd
    tokenSupply
    paymentsCount
    contributorsCount
    suckerGroupId
  }
}
```

### Get Participant (Token Holder)

```graphql
query GetParticipant($projectId: Int!, $chainId: Int!, $address: String!) {
  participant(projectId: $projectId, chainId: $chainId, address: $address) {
    balance
    creditBalance
    erc20Balance
    volume
    volumeUsd
    paymentsCount
  }
}
```

### Get Sucker Group (Omnichain Totals)

```graphql
query GetSuckerGroup($id: String!) {
  suckerGroup(id: $id) {
    id
    volume
    volumeUsd
    balance
    tokenSupply
    paymentsCount
    contributorsCount
    projects_rel {
      projectId
      chainId
      name
      balance
      volume
    }
  }
}
```

### List Projects

```graphql
query ListProjects($chainId: Int, $version: Int, $limit: Int!, $offset: Int!) {
  projects(
    where: { chainId: $chainId, version: $version }
    orderBy: "volumeUsd"
    orderDirection: "desc"
    limit: $limit
    offset: $offset
  ) {
    items {
      projectId
      chainId
      version
      name
      handle
      volumeUsd
      balance
      paymentsCount
    }
    totalCount
  }
}
```

### List Recent Payments

```graphql
query ListPayments($projectId: Int!, $chainId: Int!, $limit: Int!) {
  payEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      from
      beneficiary
      amount
      amountUsd
      memo
      newlyIssuedTokenCount
    }
  }
}
```

### List Top Token Holders

```graphql
query ListParticipants($projectId: Int!, $chainId: Int!, $limit: Int!) {
  participants(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "balance"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      address
      balance
      creditBalance
      erc20Balance
      volume
      paymentsCount
    }
    totalCount
  }
}
```

### Get Trending Projects

```graphql
query TrendingProjects($limit: Int!) {
  projects(
    orderBy: "trendingScore"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      projectId
      chainId
      name
      handle
      trendingScore
      trendingVolume
      trendingPaymentsCount
    }
  }
}
```

### List Cash Out Events

```graphql
query ListCashOuts($projectId: Int!, $chainId: Int!, $limit: Int!) {
  cashOutEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      holder
      beneficiary
      cashOutCount
      reclaimAmount
      reclaimAmountUsd
    }
  }
}
```

### List NFTs for Project

```graphql
query ListNFTs($projectId: Int!, $chainId: Int!, $limit: Int!) {
  nfts(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "createdAt"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      tokenId
      tierId
      tierCategory
      owner
      createdAt
      tokenUri
    }
  }
}
```

### Get Unified Activity Feed

The most powerful query for building activity feeds. Returns all event types in a single query.

```graphql
query GetActivityFeed($projectId: Int!, $chainId: Int!, $limit: Int!) {
  activityEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      id
      timestamp
      txHash
      from
      type                        # Discriminator for event type

      # Include fields from each possible event type
      payEvent {
        amount
        amountUsd
        beneficiary
        memo
      }
      cashOutTokensEvent {
        cashOutCount
        reclaimAmount
        holder
      }
      mintNftEvent {
        tierId
        tokenId
      }
      sendPayoutsEvent {
        amount
        amountPaidOut
        fee
      }
      borrowLoanEvent {
        borrowAmount
        collateral
      }
    }
  }
}
```

### Get Omnichain Activity Feed

Query activity across all chains for a sucker group.

```graphql
query GetOmnichainActivity($suckerGroupId: String!, $limit: Int!) {
  activityEvents(
    where: { suckerGroupId: $suckerGroupId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      chainId
      timestamp
      type
      txHash
      from
      payEvent { amount, memo }
      cashOutTokensEvent { cashOutCount, reclaimAmount }
    }
  }
}
```

### List Active Loans

```graphql
query ListLoans($projectId: Int!, $chainId: Int!, $limit: Int!) {
  loans(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "createdAt"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      id
      borrowAmount
      collateral
      prepaidDuration
      prepaidFeePercent
      owner
      beneficiary
      createdAt
    }
    totalCount
  }
}
```

### Get Loan by ID

```graphql
query GetLoan($id: BigInt!) {
  loan(id: $id) {
    id
    projectId
    chainId
    borrowAmount
    collateral
    sourceFeeAmount
    prepaidDuration
    prepaidFeePercent
    beneficiary
    owner
    token
    terminal
    tokenUri
    createdAt
  }
}
```

### Get Wallet Portfolio

```graphql
query GetWallet($address: String!) {
  wallet(address: $address) {
    address
    volume
    volumeUsd
    lastPaidTimestamp
    participants(limit: 100) {
      items {
        projectId
        chainId
        balance
        volume
      }
    }
    nfts(limit: 50) {
      items {
        projectId
        chainId
        tokenId
        tierId
      }
    }
  }
}
```

### List NFT Tiers

```graphql
query ListNFTTiers($projectId: Int!, $chainId: Int!, $limit: Int!) {
  nftTiers(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "tierId"
    orderDirection: "asc"
    limit: $limit
  ) {
    items {
      tierId
      price
      initialSupply
      remainingSupply
      category
      votingUnits
      resolvedUri
      metadata
      svg
    }
  }
}
```

### Get NFT Hook Details

```graphql
query GetNFTHook($projectId: Int!, $chainId: Int!) {
  nftHooks(
    where: { projectId: $projectId, chainId: $chainId }
    limit: 1
  ) {
    items {
      address
      name
      symbol
      nftTiers(limit: 100) {
        items {
          tierId
          price
          remainingSupply
        }
      }
    }
  }
}
```

### Get Historical Project Snapshots

```graphql
query GetProjectHistory($projectId: Int!, $chainId: Int!, $limit: Int!) {
  projectMoments(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      block
      timestamp
      volume
      volumeUsd
      balance
      trendingScore
    }
  }
}
```

### Get Cross-Chain Bridge Transactions

```graphql
query GetSuckerTransactions($suckerGroupId: String!, $limit: Int!) {
  suckerTransactions(
    where: { suckerGroupId: $suckerGroupId }
    orderBy: "createdAt"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      index
      chainId
      peerChainId
      beneficiary
      projectTokenCount
      terminalTokenAmount
      status
      createdAt
    }
  }
}
```

### List Payout Events

```graphql
query ListPayouts($projectId: Int!, $chainId: Int!, $limit: Int!) {
  sendPayoutsEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      caller
      rulesetCycleNumber
      amount
      amountPaidOut
      fee
      netLeftoverPayoutAmount
    }
  }
}
```

### List Allowance Usage

```graphql
query ListAllowanceUsage($projectId: Int!, $chainId: Int!, $limit: Int!) {
  useAllowanceEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      caller
      beneficiary
      amount
      netAmount
      rulesetCycleNumber
    }
  }
}
```

### List Loan Events (Borrow/Repay/Liquidate)

```graphql
query ListBorrowEvents($projectId: Int!, $chainId: Int!, $limit: Int!) {
  borrowLoanEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      borrowAmount
      collateral
      prepaidDuration
      beneficiary
    }
  }
}

query ListRepayEvents($projectId: Int!, $chainId: Int!, $limit: Int!) {
  repayLoanEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      loanId
      repayBorrowAmount
      collateralCountToReturn
    }
  }
}

query ListLiquidations($projectId: Int!, $chainId: Int!, $limit: Int!) {
  liquidateLoanEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      borrowAmount
      collateral
    }
  }
}
```

### List Token Burns

```graphql
query ListBurns($projectId: Int!, $chainId: Int!, $limit: Int!) {
  burnEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      from
      amount
      creditAmount
      erc20Amount
    }
  }
}
```

### List NFT Mints

```graphql
query ListNFTMints($projectId: Int!, $chainId: Int!, $limit: Int!) {
  mintNftEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      beneficiary
      tierId
      tokenId
      totalAmountPaid
    }
  }
}
```

### Get Permission Holders

```graphql
query ListPermissionHolders($projectId: Int!, $chainId: Int!) {
  permissionHolders(
    where: { projectId: $projectId, chainId: $chainId }
    limit: 100
  ) {
    items {
      account
      operator
      permissions
      isRevnetOperator
    }
  }
}
```

### List Project Creations

```graphql
query ListProjectCreations($chainId: Int!, $limit: Int!) {
  projectCreateEvents(
    where: { chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      projectId
      caller
      project {
        name
        handle
        owner
      }
    }
  }
}
```

### List ERC20 Deployments

```graphql
query ListERC20Deployments($chainId: Int!, $limit: Int!) {
  deployErc20Events(
    where: { chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      projectId
      name
      symbol
      token
    }
  }
}
```

### Get Cash Out Tax History

```graphql
query GetCashOutTaxHistory($projectId: Int!, $chainId: Int!, $limit: Int!) {
  cashOutTaxSnapshots(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "start"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      start
      duration
      rulesetId
      cashOutTax
    }
  }
}
```

### Get Participant History (GraphQL Snapshots)

```graphql
query GetParticipantHistory(
  $projectId: Int!,
  $chainId: Int!,
  $address: String!,
  $limit: Int!
) {
  participantSnapshots(
    where: { projectId: $projectId, chainId: $chainId, address: $address }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      block
      timestamp
      balance
      creditBalance
      erc20Balance
      volume
      volumeUsd
    }
  }
}
```

### List Reserved Token Distributions

```graphql
query ListReservedDistributions($projectId: Int!, $chainId: Int!, $limit: Int!) {
  sendReservedTokensToSplitsEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      rulesetCycleNumber
      tokenCount
      leftoverAmount
      owner
    }
  }
}
```

### List Split Payouts

```graphql
query ListSplitPayouts($projectId: Int!, $chainId: Int!, $limit: Int!) {
  sendPayoutToSplitEvents(
    where: { projectId: $projectId, chainId: $chainId }
    orderBy: "timestamp"
    orderDirection: "desc"
    limit: $limit
  ) {
    items {
      timestamp
      txHash
      beneficiary
      splitProjectId
      amount
      netAmount
      percent
    }
  }
}
```

---

## Filtering

The `where` clause supports these operators:

```graphql
where: {
  # Exact match
  projectId: 1
  chainId: 1

  # Multiple values (OR)
  chainId_in: [1, 10, 8453]

  # Comparison operators
  balance_gt: "1000000000000000000"
  balance_gte: "1000000000000000000"
  balance_lt: "100000000000000000000"
  balance_lte: "100000000000000000000"
  timestamp_gte: 1704067200

  # Text search
  name_contains: "dao"
  handle_starts_with: "jb"
}
```

---

## Sorting

```graphql
orderBy: "volume"           # Field to sort by
orderDirection: "desc"      # "asc" or "desc"
```

**Sortable Fields by Entity:**

| Entity | Sortable Fields |
|--------|-----------------|
| Project | `volume`, `balance`, `tokenSupply`, `paymentsCount`, `createdAt`, `trendingScore` |
| Participant | `balance`, `volume`, `paymentsCount` |
| PayEvent | `timestamp`, `amount` |
| CashOutEvent | `timestamp`, `reclaimAmount` |
| NFT | `createdAt`, `tokenId` |
| ActivityEvent | `timestamp` |
| Loan | `createdAt`, `borrowAmount`, `collateral` |
| Wallet | `volume`, `volumeUsd`, `lastPaidTimestamp` |
| NFTTier | `tierId`, `price`, `createdAt` |
| ProjectMoment | `timestamp`, `block` |
| SuckerTransaction | `createdAt` |
| SendPayoutsEvent | `timestamp`, `amount` |
| UseAllowanceEvent | `timestamp`, `amount` |
| BorrowLoanEvent | `timestamp`, `borrowAmount` |
| RepayLoanEvent | `timestamp`, `repayBorrowAmount` |
| LiquidateLoanEvent | `timestamp` |
| BurnEvent | `timestamp`, `amount` |
| MintTokensEvent | `timestamp`, `tokenCount` |
| MintNftEvent | `timestamp`, `tokenId` |
| DeployErc20Event | `timestamp` |
| ProjectCreateEvent | `timestamp` |
| SendPayoutToSplitEvent | `timestamp`, `amount` |
| CashOutTaxSnapshot | `start` |
| ParticipantSnapshot | `timestamp`, `block` |

---

## Pagination

All list queries support pagination:

```graphql
query PaginatedPayments(
  $projectId: Int!,
  $chainId: Int!,
  $limit: Int!,
  $offset: Int!
) {
  payEvents(
    where: { projectId: $projectId, chainId: $chainId }
    limit: $limit
    offset: $offset
  ) {
    items { ... }
    totalCount
  }
}
```

**Parameters:**
- `limit`: Max items to return (default: 100, max: 1000)
- `offset`: Number of items to skip

---

## Special Endpoints

### Participant Snapshots

Get historical participant balances at a specific timestamp. Useful for governance snapshots and airdrops.

```
POST https://bendystraw.xyz/{API_KEY}/participants
```

**Request:**
```json
{
  "suckerGroupId": "0x...",
  "timestamp": 1704067200
}
```

**Response:**
```json
{
  "participants": [
    {
      "address": "0x...",
      "balance": "1000000000000000000000",
      "chains": {
        "1": "600000000000000000000",
        "10": "400000000000000000000"
      }
    }
  ]
}
```

---

## Complete JavaScript Example

```javascript
const BENDYSTRAW_URL = 'https://bendystraw.xyz';
const API_KEY = process.env.BENDYSTRAW_API_KEY;

/**
 * Execute GraphQL query
 */
async function query(graphql, variables = {}) {
  const response = await fetch(`${BENDYSTRAW_URL}/${API_KEY}/graphql`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query: graphql, variables })
  });

  const result = await response.json();

  if (result.errors) {
    throw new Error(result.errors[0].message);
  }

  return result.data;
}

/**
 * Get project stats
 */
async function getProject(projectId, chainId) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!) {
      project(projectId: $projectId, chainId: $chainId) {
        name
        handle
        owner
        balance
        volume
        volumeUsd
        tokenSupply
        paymentsCount
        contributorsCount
        suckerGroupId
      }
    }
  `, { projectId, chainId });

  return data.project;
}

/**
 * Get omnichain totals for sucker group
 */
async function getOmnichainStats(suckerGroupId) {
  const data = await query(`
    query($id: String!) {
      suckerGroup(id: $id) {
        volume
        volumeUsd
        balance
        tokenSupply
        contributorsCount
        projects_rel {
          chainId
          name
          balance
          volume
        }
      }
    }
  `, { id: suckerGroupId });

  return data.suckerGroup;
}

/**
 * Get recent payments
 */
async function getRecentPayments(projectId, chainId, limit = 20) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!, $limit: Int!) {
      payEvents(
        where: { projectId: $projectId, chainId: $chainId }
        orderBy: "timestamp"
        orderDirection: "desc"
        limit: $limit
      ) {
        items {
          timestamp
          from
          beneficiary
          amount
          amountUsd
          memo
          newlyIssuedTokenCount
        }
      }
    }
  `, { projectId, chainId, limit });

  return data.payEvents.items;
}

/**
 * Get top token holders
 */
async function getTopHolders(projectId, chainId, limit = 100) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!, $limit: Int!) {
      participants(
        where: { projectId: $projectId, chainId: $chainId }
        orderBy: "balance"
        orderDirection: "desc"
        limit: $limit
      ) {
        items {
          address
          balance
          creditBalance
          erc20Balance
          volume
        }
        totalCount
      }
    }
  `, { projectId, chainId, limit });

  return {
    holders: data.participants.items,
    total: data.participants.totalCount
  };
}

/**
 * Get participant balance
 */
async function getParticipant(projectId, chainId, address) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!, $address: String!) {
      participant(projectId: $projectId, chainId: $chainId, address: $address) {
        balance
        creditBalance
        erc20Balance
        volume
        volumeUsd
        paymentsCount
      }
    }
  `, { projectId, chainId, address });

  return data.participant;
}

/**
 * Get trending projects
 */
async function getTrendingProjects(chainId = null, limit = 10) {
  const where = chainId ? { chainId } : {};

  const data = await query(`
    query($where: ProjectWhereInput, $limit: Int!) {
      projects(
        where: $where
        orderBy: "trendingScore"
        orderDirection: "desc"
        limit: $limit
      ) {
        items {
          projectId
          chainId
          name
          handle
          trendingScore
          trendingVolume
          trendingPaymentsCount
        }
      }
    }
  `, { where, limit });

  return data.projects.items;
}

/**
 * Get historical snapshot for governance
 */
async function getSnapshot(suckerGroupId, timestamp) {
  const response = await fetch(`${BENDYSTRAW_URL}/${API_KEY}/participants`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ suckerGroupId, timestamp })
  });

  return await response.json();
}

/**
 * Get unified activity feed (all event types)
 */
async function getActivityFeed(projectId, chainId, limit = 50) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!, $limit: Int!) {
      activityEvents(
        where: { projectId: $projectId, chainId: $chainId }
        orderBy: "timestamp"
        orderDirection: "desc"
        limit: $limit
      ) {
        items {
          id
          timestamp
          txHash
          from
          type
          payEvent { amount, amountUsd, beneficiary, memo }
          cashOutTokensEvent { cashOutCount, reclaimAmount, holder }
          mintNftEvent { tierId, tokenId }
          sendPayoutsEvent { amount, amountPaidOut, fee }
          borrowLoanEvent { borrowAmount, collateral }
        }
      }
    }
  `, { projectId, chainId, limit });

  return data.activityEvents.items;
}

/**
 * Get active loans for a project
 */
async function getLoans(projectId, chainId, limit = 100) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!, $limit: Int!) {
      loans(
        where: { projectId: $projectId, chainId: $chainId }
        orderBy: "createdAt"
        orderDirection: "desc"
        limit: $limit
      ) {
        items {
          id
          borrowAmount
          collateral
          prepaidDuration
          prepaidFeePercent
          owner
          beneficiary
          createdAt
        }
        totalCount
      }
    }
  `, { projectId, chainId, limit });

  return {
    loans: data.loans.items,
    total: data.loans.totalCount
  };
}

/**
 * Get wallet portfolio across all projects
 */
async function getWalletPortfolio(address) {
  const data = await query(`
    query($address: String!) {
      wallet(address: $address) {
        address
        volume
        volumeUsd
        lastPaidTimestamp
        participants(limit: 100) {
          items {
            projectId
            chainId
            balance
            volume
            project { name, handle }
          }
        }
      }
    }
  `, { address });

  return data.wallet;
}

/**
 * Get NFT tier details with metadata
 */
async function getNFTTiers(projectId, chainId) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!) {
      nftTiers(
        where: { projectId: $projectId, chainId: $chainId }
        orderBy: "tierId"
        orderDirection: "asc"
        limit: 100
      ) {
        items {
          tierId
          price
          initialSupply
          remainingSupply
          category
          votingUnits
          resolvedUri
          metadata
          svg
        }
      }
    }
  `, { projectId, chainId });

  return data.nftTiers.items;
}

/**
 * Get historical project snapshots for charting
 */
async function getProjectHistory(projectId, chainId, limit = 100) {
  const data = await query(`
    query($projectId: Int!, $chainId: Int!, $limit: Int!) {
      projectMoments(
        where: { projectId: $projectId, chainId: $chainId }
        orderBy: "timestamp"
        orderDirection: "desc"
        limit: $limit
      ) {
        items {
          block
          timestamp
          volume
          volumeUsd
          balance
          trendingScore
        }
      }
    }
  `, { projectId, chainId, limit });

  return data.projectMoments.items;
}

// Example usage
async function main() {
  // Get project on Ethereum mainnet
  const project = await getProject(1, 1);
  console.log(`${project.name}: ${project.balance} wei balance`);

  // If omnichain, get aggregated stats
  if (project.suckerGroupId) {
    const omni = await getOmnichainStats(project.suckerGroupId);
    console.log(`Omnichain total: ${omni.volume} wei volume across ${omni.projects_rel.length} chains`);
  }

  // Get recent activity
  const payments = await getRecentPayments(1, 1, 5);
  console.log(`Last ${payments.length} payments:`);
  payments.forEach(p => {
    console.log(`  ${p.from.slice(0,8)}... paid ${p.amount} wei`);
  });

  // Get top holders
  const { holders, total } = await getTopHolders(1, 1, 10);
  console.log(`Top 10 of ${total} holders:`);
  holders.forEach((h, i) => {
    console.log(`  ${i + 1}. ${h.address.slice(0,8)}... - ${h.balance} tokens`);
  });
}

main().catch(console.error);
```

---

## BendystrawClient Class

```javascript
class BendystrawClient {
  constructor(apiKey, isTestnet = false) {
    this.baseUrl = isTestnet
      ? 'https://testnet.bendystraw.xyz'
      : 'https://bendystraw.xyz';
    this.apiKey = apiKey;
  }

  async query(graphql, variables = {}) {
    const response = await fetch(`${this.baseUrl}/${this.apiKey}/graphql`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: graphql, variables })
    });

    if (!response.ok) {
      throw new Error(`Bendystraw request failed: ${response.statusText}`);
    }

    const result = await response.json();
    if (result.errors) {
      throw new Error(result.errors[0].message);
    }

    return result.data;
  }

  // Convenience methods
  async getProject(projectId, chainId) { ... }
  async getSuckerGroup(id) { ... }
  async getPayments(projectId, chainId, limit) { ... }
  async getParticipants(projectId, chainId, limit) { ... }
  async getSnapshot(suckerGroupId, timestamp) { ... }
}
```

---

## Server-Side Proxy

Since the API key must be kept secret, use a server-side proxy:

### Next.js API Route

```typescript
// pages/api/bendystraw.ts
export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const response = await fetch(
    `https://bendystraw.xyz/${process.env.BENDYSTRAW_API_KEY}/graphql`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req.body)
    }
  );

  const data = await response.json();
  res.json(data);
}
```

### Express Middleware

```javascript
app.post('/api/bendystraw', async (req, res) => {
  const response = await fetch(
    `https://bendystraw.xyz/${process.env.BENDYSTRAW_API_KEY}/graphql`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req.body)
    }
  );

  res.json(await response.json());
});
```

---

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `Unauthorized` | Invalid API key | Verify API key is correct |
| `Rate limited` | Too many requests | Add backoff/retry logic |
| `Invalid query` | GraphQL syntax error | Check query structure |
| `Not found` | Entity doesn't exist | Verify projectId/chainId |
| `Timeout` | Query too complex | Reduce limit, add filters |

---

## Gotchas & Common Pitfalls

### V4 vs V5 Protocol Confusion

**CRITICAL:** V4 and V5 are completely different protocols with different contract addresses.
Project #1 on V4 is NOT the same as Project #1 on V5. Never mix V4 and V5 addresses.

### V5.0 vs V5.1 Contract Confusion

**CRITICAL:** Within V5, there are two contract versions: V5.0 and V5.1. Contracts that have
both versions MUST NOT be mixed. A project using JBController5_1 MUST use JBMultiTerminal5_1.

**Shared contracts (work with both V5.0 and V5.1):**

| Contract | Address |
|----------|---------|
| JBProjects | `0x885f707efa18d2cb12f05a3a8eba6b4b26c8c1d4` |
| JBTokens | `0x4d0edd347fb1fa21589c1e109b3474924be87636` |
| JBDirectory | `0x0061e516886a0540f63157f112c0588ee0651dcf` |
| JBSplits | `0x7160a322fea44945a6ef9adfd65c322258df3c5e` |

**V5.0 contracts (for revnets and older projects):**

| Contract | Address |
|----------|---------|
| JBController | `0x27da30646502e2f642be5281322ae8c394f7668a` |
| JBMultiTerminal | `0x2db6d704058e552defe415753465df8df0361846` |
| JBRulesets | `0x6292281d69c3593fcf6ea074e5797341476ab428` |
| REVDeployer | `0x2ca27bde7e7d33e353b44c27acfcf6c78dde251d` |
| JB721TiersHookDeployer | `0x7e4f7bfeab74bbae3eb12a62f2298bf2be16fc93` |

**V5.1 contracts (for new projects):**

| Contract | Address |
|----------|---------|
| JBController5_1 | `0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1` |
| JBMultiTerminal5_1 | `0x52869db3d61dde1e391967f2ce5039ad0ecd371c` |
| JBRulesets5_1 | `0xd4257005ca8d27bbe11f356453b0e4692414b056` |
| JBOmnichainDeployer5_1 | `0x587bf86677ec0d1b766d9ba0d7ac2a51c6c2fc71` |
| JB721TiersHookDeployer5_1 | `0x7e6e7db5081c59f2df3c83b54eb0c4d029e9898e` |

**Determining project version:** Query `JBDirectory.controllerOf(projectId)` and compare:
- `0x27da30646502e2f642be5281322ae8c394f7668a` = V5.0 (use JBMultiTerminal, JBRulesets)
- `0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1` = V5.1 (use JBMultiTerminal5_1, JBRulesets5_1)

See `/jb-v5-v51-contracts` for complete reference and code patterns.

### Token Symbol Confusion

**CRITICAL:** The `tokenSymbol` field in Bendystraw returns the **base/accounting token** (e.g., "ETH" or "USDC"), NOT the project's issued ERC20 token symbol (e.g., "NANA" for Bananapus).

To get the project's issued token symbol, you must query the blockchain directly:

```javascript
import { createPublicClient, http } from 'viem'
import { mainnet } from 'viem/chains'

// JBTokens address (same on all V5 chains)
const JB_TOKENS = '0x4d0edd347fb1fa21589c1e109b3474924be87636'

const TOKEN_ABI = [
  {
    name: 'tokenOf',
    type: 'function',
    stateMutability: 'view',
    inputs: [{ name: 'projectId', type: 'uint256' }],
    outputs: [{ name: '', type: 'address' }],
  },
  {
    name: 'symbol',
    type: 'function',
    stateMutability: 'view',
    inputs: [],
    outputs: [{ name: '', type: 'string' }],
  },
]

async function getProjectTokenSymbol(projectId: number, chainId: number) {
  const client = createPublicClient({ chain: mainnet, transport: http() })

  // Get the token address from JBTokens
  const tokenAddress = await client.readContract({
    address: JB_TOKENS,
    abi: TOKEN_ABI,
    functionName: 'tokenOf',
    args: [BigInt(projectId)],
  })

  // Zero address means no ERC20 deployed yet (using credits only)
  if (tokenAddress === '0x0000000000000000000000000000000000000000') {
    return null
  }

  // Get symbol from the token contract
  return await client.readContract({
    address: tokenAddress,
    abi: TOKEN_ABI,
    functionName: 'symbol',
  })
}
```

### GraphQL Type Inconsistencies

Different queries expect different GraphQL types for the same conceptual values. This causes silent failures if you use the wrong type:

| Query | projectId type | chainId type | version type |
|-------|---------------|--------------|--------------|
| `project()` | `Float!` | `Float!` | `Float!` |
| `payEvents()` | `Int!` | `Int!` | `Int!` |
| `participants()` | `Int!` | `Int` | - |
| `projects()` | - | - | - |

**Example of the issue:**

```graphql
# This works (project query uses Float)
query GetProject($projectId: Float!, $chainId: Float!, $version: Float!) {
  project(projectId: $projectId, chainId: $chainId, version: $version) { ... }
}

# This fails silently if you pass Float instead of Int
query GetPayEvents($projectId: Int!, $chainId: Int!, $version: Int!) {
  payEvents(where: { projectId: $projectId, chainId: $chainId, version: $version }) { ... }
}
```

**Best practice:** Check the schema or use the GraphQL playground to verify expected types for each query.

### SuckerGroup Cross-Chain Aggregation

For omnichain projects, use `suckerGroupId` to get aggregated data across all chains instead of querying each chain separately:

```javascript
// INEFFICIENT: Query each chain separately
const chains = [1, 10, 8453, 42161]
const balances = await Promise.all(
  chains.map(chainId => getProjectBalance(projectId, chainId))
)
const totalBalance = balances.reduce((sum, b) => sum + b, 0n)

// EFFICIENT: Use suckerGroup for cross-chain totals
const project = await getProject(projectId, chainId)
if (project.suckerGroupId) {
  const group = await getSuckerGroup(project.suckerGroupId)
  // group.balance is already the cross-chain total
  // group.projects_rel has per-chain breakdown
}
```

The `suckerGroup` query returns:
- Pre-aggregated totals (`balance`, `volume`, `tokenSupply`, etc.)
- Per-chain breakdown via `projects_rel`
- Consistent data without race conditions from parallel queries

### ETH vs USDC Project Currency

**CRITICAL:** Projects can use different base currencies (ETH or USDC). The `amount`, `balance`, and `volume` fields use different decimal precision depending on the currency:

| Currency | Decimals | Code |
|----------|----------|------|
| ETH | 18 | 1 |
| USDC | 6 | 2 |

The currency info is available from the `suckerGroup` or `participants` query:

```graphql
query GetSuckerGroup($id: String!) {
  suckerGroup(id: $id) {
    projects_rel {
      projectId
      chainId
      decimals       # 18 for ETH, 6 for USDC
      currency       # 1 for ETH, 2 for USDC
      balance
    }
  }
}
```

**Formatting amounts correctly:**

```javascript
import { formatUnits } from 'viem'

function formatAmount(wei, decimals, currency) {
  const num = parseFloat(formatUnits(BigInt(wei), decimals))
  const symbol = currency === 2 ? 'USDC' : 'ETH'
  // USDC uses fewer decimal places for display
  const precision = currency === 2 ? 2 : 4
  return `${num.toFixed(precision)} ${symbol}`
}

// Example: USDC project (6 decimals)
formatAmount('1000000', 6, 2)    // "1.00 USDC"

// Example: ETH project (18 decimals)
formatAmount('1000000000000000000', 18, 1)  // "1.0000 ETH"
```

**Common mistake:** Using `formatEther()` (assumes 18 decimals) for USDC projects will show wildly incorrect values. Always detect the currency first and use `formatUnits()` with the correct decimals.

---

## Best Practices

1. **Use server-side proxy** - Never expose API key in frontend code
2. **Cache responses** - Data updates every ~1 minute, cache accordingly
3. **Query only needed fields** - Reduces payload size and latency
4. **Use pagination** - Don't fetch thousands of records at once
5. **Handle nulls** - Fields like `volumeUsd`, `handle` may be null
6. **Consider freshness** - Indexer may lag 1-2 blocks behind chain
7. **Use filters** - Narrow queries by chainId, projectId when possible
8. **Always include version** - V4 and V5 projects with the same projectId are completely different
9. **Use BigInt for USD values** - volumeUsd is 18 decimals; parseFloat loses precision on large values
10. **Group by projectId + version** - Same project across chains should be grouped, but different versions should not
11. **Check GraphQL types** - Different queries expect Float vs Int for the same fields
12. **Use suckerGroup for cross-chain data** - More efficient than querying each chain separately
13. **Fetch token symbols from chain** - Bendystraw's tokenSymbol is the accounting token, not the project's issued token
14. **Detect currency before formatting** - Use `formatUnits(wei, decimals)` not `formatEther(wei)` since USDC projects use 6 decimals

---

## Use Cases

- **Project dashboards** - Display stats, activity, holders
- **Unified activity feeds** - Use `activityEvents` for all-in-one activity streams
- **Governance snapshots** - Get token balances at specific timestamps
- **Analytics** - Track trends, volumes, contributor growth via `projectMoments`
- **Portfolio tracking** - Use `wallet` query for user positions across all projects
- **Omnichain aggregation** - Unified view via `suckerGroup` and `suckerGroupMoments`
- **Airdrops** - Generate recipient lists from holder data
- **Loan dashboards** - Track RevLoans borrowing, repayments, liquidations
- **NFT galleries** - Full tier metadata via `nftTiers` including SVGs and pricing
- **Cross-chain tracking** - Monitor token bridging via `suckerTransactions`
- **Treasury management** - Track payouts and allowance usage

---

## Related Skills

- `/jb-relayr` - Execute multi-chain transactions
- `/jb-omnichain-ui` - Build UIs with Bendystraw data
- `/jb-query` - Direct on-chain queries via cast/ethers
- `/jb-revloans` - RevLoans protocol integration
- `/jb-loan-queries` - Loan-specific query patterns
- `/jb-nft-gallery-ui` - Build NFT galleries with tier data

### jb-cash-out-curve/SKILL.md

---
name: jb-cash-out-curve
description: |
  Juicebox V5 cash out redemption calculations using the bonding curve formula.
  Use when: (1) displaying cash out values in UI, (2) explaining redemption amounts
  to users, (3) calculating what percentage of treasury a cash out returns.
  The simple "X% of proportional share" is WRONG - must use bonding curve formula.
---

# Juicebox V5 Cash Out Bonding Curve

## Problem

When displaying cash out / redemption values in Juicebox V5 UIs, it's tempting to show
a simple message like "Cashing out returns 90% of proportional treasury share" (for a
10% tax rate). This is **incorrect** and misleading to users.

The actual redemption amount depends on a bonding curve formula where the percentage
of supply being cashed out affects the return.

## Context / Trigger Conditions

- Building UI that shows cash out / redemption values
- Explaining to users what they'll receive when cashing out
- Any display of `cashOutTaxRate` impact on redemptions
- When you see code like `retainedPercent = 100 - cashOutTax` - this is WRONG

## Solution

### The Bonding Curve Formula

```
reclaimAmount = (x * s / y) * ((1 - r) + (r * x / y))
```

Where:
- `x` = number of tokens being cashed out
- `s` = surplus (treasury overflow available for redemption)
- `y` = total token supply
- `r` = cash out tax rate as decimal (0 to 1, where 0.1 = 10%)

### Normalized Form

When working with fractions (what % of supply is being cashed out):

```
Let f = x/y (fraction of supply being cashed out)
reclaimFraction = f * ((1 - r) + (r * f))
```

Where `reclaimFraction` is the fraction of surplus received.

### Key Insight

The return depends on HOW MUCH of the supply is being cashed out, not just the tax rate.
Cashing out a larger percentage of supply returns proportionally less per token.

### Example Calculation

With 10% cash out tax rate (`r = 0.1`), cashing out 10% of supply (`f = 0.1`):

```javascript
reclaimFraction = 0.1 * ((1 - 0.1) + (0.1 * 0.1))
reclaimFraction = 0.1 * (0.9 + 0.01)
reclaimFraction = 0.1 * 0.91
reclaimFraction = 0.091  // 9.1% of surplus
```

So cashing out 10% of the supply gets ~9.1% of the surplus (not 9% as simple math would suggest).

### Code Implementation

```typescript
// WRONG - Don't do this:
const retainedPercent = 100 - (cashOutTaxRate / 100)
message = `Cashing out returns ${retainedPercent}% of proportional treasury share`

// CORRECT - Use bonding curve:
function calculateCashOutReturn(
  tokensToRedeem: number,
  totalSupply: number,
  surplus: number,
  cashOutTaxRate: number // 0-10000 basis points
): number {
  const r = cashOutTaxRate / 10000  // Convert basis points to 0-1
  const x = tokensToRedeem
  const y = totalSupply
  const s = surplus

  // Bonding curve formula
  return (x * s / y) * ((1 - r) + (r * x / y))
}

// For UI display with example percentage:
const r = cashOutTaxRate / 10000
const exampleFraction = 0.1  // 10% of supply
const returnFraction = exampleFraction * ((1 - r) + (r * exampleFraction))
const returnPercent = (returnFraction * 100).toFixed(1)
message = `Cashing out 10% of ${tokenSymbol} gets ~${returnPercent}% of treasury`
```

## Verification

Test with known values:
- `r = 0` (no tax): `reclaimFraction = f` (linear, full proportional return)
- `r = 1` (100% tax): `reclaimFraction = f * f` (quadratic, harsh penalty)
- `r = 0.1, f = 0.1`: `reclaimFraction = 0.091` (9.1%)
- `r = 0.1, f = 0.5`: `reclaimFraction = 0.5 * (0.9 + 0.05) = 0.475` (47.5%)

## Example

In the RulesetSchedule component's Juicy Summary:

```typescript
// Cash out - redemption value using bonding curve formula
const cashOutTaxRate = ruleset.cashOutTaxRate / 10000
if (cashOutTaxRate >= 1) {
  actionItems.push({ action: 'caution', message: 'Cash outs disabled' })
} else if (cashOutTaxRate > 0) {
  const x = 0.1 // 10% of supply
  const y = x * ((1 - cashOutTaxRate) + (cashOutTaxRate * x))
  const returnPercent = (y * 100).toFixed(1)
  actionItems.push({
    action: 'cash-out',
    message: `Cashing out 10% of ${tokenSymbol} gets ~${returnPercent}% of treasury`,
  })
}
```

## Notes

- The `cashOutTaxRate` in Juicebox V5 is stored in basis points (0-10000)
- A rate of 10000 (100%) means cash outs are effectively disabled
- The formula assumes the treasury "overflow" is the redeemable amount
- This bonding curve incentivizes holding - early/small cash outs get better rates
- The CashOutCurve visualization component can show this graphically

## References

- Juicebox V5 JBRulesets contract
- Cash out bonding curve formula: `y = (o * x / s) * ((1 - r) + (r * x / s))`
  - Normalized to: `y = x * ((1 - r) + (r * x))` where x is fraction of supply

### jb-cash-out-hook/SKILL.md

---
name: jb-cash-out-hook
description: Generate custom Juicebox V5 cash out hooks from natural language specifications. Creates Solidity contracts implementing IJBCashOutHook and/or IJBRulesetDataHook with Foundry tests. First evaluates if off-the-shelf solutions (721 hook, Revnet) fit the use case.
---

# Juicebox V5 Cash Out Hook Generator

Generate custom cash out hooks for Juicebox V5 projects based on natural language specifications.

## Before Writing Custom Code

**Always evaluate if an off-the-shelf solution fits the user's needs:**

| User Need | Recommended Solution |
|-----------|---------------------|
| Burn NFTs to reclaim funds | Deploy **nana-721-hook-v5** directly |
| Fee extraction on cash outs | Deploy a **Revnet** (extracts 2.5% fees) |
| Autonomous treasury with cash out rules | Use **revnet-core-v5** |

If off-the-shelf solutions fit, guide the user to deploy them instead of generating custom code.

## V5 Cash Out Hook Architecture

Cash out hooks in V5 follow a two-stage pattern:

### Stage 1: Data Hook (beforeCashOutRecordedWith)
- Receives cash out info before recording
- Returns tax rate, count, supply, and hook specifications
- Can modify the effective cash out calculation
- Implements `IJBRulesetDataHook`

### Stage 2: Cash Out Hook (afterCashOutRecordedWith)
- Executes after cash out is recorded
- Receives forwarded funds and context
- Implements `IJBCashOutHook`

## JBAfterCashOutRecordedContext Fields

```solidity
struct JBAfterCashOutRecordedContext {
    address holder;                 // Token holder cashing out
    uint256 projectId;              // Project ID
    uint256 rulesetId;              // Current ruleset ID
    uint256 cashOutCount;           // Tokens being cashed out
    JBTokenAmount reclaimedAmount;  // Amount reclaimed by holder
    JBTokenAmount forwardedAmount;  // Amount forwarded to hook
    uint256 cashOutTaxRate;         // Tax rate (0-10000)
    address payable beneficiary;    // Receives reclaimed funds
    bytes hookMetadata;             // Data from data hook
    bytes cashOutMetadata;          // Data from cash out initiator
}
```

## Design Patterns

### Simple Cash Out Hook (afterCashOutRecordedWith only)
Use when you only need to execute logic after cash out without modifying calculations.

```solidity
contract SimpleCashOutHook is IJBCashOutHook, ERC165 {
    function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context) external payable {
        // Validate caller is a project terminal
        // Execute custom logic with forwarded funds
    }

    function supportsInterface(bytes4 interfaceId) public view override returns (bool) {
        return interfaceId == type(IJBCashOutHook).interfaceId || super.supportsInterface(interfaceId);
    }
}
```

### Data Hook + Cash Out Hook (full control)
Use when you need to modify tax rate, supply calculations, or intercept funds.

```solidity
contract FullCashOutHook is IJBRulesetDataHook, IJBCashOutHook, ERC165 {
    function beforeCashOutRecordedWith(JBBeforeCashOutRecordedContext calldata context)
        external view returns (
            uint256 cashOutTaxRate,
            uint256 cashOutCount,
            uint256 totalSupply,
            JBCashOutHookSpecification[] memory hookSpecifications
        )
    {
        // Calculate custom tax rate or modify supply
        // Specify hooks and forwarded amounts
    }

    function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context) external payable {
        // Execute with forwarded funds
        // Handle fee extraction, burning, etc.
    }

    function beforePayRecordedWith(JBBeforePayRecordedContext calldata context)
        external view returns (uint256 weight, JBPayHookSpecification[] memory hookSpecifications)
    {
        // Pass through if not handling payments
        return (context.weight, new JBPayHookSpecification[](0));
    }

    function hasMintPermissionFor(uint256) external pure returns (bool) {
        return false;
    }
}
```

### Fee Extraction Pattern (from revnet-core-v5)
Route a percentage of cash outs to a fee beneficiary.

```solidity
function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context) external payable {
    // Forward fee to beneficiary
    uint256 feeAmount = context.forwardedAmount.value;
    if (feeAmount > 0) {
        // Process fee payment
    }
}
```

### NFT Burning Pattern (from nana-721-hook-v5)
Burn NFTs when cashing out to reclaim proportional funds.

```solidity
function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context) external payable {
    // Decode token IDs from metadata
    uint256[] memory tokenIds = abi.decode(context.cashOutMetadata, (uint256[]));

    // Verify ownership and burn
    for (uint256 i; i < tokenIds.length; i++) {
        _burn(tokenIds[i]);
    }
}
```

## Generation Guidelines

1. **Ask clarifying questions** about the desired cash out behavior
2. **Evaluate off-the-shelf options** first
3. **Choose the simplest pattern** that meets requirements
4. **Include terminal validation** in afterCashOutRecordedWith
5. **Generate Foundry tests** with fork testing
6. **Use correct V5 terminology** (cash out, not redemption)

## Example Prompts

- "Create a cash out hook that burns an NFT to unlock full reclaim value"
- "I want to extract a 5% fee on all cash outs to a treasury address"
- "Build a hook that only allows cash outs after a vesting period"
- "Create a hook that requires holding a specific NFT to cash out"

## Reference Implementations

- **nana-721-hook-v5**: https://github.com/Bananapus/nana-721-hook-v5 (burns NFTs on cash out)
- **revnet-core-v5**: https://github.com/rev-net/revnet-core-v5 (fee extraction)

## Output Format

Generate:
1. Main contract in `src/`
2. Interface in `src/interfaces/` if needed
3. Test file in `test/`
4. Deployment script in `script/` if requested

Use Foundry project structure with forge-std.

### jb-decode/SKILL.md

---
name: jb-decode
description: Decode and analyze Juicebox V5 transaction calldata. Explain what a transaction does, decode function parameters, and analyze historical transactions using cast or ethers.js.
---

# Juicebox V5 Transaction Decoder

Decode and analyze Juicebox V5 transaction calldata.

## Common Function Selectors

### JBMultiTerminal
```
pay(uint256,address,uint256,address,uint256,string,bytes)
  Selector: 0x...
  - Pay into a project

cashOutTokensOf(address,uint256,uint256,address,uint256,address,bytes)
  Selector: 0x...
  - Cash out tokens for funds

sendPayoutsOf(uint256,address,uint256,uint256,uint256)
  Selector: 0x...
  - Distribute payouts to splits

useAllowanceOf(uint256,address,uint256,uint256,uint256,address,address,string)
  Selector: 0x...
  - Use surplus allowance
```

### JBController
```
launchProjectFor(address,string,(uint256,uint256,uint256,uint256,address,(uint256,uint256,uint256,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,address,uint256),(uint256,(bool,uint256,uint256,address,uint256,address)[])[],(address,address,(uint256,uint32)[],(uint256,uint32)[])[])[],(address,(address,uint8,uint32)[])[],string)
  - Launch a new project

queueRulesetsOf(uint256,(uint256,uint256,uint256,uint256,address,(uint256,uint256,uint256,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,bool,address,uint256),(uint256,(bool,uint256,uint256,address,uint256,address)[])[],(address,address,(uint256,uint32)[],(uint256,uint32)[])[])[],string)
  - Queue new rulesets

mintTokensOf(uint256,uint256,address,string,bool)
  - Mint tokens

burnTokensOf(address,uint256,uint256,string)
  - Burn tokens
```

## Decoding with Cast

### Decode Calldata
```bash
# Get the function signature
cast 4byte <first-4-bytes-of-calldata>

# Decode full calldata (need ABI)
cast calldata-decode "pay(uint256,address,uint256,address,uint256,string,bytes)" <calldata>
```

### Decode Transaction
```bash
# Get transaction details
cast tx <txhash> --rpc-url $RPC_URL

# Decode the input
cast tx <txhash> --rpc-url $RPC_URL | grep input
```

### Example: Decode a Pay Transaction
```bash
# Assuming calldata starts with pay() selector
cast calldata-decode \
    "pay(uint256,address,uint256,address,uint256,string,bytes)" \
    "0x..." \
    # Returns:
    # projectId: 123
    # token: 0x0000...0000 (native)
    # amount: 1000000000000000000
    # beneficiary: 0x...
    # minReturnedTokens: 0
    # memo: "Supporting the project"
    # metadata: 0x...
```

## Decoding with ethers.js

### Setup
```typescript
import { ethers } from 'ethers';

// Terminal ABI fragment
const TERMINAL_ABI = [
    'function pay(uint256 projectId, address token, uint256 amount, address beneficiary, uint256 minReturnedTokens, string memo, bytes metadata) payable returns (uint256)',
    'function cashOutTokensOf(address holder, uint256 projectId, uint256 cashOutCount, address tokenToReclaim, uint256 minTokensReclaimed, address beneficiary, bytes metadata) returns (uint256)',
    'function sendPayoutsOf(uint256 projectId, address token, uint256 amount, uint256 currency, uint256 minTokensPaidOut) returns (uint256)',
];

const iface = new ethers.Interface(TERMINAL_ABI);
```

### Decode Calldata
```typescript
function decodeCalldata(calldata: string) {
    try {
        const decoded = iface.parseTransaction({ data: calldata });
        return {
            name: decoded.name,
            args: decoded.args,
            signature: decoded.signature,
        };
    } catch (e) {
        return null;
    }
}
```

### Decode Transaction from Hash
```typescript
async function decodeTransaction(txHash: string) {
    const provider = new ethers.JsonRpcProvider(process.env.RPC_URL);
    const tx = await provider.getTransaction(txHash);

    if (!tx) throw new Error('Transaction not found');

    const decoded = iface.parseTransaction({ data: tx.data });

    return {
        from: tx.from,
        to: tx.to,
        value: ethers.formatEther(tx.value),
        function: decoded?.name,
        args: decoded?.args,
    };
}
```

## Transaction Analysis Examples

### Pay Transaction
```
Function: pay(uint256,address,uint256,address,uint256,string,bytes)
Parameters:
  projectId: 123          → Paying into project #123
  token: 0x000...000      → Using native currency (ETH)
  amount: 1e18            → Paying 1 ETH
  beneficiary: 0xABC...   → Tokens go to this address
  minReturnedTokens: 0    → No minimum (accepts any amount)
  memo: "Great project!"  → Payment memo
  metadata: 0x...         → Optional hook metadata

Effect: Sends 1 ETH to project #123, mints tokens to 0xABC...
```

### Cash Out Transaction
```
Function: cashOutTokensOf(...)
Parameters:
  holder: 0xABC...        → Token holder cashing out
  projectId: 123          → From project #123
  cashOutCount: 1000e18   → Cashing out 1000 tokens
  tokenToReclaim: 0x0...  → Reclaiming ETH
  minTokensReclaimed: 0   → No minimum
  beneficiary: 0xABC...   → ETH goes here
  metadata: 0x...         → Optional hook metadata

Effect: Burns 1000 tokens, sends proportional ETH to 0xABC...
```

### Queue Rulesets Transaction
```
Function: queueRulesetsOf(...)
Parameters:
  projectId: 123
  rulesetConfigs: [...]   → New ruleset configurations
  memo: "Update params"

Effect: Queues new ruleset(s) that activate when current ends
```

## Decoding Hook Metadata

Hook metadata is ABI-encoded. Common patterns:

### Buyback Hook Metadata
```solidity
// Encode
bytes memory metadata = abi.encode(amountToSwapWith, minimumSwapAmountOut);

// Decode
(uint256 amountToSwapWith, uint256 minimumSwapAmountOut) = abi.decode(metadata, (uint256, uint256));
```

### 721 Hook Metadata
```solidity
// Encode tier IDs to mint
bytes memory metadata = abi.encode(tierIds);

// Decode
uint256[] memory tierIds = abi.decode(metadata, (uint256[]));
```

## Generation Guidelines

1. **Identify the contract** from the `to` address
2. **Extract function selector** (first 4 bytes)
3. **Decode parameters** using the appropriate ABI
4. **Explain the effect** in plain language
5. **Decode nested metadata** if present

## Example Prompts

- "What does this transaction do? 0x..."
- "Decode this calldata for JBMultiTerminal"
- "Explain what happened in transaction 0xabc..."
- "What parameters were used in this pay() call?"

### jb-deploy-ui/SKILL.md

---
name: jb-deploy-ui
description: Generate minimal frontends for deploying Juicebox V5 projects and hooks. Creates standalone HTML files with wallet connection, transaction forms, and live status updates.
---

# Juicebox V5 Deployment UI Generator

Generate simple frontends for deploying Juicebox projects, hooks, and configurations. Uses shared styles and viem for blockchain interactions.

## Philosophy

> **Show users exactly what they're doing. Make wallet connection trivial. Display transactions in flight.**

- Single HTML file, no build step
- viem from ESM CDN
- Shared CSS from `/shared/styles.css`
- Clear transaction previews before signing

## Template: Project Deployment UI

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Deploy Juicebox Project</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    .preview { background: var(--bg-primary); border: 1px solid var(--border-color); border-radius: 4px; padding: 0.75rem; font-family: monospace; font-size: 0.75rem; margin: 0.5rem 0; white-space: pre-wrap; word-break: break-all; }
  </style>
</head>
<body>
  <div class="container" style="max-width: 640px;">
    <h1>Deploy Juicebox Project</h1>

    <div class="card">
      <button class="btn" id="connect-btn" onclick="connectWallet()">Connect Wallet</button>
      <div id="wallet-status" class="hidden" style="margin-top: 0.75rem;">
        <span class="badge-success">Connected: <span id="wallet-address"></span> on <span id="network-name"></span></span>
      </div>
    </div>

    <div class="card">
      <h2>Project Details</h2>
      <label>Project Name</label>
      <input type="text" id="project-name" placeholder="My Project">
      <label>Description</label>
      <textarea id="project-description" rows="3" placeholder="What is this project for?"></textarea>
      <label>Owner Address (defaults to connected wallet)</label>
      <input type="text" id="owner-address" placeholder="0x...">
    </div>

    <div class="card">
      <h2>Ruleset Configuration</h2>
      <label>Duration (days, 0 = no cycles)</label>
      <input type="number" id="duration" value="0" min="0">
      <label>Tokens per ETH</label>
      <input type="number" id="weight" value="1000000" min="0">
      <label>Reserved Rate (%)</label>
      <input type="number" id="reserved-rate" value="0" min="0" max="100">
      <label>Cash Out Tax Rate (%)</label>
      <input type="number" id="cash-out-tax" value="0" min="0" max="100">
    </div>

    <div class="card">
      <h2>Transaction Preview</h2>
      <div id="tx-preview" class="preview">Connect wallet to see preview</div>
      <button class="btn" id="deploy-btn" onclick="deploy()" disabled>Deploy Project</button>
    </div>

    <div id="tx-status" class="card hidden"></div>
  </div>

  <script type="module">
    import { createWalletClient, createPublicClient, custom, http, parseEther, zeroAddress } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, loadChainConfig, truncateAddress, getTxUrl } from '/shared/wallet-utils.js';

    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };

    const CONTROLLER_ABI = [{
      name: 'launchProjectFor', type: 'function', stateMutability: 'nonpayable',
      inputs: [
        { name: 'owner', type: 'address' },
        { name: 'projectUri', type: 'string' },
        { name: 'rulesetConfigurations', type: 'tuple[]', components: [
          { name: 'mustStartAtOrAfter', type: 'uint256' },
          { name: 'duration', type: 'uint256' },
          { name: 'weight', type: 'uint256' },
          { name: 'weightCutPercent', type: 'uint256' },
          { name: 'approvalHook', type: 'address' },
          { name: 'metadata', type: 'tuple', components: [
            { name: 'reservedRate', type: 'uint256' },
            { name: 'cashOutTaxRate', type: 'uint256' },
            { name: 'baseCurrency', type: 'uint256' },
            { name: 'pausePay', type: 'bool' },
            { name: 'pauseCashOut', type: 'bool' },
            { name: 'pauseTransfers', type: 'bool' },
            { name: 'allowOwnerMinting', type: 'bool' },
            { name: 'allowTerminalMigration', type: 'bool' },
            { name: 'allowSetTerminals', type: 'bool' },
            { name: 'allowSetController', type: 'bool' },
            { name: 'allowAddAccountingContexts', type: 'bool' },
            { name: 'allowAddPriceFeed', type: 'bool' },
            { name: 'ownerMustSendPayouts', type: 'bool' },
            { name: 'holdFees', type: 'bool' },
            { name: 'useTotalSurplusForCashOuts', type: 'bool' },
            { name: 'useDataHookForPay', type: 'bool' },
            { name: 'useDataHookForCashOut', type: 'bool' },
            { name: 'dataHook', type: 'address' },
            { name: 'metadata', type: 'uint256' }
          ]},
          { name: 'splitGroups', type: 'tuple[]', components: [] },
          { name: 'fundAccessLimitGroups', type: 'tuple[]', components: [] }
        ]},
        { name: 'terminalConfigurations', type: 'tuple[]', components: [
          { name: 'terminal', type: 'address' },
          { name: 'accountingContexts', type: 'tuple[]', components: [
            { name: 'token', type: 'address' },
            { name: 'decimals', type: 'uint8' },
            { name: 'currency', type: 'uint32' }
          ]}
        ]},
        { name: 'memo', type: 'string' }
      ],
      outputs: [{ type: 'uint256' }]
    }];

    let walletClient = null;
    let publicClient = null;
    let connectedAddress = null;
    let chainId = 1;
    let chainConfig = null;

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install a web3 wallet'); return; }

      try {
        const [address] = await window.ethereum.request({ method: 'eth_requestAccounts' });
        connectedAddress = address;
        chainId = parseInt(await window.ethereum.request({ method: 'eth_chainId' }), 16);

        walletClient = createWalletClient({ chain: CHAINS[chainId], transport: custom(window.ethereum) });
        publicClient = createPublicClient({ chain: CHAINS[chainId], transport: http(CHAIN_CONFIGS[chainId]?.rpc) });
        chainConfig = await loadChainConfig();

        document.getElementById('wallet-address').textContent = truncateAddress(address);
        document.getElementById('network-name').textContent = CHAINS[chainId]?.name || `Chain ${chainId}`;
        document.getElementById('wallet-status').classList.remove('hidden');
        document.getElementById('connect-btn').classList.add('hidden');
        document.getElementById('deploy-btn').disabled = false;

        updatePreview();
      } catch (e) { console.error(e); alert('Failed to connect'); }
    };

    function getConfig() {
      return {
        owner: document.getElementById('owner-address').value || connectedAddress,
        projectUri: '',
        duration: BigInt(parseInt(document.getElementById('duration').value) * 86400),
        weight: parseEther(document.getElementById('weight').value),
        reservedRate: BigInt(parseInt(document.getElementById('reserved-rate').value) * 100),
        cashOutTaxRate: BigInt(parseInt(document.getElementById('cash-out-tax').value) * 100)
      };
    }

    function updatePreview() {
      const config = getConfig();
      document.getElementById('tx-preview').textContent = JSON.stringify({
        owner: config.owner,
        duration: `${config.duration} seconds`,
        weight: `${config.weight} wei`,
        reservedRate: `${config.reservedRate / 100n}%`,
        cashOutTaxRate: `${config.cashOutTaxRate / 100n}%`
      }, null, 2);
    }

    window.deploy = async function() {
      const config = getConfig();
      const addresses = chainConfig?.chains[chainId]?.contracts;
      if (!addresses) { alert('Unsupported network'); return; }

      showStatus('info', 'Please confirm in wallet...');

      try {
        const rulesetConfig = {
          mustStartAtOrAfter: 0n,
          duration: config.duration,
          weight: config.weight,
          weightCutPercent: 0n,
          approvalHook: zeroAddress,
          metadata: {
            reservedRate: config.reservedRate,
            cashOutTaxRate: config.cashOutTaxRate,
            baseCurrency: 0n,
            pausePay: false, pauseCashOut: false, pauseTransfers: false,
            allowOwnerMinting: false, allowTerminalMigration: false,
            allowSetTerminals: false, allowSetController: false,
            allowAddAccountingContexts: false, allowAddPriceFeed: false,
            ownerMustSendPayouts: false, holdFees: false,
            useTotalSurplusForCashOuts: false,
            useDataHookForPay: false, useDataHookForCashOut: false,
            dataHook: zeroAddress, metadata: 0n
          },
          splitGroups: [],
          fundAccessLimitGroups: []
        };

        const terminalConfig = {
          terminal: addresses.JBMultiTerminal,
          accountingContexts: [{ token: '0x000000000000000000000000000000000000EEEe', decimals: 18, currency: 0 }]
        };

        const hash = await walletClient.writeContract({
          address: addresses.JBController,
          abi: CONTROLLER_ABI,
          functionName: 'launchProjectFor',
          args: [config.owner, config.projectUri, [rulesetConfig], [terminalConfig], 'Deployed via Juicebox UI'],
          account: connectedAddress
        });

        showStatus('info', `Transaction sent: ${truncateAddress(hash)}`);
        const receipt = await publicClient.waitForTransactionReceipt({ hash });
        showStatus('success', `Project deployed! <a href="${getTxUrl(chainId, hash)}" target="_blank">View tx</a>`);
      } catch (error) {
        showStatus('error', `Failed: ${error.message}`);
      }
    };

    function showStatus(type, message) {
      const el = document.getElementById('tx-status');
      el.className = `card badge-${type}`;
      el.innerHTML = message;
      el.classList.remove('hidden');
    }

    document.querySelectorAll('input, textarea').forEach(el => el.addEventListener('input', updatePreview));
  </script>
</body>
</html>
```

## Template: 721 NFT Project Deployment

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Deploy NFT Project</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    .tier-card { border: 1px dashed var(--border-color); padding: 1rem; margin-bottom: 0.75rem; border-radius: 4px; }
    .tier-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem; }
    .remove-tier { background: var(--error); padding: 0.25rem 0.5rem; width: auto; font-size: 0.75rem; }
    .add-tier { background: var(--bg-tertiary); margin-bottom: 1rem; }
  </style>
</head>
<body>
  <div class="container" style="max-width: 640px;">
    <h1>Deploy NFT Project</h1>

    <div class="card">
      <button class="btn" id="connect-btn" onclick="connectWallet()">Connect Wallet</button>
      <div id="wallet-status" class="hidden" style="margin-top: 0.75rem;">
        <span class="badge-success">Connected: <span id="wallet-address"></span></span>
      </div>
    </div>

    <div class="card">
      <h2>Collection Details</h2>
      <label>Collection Name</label>
      <input type="text" id="collection-name" placeholder="My NFT Collection">
      <label>Symbol</label>
      <input type="text" id="collection-symbol" placeholder="MYNFT">
      <label>Base URI (IPFS folder)</label>
      <input type="text" id="base-uri" placeholder="ipfs://Qm.../">
    </div>

    <div class="card">
      <h2>NFT Tiers</h2>
      <div id="tiers-container"></div>
      <button class="add-tier btn-secondary" onclick="addTier()">+ Add Tier</button>
    </div>

    <div class="card">
      <h2>Treasury Settings</h2>
      <label>Reserved Rate (%)</label>
      <input type="number" id="reserved-rate" value="0" min="0" max="100">
      <label>Cash Out Tax Rate (%)</label>
      <input type="number" id="cash-out-tax" value="0" min="0" max="100">
    </div>

    <div class="card">
      <button class="btn" id="deploy-btn" onclick="deploy()" disabled>Deploy NFT Project</button>
    </div>

    <div id="tx-status" class="card hidden"></div>
  </div>

  <script type="module">
    import { createWalletClient, custom, parseEther, zeroAddress, zeroHash } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { loadChainConfig, truncateAddress } from '/shared/wallet-utils.js';

    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };

    let walletClient = null;
    let connectedAddress = null;
    let chainId = 1;
    let chainConfig = null;
    let tierCount = 0;

    window.addTier = function() {
      tierCount++;
      document.getElementById('tiers-container').insertAdjacentHTML('beforeend', `
        <div class="tier-card" id="tier-${tierCount}">
          <div class="tier-header">
            <strong>Tier ${tierCount}</strong>
            <button class="remove-tier btn" onclick="document.getElementById('tier-${tierCount}').remove()">Remove</button>
          </div>
          <label>Price (ETH)</label>
          <input type="number" class="tier-price" step="0.001" placeholder="0.1">
          <label>Supply</label>
          <input type="number" class="tier-supply" placeholder="100">
          <label>IPFS Hash (Qm...)</label>
          <input type="text" class="tier-ipfs" placeholder="QmYwAPJzv5CZsnA625s3Xf2...">
        </div>
      `);
    };

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install wallet'); return; }
      const [address] = await window.ethereum.request({ method: 'eth_requestAccounts' });
      connectedAddress = address;
      chainId = parseInt(await window.ethereum.request({ method: 'eth_chainId' }), 16);
      walletClient = createWalletClient({ chain: CHAINS[chainId], transport: custom(window.ethereum) });
      chainConfig = await loadChainConfig();

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');
      document.getElementById('deploy-btn').disabled = false;
    };

    function encodeIPFSUri(cid) {
      if (!cid || !cid.startsWith('Qm')) return zeroHash;
      const bs58 = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz';
      let decoded = 0n;
      for (const char of cid) decoded = decoded * 58n + BigInt(bs58.indexOf(char));
      return '0x' + decoded.toString(16).padStart(68, '0').slice(4);
    }

    function getTiers() {
      const tiers = [];
      document.querySelectorAll('.tier-card').forEach((card, i) => {
        const price = card.querySelector('.tier-price').value;
        const supply = card.querySelector('.tier-supply').value;
        const ipfs = card.querySelector('.tier-ipfs').value;
        if (price && supply) {
          tiers.push({
            price: parseEther(price),
            initialSupply: parseInt(supply),
            votingUnits: 0, reserveFrequency: 0, reserveBeneficiary: zeroAddress,
            encodedIPFSUri: encodeIPFSUri(ipfs), category: i + 1, discountPercent: 0,
            allowOwnerMint: false, useReserveBeneficiaryAsDefault: false,
            transfersPausable: false, useVotingUnits: false,
            cannotBeRemoved: false, cannotIncreaseDiscountPercent: false
          });
        }
      });
      return tiers;
    }

    window.deploy = async function() {
      const tiers = getTiers();
      if (tiers.length === 0) { alert('Add at least one tier'); return; }
      const addresses = chainConfig?.chains[chainId]?.contracts;
      if (!addresses?.JB721TiersHookProjectDeployer) { alert('721 Deployer not available'); return; }

      showStatus('info', 'Please confirm in wallet...');

      try {
        // Build hook config and launch config (simplified - full implementation needs complete struct)
        alert(`Deploy ${tiers.length} tier(s) to project via JB721TiersHookProjectDeployer.

This template provides the structure - see /jb-project for full deployment scripts.`);
        showStatus('success', 'See console for tier data');
        console.log('Tiers:', tiers);
      } catch (error) {
        showStatus('error', `Failed: ${error.message}`);
      }
    };

    function showStatus(type, msg) {
      const el = document.getElementById('tx-status');
      el.className = `card badge-${type}`;
      el.textContent = msg;
      el.classList.remove('hidden');
    }

    addTier();
  </script>
</body>
</html>
```

## Template: Revnet Deployment

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Deploy Revnet</title>
  <link rel="stylesheet" href="/shared/styles.css">
</head>
<body>
  <div class="container" style="max-width: 640px;">
    <h1>Deploy Revnet</h1>
    <p style="color: var(--text-muted); margin-bottom: 1.5rem;">Launch an autonomous tokenized treasury</p>

    <div class="card">
      <button class="btn" id="connect-btn" onclick="connectWallet()">Connect Wallet</button>
      <div id="wallet-status" class="hidden" style="margin-top: 0.75rem;">
        <span class="badge-success">Connected: <span id="wallet-address"></span></span>
      </div>
    </div>

    <div class="card">
      <div class="badge-warning" style="margin-bottom: 1rem;">Revnets are autonomous - configuration is permanent after deployment.</div>
      <h2>Token Configuration</h2>
      <label>Token Name</label>
      <input type="text" id="token-name" placeholder="My Revnet Token">
      <label>Token Symbol</label>
      <input type="text" id="token-symbol" placeholder="REV">
    </div>

    <div class="card">
      <h2>Stage 1 Configuration</h2>
      <label>Initial Issuance (tokens per ETH)</label>
      <input type="number" id="initial-issuance" value="1000000" min="1">
      <label>Issuance Cut (% reduction per period)</label>
      <input type="number" id="issuance-cut" value="5" min="0" max="100" step="0.1">
      <label>Cut Frequency (days)</label>
      <input type="number" id="cut-frequency" value="30" min="1">
      <label>Cash Out Tax Rate (%)</label>
      <input type="number" id="cash-out-tax" value="40" min="0" max="100">
      <label>Split to Operator (%)</label>
      <input type="number" id="operator-split" value="20" min="0" max="100">
    </div>

    <div class="card">
      <label>Operator Address</label>
      <input type="text" id="operator-address" placeholder="0x...">
      <p style="font-size: 0.8rem; color: var(--text-muted);">Receives split percentage. Can update splits but not core rules.</p>
    </div>

    <div class="card">
      <button class="btn" id="deploy-btn" onclick="deployRevnet()" disabled>Deploy Revnet</button>
    </div>

    <div id="tx-status" class="card hidden"></div>
  </div>

  <script type="module">
    import { createWalletClient, custom } from 'https://esm.sh/viem';
    import { mainnet, sepolia } from 'https://esm.sh/viem/chains';
    import { loadChainConfig, truncateAddress } from '/shared/wallet-utils.js';

    const CHAINS = { 1: mainnet, 11155111: sepolia };
    let walletClient, connectedAddress, chainId, chainConfig;

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install wallet'); return; }
      const [address] = await window.ethereum.request({ method: 'eth_requestAccounts' });
      connectedAddress = address;
      chainId = parseInt(await window.ethereum.request({ method: 'eth_chainId' }), 16);
      walletClient = createWalletClient({ chain: CHAINS[chainId], transport: custom(window.ethereum) });
      chainConfig = await loadChainConfig();

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');
      document.getElementById('deploy-btn').disabled = false;
      if (!document.getElementById('operator-address').value) {
        document.getElementById('operator-address').value = address;
      }
    };

    window.deployRevnet = async function() {
      const revDeployer = chainConfig?.chains[chainId]?.contractsV5?.REVDeployer;
      if (!revDeployer) { alert('REVDeployer not available on this network'); return; }

      const stageConfig = {
        startsAtOrAfter: 0,
        splitPercent: parseInt(document.getElementById('operator-split').value) * 100,
        initialIssuance: parseInt(document.getElementById('initial-issuance').value),
        issuanceCutFrequency: parseInt(document.getElementById('cut-frequency').value) * 86400,
        issuanceCutPercent: parseInt(parseFloat(document.getElementById('issuance-cut').value) * 100),
        cashOutTaxRate: parseInt(document.getElementById('cash-out-tax').value) * 100
      };

      showStatus('info', 'Revnet deployment configuration ready');
      console.log('Stage config:', stageConfig);
      console.log('REVDeployer:', revDeployer);
      alert('See /jb-project and /jb-ruleset for complete Revnet deployment scripts.');
    };

    function showStatus(type, msg) {
      const el = document.getElementById('tx-status');
      el.className = `card badge-${type}`;
      el.textContent = msg;
      el.classList.remove('hidden');
    }
  </script>
</body>
</html>
```

## V5 Contract Addresses

Load from shared chain config:

```javascript
import { loadChainConfig } from '/shared/wallet-utils.js';

const config = await loadChainConfig();

// V5.1 addresses (new projects)
const controller = config.chains[1].contracts.JBController;
const terminal = config.chains[1].contracts.JBMultiTerminal;

// V5.0 addresses (revnets only)
const revDeployer = config.chains[1].contractsV5.REVDeployer;
```

## Related Skills

- `/jb-project` - Project configuration details
- `/jb-ruleset` - Ruleset parameters
- `/jb-interact-ui` - UIs for interacting with existing projects
- `/jb-omnichain-ui` - Multi-chain deployments

### jb-docs/SKILL.md

---
name: jb-docs
description: Query Juicebox V5 documentation via REST API or MCP server. Search docs, get contract addresses, and find implementation guides.
---

# Juicebox V5 Documentation Lookup

Query Juicebox documentation via the REST API or MCP server.

## MCP Server (Recommended)

Add to your Claude Code or MCP client configuration:

```json
{
  "mcpServers": {
    "juice-docs": {
      "type": "http",
      "url": "https://docs.juicebox.money/api/mcp-sse"
    }
  }
}
```

### MCP Tools Available
- `search_docs` - Search documentation by keyword
- `get_doc` - Get full document content by path
- `list_docs_by_category` - List docs in a category
- `get_doc_structure` - Get documentation structure

### Direct MCP Call Example
```bash
curl -X POST https://docs.juicebox.money/api/mcp-sse \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_docs","arguments":{"query":"pay hook"}}}'
```

## REST API Endpoints

### Search Documentation
```bash
POST https://docs.juicebox.money/api/mcp/search
Content-Type: application/json

{
  "query": "pay hook",
  "category": "all",    # all, developer, user, dao, ecosystem
  "version": "v5",      # v3, v4, v5, all
  "limit": 10
}
```

### Get Specific Document
```bash
POST https://docs.juicebox.money/api/mcp/get-doc
Content-Type: application/json

{
  "path": "dev/v5/learn/overview.md"
}
```

### List Documents by Category
```bash
GET https://docs.juicebox.money/api/mcp/list-docs?category=developer&version=v5
```

### Get Documentation Structure
```bash
GET https://docs.juicebox.money/api/mcp/structure
```

## Using WebFetch

Use WebFetch to query the API or fetch documentation pages directly:

### Search for documentation
```
WebFetch https://docs.juicebox.money/dev/v5/build/pay-hook/
"Extract how to implement a pay hook"
```

### Fetch specific pages
```
WebFetch https://docs.juicebox.money/dev/v5/learn/overview/
"Summarize the V5 protocol overview"
```

## Documentation Structure

```
/dev/                    # Developer documentation root
/dev/v5/learn/           # Conceptual documentation
/dev/v5/build/           # Implementation guides
/dev/v5/api/             # API reference
/dev/v5/api/core/        # Core contract docs
```

## Available Documentation

### Protocol Documentation
- **Learn**: Conceptual guides and protocol overview
- **Build**: Implementation guides and tutorials
- **API**: Technical specifications and contract interfaces

### Contract Addresses
- Deployed addresses for all networks (Ethereum, Optimism, Arbitrum, Base)
- Latest V5 contract addresses
- Hook deployer addresses

### Code References
- Interface definitions
- Struct documentation
- Event signatures

## Common Documentation Queries

### "What's the JBController address on mainnet?"
Use the /references folder for offline contract addresses, or fetch from docs.

### "How do I implement a pay hook?"
```
WebFetch https://docs.juicebox.money/dev/v5/build/pay-hook/
"Extract implementation steps for pay hooks"
```

### "What events does JBMultiTerminal emit?"
```
WebFetch https://docs.juicebox.money/dev/v5/api/core/jbmultiterminal/
"List all events emitted by JBMultiTerminal"
```

## Official Resources

- **Docs**: https://docs.juicebox.money
- **GitHub**: https://github.com/jbx-protocol
- **V5 Core**: https://github.com/Bananapus/nana-core-v5
- **Buyback Hook**: https://github.com/Bananapus/nana-buyback-hook-v5
- **721 Hook**: https://github.com/Bananapus/nana-721-hook-v5
- **Revnet**: https://github.com/rev-net/revnet-core-v5

## Generation Guidelines

1. **Use WebFetch** to query documentation pages directly
2. **Reference the /references folder** for offline interface/struct definitions
3. **Provide direct links** to relevant documentation
4. **Default to V5** unless user explicitly asks about older versions

## Example Prompts

- "What's the JBController address on Optimism?"
- "Show me the documentation for pay hooks"
- "What events does the terminal emit?"
- "Get the latest V5 contract addresses"

### jb-event-explorer-ui/SKILL.md

---
name: jb-event-explorer-ui
description: Browse and decode Juicebox project events. Filter by type, project, time. Decode Pay, CashOut, DistributePayouts, and all JB events.
---

# Juicebox V5 Event Explorer UI

Browse, filter, and decode all Juicebox protocol events. See payment history, redemptions, distributions, and configuration changes.

## Uses Shared Components

This skill uses components from `/shared/`:

| Component | Purpose |
|-----------|---------|
| `styles.css` | Dark theme, buttons, cards, badges |
| `wallet-utils.js` | Chain config, formatting utilities |
| `chain-config.json` | RPC URLs, contract addresses |
| `abis/*.json` | Event signatures |

## Overview

```
┌─────────────────────────────────────────────────────────┐
│                   Event Explorer                         │
├─────────────────────────────────────────────────────────┤
│  Project: [____] Chain: [▼] Event Type: [▼] [Search]   │
├─────────────────────────────────────────────────────────┤
│  ┌─ Pay ─────────────────────────────── 2 min ago ───┐  │
│  │ 0xabc...def paid 1.5 ETH → Project 42             │  │
│  │ Tokens: 1,500 · Memo: "Supporting the project"    │  │
│  └───────────────────────────────────────────────────┘  │
│  ┌─ CashOut ─────────────────────────── 15 min ago ──┐  │
│  │ 0x123...456 redeemed 500 tokens for 0.4 ETH       │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

---

## Complete Event Explorer Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Juicebox Event Explorer</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    /* Event-specific styles */
    .event-card { background: var(--bg-primary); border: 1px solid var(--border-color); border-radius: var(--radius-md); margin-bottom: 0.75rem; overflow: hidden; }
    .event-header { display: flex; justify-content: space-between; align-items: center; padding: 0.75rem 1rem; cursor: pointer; }
    .event-header:hover { background: var(--bg-hover); }
    .event-type { display: flex; align-items: center; gap: 0.5rem; }
    .event-time { font-size: 0.75rem; color: var(--text-muted); }
    .event-summary { font-size: 0.875rem; padding: 0 1rem 0.75rem; }
    .event-details { padding: 1rem; border-top: 1px solid var(--border-color); display: none; }
    .event-details.open { display: block; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Event Explorer</h1>
    <p class="subtitle">Browse all Juicebox project events</p>

    <!-- Filters -->
    <div class="card">
      <div class="filters">
        <div class="filter-group">
          <label>Project ID</label>
          <input type="number" id="filter-project" placeholder="All projects" style="width: 120px;">
        </div>

        <div class="filter-group">
          <label>Chain</label>
          <select id="filter-chain" style="width: 130px;">
            <option value="1">Ethereum</option>
            <option value="11155111">Sepolia</option>
            <option value="10">Optimism</option>
            <option value="8453">Base</option>
            <option value="42161">Arbitrum</option>
          </select>
        </div>

        <div class="filter-group">
          <label>Event Type</label>
          <select id="filter-type" style="width: 150px;">
            <option value="">All Events</option>
            <option value="Pay">Payments</option>
            <option value="CashOutTokens">Cash Outs</option>
            <option value="SendPayouts">Distributions</option>
            <option value="MintTokens">Token Mints</option>
            <option value="LaunchProject">Project Launches</option>
            <option value="QueueRulesets">Ruleset Changes</option>
          </select>
        </div>

        <div class="filter-group">
          <label>Time Range</label>
          <select id="filter-time" style="width: 130px;">
            <option value="1000">Last 1000 blocks</option>
            <option value="5000">Last 5000 blocks</option>
            <option value="10000">Last 10000 blocks</option>
            <option value="50000">Last 50000 blocks</option>
          </select>
        </div>

        <button onclick="loadEvents()">Search</button>

        <div style="margin-left: auto;">
          <label class="live-indicator" style="cursor: pointer;">
            <input type="checkbox" id="live-toggle" onchange="toggleLive()" style="display: none;">
            <span class="live-dot inactive" id="live-dot"></span>
            Live Updates
          </label>
        </div>
      </div>
    </div>

    <!-- Stats -->
    <div class="card">
      <div class="stats">
        <div class="stat-card">
          <div class="stat-value" id="stat-total">-</div>
          <div class="stat-label">Total Events</div>
        </div>
        <div class="stat-card">
          <div class="stat-value" id="stat-payments">-</div>
          <div class="stat-label">Payments</div>
        </div>
        <div class="stat-card">
          <div class="stat-value" id="stat-volume">-</div>
          <div class="stat-label">Volume (ETH)</div>
        </div>
        <div class="stat-card">
          <div class="stat-value" id="stat-unique">-</div>
          <div class="stat-label">Unique Addresses</div>
        </div>
      </div>
    </div>

    <!-- Events List -->
    <div id="events-container">
      <div class="loading">Select filters and search to load events</div>
    </div>

    <!-- Pagination -->
    <div class="pagination hidden" id="pagination"></div>
  </div>

  <script type="module">
    import { createPublicClient, http, parseAbiItem } from 'https://esm.sh/viem';
    import {
      CHAIN_CONFIGS,
      CHAINS,
      loadChainConfig,
      truncateAddress,
      formatEth,
      formatNumber,
      formatTimeAgo
    } from '/shared/wallet-utils.js';

    // State
    let events = [];
    let currentPage = 1;
    let liveUpdateInterval = null;
    const EVENTS_PER_PAGE = 20;

    // Event signatures (viem parseAbiItem format)
    const EVENT_ABIS = {
      'Pay': parseAbiItem('event Pay(uint256 indexed rulesetId, uint256 indexed rulesetCycleNumber, uint256 indexed projectId, address payer, address beneficiary, uint256 amount, uint256 beneficiaryTokenCount, string memo, bytes metadata, address caller)'),
      'CashOutTokens': parseAbiItem('event CashOutTokens(uint256 indexed rulesetId, uint256 indexed rulesetCycleNumber, uint256 indexed projectId, address holder, address beneficiary, uint256 cashOutCount, uint256 cashOutTaxRate, uint256 reclaimAmount, bytes metadata, address caller)'),
      'SendPayouts': parseAbiItem('event SendPayouts(uint256 indexed rulesetId, uint256 indexed rulesetCycleNumber, uint256 indexed projectId, address beneficiary, uint256 amount, uint256 amountPaidOut, uint256 fee, address caller)'),
      'MintTokens': parseAbiItem('event MintTokens(address indexed beneficiary, uint256 indexed projectId, uint256 tokenCount, uint256 beneficiaryTokenCount, string memo, uint256 reservedPercent, address caller)'),
      'LaunchProject': parseAbiItem('event LaunchProject(uint256 rulesetId, uint256 projectId, string memo, address caller)'),
      'QueueRulesets': parseAbiItem('event QueueRulesets(uint256 rulesetId, uint256 projectId, string memo, address caller)')
    };

    // Make functions available globally
    window.loadEvents = loadEvents;
    window.toggleLive = toggleLive;
    window.toggleEvent = toggleEvent;

    // Load events
    async function loadEvents() {
      const projectId = document.getElementById('filter-project').value;
      const chainId = parseInt(document.getElementById('filter-chain').value);
      const eventType = document.getElementById('filter-type').value;
      const blockRange = parseInt(document.getElementById('filter-time').value);

      const container = document.getElementById('events-container');
      container.innerHTML = '<div class="loading">Loading events...</div>';

      try {
        const config = await loadChainConfig();
        const chainConfig = config.chains[chainId];

        if (!chainConfig) {
          container.innerHTML = '<div class="empty">Chain not configured</div>';
          return;
        }

        // Create viem client
        const client = createPublicClient({
          chain: CHAIN_CONFIGS[chainId],
          transport: http(chainConfig.rpc)
        });

        const currentBlock = await client.getBlockNumber();
        const fromBlock = currentBlock - BigInt(blockRange);

        // Get contract addresses
        const terminalAddress = chainConfig.contracts.JBMultiTerminal;
        const controllerAddress = chainConfig.contracts.JBController;

        if (!terminalAddress) {
          container.innerHTML = '<div class="empty">Contract addresses not configured for this chain</div>';
          return;
        }

        // Fetch logs from both contracts
        const logs = await client.getLogs({
          address: [terminalAddress, controllerAddress].filter(Boolean),
          fromBlock,
          toBlock: 'latest'
        });

        // Parse and filter events
        events = [];
        const uniqueAddresses = new Set();
        let totalVolume = 0n;
        let paymentCount = 0;

        for (const log of logs) {
          try {
            // Try to match event signature
            let parsed = null;
            let eventName = null;

            for (const [name, abi] of Object.entries(EVENT_ABIS)) {
              try {
                const decoded = decodeEventLog({
                  abi: [abi],
                  data: log.data,
                  topics: log.topics
                });
                if (decoded) {
                  parsed = decoded;
                  eventName = name;
                  break;
                }
              } catch (e) {
                // Try next event type
              }
            }

            if (!parsed) continue;

            // Filter by event type
            if (eventType && eventName !== eventType) continue;

            // Filter by project ID
            if (projectId && parsed.args.projectId?.toString() !== projectId) continue;

            // Get block timestamp
            const block = await client.getBlock({ blockNumber: log.blockNumber });

            const event = {
              name: eventName,
              args: parsed.args,
              txHash: log.transactionHash,
              blockNumber: log.blockNumber,
              timestamp: Number(block.timestamp),
              chainId
            };

            events.push(event);

            // Stats
            if (eventName === 'Pay') {
              paymentCount++;
              totalVolume += parsed.args.amount || 0n;
              uniqueAddresses.add(parsed.args.payer);
            }
            if (parsed.args.beneficiary) {
              uniqueAddresses.add(parsed.args.beneficiary);
            }

          } catch (e) {
            // Skip unparseable
          }
        }

        // Sort by timestamp descending
        events.sort((a, b) => b.timestamp - a.timestamp);

        // Update stats
        document.getElementById('stat-total').textContent = events.length;
        document.getElementById('stat-payments').textContent = paymentCount;
        document.getElementById('stat-volume').textContent = formatEth(totalVolume);
        document.getElementById('stat-unique').textContent = uniqueAddresses.size;

        // Render
        currentPage = 1;
        renderEvents();

      } catch (error) {
        console.error(error);
        container.innerHTML = `<div class="empty">Error loading events: ${error.message}</div>`;
      }
    }

    // Import decodeEventLog for parsing
    import { decodeEventLog } from 'https://esm.sh/viem';

    // Render events
    function renderEvents() {
      const container = document.getElementById('events-container');
      const start = (currentPage - 1) * EVENTS_PER_PAGE;
      const pageEvents = events.slice(start, start + EVENTS_PER_PAGE);

      if (pageEvents.length === 0) {
        container.innerHTML = '<div class="empty">No events found</div>';
        document.getElementById('pagination').classList.add('hidden');
        return;
      }

      container.innerHTML = pageEvents.map((event, i) => renderEvent(event, start + i)).join('');

      // Pagination
      const totalPages = Math.ceil(events.length / EVENTS_PER_PAGE);
      if (totalPages > 1) {
        const pagination = document.getElementById('pagination');
        pagination.classList.remove('hidden');
        pagination.innerHTML = '';

        for (let p = 1; p <= Math.min(totalPages, 10); p++) {
          const btn = document.createElement('button');
          btn.className = `page-btn btn-secondary ${p === currentPage ? 'active' : ''}`;
          btn.textContent = p;
          btn.onclick = () => { currentPage = p; renderEvents(); };
          pagination.appendChild(btn);
        }
      } else {
        document.getElementById('pagination').classList.add('hidden');
      }
    }

    // Render single event
    function renderEvent(event, index) {
      const badge = getEventBadge(event.name);
      const summary = getEventSummary(event);
      const details = getEventDetails(event);
      const timeAgo = formatTimeAgo(event.timestamp);
      const explorer = CHAINS[event.chainId]?.explorer || 'https://etherscan.io';

      return `
        <div class="event-card">
          <div class="event-header" onclick="toggleEvent(${index})">
            <div class="event-type">
              <span class="event-badge ${badge.class}">${badge.label}</span>
              <span>${summary.title}</span>
            </div>
            <span class="event-time">${timeAgo}</span>
          </div>
          <div class="event-summary">${summary.description}</div>
          <div class="event-details" id="event-${index}">
            ${details.map(d => `
              <div class="detail-row">
                <span class="detail-label">${d.label}</span>
                <span class="detail-value">${d.value}</span>
              </div>
            `).join('')}
            <div class="detail-row mt-sm" style="padding-top: 0.5rem; border-top: 1px solid var(--border-color);">
              <span class="detail-label">Transaction</span>
              <span class="detail-value">
                <a href="${explorer}/tx/${event.txHash}" target="_blank">
                  ${event.txHash.slice(0, 10)}...${event.txHash.slice(-8)}
                </a>
              </span>
            </div>
          </div>
        </div>
      `;
    }

    // Get event badge
    function getEventBadge(name) {
      const badges = {
        'Pay': { label: 'Pay', class: 'pay' },
        'CashOutTokens': { label: 'Cash Out', class: 'cashout' },
        'SendPayouts': { label: 'Distribute', class: 'distribute' },
        'MintTokens': { label: 'Mint', class: 'mint' },
        'LaunchProject': { label: 'Launch', class: 'config' },
        'QueueRulesets': { label: 'Config', class: 'config' }
      };
      return badges[name] || { label: name, class: 'config' };
    }

    // Get event summary
    function getEventSummary(event) {
      const args = event.args;

      switch (event.name) {
        case 'Pay':
          return {
            title: `Project ${args.projectId}`,
            description: `${truncateAddress(args.payer)} paid ${formatEth(args.amount)} ETH → ${formatNumber(args.beneficiaryTokenCount)} tokens${args.memo ? ` · "${args.memo}"` : ''}`
          };

        case 'CashOutTokens':
          return {
            title: `Project ${args.projectId}`,
            description: `${truncateAddress(args.holder)} redeemed ${formatNumber(args.cashOutCount)} tokens for ${formatEth(args.reclaimAmount)} ETH`
          };

        case 'SendPayouts':
          return {
            title: `Project ${args.projectId}`,
            description: `Distributed ${formatEth(args.amountPaidOut)} ETH to ${truncateAddress(args.beneficiary)}`
          };

        case 'MintTokens':
          return {
            title: `Project ${args.projectId}`,
            description: `Minted ${formatNumber(args.tokenCount)} tokens to ${truncateAddress(args.beneficiary)}`
          };

        case 'LaunchProject':
          return {
            title: `Project ${args.projectId}`,
            description: `New project launched${args.memo ? ` · "${args.memo}"` : ''}`
          };

        case 'QueueRulesets':
          return {
            title: `Project ${args.projectId}`,
            description: `Queued new ruleset #${args.rulesetId}`
          };

        default:
          return {
            title: event.name,
            description: JSON.stringify(args)
          };
      }
    }

    // Get event details
    function getEventDetails(event) {
      const args = event.args;
      const details = [];
      const explorer = CHAINS[event.chainId]?.explorer || 'https://etherscan.io';

      // Add all named arguments
      for (const key of Object.keys(args)) {
        if (isNaN(key)) {
          let value = args[key];

          if (typeof value === 'bigint') {
            if (key.toLowerCase().includes('amount') || key.toLowerCase().includes('count') || key.toLowerCase().includes('supply')) {
              value = formatEth(value) + ' ETH / ' + formatNumber(value) + ' wei';
            } else {
              value = value.toString();
            }
          } else if (typeof value === 'string' && value.startsWith('0x') && value.length === 42) {
            value = `<a href="${explorer}/address/${value}" target="_blank">${truncateAddress(value)}</a>`;
          }

          details.push({ label: key, value: String(value) });
        }
      }

      details.push({ label: 'Block', value: event.blockNumber.toString() });

      return details;
    }

    // Toggle event details
    function toggleEvent(index) {
      const details = document.getElementById(`event-${index}`);
      details.classList.toggle('open');
    }

    // Live updates
    function toggleLive() {
      const checkbox = document.getElementById('live-toggle');
      const dot = document.getElementById('live-dot');

      if (checkbox.checked) {
        dot.classList.remove('inactive');
        liveUpdateInterval = setInterval(loadEvents, 15000);
      } else {
        dot.classList.add('inactive');
        clearInterval(liveUpdateInterval);
      }
    }
  </script>
</body>
</html>
```

---

## Event Types Reference

| Event | Contract | Description |
|-------|----------|-------------|
| `Pay` | Terminal | Payment received |
| `CashOutTokens` | Terminal | Token redemption |
| `SendPayouts` | Terminal | Payout distribution |
| `UseAllowance` | Terminal | Surplus allowance used |
| `AddToBalance` | Terminal | Balance added without minting |
| `MintTokens` | Controller | Direct token mint |
| `BurnTokens` | Controller | Token burn |
| `LaunchProject` | Controller | New project created |
| `QueueRulesets` | Controller | Ruleset queued |
| `SendReservedTokensToSplits` | Controller | Reserved tokens distributed |

---

## Related Skills

- `/jb-explorer-ui` - Contract read/write interface
- `/jb-ruleset-timeline-ui` - Ruleset history
- `/jb-bendystraw` - Indexed event queries

### jb-explorer-ui/SKILL.md

---
name: jb-explorer-ui
description: Etherscan-like contract explorer for Juicebox projects. Read contract state, write transactions, and decode events.
---

# Juicebox V5 Contract Explorer UI

Build Etherscan-like interfaces for reading contract state, executing transactions, and exploring Juicebox project data.

## Compatibility

- **nana-core-v5**: v5.0.0+
- **Last verified**: 2025-01-16

## Uses Shared Components

This skill uses components from `/shared/`:

| Component | Purpose |
|-----------|---------|
| `styles.css` | Dark theme, buttons, cards, forms |
| `wallet-utils.js` | Wallet connection, chain switching |
| `chain-config.json` | RPC URLs, contract addresses |
| `abis/*.json` | JBController, JBMultiTerminal, JBProjects |

## Features

- **Read Tab**: Call any view/pure function, auto-decode results
- **Write Tab**: Submit transactions with wallet signing
- **Events Tab**: Browse and filter contract events
- **Quick Actions**: One-click project overview, ruleset info

## Template Structure

```
┌─────────────────────────────────────────┐
│ Contract Explorer                       │
├─────────────────────────────────────────┤
│ [Contract Address] [Chain ▼] [Load]     │
├─────────────────────────────────────────┤
│ Wallet: [Connect] / 0x1234...5678       │
├─────────────────────────────────────────┤
│ [Read] [Write] [Events]                 │
├─────────────────────────────────────────┤
│ Quick Actions:                          │
│ [Project Overview] [Current Ruleset]    │
│ [Token Supply] [Pending Reserved]       │
├─────────────────────────────────────────┤
│ Function List                           │
│ ┌────────────────────────────────────┐  │
│ │ functionName(param1, param2)       │  │
│ │ [input] [input] [Query]            │  │
│ │ Result: {...}                      │  │
│ └────────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

## Core JavaScript Logic

```javascript
/**
 * Contract Explorer - Core Logic
 * Requires: ethers.js v6, /shared/wallet-utils.js
 */
class ContractExplorer {
  constructor() {
    this.wallet = new JBWallet();
    this.provider = null;
    this.contract = null;
    this.abi = null;
    this.chainId = 1;
  }

  async load(address, chainId) {
    this.chainId = chainId;
    const config = await loadChainConfig();
    this.provider = new ethers.JsonRpcProvider(config.chains[chainId].rpc);

    // Try to match known JB contracts, otherwise fetch from explorer
    this.abi = await this.fetchABI(address, chainId, config);
    this.contract = new ethers.Contract(address, this.abi, this.provider);

    return this.categorize();
  }

  async fetchABI(address, chainId, config) {
    // Check if it's a known JB contract
    const contracts = config.chains[chainId]?.contracts || {};
    for (const [name, addr] of Object.entries(contracts)) {
      if (addr.toLowerCase() === address.toLowerCase()) {
        const res = await fetch(`/shared/abis/${name}.json`);
        if (res.ok) return res.json();
      }
    }

    // Fallback to Etherscan API
    const explorers = {
      1: 'api.etherscan.io', 10: 'api-optimistic.etherscan.io',
      8453: 'api.basescan.org', 42161: 'api.arbiscan.io',
      11155111: 'api-sepolia.etherscan.io'
    };
    const url = `https://${explorers[chainId]}/api?module=contract&action=getabi&address=${address}`;
    const data = await (await fetch(url)).json();
    if (data.status === '1') return JSON.parse(data.result);
    throw new Error('ABI not found');
  }

  categorize() {
    const items = this.abi.filter(x => x.type === 'function');
    return {
      read: items.filter(f => ['view', 'pure'].includes(f.stateMutability)),
      write: items.filter(f => !['view', 'pure'].includes(f.stateMutability)),
      events: this.abi.filter(x => x.type === 'event')
    };
  }

  async call(fnName, args = []) {
    return await this.contract[fnName](...args);
  }

  async send(fnName, args = [], value = '0') {
    if (!this.wallet.signer) await this.wallet.connect(this.chainId);
    const connected = this.contract.connect(this.wallet.signer);
    return await connected[fnName](...args, { value: ethers.parseEther(value) });
  }

  format(result) {
    if (typeof result === 'bigint') return result.toString();
    if (Array.isArray(result)) {
      return result.map(r => this.format(r));
    }
    if (result && typeof result === 'object') {
      const obj = {};
      for (const key of Object.keys(result)) {
        if (isNaN(key)) obj[key] = this.format(result[key]);
      }
      return obj;
    }
    return result;
  }
}

// Quick Actions for JB contracts
const QUICK_ACTIONS = [
  {
    name: 'Project Overview',
    contract: 'JBController',
    fn: 'currentRulesetOf',
    args: (projectId) => [projectId]
  },
  {
    name: 'Token Supply',
    contract: 'JBController',
    fn: 'totalTokenSupplyWithReservedTokensOf',
    args: (projectId) => [projectId]
  },
  {
    name: 'Pending Reserved',
    contract: 'JBController',
    fn: 'pendingReservedTokenBalanceOf',
    args: (projectId) => [projectId]
  }
];
```

## HTML Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Juicebox Contract Explorer</title>
  <script src="https://cdn.jsdelivr.net/npm/ethers@6/dist/ethers.umd.min.js"></script>
  <style>
    /* Load from /shared/styles.css or inline the CSS variables and classes */
    :root {
      --jb-yellow: #ffcc00; --bg-primary: #0d0d0d; --bg-secondary: #1a1a1a;
      --bg-tertiary: #2a2a2a; --text-primary: #fff; --text-muted: #888;
      --border-color: #333; --font-mono: monospace;
    }
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body { font-family: -apple-system, sans-serif; background: var(--bg-primary); color: #e0e0e0; padding: 20px; }
    .container { max-width: 1000px; margin: 0 auto; }
    h1 { color: var(--jb-yellow); margin-bottom: 20px; }
    .card { background: var(--bg-secondary); border-radius: 12px; padding: 20px; margin-bottom: 16px; }
    .row { display: flex; gap: 10px; flex-wrap: wrap; }
    input, select { flex: 1; min-width: 150px; padding: 12px; background: var(--bg-tertiary); border: 1px solid var(--border-color); border-radius: 8px; color: #fff; }
    button { padding: 12px 20px; background: var(--jb-yellow); color: #000; border: none; border-radius: 8px; font-weight: 600; cursor: pointer; }
    button:hover { background: #e6b800; }
    button.secondary { background: var(--bg-tertiary); color: #fff; border: 1px solid var(--border-color); }
    .tabs { display: flex; gap: 8px; margin-bottom: 16px; }
    .tab { padding: 10px 20px; background: transparent; border: 1px solid var(--border-color); border-radius: 8px; color: var(--text-muted); cursor: pointer; }
    .tab.active { background: var(--jb-yellow); color: #000; border-color: var(--jb-yellow); }
    .fn-card { background: var(--bg-tertiary); border-radius: 8px; padding: 16px; margin-bottom: 12px; }
    .fn-name { font-family: var(--font-mono); font-weight: 600; margin-bottom: 12px; }
    .fn-inputs { margin-bottom: 12px; }
    .fn-inputs input { margin-bottom: 8px; }
    .result { background: var(--bg-primary); border-radius: 6px; padding: 12px; margin-top: 12px; font-family: var(--font-mono); font-size: 13px; white-space: pre-wrap; word-break: break-all; }
    .quick-actions { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }
    .quick-btn { padding: 8px 16px; font-size: 13px; }
    .label { font-size: 12px; color: var(--text-muted); margin-bottom: 4px; }
    .loading { text-align: center; padding: 20px; color: var(--text-muted); }
    .badge { display: inline-block; padding: 4px 10px; border-radius: 20px; font-size: 12px; }
    .badge.success { background: rgba(0,255,136,0.2); color: #0f8; }
    .badge.error { background: rgba(255,68,68,0.2); color: #f44; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Contract Explorer</h1>

    <div class="card">
      <div class="row">
        <input type="text" id="address" placeholder="Contract address (0x...)">
        <select id="chain">
          <option value="1">Ethereum</option>
          <option value="10">Optimism</option>
          <option value="8453">Base</option>
          <option value="42161">Arbitrum</option>
          <option value="11155111">Sepolia</option>
        </select>
        <button onclick="loadContract()">Load Contract</button>
      </div>
    </div>

    <div class="card" id="walletSection" style="display:none;">
      <div class="row" style="justify-content: space-between; align-items: center;">
        <span id="walletStatus">Not connected</span>
        <button class="secondary" id="connectBtn" onclick="connectWallet()">Connect Wallet</button>
      </div>
    </div>

    <div id="quickActions" class="quick-actions" style="display:none;"></div>

    <div class="tabs" id="tabs" style="display:none;">
      <button class="tab active" onclick="showTab('read')">Read</button>
      <button class="tab" onclick="showTab('write')">Write</button>
      <button class="tab" onclick="showTab('events')">Events</button>
    </div>

    <div id="content"></div>
  </div>

  <script>
    let explorer = null;
    let functions = { read: [], write: [], events: [] };
    let currentTab = 'read';

    async function loadContract() {
      const address = document.getElementById('address').value;
      const chainId = parseInt(document.getElementById('chain').value);
      if (!address) return alert('Enter a contract address');

      document.getElementById('content').innerHTML = '<div class="loading">Loading contract...</div>';

      try {
        explorer = new ContractExplorer();
        functions = await explorer.load(address, chainId);

        document.getElementById('walletSection').style.display = 'block';
        document.getElementById('tabs').style.display = 'flex';
        renderQuickActions();
        showTab('read');
      } catch (e) {
        document.getElementById('content').innerHTML = `<div class="badge error">${e.message}</div>`;
      }
    }

    function renderQuickActions() {
      const el = document.getElementById('quickActions');
      el.style.display = 'flex';
      el.innerHTML = `
        <span style="color:#888;margin-right:8px;">Quick:</span>
        <input type="number" id="quickProjectId" placeholder="Project ID" style="width:120px;padding:8px;">
        ${QUICK_ACTIONS.map(a => `<button class="secondary quick-btn" onclick="runQuickAction('${a.name}')">${a.name}</button>`).join('')}
      `;
    }

    async function runQuickAction(name) {
      const action = QUICK_ACTIONS.find(a => a.name === name);
      const projectId = document.getElementById('quickProjectId').value;
      if (!projectId) return alert('Enter a project ID');

      const config = await loadChainConfig();
      const addr = config.chains[explorer.chainId].contracts[action.contract];
      const tempExplorer = new ContractExplorer();
      await tempExplorer.load(addr, explorer.chainId);

      try {
        const result = await tempExplorer.call(action.fn, action.args(projectId));
        alert(JSON.stringify(tempExplorer.format(result), null, 2));
      } catch (e) {
        alert('Error: ' + e.message);
      }
    }

    function showTab(tab) {
      currentTab = tab;
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.querySelector(`.tab:nth-child(${tab === 'read' ? 1 : tab === 'write' ? 2 : 3})`).classList.add('active');
      renderFunctions();
    }

    function renderFunctions() {
      const list = currentTab === 'events' ? functions.events : functions[currentTab];
      const content = document.getElementById('content');

      if (currentTab === 'events') {
        content.innerHTML = list.map(e => `
          <div class="fn-card">
            <div class="fn-name">${e.name}</div>
            <div style="color:#888;font-size:13px;">${e.inputs?.map(i => `${i.type} ${i.name}`).join(', ') || 'No parameters'}</div>
          </div>
        `).join('') || '<div class="loading">No events found</div>';
        return;
      }

      content.innerHTML = list.map((fn, idx) => `
        <div class="fn-card" id="fn-${idx}">
          <div class="fn-name">${fn.name}(${fn.inputs?.map(i => i.type).join(', ') || ''})</div>
          ${fn.inputs?.length ? `<div class="fn-inputs">
            ${fn.inputs.map((inp, i) => `
              <div class="label">${inp.name || 'param' + i} (${inp.type})</div>
              <input type="text" data-fn="${idx}" data-param="${i}" placeholder="${inp.type}">
            `).join('')}
          </div>` : ''}
          ${currentTab === 'write' && fn.stateMutability === 'payable' ? `
            <div class="label">ETH Value</div>
            <input type="text" data-fn="${idx}" data-value="true" placeholder="0.0">
          ` : ''}
          <button ${currentTab === 'write' ? '' : 'class="secondary"'} onclick="callFn(${idx})">
            ${currentTab === 'write' ? 'Write' : 'Query'}
          </button>
          <div class="result" id="result-${idx}" style="display:none;"></div>
        </div>
      `).join('') || '<div class="loading">No functions found</div>';
    }

    async function callFn(idx) {
      const fn = functions[currentTab][idx];
      const inputs = [...document.querySelectorAll(`[data-fn="${idx}"][data-param]`)].map(el => el.value);
      const valueEl = document.querySelector(`[data-fn="${idx}"][data-value]`);
      const value = valueEl?.value || '0';
      const resultEl = document.getElementById(`result-${idx}`);

      resultEl.style.display = 'block';
      resultEl.textContent = 'Loading...';

      try {
        if (currentTab === 'write') {
          const tx = await explorer.send(fn.name, inputs, value);
          resultEl.innerHTML = `<span class="badge success">TX: ${tx.hash}</span>`;
          await tx.wait();
          resultEl.innerHTML += `<br><span class="badge success">Confirmed!</span>`;
        } else {
          const result = await explorer.call(fn.name, inputs);
          resultEl.textContent = JSON.stringify(explorer.format(result), null, 2);
        }
      } catch (e) {
        resultEl.innerHTML = `<span class="badge error">${e.message}</span>`;
      }
    }

    async function connectWallet() {
      try {
        await explorer.wallet.connect(explorer.chainId);
        document.getElementById('walletStatus').textContent = `Connected: ${explorer.wallet.address.slice(0,6)}...${explorer.wallet.address.slice(-4)}`;
        document.getElementById('connectBtn').textContent = 'Connected';
      } catch (e) {
        alert(e.message);
      }
    }

    // Inline ContractExplorer and loadChainConfig from above
    class ContractExplorer {
      constructor() { this.wallet = { signer: null, address: null, connect: async (chainId) => {
        if (!window.ethereum) throw new Error('No wallet found');
        const provider = new ethers.BrowserProvider(window.ethereum);
        await provider.send('eth_requestAccounts', []);
        try { await window.ethereum.request({ method: 'wallet_switchEthereumChain', params: [{ chainId: '0x' + chainId.toString(16) }] }); } catch(e) {}
        this.signer = await provider.getSigner();
        this.address = await this.signer.getAddress();
      }}; this.provider = null; this.contract = null; this.abi = null; this.chainId = 1; }
      async load(address, chainId) {
        this.chainId = chainId;
        const config = await loadChainConfig();
        this.provider = new ethers.JsonRpcProvider(config.chains[chainId].rpc);
        this.abi = await this.fetchABI(address, chainId, config);
        this.contract = new ethers.Contract(address, this.abi, this.provider);
        return this.categorize();
      }
      async fetchABI(address, chainId, config) {
        const explorers = { 1: 'api.etherscan.io', 10: 'api-optimistic.etherscan.io', 8453: 'api.basescan.org', 42161: 'api.arbiscan.io', 11155111: 'api-sepolia.etherscan.io' };
        const url = `https://${explorers[chainId]}/api?module=contract&action=getabi&address=${address}`;
        const data = await (await fetch(url)).json();
        if (data.status === '1') return JSON.parse(data.result);
        throw new Error('ABI not found - contract may not be verified');
      }
      categorize() {
        const items = this.abi.filter(x => x.type === 'function');
        return { read: items.filter(f => ['view', 'pure'].includes(f.stateMutability)), write: items.filter(f => !['view', 'pure'].includes(f.stateMutability)), events: this.abi.filter(x => x.type === 'event') };
      }
      async call(fnName, args = []) { return await this.contract[fnName](...args); }
      async send(fnName, args = [], value = '0') {
        if (!this.wallet.signer) await this.wallet.connect(this.chainId);
        const connected = this.contract.connect(this.wallet.signer);
        const opts = value !== '0' ? { value: ethers.parseEther(value) } : {};
        return await connected[fnName](...args, opts);
      }
      format(result) {
        if (typeof result === 'bigint') return result.toString();
        if (Array.isArray(result)) return result.map(r => this.format(r));
        if (result && typeof result === 'object') { const obj = {}; for (const k of Object.keys(result)) if (isNaN(k)) obj[k] = this.format(result[k]); return obj; }
        return result;
      }
    }

    async function loadChainConfig() {
      return { chains: {
        1: { rpc: 'https://eth.llamarpc.com', contracts: { JBController: '0x0Ae7403b3C3B4C5222bBbE664bdD8600C593b23e' }},
        10: { rpc: 'https://optimism.llamarpc.com', contracts: { JBController: '0x0Ae7403b3C3B4C5222bBbE664bdD8600C593b23e' }},
        8453: { rpc: 'https://base.llamarpc.com', contracts: { JBController: '0x0Ae7403b3C3B4C5222bBbE664bdD8600C593b23e' }},
        42161: { rpc: 'https://arbitrum.llamarpc.com', contracts: { JBController: '0x0Ae7403b3C3B4C5222bBbE664bdD8600C593b23e' }},
        11155111: { rpc: 'https://sepolia.drpc.org', contracts: { JBController: '0x0Ae7403b3C3B4C5222bBbE664bdD8600C593b23e' }}
      }};
    }

    const QUICK_ACTIONS = [
      { name: 'Project Overview', contract: 'JBController', fn: 'currentRulesetOf', args: (p) => [p] },
      { name: 'Token Supply', contract: 'JBController', fn: 'totalTokenSupplyWithReservedTokensOf', args: (p) => [p] },
      { name: 'Pending Reserved', contract: 'JBController', fn: 'pendingReservedTokenBalanceOf', args: (p) => [p] }
    ];
  </script>
</body>
</html>
```

## Customization Points

| What | Where |
|------|-------|
| Add quick actions | Extend `QUICK_ACTIONS` array |
| Change styling | Override CSS variables in `:root` |
| Add ABI sources | Modify `fetchABI()` method |
| Custom result formatting | Extend `format()` method |

## Example Prompts

- "Create an explorer for JBController on Optimism"
- "Build a read-only explorer (no write tab)"
- "Add a quick action to check project splits"

## See Also

- `/jb-event-explorer-ui` - Event-focused browsing
- `/jb-hook-deploy-ui` - Deploy custom hooks
- `/jb-ruleset-timeline-ui` - Ruleset history visualization

### jb-fund-access-limits/SKILL.md

---
name: jb-fund-access-limits
description: |
  Query and display Juicebox V5 fund access limits (payout limits, surplus allowances).
  Use when: (1) surplusAllowancesOf or payoutLimitsOf returns empty but values exist,
  (2) need to detect "unlimited" values which can be various max integers not just uint256,
  (3) fund access limits show as zero for USDC-based projects when querying with ETH token,
  (4) REVDeployer stageOf or configurationOf reverts, (5) CONFIGURING project deployment
  and need unlimited payouts - CRITICAL: empty fundAccessLimitGroups means ZERO payouts
  not unlimited, must use uint224.max for unlimited. Covers JBFundAccessLimits querying,
  multi-token support (ETH/USDC), ruleset chain walking, unlimited value detection, and
  proper configuration for project deployment.
---

# Juicebox V5 Fund Access Limits

## Problem

Two distinct issues with fund access limits:

1. **Configuration**: When deploying projects, `fundAccessLimitGroups: []` (empty array) means
   **ZERO payouts allowed**, NOT unlimited. This is a common mistake - to allow unlimited
   payouts, you must explicitly set `payoutLimits` with `uint224.max`.

2. **Querying**: When querying JBFundAccessLimits for payout limits or surplus allowances,
   the queries may return empty results even when values are set in the contract. Additionally,
   detecting "unlimited" values is tricky because the protocol uses various max integers.

## Context / Trigger Conditions

**Configuration (when deploying):**
- User selects "I'll manage it" or "unlimited payouts" but can't withdraw funds
- `fundAccessLimitGroups: []` was generated (WRONG - means zero payouts)
- Project owner needs ability to withdraw funds but config blocks it

**Querying (when reading):**
- `surplusAllowancesOf` or `payoutLimitsOf` returns empty array
- Fund access shows "None" when it should show "Unlimited"
- Project uses USDC instead of ETH as base currency
- REVDeployer's `stageOf` or `configurationOf` functions revert
- Large numbers displayed instead of "Unlimited" label

## Solution

### 0. CRITICAL: Configuring Unlimited Payouts (Deployment)

**Empty `fundAccessLimitGroups: []` = NO payouts allowed (not unlimited!)**

To allow unlimited payouts, you MUST specify a payout limit with `uint224.max`:

```typescript
// uint224.max - the maximum value the JBFundAccessLimits registry accepts
const UINT224_MAX = '26959946667150639794667015087019630673637144422540572481103610249215'

// WRONG - this means ZERO payouts allowed
const wrongConfig = {
  fundAccessLimitGroups: []
}

// CORRECT - unlimited payouts for ETH
const correctConfigETH = {
  fundAccessLimitGroups: [{
    terminal: '0x3f75f7e52ed15c2850b0a6a49c234d5221576dbe', // JBMultiTerminal (ETH)
    token: '0x000000000000000000000000000000000000EEEe',    // Native token
    payoutLimits: [{
      amount: UINT224_MAX,
      currency: 1  // ETH currency
    }],
    surplusAllowances: []
  }]
}

// CORRECT - unlimited payouts for USDC (Ethereum mainnet)
const correctConfigUSDC = {
  fundAccessLimitGroups: [{
    terminal: '0x52869db3d61dde1e391967f2ce5039ad0ecd371c', // JBMultiTerminal5_1
    token: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',    // USDC on Ethereum
    payoutLimits: [{
      amount: UINT224_MAX,
      currency: 909516616  // USDC currency (from accounting context)
    }],
    surplusAllowances: []
  }]
}
```

**When to use payout limits:**
- User wants to withdraw funds that are RESERVED (not available for cash outs)
- Donation/fundraising projects where owner needs guaranteed access
- Payout limits reset each ruleset cycle - good for recurring distributions

**When to use surplus allowance (owner access + cash outs both available):**
- Funds should be accessible to owner BUT ALSO available for cash outs
- Surplus allowance taps into the SAME pool supporters can cash out from
- Until owner actually uses the allowance, supporters can still cash out the full balance
- One-time per ruleset (doesn't reset each cycle)

**Key difference:**
- Payout limits REDUCE cash out value (reserved funds aren't surplus)
- Surplus allowance PRESERVES cash out value until owner uses it
- **Both owner and supporters share access to surplus** - first come, first served

**When to use zero payouts + zero allowance:**
- Revnets (use surplus allowance for loans instead)
- Projects where funds should be locked for supporter redemption only

### 1. Query with Multiple Tokens

Fund access limits are keyed by (projectId, rulesetId, terminal, token). USDC-based
projects won't have results when querying with ETH token:

```typescript
const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe'

// USDC addresses per chain
const USDC_ADDRESSES: Record<number, string> = {
  1: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',    // Ethereum
  10: '0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85',   // Optimism
  8453: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', // Base
  42161: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831', // Arbitrum
}

// Try ETH first, then USDC
let limits = await fetchLimitsForToken(rulesetId, NATIVE_TOKEN)
if (!limits) {
  const usdcToken = USDC_ADDRESSES[chainId]
  if (usdcToken) {
    limits = await fetchLimitsForToken(rulesetId, usdcToken)
  }
}
```

### 2. Walk Back Ruleset Chain

If no limits found for current rulesetId, walk back through `basedOnId`:

```typescript
let currentRsId = BigInt(rulesetId)
while (attempts < maxAttempts) {
  const ruleset = await publicClient.readContract({
    address: JB_CONTRACTS.JBRulesets,
    abi: JB_RULESETS_ABI,
    functionName: 'getRulesetOf',
    args: [BigInt(projectId), currentRsId],
  })

  const basedOnId = BigInt(ruleset.basedOnId)
  if (basedOnId === 0n || basedOnId === currentRsId) break

  const limits = await fetchLimitsForRuleset(basedOnId)
  if (limits) return limits

  currentRsId = basedOnId
}
```

### 3. Detect "Unlimited" with Threshold

The protocol uses various max values (uint256, uint224, uint128, etc.). Use threshold:

```typescript
const isUnlimited = (amount: string | undefined): boolean => {
  if (!amount) return false
  try {
    // Any value > 10^30 is effectively unlimited
    return amount.length > 30 || BigInt(amount) > BigInt('1000000000000000000000000000000')
  } catch {
    return false
  }
}
```

### 4. Handle REVDeployer Version Differences

`stageOf` doesn't exist on all REVDeployer versions. Calculate current stage from timestamps:

```typescript
// Instead of calling stageOf (may not exist)
try {
  const config = await publicClient.readContract({
    address: REV_DEPLOYER,
    abi: REV_DEPLOYER_ABI,
    functionName: 'configurationOf',
    args: [BigInt(projectId)],
  })

  // Calculate current stage from timestamps
  const now = Math.floor(Date.now() / 1000)
  let currentStage = 1
  for (let i = 0; i < stageConfigs.length; i++) {
    if (Number(stageConfigs[i].startsAtOrAfter) <= now) {
      currentStage = i + 1
    }
  }
} catch {
  // configurationOf may revert on older deployments - handle gracefully
}
```

## Verification

- Surplus allowance displays "Unlimited" for Revnets instead of raw large number
- USDC-based projects show correct fund access values
- No console errors for REVDeployer function calls on older projects

## Example

For Artizen (project 6 on Base chain 8453):
- Uses USDC, not ETH - must query with USDC token address
- Surplus allowance returns `26959946667150640000000000000000000000000` which is "unlimited"
- REVDeployer configurationOf may revert - handle gracefully

## Notes

- **CRITICAL**: Empty `fundAccessLimitGroups` = ZERO payouts, not unlimited. This is the
  most common configuration mistake. Always use `uint224.max` for unlimited payouts.
- `uint224.max` = `26959946667150639794667015087019630673637144422540572481103610249215`
- USDC addresses are chain-specific (see table above)
- JBMultiTerminal5_1 address (`0x52869db3d61dde1e391967f2ce5039ad0ecd371c`) is same on all chains
- Currency field in results may be non-standard - don't rely on it for display
- For Revnets: payout limit is always 0, surplus allowance is always unlimited (for loans)
- The terminal address in `fundAccessLimitGroups` must match the terminal that will receive payments

## Contract Functions

```solidity
// JBFundAccessLimits
function payoutLimitsOf(
  uint256 projectId,
  uint256 rulesetId,
  address terminal,
  address token
) external view returns (JBCurrencyAmount[] memory);

function surplusAllowancesOf(
  uint256 projectId,
  uint256 rulesetId,
  address terminal,
  address token
) external view returns (JBCurrencyAmount[] memory);
```

## References

- JBFundAccessLimits contract
- JBMultiTerminal5_1: `0x52869db3d61dde1e391967f2ce5039ad0ecd371c`

### jb-hook-deploy-ui/SKILL.md

---
name: jb-hook-deploy-ui
description: Deploy custom Juicebox hooks from browser. Compile Solidity, deploy contracts, verify on explorers, and attach to projects. Works with Claude-generated hooks.
---

# Juicebox V5 Hook Deployment UI

Deploy custom hooks directly from the browser. Compile Solidity code, deploy to any chain, verify on block explorers, and attach to your Juicebox project.

## Overview

```
1. Paste or load Solidity source code
2. Compile in browser using solc.js
3. Deploy via connected wallet
4. Optionally verify on Etherscan/Basescan/etc.
5. Attach hook to project ruleset
```

## Complete Hook Deploy UI Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Deploy Custom Hook</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    .grid { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
    @media (max-width: 900px) { .grid { grid-template-columns: 1fr; } }
    .step { display: flex; align-items: center; gap: 0.75rem; padding: 0.75rem 0; border-bottom: 1px solid var(--border-color); }
    .step:last-child { border-bottom: none; }
    .step-number { width: 28px; height: 28px; border-radius: 50%; background: var(--bg-tertiary); display: flex; align-items: center; justify-content: center; font-size: 0.875rem; font-weight: 600; flex-shrink: 0; }
    .step-number.active { background: var(--accent); }
    .step-number.complete { background: var(--success); }
    .step-title { font-weight: 500; }
    .step-desc { font-size: 0.75rem; color: var(--text-muted); }
    .constructor-args { margin-top: 1rem; padding-top: 1rem; border-top: 1px solid var(--border-color); }
    .arg-input { margin-bottom: 0.5rem; }
    .arg-input label { font-size: 0.75rem; }
    .chain-select { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 1rem; }
    .chain-chip { padding: 0.5rem 1rem; border: 1px solid var(--border-color); border-radius: 4px; cursor: pointer; font-size: 0.875rem; background: var(--bg-primary); color: var(--text-primary); }
    .chain-chip.selected { background: var(--accent); border-color: var(--accent); }
    .output { background: var(--bg-primary); border: 1px solid var(--border-color); border-radius: 4px; padding: 0.75rem; font-family: monospace; font-size: 0.8rem; overflow-x: auto; white-space: pre-wrap; word-break: break-all; max-height: 200px; overflow-y: auto; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Deploy Custom Hook</h1>
    <p style="color: var(--text-muted); margin-bottom: 1.5rem;">Compile, deploy, and attach hooks to your Juicebox project</p>

    <div class="card" style="margin-bottom: 1rem;">
      <button class="btn" id="connect-btn" onclick="connectWallet()">Connect Wallet</button>
      <div id="wallet-info" class="hidden" style="margin-top: 0.75rem;">
        <span class="badge-success">Connected: <span id="wallet-address"></span> on <span id="wallet-chain"></span></span>
      </div>
    </div>

    <div class="card" style="margin-bottom: 1rem;">
      <div class="step"><div class="step-number" id="step1-num">1</div><div><div class="step-title">Source Code</div><div class="step-desc">Paste or load Solidity code</div></div></div>
      <div class="step"><div class="step-number" id="step2-num">2</div><div><div class="step-title">Compile</div><div class="step-desc">Generate ABI and bytecode</div></div></div>
      <div class="step"><div class="step-number" id="step3-num">3</div><div><div class="step-title">Deploy</div><div class="step-desc">Deploy contract to chain</div></div></div>
      <div class="step"><div class="step-number" id="step4-num">4</div><div><div class="step-title">Attach</div><div class="step-desc">Set as project hook</div></div></div>
    </div>

    <div class="grid">
      <div>
        <div class="card">
          <h2>Source Code</h2>
          <div class="tabs" style="margin-bottom: 1rem;">
            <div class="tab active" onclick="showTab('paste')">Paste</div>
            <div class="tab" onclick="showTab('catalog')">From Catalog</div>
            <div class="tab" onclick="showTab('file')">Upload</div>
          </div>

          <div id="tab-paste">
            <textarea id="source-code" rows="18" style="font-family: monospace; font-size: 0.8rem;" placeholder="// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {IJBPayHook} from '@bananapus/core/src/interfaces/IJBPayHook.sol';
// ... your hook code"></textarea>
          </div>

          <div id="tab-catalog" class="hidden">
            <label>Select Hook Template</label>
            <select id="catalog-select" onchange="loadFromCatalog()">
              <option value="">-- Select a template --</option>
              <optgroup label="Pay Hooks">
                <option value="pay-cap">Payment Cap Hook</option>
                <option value="pay-allowlist">Allowlist Pay Hook</option>
              </optgroup>
              <optgroup label="Cash Out Hooks">
                <option value="cashout-fee">Fee Extraction Hook</option>
              </optgroup>
            </select>
            <div id="catalog-preview" class="output" style="margin-top: 0.5rem; min-height: 100px;"></div>
          </div>

          <div id="tab-file" class="hidden">
            <input type="file" id="file-input" accept=".sol" onchange="loadFromFile()">
          </div>

          <button class="btn" style="margin-top: 1rem;" onclick="compileSource()">Compile</button>
        </div>

        <div class="card">
          <h2>Compiler Output</h2>
          <div id="compile-status"></div>
          <div id="compile-errors" class="output hidden" style="color: var(--error);"></div>

          <div id="compile-success" class="hidden">
            <label>Select Contract</label>
            <select id="contract-select" onchange="selectContract()">
              <option value="">-- Select contract to deploy --</option>
            </select>
            <div id="constructor-args" class="constructor-args hidden">
              <label style="font-weight: 600;">Constructor Arguments</label>
              <div id="args-container"></div>
            </div>
          </div>
        </div>
      </div>

      <div>
        <div class="card">
          <h2>Target Chain</h2>
          <div class="chain-select" id="chain-select">
            <div class="chain-chip selected" data-chain="1" onclick="selectChain(this)">Ethereum</div>
            <div class="chain-chip" data-chain="11155111" onclick="selectChain(this)">Sepolia</div>
            <div class="chain-chip" data-chain="10" onclick="selectChain(this)">Optimism</div>
            <div class="chain-chip" data-chain="8453" onclick="selectChain(this)">Base</div>
            <div class="chain-chip" data-chain="42161" onclick="selectChain(this)">Arbitrum</div>
          </div>
        </div>

        <div class="card">
          <h2>Deploy Contract</h2>
          <div id="deploy-status"></div>
          <button class="btn" id="deploy-btn" onclick="deployContract()" disabled>Deploy Hook</button>

          <div id="deploy-result" class="hidden" style="margin-top: 1rem;">
            <label>Contract Address</label>
            <div class="output" id="deployed-address"></div>
            <div style="display: flex; gap: 0.5rem; margin-top: 0.75rem;">
              <button class="btn-secondary" onclick="copyAddress()">Copy</button>
              <button class="btn-secondary" onclick="viewOnExplorer()">Explorer</button>
            </div>
          </div>
        </div>

        <div class="card">
          <h2>Verify Contract (Optional)</h2>
          <label>Etherscan API Key</label>
          <input type="text" id="etherscan-key" placeholder="Your API key">
          <button class="btn-secondary" id="verify-btn" onclick="verifyContract()" disabled>Verify</button>
          <div id="verify-status" style="margin-top: 0.5rem;"></div>
        </div>

        <div class="card">
          <h2>Attach to Project</h2>
          <label>Project ID</label>
          <input type="number" id="project-id" placeholder="e.g., 1">
          <label>Hook Type</label>
          <select id="hook-type">
            <option value="pay">Pay Hook</option>
            <option value="cashout">Cash Out Hook</option>
            <option value="both">Both</option>
          </select>
          <button class="btn" id="attach-btn" onclick="attachToProject()" disabled>Queue Ruleset with Hook</button>
          <div id="attach-status" style="margin-top: 0.5rem;"></div>
        </div>
      </div>
    </div>
  </div>

  <script type="module">
    import { createWalletClient, custom, encodeDeployData, encodeFunctionData } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress } from '/shared/wallet-utils.js';

    const CHAINS_MAP = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };
    const EXPLORERS = {
      1: { name: 'Etherscan', url: 'https://etherscan.io', api: 'https://api.etherscan.io' },
      11155111: { name: 'Sepolia', url: 'https://sepolia.etherscan.io', api: 'https://api-sepolia.etherscan.io' },
      10: { name: 'Optimism', url: 'https://optimistic.etherscan.io', api: 'https://api-optimistic.etherscan.io' },
      8453: { name: 'Basescan', url: 'https://basescan.org', api: 'https://api.basescan.org' },
      42161: { name: 'Arbiscan', url: 'https://arbiscan.io', api: 'https://api.arbiscan.io' }
    };

    const HOOK_CATALOG = {
      'pay-cap': { name: 'Payment Cap Hook', source: `// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {IJBPayHook} from "@bananapus/core/src/interfaces/IJBPayHook.sol";
import {JBAfterPayRecordedContext} from "@bananapus/core/src/structs/JBAfterPayRecordedContext.sol";
import {IERC165} from "@openzeppelin/contracts/utils/introspection/IERC165.sol";

contract PaymentCapHook is IJBPayHook {
    uint256 public immutable MAX_PAYMENT;
    error PaymentExceedsCap(uint256 amount, uint256 cap);

    constructor(uint256 _maxPayment) { MAX_PAYMENT = _maxPayment; }

    function afterPayRecordedWith(JBAfterPayRecordedContext calldata context) external payable override {
        if (context.amount.value > MAX_PAYMENT) revert PaymentExceedsCap(context.amount.value, MAX_PAYMENT);
    }

    function supportsInterface(bytes4 interfaceId) public view virtual override returns (bool) {
        return interfaceId == type(IJBPayHook).interfaceId || interfaceId == type(IERC165).interfaceId;
    }
}` },
      'pay-allowlist': { name: 'Allowlist Pay Hook', source: `// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {IJBPayHook} from "@bananapus/core/src/interfaces/IJBPayHook.sol";
import {JBAfterPayRecordedContext} from "@bananapus/core/src/structs/JBAfterPayRecordedContext.sol";
import {IERC165} from "@openzeppelin/contracts/utils/introspection/IERC165.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";

contract AllowlistPayHook is IJBPayHook, Ownable {
    mapping(address => bool) public allowed;
    error NotAllowed(address payer);

    constructor(address[] memory _allowed) Ownable(msg.sender) {
        for (uint256 i; i < _allowed.length; i++) allowed[_allowed[i]] = true;
    }

    function setAllowed(address addr, bool status) external onlyOwner { allowed[addr] = status; }

    function afterPayRecordedWith(JBAfterPayRecordedContext calldata context) external payable override {
        if (!allowed[context.payer]) revert NotAllowed(context.payer);
    }

    function supportsInterface(bytes4 interfaceId) public view virtual override returns (bool) {
        return interfaceId == type(IJBPayHook).interfaceId || interfaceId == type(IERC165).interfaceId;
    }
}` },
      'cashout-fee': { name: 'Fee Extraction Hook', source: `// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {IJBCashOutHook} from "@bananapus/core/src/interfaces/IJBCashOutHook.sol";
import {JBAfterCashOutRecordedContext} from "@bananapus/core/src/structs/JBAfterCashOutRecordedContext.sol";
import {IERC165} from "@openzeppelin/contracts/utils/introspection/IERC165.sol";

contract FeeExtractionHook is IJBCashOutHook {
    address payable public immutable FEE_RECIPIENT;
    uint256 public constant FEE_BPS = 500; // 5%

    constructor(address payable _feeRecipient) { FEE_RECIPIENT = _feeRecipient; }

    function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context) external payable override {
        uint256 fee = (context.forwardedAmount.value * FEE_BPS) / 10000;
        if (fee > 0) FEE_RECIPIENT.transfer(fee);
    }

    function supportsInterface(bytes4 interfaceId) public view virtual override returns (bool) {
        return interfaceId == type(IJBCashOutHook).interfaceId || interfaceId == type(IERC165).interfaceId;
    }
}` }
    };

    let walletClient = null;
    let connectedAddress = null;
    let compiledContracts = {};
    let selectedContract = null;
    let deployedAddress = null;
    let selectedChainId = 1;
    let sourceCode = '';

    window.showTab = function(tab) {
      document.querySelectorAll('.tabs .tab').forEach(t => t.classList.remove('active'));
      event.target.classList.add('active');
      document.getElementById('tab-paste').classList.toggle('hidden', tab !== 'paste');
      document.getElementById('tab-catalog').classList.toggle('hidden', tab !== 'catalog');
      document.getElementById('tab-file').classList.toggle('hidden', tab !== 'file');
    };

    window.loadFromCatalog = function() {
      const template = HOOK_CATALOG[document.getElementById('catalog-select').value];
      if (template) {
        document.getElementById('catalog-preview').textContent = template.source;
        document.getElementById('source-code').value = template.source;
        sourceCode = template.source;
      }
    };

    window.loadFromFile = function() {
      const file = document.getElementById('file-input').files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = (e) => {
        document.getElementById('source-code').value = e.target.result;
        sourceCode = e.target.result;
      };
      reader.readAsText(file);
    };

    window.selectChain = function(el) {
      document.querySelectorAll('.chain-chip').forEach(c => c.classList.remove('selected'));
      el.classList.add('selected');
      selectedChainId = parseInt(el.dataset.chain);
    };

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install a web3 wallet'); return; }
      try {
        const [address] = await window.ethereum.request({ method: 'eth_requestAccounts' });
        connectedAddress = address;
        walletClient = createWalletClient({ chain: CHAINS_MAP[selectedChainId], transport: custom(window.ethereum) });

        const chainId = await window.ethereum.request({ method: 'eth_chainId' });
        document.getElementById('wallet-address').textContent = truncateAddress(address);
        document.getElementById('wallet-chain').textContent = CHAINS_MAP[parseInt(chainId, 16)]?.name || `Chain ${parseInt(chainId, 16)}`;
        document.getElementById('wallet-info').classList.remove('hidden');
        document.getElementById('connect-btn').textContent = 'Connected';
        document.getElementById('connect-btn').disabled = true;
        updateStep(1, 'active');
      } catch (e) { console.error(e); alert('Failed to connect'); }
    };

    window.compileSource = async function() {
      sourceCode = document.getElementById('source-code').value;
      if (!sourceCode.trim()) { showStatus('compile-status', 'error', 'Please enter source code'); return; }

      showStatus('compile-status', 'info', 'Compiling... (requires compilation API)');
      document.getElementById('compile-errors').classList.add('hidden');
      document.getElementById('compile-success').classList.add('hidden');

      try {
        const response = await fetch('/api/compile', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ source: sourceCode })
        });

        if (!response.ok) throw new Error('Compilation service unavailable');
        const result = await response.json();

        if (result.errors?.some(e => e.severity === 'error')) {
          const errors = result.errors.filter(e => e.severity === 'error');
          document.getElementById('compile-errors').textContent = errors.map(e => e.formattedMessage).join('\n');
          document.getElementById('compile-errors').classList.remove('hidden');
          showStatus('compile-status', 'error', `Compilation failed with ${errors.length} error(s)`);
          return;
        }

        compiledContracts = {};
        for (const [fileName, file] of Object.entries(result.contracts || {})) {
          for (const [contractName, contract] of Object.entries(file)) {
            compiledContracts[contractName] = { abi: contract.abi, bytecode: contract.evm.bytecode.object };
          }
        }

        if (Object.keys(compiledContracts).length === 0) {
          showStatus('compile-status', 'error', 'No contracts found');
          return;
        }

        const select = document.getElementById('contract-select');
        select.innerHTML = '<option value="">-- Select contract --</option>' +
          Object.keys(compiledContracts).map(n => `<option value="${n}">${n}</option>`).join('');
        document.getElementById('compile-success').classList.remove('hidden');
        showStatus('compile-status', 'success', `Compiled ${Object.keys(compiledContracts).length} contract(s)`);
        updateStep(2, 'complete');
      } catch (error) {
        showStatus('compile-status', 'error', `Error: ${error.message}`);
      }
    };

    window.selectContract = function() {
      const name = document.getElementById('contract-select').value;
      if (!name) { selectedContract = null; document.getElementById('deploy-btn').disabled = true; return; }

      selectedContract = compiledContracts[name];
      const constructor = selectedContract.abi.find(i => i.type === 'constructor');
      const argsContainer = document.getElementById('args-container');
      argsContainer.innerHTML = '';

      if (constructor?.inputs?.length > 0) {
        document.getElementById('constructor-args').classList.remove('hidden');
        constructor.inputs.forEach((input, i) => {
          argsContainer.innerHTML += `<div class="arg-input"><label>${input.name} (${input.type})</label><input type="text" id="arg-${i}" placeholder="${input.type}"></div>`;
        });
      } else {
        document.getElementById('constructor-args').classList.add('hidden');
      }
      document.getElementById('deploy-btn').disabled = false;
    };

    window.deployContract = async function() {
      if (!selectedContract || !connectedAddress) { showStatus('deploy-status', 'error', 'Select contract first'); return; }

      const chainId = await window.ethereum.request({ method: 'eth_chainId' });
      if (parseInt(chainId, 16) !== selectedChainId) {
        showStatus('deploy-status', 'warning', `Please switch to ${CHAINS_MAP[selectedChainId]?.name}`);
        try {
          await window.ethereum.request({ method: 'wallet_switchEthereumChain', params: [{ chainId: '0x' + selectedChainId.toString(16) }] });
          walletClient = createWalletClient({ chain: CHAINS_MAP[selectedChainId], transport: custom(window.ethereum) });
        } catch (e) { return; }
      }

      showStatus('deploy-status', 'info', 'Deploying...');
      document.getElementById('deploy-btn').disabled = true;

      try {
        const constructor = selectedContract.abi.find(i => i.type === 'constructor');
        const args = [];
        if (constructor?.inputs) {
          constructor.inputs.forEach((input, i) => {
            const value = document.getElementById(`arg-${i}`).value;
            args.push(parseArg(value, input.type));
          });
        }

        const hash = await walletClient.deployContract({
          abi: selectedContract.abi,
          bytecode: `0x${selectedContract.bytecode}`,
          args,
          account: connectedAddress
        });

        showStatus('deploy-status', 'info', 'Waiting for confirmation...');

        // Poll for receipt
        const receipt = await pollForReceipt(hash);
        deployedAddress = receipt.contractAddress;

        document.getElementById('deployed-address').textContent = deployedAddress;
        document.getElementById('deploy-result').classList.remove('hidden');
        showStatus('deploy-status', 'success', 'Deployed!');
        updateStep(3, 'complete');
        document.getElementById('verify-btn').disabled = false;
        document.getElementById('attach-btn').disabled = false;
      } catch (error) {
        showStatus('deploy-status', 'error', `Failed: ${error.message}`);
        document.getElementById('deploy-btn').disabled = false;
      }
    };

    async function pollForReceipt(hash, attempts = 30) {
      for (let i = 0; i < attempts; i++) {
        const receipt = await window.ethereum.request({ method: 'eth_getTransactionReceipt', params: [hash] });
        if (receipt) return receipt;
        await new Promise(r => setTimeout(r, 2000));
      }
      throw new Error('Transaction not confirmed');
    }

    function parseArg(value, type) {
      if (type.startsWith('uint') || type.startsWith('int')) return BigInt(value);
      if (type === 'bool') return value.toLowerCase() === 'true';
      if (type.endsWith('[]')) return JSON.parse(value);
      return value;
    }

    window.copyAddress = () => { navigator.clipboard.writeText(deployedAddress); showStatus('deploy-status', 'success', 'Copied!'); };
    window.viewOnExplorer = () => { window.open(`${EXPLORERS[selectedChainId].url}/address/${deployedAddress}`, '_blank'); };

    window.verifyContract = async function() {
      const apiKey = document.getElementById('etherscan-key').value;
      if (!apiKey) { showStatus('verify-status', 'warning', 'API key required'); return; }

      showStatus('verify-status', 'info', 'Submitting verification...');

      try {
        const response = await fetch(`${EXPLORERS[selectedChainId].api}/api`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          body: new URLSearchParams({
            apikey: apiKey, module: 'contract', action: 'verifysourcecode',
            contractaddress: deployedAddress, sourceCode: sourceCode,
            codeformat: 'solidity-single-file',
            contractname: document.getElementById('contract-select').value,
            compilerversion: 'v0.8.23+commit.f704f362', optimizationUsed: '1', runs: '200'
          })
        });
        const result = await response.json();
        showStatus('verify-status', result.status === '1' ? 'success' : 'error',
          result.status === '1' ? 'Verification submitted!' : `Failed: ${result.result}`);
      } catch (error) { showStatus('verify-status', 'error', `Error: ${error.message}`); }
    };

    window.attachToProject = function() {
      const projectId = document.getElementById('project-id').value;
      const hookType = document.getElementById('hook-type').value;
      if (!projectId) { showStatus('attach-status', 'error', 'Enter project ID'); return; }

      showStatus('attach-status', 'info', `To attach hook to project ${projectId}:

Call JBController.queueRulesetsOf() with:
- metadata.useDataHookForPay: ${hookType === 'pay' || hookType === 'both'}
- metadata.useDataHookForCashOut: ${hookType === 'cashout' || hookType === 'both'}
- metadata.dataHook: ${deployedAddress}

Use /jb-interact-ui for full ruleset configuration.`);
      updateStep(4, 'complete');
    };

    function showStatus(id, type, msg) {
      const el = document.getElementById(id);
      el.className = type === 'error' ? 'badge-error' : type === 'success' ? 'badge-success' : type === 'warning' ? 'badge-warning' : '';
      el.style.display = 'block';
      el.style.padding = '0.75rem';
      el.style.marginBottom = '0.75rem';
      el.style.whiteSpace = 'pre-wrap';
      el.textContent = msg;
    }

    function updateStep(step, status) {
      document.getElementById(`step${step}-num`).className = 'step-number ' + status;
    }
  </script>
</body>
</html>
```

## Compilation API Endpoint

For browser compilation, you'll need a server-side endpoint:

```typescript
// pages/api/compile.ts
import solc from 'solc';

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const { source } = req.body;
  const input = {
    language: 'Solidity',
    sources: { 'contract.sol': { content: source } },
    settings: { outputSelection: { '*': { '*': ['abi', 'evm.bytecode'] } }, optimizer: { enabled: true, runs: 200 } }
  };

  const output = JSON.parse(solc.compile(JSON.stringify(input), { import: findImports }));
  res.json(output);
}

function findImports(path) {
  // Resolve from GitHub/npm
  return { error: 'Import not found: ' + path };
}
```

## Import Resolution

```javascript
const IMPORT_MAPPINGS = {
  '@bananapus/core/': 'https://raw.githubusercontent.com/Bananapus/nana-core-v5/main/',
  '@bananapus/721-hook/': 'https://raw.githubusercontent.com/Bananapus/nana-721-hook-v5/main/',
  '@openzeppelin/contracts/': 'https://raw.githubusercontent.com/OpenZeppelin/openzeppelin-contracts/v5.0.0/contracts/'
};
```

## Related Skills

- `/jb-pay-hook` - Generate pay hook Solidity code
- `/jb-cash-out-hook` - Generate cash out hook Solidity code
- `/jb-split-hook` - Generate split hook Solidity code
- `/jb-interact-ui` - Queue rulesets with hooks

### jb-interact-ui/SKILL.md

---
name: jb-interact-ui
description: Generate minimal frontends for interacting with existing Juicebox V5 projects. Pay, cash out, claim tokens, view project state - all in standalone HTML files.
---

# Juicebox V5 Interaction UI Generator

Generate simple frontends for interacting with existing Juicebox projects using viem and shared styles. Pay into treasuries, cash out tokens, view project state - no build tools required.

## Philosophy

> **Let users interact with Juicebox projects without touching a command line.**

These UIs are for:
- Paying into a project treasury
- Cashing out tokens for ETH
- Viewing project configuration and state
- Claiming ERC-20 tokens from credits

## Template: Project Payment UI

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Pay Project</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 480px; margin: 0 auto; }
    .input-suffix { position: relative; }
    .input-suffix input { padding-right: 3rem; }
    .input-suffix span { position: absolute; right: 0.75rem; top: 50%; transform: translateY(-75%); color: var(--text-muted); }
    .receive-preview { background: var(--bg-primary); border-radius: 4px; padding: 0.75rem; margin: 0.75rem 0; text-align: center; }
    .receive-amount { font-size: 1.25rem; font-weight: 600; }
    .receive-label { font-size: 0.75rem; color: var(--text-muted); }
    .subtitle { color: var(--text-muted); margin-bottom: 1.5rem; }
  </style>
</head>
<body>
  <h1>Pay Project #<span id="project-id">1</span></h1>
  <p class="subtitle">Contribute ETH and receive tokens</p>

  <div class="card">
    <button id="connect-btn" class="btn" onclick="connectWallet()">Connect Wallet</button>
    <div id="wallet-status" class="hidden">
      <div class="stat-row"><span class="stat-label">Connected</span><span class="stat-value" id="wallet-address"></span></div>
      <div class="stat-row"><span class="stat-label">Balance</span><span class="stat-value" id="wallet-balance"></span></div>
    </div>
  </div>

  <div class="card" id="project-stats">
    <div class="stat-row"><span class="stat-label">Treasury Balance</span><span class="stat-value" id="treasury-balance">-</span></div>
    <div class="stat-row"><span class="stat-label">Token Supply</span><span class="stat-value" id="token-supply">-</span></div>
    <div class="stat-row"><span class="stat-label">Tokens per ETH</span><span class="stat-value" id="tokens-per-eth">-</span></div>
  </div>

  <div class="card">
    <label>Amount to Pay</label>
    <div class="input-suffix">
      <input type="number" id="pay-amount" placeholder="0.0" step="0.001" min="0" oninput="updateReceivePreview()">
      <span>ETH</span>
    </div>
    <div class="receive-preview">
      <div class="receive-amount" id="receive-amount">0</div>
      <div class="receive-label">tokens you'll receive</div>
    </div>
    <label>Memo (optional)</label>
    <input type="text" id="memo" placeholder="Thanks for building!">
    <button id="pay-btn" class="btn" onclick="pay()" disabled>Pay Project</button>
  </div>

  <div id="tx-status" class="card hidden">
    <span id="tx-state"></span>
    <a id="tx-link" href="#" target="_blank" class="hidden">View transaction</a>
  </div>

  <script type="module">
    import { createPublicClient, createWalletClient, http, custom, formatEther, parseEther, getContract } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress, getTxUrl } from '/shared/wallet-utils.js';

    // Configuration
    const PROJECT_ID = 1n;
    const CHAIN_ID = 1;

    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };
    const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe';

    const TERMINAL_ABI = [
      { name: 'pay', type: 'function', stateMutability: 'payable',
        inputs: [
          { name: 'projectId', type: 'uint256' }, { name: 'token', type: 'address' },
          { name: 'amount', type: 'uint256' }, { name: 'beneficiary', type: 'address' },
          { name: 'minReturnedTokens', type: 'uint256' }, { name: 'memo', type: 'string' },
          { name: 'metadata', type: 'bytes' }
        ],
        outputs: [{ type: 'uint256' }]
      }
    ];

    let publicClient, walletClient, address, tokensPerEth = 0n;

    document.getElementById('project-id').textContent = PROJECT_ID.toString();

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install MetaMask'); return; }

      const chain = CHAINS[CHAIN_ID];
      const rpc = CHAIN_CONFIGS[CHAIN_ID]?.rpc || chain.rpcUrls.default.http[0];

      publicClient = createPublicClient({ chain, transport: http(rpc) });
      walletClient = createWalletClient({ chain, transport: custom(window.ethereum) });

      const [addr] = await walletClient.requestAddresses();
      address = addr;

      const chainId = await walletClient.getChainId();
      if (chainId !== CHAIN_ID) {
        try { await walletClient.switchChain({ id: CHAIN_ID }); }
        catch { alert(`Please switch to the correct network (Chain ID: ${CHAIN_ID})`); return; }
      }

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      const balance = await publicClient.getBalance({ address });
      document.getElementById('wallet-balance').textContent = `${parseFloat(formatEther(balance)).toFixed(4)} ETH`;
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');
      document.getElementById('pay-btn').disabled = false;

      await loadProjectStats();
    };

    async function loadProjectStats() {
      tokensPerEth = parseEther('1000000');
      document.getElementById('treasury-balance').textContent = '10.5 ETH';
      document.getElementById('token-supply').textContent = '10,500,000';
      document.getElementById('tokens-per-eth').textContent = '1,000,000';
    }

    window.updateReceivePreview = function() {
      const amount = document.getElementById('pay-amount').value || '0';
      if (tokensPerEth > 0n) {
        const receive = parseFloat(amount) * parseFloat(formatEther(tokensPerEth));
        document.getElementById('receive-amount').textContent = receive.toLocaleString(undefined, { maximumFractionDigits: 0 });
      }
    };

    window.pay = async function() {
      const amount = document.getElementById('pay-amount').value;
      const memo = document.getElementById('memo').value || '';
      if (!amount || parseFloat(amount) <= 0) { alert('Enter an amount to pay'); return; }

      const terminal = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBMultiTerminal;
      const value = parseEther(amount);

      showTxPending('Please confirm in wallet...');

      try {
        const hash = await walletClient.writeContract({
          address: terminal,
          abi: TERMINAL_ABI,
          functionName: 'pay',
          args: [PROJECT_ID, NATIVE_TOKEN, value, address, 0n, memo, '0x'],
          value,
          account: address
        });

        showTxSent(hash);
        await publicClient.waitForTransactionReceipt({ hash });
        showTxConfirmed();
      } catch (error) {
        showTxError(error);
      }
    };

    function showTxPending(msg) {
      document.getElementById('tx-status').classList.remove('hidden');
      document.getElementById('tx-state').textContent = msg;
      document.getElementById('tx-link').classList.add('hidden');
    }
    function showTxSent(hash) {
      document.getElementById('tx-state').textContent = 'Transaction sent...';
      const link = document.getElementById('tx-link');
      link.href = getTxUrl(CHAIN_ID, hash);
      link.classList.remove('hidden');
    }
    function showTxConfirmed() { document.getElementById('tx-state').textContent = 'Payment successful!'; }
    function showTxError(error) { document.getElementById('tx-state').textContent = error.shortMessage || error.message; }
  </script>
</body>
</html>
```

## Template: Cash Out UI

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Cash Out Tokens</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 480px; margin: 0 auto; }
    .input-suffix { position: relative; }
    .input-suffix input { padding-right: 4rem; }
    .input-suffix span { position: absolute; right: 0.75rem; top: 50%; transform: translateY(-75%); color: var(--text-muted); }
    .receive-preview { background: var(--bg-primary); border-radius: 4px; padding: 0.75rem; margin: 0.75rem 0; text-align: center; }
    .receive-amount { font-size: 1.25rem; font-weight: 600; }
    .receive-label { font-size: 0.75rem; color: var(--text-muted); }
    .subtitle { color: var(--text-muted); margin-bottom: 1.5rem; }
    .warning { border-color: var(--error) !important; }
    .warning p { font-size: 0.875rem; color: var(--text-muted); }
  </style>
</head>
<body>
  <h1>Cash Out</h1>
  <p class="subtitle">Burn tokens to reclaim ETH from treasury</p>

  <div class="card">
    <button id="connect-btn" class="btn" onclick="connectWallet()">Connect Wallet</button>
    <div id="wallet-status" class="hidden">
      <div class="stat-row"><span class="stat-label">Your Token Balance</span><span class="stat-value" id="token-balance">-</span></div>
    </div>
  </div>

  <div class="card">
    <label>Tokens to Cash Out</label>
    <div class="input-suffix">
      <input type="number" id="cash-out-amount" placeholder="0" oninput="updateCashOutPreview()">
      <span>tokens</span>
    </div>
    <button class="btn btn-secondary" onclick="setMax()" style="margin-bottom: 0.75rem;">Max</button>
    <div class="receive-preview">
      <div class="receive-amount" id="reclaim-amount">0</div>
      <div class="receive-label">ETH you'll receive</div>
    </div>
    <button id="cashout-btn" class="btn" onclick="cashOut()" disabled>Cash Out</button>
  </div>

  <div class="card warning">
    <p>Cash outs burn your tokens permanently. You'll receive your proportional share of the treasury surplus.</p>
  </div>

  <div id="tx-status" class="card hidden"></div>

  <script type="module">
    import { createPublicClient, createWalletClient, http, custom, formatEther, parseEther } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress, getTxUrl } from '/shared/wallet-utils.js';

    const PROJECT_ID = 1n;
    const CHAIN_ID = 1;
    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };
    const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe';

    const TERMINAL_ABI = [
      { name: 'cashOutTokensOf', type: 'function', stateMutability: 'nonpayable',
        inputs: [
          { name: 'holder', type: 'address' }, { name: 'projectId', type: 'uint256' },
          { name: 'cashOutCount', type: 'uint256' }, { name: 'tokenToReclaim', type: 'address' },
          { name: 'minTokensReclaimed', type: 'uint256' }, { name: 'beneficiary', type: 'address' },
          { name: 'metadata', type: 'bytes' }
        ],
        outputs: [{ type: 'uint256' }]
      }
    ];

    let publicClient, walletClient, address, tokenBalance = 0n;

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install MetaMask'); return; }

      const chain = CHAINS[CHAIN_ID];
      publicClient = createPublicClient({ chain, transport: http(CHAIN_CONFIGS[CHAIN_ID]?.rpc) });
      walletClient = createWalletClient({ chain, transport: custom(window.ethereum) });

      const [addr] = await walletClient.requestAddresses();
      address = addr;

      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');
      await loadTokenBalance();
    };

    async function loadTokenBalance() {
      tokenBalance = parseEther('1000000');
      document.getElementById('token-balance').textContent = parseInt(formatEther(tokenBalance)).toLocaleString() + ' tokens';
      document.getElementById('cashout-btn').disabled = false;
    }

    window.setMax = function() {
      document.getElementById('cash-out-amount').value = parseInt(formatEther(tokenBalance));
      updateCashOutPreview();
    };

    window.updateCashOutPreview = function() {
      const amount = document.getElementById('cash-out-amount').value || '0';
      const reclaim = parseFloat(amount) * 0.00001;
      document.getElementById('reclaim-amount').textContent = reclaim.toFixed(4) + ' ETH';
    };

    window.cashOut = async function() {
      const amount = document.getElementById('cash-out-amount').value;
      const terminal = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBMultiTerminal;

      document.getElementById('tx-status').classList.remove('hidden');
      document.getElementById('tx-status').textContent = 'Please confirm in wallet...';

      try {
        const hash = await walletClient.writeContract({
          address: terminal,
          abi: TERMINAL_ABI,
          functionName: 'cashOutTokensOf',
          args: [address, PROJECT_ID, parseEther(amount), NATIVE_TOKEN, 0n, address, '0x'],
          account: address
        });

        document.getElementById('tx-status').innerHTML = `Transaction sent... <a href="${getTxUrl(CHAIN_ID, hash)}" target="_blank">View</a>`;
        await publicClient.waitForTransactionReceipt({ hash });
        document.getElementById('tx-status').textContent = 'Cash out successful!';
      } catch (error) {
        document.getElementById('tx-status').textContent = error.shortMessage || error.message;
      }
    };
  </script>
</body>
</html>
```

## Template: NFT Mint UI (721 Hook)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Mint NFT</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 640px; margin: 0 auto; }
    .tiers-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 1rem; margin-bottom: 1rem; }
    .tier-card { cursor: pointer; transition: border-color 0.2s; }
    .tier-card:hover, .tier-card.selected { border-color: var(--jb-yellow); }
    .tier-price { font-size: 1.25rem; font-weight: 600; color: var(--jb-yellow); }
    .tier-remaining { font-size: 0.875rem; color: var(--text-muted); }
  </style>
</head>
<body>
  <h1>Mint NFT</h1>

  <div class="card">
    <button id="connect-btn" class="btn" onclick="connectWallet()">Connect Wallet</button>
    <div id="wallet-status" class="hidden">
      <div class="stat-row"><span class="stat-label">Connected</span><span class="stat-value" id="wallet-address"></span></div>
    </div>
  </div>

  <div id="tiers-container" class="tiers-grid"></div>

  <div class="card hidden" id="selected-tier">
    <h3 id="tier-name"></h3>
    <div class="stat-row"><span class="stat-label">Price</span><span class="stat-value tier-price" id="tier-price"></span></div>
    <div class="stat-row"><span class="stat-label">Remaining</span><span class="stat-value" id="tier-remaining"></span></div>
    <button class="btn" onclick="mint()">Mint for <span id="mint-price"></span> ETH</button>
  </div>

  <div id="tx-status" class="card hidden"></div>

  <script type="module">
    import { createPublicClient, createWalletClient, http, custom, parseEther, encodeAbiParameters } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress, getTxUrl } from '/shared/wallet-utils.js';

    const PROJECT_ID = 1n;
    const CHAIN_ID = 1;
    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };
    const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe';

    const TERMINAL_ABI = [
      { name: 'pay', type: 'function', stateMutability: 'payable',
        inputs: [
          { name: 'projectId', type: 'uint256' }, { name: 'token', type: 'address' },
          { name: 'amount', type: 'uint256' }, { name: 'beneficiary', type: 'address' },
          { name: 'minReturnedTokens', type: 'uint256' }, { name: 'memo', type: 'string' },
          { name: 'metadata', type: 'bytes' }
        ],
        outputs: [{ type: 'uint256' }]
      }
    ];

    const TIERS = [
      { id: 1, name: 'Common', price: '0.01', remaining: 100 },
      { id: 2, name: 'Rare', price: '0.1', remaining: 50 },
      { id: 3, name: 'Legendary', price: '1.0', remaining: 10 }
    ];

    let publicClient, walletClient, address, selectedTier = null;

    function renderTiers() {
      document.getElementById('tiers-container').innerHTML = TIERS.map(tier => `
        <div class="card tier-card" data-id="${tier.id}" onclick="selectTier(${tier.id})">
          <h3>${tier.name}</h3>
          <div class="tier-price">${tier.price} ETH</div>
          <div class="tier-remaining">${tier.remaining} left</div>
        </div>
      `).join('');
    }

    window.selectTier = function(tierId) {
      document.querySelectorAll('.tier-card').forEach(c => c.classList.remove('selected'));
      document.querySelector(`[data-id="${tierId}"]`).classList.add('selected');

      selectedTier = TIERS.find(t => t.id === tierId);
      document.getElementById('tier-name').textContent = selectedTier.name;
      document.getElementById('tier-price').textContent = selectedTier.price + ' ETH';
      document.getElementById('tier-remaining').textContent = selectedTier.remaining;
      document.getElementById('mint-price').textContent = selectedTier.price;
      document.getElementById('selected-tier').classList.remove('hidden');
    };

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install MetaMask'); return; }

      const chain = CHAINS[CHAIN_ID];
      publicClient = createPublicClient({ chain, transport: http(CHAIN_CONFIGS[CHAIN_ID]?.rpc) });
      walletClient = createWalletClient({ chain, transport: custom(window.ethereum) });

      const [addr] = await walletClient.requestAddresses();
      address = addr;

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');
    };

    window.mint = async function() {
      if (!selectedTier || !address) return;

      const metadata = encodeAbiParameters(
        [{ type: 'bytes4' }, { type: 'bool' }, { type: 'uint16[]' }],
        ['0x00000000', true, [selectedTier.id]]
      );

      const terminal = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBMultiTerminal;
      const value = parseEther(selectedTier.price);

      document.getElementById('tx-status').classList.remove('hidden');
      document.getElementById('tx-status').textContent = 'Please confirm in wallet...';

      try {
        const hash = await walletClient.writeContract({
          address: terminal,
          abi: TERMINAL_ABI,
          functionName: 'pay',
          args: [PROJECT_ID, NATIVE_TOKEN, value, address, 0n, '', metadata],
          value,
          account: address
        });

        document.getElementById('tx-status').innerHTML = `Transaction sent... <a href="${getTxUrl(CHAIN_ID, hash)}" target="_blank">View</a>`;
        await publicClient.waitForTransactionReceipt({ hash });
        document.getElementById('tx-status').textContent = 'NFT minted!';
      } catch (error) {
        document.getElementById('tx-status').textContent = error.shortMessage || error.message;
      }
    };

    renderTiers();
  </script>
</body>
</html>
```

## Template: Project Admin UI

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Project Admin</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 640px; margin: 0 auto; }
    .subtitle { color: var(--text-muted); margin-bottom: 1.5rem; }
    h2 { font-size: 1rem; color: var(--text-muted); margin: 1rem 0 0.75rem; }
    .tab-content { display: none; }
    .tab-content.active { display: block; }
    .splits-preview { background: var(--bg-primary); padding: 0.75rem; border-radius: 4px; margin-bottom: 1rem; font-size: 0.875rem; }
  </style>
</head>
<body>
  <h1>Project #<span id="project-id">1</span> Admin</h1>
  <p class="subtitle">Manage treasury operations</p>

  <div class="card">
    <button id="connect-btn" class="btn" onclick="connectWallet()">Connect Wallet</button>
    <div id="wallet-status" class="hidden">
      <div class="stat-row"><span class="stat-label">Connected</span><span class="stat-value" id="wallet-address"></span></div>
      <div class="stat-row"><span class="stat-label">Owner Status</span><span class="stat-value" id="owner-status">Checking...</span></div>
    </div>
  </div>

  <div class="card" id="treasury-card">
    <h2>Treasury Status</h2>
    <div class="stat-row"><span class="stat-label">Balance</span><span class="stat-value" id="treasury-balance">-</span></div>
    <div class="stat-row"><span class="stat-label">Distributable</span><span class="stat-value" id="distributable">-</span></div>
    <div class="stat-row"><span class="stat-label">Payout Limit</span><span class="stat-value" id="payout-limit">-</span></div>
    <div class="stat-row"><span class="stat-label">Current Cycle</span><span class="stat-value" id="current-cycle">-</span></div>
  </div>

  <div class="tabs">
    <div class="tab active" onclick="showTab('payouts')">Send Payouts</div>
    <div class="tab" onclick="showTab('allowance')">Use Allowance</div>
    <div class="tab" onclick="showTab('reserved')">Reserved</div>
  </div>

  <div id="payouts-tab" class="tab-content active">
    <div class="card">
      <h2>Distribute to Splits</h2>
      <p style="color: var(--text-muted); font-size: 0.875rem; margin-bottom: 1rem;">Send funds to configured split recipients.</p>
      <label>Amount to Distribute (ETH)</label>
      <input type="number" id="payout-amount" placeholder="0.0" step="0.01">
      <button class="btn btn-secondary" onclick="setMaxPayout()" style="margin-bottom: 1rem;">Max Available</button>
      <div class="splits-preview">
        <strong>Split Recipients:</strong>
        <div id="splits-list" style="margin-top: 0.5rem; color: var(--text-muted);">Loading...</div>
      </div>
      <button class="btn" onclick="sendPayouts()">Send Payouts</button>
    </div>
  </div>

  <div id="allowance-tab" class="tab-content">
    <div class="card">
      <h2>Use Surplus Allowance</h2>
      <p style="color: var(--text-muted); font-size: 0.875rem; margin-bottom: 1rem;">Withdraw from surplus (discretionary spending).</p>
      <div class="stat-row"><span class="stat-label">Remaining Allowance</span><span class="stat-value" id="surplus-allowance">-</span></div>
      <label>Amount to Withdraw (ETH)</label>
      <input type="number" id="allowance-amount" placeholder="0.0" step="0.01">
      <label>Beneficiary Address</label>
      <input type="text" id="allowance-beneficiary" placeholder="0x... (defaults to connected wallet)">
      <button class="btn" onclick="useAllowance()">Withdraw from Surplus</button>
    </div>
  </div>

  <div id="reserved-tab" class="tab-content">
    <div class="card">
      <h2>Distribute Reserved Tokens</h2>
      <p style="color: var(--text-muted); font-size: 0.875rem; margin-bottom: 1rem;">Mint and distribute accumulated reserved tokens.</p>
      <div class="stat-row"><span class="stat-label">Pending Reserved Tokens</span><span class="stat-value" id="pending-reserved">-</span></div>
      <button class="btn" onclick="sendReservedTokens()">Distribute Reserved Tokens</button>
    </div>
  </div>

  <div id="tx-status" class="card hidden">
    <span id="tx-state"></span>
    <a id="tx-link" href="#" target="_blank" class="hidden">View transaction</a>
  </div>

  <script type="module">
    import { createPublicClient, createWalletClient, http, custom, formatEther, parseEther } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress, getTxUrl } from '/shared/wallet-utils.js';

    const PROJECT_ID = 1n;
    const CHAIN_ID = 1;
    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };
    const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe';

    const TERMINAL_ABI = [
      { name: 'sendPayoutsOf', type: 'function', stateMutability: 'nonpayable',
        inputs: [
          { name: 'projectId', type: 'uint256' }, { name: 'token', type: 'address' },
          { name: 'amount', type: 'uint256' }, { name: 'currency', type: 'uint256' },
          { name: 'minTokensPaidOut', type: 'uint256' }
        ],
        outputs: [{ type: 'uint256' }]
      },
      { name: 'useAllowanceOf', type: 'function', stateMutability: 'nonpayable',
        inputs: [
          { name: 'projectId', type: 'uint256' }, { name: 'token', type: 'address' },
          { name: 'amount', type: 'uint256' }, { name: 'currency', type: 'uint256' },
          { name: 'minTokensPaidOut', type: 'uint256' }, { name: 'beneficiary', type: 'address' },
          { name: 'feeBeneficiary', type: 'address' }, { name: 'memo', type: 'string' }
        ],
        outputs: [{ type: 'uint256' }]
      }
    ];

    const CONTROLLER_ABI = [
      { name: 'sendReservedTokensToSplitsOf', type: 'function', stateMutability: 'nonpayable',
        inputs: [{ name: 'projectId', type: 'uint256' }],
        outputs: [{ type: 'uint256' }]
      }
    ];

    const PROJECTS_ABI = [
      { name: 'ownerOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'tokenId', type: 'uint256' }],
        outputs: [{ type: 'address' }]
      }
    ];

    let publicClient, walletClient, address;

    document.getElementById('project-id').textContent = PROJECT_ID.toString();

    window.showTab = function(tabName) {
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
      event.target.classList.add('active');
      document.getElementById(`${tabName}-tab`).classList.add('active');
    };

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install MetaMask'); return; }

      const chain = CHAINS[CHAIN_ID];
      publicClient = createPublicClient({ chain, transport: http(CHAIN_CONFIGS[CHAIN_ID]?.rpc) });
      walletClient = createWalletClient({ chain, transport: custom(window.ethereum) });

      const [addr] = await walletClient.requestAddresses();
      address = addr;

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');

      const projects = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBProjects;
      const owner = await publicClient.readContract({ address: projects, abi: PROJECTS_ABI, functionName: 'ownerOf', args: [PROJECT_ID] });
      const isOwner = owner.toLowerCase() === address.toLowerCase();
      document.getElementById('owner-status').textContent = isOwner ? 'Owner' : 'Not Owner';

      await loadTreasuryStats();
    };

    async function loadTreasuryStats() {
      document.getElementById('treasury-balance').textContent = '10.5 ETH';
      document.getElementById('distributable').textContent = '8.0 ETH';
      document.getElementById('payout-limit').textContent = '8.0 ETH / cycle';
      document.getElementById('current-cycle').textContent = '3';
      document.getElementById('surplus-allowance').textContent = '2.5 ETH';
      document.getElementById('pending-reserved').textContent = '50,000 tokens';
      document.getElementById('splits-list').innerHTML = '0x1234...5678 (50%), Project #2 (50%)';
    }

    window.setMaxPayout = () => document.getElementById('payout-amount').value = '8.0';

    window.sendPayouts = async function() {
      const amount = document.getElementById('payout-amount').value;
      if (!amount || parseFloat(amount) <= 0) { alert('Enter an amount'); return; }

      const terminal = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBMultiTerminal;
      showTxPending('Please confirm in wallet...');

      try {
        const hash = await walletClient.writeContract({
          address: terminal,
          abi: TERMINAL_ABI,
          functionName: 'sendPayoutsOf',
          args: [PROJECT_ID, NATIVE_TOKEN, parseEther(amount), 0n, 0n],
          account: address
        });
        showTxSent(hash);
        await publicClient.waitForTransactionReceipt({ hash });
        showTxConfirmed();
        await loadTreasuryStats();
      } catch (error) { showTxError(error); }
    };

    window.useAllowance = async function() {
      const amount = document.getElementById('allowance-amount').value;
      const beneficiary = document.getElementById('allowance-beneficiary').value || address;
      if (!amount || parseFloat(amount) <= 0) { alert('Enter an amount'); return; }

      const terminal = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBMultiTerminal;
      showTxPending('Please confirm in wallet...');

      try {
        const hash = await walletClient.writeContract({
          address: terminal,
          abi: TERMINAL_ABI,
          functionName: 'useAllowanceOf',
          args: [PROJECT_ID, NATIVE_TOKEN, parseEther(amount), 0n, 0n, beneficiary, address, 'Surplus allowance withdrawal'],
          account: address
        });
        showTxSent(hash);
        await publicClient.waitForTransactionReceipt({ hash });
        showTxConfirmed();
        await loadTreasuryStats();
      } catch (error) { showTxError(error); }
    };

    window.sendReservedTokens = async function() {
      const controller = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBController;
      showTxPending('Please confirm in wallet...');

      try {
        const hash = await walletClient.writeContract({
          address: controller,
          abi: CONTROLLER_ABI,
          functionName: 'sendReservedTokensToSplitsOf',
          args: [PROJECT_ID],
          account: address
        });
        showTxSent(hash);
        await publicClient.waitForTransactionReceipt({ hash });
        showTxConfirmed();
        await loadTreasuryStats();
      } catch (error) { showTxError(error); }
    };

    function showTxPending(msg) {
      document.getElementById('tx-status').classList.remove('hidden');
      document.getElementById('tx-state').textContent = msg;
      document.getElementById('tx-link').classList.add('hidden');
    }
    function showTxSent(hash) {
      document.getElementById('tx-state').textContent = 'Transaction sent...';
      const link = document.getElementById('tx-link');
      link.href = getTxUrl(CHAIN_ID, hash);
      link.classList.remove('hidden');
    }
    function showTxConfirmed() { document.getElementById('tx-state').textContent = 'Transaction confirmed!'; }
    function showTxError(error) { document.getElementById('tx-state').textContent = error.shortMessage || error.message; }
  </script>
</body>
</html>
```

## Template: Claim Tokens UI

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Claim Tokens</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 480px; margin: 0 auto; }
    .subtitle { color: var(--text-muted); margin-bottom: 1.5rem; }
    h2 { font-size: 1rem; color: var(--text-muted); margin-bottom: 1rem; }
    .info { background: var(--bg-primary); padding: 0.75rem; border-radius: 4px; font-size: 0.8rem; color: var(--text-muted); margin-bottom: 1rem; }
    .warning-card { border-color: var(--accent) !important; }
    .warning-card p { font-size: 0.875rem; }
  </style>
</head>
<body>
  <h1>Claim Tokens</h1>
  <p class="subtitle">Convert credits to ERC-20 tokens</p>

  <div class="card">
    <button id="connect-btn" class="btn" onclick="connectWallet()">Connect Wallet</button>
    <div id="wallet-status" class="hidden">
      <div class="stat-row"><span class="stat-label">Connected</span><span class="stat-value" id="wallet-address"></span></div>
    </div>
  </div>

  <div class="card">
    <h2>Your Balances</h2>
    <div class="stat-row"><span class="stat-label">Credits (unclaimed)</span><span class="stat-value" id="credit-balance">-</span></div>
    <div class="stat-row"><span class="stat-label">ERC-20 Tokens</span><span class="stat-value" id="token-balance">-</span></div>
    <div class="stat-row"><span class="stat-label">Total Balance</span><span class="stat-value" id="total-balance">-</span></div>
  </div>

  <div class="card" id="claim-section">
    <div class="info">Credits are stored in the Juicebox protocol. Claiming converts them to ERC-20 tokens in your wallet.</div>
    <label>Amount to Claim</label>
    <input type="number" id="claim-amount" placeholder="0">
    <button class="btn btn-secondary" onclick="setMaxClaim()">Claim All</button>
    <button id="claim-btn" class="btn" onclick="claimTokens()" disabled>Claim Tokens</button>
  </div>

  <div class="card warning-card hidden" id="no-token-warning">
    <p>This project hasn't deployed an ERC-20 token yet. Credits cannot be claimed until the project owner deploys one.</p>
  </div>

  <div id="tx-status" class="card hidden">
    <span id="tx-state"></span>
    <a id="tx-link" href="#" target="_blank" class="hidden">View transaction</a>
  </div>

  <script type="module">
    import { createPublicClient, createWalletClient, http, custom, formatEther, parseEther, zeroAddress } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress, getTxUrl } from '/shared/wallet-utils.js';

    const PROJECT_ID = 1n;
    const CHAIN_ID = 1;
    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };

    const CONTROLLER_ABI = [
      { name: 'claimTokensFor', type: 'function', stateMutability: 'nonpayable',
        inputs: [
          { name: 'holder', type: 'address' }, { name: 'projectId', type: 'uint256' },
          { name: 'tokenCount', type: 'uint256' }, { name: 'beneficiary', type: 'address' }
        ],
        outputs: []
      }
    ];

    const TOKENS_ABI = [
      { name: 'creditBalanceOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'holder', type: 'address' }, { name: 'projectId', type: 'uint256' }],
        outputs: [{ type: 'uint256' }]
      },
      { name: 'tokenOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'projectId', type: 'uint256' }],
        outputs: [{ type: 'address' }]
      },
      { name: 'totalBalanceOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'holder', type: 'address' }, { name: 'projectId', type: 'uint256' }],
        outputs: [{ type: 'uint256' }]
      }
    ];

    let publicClient, walletClient, address, creditBalance = 0n;

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install MetaMask'); return; }

      const chain = CHAINS[CHAIN_ID];
      publicClient = createPublicClient({ chain, transport: http(CHAIN_CONFIGS[CHAIN_ID]?.rpc) });
      walletClient = createWalletClient({ chain, transport: custom(window.ethereum) });

      const [addr] = await walletClient.requestAddresses();
      address = addr;

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');

      await loadBalances();
    };

    async function loadBalances() {
      const tokens = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBTokens;

      const tokenAddr = await publicClient.readContract({ address: tokens, abi: TOKENS_ABI, functionName: 'tokenOf', args: [PROJECT_ID] });
      const hasToken = tokenAddr !== zeroAddress;

      if (!hasToken) {
        document.getElementById('claim-section').classList.add('hidden');
        document.getElementById('no-token-warning').classList.remove('hidden');
      }

      creditBalance = await publicClient.readContract({ address: tokens, abi: TOKENS_ABI, functionName: 'creditBalanceOf', args: [address, PROJECT_ID] });
      const totalBalance = await publicClient.readContract({ address: tokens, abi: TOKENS_ABI, functionName: 'totalBalanceOf', args: [address, PROJECT_ID] });
      const tokenBalance = totalBalance - creditBalance;

      document.getElementById('credit-balance').textContent = parseInt(formatEther(creditBalance)).toLocaleString();
      document.getElementById('token-balance').textContent = parseInt(formatEther(tokenBalance)).toLocaleString();
      document.getElementById('total-balance').textContent = parseInt(formatEther(totalBalance)).toLocaleString();

      if (hasToken && creditBalance > 0n) document.getElementById('claim-btn').disabled = false;
    }

    window.setMaxClaim = () => document.getElementById('claim-amount').value = parseInt(formatEther(creditBalance));

    window.claimTokens = async function() {
      const amount = document.getElementById('claim-amount').value;
      if (!amount || parseInt(amount) <= 0) { alert('Enter an amount'); return; }

      const controller = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBController;
      showTxPending('Please confirm in wallet...');

      try {
        const hash = await walletClient.writeContract({
          address: controller,
          abi: CONTROLLER_ABI,
          functionName: 'claimTokensFor',
          args: [address, PROJECT_ID, parseEther(amount), address],
          account: address
        });
        showTxSent(hash);
        await publicClient.waitForTransactionReceipt({ hash });
        showTxConfirmed();
        await loadBalances();
      } catch (error) { showTxError(error); }
    };

    function showTxPending(msg) {
      document.getElementById('tx-status').classList.remove('hidden');
      document.getElementById('tx-state').textContent = msg;
      document.getElementById('tx-link').classList.add('hidden');
    }
    function showTxSent(hash) {
      document.getElementById('tx-state').textContent = 'Transaction sent...';
      const link = document.getElementById('tx-link');
      link.href = getTxUrl(CHAIN_ID, hash);
      link.classList.remove('hidden');
    }
    function showTxConfirmed() { document.getElementById('tx-state').textContent = 'Tokens claimed!'; }
    function showTxError(error) { document.getElementById('tx-state').textContent = error.shortMessage || error.message; }
  </script>
</body>
</html>
```

## Template: Project Dashboard UI

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Project Dashboard</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 800px; margin: 0 auto; }
    .subtitle { color: var(--text-muted); margin-bottom: 2rem; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
    .metric-card { text-align: center; }
    .metric-label { font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.5rem; }
    .metric-value { font-size: 1.5rem; font-weight: 600; }
    .metric-sub { font-size: 0.875rem; color: var(--text-muted); margin-top: 0.25rem; }
    h2 { font-size: 1rem; color: var(--text-muted); margin-bottom: 1rem; }
  </style>
</head>
<body>
  <h1 id="project-name">Loading...</h1>
  <p class="subtitle">Project #<span id="project-id">1</span></p>

  <div class="grid">
    <div class="card metric-card">
      <div class="metric-label">Treasury Balance</div>
      <div class="metric-value" id="treasury-balance">-</div>
      <div class="metric-sub">ETH</div>
    </div>
    <div class="card metric-card">
      <div class="metric-label">Token Supply</div>
      <div class="metric-value" id="token-supply">-</div>
      <div class="metric-sub">tokens issued</div>
    </div>
    <div class="card metric-card">
      <div class="metric-label">Token Holders</div>
      <div class="metric-value" id="holder-count">-</div>
      <div class="metric-sub">unique addresses</div>
    </div>
    <div class="card metric-card">
      <div class="metric-label">Current Cycle</div>
      <div class="metric-value" id="current-cycle">-</div>
      <div class="metric-sub" id="cycle-end">-</div>
    </div>
  </div>

  <div class="card">
    <h2>Current Ruleset</h2>
    <div class="stat-row"><span class="stat-label">Duration</span><span class="stat-value" id="duration">-</span></div>
    <div class="stat-row"><span class="stat-label">Issuance (tokens/ETH)</span><span class="stat-value" id="weight">-</span></div>
    <div class="stat-row"><span class="stat-label">Reserved Rate</span><span class="stat-value" id="reserved-rate">-</span></div>
    <div class="stat-row"><span class="stat-label">Cash Out Tax Rate</span><span class="stat-value" id="cash-out-tax">-</span></div>
    <div class="stat-row"><span class="stat-label">Payout Limit</span><span class="stat-value" id="payout-limit">-</span></div>
    <div class="stat-row"><span class="stat-label">Data Hook</span><span class="stat-value" id="data-hook">-</span></div>
  </div>

  <div class="card">
    <h2>Project Owner</h2>
    <div class="stat-row">
      <span class="stat-label">Address</span>
      <span class="stat-value"><a id="owner-link" href="#" target="_blank"><span id="owner-address">-</span></a></span>
    </div>
  </div>

  <script type="module">
    import { createPublicClient, http, formatEther, zeroAddress } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress, getAddressUrl } from '/shared/wallet-utils.js';

    const PROJECT_ID = 1n;
    const CHAIN_ID = 1;
    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };

    const CONTROLLER_ABI = [
      { name: 'currentRulesetOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'projectId', type: 'uint256' }],
        outputs: [
          { name: 'ruleset', type: 'tuple', components: [
            { name: 'cycleNumber', type: 'uint256' }, { name: 'id', type: 'uint256' },
            { name: 'basedOnId', type: 'uint256' }, { name: 'start', type: 'uint256' },
            { name: 'duration', type: 'uint256' }, { name: 'weight', type: 'uint256' },
            { name: 'weightCutPercent', type: 'uint256' }, { name: 'approvalHook', type: 'address' },
            { name: 'metadata', type: 'uint256' }
          ]},
          { name: 'metadata', type: 'tuple', components: [
            { name: 'reservedRate', type: 'uint256' }, { name: 'cashOutTaxRate', type: 'uint256' },
            { name: 'baseCurrency', type: 'uint256' }, { name: 'pausePay', type: 'bool' },
            { name: 'pauseCashOut', type: 'bool' }, { name: 'pauseTransfers', type: 'bool' },
            { name: 'allowOwnerMinting', type: 'bool' }, { name: 'allowTerminalMigration', type: 'bool' },
            { name: 'allowSetTerminals', type: 'bool' }, { name: 'allowSetController', type: 'bool' },
            { name: 'allowAddAccountingContexts', type: 'bool' }, { name: 'allowAddPriceFeed', type: 'bool' },
            { name: 'ownerMustSendPayouts', type: 'bool' }, { name: 'holdFees', type: 'bool' },
            { name: 'useTotalSurplusForCashOuts', type: 'bool' }, { name: 'useDataHookForPay', type: 'bool' },
            { name: 'useDataHookForCashOut', type: 'bool' }, { name: 'dataHook', type: 'address' },
            { name: 'metadata', type: 'uint256' }
          ]}
        ]
      },
      { name: 'totalTokenSupplyWithReservedTokensOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'projectId', type: 'uint256' }],
        outputs: [{ type: 'uint256' }]
      }
    ];

    const PROJECTS_ABI = [
      { name: 'ownerOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'tokenId', type: 'uint256' }],
        outputs: [{ type: 'address' }]
      }
    ];

    document.getElementById('project-id').textContent = PROJECT_ID.toString();

    async function loadProjectData() {
      const chain = CHAINS[CHAIN_ID];
      const rpc = CHAIN_CONFIGS[CHAIN_ID]?.rpc || chain.rpcUrls.default.http[0];
      const publicClient = createPublicClient({ chain, transport: http(rpc) });

      const controller = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBController;
      const projects = CHAIN_CONFIGS[CHAIN_ID]?.contracts?.JBProjects;

      try {
        const [rulesetData, totalSupply, owner] = await Promise.all([
          publicClient.readContract({ address: controller, abi: CONTROLLER_ABI, functionName: 'currentRulesetOf', args: [PROJECT_ID] }),
          publicClient.readContract({ address: controller, abi: CONTROLLER_ABI, functionName: 'totalTokenSupplyWithReservedTokensOf', args: [PROJECT_ID] }),
          publicClient.readContract({ address: projects, abi: PROJECTS_ABI, functionName: 'ownerOf', args: [PROJECT_ID] })
        ]);

        const [ruleset, metadata] = rulesetData;

        document.getElementById('project-name').textContent = `Project #${PROJECT_ID}`;
        document.getElementById('token-supply').textContent = parseInt(formatEther(totalSupply)).toLocaleString();
        document.getElementById('current-cycle').textContent = ruleset.cycleNumber.toString();
        document.getElementById('duration').textContent = ruleset.duration > 0 ? `${Number(ruleset.duration) / 86400} days` : 'Indefinite';
        document.getElementById('weight').textContent = parseInt(formatEther(ruleset.weight)).toLocaleString();
        document.getElementById('reserved-rate').textContent = `${Number(metadata.reservedRate) / 100}%`;
        document.getElementById('cash-out-tax').textContent = `${Number(metadata.cashOutTaxRate) / 100}%`;
        document.getElementById('data-hook').textContent = metadata.dataHook === zeroAddress ? 'None' : truncateAddress(metadata.dataHook);
        document.getElementById('owner-address').textContent = truncateAddress(owner);
        document.getElementById('owner-link').href = getAddressUrl(CHAIN_ID, owner);

        document.getElementById('treasury-balance').textContent = '-';
        document.getElementById('holder-count').textContent = '-';
        document.getElementById('payout-limit').textContent = '-';
      } catch (error) {
        console.error('Error loading project data:', error);
        document.getElementById('project-name').textContent = 'Error loading project';
      }
    }

    loadProjectData();
  </script>
</body>
</html>
```

## Generation Guidelines

1. **Project ID as config** - Make it easy to change which project the UI targets
2. **Network switching** - Detect wrong network and prompt user to switch
3. **Real-time previews** - Show expected token amounts before transaction
4. **Error handling** - Catch wallet rejections and contract reverts gracefully
5. **Loading states** - Disable buttons and show spinners during transactions
6. **Read-only mode** - Support viewing data without wallet connection

## Fetching Project Data

To show real project stats, query the contracts:

```javascript
async function getProjectStats(projectId) {
  const controller = CHAIN_CONFIGS[chainId]?.contracts?.JBController;

  const [ruleset, metadata] = await publicClient.readContract({
    address: controller,
    abi: CONTROLLER_ABI,
    functionName: 'currentRulesetOf',
    args: [projectId]
  });

  return {
    weight: ruleset.weight,
    duration: ruleset.duration,
    reservedRate: metadata.reservedRate,
    cashOutTaxRate: metadata.cashOutTaxRate
  };
}
```

## Fetching Data with Bendystraw

Instead of querying contracts directly, use Bendystraw for faster, indexed data:

```javascript
// Bendystraw client (use server-side proxy to hide API key)
async function bendystrawQuery(query, variables = {}) {
  const response = await fetch('/api/bendystraw', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query, variables })
  });
  return (await response.json()).data;
}

// Get project stats
async function getProjectStats(projectId, chainId) {
  return bendystrawQuery(`
    query($projectId: Int!, $chainId: Int!) {
      project(projectId: $projectId, chainId: $chainId) {
        name handle logoUri owner
        balance volume volumeUsd
        tokenSupply token tokenSymbol
        paymentsCount contributorsCount
        trendingScore trendingVolume
      }
    }
  `, { projectId, chainId });
}
```

Contact [@peripheralist](https://x.com/peripheralist) for an API key.

## Related Skills

- `/jb-deploy-ui` - UIs for deploying new projects
- `/jb-omnichain-ui` - Multi-chain UIs with Relayr & Bendystraw
- `/jb-query` - Direct contract queries (when Bendystraw unavailable)
- `/jb-v5-api` - Contract function signatures

### jb-loan-queries/SKILL.md

---
name: jb-loan-queries
description: |
  Query REVLoans data via Bendystraw GraphQL. Use when: (1) displaying a user's loans
  across all revnets, (2) showing all loans for a specific revnet/project, (3) checking
  borrow permissions, (4) building loan management UIs. Covers LoansByAccount query,
  permission checking, and multi-chain loan aggregation.
---

# Querying REVLoans via Bendystraw

## Problem

Displaying loan data in revnet UIs requires querying Bendystraw's GraphQL API with the correct
queries and understanding how to filter/aggregate loans across chains and projects.

## Context / Trigger Conditions

- Building UI to show a user's outstanding loans
- Displaying all loans for a specific revnet
- Checking if a user has permission to borrow
- Calculating loan headroom (refinanceable amount)
- Multi-chain loan aggregation

## Solution

### GraphQL Queries

#### Get All Loans for a User

```graphql
query LoansByAccount($owner: String!, $version: Int!) {
  loans(where: { owner: $owner, version: $version }) {
    items {
      borrowAmount
      collateral
      prepaidDuration
      projectId
      terminal
      token
      chainId
      createdAt
      id
      project {
        version
      }
    }
  }
}
```

**Variables:**
- `owner`: User's wallet address (lowercase)
- `version`: Protocol version (5 for V5)

#### Get Loans for Specific Project

```graphql
query LoansDetailsByAccount($owner: String!, $projectId: Int!, $version: Int!) {
  loans(where: { owner: $owner, projectId: $projectId, version: $version }) {
    items {
      borrowAmount
      collateral
      prepaidDuration
      createdAt
      projectId
      terminal
      token
      chainId
      id
      project {
        version
      }
    }
  }
}
```

#### Check Borrow Permission

```graphql
query HasPermission(
  $account: String!
  $chainId: Float!
  $projectId: Float!
  $operator: String!
  $version: Float!
) {
  permissionHolder(
    account: $account
    chainId: $chainId
    projectId: $projectId
    operator: $operator
    version: $version
  ) {
    permissions
  }
}
```

**Permission ID 1 = Borrow permission.** Check if `permissions` array includes `1`.

### Loan Entity Fields

```typescript
type Loan = {
  id: BigInt                 // Unique loan ID
  owner: String              // Borrower address
  beneficiary: String        // Recipient of borrowed funds
  borrowAmount: BigInt       // Amount borrowed (in base token wei)
  collateral: BigInt         // Tokens locked as collateral
  prepaidDuration: Int       // Seconds of prepaid fee time
  prepaidFeePercent: Int     // Basis points of prepaid fee
  projectId: Int             // Revnet project ID
  chainId: Int               // Chain where loan exists
  terminal: String           // Terminal address
  token: String              // Base token address (ETH = 0x0...0)
  createdAt: Int             // Unix timestamp
  sourceFeeAmount: BigInt    // Total fees charged
  tokenUri: String | null    // NFT metadata URI (loans are ERC-721)
  version: Int               // Protocol version
}
```

### React Hook Usage (revnet-app pattern)

```typescript
import { useBendystrawQuery } from 'juice-sdk-react'
import { LoansByAccountDocument } from '@/generated/graphql'

const LOAN_POLL_INTERVAL = 3000 // 3 seconds

function useUserLoans(address: string, version: number = 5) {
  const { data, loading, error } = useBendystrawQuery(
    LoansByAccountDocument,
    { owner: address.toLowerCase(), version },
    { pollInterval: LOAN_POLL_INTERVAL }
  )

  return {
    loans: data?.loans.items ?? [],
    loading,
    error
  }
}
```

### Filter Loans by Revnet

When showing loans for a specific revnet (which may span multiple chains):

```typescript
function filterLoansByRevnet(
  loans: Loan[],
  revnetProjectIds: number[]  // projectIds across all chains
): Loan[] {
  return loans.filter(loan =>
    revnetProjectIds.includes(Number(loan.projectId))
  )
}

// Usage: Get projectIds from suckerGroup
const { data: projectData } = useBendystrawQuery(ProjectDocument, { ... })
const revnetProjectIds = projectData.project.suckerGroup?.projects_rel
  .map(p => Number(p.projectId)) ?? [Number(projectData.project.projectId)]

const filteredLoans = filterLoansByRevnet(loans, revnetProjectIds)
```

### Calculate Loan Headroom (Refinanceable Amount)

Use contract call to get borrowable amount for existing collateral:

```typescript
import { useReadContract } from 'wagmi'
import { revLoansAbi } from '@/abi/revLoans'

function useLoanHeadroom(loan: Loan) {
  const { data: borrowableAmount } = useReadContract({
    address: REVLOANS_ADDRESS,
    abi: revLoansAbi,
    functionName: 'borrowableAmountFrom',
    args: [
      BigInt(loan.projectId),
      BigInt(loan.collateral),
      18, // decimals
      1,  // currency (ETH)
    ],
  })

  // Headroom = what you could borrow - what you already borrowed
  const headroom = borrowableAmount
    ? borrowableAmount - BigInt(loan.borrowAmount)
    : 0n

  return headroom
}
```

### Multi-Chain Token Resolution

Loans may use different tokens on different chains. Get token config from suckerGroup:

```graphql
query GetSuckerGroup($id: String!) {
  suckerGroup(id: $id) {
    projects_rel {
      projectId
      chainId
      decimals    # 18 for ETH, 6 for USDC
      currency    # 1 for ETH, 2 for USDC
    }
  }
}
```

```typescript
function getTokenConfigForLoan(loan: Loan, suckerGroup: SuckerGroup) {
  const project = suckerGroup.projects_rel.find(
    p => p.chainId === loan.chainId && p.projectId === loan.projectId
  )
  return {
    decimals: project?.decimals ?? 18,
    currency: project?.currency ?? 1,
  }
}
```

## Verification

Test with known loan data:
1. Query loans for an address known to have loans
2. Verify `borrowAmount` matches on-chain `REVLoans.loanOf()`
3. Check that `prepaidDuration` decreases over time (fee time consumed)

## Example

Complete component for displaying user loans:

```typescript
function UserLoansTable({ address, revnetProjectIds }) {
  const { loans, loading } = useUserLoans(address)

  // Filter to this revnet only
  const revnetLoans = filterLoansByRevnet(loans, revnetProjectIds)

  if (loading) return <Spinner />
  if (revnetLoans.length === 0) return <EmptyState />

  return (
    <Table>
      <thead>
        <tr>
          <th>Chain</th>
          <th>Borrowed</th>
          <th>Collateral</th>
          <th>Fee Time</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {revnetLoans.map(loan => (
          <LoanRow key={loan.id} loan={loan} />
        ))}
      </tbody>
    </Table>
  )
}
```

## Notes

- Loans are ERC-721 NFTs - each loan has a unique `tokenUri`
- `prepaidDuration` is in seconds, decreases as time passes
- After 10 years (`LOAN_LIQUIDATION_DURATION`), loans can be liquidated
- Permission checking uses Bendystraw, but actual borrow calls use on-chain contracts
- Poll interval of 3 seconds keeps UI responsive to loan state changes

## References

- [loansByAccount.graphql](https://github.com/rev-net/revnet-app/blob/main/src/graphql/loansByAccount.graphql)
- [LoansDetailsTable.tsx](https://github.com/rev-net/revnet-app/blob/main/src/app/[slug]/components/Value/LoansDetailsTable.tsx)
- [useHasBorrowPermission.ts](https://github.com/rev-net/revnet-app/blob/main/src/hooks/useHasBorrowPermission.ts)
- REVLoans contract: `/jb-revloans` skill for contract mechanics

### jb-multi-currency/SKILL.md

---
name: jb-multi-currency
description: |
  Handle Juicebox V5 multi-currency projects (ETH vs USDC accounting).
  Use when: (1) building UI that displays currency labels (ETH vs USDC),
  (2) sending transactions that require currency parameter,
  (3) configuring fund access limits or accounting contexts for new rulesets,
  (4) querying project balance/surplus with correct token,
  (5) debugging "wrong currency" issues in payout or allowance transactions,
  (6) need currency code constants (NATIVE_CURRENCY=61166, USDC varies by chain),
  (7) cash out modal shows wrong return currency (ETH instead of USDC),
  (8) need shared chain constants (names, explorers) across multiple modals.
  Currency in JBAccountingContext is uint32(uint160(tokenAddress)), NOT 1 or 2.
  Covers baseCurrency detection, decimal handling, terminal accounting, currency codes,
  dynamic labels, cash out return display, and shared chain constants patterns.
---

# Juicebox V5 Multi-Currency Support

## Problem

Juicebox V5 projects can be denominated in either ETH (baseCurrency=1) or USD (baseCurrency=2).
UI components and transactions must use the correct currency value, token address, and display
labels. Hardcoding "ETH" or currency=1 causes failures for USDC-based projects.

## Context / Trigger Conditions

- UI shows "ETH" when project is USDC-based
- Payout or allowance transaction fails silently
- Fund access limits set with wrong currency
- Currency mismatch between ruleset config and terminal accounting
- Need to display correct currency symbol in forms

## Solution

### 1. Detect Project Currency from Ruleset

```typescript
// baseCurrency is in ruleset metadata
// 1 = ETH, 2 = USD (USDC)
const baseCurrency = ruleset?.metadata?.baseCurrency || 1
const currencyLabel = baseCurrency === 2 ? 'USDC' : 'ETH'
```

### 2. Use Dynamic Currency in Transactions

When calling terminal functions (sendPayoutsOf, useAllowanceOf), use the project's baseCurrency:

```typescript
// WRONG - hardcoded
args: [projectId, token, amount, 1n, minTokensPaidOut, beneficiary]

// CORRECT - dynamic
args: [projectId, token, amount, BigInt(baseCurrency), minTokensPaidOut, beneficiary]
```

### 3. Fund Access Limits Currency

When queuing new rulesets or displaying limits, match the existing project currency.
**Use correct decimals**: Query from `ERC20.decimals()` or use 18 for native tokens.

```typescript
import { parseUnits } from 'viem'

// Get currency from existing config
const currency = existingConfig?.baseCurrency || 1

// Get decimals from the token contract (or 18 for native token)
// For USDC: 6 decimals. For native token (ETH): 18 decimals.
const decimals = await getTokenDecimals(tokenAddress, publicClient)

// Use in fund access limit configuration
const payoutLimits = [{
  amount: parseUnits(limitAmount, decimals).toString(),
  currency, // Match project's base currency (1 or 2)
}]
```

### 4. Two Different "currency" Concepts (CRITICAL)

Juicebox V5 has TWO different concepts called "currency" that are often confused:

| Field | Location | Values | Purpose |
|-------|----------|--------|---------|
| `baseCurrency` | Ruleset metadata | 1 = ETH, 2 = USD | Issuance rate calculation |
| `JBCurrencyAmount.currency` | Fund access limits | 1 = ETH, 2 = USD | Payout/allowance limits |
| `JBAccountingContext.currency` | Terminal config | `uint32(uint160(token))` | Terminal accounting |

**The `currency` value in JBAccountingContext is NOT 1 or 2. It's `uint32(uint160(tokenAddress))`.**

```typescript
// NATIVE_TOKEN (ETH) - same on all chains - from JBConstants.NATIVE_TOKEN
const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe'
const NATIVE_CURRENCY = 61166 // uint32(uint160(NATIVE_TOKEN)) = 0x0000EEEe

// USDC addresses and currency codes per chain
const USDC_CONFIG: Record<number, { address: string; currency: number }> = {
  1: {      // Ethereum
    address: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
    currency: 909516616,
  },
  10: {     // Optimism
    address: '0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85',
    currency: 3530704773,
  },
  8453: {   // Base
    address: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913',
    currency: 3169378579,
  },
  42161: {  // Arbitrum
    address: '0xaf88d065e77c8cC2239327C5EDb3A432268e5831',
    currency: 1156540465,
  },
}
```

**How to calculate currency from any token address:**
```typescript
const calculateCurrency = (tokenAddress: string): number => {
  // Take last 4 bytes of address as uint32
  return Number(BigInt(tokenAddress) & BigInt(0xFFFFFFFF))
}
```

### 5. Decimal Handling

**General rule:** Get decimals from `ERC20.decimals()` for any token. Native tokens (ETH, MATIC, etc.) always use 18 decimals.

Common cases:
- Native token (ETH): 18 decimals
- USDC: 6 decimals
- Most ERC-20s: varies - always query `decimals()`

```typescript
import { erc20Abi } from 'viem'

// For native token
const NATIVE_DECIMALS = 18

// For ERC-20 tokens - query the contract
const getTokenDecimals = async (tokenAddress: string, publicClient: PublicClient) => {
  if (tokenAddress === NATIVE_TOKEN) return NATIVE_DECIMALS
  return await publicClient.readContract({
    address: tokenAddress as `0x${string}`,
    abi: erc20Abi,
    functionName: 'decimals',
  })
}

// Shortcut for known tokens (use with caution)
const KNOWN_DECIMALS: Record<string, number> = {
  [NATIVE_TOKEN]: 18,
  // USDC on all chains uses 6 decimals
}
```

### 6. Terminal Accounting Contexts

When configuring terminals, set accounting context to match. **The currency MUST be derived from the token address.**

```typescript
// ETH-based project
{
  terminal: JB_MULTI_TERMINAL,
  accountingContextsToAccept: [{
    token: NATIVE_TOKEN,        // 0x000000000000000000000000000000000000EEEe
    decimals: 18,
    currency: 61166,            // uint32(uint160(NATIVE_TOKEN)) = 0x0000EEEe
  }]
}

// USDC-based project (example: Ethereum)
{
  terminal: JB_MULTI_TERMINAL,
  accountingContextsToAccept: [{
    token: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48',
    decimals: 6,
    currency: 909516616,        // uint32(uint160(USDC_ADDRESS))
  }]
}
```

**WRONG:** Using currency: 1 for ETH or currency: 2 for USD
**RIGHT:** Using the calculated uint32 value from the token address

## Component Pattern

For React components that handle multiple currencies:

```typescript
interface ChainData {
  chainId: number
  projectId: number
  baseCurrency: number // 1 = ETH, 2 = USD
  // ... other fields
}

function MyComponent({ chainData }: { chainData: ChainData }) {
  const baseCurrency = chainData?.baseCurrency || 1
  const currencyLabel = baseCurrency === 2 ? 'USDC' : 'ETH'

  return (
    <div>
      <span>Amount: {amount} {currencyLabel}</span>
      {/* Use currencyLabel throughout, never hardcode "ETH" */}
    </div>
  )
}
```

### 7. Cash Out Modal Currency Display

When cashing out, users burn project tokens and receive funds **in the project's base currency**.
The modal must show the correct currency for the return amount:

```typescript
interface CashOutModalProps {
  projectId: string
  tokenAmount: string      // Tokens being burned
  tokenSymbol: string      // e.g., "NANA", "REV"
  estimatedReturn: number  // Amount user will receive
  currencySymbol: 'ETH' | 'USDC'  // CRITICAL: matches project's base currency
}

function CashOutModal({
  tokenAmount,
  tokenSymbol,
  estimatedReturn,
  currencySymbol = 'ETH',  // Default to ETH for backwards compatibility
}: CashOutModalProps) {
  // Format decimals based on currency
  const decimals = currencySymbol === 'USDC' ? 2 : 4

  return (
    <div>
      <div>Burning: {tokenAmount} {tokenSymbol}</div>
      <div>You receive: ~{estimatedReturn.toFixed(decimals)} {currencySymbol}</div>
    </div>
  )
}
```

**Key insight**: The component receiving cash out data must pass `currencySymbol` based on the
project's `baseCurrency`, not hardcode "ETH". For USDC-based projects, show "~5.00 USDC" not "~0.002 ETH".

### 8. Shared Chain Constants Pattern

Avoid duplicating chain info across modals. Create a shared constants file:

```typescript
// constants/index.ts
export const CHAINS: Record<number, {
  name: string
  shortName: string
  explorerTx: string
  explorerAddress: string
}> = {
  1: {
    name: 'Ethereum',
    shortName: 'ETH',
    explorerTx: 'https://etherscan.io/tx/',
    explorerAddress: 'https://etherscan.io/address/',
  },
  10: {
    name: 'Optimism',
    shortName: 'OP',
    explorerTx: 'https://optimistic.etherscan.io/tx/',
    explorerAddress: 'https://optimistic.etherscan.io/address/',
  },
  8453: {
    name: 'Base',
    shortName: 'BASE',
    explorerTx: 'https://basescan.org/tx/',
    explorerAddress: 'https://basescan.org/address/',
  },
  42161: {
    name: 'Arbitrum',
    shortName: 'ARB',
    explorerTx: 'https://arbiscan.io/tx/',
    explorerAddress: 'https://arbiscan.io/address/',
  },
}

export const NATIVE_TOKEN = '0x000000000000000000000000000000000000EEEe' as const
```

Then import in modals:
```typescript
import { CHAINS, NATIVE_TOKEN } from '../constants'

const chainInfo = CHAINS[chainId] || CHAINS[1]
const explorerLink = `${chainInfo.explorerTx}${txHash}`
```

## Verification

- USDC-based projects display "USDC" labels (not "ETH")
- Cash out modals show return in correct currency (ETH or USDC)
- Transactions use correct currency parameter
- Fund access limits store correct currency
- Balance queries use correct token address

## Example

For Artizen (project 6 on Base):
- baseCurrency = 2 (USD)
- Display "USDC" in all labels
- Use USDC token address for balance queries: `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`
- Fund access limits use currency: 2

## Common Mistakes

1. **Hardcoded labels**: Using "ETH" string instead of `currencyLabel`
2. **Hardcoded currency**: Using `1n` instead of `BigInt(baseCurrency)`
3. **Wrong decimals**: Using 18 decimals for USDC (should be 6)
4. **Token mismatch**: Querying with NATIVE_TOKEN for USDC project

## Notes

- Default to ETH (baseCurrency=1) if not specified
- JBSwapTerminal accepts any token and swaps to project's base currency
- Cash out returns funds in the project's base currency
- Price feeds convert between currencies when needed

## References

- JBMultiTerminal5_1: `0x52869db3d61dde1e391967f2ce5039ad0ecd371c`
- JBSwapTerminal: `0x0c02e48e55f4451a499e48a53595de55c40f3574`
- JBPrices: `0x6e92e3b5ce1e7a4344c6d27c0c54efd00df92fb6`

### jb-nft-gallery-ui/SKILL.md

---
name: jb-nft-gallery-ui
description: Interactive gallery for browsing and managing NFTs from Juicebox 721 hooks. Displays tier information, owned NFTs, and minting interfaces.
---

# Juicebox V5 NFT Gallery UI

Interactive gallery for browsing and managing NFTs from Juicebox 721 hooks. Displays tier information, owned NFTs, and minting interfaces.

## Overview

This skill generates vanilla JS/HTML interfaces for:
- Browsing all NFT tiers for a project
- Viewing owned NFTs by wallet
- Minting NFTs from available tiers
- Tier metadata and supply tracking
- NFT transfer functionality

## NFT Gallery UI Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Juicebox NFT Gallery</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    /* NFT-specific styles */
    .gallery-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
      gap: 20px;
    }
    .nft-card {
      background: var(--bg-secondary);
      border-radius: 12px;
      overflow: hidden;
      cursor: pointer;
      transition: transform 0.2s, box-shadow 0.2s;
    }
    .nft-card:hover {
      transform: translateY(-5px);
      box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }
    .nft-image {
      width: 100%;
      aspect-ratio: 1;
      background: var(--bg-tertiary);
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
    }
    .nft-image img { width: 100%; height: 100%; object-fit: cover; }
    .nft-image .placeholder { font-size: 48px; color: #444; }
    .tier-badge, .supply-badge, .owned-badge {
      position: absolute;
      padding: 4px 10px;
      border-radius: 20px;
      font-size: 12px;
      font-weight: 600;
    }
    .tier-badge { top: 10px; left: 10px; background: rgba(0,0,0,0.7); color: var(--jb-yellow); }
    .supply-badge { top: 10px; right: 10px; background: rgba(0,0,0,0.7); color: var(--success); }
    .supply-badge.sold-out { color: var(--error); }
    .owned-badge { bottom: 10px; left: 10px; background: var(--success); color: #000; }
    .nft-info { padding: 15px; }
    .nft-name { font-size: 1.1rem; font-weight: 600; color: var(--text-primary); margin-bottom: 5px; }
    .nft-description {
      font-size: 13px; color: var(--text-muted); margin-bottom: 10px;
      line-height: 1.4; display: -webkit-box; -webkit-line-clamp: 2;
      -webkit-box-orient: vertical; overflow: hidden;
    }
    .nft-meta {
      display: flex; justify-content: space-between; align-items: center;
      padding-top: 10px; border-top: 1px solid var(--border-color);
    }
    .nft-price { font-size: 1.1rem; font-weight: 700; color: var(--jb-yellow); }
    .nft-votes { font-size: 12px; color: var(--text-muted); }
    .mint-btn {
      width: 100%; padding: 12px; background: var(--jb-yellow); color: #000;
      border: none; border-radius: 8px; font-weight: 600; cursor: pointer; margin-top: 10px;
    }
    .mint-btn:hover { background: var(--jb-yellow-hover); }
    .mint-btn:disabled { background: var(--bg-tertiary); color: var(--text-muted); cursor: not-allowed; }
    .category-filter { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 20px; }
    .category-chip {
      padding: 6px 14px; background: var(--bg-tertiary); border-radius: 20px;
      font-size: 13px; cursor: pointer; color: var(--text-muted);
    }
    .category-chip.active { background: var(--jb-yellow); color: #000; }
    .modal {
      display: none; position: fixed; top: 0; left: 0; right: 0; bottom: 0;
      background: rgba(0,0,0,0.9); z-index: 1000; padding: 20px; overflow-y: auto;
    }
    .modal.visible { display: flex; justify-content: center; align-items: flex-start; }
    .modal-content { background: var(--bg-secondary); border-radius: 12px; max-width: 600px; width: 100%; margin-top: 40px; }
    .modal-image { width: 100%; aspect-ratio: 1; background: var(--bg-tertiary); }
    .modal-image img { width: 100%; height: 100%; object-fit: contain; }
    .modal-info { padding: 20px; }
    .modal-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 15px; }
    .modal-title { font-size: 1.5rem; font-weight: 700; color: var(--text-primary); }
    .close-btn { background: none; border: none; color: var(--text-muted); font-size: 28px; cursor: pointer; }
    .modal-description { color: var(--text-muted); line-height: 1.6; margin-bottom: 20px; }
    .modal-attributes { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-bottom: 20px; }
    .attribute { background: var(--bg-tertiary); padding: 12px; border-radius: 8px; }
    .attribute-label { font-size: 11px; color: var(--text-muted); text-transform: uppercase; }
    .attribute-value { font-size: 14px; font-weight: 600; color: var(--text-primary); margin-top: 4px; }
    .action-buttons { display: flex; gap: 10px; }
    .action-btn { flex: 1; padding: 14px; border-radius: 8px; font-weight: 600; cursor: pointer; border: none; }
    .action-btn.primary { background: var(--jb-yellow); color: #000; }
    .action-btn.secondary { background: var(--bg-tertiary); color: var(--text-primary); border: 1px solid var(--border-color); }
  </style>
</head>
<body>
  <div class="container">
    <h1>NFT Gallery</h1>

    <div class="card" style="margin-bottom: 20px;">
      <div class="input-row">
        <input type="text" id="hookAddress" placeholder="721 Hook Address (0x...)">
        <select id="chainSelect">
          <option value="1">Ethereum</option>
          <option value="10">Optimism</option>
          <option value="8453">Base</option>
          <option value="42161">Arbitrum</option>
          <option value="11155111">Sepolia</option>
        </select>
        <button class="btn" onclick="loadGallery()">Load Gallery</button>
      </div>
    </div>

    <div class="card" id="walletSection" style="display: none; margin-bottom: 20px;">
      <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
          <span id="walletStatus">Not connected</span>
          <span class="code" id="walletAddress" style="margin-left: 10px;"></span>
        </div>
        <button class="btn-secondary" id="connectBtn" onclick="connectWallet()">Connect Wallet</button>
      </div>
    </div>

    <div class="stats" id="statsBar" style="display: none; margin-bottom: 20px;">
      <div class="stat-card">
        <div class="stat-value" id="totalTiers">-</div>
        <div class="stat-label">Total Tiers</div>
      </div>
      <div class="stat-card">
        <div class="stat-value" id="totalMinted">-</div>
        <div class="stat-label">Total Minted</div>
      </div>
      <div class="stat-card">
        <div class="stat-value" id="totalSupply">-</div>
        <div class="stat-label">Max Supply</div>
      </div>
      <div class="stat-card">
        <div class="stat-value" id="floorPrice">-</div>
        <div class="stat-label">Floor Price</div>
      </div>
    </div>

    <div class="tabs" id="tabsContainer" style="display: none;">
      <div class="tab active" data-tab="tiers" onclick="switchTab('tiers')">All Tiers</div>
      <div class="tab" data-tab="owned" onclick="switchTab('owned')">My NFTs</div>
    </div>

    <div class="category-filter" id="categoryFilter"></div>

    <div class="filter-bar" id="filterBar" style="display: none; margin-bottom: 20px;">
      <button class="tab active" data-filter="all" onclick="filterTiers('all')">All</button>
      <button class="tab" data-filter="available" onclick="filterTiers('available')">Available</button>
      <button class="tab" data-filter="sold-out" onclick="filterTiers('sold-out')">Sold Out</button>
    </div>

    <div id="galleryContainer"></div>
  </div>

  <div class="modal" id="nftModal">
    <div class="modal-content">
      <div class="modal-image" id="modalImage"></div>
      <div class="modal-info">
        <div class="modal-header">
          <div>
            <div class="modal-title" id="modalTitle">-</div>
            <span class="code" id="modalTokenId"></span>
          </div>
          <button class="close-btn" onclick="closeModal()">&times;</button>
        </div>
        <div class="modal-description" id="modalDescription"></div>
        <div class="modal-attributes" id="modalAttributes"></div>
        <div class="action-buttons" id="modalActions"></div>
      </div>
    </div>
  </div>

  <script type="module">
    import { createPublicClient, http, getContract, formatEther, isAddress, createWalletClient, custom } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum, sepolia } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress } from '/shared/wallet-utils.js';

    const CHAINS = { 1: mainnet, 10: optimism, 8453: base, 42161: arbitrum, 11155111: sepolia };

    const HOOK_ABI = [
      { name: 'STORE', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'address' }] },
      { name: 'PROJECT_ID', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'uint256' }] },
      { name: 'name', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'string' }] },
      { name: 'symbol', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'string' }] },
      { name: 'tokenURI', type: 'function', stateMutability: 'view', inputs: [{ name: 'tokenId', type: 'uint256' }], outputs: [{ type: 'string' }] },
      { name: 'balanceOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'owner', type: 'address' }], outputs: [{ type: 'uint256' }] },
      { name: 'tokenOfOwnerByIndex', type: 'function', stateMutability: 'view', inputs: [{ name: 'owner', type: 'address' }, { name: 'index', type: 'uint256' }], outputs: [{ type: 'uint256' }] },
      { name: 'ownerOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'tokenId', type: 'uint256' }], outputs: [{ type: 'address' }] },
      { name: 'totalSupply', type: 'function', stateMutability: 'view', inputs: [], outputs: [{ type: 'uint256' }] },
      { name: 'transferFrom', type: 'function', stateMutability: 'nonpayable', inputs: [{ name: 'from', type: 'address' }, { name: 'to', type: 'address' }, { name: 'tokenId', type: 'uint256' }], outputs: [] }
    ];

    const STORE_ABI = [
      { name: 'tiersOf', type: 'function', stateMutability: 'view',
        inputs: [{ name: 'hook', type: 'address' }, { name: 'categories', type: 'uint256[]' }, { name: 'includeResolvedUri', type: 'bool' }, { name: 'startingId', type: 'uint256' }, { name: 'size', type: 'uint256' }],
        outputs: [{ type: 'tuple[]', components: [
          { name: 'id', type: 'uint256' }, { name: 'price', type: 'uint256' }, { name: 'remainingSupply', type: 'uint256' },
          { name: 'initialSupply', type: 'uint256' }, { name: 'votingUnits', type: 'uint256' }, { name: 'reserveFrequency', type: 'uint256' },
          { name: 'reserveBeneficiary', type: 'address' }, { name: 'encodedIPFSUri', type: 'bytes32' }, { name: 'category', type: 'uint256' },
          { name: 'discountPercent', type: 'uint8' }, { name: 'allowOwnerMint', type: 'bool' }, { name: 'transfersPausable', type: 'bool' },
          { name: 'useVotingUnits', type: 'bool' }, { name: 'cannotBeRemoved', type: 'bool' }, { name: 'resolvedUri', type: 'string' }
        ]}]
      },
      { name: 'tierIdOfToken', type: 'function', stateMutability: 'view', inputs: [{ name: 'tokenId', type: 'uint256' }], outputs: [{ type: 'uint256' }] }
    ];

    let publicClient = null;
    let walletClient = null;
    let hookContract = null;
    let storeContract = null;
    let allTiers = [];
    let ownedNFTs = [];
    let currentTab = 'tiers';
    let currentFilter = 'all';
    let selectedCategory = null;
    let hookAddress = '';
    let chainId = 1;
    let connectedAddress = null;

    window.loadGallery = async function() {
      hookAddress = document.getElementById('hookAddress').value;
      chainId = parseInt(document.getElementById('chainSelect').value);

      if (!hookAddress || !isAddress(hookAddress)) {
        alert('Please enter a valid hook address');
        return;
      }

      const container = document.getElementById('galleryContainer');
      container.innerHTML = '<div class="loading"><div class="spinner"></div>Loading NFT collection...</div>';

      const chain = CHAINS[chainId];
      const rpc = CHAIN_CONFIGS[chainId]?.rpc || chain.rpcUrls.default.http[0];

      publicClient = createPublicClient({ chain, transport: http(rpc) });

      try {
        const storeAddr = await publicClient.readContract({ address: hookAddress, abi: HOOK_ABI, functionName: 'STORE' });

        allTiers = await publicClient.readContract({
          address: storeAddr, abi: STORE_ABI, functionName: 'tiersOf',
          args: [hookAddress, [], true, 0n, 100n]
        });

        let totalMinted = 0, totalMaxSupply = 0, floorPrice = 0n;
        const categories = new Set();

        allTiers.forEach(tier => {
          const minted = Number(tier.initialSupply) - Number(tier.remainingSupply);
          totalMinted += minted;
          totalMaxSupply += Number(tier.initialSupply);
          if (tier.category) categories.add(Number(tier.category));
          if (tier.remainingSupply > 0n && (floorPrice === 0n || tier.price < floorPrice)) {
            floorPrice = tier.price;
          }
        });

        document.getElementById('totalTiers').textContent = allTiers.length;
        document.getElementById('totalMinted').textContent = totalMinted.toLocaleString();
        document.getElementById('totalSupply').textContent = totalMaxSupply.toLocaleString();
        document.getElementById('floorPrice').textContent = floorPrice > 0n ? formatEther(floorPrice) + ' ETH' : 'N/A';

        if (categories.size > 0) {
          let categoryHtml = '<div class="category-chip active" onclick="filterCategory(null)">All</div>';
          [...categories].sort((a, b) => a - b).forEach(cat => {
            categoryHtml += `<div class="category-chip" onclick="filterCategory(${cat})">Category ${cat}</div>`;
          });
          document.getElementById('categoryFilter').innerHTML = categoryHtml;
        }

        document.getElementById('statsBar').style.display = 'grid';
        document.getElementById('tabsContainer').style.display = 'flex';
        document.getElementById('filterBar').style.display = 'flex';
        document.getElementById('walletSection').style.display = 'flex';

        renderTiers();
      } catch (error) {
        console.error(error);
        container.innerHTML = `<div class="empty">Error loading collection: ${error.message}</div>`;
      }
    };

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install a web3 wallet'); return; }

      try {
        const [address] = await window.ethereum.request({ method: 'eth_requestAccounts' });
        connectedAddress = address;

        try {
          await window.ethereum.request({
            method: 'wallet_switchEthereumChain',
            params: [{ chainId: '0x' + chainId.toString(16) }]
          });
        } catch (e) { console.log('Chain switch failed', e); }

        walletClient = createWalletClient({ chain: CHAINS[chainId], transport: custom(window.ethereum) });

        document.getElementById('walletStatus').textContent = 'Connected:';
        document.getElementById('walletAddress').textContent = truncateAddress(address);
        document.getElementById('connectBtn').textContent = 'Disconnect';
        document.getElementById('connectBtn').onclick = disconnectWallet;

        await loadOwnedNFTs(address);
      } catch (error) {
        console.error(error);
        alert('Failed to connect wallet');
      }
    };

    window.disconnectWallet = function() {
      walletClient = null;
      connectedAddress = null;
      ownedNFTs = [];
      document.getElementById('walletStatus').textContent = 'Not connected';
      document.getElementById('walletAddress').textContent = '';
      document.getElementById('connectBtn').textContent = 'Connect Wallet';
      document.getElementById('connectBtn').onclick = connectWallet;
      if (currentTab === 'owned') switchTab('tiers'); else renderTiers();
    };

    async function loadOwnedNFTs(ownerAddress) {
      try {
        const storeAddr = await publicClient.readContract({ address: hookAddress, abi: HOOK_ABI, functionName: 'STORE' });
        const balance = await publicClient.readContract({ address: hookAddress, abi: HOOK_ABI, functionName: 'balanceOf', args: [ownerAddress] });

        ownedNFTs = [];
        for (let i = 0n; i < balance; i++) {
          const tokenId = await publicClient.readContract({ address: hookAddress, abi: HOOK_ABI, functionName: 'tokenOfOwnerByIndex', args: [ownerAddress, i] });
          const tierId = await publicClient.readContract({ address: storeAddr, abi: STORE_ABI, functionName: 'tierIdOfToken', args: [tokenId] });
          const tier = allTiers.find(t => t.id.toString() === tierId.toString());

          let metadata = {};
          try {
            const uri = await publicClient.readContract({ address: hookAddress, abi: HOOK_ABI, functionName: 'tokenURI', args: [tokenId] });
            if (uri) {
              const metadataUrl = uri.startsWith('ipfs://') ? `https://ipfs.io/ipfs/${uri.slice(7)}` : uri;
              const response = await fetch(metadataUrl);
              metadata = await response.json();
            }
          } catch (e) { console.log('Failed to load metadata for token', tokenId.toString()); }

          ownedNFTs.push({ tokenId: tokenId.toString(), tierId: tierId.toString(), tier, metadata });
        }

        if (currentTab === 'owned') renderOwnedNFTs(); else renderTiers();
      } catch (error) { console.error('Failed to load owned NFTs:', error); }
    }

    window.switchTab = function(tab) {
      currentTab = tab;
      document.querySelectorAll('.tabs .tab').forEach(t => t.classList.remove('active'));
      document.querySelector(`.tabs .tab[data-tab="${tab}"]`).classList.add('active');

      if (tab === 'tiers') {
        document.getElementById('filterBar').style.display = 'flex';
        renderTiers();
      } else {
        document.getElementById('filterBar').style.display = 'none';
        renderOwnedNFTs();
      }
    };

    window.filterTiers = function(filter) {
      currentFilter = filter;
      document.querySelectorAll('.filter-bar .tab').forEach(b => b.classList.remove('active'));
      document.querySelector(`.filter-bar .tab[data-filter="${filter}"]`).classList.add('active');
      renderTiers();
    };

    window.filterCategory = function(category) {
      selectedCategory = category;
      document.querySelectorAll('.category-chip').forEach(c => c.classList.remove('active'));
      if (category === null) {
        document.querySelector('.category-chip').classList.add('active');
      } else {
        document.querySelectorAll('.category-chip').forEach(c => {
          if (c.textContent === `Category ${category}`) c.classList.add('active');
        });
      }
      renderTiers();
    };

    function renderTiers() {
      const container = document.getElementById('galleryContainer');
      let filteredTiers = [...allTiers];

      if (selectedCategory !== null) filteredTiers = filteredTiers.filter(t => Number(t.category) === selectedCategory);
      if (currentFilter === 'available') filteredTiers = filteredTiers.filter(t => t.remainingSupply > 0n);
      else if (currentFilter === 'sold-out') filteredTiers = filteredTiers.filter(t => t.remainingSupply === 0n);

      if (filteredTiers.length === 0) {
        container.innerHTML = '<div class="empty">No tiers match the current filter</div>';
        return;
      }

      let html = '<div class="gallery-grid">';
      filteredTiers.forEach(tier => {
        const minted = Number(tier.initialSupply) - Number(tier.remainingSupply);
        const soldOut = tier.remainingSupply === 0n;
        const price = formatEther(tier.price);
        const owned = ownedNFTs.filter(nft => nft.tierId === tier.id.toString());

        html += `
          <div class="nft-card" onclick="openTierModal(${tier.id})">
            <div class="nft-image">
              ${tier.resolvedUri ? `<img src="${resolveUri(tier.resolvedUri)}" alt="Tier ${tier.id}" onerror="this.style.display='none';this.parentElement.innerHTML='<div class=\\'placeholder\\'>NFT</div>'">` : '<div class="placeholder">NFT</div>'}
              <div class="tier-badge">Tier ${tier.id}</div>
              <div class="supply-badge ${soldOut ? 'sold-out' : ''}">${minted}/${tier.initialSupply}</div>
              ${owned.length > 0 ? `<div class="owned-badge">Owned: ${owned.length}</div>` : ''}
            </div>
            <div class="nft-info">
              <div class="nft-name">Tier ${tier.id}</div>
              <div class="nft-description">Category ${tier.category || 0}</div>
              <div class="nft-meta">
                <div class="nft-price">${price} ETH</div>
                ${tier.votingUnits > 0 ? `<div class="nft-votes">${tier.votingUnits} votes</div>` : ''}
              </div>
              <button class="mint-btn" ${soldOut ? 'disabled' : ''} onclick="event.stopPropagation(); mintTier(${tier.id}, '${tier.price}')">
                ${soldOut ? 'Sold Out' : 'Mint'}
              </button>
            </div>
          </div>`;
      });
      container.innerHTML = html + '</div>';
    }

    function renderOwnedNFTs() {
      const container = document.getElementById('galleryContainer');
      if (!connectedAddress) {
        container.innerHTML = '<div class="empty">Connect your wallet to view owned NFTs</div>';
        return;
      }
      if (ownedNFTs.length === 0) {
        container.innerHTML = '<div class="empty">You don\'t own any NFTs from this collection</div>';
        return;
      }

      let html = '<div class="gallery-grid">';
      ownedNFTs.forEach(nft => {
        const tier = nft.tier;
        const name = nft.metadata?.name || `Tier ${nft.tierId} #${nft.tokenId}`;
        const image = nft.metadata?.image;

        html += `
          <div class="nft-card" onclick="openNFTModal('${nft.tokenId}')">
            <div class="nft-image">
              ${image ? `<img src="${resolveUri(image)}" alt="${name}" onerror="this.style.display='none';this.parentElement.innerHTML='<div class=\\'placeholder\\'>NFT</div>'">` : '<div class="placeholder">NFT</div>'}
              <div class="tier-badge">Tier ${nft.tierId}</div>
            </div>
            <div class="nft-info">
              <div class="nft-name">${name}</div>
              <div class="nft-description">Token ID: ${nft.tokenId}</div>
              <div class="nft-meta">
                <div class="nft-price">${tier ? formatEther(tier.price) + ' ETH' : '-'}</div>
                ${tier?.votingUnits > 0 ? `<div class="nft-votes">${tier.votingUnits} votes</div>` : ''}
              </div>
            </div>
          </div>`;
      });
      container.innerHTML = html + '</div>';
    }

    window.openTierModal = async function(tierId) {
      const tier = allTiers.find(t => t.id.toString() === tierId.toString());
      if (!tier) return;

      const minted = Number(tier.initialSupply) - Number(tier.remainingSupply);
      const soldOut = tier.remainingSupply === 0n;
      const price = formatEther(tier.price);

      document.getElementById('modalTitle').textContent = `Tier ${tierId}`;
      document.getElementById('modalTokenId').textContent = `Category ${tier.category || 0}`;
      document.getElementById('modalDescription').textContent = tier.resolvedUri ? 'Tier metadata loaded from IPFS' : 'No metadata available';
      document.getElementById('modalImage').innerHTML = tier.resolvedUri
        ? `<img src="${resolveUri(tier.resolvedUri)}" alt="Tier ${tierId}">`
        : '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:#444;font-size:64px;">NFT</div>';

      document.getElementById('modalAttributes').innerHTML = `
        <div class="attribute"><div class="attribute-label">Price</div><div class="attribute-value">${price} ETH</div></div>
        <div class="attribute"><div class="attribute-label">Supply</div><div class="attribute-value">${minted} / ${tier.initialSupply}</div></div>
        <div class="attribute"><div class="attribute-label">Remaining</div><div class="attribute-value">${tier.remainingSupply.toString()}</div></div>
        <div class="attribute"><div class="attribute-label">Voting Units</div><div class="attribute-value">${tier.votingUnits || 0}</div></div>
        ${tier.reserveFrequency > 0 ? `<div class="attribute"><div class="attribute-label">Reserve Frequency</div><div class="attribute-value">1 in ${tier.reserveFrequency}</div></div>` : ''}`;

      document.getElementById('modalActions').innerHTML = `
        <button class="action-btn primary" ${soldOut ? 'disabled' : ''} onclick="mintTier(${tierId}, '${tier.price}')">
          ${soldOut ? 'Sold Out' : `Mint for ${price} ETH`}
        </button>`;

      document.getElementById('nftModal').classList.add('visible');
    };

    window.openNFTModal = async function(tokenId) {
      const nft = ownedNFTs.find(n => n.tokenId === tokenId);
      if (!nft) return;

      const name = nft.metadata?.name || `Tier ${nft.tierId} #${tokenId}`;
      const description = nft.metadata?.description || 'No description available';
      const image = nft.metadata?.image;

      document.getElementById('modalTitle').textContent = name;
      document.getElementById('modalTokenId').textContent = `Token #${tokenId}`;
      document.getElementById('modalDescription').textContent = description;
      document.getElementById('modalImage').innerHTML = image
        ? `<img src="${resolveUri(image)}" alt="${name}">`
        : '<div style="display:flex;align-items:center;justify-content:center;height:100%;color:#444;font-size:64px;">NFT</div>';

      let attributesHtml = `
        <div class="attribute"><div class="attribute-label">Tier</div><div class="attribute-value">${nft.tierId}</div></div>
        <div class="attribute"><div class="attribute-label">Token ID</div><div class="attribute-value">${tokenId}</div></div>`;

      if (nft.metadata?.attributes) {
        nft.metadata.attributes.forEach(attr => {
          attributesHtml += `<div class="attribute"><div class="attribute-label">${attr.trait_type}</div><div class="attribute-value">${attr.value}</div></div>`;
        });
      }
      document.getElementById('modalAttributes').innerHTML = attributesHtml;

      document.getElementById('modalActions').innerHTML = `
        <button class="action-btn secondary" onclick="transferNFT('${tokenId}')">Transfer</button>
        <button class="action-btn secondary" onclick="cashOutNFT('${tokenId}')">Cash Out</button>`;

      document.getElementById('nftModal').classList.add('visible');
    };

    window.closeModal = function() {
      document.getElementById('nftModal').classList.remove('visible');
    };

    window.mintTier = async function(tierId, price) {
      if (!connectedAddress) { alert('Please connect your wallet first'); return; }
      try {
        const projectId = await publicClient.readContract({ address: hookAddress, abi: HOOK_ABI, functionName: 'PROJECT_ID' });
        alert(`To mint from Tier ${tierId}:\n\n1. Go to the Juicebox app\n2. Pay ${formatEther(BigInt(price))} ETH to Project ${projectId}\n3. The NFT will be minted to your wallet`);
      } catch (error) { console.error(error); alert('Minting failed: ' + error.message); }
    };

    window.transferNFT = async function(tokenId) {
      if (!connectedAddress) { alert('Please connect your wallet first'); return; }
      const recipient = prompt('Enter recipient address:');
      if (!recipient || !isAddress(recipient)) { alert('Invalid address'); return; }

      try {
        const hash = await walletClient.writeContract({
          address: hookAddress, abi: HOOK_ABI, functionName: 'transferFrom',
          args: [connectedAddress, recipient, BigInt(tokenId)], account: connectedAddress
        });
        alert('Transaction submitted: ' + hash);
        await publicClient.waitForTransactionReceipt({ hash });
        alert('Transfer successful!');
        await loadOwnedNFTs(connectedAddress);
        closeModal();
      } catch (error) { console.error(error); alert('Transfer failed: ' + error.message); }
    };

    window.cashOutNFT = function(tokenId) {
      alert(`To cash out NFT #${tokenId}:\n\n1. Go to the Juicebox app\n2. Use the cash out function with this token ID\n3. The NFT will be burned and you'll receive your share of the treasury`);
    };

    function resolveUri(uri) {
      if (!uri) return '';
      if (uri.startsWith('ipfs://')) return `https://ipfs.io/ipfs/${uri.slice(7)}`;
      if (uri.startsWith('data:')) return uri;
      return uri;
    }

    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });
    document.getElementById('nftModal').addEventListener('click', (e) => { if (e.target.id === 'nftModal') closeModal(); });
  </script>
</body>
</html>
```

## Key Features

### Tier Browsing
- Grid layout with tier cards
- Supply tracking (minted/total)
- Price display in ETH
- Category filtering
- Availability filtering

### Owned NFTs View
- Wallet connection via viem
- Display owned NFTs with metadata
- Transfer functionality
- Cash out guidance

### Collection Stats
- Total tiers
- Total minted
- Max supply
- Floor price

### NFT Details Modal
- Full metadata display
- Attribute listing
- Action buttons (mint/transfer/cash out)

## Data Sources

The gallery uses on-chain data via:
- `JB721TiersHook` - NFT contract
- `JB721TiersHookStore` - Tier data storage
- Token metadata from IPFS

## Customization Points

1. **Image handling**: Modify `resolveUri()` for different IPFS gateways
2. **Metadata display**: Extend attributes rendering
3. **Minting flow**: Integrate directly with terminal
4. **Styling**: Customize via CSS variables

## Integration Notes

- Works with any V5 721 Hook deployment
- Uses viem for all blockchain interactions
- Shared styles from `/shared/styles.css`
- Chain config from `/shared/wallet-utils.js`

### jb-omnichain-payout-limits/SKILL.md

---
name: jb-omnichain-payout-limits
description: |
  Omnichain projects have per-chain payout limits, not aggregate limits. This is a fundamental
  constraint with no perfect solution. Use when: (1) user wants a fixed total fundraising cap
  across chains, (2) asking about aggregate payout limits on omnichain projects, (3) designing
  omnichain projects with payout constraints, (4) exploring oracle or monitoring solutions for
  cross-chain state. Covers the limitation, why it exists, and practical approaches with tradeoffs.
---

# Omnichain Payout Limit Constraints

> **Note**: This applies to projects using payout limits (standard Juicebox projects with treasury distributions). Revnets don't use payout limits - they use unlimited surplus allowances for loans via REVLoans, so this limitation doesn't affect them.

## The Problem

**Payout limits in Juicebox V5 are per-chain, not aggregate.**

When you deploy an omnichain project (linked via Suckers), each chain has its own independent payout limit. Setting a 10 ETH payout limit on a 5-chain project means you could potentially pay out 50 ETH total (10 ETH × 5 chains), not 10 ETH total.

```
┌─────────────────────────────────────────────────────────────────────┐
│  Omnichain Project with 10 ETH "Payout Limit"                       │
│                                                                     │
│  Chain 1 (Ethereum):  Limit = 10 ETH  →  Can pay out 10 ETH        │
│  Chain 2 (Optimism):  Limit = 10 ETH  →  Can pay out 10 ETH        │
│  Chain 3 (Base):      Limit = 10 ETH  →  Can pay out 10 ETH        │
│  Chain 4 (Arbitrum):  Limit = 10 ETH  →  Can pay out 10 ETH        │
│                                          ─────────────────         │
│                                          TOTAL: 40 ETH possible    │
│                                                                     │
│  User expectation: 10 ETH max                                       │
│  Reality: 40 ETH max                                                │
└─────────────────────────────────────────────────────────────────────┘
```

## Why This Is Fundamentally Hard

Cross-chain state is **asynchronous**. There is no atomic way to know the aggregate raised/paid across all chains in real-time.

Any solution that coordinates cross-chain state introduces:
- **Latency**: Not real-time (seconds to minutes of delay)
- **Trust assumptions**: Who runs the oracle? Who can manipulate it?
- **Manipulation windows**: Attackers can exploit sync delays
- **Gas costs**: Cross-chain messaging is expensive
- **Complexity**: More moving parts = more failure modes

This is not a bug in Juicebox - it's a fundamental property of multi-chain systems.

## Approaches

### Approach 1: Accept & Design Around It

**Best for**: Projects where approximate limits are acceptable

Set per-chain limits that sum to your target, accepting that distribution may not match expectations.

```solidity
// Goal: ~100 ETH total across 5 chains
// Strategy: 20 ETH limit per chain

// Each chain's ruleset config:
fundAccessLimitGroups: [{
    terminal: MULTI_TERMINAL,
    token: NATIVE_TOKEN,
    payoutLimits: [{
        amount: 20 ether,  // Per-chain limit
        currency: 1        // ETH
    }],
    surplusAllowances: []
}]
```

**Tradeoffs**:
- One chain might hit its limit while others have slack
- Total raised could be less than desired if distribution is uneven
- No coordination required - simplest approach

**When to use**:
- Soft caps (nice-to-have limits, not hard requirements)
- Projects where ~80-120% of target is acceptable
- Early-stage projects testing omnichain

---

### Approach 2: Monitoring + Manual Pause

**Best for**: Projects with active operators who can respond quickly

Use Bendystraw to monitor aggregate raises, manually pause payments when approaching threshold.

```typescript
const BENDYSTRAW_API = 'https://bendystraw.xyz/{API_KEY}/graphql';

// Query aggregate balance across all chains
async function getAggregateBalance(suckerGroupId: string) {
  const query = `
    query($id: String!) {
      suckerGroup(id: $id) {
        balance
        volume
        projects_rel {
          chainId
          balance
        }
      }
    }
  `;

  const data = await fetch(BENDYSTRAW_API, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query, variables: { id: suckerGroupId } })
  }).then(r => r.json());

  return data.data.suckerGroup;
}

// Monitoring loop
async function monitorAndAlert(suckerGroupId: string, threshold: bigint) {
  const group = await getAggregateBalance(suckerGroupId);
  const balance = BigInt(group.balance);

  if (balance >= threshold * 90n / 100n) {
    // 90% of threshold - send alert
    console.log('ALERT: Approaching threshold, consider pausing');
  }

  if (balance >= threshold) {
    // At threshold - operator should pause
    console.log('THRESHOLD REACHED: Pause payments now');
    // Could trigger notification (email, Telegram, Discord webhook)
  }
}
```

**Manual pause action**:
```typescript
// Project owner calls on each chain
await controller.queueRulesetsOf(projectId, [{
  // ... existing config
  metadata: {
    // ... existing metadata
    pausePay: true  // Disable new payments
  }
}]);
```

**Tradeoffs**:
- Requires active monitoring (someone watching)
- Reaction time matters - payments during delay
- Human error risk (forget to pause, pause wrong chain)
- Not suitable for trustless/autonomous projects

**When to use**:
- Projects with dedicated operators
- Lower stakes where brief overruns are acceptable
- Transitional approach while building automation

---

### Approach 3: Automated Cron + Relayr

**Best for**: Projects wanting automation without full oracle complexity

A cron job monitors aggregate balance via Bendystraw, uses Relayr to pause payments across all chains when threshold approaches.

```
┌─────────────────────────────────────────────────────────────────────┐
│  Automated Threshold Monitor                                        │
│                                                                     │
│  ┌──────────────┐     ┌──────────────┐     ┌──────────────┐        │
│  │   Cron Job   │────►│  Bendystraw  │────►│  Check       │        │
│  │  (every 5m)  │     │    Query     │     │  Threshold   │        │
│  └──────────────┘     └──────────────┘     └──────┬───────┘        │
│                                                   │                 │
│                                    threshold met? │                 │
│                                                   ▼                 │
│  ┌──────────────────────────────────────────────────────────┐      │
│  │  Relayr Bundle: Pause payments on all chains             │      │
│  │                                                          │      │
│  │  Chain 1: queueRulesetsOf(projectId, {pausePay: true})  │      │
│  │  Chain 2: queueRulesetsOf(projectId, {pausePay: true})  │      │
│  │  Chain 3: queueRulesetsOf(projectId, {pausePay: true})  │      │
│  │  Chain 4: queueRulesetsOf(projectId, {pausePay: true})  │      │
│  └──────────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────────┘
```

**Implementation requirements**:
1. **Operator address**: Needs `QUEUE_RULESETS` permission on each chain's project
2. **Cron infrastructure**: Reliable job runner (AWS Lambda, Cloudflare Workers, dedicated server)
3. **Bendystraw API key**: For querying aggregate state
4. **Relayr integration**: For multi-chain transaction bundling

```typescript
// Simplified cron handler
async function checkAndPauseIfNeeded(config: {
  suckerGroupId: string;
  threshold: bigint;
  projectIds: { chainId: number; projectId: number }[];
  operatorKey: string;
}) {
  // 1. Check aggregate balance
  const group = await getAggregateBalance(config.suckerGroupId);
  const balance = BigInt(group.balance);

  if (balance < config.threshold) {
    return; // Under threshold, do nothing
  }

  // 2. Build pause transactions for each chain
  const pauseTxs = config.projectIds.map(({ chainId, projectId }) => ({
    chain: chainId,
    target: CONTROLLER_ADDRESSES[chainId],
    data: encodeFunctionData({
      abi: JB_CONTROLLER_ABI,
      functionName: 'queueRulesetsOf',
      args: [projectId, /* rulesetConfigs with pausePay: true */]
    }),
    value: '0'
  }));

  // 3. Submit via Relayr
  const bundle = await relayr.createBundle(pauseTxs);
  await relayr.payForBundle(bundle, config.operatorKey);

  console.log(`Paused payments across ${config.projectIds.length} chains`);
}
```

**Tradeoffs**:
- **Latency**: 5-minute cron + Relayr execution time = potential overshoot
- **Trust**: Operator key holder can act unilaterally
- **Infrastructure**: Requires running and maintaining a service
- **Cost**: Relayr fees + gas on all chains
- **Reliability**: Cron failures = missed threshold

**When to use**:
- Projects with some trust in a designated operator
- Soft caps where ~5-10% overshoot is acceptable
- Projects without resources for full oracle implementation

---

### Approach 4: Oracle in Pay Hook

**Best for**: Projects requiring hard limits with strong guarantees

A pay hook checks an oracle for aggregate state before allowing payments. The oracle is updated by a relayer watching all chains.

```
┌─────────────────────────────────────────────────────────────────────┐
│  Oracle-Based Aggregate Limit                                       │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  Oracle Contract (deployed on each chain)                    │   │
│  │  ├── aggregateBalance: uint256 (updated by relayer)         │   │
│  │  ├── threshold: uint256                                      │   │
│  │  └── lastUpdate: uint256 (timestamp)                        │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                           ▲                                         │
│                           │ update                                  │
│  ┌────────────────────────┴────────────────────────────────────┐   │
│  │  Relayer Service                                             │   │
│  │  ├── Watches PayEvents on all chains                        │   │
│  │  ├── Calculates aggregate balance                           │   │
│  │  └── Updates oracle on all chains                           │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                     │
│  Pay Flow:                                                          │
│  User → pay() → PayHook.beforePayRecordedWith() → Oracle.check()   │
│                                                                     │
│  If oracle.aggregateBalance + payAmount > threshold:                │
│     REVERT "Aggregate limit exceeded"                              │
└─────────────────────────────────────────────────────────────────────┘
```

**Implementation sketch**:

```solidity
// Oracle contract
contract AggregateBalanceOracle {
    uint256 public aggregateBalance;
    uint256 public threshold;
    uint256 public lastUpdate;
    address public relayer;

    function updateBalance(uint256 newBalance) external {
        require(msg.sender == relayer, "UNAUTHORIZED");
        aggregateBalance = newBalance;
        lastUpdate = block.timestamp;
    }

    function wouldExceedThreshold(uint256 additionalAmount) external view returns (bool) {
        return aggregateBalance + additionalAmount > threshold;
    }
}

// Pay hook that checks oracle
contract AggregateLimitPayHook is IJBPayHook {
    AggregateBalanceOracle public oracle;
    uint256 public maxStaleness = 5 minutes;

    function beforePayRecordedWith(JBBeforePayRecordedContext calldata context)
        external view override returns (uint256, uint256, uint256, JBPayHookSpecification[] memory)
    {
        // Check oracle freshness
        require(
            block.timestamp - oracle.lastUpdate() <= maxStaleness,
            "Oracle stale"
        );

        // Check aggregate limit
        require(
            !oracle.wouldExceedThreshold(context.amount.value),
            "Aggregate limit exceeded"
        );

        // Allow payment
        return (context.weight, context.newlyIssuedTokenCount, context.totalSupply, new JBPayHookSpecification[](0));
    }
}
```

**Tradeoffs**:
- **Complexity**: Multiple contracts + relayer service
- **Latency**: Oracle updates lag behind reality
- **Staleness window**: Payments during oracle delay can exceed limit
- **Relayer trust**: Single point of failure/manipulation
- **Cost**: Continuous relayer operation + oracle update gas
- **UX**: Payments can fail if oracle is stale or near threshold

**When to use**:
- Hard regulatory/compliance limits that must be enforced
- High-stakes projects where overshoot is unacceptable
- Projects with resources to build and maintain infrastructure

**Current status**: No off-the-shelf implementation exists. Would need custom development.

---

### Approach 5: Single-Chain Treasury

**Best for**: Projects that can centralize treasury operations

Accept payments on all chains, but bridge all funds to a single "home" chain for treasury operations. Payout limit on home chain is the only one that matters.

```
┌─────────────────────────────────────────────────────────────────────┐
│  Single-Chain Treasury Pattern                                      │
│                                                                     │
│  Chain 1 (Home): Treasury lives here                               │
│  ├── Payout limit: 100 ETH (THIS IS THE REAL LIMIT)               │
│  ├── Accepts payments                                               │
│  └── All payouts happen here                                       │
│                                                                     │
│  Chain 2-4: Payment collection only                                │
│  ├── Payout limit: 0 (no direct payouts)                           │
│  ├── Accept payments                                                │
│  └── Funds bridged to Chain 1 via Suckers                          │
│                                                                     │
│  Flow:                                                              │
│  User pays on Chain 2 → Tokens issued on Chain 2                   │
│                       → User bridges funds to Chain 1 (manual)     │
│                       → Chain 1 treasury grows                     │
│                       → Payouts from Chain 1 only                  │
└─────────────────────────────────────────────────────────────────────┘
```

**The blocker**: Suckers require explicit user action to bridge. The project cannot automatically sweep funds from other chains to the home chain. Users must:
1. Call `prepare()` on the source chain
2. Wait for bridging
3. Call `claim()` on the destination chain

**Potential workarounds**:
- Incentivize users to bridge (bonus tokens, lower fees on home chain)
- Build a "sweeper" bot that bridges on behalf of users (requires trust + gas)
- Accept that some funds remain distributed

**Tradeoffs**:
- **User friction**: Extra steps to bridge funds
- **Fragmentation**: Funds spread across chains until bridged
- **Complexity**: Users must understand the pattern
- **Cannot enforce**: Can't force users to bridge

**When to use**:
- Projects where most activity naturally happens on one chain
- Projects willing to accept some treasury fragmentation
- Transitional approach for projects moving toward single-chain

---

## Comparison Matrix

| Approach | Enforcement | Latency | Trust Required | Complexity | Best For |
|----------|-------------|---------|----------------|------------|----------|
| Accept & Design | Soft | N/A | None | Low | Soft caps |
| Manual Monitoring | Soft | Minutes | Operator | Low | Active teams |
| Cron + Relayr | Soft | ~5-10 min | Operator | Medium | Automation |
| Oracle Pay Hook | Hard* | Seconds | Relayer | High | Compliance |
| Single-Chain | Medium | N/A | None | Medium | Centralized ops |

*Oracle enforcement has latency window during updates

---

## Recommendations by Use Case

### "We need a hard cap for regulatory compliance"
**Answer**: This is very difficult in omnichain. Consider:
1. Single-chain only (no omnichain)
2. Oracle pay hook (complex, custom development)
3. Accept that enforcement is approximate

### "We want a fundraising goal but it's not legally binding"
**Answer**: Use Approach 1 (Accept & Design) or Approach 2 (Manual Monitoring)
- Set per-chain limits that sum to ~80% of your goal
- Monitor via Bendystraw
- Pause manually when approaching target

### "We have an operator who can manage this"
**Answer**: Use Approach 3 (Cron + Relayr)
- Automate the monitoring and pausing
- Accept 5-10% potential overshoot
- Ensure operator key security

### "We're building a revnet"
**Answer**: This limitation doesn't apply to revnets
- Revnets don't use payout limits - they use surplus allowances for loans (via REVLoans)
- Surplus allowances are unlimited by design (for loan collateral access)
- If you need aggregate fundraising caps on a revnet, see the oracle or monitoring approaches above

---

## Future Considerations

### Could Juicebox natively support aggregate limits?

Theoretically, but it would require:
1. **Cross-chain messaging protocol**: Native integration with bridges
2. **Consensus on aggregate state**: Which chain is source of truth?
3. **Latency acceptance**: Users accept payments may fail during sync
4. **Cost distribution**: Who pays for cross-chain messages?

This is a significant protocol-level change, not a simple feature add.

### Could a shared oracle service exist?

Yes - a community-run oracle service could:
- Watch all Juicebox projects across chains
- Provide aggregate state queries
- Update on-chain oracles

This could be built as infrastructure, but requires:
- Ongoing operational funding
- Trust in the service operator
- Integration with pay hooks

---

## Related Skills

- `/jb-omnichain-ui` - Building omnichain frontends
- `/jb-suckers` - Cross-chain token bridging mechanics
- `/jb-bendystraw` - Querying aggregate project data
- `/jb-relayr` - Multi-chain transaction bundling
- `/jb-fund-access-limits` - Per-chain payout limit configuration

### jb-omnichain-ui/SKILL.md

---
name: jb-omnichain-ui
description: Build omnichain UIs for Juicebox projects. Deploy to multiple chains with single payment, display unified cross-chain data.
---

# Juicebox V5 Omnichain UI Development

Build frontends that deploy and interact with Juicebox projects across multiple chains using viem and shared styles.

## Philosophy

> **Pay once on any chain. Deploy everywhere. Query unified data.**

### What is an Omnichain Project?

An "omnichain project" is a set of Juicebox projects deployed across multiple chains, connected via Suckers for token bridging.

**Key concept:** Project IDs cannot be coordinated across chains—each chain assigns the next available ID independently. Deploying to Ethereum might give you project #42, while Optimism gives you project #17. Suckers link these separate projects together so they function as one logical project with unified token bridging.

Omnichain UIs enable:
- Single-payment multi-chain deployments via Relayr
- Unified project data across all chains via Bendystraw
- Cross-chain token bridging visibility via Sucker Groups

## Tool References

For complete API documentation, see:
- `/jb-relayr` - Multi-chain transaction bundling API
- `/jb-bendystraw` - Cross-chain data aggregation API

---

## Quick Start

### Relayr (Transactions)

```javascript
const RELAYR_API = 'https://api.relayr.ba5ed.com';

// 1. Sign forward requests for each chain
// 2. POST /v1/bundle/prepaid to get payment options
// 3. User pays on one chain
// 4. Poll /v1/bundle/{uuid} for completion

// No API key required
```

### Bendystraw (Data)

```javascript
const BENDYSTRAW_API = 'https://bendystraw.xyz/{API_KEY}/graphql';

// API key required - use server-side proxy
// Contact @peripheralist on X for key
```

---

## Omnichain Deploy UI Template

Complete HTML template for deploying projects to multiple chains.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Deploy Omnichain Project</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 640px; margin: 0 auto; }
    .subtitle { color: var(--text-muted); margin-bottom: 1.5rem; }
    .chain-select { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 1rem; }
    .chain-chip { padding: 0.5rem 1rem; border: 1px solid var(--border); border-radius: 4px; cursor: pointer; font-size: 0.875rem; background: var(--bg-secondary); }
    .chain-chip:hover { border-color: var(--jb-yellow); }
    .chain-chip.selected { background: var(--accent); border-color: var(--accent); }
    .chain-chip.payment { background: var(--success); border-color: var(--success); }
    h2 { font-size: 1rem; color: var(--text-muted); margin-bottom: 1rem; }
  </style>
</head>
<body>
  <h1>Deploy Omnichain Project</h1>
  <p class="subtitle">Deploy to multiple chains with a single payment</p>

  <div class="card">
    <button id="connect-btn" class="btn" onclick="connectWallet()">Connect Wallet</button>
    <div id="wallet-status" class="hidden">
      Connected: <span id="wallet-address"></span>
    </div>
  </div>

  <div class="card">
    <h2>Select Target Chains</h2>
    <div class="chain-select" id="target-chains">
      <div class="chain-chip" data-chain="1" onclick="toggleChain(this)">Ethereum</div>
      <div class="chain-chip" data-chain="10" onclick="toggleChain(this)">Optimism</div>
      <div class="chain-chip" data-chain="8453" onclick="toggleChain(this)">Base</div>
      <div class="chain-chip" data-chain="42161" onclick="toggleChain(this)">Arbitrum</div>
    </div>
  </div>

  <div class="card">
    <label>Project Name</label>
    <input type="text" id="project-name" placeholder="My Omnichain Project">
    <label>Token Symbol</label>
    <input type="text" id="token-symbol" placeholder="OMNI">
  </div>

  <div class="card hidden" id="payment-section">
    <h2>Select Payment Chain</h2>
    <p style="font-size: 0.875rem; color: var(--text-muted); margin-bottom: 1rem;">Pay gas on one chain. Relayr handles the rest.</p>
    <div class="chain-select" id="payment-chains"></div>
    <div style="background: var(--bg-primary); padding: 0.75rem; border-radius: 4px; margin-bottom: 1rem; font-size: 0.875rem;">
      <div class="stat-row"><span class="stat-label">Total Gas Cost</span><span class="stat-value" id="total-cost">-</span></div>
    </div>
  </div>

  <div class="card">
    <button id="deploy-btn" class="btn" onclick="startDeploy()" disabled>Step 1: Sign for Each Chain</button>
  </div>

  <div class="card hidden" id="tx-status">
    <h2>Deployment Status</h2>
    <div id="chain-statuses"></div>
  </div>

  <script type="module">
    import { createWalletClient, custom, formatEther, encodeFunctionData } from 'https://esm.sh/viem';
    import { mainnet, optimism, base, arbitrum } from 'https://esm.sh/viem/chains';
    import { CHAIN_CONFIGS, truncateAddress } from '/shared/wallet-utils.js';

    const RELAYR_API = 'https://api.relayr.ba5ed.com';

    const CHAINS = {
      1: { name: 'Ethereum', chain: mainnet, explorer: 'https://etherscan.io' },
      10: { name: 'Optimism', chain: optimism, explorer: 'https://optimistic.etherscan.io' },
      8453: { name: 'Base', chain: base, explorer: 'https://basescan.org' },
      42161: { name: 'Arbitrum', chain: arbitrum, explorer: 'https://arbiscan.io' }
    };

    let walletClient, address;
    let selectedChains = new Set();
    let currentQuote = null;

    window.toggleChain = function(el) {
      const chainId = el.dataset.chain;
      if (selectedChains.has(chainId)) {
        selectedChains.delete(chainId);
        el.classList.remove('selected');
      } else {
        selectedChains.add(chainId);
        el.classList.add('selected');
      }
      document.getElementById('deploy-btn').disabled = selectedChains.size === 0;
    };

    window.connectWallet = async function() {
      if (!window.ethereum) { alert('Please install MetaMask'); return; }
      walletClient = createWalletClient({ chain: mainnet, transport: custom(window.ethereum) });
      const [addr] = await walletClient.requestAddresses();
      address = addr;

      document.getElementById('wallet-address').textContent = truncateAddress(address);
      document.getElementById('wallet-status').classList.remove('hidden');
      document.getElementById('connect-btn').classList.add('hidden');
    };

    window.startDeploy = async function() {
      if (selectedChains.size === 0) return;

      const btn = document.getElementById('deploy-btn');
      btn.disabled = true;
      btn.textContent = 'Signing...';

      try {
        const signedRequests = [];

        for (const chainId of selectedChains) {
          btn.textContent = `Signing for ${CHAINS[chainId].name}...`;

          const calldata = buildLaunchCalldata();
          const forwarder = CHAIN_CONFIGS[parseInt(chainId)]?.contracts?.JBForwarder;
          const controller = CHAIN_CONFIGS[parseInt(chainId)]?.contracts?.JBController;

          const signed = await signForwardRequest(parseInt(chainId), calldata, forwarder, controller);

          signedRequests.push({
            chain: parseInt(chainId),
            target: forwarder,
            data: signed.encodedData,
            value: '0'
          });
        }

        btn.textContent = 'Getting quote...';
        currentQuote = await getRelayrQuote(signedRequests);

        showPaymentOptions(currentQuote);
        btn.textContent = 'Step 2: Select Payment Chain';

      } catch (error) {
        console.error(error);
        btn.textContent = 'Error - Try Again';
        btn.disabled = false;
      }
    };

    async function signForwardRequest(chainId, calldata, forwarder, controller) {
      const domain = {
        name: 'Juicebox',
        version: '1',
        chainId: chainId,
        verifyingContract: forwarder
      };

      const types = {
        ForwardRequest: [
          { name: 'from', type: 'address' },
          { name: 'to', type: 'address' },
          { name: 'value', type: 'uint256' },
          { name: 'gas', type: 'uint256' },
          { name: 'nonce', type: 'uint256' },
          { name: 'deadline', type: 'uint48' },
          { name: 'data', type: 'bytes' }
        ]
      };

      const deadline = Math.floor(Date.now() / 1000) + 48 * 60 * 60;

      const message = {
        from: address,
        to: controller,
        value: '0',
        gas: '1000000',
        nonce: 0,
        deadline: deadline,
        data: calldata
      };

      const signature = await walletClient.signTypedData({
        account: address,
        domain,
        types,
        primaryType: 'ForwardRequest',
        message
      });

      const encodedData = encodeFunctionData({
        abi: [{ name: 'execute', type: 'function', inputs: [
          { name: 'request', type: 'tuple', components: [
            { name: 'from', type: 'address' }, { name: 'to', type: 'address' },
            { name: 'value', type: 'uint256' }, { name: 'gas', type: 'uint256' },
            { name: 'nonce', type: 'uint256' }, { name: 'deadline', type: 'uint48' },
            { name: 'data', type: 'bytes' }
          ]},
          { name: 'signature', type: 'bytes' }
        ]}],
        functionName: 'execute',
        args: [[message.from, message.to, message.value, message.gas, message.nonce, message.deadline, message.data], signature]
      });

      return { message, signature, encodedData };
    }

    function buildLaunchCalldata() {
      // Build launchProjectFor calldata - see /jb-project for full struct encoding
      return '0x';
    }

    async function getRelayrQuote(signedRequests) {
      const response = await fetch(`${RELAYR_API}/v1/bundle/prepaid`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ transactions: signedRequests, virtual_nonce_mode: 'Disabled' })
      });
      if (!response.ok) throw new Error('Failed to get quote');
      return await response.json();
    }

    function showPaymentOptions(quote) {
      document.getElementById('payment-section').classList.remove('hidden');

      const container = document.getElementById('payment-chains');
      container.innerHTML = '';

      quote.payment_info.forEach(payment => {
        const chain = CHAINS[payment.chain];
        if (!chain) return;

        const costEth = formatEther(BigInt(payment.amount));
        const chip = document.createElement('div');
        chip.className = 'chain-chip';
        chip.innerHTML = `${chain.name}<br><small>${parseFloat(costEth).toFixed(4)} ETH</small>`;
        chip.onclick = () => selectPaymentChain(payment, chip);
        container.appendChild(chip);
      });
    }

    async function selectPaymentChain(payment, chip) {
      document.querySelectorAll('#payment-chains .chain-chip').forEach(c => c.classList.remove('payment'));
      chip.classList.add('payment');

      const btn = document.getElementById('deploy-btn');
      btn.textContent = `Pay on ${CHAINS[payment.chain].name}`;
      btn.disabled = false;
      btn.onclick = () => executePayment(payment);
    }

    async function executePayment(payment) {
      const btn = document.getElementById('deploy-btn');
      btn.disabled = true;
      btn.textContent = 'Confirm in wallet...';

      try {
        const hash = await walletClient.sendTransaction({
          account: address,
          to: payment.target,
          value: BigInt(payment.amount),
          data: payment.calldata,
          chain: CHAINS[payment.chain].chain
        });

        btn.textContent = 'Payment sent...';
        showStatusPanel();
        pollBundleStatus(currentQuote.bundle_uuid);

      } catch (error) {
        console.error(error);
        btn.textContent = 'Error - Try Again';
        btn.disabled = false;
      }
    }

    function showStatusPanel() {
      document.getElementById('tx-status').classList.remove('hidden');
      const container = document.getElementById('chain-statuses');
      container.innerHTML = '';

      for (const chainId of selectedChains) {
        const item = document.createElement('div');
        item.className = 'stat-row';
        item.id = `status-${chainId}`;
        item.innerHTML = `<span class="stat-label">${CHAINS[chainId].name}</span><span class="stat-value status-badge">Pending</span>`;
        container.appendChild(item);
      }
    }

    async function pollBundleStatus(bundleUuid) {
      const poll = async () => {
        try {
          const response = await fetch(`${RELAYR_API}/v1/bundle/${bundleUuid}`);
          const status = await response.json();

          status.transactions.forEach((tx, i) => {
            const chainId = Array.from(selectedChains)[i];
            const statusEl = document.querySelector(`#status-${chainId} .status-badge`);
            if (!statusEl) return;

            if (tx.status === 'Success' || tx.status === 'Completed') {
              statusEl.textContent = 'Complete';
              statusEl.style.color = 'var(--success)';
            } else if (tx.status === 'Failed') {
              statusEl.textContent = 'Failed';
              statusEl.style.color = 'var(--error)';
            } else {
              statusEl.textContent = tx.status;
            }
          });

          const allDone = status.transactions.every(tx => ['Success', 'Completed', 'Failed'].includes(tx.status));
          if (!allDone) setTimeout(poll, 2000);
          else document.getElementById('deploy-btn').textContent = 'Deployment Complete!';

        } catch (error) {
          console.error('Poll error:', error);
          setTimeout(poll, 2000);
        }
      };

      poll();
    }
  </script>
</body>
</html>
```

---

## Omnichain Dashboard UI Template

Display unified stats across all chains using Bendystraw.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Omnichain Dashboard</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    body { max-width: 900px; margin: 0 auto; }
    .subtitle { color: var(--text-muted); margin-bottom: 2rem; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-bottom: 1.5rem; }
    .metric-card { text-align: center; }
    .metric-label { font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; margin-bottom: 0.5rem; }
    .metric-value { font-size: 1.5rem; font-weight: 600; }
    .metric-sub { font-size: 0.875rem; color: var(--text-muted); margin-top: 0.25rem; }
    h2 { font-size: 1rem; color: var(--text-muted); margin-bottom: 1rem; }
    .chain-breakdown { display: flex; gap: 1rem; flex-wrap: wrap; }
    .chain-card { flex: 1; min-width: 200px; background: var(--bg-primary); border-radius: 4px; padding: 1rem; }
    .chain-name { font-weight: 600; margin-bottom: 0.5rem; }
    .chain-stat { display: flex; justify-content: space-between; font-size: 0.875rem; padding: 0.25rem 0; }
    .activity-item { display: flex; justify-content: space-between; padding: 0.75rem 0; border-bottom: 1px solid var(--border); }
    .activity-item:last-child { border-bottom: none; }
  </style>
</head>
<body>
  <h1 id="project-name">Loading...</h1>
  <p class="subtitle">Omnichain Project Dashboard</p>

  <div class="grid">
    <div class="card metric-card">
      <div class="metric-label">Total Balance</div>
      <div class="metric-value" id="total-balance">-</div>
      <div class="metric-sub">across all chains</div>
    </div>
    <div class="card metric-card">
      <div class="metric-label">Total Volume</div>
      <div class="metric-value" id="total-volume">-</div>
      <div class="metric-sub">all-time</div>
    </div>
    <div class="card metric-card">
      <div class="metric-label">Token Supply</div>
      <div class="metric-value" id="total-supply">-</div>
      <div class="metric-sub">total issued</div>
    </div>
    <div class="card metric-card">
      <div class="metric-label">Contributors</div>
      <div class="metric-value" id="total-contributors">-</div>
      <div class="metric-sub">unique addresses</div>
    </div>
  </div>

  <div class="card">
    <h2>Chain Breakdown</h2>
    <div class="chain-breakdown" id="chain-breakdown">
      <div class="loading">Loading chain data...</div>
    </div>
  </div>

  <div class="card">
    <h2>Recent Activity</h2>
    <div id="activity-feed">
      <div class="loading">Loading activity...</div>
    </div>
  </div>

  <script type="module">
    import { truncateAddress, formatEth, formatNumber } from '/shared/wallet-utils.js';

    const SUCKER_GROUP_ID = '0x...'; // Your sucker group ID
    const API_PROXY = '/api/bendystraw';

    const CHAINS = {
      1: { name: 'Ethereum' },
      10: { name: 'Optimism' },
      8453: { name: 'Base' },
      42161: { name: 'Arbitrum' }
    };

    async function query(graphql, variables = {}) {
      const response = await fetch(API_PROXY, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: graphql, variables })
      });
      return (await response.json()).data;
    }

    async function loadDashboard() {
      try {
        const data = await query(`
          query($id: String!) {
            suckerGroup(id: $id) {
              volume volumeUsd balance tokenSupply
              paymentsCount contributorsCount
              projects_rel {
                projectId chainId name balance volume paymentsCount
              }
            }
          }
        `, { id: SUCKER_GROUP_ID });

        const group = data.suckerGroup;

        document.getElementById('project-name').textContent = group.projects_rel[0]?.name || 'Omnichain Project';
        document.getElementById('total-balance').textContent = formatEth(group.balance) + ' ETH';
        document.getElementById('total-volume').textContent = formatEth(group.volume) + ' ETH';
        document.getElementById('total-supply').textContent = formatNumber(group.tokenSupply);
        document.getElementById('total-contributors').textContent = formatNumber(group.contributorsCount);

        document.getElementById('chain-breakdown').innerHTML = group.projects_rel.map(project => `
          <div class="chain-card">
            <div class="chain-name">${CHAINS[project.chainId]?.name || 'Chain ' + project.chainId}</div>
            <div class="chain-stat"><span>Balance</span><span>${formatEth(project.balance)} ETH</span></div>
            <div class="chain-stat"><span>Volume</span><span>${formatEth(project.volume)} ETH</span></div>
            <div class="chain-stat"><span>Payments</span><span>${formatNumber(project.paymentsCount)}</span></div>
          </div>
        `).join('');

        if (group.projects_rel.length > 0) {
          const first = group.projects_rel[0];
          await loadActivity(first.projectId, first.chainId);
        }

      } catch (error) {
        console.error('Failed to load:', error);
        document.getElementById('project-name').textContent = 'Error loading';
      }
    }

    async function loadActivity(projectId, chainId) {
      const data = await query(`
        query($projectId: Int!, $chainId: Int!) {
          payEvents(
            where: { projectId: $projectId, chainId: $chainId }
            orderBy: "timestamp"
            orderDirection: "desc"
            limit: 10
          ) {
            items { timestamp from amount memo }
          }
        }
      `, { projectId, chainId });

      const events = data.payEvents.items;

      if (events.length === 0) {
        document.getElementById('activity-feed').innerHTML = '<div class="loading">No recent activity</div>';
        return;
      }

      document.getElementById('activity-feed').innerHTML = events.map(e => `
        <div class="activity-item">
          <div>
            <div>${truncateAddress(e.from)} paid</div>
            <div style="font-size: 0.75rem; color: var(--text-muted);">
              ${e.memo || 'No memo'} · ${new Date(parseInt(e.timestamp) * 1000).toLocaleDateString()}
            </div>
          </div>
          <div style="font-weight: 600;">${formatEth(e.amount)} ETH</div>
        </div>
      `).join('');
    }

    loadDashboard();
  </script>
</body>
</html>
```

---

## Server-Side Proxy

Bendystraw requires an API key. Use a server-side proxy to keep it secret.

### Next.js

```typescript
// pages/api/bendystraw.ts
export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const response = await fetch(
    `https://bendystraw.xyz/${process.env.BENDYSTRAW_API_KEY}/graphql`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req.body)
    }
  );

  res.json(await response.json());
}
```

### Express

```javascript
app.post('/api/bendystraw', async (req, res) => {
  const response = await fetch(
    `https://bendystraw.xyz/${process.env.BENDYSTRAW_API_KEY}/graphql`,
    {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(req.body)
    }
  );

  res.json(await response.json());
});
```

---

## Common Patterns

### Fetch Project + Check if Omnichain

```javascript
async function loadProject(projectId, chainId) {
  const project = await bendystrawQuery(`
    query($projectId: Int!, $chainId: Int!) {
      project(projectId: $projectId, chainId: $chainId) {
        name balance volume suckerGroupId
      }
    }
  `, { projectId, chainId });

  if (project.suckerGroupId) {
    const group = await bendystrawQuery(`
      query($id: String!) {
        suckerGroup(id: $id) {
          volume balance tokenSupply
          projects_rel { chainId balance }
        }
      }
    `, { id: project.suckerGroupId });

    return { project, omnichainStats: group };
  }

  return { project, omnichainStats: null };
}
```

### Poll After Relayr Deploy

```javascript
async function deployAndWaitForIndex(walletClient, chains, calldata) {
  // Deploy via Relayr
  const quote = await relayrClient.createBundle(/* ... */);
  await payForBundle(quote);
  await relayrClient.waitForCompletion(quote.bundle_uuid);

  // Wait for Bendystraw to index (~1 minute)
  console.log('Waiting for indexer...');
  await new Promise(r => setTimeout(r, 60000));

  // Now fetch from Bendystraw
  const project = await bendystrawQuery(/* ... */);
  return project;
}
```

---

---

## Important Limitation: Aggregate Payout Limits

**Payout limits in omnichain projects are per-chain, not aggregate.**

If you set a 10 ETH payout limit on a 4-chain project, you could potentially pay out 40 ETH total (10 ETH × 4 chains), not 10 ETH total.

This is a fundamental constraint of cross-chain systems - there's no atomic way to enforce aggregate limits across chains.

**See `/jb-omnichain-payout-limits` for:**
- Why this limitation exists
- Practical approaches (monitoring, cron automation, oracles)
- Tradeoffs for each approach
- Recommendations by use case

**Quick guidance:**
- Soft caps → Set per-chain limits that sum to ~80% of goal
- Need automation → Use cron + Relayr to pause when threshold approached
- Hard compliance limits → Consider single-chain only, or build oracle infrastructure

---

## Related Skills

- `/jb-omnichain-payout-limits` - Aggregate limit constraints and solutions
- `/jb-suckers` - Core sucker mechanics (prepare/toRemote/claim flow)
- `/jb-v5-currency-types` - Currency handling for cross-chain consistency
- `/jb-relayr` - Complete Relayr API reference
- `/jb-bendystraw` - Complete Bendystraw GraphQL reference
- `/jb-deploy-ui` - Single-chain deployment UIs
- `/jb-interact-ui` - Project interaction UIs

### jb-patterns/SKILL.md

---
name: jb-patterns
description: |
  Common Juicebox V5 design patterns for vesting, NFT treasuries, terminal wrappers, yield integration, and
  governance-minimal configurations. Use when: (1) need treasury vesting without custom contracts, (2) building
  NFT-gated redemptions, (3) extending revnet functionality via pay wrappers, (4) implementing custom ERC20
  tokens, (5) integrating yield protocols like Aave, (6) deciding between native mechanics vs custom code.
  Covers 11 patterns including terminal wrapper for dynamic pay-time splits, yield-generating hooks for
  Aave/DeFi integration, and token interception. Golden rule: prefer configuration over custom contracts.
---

# Juicebox V5 Design Patterns

Proven patterns for common use cases using native Juicebox mechanics. **Always prefer configuration over custom contracts.**

## Golden Rule

> Before writing custom code, ask: "Can this be achieved with payout limits, surplus allowance, splits, and cycling rulesets?"

---

## Pattern 1: Vesting via Native Mechanics

**Use case**: Release funds to a beneficiary over time (e.g., team vesting, milestone-based releases)

**Solution**: Use cycling rulesets with payout limits

### How It Works

| Mechanism | Behavior | Use For |
|-----------|----------|---------|
| **Payout Limit** | Resets each cycle | Recurring distributions (vesting) |
| **Surplus Allowance** | One-time per ruleset | Discretionary treasury access |
| **Cycle Duration** | Determines distribution frequency | Monthly = 30 days |

### Configuration

```solidity
JBRulesetConfig({
    duration: 30 days,                    // Monthly cycles
    // ... other config
    fundAccessLimitGroups: [
        JBFundAccessLimitGroup({
            terminal: address(TERMINAL),
            token: JBConstants.NATIVE_TOKEN,
            payoutLimits: [
                JBCurrencyAmount({
                    amount: 6.67 ether,   // Monthly vesting amount
                    currency: nativeCurrency
                })
            ],
            surplusAllowances: [
                JBCurrencyAmount({
                    amount: 20 ether,     // One-time treasury (doesn't reset)
                    currency: nativeCurrency
                })
            ]
        })
    ]
});
```

### Capital Flow

```
Month 0: Balance = 100 ETH
         Surplus = Balance - Payout Limit = 93.33 ETH (redeemable)

Month 1: Team calls sendPayoutsOf() → receives 6.67 ETH
         Balance = 93.33 ETH
         Surplus = 86.67 ETH

Month 12: All vested, Balance = 20 ETH (treasury allowance)
```

### Key Insight

- **Payout limits protect vesting funds** from redemption
- **Surplus = unvested funds** available for token holder cash outs
- **No custom contracts needed**

---

## Pattern 2: NFT-Gated Treasury

**Use case**: Sell NFTs, allow holders to redeem against treasury surplus

**Solution**: Use nana-721-hook-v5 with native cash outs

### Configuration

1. Deploy project with `JB721TiersHookProjectDeployer`
2. Configure 721 hook as data hook for pay AND cash out
3. Set `cashOutTaxRate: 0` for full redemption value

```solidity
JBRulesetMetadata({
    cashOutTaxRate: 0,              // Full redemption
    useDataHookForPay: true,        // 721 hook mints NFTs
    useDataHookForCashOut: true,    // 721 hook handles burns
    dataHook: address(0),           // Set by deployer
    // ...
});
```

### How Cash Outs Work

1. User calls `cashOutTokensOf()` on terminal
2. 721 hook intercepts, calculates: `(NFT price / total prices) × surplus`
3. NFT is burned, ETH sent to user

**No custom cash out hook needed** - the 721 hook handles everything.

---

## Pattern 3: Governance-Minimal Treasury

**Use case**: Immutable treasury with no admin controls

**Solution**: Transfer ownership to burn address after setup

### Configuration

```solidity
// 1. Deploy project with restrictive metadata
JBRulesetMetadata({
    allowOwnerMinting: false,
    allowTerminalMigration: false,
    allowSetTerminals: false,
    allowSetController: false,
    allowAddAccountingContext: false,
    allowAddPriceFeed: false,
    // ...
});

// 2. After deployment, burn ownership
PROJECTS.transferFrom(deployer, 0x000000000000000000000000000000000000dEaD, projectId);
```

### What This Achieves

- No one can change rulesets
- No one can add/remove terminals
- No one can mint tokens arbitrarily
- Payouts/cash outs work as configured forever

---

## Pattern 4: Split Recipients Without Custom Hooks

**Use case**: Distribute payouts to multiple addresses

**Solution**: Use native splits with direct beneficiaries

### Configuration

```solidity
JBSplit[] memory splits = new JBSplit[](3);

splits[0] = JBSplit({
    percent: 500_000_000,           // 50%
    beneficiary: payable(team1),
    projectId: 0,
    hook: IJBSplitHook(address(0)), // No hook needed!
    // ...
});

splits[1] = JBSplit({
    percent: 300_000_000,           // 30%
    beneficiary: payable(team2),
    // ...
});

splits[2] = JBSplit({
    percent: 200_000_000,           // 20%
    beneficiary: payable(treasury),
    // ...
});
```

**Only use split hooks when you need custom logic** (e.g., swapping tokens, adding to LP).

---

## Pattern 5: NFT + Vesting Combined

**Use case**: Sell NFTs with funds vesting to team over time, holders can exit by burning

**Solution**: Combine patterns 1 + 2

### Architecture

```
┌─────────────────────────────────────────────────┐
│  JB Project with 721 Hook                       │
│                                                 │
│  • NFT tier: 100 supply, 1 ETH each            │
│  • Payout limit: 6.67 ETH/month (vesting)      │
│  • Surplus allowance: 20 ETH (treasury)        │
│  • Cash out tax: 0%                            │
│  • Owner: burn address                         │
│                                                 │
│  Treasury Flow:                                │
│  ├── Month 0: 80 ETH surplus (all unvested)   │
│  ├── Month 6: 40 ETH surplus                  │
│  └── Month 12: 0 ETH surplus (fully vested)   │
│                                                 │
│  NFT Holder: Can burn anytime for pro-rata    │
│              share of current surplus          │
└─────────────────────────────────────────────────┘
```

### Complete Example

See the Drip x Juicebox deployment script for a full implementation:
- 100 NFTs at 1 ETH each
- 20 ETH immediate treasury (surplus allowance)
- 80 ETH vests over 12 months (payout limits)
- NFT holders can burn to exit at any time
- Zero custom contracts

---

## Pattern 6: Custom NFT Content via Resolver

**Use case**: NFT project with custom artwork, composable assets, or dynamic metadata while using 721-hook off-the-shelf

**Solution**: Implement `IJB721TokenUriResolver` for custom content, use standard 721-hook for treasury mechanics

### Why This Pattern?

The 721-hook handles all the hard stuff:
- Payment processing and tier selection
- Token minting and supply tracking
- Cash out weight calculations
- Reserved token mechanics

You only need custom code for **content generation** (artwork, metadata, composability).

### Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  Standard 721-Hook (off-the-shelf)                          │
│  ├── Handles payments, minting, cash outs                   │
│  ├── Manages tier supply and pricing                        │
│  └── Calls tokenUriResolver.tokenUriOf() for metadata       │
│                           │                                 │
│                           ▼                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Custom TokenUriResolver (your code)                │   │
│  │  ├── Implements IJB721TokenUriResolver              │   │
│  │  ├── tokenUriOf() → dynamic SVG/metadata            │   │
│  │  └── Custom behaviors (composability, decoration)   │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Interface

```solidity
interface IJB721TokenUriResolver {
    /// @notice Get the token URI for a given token.
    /// @param hook The 721 hook address.
    /// @param tokenId The token ID.
    /// @return The token URI (typically base64-encoded JSON with SVG).
    function tokenUriOf(address hook, uint256 tokenId)
        external view returns (string memory);
}
```

### Basic Resolver Implementation

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {IJB721TokenUriResolver} from "@bananapus/721-hook/src/interfaces/IJB721TokenUriResolver.sol";
import {IJB721TiersHook} from "@bananapus/721-hook/src/interfaces/IJB721TiersHook.sol";

contract CustomTokenUriResolver is IJB721TokenUriResolver {
    /// @notice Generate token URI with custom artwork/metadata.
    function tokenUriOf(address hook, uint256 tokenId)
        external view override returns (string memory)
    {
        // Get tier info from the hook
        IJB721TiersHook tiersHook = IJB721TiersHook(hook);
        uint256 tierId = tiersHook.tierIdOfToken(tokenId);

        // Generate your custom metadata/artwork
        string memory name = _getNameForTier(tierId);
        string memory svg = _generateSvgForToken(tokenId, tierId);

        // Return base64-encoded JSON
        return string(abi.encodePacked(
            "data:application/json;base64,",
            Base64.encode(bytes(abi.encodePacked(
                '{"name":"', name, '",',
                '"image":"data:image/svg+xml;base64,', Base64.encode(bytes(svg)), '"}'
            )))
        ));
    }

    function _getNameForTier(uint256 tierId) internal view returns (string memory) {
        // Your tier naming logic
    }

    function _generateSvgForToken(uint256 tokenId, uint256 tierId) internal view returns (string memory) {
        // Your SVG generation logic
    }
}
```

### Advanced: Composable NFTs (Banny Pattern)

For composable NFTs where items can be attached to base tokens:

```solidity
contract ComposableTokenUriResolver is IJB721TokenUriResolver {
    // Track which items are attached to which base tokens
    mapping(address hook => mapping(uint256 baseTokenId => uint256[])) public attachedItems;

    // Prevent changes for a duration (e.g., 7 days)
    mapping(address hook => mapping(uint256 tokenId => uint256)) public lockedUntil;

    /// @notice Attach items to a base token.
    function decorateWith(
        address hook,
        uint256 baseTokenId,
        uint256[] calldata itemIds
    ) external {
        // Verify caller owns both base token and items
        require(IJB721TiersHook(hook).ownerOf(baseTokenId) == msg.sender);
        require(lockedUntil[hook][baseTokenId] < block.timestamp, "LOCKED");

        for (uint256 i; i < itemIds.length; i++) {
            require(IJB721TiersHook(hook).ownerOf(itemIds[i]) == msg.sender);
            // Transfer item to this contract (escrow while attached)
            IJB721TiersHook(hook).transferFrom(msg.sender, address(this), itemIds[i]);
        }

        attachedItems[hook][baseTokenId] = itemIds;
    }

    /// @notice Lock outfit changes for 7 days.
    function lockChangesFor(address hook, uint256 baseTokenId) external {
        require(IJB721TiersHook(hook).ownerOf(baseTokenId) == msg.sender);
        lockedUntil[hook][baseTokenId] = block.timestamp + 7 days;
    }

    /// @notice Generate composite SVG from base + attached items.
    function tokenUriOf(address hook, uint256 tokenId) external view override returns (string memory) {
        uint256[] memory items = attachedItems[hook][tokenId];

        // Generate layered SVG combining base + all attached items
        string memory svg = _generateCompositeSvg(hook, tokenId, items);

        return _encodeAsDataUri(svg);
    }
}
```

### Deployment Integration

```solidity
// 1. Deploy your custom resolver
CustomTokenUriResolver resolver = new CustomTokenUriResolver();

// 2. Configure 721 hook with resolver
REVDeploy721TiersHookConfig memory hookConfig = REVDeploy721TiersHookConfig({
    baseline721HookConfiguration: JBDeploy721TiersHookConfig({
        // ... tier configs
        tokenUriResolver: IJB721TokenUriResolver(address(resolver)),
        // ...
    }),
    // ...
});

// 3. Deploy project/revnet with hook config
deployer.deployWith721sFor(projectId, hookConfig, ...);
```

### When to Use This Pattern

| Requirement | Use Resolver? |
|-------------|---------------|
| Static tier images (IPFS) | No - use `encodedIPFSUri` in tier config |
| Dynamic/generative art | **Yes** |
| Composable/layered NFTs | **Yes** |
| On-chain SVG storage | **Yes** |
| Token-specific metadata | **Yes** |
| Standard ERC-721 metadata | No - use default |

### Reference Implementation

**banny-retail-v5**: https://github.com/mejango/banny-retail-v5
- `Banny721TokenUriResolver.sol` - Composable SVG NFTs with outfit decoration
- `Deploy.s.sol` - Deployment with custom resolver
- `Drop1.s.sol` - Adding tiers with custom categories

Key features demonstrated:
- On-chain SVG storage with hash verification
- Composable outfits (attach items to base Banny)
- Outfit locking (7-day freeze)
- Category-based slot system
- Multi-chain deployment via Revnet

---

## Pattern 7: Prediction Games with Dynamic Cash Out Weights

**Use case**: Games where outcomes determine payout distribution (prediction markets, fantasy sports, competitions)

**Solution**: Extend 721-hook with custom delegate, use on-chain governance for outcome resolution

### Why This Pattern Requires Extending 721-Hook

Unlike Pattern 6 (resolver-only), prediction games need to change **core treasury mechanics**:

| Requirement | Why Resolver Isn't Enough |
|-------------|---------------------------|
| Dynamic cash out weights | Cash out calculation is in the hook, not resolver |
| First-owner tracking | Rewards original minters, not current holders |
| Phase enforcement | Different rules per game phase |
| Governance integration | Scorecard ratification triggers weight changes |

### Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  Game Lifecycle (via Juicebox Rulesets)                     │
│                                                             │
│  COUNTDOWN → MINT → REFUND → SCORING → COMPLETE             │
│      │         │       │        │          │                │
│      │    Players   Early    Holders    Winners             │
│      │    mint      exit     vote on    cash out            │
│      │    NFTs      OK       scorecard  winnings            │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│  Custom Delegate (extends JB721Hook)                        │
│  ├── Tracks first owners (for fair reward distribution)     │
│  ├── Phase-aware cash out logic                             │
│  ├── Dynamic tier weights (set by governor)                 │
│  └── Enforces phase restrictions                            │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│  Governor Contract                                          │
│  ├── NFT holders propose scorecards                         │
│  ├── Tier-weighted voting (own 25% of tier = 25% of votes)  │
│  ├── 50% quorum required for ratification                   │
│  └── Ratification sets tier cash out weights                │
└─────────────────────────────────────────────────────────────┘
```

### Game Phases

```solidity
enum DefifaGamePhase {
    COUNTDOWN,           // Game announced, no minting yet
    MINT,                // Players can mint NFTs (pick teams)
    REFUND,              // Early exit window (get mint cost back)
    SCORING,             // Game over, holders vote on scorecard
    COMPLETE,            // Scorecard ratified, winners cash out
    NO_CONTEST_INEVITABLE, // Not enough participation
    NO_CONTEST           // Game cancelled, full refunds
}
```

### Dynamic Cash Out Weights

Standard 721-hook: `cashOutWeight = tierPrice` (fixed)

Defifa pattern: `cashOutWeight = scorecardWeight[tierId]` (dynamic)

```solidity
// Total weight is 1e18 (100%), distributed among tiers by scorecard
uint256 constant TOTAL_CASH_OUT_WEIGHT = 1e18;

struct DefifaTierCashOutWeight {
    uint256 id;           // Tier ID
    uint256 cashOutWeight; // Share of total (e.g., 0.5e18 = 50%)
}

// Example: 4-team tournament, Team A wins
// Team A: 1e18 (100% of pot)
// Team B: 0
// Team C: 0
// Team D: 0

// Example: Fantasy league with scoring
// Team A (1st): 0.5e18 (50%)
// Team B (2nd): 0.3e18 (30%)
// Team C (3rd): 0.15e18 (15%)
// Team D (4th): 0.05e18 (5%)
```

### First Owner Tracking

Critical for fair games - rewards go to original minters, not secondary buyers:

```solidity
// Track who first minted each token
mapping(uint256 tokenId => address) public firstOwnerOf;

// In _processPayment():
firstOwnerOf[tokenId] = beneficiary;

// In cash out calculation:
// Only firstOwnerOf[tokenId] receives the full reward
// Current owner can transfer, but original minter gets payout
```

### Governor Voting

```solidity
// Attestation power = share of tier tokens you own
// If you own 25 of 100 tokens in Tier 1, you have 25% of Tier 1's voting power

function attestToScorecardFrom(
    address attester,
    DefifaScorecard calldata scorecard
) external {
    // Verify attester hasn't already voted
    // Add attester's voting power to scorecard
    // If quorum reached, scorecard can be ratified
}

function ratifyScorecard(DefifaScorecard calldata scorecard) external {
    // Verify scorecard has 50% attestation across all minted tiers
    // Set tier cash out weights on delegate
    // Game moves to COMPLETE phase
}
```

### When to Use This Pattern

| Use Case | Fits Pattern? |
|----------|---------------|
| Sports predictions | **Yes** - teams = tiers, outcomes = weights |
| Fantasy leagues | **Yes** - players draft teams, scoring determines payouts |
| Tournament brackets | **Yes** - bracket picks = tiers |
| Election predictions | **Yes** - candidates = tiers |
| Price predictions | **Yes** - price ranges = tiers |
| Art competitions | **Yes** - entries = tiers, votes = weights |
| Standard NFT collection | **No** - use Pattern 6 instead |
| Fixed-price redemptions | **No** - use native 721-hook |

### Key Implementation Considerations

1. **Phase transitions via rulesets**: Use ruleset durations to enforce timing
2. **Refund window**: Allow early exit before outcomes are known
3. **Quorum design**: Too high = deadlock, too low = manipulation
4. **First-owner vs current-owner**: Decide who receives rewards
5. **No-contest handling**: What if not enough participation?

### Reference Implementation

**defifa-collection-deployer-v5**: https://github.com/BallKidz/defifa-collection-deployer-v5

Key contracts:
- `DefifaDelegate.sol` - Extends JB721Hook with phase logic and dynamic weights
- `DefifaGovernor.sol` - On-chain voting for scorecard ratification
- `DefifaDeployer.sol` - Factory for launching games
- `DefifaTokenUriResolver.sol` - Dynamic metadata showing pot share

Features demonstrated:
- Phase-based game lifecycle
- Tier-weighted governance voting
- Dynamic cash out weight redistribution
- First-owner tracking for fair rewards
- No-contest handling for failed games

---

## Pattern 8: Custom ERC20 Project Tokens

**Use case**: Projects requiring custom tokenomics beyond standard mint/burn mechanics

**Solution**: Implement `IJBToken` interface and use `setTokenFor()` instead of `deployERC20For()`

### Why This Pattern?

Default Juicebox tokens (credits or JBERC20) work for most projects, but some use cases require custom token logic:

| Default Token Limitation | Custom Token Solution |
|--------------------------|----------------------|
| No transfer fees | Implement tax-on-transfer |
| Fixed supply mechanics | Use rebasing/elastic supply |
| No governance features | Extend ERC20Votes |
| Immutable name/symbol | Add setName/setSymbol functions |
| Uniform holder treatment | Add allowlists/denylists |

### Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  Juicebox Protocol (unchanged)                              │
│  ├── JBController calls mint/burn on token                  │
│  ├── JBTokens tracks credits + token supply                 │
│  └── JBMultiTerminal handles payments/cash outs             │
│                           │                                 │
│                           ▼                                 │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Custom ERC20 Token (your code)                     │   │
│  │  ├── Implements IJBToken interface                  │   │
│  │  ├── Authorizes JBController for mint/burn          │   │
│  │  ├── Uses 18 decimals (REQUIRED)                    │   │
│  │  └── Custom logic: taxes, rebasing, governance, etc │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

### Interface Requirements

```solidity
interface IJBToken is IERC20 {
    /// @notice Must return true for the target project ID
    function canBeAddedTo(uint256 projectId) external view returns (bool);

    /// @notice Called by JBController when payments are received
    function mint(address holder, uint256 amount) external;

    /// @notice Called by JBController when tokens are cashed out
    function burn(address holder, uint256 amount) external;
}
```

### Example: Transfer Tax Token

Revenue-generating token that collects fees on every transfer:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";

contract TaxedProjectToken is ERC20 {
    uint256 public constant TAX_BPS = 100; // 1%
    address public immutable controller;
    address public immutable treasury;
    uint256 public immutable projectId;

    constructor(
        string memory name,
        string memory symbol,
        address _controller,
        uint256 _projectId,
        address _treasury
    ) ERC20(name, symbol) {
        controller = _controller;
        projectId = _projectId;
        treasury = _treasury;
    }

    function decimals() public pure override returns (uint8) { return 18; }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _burn(from, amount);
    }

    function _update(address from, address to, uint256 amount) internal override {
        // No tax on mints, burns, or controller operations
        if (from == address(0) || to == address(0) || msg.sender == controller) {
            super._update(from, to, amount);
            return;
        }

        // Apply transfer tax
        uint256 tax = (amount * TAX_BPS) / 10000;
        super._update(from, treasury, tax);
        super._update(from, to, amount - tax);
    }
}
```

**Deployment**:
```solidity
// 1. Deploy custom token (before or after project creation)
TaxedProjectToken token = new TaxedProjectToken(
    "Taxed Token",
    "TAX",
    address(CONTROLLER),
    projectId,
    treasuryAddress
);

// 2. Set as project token (requires SET_TOKEN permission)
CONTROLLER.setTokenFor(projectId, IJBToken(address(token)));
```

### Example: Governance Token with Voting

Enable on-chain governance while maintaining treasury mechanics:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20Votes, ERC20} from "@openzeppelin/contracts/token/ERC20/extensions/ERC20Votes.sol";
import {EIP712} from "@openzeppelin/contracts/utils/cryptography/EIP712.sol";
import {Nonces} from "@openzeppelin/contracts/utils/Nonces.sol";

contract GovernanceProjectToken is ERC20Votes {
    address public immutable controller;
    uint256 public immutable projectId;

    constructor(
        string memory name,
        string memory symbol,
        address _controller,
        uint256 _projectId
    ) ERC20(name, symbol) EIP712(name, "1") {
        controller = _controller;
        projectId = _projectId;
    }

    function decimals() public pure override returns (uint8) { return 18; }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _burn(from, amount);
    }

    // Inherits: delegate(), delegateBySig(), getVotes(), getPastVotes(), etc.
}
```

**Usage with Governor**:
```solidity
// Deploy governor that uses token's voting power
GovernorBravo governor = new GovernorBravo(
    GovernanceProjectToken(token),
    timelockAddress,
    votingDelay,
    votingPeriod,
    proposalThreshold
);

// Token holders delegate and vote
token.delegate(voterAddress);  // Self-delegate to activate voting
governor.propose(...);
governor.castVote(proposalId, support);
```

### Example: Editable Name/Symbol Token

Allow project owners to rebrand without deploying a new token:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IJBProjects} from "@bananapus/core/src/interfaces/IJBProjects.sol";

contract EditableProjectToken is ERC20 {
    IJBProjects public immutable PROJECTS;
    address public immutable controller;
    uint256 public immutable projectId;

    string private _tokenName;
    string private _tokenSymbol;

    event NameUpdated(string oldName, string newName);
    event SymbolUpdated(string oldSymbol, string newSymbol);

    constructor(
        string memory initialName,
        string memory initialSymbol,
        address _controller,
        uint256 _projectId,
        IJBProjects projects
    ) ERC20(initialName, initialSymbol) {
        _tokenName = initialName;
        _tokenSymbol = initialSymbol;
        controller = _controller;
        projectId = _projectId;
        PROJECTS = projects;
    }

    modifier onlyProjectOwner() {
        require(msg.sender == PROJECTS.ownerOf(projectId), "NOT_OWNER");
        _;
    }

    function name() public view override returns (string memory) {
        return _tokenName;
    }

    function symbol() public view override returns (string memory) {
        return _tokenSymbol;
    }

    function decimals() public pure override returns (uint8) { return 18; }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _burn(from, amount);
    }

    /// @notice Update token name. Only callable by project owner.
    function setName(string calldata newName) external onlyProjectOwner {
        emit NameUpdated(_tokenName, newName);
        _tokenName = newName;
    }

    /// @notice Update token symbol. Only callable by project owner.
    function setSymbol(string calldata newSymbol) external onlyProjectOwner {
        emit SymbolUpdated(_tokenSymbol, newSymbol);
        _tokenSymbol = newSymbol;
    }
}
```

**Use cases**:
- Project rebranding without migrating liquidity
- Seasonal/event-based name changes
- Fixing typos discovered post-launch
- Community-voted name updates

**Tradeoff**: Some DEXs and aggregators cache token metadata. Changes may not propagate immediately to all interfaces.

### Example: Vesting Token

Enforce time-based vesting at the token level - useful for team allocations, investor locks, or contributor rewards where tokens should vest over time:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IJBProjects} from "@bananapus/core/src/interfaces/IJBProjects.sol";

/// @notice Project token with per-address vesting schedules.
/// @dev Vesting restricts transfers, not minting/burning. Combined with treasury
/// vesting (payout limits), this creates layered protection.
contract VestingProjectToken is ERC20 {
    struct VestingSchedule {
        uint256 totalAmount;     // Total tokens in this schedule
        uint256 released;        // Already released/transferred
        uint40 start;            // Vesting start timestamp
        uint40 cliff;            // Cliff end timestamp (0 = no cliff)
        uint40 duration;         // Total vesting duration from start
    }

    IJBProjects public immutable PROJECTS;
    address public immutable controller;
    uint256 public immutable projectId;

    mapping(address => VestingSchedule) public vestingOf;

    event VestingScheduleSet(
        address indexed beneficiary,
        uint256 totalAmount,
        uint40 start,
        uint40 cliff,
        uint40 duration
    );

    error CliffNotReached();
    error InsufficientVestedBalance();
    error VestingAlreadyExists();

    constructor(
        string memory name,
        string memory symbol,
        address _controller,
        uint256 _projectId,
        IJBProjects projects
    ) ERC20(name, symbol) {
        controller = _controller;
        projectId = _projectId;
        PROJECTS = projects;
    }

    modifier onlyProjectOwner() {
        require(msg.sender == PROJECTS.ownerOf(projectId), "NOT_OWNER");
        _;
    }

    function decimals() public pure override returns (uint8) { return 18; }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _burn(from, amount);
    }

    /// @notice Set a vesting schedule for an address.
    /// @dev Call this AFTER minting tokens to the beneficiary.
    /// @param beneficiary Address whose tokens will vest.
    /// @param totalAmount Total tokens subject to vesting (should match balance).
    /// @param start When vesting begins (can be in the past).
    /// @param cliffDuration Seconds until cliff ends (0 for no cliff).
    /// @param vestingDuration Total seconds for full vesting from start.
    function setVestingSchedule(
        address beneficiary,
        uint256 totalAmount,
        uint40 start,
        uint40 cliffDuration,
        uint40 vestingDuration
    ) external onlyProjectOwner {
        if (vestingOf[beneficiary].totalAmount > 0) revert VestingAlreadyExists();

        vestingOf[beneficiary] = VestingSchedule({
            totalAmount: totalAmount,
            released: 0,
            start: start,
            cliff: start + cliffDuration,
            duration: vestingDuration
        });

        emit VestingScheduleSet(
            beneficiary,
            totalAmount,
            start,
            start + cliffDuration,
            vestingDuration
        );
    }

    /// @notice Calculate how many tokens have vested for an address.
    function vestedAmountOf(address account) public view returns (uint256) {
        VestingSchedule memory schedule = vestingOf[account];

        // No vesting schedule = all tokens are vested (freely transferable)
        if (schedule.totalAmount == 0) return balanceOf(account);

        // Before cliff = nothing vested
        if (block.timestamp < schedule.cliff) return 0;

        // After full duration = everything vested
        if (block.timestamp >= schedule.start + schedule.duration) {
            return schedule.totalAmount;
        }

        // Linear vesting between cliff and end
        uint256 elapsed = block.timestamp - schedule.start;
        return (schedule.totalAmount * elapsed) / schedule.duration;
    }

    /// @notice Calculate transferable (vested and unreleased) tokens.
    function transferableOf(address account) public view returns (uint256) {
        VestingSchedule memory schedule = vestingOf[account];

        // No vesting = full balance transferable
        if (schedule.totalAmount == 0) return balanceOf(account);

        uint256 vested = vestedAmountOf(account);
        uint256 locked = schedule.totalAmount > vested
            ? schedule.totalAmount - vested
            : 0;

        uint256 balance = balanceOf(account);
        return balance > locked ? balance - locked : 0;
    }

    function _update(address from, address to, uint256 amount) internal override {
        // Skip vesting checks for mints, burns, and controller operations
        if (from == address(0) || to == address(0) || msg.sender == controller) {
            super._update(from, to, amount);
            return;
        }

        VestingSchedule storage schedule = vestingOf[from];

        // No vesting schedule = normal transfer
        if (schedule.totalAmount == 0) {
            super._update(from, to, amount);
            return;
        }

        // Before cliff = no transfers allowed
        if (block.timestamp < schedule.cliff) revert CliffNotReached();

        // Check transferable amount
        uint256 transferable = transferableOf(from);
        if (amount > transferable) revert InsufficientVestedBalance();

        // Track released amount for accounting
        schedule.released += amount;

        super._update(from, to, amount);
    }
}
```

**Key Design Decisions**:
- Vesting is per-address, set by project owner after minting
- No vesting schedule = freely transferable (normal ERC20 behavior)
- Cliff period: no transfers until cliff is reached
- Linear vesting after cliff
- Controller operations (mint/burn for payments/cash outs) bypass vesting

**Usage Pattern**:
```solidity
// 1. Deploy and set as project token
VestingProjectToken token = new VestingProjectToken(...);
CONTROLLER.setTokenFor(projectId, IJBToken(address(token)));

// 2. Team member receives tokens via payment or reserved distribution
// (tokens minted by controller - no vesting restriction on mint)

// 3. Project owner sets vesting schedule
token.setVestingSchedule(
    teamMember,
    1_000_000e18,           // 1M tokens vest
    uint40(block.timestamp), // Start now
    365 days,               // 1 year cliff
    4 * 365 days            // 4 year total vest
);

// Result:
// - Year 0-1: 0 tokens transferable (cliff)
// - Year 1: 250k tokens transferable (25% vested)
// - Year 2: 500k tokens transferable (50% vested)
// - Year 4+: All tokens transferable
```

**Combining with Treasury Vesting**:

| Layer | Protects | Mechanism |
|-------|----------|-----------|
| Token vesting | Holder's tokens | Transfer restrictions |
| Treasury vesting | Treasury funds | Payout limits |

For comprehensive protection, use both:
1. **Treasury vesting** (Pattern 1): Prevents premature fund withdrawal
2. **Token vesting**: Prevents premature token sales by recipients

**When to Use Token Vesting vs Treasury Vesting**:

| Scenario | Use Token Vesting | Use Treasury Vesting |
|----------|-------------------|---------------------|
| Team allocations with cliff | ✅ | Optional |
| Investor lock-ups | ✅ | Optional |
| Recurring payroll/grants | ❌ | ✅ |
| Milestone-based releases | ❌ | ✅ |
| All-holder protection | ❌ | ✅ |
| Per-person schedules | ✅ | ❌ |

**Tradeoffs**:
- Adds complexity vs standard token
- Vesting schedules are permanent once set
- Does not prevent cash outs (controller operations are exempt)
- Must set schedule after minting, not before

---

### Example: Concentration Limited Token

Prevent any single holder from accumulating too large a share:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";

contract ConcentrationLimitedToken is ERC20 {
    uint256 public maxHolderBps = 200;  // 2% max per holder
    address public immutable controller;
    uint256 public immutable projectId;
    mapping(address => bool) public isExempt;

    constructor(
        string memory name,
        string memory symbol,
        address _controller,
        uint256 _projectId
    ) ERC20(name, symbol) {
        controller = _controller;
        projectId = _projectId;
        isExempt[_controller] = true;  // Controller always exempt
    }

    function decimals() public pure override returns (uint8) { return 18; }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _burn(from, amount);
    }

    function _update(address from, address to, uint256 amount) internal override {
        // Skip checks for mints, burns, and exempt addresses
        if (from == address(0) || to == address(0) || isExempt[to]) {
            super._update(from, to, amount);
            return;
        }

        // Check concentration limit
        uint256 maxBalance = (totalSupply() * maxHolderBps) / 10000;
        require(balanceOf(to) + amount <= maxBalance, "EXCEEDS_MAX_HOLDING");

        super._update(from, to, amount);
    }

    function setExempt(address account, bool exempt) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        isExempt[account] = exempt;
    }
}
```

**Use cases**:
- Encourage broad token distribution
- Prevent governance centralization
- Reduce market manipulation risk

**Tradeoff**: Liquidity pools and the controller must be marked exempt. New holders during early high-supply periods may hit limits before supply grows.

### When to Use This Pattern

| Use Case | Custom Token? | Alternative |
|----------|---------------|-------------|
| Simple fundraising | No | Use credits or JBERC20 |
| Transfer fees/taxes | **Yes** | - |
| Rebasing mechanics | **Yes** | - |
| Governance voting | **Yes** | External governance |
| Pre-existing token | **Yes** | Migrate to new project |
| Per-holder token vesting | **Yes** | - |
| Treasury fund vesting | No | Use payout limits (Pattern 1) |
| Compliance restrictions | **Yes** | - |
| Editable name/symbol | **Yes** | Redeploy token |
| Concentration limits | **Yes** | - |

### Key Tradeoffs

| Aspect | Standard Token | Custom Token |
|--------|----------------|--------------|
| Complexity | Low | High |
| Audit burden | Audited by JB | Your responsibility |
| Gas costs | Optimized | Variable |
| Integration | Seamless | Requires testing |
| Flexibility | Limited | Full control |
| Risk | Low | Higher (custom code) |

### Critical Constraints

1. **18 decimals mandatory** - All Juicebox math assumes 18 decimals
2. **Controller must be authorized** - Mint/burn must work without approval
3. **One token per project** - Can't swap tokens after setting
4. **totalSupply() accuracy** - Cash outs depend on correct supply
5. **No fee-on-transfer during mint** - Minted amount must equal requested

### Deployment Checklist

- [ ] Token implements `canBeAddedTo(projectId)` returning true
- [ ] Token uses exactly 18 decimals
- [ ] Controller address authorized for mint()
- [ ] Controller address authorized for burn() (without approval)
- [ ] Custom logic (taxes, limits) exempts controller operations
- [ ] Tested with Juicebox payment flow
- [ ] Tested with Juicebox cash out flow
- [ ] Tested credit claiming after token is set
- [ ] Security audit completed (recommended)

---

## Decision Tree: When to Write Custom Code

```
Need custom payment logic?
├── Can 721 hook handle it? → Use 721 hook
├── Can buyback hook handle it? → Use buyback hook
└── Neither works? → Write custom pay hook

Need custom redemption logic?
├── Does 721 hook's burn-to-redeem work? → Use 721 hook
├── Is redemption just against surplus? → Use native cash out
└── Need external data source? → Write custom cash out hook

Need custom payout routing?
├── Can direct beneficiary addresses work? → Use native splits
├── Need token swapping? → Write split hook
├── Need LP deposits? → Write split hook
└── Just multi-recipient? → Use native splits

Need vesting/time-locks?
├── Treasury funds over time? → Use cycling rulesets + payout limits
├── Milestone-based releases? → Queue multiple rulesets
├── Per-holder token locks? → Custom ERC20 with vesting schedules
├── Investor/team cliffs? → Custom ERC20 with vesting schedules
└── Complex conditions? → Consider Revnet or custom

Need time-limited campaign?
├── Fundraise then close forever? → Two rulesets (active + paused)
├── Want immutability? → Burn ownership after deploy
└── May run another campaign? → Keep ownership

Need custom NFT content?
├── Static images per tier? → Use encodedIPFSUri in tier config
├── Dynamic/generative art? → Write IJB721TokenUriResolver
├── Composable/layered NFTs? → Write IJB721TokenUriResolver
└── On-chain SVG? → Write IJB721TokenUriResolver

Need prediction/game mechanics?
├── Fixed redemption values? → Use standard 721-hook
├── Outcome-based payouts? → Extend 721-hook (Defifa pattern)
├── On-chain outcome voting? → Add Governor contract
└── First-owner rewards? → Track in custom delegate

Need custom token mechanics?
├── Standard ERC20 sufficient? → Use deployERC20For()
├── Transfer taxes/fees? → Custom ERC20 with _update override
├── Governance voting? → Custom ERC20Votes
├── Rebasing/elastic supply? → Custom ERC20 (careful with totalSupply)
├── Editable name/symbol? → Custom ERC20 with setName/setSymbol
├── Concentration limits? → Custom ERC20 with max holder checks
├── Per-holder vesting/cliffs? → Custom ERC20 with vesting schedules
└── Pre-existing token? → Wrap with IJBToken interface

Need extended pay functionality on locked project/revnet?
├── Dynamic splits at pay time? → Terminal wrapper
├── Atomic pay + distribute? → Terminal wrapper
├── Token interception/staking? → Terminal wrapper (beneficiary-to-self)
├── Multi-hop payments? → Terminal wrapper
├── Block certain payments? → CAN'T DO (permissionless is a feature)
└── Standard payments work fine? → Use MultiTerminal directly
```

---

## Anti-Patterns to Avoid

### 1. Wrapping the 721 Hook

**Wrong**: Creating a data hook that wraps/delegates to 721 hook
**Right**: Use 721 hook directly, achieve vesting via ruleset configuration

### 2. Custom Vesting Contracts for Treasury Funds

**Wrong**: Writing a VestingSplitHook to hold and release funds
**Right**: Use payout limits (reset each cycle) for recurring distributions

**Exception**: Per-holder token vesting (team cliffs, investor locks) IS appropriate as a custom ERC20. See Pattern 8 - Vesting Token.

### 3. Multiple Queued Rulesets for Simple Cycles

**Wrong**: Queueing 12 rulesets for 12-month vesting
**Right**: One ruleset with 30-day duration that cycles automatically

### 4. Split Hooks for Direct Transfers

**Wrong**: Split hook that just forwards to an address
**Right**: Set the address as direct split beneficiary

### 5. Custom Cash Out Hooks for Standard Redemptions

**Wrong**: Writing hook to calculate pro-rata redemption
**Right**: Set `cashOutTaxRate: 0` and let terminal handle it

---

## Pattern 9: Time-Limited Campaign

**Use case**: Fundraise for a specific period, then close payments permanently

**Solution**: Deploy with two queued rulesets - active campaign, then paused

### Why This Pattern?

Many projects don't need ongoing payments forever. A time-limited campaign is cleaner:
- Crowdfunds with a deadline
- NFT mints with a defined window
- Grant rounds with cutoff dates
- "Set it and forget it" treasuries

### Configuration

```solidity
// Ruleset 1: Active Campaign
JBRulesetConfig({
    duration: 30 days,              // Campaign length
    weight: 1e18,                   // Token issuance rate
    decayPercent: 0,
    approvalHook: IJBRulesetApprovalHook(address(0)),
    metadata: JBRulesetMetadata({
        // ... normal settings
        pausePay: false,            // Payments ENABLED
    }),
    // ... splits, fund access, etc.
});

// Ruleset 2: Campaign End (queued immediately)
JBRulesetConfig({
    duration: 0,                    // Lasts forever
    weight: 0,                      // No more tokens issued
    decayPercent: 0,
    approvalHook: IJBRulesetApprovalHook(address(0)),
    metadata: JBRulesetMetadata({
        pausePay: true,             // Payments DISABLED
        // Keep cash outs enabled if desired
    }),
    // No payout limits needed - campaign is over
});
```

### Ownership Options

After deployment, the project owner decides:

**Option A: Keep Ownership**
- Can queue new rulesets later (run another campaign)
- Can adjust splits or fund access
- Maintains flexibility

**Option B: Lock Forever**
```solidity
// Transfer ownership to burn address
PROJECTS.transferFrom(
    deployer,
    0x000000000000000000000000000000000000dEaD,
    projectId
);
```
- No one can ever change the rules
- Fully trustless and immutable
- Cannot be undone

### Complete Flow

```
Deploy with 2 rulesets
         │
         ▼
┌─────────────────────────────────────┐
│  Ruleset 1: Active Campaign         │
│  ├── Duration: 30 days              │
│  ├── Payments: enabled              │
│  └── Tokens issued to payers        │
└─────────────────────────────────────┘
         │
         │ (30 days pass automatically)
         ▼
┌─────────────────────────────────────┐
│  Ruleset 2: Campaign Over           │
│  ├── Duration: forever              │
│  ├── Payments: paused               │
│  └── Cash outs still work           │
└─────────────────────────────────────┘
         │
         ▼
   Owner decides:
   ├── Keep ownership → can modify later
   └── Burn ownership → locked forever
```

### When to Use

| Scenario | Good Fit? |
|----------|-----------|
| One-time crowdfund | ✅ |
| NFT mint with deadline | ✅ |
| Grant distribution round | ✅ |
| Ongoing membership/subscription | ❌ Use cycling rulesets |
| Revnet with autonomous issuance | ❌ Use Revnet deployer |

### Key Benefits

1. **Simple** - Just two rulesets, no custom contracts
2. **Clear expectations** - Everyone knows when it ends
3. **Optional immutability** - Lock it or keep flexibility
4. **No ongoing management** - Set and forget

---

## Pattern 10: Terminal Wrapper (Pay Wrapper)

**Use case**: Extend payment functionality without modifying rulesets - especially for revnets where hooks can't be edited

**Solution**: Create an `IJBTerminal` that wraps `JBMultiTerminal`, like Swap Terminal does

### Why This Pattern?

Revnets and locked projects can't modify ruleset data hooks. But you can still add functionality by wrapping the terminal:

| Need | How Wrapper Solves It |
|------|----------------------|
| Dynamic splits at pay time | Parse from metadata, configure before forwarding |
| Pay + distribute atomically | Bundle operations in one tx |
| Token interception | Set beneficiary to wrapper, then stake/forward |
| Referral tracking | Parse referrer from metadata, record on-chain |
| Multi-hop payments | Receive tokens, swap, pay another project |

### Core Architecture

```solidity
contract PayWithSplitsTerminal is IJBTerminal {
    IJBMultiTerminal public immutable MULTI_TERMINAL;
    IJBController public immutable CONTROLLER;

    function pay(
        uint256 projectId,
        address token,
        uint256 amount,
        address beneficiary,
        uint256 minReturnedTokens,
        string calldata memo,
        bytes calldata metadata
    ) external payable returns (uint256 beneficiaryTokenCount) {
        // 1. Parse custom metadata
        (JBSplit[] memory splits, bytes memory innerMetadata) = _parseMetadata(metadata);

        // 2. Configure splits if provided
        if (splits.length > 0) {
            _configureSplits(projectId, splits);
        }

        // 3. Forward to underlying terminal
        beneficiaryTokenCount = MULTI_TERMINAL.pay{value: msg.value}(
            projectId, token, amount, beneficiary,
            minReturnedTokens, memo, innerMetadata
        );

        // 4. Distribute reserved tokens
        CONTROLLER.sendReservedTokensToSplitsOf(projectId);

        return beneficiaryTokenCount;
    }
}
```

### Beneficiary-to-Self Pattern

Intercept tokens by making the wrapper the beneficiary:

```solidity
function payAndStake(uint256 projectId, ..., bytes calldata metadata) external payable {
    (address finalDestination, bytes memory stakingParams) = abi.decode(metadata, (address, bytes));

    // Wrapper receives tokens
    uint256 tokenCount = MULTI_TERMINAL.pay{value: msg.value}(
        projectId, token, amount,
        address(this),  // <-- Beneficiary is wrapper
        minReturnedTokens, "", ""
    );

    // Do something with them
    _stakeTokens(projectToken, tokenCount, finalDestination, stakingParams);
}
```

### Critical Mental Model

```
┌─────────────────────────────────────────────────────────────────┐
│                    WRAPPER IS ADDITIVE                          │
├─────────────────────────────────────────────────────────────────┤
│   Client A ──► PayWrapper ──► JBMultiTerminal                   │
│                (gets special features)                          │
│                                                                 │
│   Client B ─────────────────► JBMultiTerminal                   │
│                (still works!)                                   │
│                                                                 │
│   BOTH ARE VALID. Wrapper cannot block direct access.           │
│   This is a FEATURE. Permissionless = good.                     │
└─────────────────────────────────────────────────────────────────┘
```

**Bad thinking**: "I'll use a wrapper to block payments that don't meet criteria X"

**Good thinking**: "I'll provide enhanced functionality for clients that opt in"

### Comparison with Swap Terminal

Swap Terminal is the canonical example:

```
User pays USDC ──► SwapTerminal ──► Swaps to ETH ──► JBMultiTerminal
```

Your wrapper follows the same architecture with different transformation logic.

### Cash Out Wrappers

The same pattern applies to cash outs. Wrap `cashOutTokensOf` to intercept redeemed funds:

```solidity
/// @notice Cash out with automatic bridging of redeemed funds.
function cashOutAndBridge(
    address holder,
    uint256 projectId,
    uint256 tokenCount,
    address tokenToReclaim,
    uint256 minTokensReclaimed,
    address beneficiary,
    uint256 destChainId,    // Custom: where to bridge
    bytes calldata metadata
) external returns (uint256 reclaimAmount) {
    // 1. Cash out to THIS contract (intercept funds)
    reclaimAmount = MULTI_TERMINAL.cashOutTokensOf(
        holder,
        projectId,
        tokenCount,
        tokenToReclaim,
        minTokensReclaimed,
        address(this),  // <-- Wrapper receives funds
        metadata
    );

    // 2. Bridge the redeemed funds to destination chain
    _bridgeFunds(tokenToReclaim, reclaimAmount, beneficiary, destChainId);

    return reclaimAmount;
}

/// @notice Cash out with automatic swap to different token.
function cashOutAndSwap(
    address holder,
    uint256 projectId,
    uint256 tokenCount,
    address tokenToReclaim,
    uint256 minTokensReclaimed,
    address tokenOut,       // Custom: swap to this token
    uint256 minAmountOut,   // Custom: slippage protection
    address beneficiary,
    bytes calldata metadata
) external returns (uint256 amountOut) {
    // 1. Cash out to this contract
    uint256 reclaimAmount = MULTI_TERMINAL.cashOutTokensOf(
        holder,
        projectId,
        tokenCount,
        tokenToReclaim,
        minTokensReclaimed,
        address(this),
        metadata
    );

    // 2. Swap redeemed tokens
    amountOut = _swap(tokenToReclaim, tokenOut, reclaimAmount, minAmountOut);

    // 3. Send swapped tokens to beneficiary
    _sendFunds(tokenOut, amountOut, beneficiary);

    return amountOut;
}
```

### When to Use

| Scenario | Terminal Wrapper? | Alternative |
|----------|-------------------|-------------|
| **Pay Wrappers** | | |
| Revnet needs new pay-time features | **Yes** | Can't modify hooks |
| Dynamic splits specified by payer | **Yes** | Native splits are static |
| Atomic pay + distribute | **Yes** | Two separate txs |
| Token interception/staking | **Yes** | - |
| **Cash Out Wrappers** | | |
| Cash out + bridge in one tx | **Yes** | Two separate txs |
| Cash out + swap to different token | **Yes** | Manual swap after |
| Cash out + stake redeemed funds | **Yes** | - |
| Cash out + LP deposit | **Yes** | - |
| **Both** | | |
| Simple operations with existing hooks | No | Use MultiTerminal directly |
| Need to block payments/cashouts | **No** | Wrappers can't enforce this |

### Complete Example: Pay-Time Splits Terminal

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {IJBTerminal} from "@bananapus/core/src/interfaces/IJBTerminal.sol";
import {IJBMultiTerminal} from "@bananapus/core/src/interfaces/IJBMultiTerminal.sol";
import {IJBController} from "@bananapus/core/src/interfaces/IJBController.sol";
import {JBSplit} from "@bananapus/core/src/structs/JBSplit.sol";
import {JBSplitGroup} from "@bananapus/core/src/structs/JBSplitGroup.sol";
import {JBConstants} from "@bananapus/core/src/libraries/JBConstants.sol";
import {JBPermissionIds} from "@bananapus/permission-ids/src/JBPermissionIds.sol";
import {IERC20} from "@openzeppelin/contracts/token/ERC20/IERC20.sol";
import {SafeERC20} from "@openzeppelin/contracts/token/ERC20/utils/SafeERC20.sol";

/// @notice Terminal wrapper that allows payers to specify reserved token splits at pay time.
/// @dev Useful for revnets where ruleset hooks can't be modified post-deploy.
/// @dev Follows JBSwapTerminalRegistry pattern with shared _acceptFunds helper.
contract PayWithSplitsTerminal is IJBTerminal {
    using SafeERC20 for IERC20;

    // ═══════════════════════════════════════════════════════════════════════
    // ERRORS
    // ═══════════════════════════════════════════════════════════════════════

    error InvalidSplitTotal();

    // ═══════════════════════════════════════════════════════════════════════
    // CONSTANTS
    // ═══════════════════════════════════════════════════════════════════════

    /// @notice Split group ID for reserved tokens.
    uint256 public constant RESERVED_TOKEN_GROUP = 1;

    /// @notice The underlying terminal this wrapper forwards to.
    IJBMultiTerminal public immutable MULTI_TERMINAL;

    /// @notice The controller for setting splits and distributing reserved tokens.
    IJBController public immutable CONTROLLER;

    // ═══════════════════════════════════════════════════════════════════════
    // CONSTRUCTOR
    // ═══════════════════════════════════════════════════════════════════════

    /// @param _multiTerminal The JBMultiTerminal to wrap.
    /// @param _controller The JBController for this deployment.
    constructor(IJBMultiTerminal _multiTerminal, IJBController _controller) {
        MULTI_TERMINAL = _multiTerminal;
        CONTROLLER = _controller;
    }

    // ═══════════════════════════════════════════════════════════════════════
    // EXTERNAL FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════

    /// @notice Pay a project with optional dynamic splits specified in metadata.
    /// @dev If metadata contains splits, they're applied before payment. Reserved tokens
    ///      are distributed after payment completes.
    /// @param projectId The project to pay.
    /// @param token The token to pay with (JBConstants.NATIVE_TOKEN for ETH).
    /// @param amount The amount to pay (ignored for ETH, uses msg.value).
    /// @param beneficiary Who receives the project tokens.
    /// @param minReturnedTokens Minimum tokens to receive (slippage protection).
    /// @param memo Payment memo.
    /// @param metadata ABI-encoded (JBSplit[] splits, bytes innerMetadata).
    ///        - splits: Reserved token split configuration (empty array to skip)
    ///        - innerMetadata: Passed through to MultiTerminal (for hooks, etc.)
    /// @return beneficiaryTokenCount The number of tokens minted to beneficiary.
    function pay(
        uint256 projectId,
        address token,
        uint256 amount,
        address beneficiary,
        uint256 minReturnedTokens,
        string calldata memo,
        bytes calldata metadata
    ) external payable returns (uint256 beneficiaryTokenCount) {
        bytes memory innerMetadata;

        // Parse and apply splits if metadata provided
        if (metadata.length > 0) {
            JBSplit[] memory splits;
            (splits, innerMetadata) = abi.decode(metadata, (JBSplit[], bytes));

            if (splits.length > 0) {
                _validateAndSetSplits(projectId, splits);
            }
        }

        // Accept funds and get value to forward
        uint256 valueToSend = _acceptFunds(token, amount, address(MULTI_TERMINAL));

        // Forward payment to MultiTerminal
        beneficiaryTokenCount = MULTI_TERMINAL.pay{value: valueToSend}(
            projectId,
            token,
            amount,
            beneficiary,
            minReturnedTokens,
            memo,
            innerMetadata
        );

        // Distribute reserved tokens to the configured splits
        CONTROLLER.sendReservedTokensToSplitsOf(projectId);

        return beneficiaryTokenCount;
    }

    /// @notice Add to a project's balance without receiving tokens.
    /// @dev Pass-through to MultiTerminal.
    function addToBalanceOf(
        uint256 projectId,
        address token,
        uint256 amount,
        bool shouldReturnHeldFees,
        string calldata memo,
        bytes calldata metadata
    ) external payable {
        // Accept funds and get value to forward
        uint256 valueToSend = _acceptFunds(token, amount, address(MULTI_TERMINAL));

        MULTI_TERMINAL.addToBalanceOf{value: valueToSend}(
            projectId,
            token,
            amount,
            shouldReturnHeldFees,
            memo,
            metadata
        );
    }

    /// @notice Check accounting contexts accepted by underlying terminal.
    function accountingContextForTokenOf(
        uint256 projectId,
        address token
    ) external view returns (JBAccountingContext memory) {
        return MULTI_TERMINAL.accountingContextForTokenOf(projectId, token);
    }

    /// @notice Get all accounting contexts for a project.
    function accountingContextsOf(
        uint256 projectId
    ) external view returns (JBAccountingContext[] memory) {
        return MULTI_TERMINAL.accountingContextsOf(projectId);
    }

    /// @notice Get current surplus in a project's terminal.
    function currentSurplusOf(
        uint256 projectId,
        JBAccountingContext[] calldata accountingContexts,
        uint256 decimals,
        uint256 currency
    ) external view returns (uint256) {
        return MULTI_TERMINAL.currentSurplusOf(
            projectId,
            accountingContexts,
            decimals,
            currency
        );
    }

    // ═══════════════════════════════════════════════════════════════════════
    // INTERNAL FUNCTIONS
    // ═══════════════════════════════════════════════════════════════════════

    /// @notice Accept funds from the caller and prepare them for forwarding.
    /// @dev For ERC20s: transfers from sender, approves spender.
    /// @dev For ETH: returns msg.value to forward.
    /// @dev Pattern from JBSwapTerminalRegistry - consolidates token handling.
    /// @param token The token being paid (NATIVE_TOKEN for ETH).
    /// @param amount The amount being paid.
    /// @param spender The address that will spend the tokens (the terminal).
    /// @return valueToSend The ETH value to forward (0 for ERC20s).
    function _acceptFunds(
        address token,
        uint256 amount,
        address spender
    ) internal returns (uint256 valueToSend) {
        if (token == JBConstants.NATIVE_TOKEN) {
            // For ETH, just return msg.value to forward
            return msg.value;
        }

        // For ERC20s: pull tokens from sender
        IERC20(token).safeTransferFrom(msg.sender, address(this), amount);

        // Approve the spender (terminal) to pull tokens
        IERC20(token).forceApprove(spender, amount);

        // No ETH to forward for ERC20 payments
        return 0;
    }

    /// @notice Validate splits sum to 100% and set them on the controller.
    /// @dev This wrapper must have SET_SPLIT_GROUPS permission on the project.
    function _validateAndSetSplits(uint256 projectId, JBSplit[] memory splits) internal {
        // Validate splits sum to 100%
        uint256 total;
        for (uint256 i; i < splits.length; i++) {
            total += splits[i].percent;
        }
        if (total != JBConstants.SPLITS_TOTAL_PERCENT) revert InvalidSplitTotal();

        // Get current ruleset ID
        (JBRuleset memory ruleset,) = CONTROLLER.currentRulesetOf(projectId);

        // Build split group
        JBSplitGroup[] memory groups = new JBSplitGroup[](1);
        groups[0] = JBSplitGroup({
            groupId: RESERVED_TOKEN_GROUP,
            splits: splits
        });

        // Set splits (requires SET_SPLIT_GROUPS permission)
        CONTROLLER.setSplitGroupsOf(projectId, ruleset.id, groups);
    }

    /// @notice Required for receiving ETH refunds from terminal.
    receive() external payable {}
}
```

### Client-Side Usage (TypeScript)

```typescript
import {
  encodeFunctionData,
  encodeAbiParameters,
  parseAbiParameters,
  parseUnits,
  Address
} from 'viem';

const SPLITS_TOTAL_PERCENT = 1_000_000_000n; // 1e9

// Build split configuration
function encodeSplits(recipients: { address: Address; percent: number }[]) {
  // Convert percentages (0-100) to JB format (0-1e9)
  const splits = recipients.map(r => ({
    preferredProjectId: 0n,
    preferredBeneficiary: r.address,
    percent: BigInt(Math.floor(r.percent * 10_000_000)), // 1% = 10_000_000
    lockedUntil: 0n,
    hook: '0x0000000000000000000000000000000000000000' as Address,
  }));

  return splits;
}

// Encode metadata for pay call
function encodePayMetadata(
  splits: ReturnType<typeof encodeSplits>,
  innerMetadata: `0x${string}` = '0x'
) {
  return encodeAbiParameters(
    parseAbiParameters([
      '(uint256 preferredProjectId, address preferredBeneficiary, uint256 percent, uint256 lockedUntil, address hook)[]',
      'bytes'
    ]),
    [splits, innerMetadata]
  );
}

// Example: Pay with dynamic splits
async function payWithSplits(
  walletClient: WalletClient,
  wrapperAddress: Address,
  projectId: bigint,
  paymentAmount: bigint,
  recipients: { address: Address; percent: number }[]
) {
  const splits = encodeSplits(recipients);
  const metadata = encodePayMetadata(splits);

  const NATIVE_TOKEN = '0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE';

  const hash = await walletClient.writeContract({
    address: wrapperAddress,
    abi: PAY_WITH_SPLITS_ABI,
    functionName: 'pay',
    args: [
      projectId,
      NATIVE_TOKEN,
      paymentAmount,
      walletClient.account.address, // beneficiary
      0n, // minReturnedTokens
      'Payment with custom splits',
      metadata
    ],
    value: paymentAmount
  });

  return hash;
}

// Usage
await payWithSplits(
  walletClient,
  '0x...wrapper',
  3n, // projectId
  parseUnits('1', 18), // 1 ETH
  [
    { address: '0xaaa...', percent: 50 }, // 50% to address A
    { address: '0xbbb...', percent: 30 }, // 30% to address B
    { address: '0xccc...', percent: 20 }, // 20% to address C
  ]
);
```

### Deployment & Permissions

```solidity
// Deploy the wrapper
PayWithSplitsTerminal wrapper = new PayWithSplitsTerminal(
    IJBMultiTerminal(MULTI_TERMINAL_ADDRESS),
    IJBController(CONTROLLER_ADDRESS)
);

// Grant SET_SPLIT_GROUPS permission to wrapper
// (Must be called by project owner or someone with SET_PERMISSIONS)
JBPermissionsData[] memory permissions = new JBPermissionsData[](1);
permissions[0] = JBPermissionsData({
    operator: address(wrapper),
    projectId: PROJECT_ID,
    permissionIds: _asSingletonArray(JBPermissionIds.SET_SPLIT_GROUPS)
});

PERMISSIONS.setPermissionsFor(projectOwner, permissions);
```

### Key Notes

- Wrapper must be granted permissions if setting splits
- Multiple wrappers can exist for different purposes - they don't conflict
- Wrappers can be chained: WrapperA → WrapperB → MultiTerminal
- For revnets: often the ONLY way to add functionality post-deploy
- Validate metadata carefully - parsing adds attack surface

---

## Pattern 11: Yield-Generating Hook (Aave Integration)

**Use case**: Deposit contributions to yield protocols (Aave, Compound, etc.), route yield to project balance while allowing principal cash-outs

**Solution**: Combined pay/cash-out hook that deposits to Aave, tracks principal separately from yield

### Why This Pattern?

Create "YeeHaw" style funding where:
- Investor contributions earn yield via DeFi
- Investors can always cash out their principal
- Yield flows to project balance for team operations
- Clear separation between protected principal and operational yield

### Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  Payment Flow                                                    │
│  User pays → Hook deposits to Aave → Principal tracked           │
│                                                                  │
│  Yield Flow                                                      │
│  Aave earns yield → Hook withdraws → addToBalanceOf()           │
│                     → Appears in project balance                 │
│                     → Team uses sendPayoutsOf()                  │
│                                                                  │
│  Cash Out Flow                                                   │
│  User cashes out → Hook withdraws from Aave → Direct to user    │
│                    (bypasses terminal, separate from yield)      │
└─────────────────────────────────────────────────────────────────┘
```

### Core Hook Structure

```solidity
contract YieldHook is IJBPayHook, IJBCashOutHook, IJBRulesetDataHook {
    IPool public immutable AAVE_POOL;
    IJBTerminal public immutable TERMINAL;

    mapping(uint256 projectId => uint256) public principalDeposited;
    mapping(uint256 projectId => uint256) public principalWithdrawn;
    mapping(uint256 projectId => uint256) public yieldWithdrawn;

    struct ProjectConfig {
        address principalToken;    // USDC, ETH, etc.
        address aToken;           // Corresponding aToken
        uint256 yieldThreshold;   // Min yield before transfer
        bool active;
    }
}
```

### Data Hook: Route Payments to Hook

```solidity
function beforePayRecordedWith(
    JBBeforePayRecordedContext calldata context
) external view override returns (
    uint256 weight,
    JBPayHookSpecification[] memory hookSpecifications
) {
    weight = context.weight;

    // Forward ALL payment funds to this hook for Aave deposit
    hookSpecifications = new JBPayHookSpecification[](1);
    hookSpecifications[0] = JBPayHookSpecification({
        hook: IJBPayHook(address(this)),
        amount: context.amount.value,  // Must be explicit, not 0
        metadata: ""
    });
}
```

### Pay Hook: Deposit to Aave

```solidity
function afterPayRecordedWith(
    JBAfterPayRecordedContext calldata context
) external payable override {
    ProjectConfig storage config = projectConfigs[context.projectId];
    uint256 amount = context.forwardedAmount.value;

    // Deposit to Aave
    IERC20(config.principalToken).forceApprove(address(AAVE_POOL), amount);
    AAVE_POOL.supply(config.principalToken, amount, address(this), 0);

    // Track principal
    principalDeposited[context.projectId] += amount;

    // Check if yield should be transferred
    _maybeTransferYield(context.projectId);
}
```

### Cash Out Hook: Principal Withdrawal

```solidity
function beforeCashOutRecordedWith(
    JBBeforeCashOutRecordedContext calldata context
) external view override returns (
    uint256 cashOutTaxRate,
    uint256 cashOutCount,
    uint256 totalSupply,
    JBCashOutHookSpecification[] memory hookSpecifications
) {
    // Calculate user's share of principal
    uint256 availablePrincipal = principalDeposited[context.projectId]
                                - principalWithdrawn[context.projectId];
    uint256 userShare = (availablePrincipal * context.cashOutCount) / context.totalSupply;

    cashOutTaxRate = 0;  // No tax on principal
    cashOutCount = context.cashOutCount;
    totalSupply = context.totalSupply;

    // Route to this hook for Aave withdrawal
    hookSpecifications = new JBCashOutHookSpecification[](1);
    hookSpecifications[0] = JBCashOutHookSpecification({
        hook: IJBCashOutHook(address(this)),
        amount: userShare,
        metadata: ""
    });
}

function afterCashOutRecordedWith(
    JBAfterCashOutRecordedContext calldata context
) external payable override {
    ProjectConfig storage config = projectConfigs[context.projectId];
    uint256 amount = context.forwardedAmount.value;

    // Withdraw principal from Aave directly to user
    AAVE_POOL.withdraw(config.principalToken, amount, context.beneficiary);
    principalWithdrawn[context.projectId] += amount;
}
```

### Yield Management: Route to Project Balance

```solidity
function _maybeTransferYield(uint256 projectId) internal {
    ProjectConfig storage config = projectConfigs[projectId];
    uint256 availableYield = _calculateAvailableYield(projectId);

    if (availableYield >= config.yieldThreshold) {
        // Withdraw yield from Aave to this contract
        uint256 withdrawn = AAVE_POOL.withdraw(
            config.principalToken,
            availableYield,
            address(this)
        );

        // Approve terminal
        IERC20(config.principalToken).forceApprove(address(TERMINAL), withdrawn);

        // Add to project balance (team can then use sendPayoutsOf)
        TERMINAL.addToBalanceOf(
            projectId,
            config.principalToken,
            withdrawn,
            false,  // shouldReturnHeldFees
            "",     // memo
            ""      // metadata
        );

        yieldWithdrawn[projectId] += withdrawn;
    }
}

function _calculateAvailableYield(uint256 projectId) internal view returns (uint256) {
    ProjectConfig storage config = projectConfigs[projectId];
    uint256 totalBalance = IERC20(config.aToken).balanceOf(address(this));
    uint256 principalRemaining = principalDeposited[projectId] - principalWithdrawn[projectId];

    if (totalBalance > principalRemaining + yieldWithdrawn[projectId]) {
        return totalBalance - principalRemaining - yieldWithdrawn[projectId];
    }
    return 0;
}
```

### Project Configuration

```solidity
// Ruleset must enable data hooks
JBRulesetMetadata({
    useDataHookForPay: true,      // Enable beforePay/afterPay
    useDataHookForCashOut: true,  // Enable beforeCashOut/afterCashOut
    dataHook: address(yieldHook), // Your hook address
    // ...
});
```

### When to Use

| Scenario | Fits Pattern? |
|----------|---------------|
| Yield-backed funding | ✅ |
| Aave/Compound integration | ✅ |
| Principal-protected investing | ✅ |
| Staking rewards integration | ✅ (adapt for staking protocol) |
| Standard fundraising | ❌ Use native terminals |
| NFT-based funding | ❌ Use 721 hook |

### Key Implementation Notes

1. **amount in JBPayHookSpecification**: Must be `context.amount.value` to forward funds, not 0
2. **Yield routing**: Use `addToBalanceOf()` to add yield to project balance
3. **Principal tracking**: Separate tracking for deposits vs withdrawals
4. **Emergency fallback**: Include direct withdrawal function for emergencies
5. **Gas optimization**: Use yield threshold to batch transfers

### Reference

- YeeHaw concept: Yield-backed crowdfunding
- Uses pattern from jb-yield-to-balance-pattern skill

---

## Reference Implementations

- **Vesting + NFT**: Drip x Juicebox (see `/jb-project` for deployment script)
- **Autonomous Treasury**: Revnet (`revnet-core-v5`)
- **NFT Rewards**: Any project using `JB721TiersHookProjectDeployer`
- **Custom NFT Content**: [banny-retail-v5](https://github.com/mejango/banny-retail-v5) - composable SVG NFTs with outfit decoration
- **Prediction Games**: [defifa-collection-deployer-v5](https://github.com/BallKidz/defifa-collection-deployer-v5) - dynamic cash out weights with on-chain governance
- **Yield-Generating Hook**: YeeHaw concept - Aave integration for yield-backed funding

## Related Skills

- `/jb-simplify` - Checklist to reduce custom code
- `/jb-project` - Project deployment and configuration
- `/jb-ruleset` - Ruleset configuration details
- `/jb-v5-impl` - Deep implementation mechanics
- `/jb-terminal-wrapper` - Full terminal wrapper implementation details

### jb-pay-hook/SKILL.md

---
name: jb-pay-hook
description: Generate custom Juicebox V5 pay hooks from natural language specifications. Creates Solidity contracts implementing IJBPayHook and/or IJBRulesetDataHook with Foundry tests. First evaluates if off-the-shelf solutions (buyback hook, 721 hook, Revnet) fit the use case.
---

# Juicebox V5 Pay Hook Generator

Generate custom pay hooks for Juicebox V5 projects based on natural language specifications.

## Before Writing Custom Code

**Always evaluate if an off-the-shelf solution fits the user's needs:**

| User Need | Recommended Solution |
|-----------|---------------------|
| Token buybacks via Uniswap | Deploy **nana-buyback-hook-v5** directly |
| Tiered NFT rewards on payment | Deploy **nana-721-hook-v5** directly |
| Autonomous tokenized treasury | Deploy a **Revnet** via revnet-core-v5 |
| Revnet with NFT tiers | Use **Tiered721RevnetDeployer** |
| Revnet with custom pay hooks | Use **PayHookRevnetDeployer** |

If off-the-shelf solutions fit, guide the user to deploy them instead of generating custom code.

## V5 Pay Hook Architecture

Pay hooks in V5 follow a two-stage pattern:

### Stage 1: Data Hook (beforePayRecordedWith)
- Receives payment info before recording
- Returns adjusted weight and hook specifications
- Implements `IJBRulesetDataHook`

### Stage 2: Pay Hook (afterPayRecordedWith)
- Executes after payment is recorded
- Receives forwarded funds and context
- Implements `IJBPayHook`

A contract can implement both interfaces (like the buyback hook) or just the pay hook.

## JBAfterPayRecordedContext Fields

```solidity
struct JBAfterPayRecordedContext {
    address payer;                  // Payment originator
    uint256 projectId;              // Project being paid
    uint256 rulesetId;              // Current ruleset ID
    JBTokenAmount amount;           // Payment amount
    JBTokenAmount forwardedAmount;  // Amount forwarded to hook
    uint256 weight;                 // Token minting weight
    uint256 newlyIssuedTokenCount;  // Tokens minted
    address beneficiary;            // Token recipient
    bytes hookMetadata;             // Data from data hook
    bytes payerMetadata;            // Data from payer
}
```

## Design Patterns

### Simple Pay Hook (afterPayRecordedWith only)
Use when you only need to execute logic after payment without modifying minting behavior.

```solidity
contract SimplePayHook is IJBPayHook, ERC165 {
    function afterPayRecordedWith(JBAfterPayRecordedContext calldata context) external payable {
        // Validate caller is a project terminal
        // Execute custom logic
    }

    function supportsInterface(bytes4 interfaceId) public view override returns (bool) {
        return interfaceId == type(IJBPayHook).interfaceId || super.supportsInterface(interfaceId);
    }
}
```

### Data Hook + Pay Hook (full control)
Use when you need to modify weight, intercept funds, or control hook routing.

```solidity
contract FullPayHook is IJBRulesetDataHook, IJBPayHook, ERC165 {
    function beforePayRecordedWith(JBBeforePayRecordedContext calldata context)
        external view returns (uint256 weight, JBPayHookSpecification[] memory hookSpecifications)
    {
        // Analyze payment, determine routing
        // Return weight and hook specs
    }

    function afterPayRecordedWith(JBAfterPayRecordedContext calldata context) external payable {
        // Execute with forwarded funds
    }

    function beforeCashOutRecordedWith(JBBeforeCashOutRecordedContext calldata context)
        external view returns (uint256, uint256, uint256, JBCashOutHookSpecification[] memory)
    {
        // Pass through if not handling cash outs
        return (context.ruleset.cashOutTaxRate, context.cashOutCount, context.totalSupply, new JBCashOutHookSpecification[](0));
    }

    function hasMintPermissionFor(uint256) external pure returns (bool) {
        return false; // Only true if hook needs to mint
    }
}
```

### Contract-as-Owner Pattern
Use when the project needs to be autonomous with structured rules and delegated permissions.

Reference: **revnet-core-v5** (REVDeployer)
- Contract owns the Juicebox project NFT
- Implements hooks and controls project configuration
- Delegates authority via JBPermissions

## Generation Guidelines

1. **Ask clarifying questions** about the desired behavior
2. **Evaluate off-the-shelf options** first
3. **Choose the simplest pattern** that meets requirements
4. **Include terminal validation** in afterPayRecordedWith
5. **Generate Foundry tests** with fork testing against deployed contracts
6. **Use correct V5 terminology** (ruleset, cash out, weight, reserved rate)

## Example Prompts

- "Create a pay hook that mints a custom ERC20 token proportional to payments"
- "I want to reward payers with points based on payment amount"
- "Build a hook that routes 10% of payments to a charity address"
- "Create an autonomous project that caps individual payment amounts"

## Reference Implementations

- **nana-buyback-hook-v5**: https://github.com/Bananapus/nana-buyback-hook-v5
- **nana-721-hook-v5**: https://github.com/Bananapus/nana-721-hook-v5
- **revnet-core-v5**: https://github.com/rev-net/revnet-core-v5

## Output Format

Generate:
1. Main contract in `src/`
2. Interface in `src/interfaces/` if needed
3. Test file in `test/`
4. Deployment script in `script/` if requested

Use Foundry project structure with forge-std.

### jb-permit2-metadata/SKILL.md

---
name: jb-permit2-metadata
description: Encode metadata for Juicebox V5 terminal payments using JBMetadataResolver. Covers Permit2 gasless ERC20 payments, 721 hook tier selection, and combining multiple metadata types. Use when seeing AllowanceExpired errors, metadata extraction returns zeros, specifying NFT tiers to mint, or Tenderly shows exists false at getDataFor call.
---

# JBMetadataResolver: Pay Metadata Encoding

## Overview

Juicebox V5 uses `JBMetadataResolver` to pass structured data through the `metadata` parameter of `pay()`, `addToBalance()`, and other terminal functions. Multiple extensions (Permit2, 721 hook, buyback hook, etc.) can read their specific data from a single metadata blob using a lookup table format.

**Key concept**: Each extension has a unique 4-byte ID. The metadata contains a lookup table mapping IDs to data offsets, allowing each extension to find its data without knowing about other extensions.

## When to Use This Skill

- Implementing gasless ERC20 payments via Permit2 (single-transaction UX)
- Specifying which NFT tiers to mint when paying a 721 hook project
- Seeing "AllowanceExpired" error from Permit2 contract
- Tenderly shows `exists: false` or all-zeros at `getDataFor` call
- Combining multiple metadata types in one payment (e.g., Permit2 + tier selection)

## Critical Rule: Use the Official Library

**ALWAYS use `juicebox-metadata-helper` for metadata construction.** Manual construction has subtle bugs:

```bash
npm install juicebox-metadata-helper
```

The library handles:
- Correct offset calculation (in words, not bytes)
- Proper padding to 32-byte boundaries
- Lookup table format matching JBMetadataResolver exactly

---

## Metadata Type 1: Permit2 (Gasless ERC20 Payments)

Permit2 allows single-transaction ERC20 payments without separate approve transactions.

### Swap Terminal Registries

Two swap terminal registries exist, deployed at the same address on all chains:

| Registry | Address | TOKEN_OUT | Purpose |
|----------|---------|-----------|---------|
| **JBSwapTerminalRegistry** | `0x60b4f5595ee509c4c22921c7b7999f1616e6a4f6` | NATIVE_TOKEN (ETH) | Swaps incoming tokens → ETH |
| **JBSwapTerminalUSDCRegistry** | `0x1ce40d201cdec791de05810d17aaf501be167422` | USDC | Swaps incoming tokens → USDC |

**Choose based on what the project should RECEIVE** after the swap, not what the user pays with.

### Step 1: Compute the Permit2 Metadata ID

**CRITICAL**: Use ethers.js for ID computation. Viem's byte handling can have subtle issues with the XOR operation.

```typescript
import { ethers } from 'ethers'
import type { Address } from 'viem'

function computePermit2MetadataId(terminalAddress: Address): string {
  // Use ethers to match Solidity's bytes20 XOR exactly
  const purposeHash = ethers.utils.keccak256(ethers.utils.toUtf8Bytes('permit2'))

  // Get first 20 bytes of hash (40 hex chars after 0x)
  const purposeBytes20 = purposeHash.slice(0, 42)

  // Terminal address is already 20 bytes
  const terminalBytes20 = terminalAddress.toLowerCase()

  // XOR as BigNumbers - matches Solidity's bytes20 ^ bytes20
  const purposeBN = ethers.BigNumber.from(purposeBytes20)
  const terminalBN = ethers.BigNumber.from(terminalBytes20)
  const xorResult = purposeBN.xor(terminalBN)

  // Get first 4 bytes (8 hex chars) - matches Solidity's bytes4(...)
  return xorResult.toHexString().slice(0, 10)
}
```

### Step 2: Encode JBSingleAllowance Struct

**CRITICAL: Must encode as a TUPLE, not individual parameters!**

```typescript
import { encodeAbiParameters, type Hex } from 'viem'

function encodeJBSingleAllowance(
  sigDeadline: bigint,
  amount: bigint,
  expiration: number,
  nonce: number,
  signature: Hex
): Hex {
  // MUST use tuple encoding to match abi.encode(struct) in Solidity
  return encodeAbiParameters(
    [{
      type: 'tuple',
      components: [
        { name: 'sigDeadline', type: 'uint256' },
        { name: 'amount', type: 'uint160' },
        { name: 'expiration', type: 'uint48' },
        { name: 'nonce', type: 'uint48' },
        { name: 'signature', type: 'bytes' },
      ]
    }],
    [{
      sigDeadline,
      amount,
      expiration: BigInt(expiration),
      nonce: BigInt(nonce),
      signature,
    }]
  )
}
```

### Step 3: Build Permit2 Metadata

```typescript
import createMetadata from 'juicebox-metadata-helper'
import type { Hex, Address } from 'viem'

function buildPermit2Metadata(allowanceData: Hex, terminalAddress: Address): Hex {
  const permit2Id = computePermit2MetadataId(terminalAddress)

  // Pad allowance data to 32-byte boundary (required by the library)
  const dataLen = (allowanceData.length - 2) / 2
  const paddedLen = Math.ceil(dataLen / 32) * 32
  const paddedData = ('0x' + allowanceData.slice(2).padEnd(paddedLen * 2, '0')) as Hex

  // Use the official library
  return createMetadata([permit2Id], [paddedData]) as Hex
}
```

### Step 4: Sign the Permit2 Message

```typescript
const PERMIT2_ADDRESS = '0x000000000022D473030F116dDEE9F6B43aC78BA3'

const PERMIT2_TYPES = {
  PermitSingle: [
    { name: 'details', type: 'PermitDetails' },
    { name: 'spender', type: 'address' },
    { name: 'sigDeadline', type: 'uint256' },
  ],
  PermitDetails: [
    { name: 'token', type: 'address' },
    { name: 'amount', type: 'uint160' },
    { name: 'expiration', type: 'uint48' },
    { name: 'nonce', type: 'uint48' },
  ],
}

// Get current nonce from Permit2
const [, , currentNonce] = await publicClient.readContract({
  address: PERMIT2_ADDRESS,
  abi: permit2AllowanceAbi,
  functionName: 'allowance',
  args: [userAddress, tokenAddress, terminalAddress],
})

const nowSeconds = Math.floor(Date.now() / 1000)
const expiration = nowSeconds + 30 * 24 * 60 * 60  // 30 days
const sigDeadline = BigInt(nowSeconds + 30 * 60)   // 30 minutes

const signature = await walletClient.signTypedData({
  domain: {
    name: 'Permit2',
    chainId: chainId,
    verifyingContract: PERMIT2_ADDRESS,
  },
  types: PERMIT2_TYPES,
  primaryType: 'PermitSingle',
  message: {
    details: {
      token: tokenAddress,
      amount: paymentAmount,
      expiration: expiration,
      nonce: Number(currentNonce),
    },
    spender: terminalAddress,  // The terminal that will call permit2
    sigDeadline: sigDeadline,
  },
})
```

### Complete Permit2 Payment Flow

```typescript
// 1. Ensure token is approved to Permit2 (one-time)
const tokenToPermit2Allowance = await publicClient.readContract({
  address: tokenAddress,
  abi: erc20Abi,
  functionName: 'allowance',
  args: [userAddress, PERMIT2_ADDRESS],
})

if (tokenToPermit2Allowance < amount) {
  // Approve max to Permit2 (one-time unlimited approval)
  await walletClient.writeContract({
    address: tokenAddress,
    abi: erc20Abi,
    functionName: 'approve',
    args: [PERMIT2_ADDRESS, maxUint256],
  })
}

// 2. Get terminal address
const terminalAddress = await publicClient.readContract({
  address: JB_DIRECTORY,
  abi: directoryAbi,
  functionName: 'primaryTerminalOf',
  args: [projectId, tokenAddress],
})

// 3. Sign permit and build metadata
const signature = await walletClient.signTypedData(...)
const allowanceData = encodeJBSingleAllowance(sigDeadline, amount, expiration, nonce, signature)
const metadata = buildPermit2Metadata(allowanceData, terminalAddress)

// 4. Call pay with metadata - single transaction!
await walletClient.writeContract({
  address: terminalAddress,
  abi: terminalAbi,
  functionName: 'pay',
  args: [projectId, tokenAddress, amount, beneficiary, 0n, memo, metadata],
})
```

---

## Metadata Type 2: 721 Hook (NFT Tier Selection)

When paying a project with a 721 hook, you can specify which NFT tiers to mint.

### The 721 Hook Metadata ID

Unlike Permit2, the 721 hook ID is NOT XOR'd with the contract address. It's a static ID:

```typescript
import { ethers } from 'ethers'

// Static ID - same for all 721 hooks
const JB721_HOOK_ID = '0x' + ethers.utils.keccak256(
  ethers.utils.toUtf8Bytes('JB721TiersHook')
).slice(2, 10) // First 4 bytes
```

### 721 Hook Data Format

The data payload is:
1. `allowOverspending` (bool) - If true, excess payment beyond tier prices goes to token minting
2. `tierIds` (uint16[]) - Array of tier IDs to mint

```typescript
import { encodeAbiParameters, type Hex } from 'viem'

function encode721HookData(
  allowOverspending: boolean,
  tierIds: number[]
): Hex {
  return encodeAbiParameters(
    [
      { type: 'bool' },
      { type: 'uint16[]' }
    ],
    [
      allowOverspending,
      tierIds.map(id => id)  // uint16[] of tier IDs
    ]
  )
}
```

### Build 721 Hook Metadata

```typescript
import createMetadata from 'juicebox-metadata-helper'
import { ethers } from 'ethers'

function build721HookMetadata(allowOverspending: boolean, tierIds: number[]): Hex {
  // Compute the static 721 hook ID
  const hookId = '0x' + ethers.utils.keccak256(
    ethers.utils.toUtf8Bytes('JB721TiersHook')
  ).slice(2, 10)

  // Encode the data
  const data = encode721HookData(allowOverspending, tierIds)

  // Pad to 32-byte boundary
  const dataLen = (data.length - 2) / 2
  const paddedLen = Math.ceil(dataLen / 32) * 32
  const paddedData = ('0x' + data.slice(2).padEnd(paddedLen * 2, '0')) as Hex

  return createMetadata([hookId], [paddedData]) as Hex
}
```

### Example: Mint Specific NFT Tiers

```typescript
import { parseEther } from 'viem'

// Mint tier 1 and tier 3, allow overspending
const metadata = build721HookMetadata(true, [1, 3])

await walletClient.writeContract({
  address: terminalAddress,
  abi: terminalAbi,
  functionName: 'pay',
  args: [
    projectId,
    '0x0000000000000000000000000000000000000000',  // ETH (native token)
    parseEther('0.5'),              // Amount
    beneficiary,
    0n,                             // minReturnedTokens
    'Minting tiers 1 and 3',
    metadata
  ],
  value: parseEther('0.5'),
})
```

### allowOverspending Explained

| `allowOverspending` | Behavior |
|---------------------|----------|
| `true` | Payment exceeding tier prices mints project tokens |
| `false` | Reverts if payment doesn't exactly match tier prices |

Example: If tier 1 costs 0.1 ETH and you pay 0.5 ETH with `allowOverspending: true`:
- You receive 1 NFT from tier 1
- Remaining 0.4 ETH mints project tokens

---

## Combining Multiple Metadata Types

You can include both Permit2 AND 721 hook data in a single payment!

```typescript
import createMetadata from 'juicebox-metadata-helper'

function buildCombinedMetadata(
  terminalAddress: Address,
  permit2AllowanceData: Hex,
  tierIds: number[],
  allowOverspending: boolean
): Hex {
  // Permit2 ID (XOR'd with terminal)
  const permit2Id = computePermit2MetadataId(terminalAddress)

  // 721 Hook ID (static)
  const hookId = '0x' + ethers.utils.keccak256(
    ethers.utils.toUtf8Bytes('JB721TiersHook')
  ).slice(2, 10)

  // Encode both data payloads
  const permit2Data = padTo32Bytes(permit2AllowanceData)
  const hookData = padTo32Bytes(encode721HookData(allowOverspending, tierIds))

  // Combine with library - handles lookup table automatically
  return createMetadata(
    [permit2Id, hookId],
    [permit2Data, hookData]
  ) as Hex
}

// Helper
function padTo32Bytes(data: Hex): Hex {
  const dataLen = (data.length - 2) / 2
  const paddedLen = Math.ceil(dataLen / 32) * 32
  return ('0x' + data.slice(2).padEnd(paddedLen * 2, '0')) as Hex
}
```

### Example: Pay with USDC + Mint NFT Tier

```typescript
// Pay with USDC via Permit2 AND mint tier 2
const permit2Data = encodeJBSingleAllowance(sigDeadline, amount, expiration, nonce, signature)
const metadata = buildCombinedMetadata(
  terminalAddress,
  permit2Data,
  [2],      // Mint tier 2
  true      // Allow overspending
)

await walletClient.writeContract({
  address: terminalAddress,
  abi: terminalAbi,
  functionName: 'pay',
  args: [projectId, usdcAddress, amount, beneficiary, 0n, memo, metadata],
})
```

---

## Debugging Guide

### `exists: false` in Tenderly trace

**Problem**: The metadata ID is not being found in the lookup table.

**For Permit2**:
1. Verify you're using ethers.js for ID computation (not viem byte arrays)
2. Verify the terminal address matches what `primaryTerminalOf` returns
3. Log both the computed ID and compare with what the contract expects

**For 721 Hook**:
1. Verify you're using `keccak256("JB721TiersHook")` not something else
2. Check that the hook is actually deployed for this project

### `exists: true` but decoded values are zeros or shifted

**Problem**: The metadata format is incorrect - data is in the wrong position.

**Solution**:
1. Use `juicebox-metadata-helper` library instead of manual construction
2. Ensure data is padded to 32-byte boundaries before passing to library
3. Check that offset is in WORDS (not bytes)

### Decoded sigDeadline shows wrong value (e.g., 288)

**Problem**: The contract is reading the data length instead of the actual data.

**Solution**: This indicates the offset or format is wrong. Use the library.

### Error: "Called function does not exist in the contract" on abi.decode

**Problem**: JBSingleAllowance is encoded as individual parameters instead of as a tuple.

**Solution**: Use explicit tuple encoding:
```typescript
encodeAbiParameters(
  [{ type: 'tuple', components: [...] }],  // NOT individual types
  [{ sigDeadline, amount, ... }]           // Pass as object
)
```

### 721 Hook: No NFTs minted despite correct metadata

**Check**:
1. Payment amount covers tier price(s)
2. Tier has remaining supply (`remainingSupply > 0`)
3. Tier is not paused
4. Project has 721 hook configured as data hook

---

## Common Mistakes

### Permit2
1. **Individual parameters instead of tuple**: MUST encode JBSingleAllowance as a tuple type
2. **Manual metadata construction**: Has subtle bugs. ALWAYS use `juicebox-metadata-helper`
3. **Viem for ID computation**: Use ethers.js BigNumber.xor() instead
4. **Wrong terminal address**: Must use the terminal from `primaryTerminalOf`
5. **Offset in bytes instead of words**: The offset is in 32-byte words
6. **Missing padding**: Data must be padded to 32-byte boundaries
7. **Wrong spender**: Permit2 spender must be the terminal address

### 721 Hook
1. **Using XOR for hook ID**: 721 hook uses a static ID, not XOR'd with address
2. **Wrong tier ID type**: Must be uint16[], not uint256[]
3. **Missing allowOverspending field**: Both fields are required
4. **Insufficient payment**: Must cover total tier prices unless allowOverspending is true

---

## Verification

### Check metadata ID matches

**Permit2**: Terminal uses `JBMetadataResolver.getId("permit2")` which XORs with `address(this)`

**721 Hook**: Uses `bytes4(keccak256("JB721TiersHook"))` - static, no XOR

### In Tenderly trace

- `getDataFor()` should return `(true, <non-zero-data>)`
- If `exists: false`, ID computation is wrong
- If `exists: true` but data is wrong, format is wrong (use the library!)

---

## References

- [JBMetadataResolver.sol](https://github.com/Bananapus/nana-core-v5/blob/main/src/libraries/JBMetadataResolver.sol)
- [JBSingleAllowance.sol](https://github.com/Bananapus/nana-core-v5/blob/main/src/structs/JBSingleAllowance.sol)
- [JB721TiersHook.sol](https://github.com/Bananapus/nana-721-hook/blob/main/src/JB721TiersHook.sol)
- [TestPermit2Terminal5_1.sol](https://github.com/Bananapus/nana-core-v5/blob/main/test/TestPermit2Terminal5_1.sol)
- [Permit2 AllowanceTransfer](https://github.com/Uniswap/permit2)
- [juicebox-metadata-helper](https://www.npmjs.com/package/juicebox-metadata-helper)

### jb-project/SKILL.md

---
name: jb-project
description: Create and configure Juicebox V5 projects. Generate deployment scripts for launching projects with rulesets, terminals, and splits using JBController. Also helps with project ownership transfer and metadata updates.
---

# Juicebox V5 Project Management

Create and manage Juicebox V5 projects including deployment, configuration, and ownership.

## Project Identity

**A Juicebox project is uniquely identified by: `projectId + chainId + version`**

This matters because:
- **V4 and V5 are different protocols.** Project #64 on V4 is NOT the same as Project #64 on V5, even on the same chain.
- **Project IDs cannot be coordinated across chains.** Each chain assigns the next available ID independently. If you deploy to Ethereum you might get project #42, and deploying to Optimism might give you project #17.
- **Suckers link projects across chains.** To create an "omnichain project," you deploy separate projects on each chain (with different IDs) and connect them using Suckers. This enables token bridging while maintaining treasury backing.
- When referencing a project, always specify the version and chain to avoid confusion.

## V5.1 Contract Update (Dec 2025)

**Only JBRulesets has a code change** (one-line approval hook fix). Other contracts were redeployed due to dependency chains (JBTerminalStore→JBMultiTerminal, JB721TiersHook→JB721TiersHookDeployer→JBOmnichainDeployer).

| Deploying... | Use These Contracts |
|--------------|---------------------|
| New project | **V5.1** (JBController5_1, JBMultiTerminal5_1, etc.) |
| Revnet | **V5.0** (REVDeployer uses V5.0 JBController) |

**Do not mix V5.0 and V5.1 contracts** - use one complete set or the other.

See `references/v5-addresses.md` or `shared/chain-config.json` for addresses.

## Before Writing Custom Code

**Always check if native mechanics can achieve your goal:**

| User Need | Recommended Solution |
|-----------|---------------------|
| Autonomous tokenized treasury | Deploy a **Revnet** via revnet-core-v5 |
| Project with structured rules and no EOA owner | Use contract-as-owner pattern |
| Simple fundraising project | Use this skill to generate deployment |
| Vesting/time-locked distributions | Use **payout limits + cycling rulesets** (no custom contracts) |
| NFT-gated treasury | Use **nana-721-hook-v5** with native cash outs |
| Governance-minimal/immutable | Transfer ownership to **burn address** after setup |
| One-time treasury access | Use **surplus allowance** (doesn't reset each cycle) |
| Custom token mechanics | Use **custom ERC20** via `setTokenFor()` |

**See `/jb-patterns` for detailed examples of these patterns.**
**See `/jb-simplify` for a checklist to reduce custom code.**

## Project Creation Overview

Projects are created through `JBController.launchProjectFor()` which:
1. Creates a new project NFT via JBProjects
2. Sets the controller for the project
3. Configures the first ruleset
4. Sets up terminal configurations

## Core Functions

### Launch a Project

```solidity
function launchProjectFor(
    address owner,                              // Project owner (receives NFT)
    string calldata projectUri,                 // IPFS metadata URI
    JBRulesetConfig[] calldata rulesetConfigs,  // Initial ruleset(s)
    JBTerminalConfig[] calldata terminalConfigs, // Terminal setup
    string calldata memo                        // Launch memo
) external returns (uint256 projectId);
```

### Project Metadata (projectUri)

The `projectUri` should point to a JSON file (typically on IPFS) with:

```json
{
  "name": "Project Name",
  "description": "Project description",
  "logoUri": "ipfs://...",
  "infoUri": "https://...",
  "twitter": "@handle",
  "discord": "https://discord.gg/...",
  "telegram": "https://t.me/..."
}
```

## Configuration Structs

### JBRulesetConfig

```solidity
struct JBRulesetConfig {
    uint256 mustStartAtOrAfter;     // Earliest start time (0 = now)
    uint256 duration;               // Duration in seconds (0 = indefinite)
    uint256 weight;                 // Token minting weight (18 decimals)
    uint256 weightCutPercent;       // Weight cut per cycle (0-1000000000)
    IJBRulesetApprovalHook approvalHook;  // Approval hook (e.g., JBDeadline)
    JBRulesetMetadata metadata;     // Ruleset settings
    JBSplitGroup[] splitGroups;     // Payout and reserved splits
    JBFundAccessLimitGroup[] fundAccessLimitGroups;  // Payout limits
}
```

### JBTerminalConfig

```solidity
struct JBTerminalConfig {
    IJBTerminal terminal;                   // Terminal contract
    JBAccountingContext[] accountingContexts;  // Accepted tokens
}
```

### JBAccountingContext

```solidity
struct JBAccountingContext {
    address token;          // Token address (address(0) for native)
    uint8 decimals;         // Token decimals
    uint32 currency;        // Currency ID for accounting
}
```

## Deployment Script Example

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {Script} from "forge-std/Script.sol";
import {IJBController} from "@bananapus/core/src/interfaces/IJBController.sol";
import {IJBMultiTerminal} from "@bananapus/core/src/interfaces/IJBMultiTerminal.sol";
import {JBRulesetConfig} from "@bananapus/core/src/structs/JBRulesetConfig.sol";
import {JBRulesetMetadata} from "@bananapus/core/src/structs/JBRulesetMetadata.sol";
import {JBTerminalConfig} from "@bananapus/core/src/structs/JBTerminalConfig.sol";
import {JBAccountingContext} from "@bananapus/core/src/structs/JBAccountingContext.sol";
import {JBSplitGroup} from "@bananapus/core/src/structs/JBSplitGroup.sol";
import {JBSplit} from "@bananapus/core/src/structs/JBSplit.sol";
import {JBFundAccessLimitGroup} from "@bananapus/core/src/structs/JBFundAccessLimitGroup.sol";
import {JBCurrencyAmount} from "@bananapus/core/src/structs/JBCurrencyAmount.sol";
import {JBConstants} from "@bananapus/core/src/libraries/JBConstants.sol";

contract DeployProject is Script {
    // V5.1 Mainnet Addresses (use for new projects)
    // See /references/v5-addresses.md for all networks
    // NOTE: For revnets, use V5.0 addresses instead
    IJBController constant CONTROLLER = IJBController(0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1);
    IJBMultiTerminal constant TERMINAL = IJBMultiTerminal(0x52869db3d61dde1e391967f2ce5039ad0ecd371c);

    function run() external {
        vm.startBroadcast();

        // Configure ruleset metadata
        JBRulesetMetadata memory metadata = JBRulesetMetadata({
            reservedRate: 0,                    // No reserved tokens
            cashOutTaxRate: 0,                  // No cash out tax
            baseCurrency: uint32(uint160(JBConstants.NATIVE_TOKEN)),
            pausePay: false,
            pauseCashOut: false,
            pauseTransfers: false,
            allowOwnerMinting: false,
            allowTerminalMigration: false,
            allowSetTerminals: false,
            allowSetController: false,
            allowAddAccountingContexts: false,
            allowAddPriceFeed: false,
            ownerMustSendPayouts: false,
            holdFees: false,
            useTotalSurplusForCashOuts: false,
            useDataHookForPay: false,
            useDataHookForCashOut: false,
            dataHook: address(0),
            metadata: 0
        });

        // Configure splits (empty for now)
        JBSplitGroup[] memory splitGroups = new JBSplitGroup[](0);

        // Configure fund access limits
        JBFundAccessLimitGroup[] memory fundAccessLimits = new JBFundAccessLimitGroup[](0);

        // Build ruleset config
        JBRulesetConfig[] memory rulesetConfigs = new JBRulesetConfig[](1);
        rulesetConfigs[0] = JBRulesetConfig({
            mustStartAtOrAfter: 0,
            duration: 0,                        // Indefinite
            weight: 1e18,                       // 1 token per unit paid
            weightCutPercent: 0,                // No weight cut
            approvalHook: IJBRulesetApprovalHook(address(0)),
            metadata: metadata,
            splitGroups: splitGroups,
            fundAccessLimitGroups: fundAccessLimits
        });

        // Configure terminal to accept ETH
        JBAccountingContext[] memory accountingContexts = new JBAccountingContext[](1);
        accountingContexts[0] = JBAccountingContext({
            token: JBConstants.NATIVE_TOKEN,
            decimals: 18,
            currency: uint32(uint160(JBConstants.NATIVE_TOKEN))
        });

        JBTerminalConfig[] memory terminalConfigs = new JBTerminalConfig[](1);
        terminalConfigs[0] = JBTerminalConfig({
            terminal: TERMINAL,
            accountingContexts: accountingContexts
        });

        // Launch the project
        uint256 projectId = CONTROLLER.launchProjectFor(
            msg.sender,                         // Owner
            "ipfs://...",                       // Project metadata URI
            rulesetConfigs,
            terminalConfigs,
            "Project launch"                    // Memo
        );

        vm.stopBroadcast();
    }
}
```

## Custom ERC20 Project Tokens

By default, Juicebox projects use **credits** (unclaimed internal balances). You can upgrade to an ERC20 token two ways:

### Option 1: Deploy Standard JBERC20

```solidity
// Deploy the default Juicebox ERC20 token
IJBToken token = CONTROLLER.deployERC20For(
    projectId,
    "Project Token",    // name
    "PROJ",             // symbol
    bytes32(0)          // salt (for deterministic address, or 0)
);
```

This creates a standard `JBERC20` that the controller can mint/burn. Simple and works for most projects.

### Option 2: Use a Custom ERC20

For advanced tokenomics, you can bring your own ERC20:

```solidity
// Set an existing/custom ERC20 as the project token
CONTROLLER.setTokenFor(projectId, IJBToken(myCustomToken));
```

**Requirements for custom tokens:**
1. Must use **18 decimals**
2. Must implement `canBeAddedTo(uint256 projectId)` returning `true`
3. Must not be assigned to another Juicebox project
4. Controller needs mint/burn permissions (typically via ownership or access control)

### Custom Token Interface

```solidity
interface IJBToken is IERC20 {
    /// @notice Verify this token can be added to a project.
    /// @param projectId The project ID to check.
    /// @return True if the token can be added.
    function canBeAddedTo(uint256 projectId) external view returns (bool);

    /// @notice Mint tokens to an account.
    /// @param holder The account to mint to.
    /// @param amount The amount to mint.
    function mint(address holder, uint256 amount) external;

    /// @notice Burn tokens from an account.
    /// @param holder The account to burn from.
    /// @param amount The amount to burn.
    function burn(address holder, uint256 amount) external;
}
```

### When to Use Custom ERC20s

| Use Case | Why Custom ERC20 |
|----------|------------------|
| **Transfer taxes** | Implement fees on transfers (e.g., reflection tokens) |
| **Rebasing tokens** | Elastic supply that adjusts balances automatically |
| **Pre-existing tokens** | Integrate a community token with established holders |
| **Governance features** | Voting snapshots, delegation, checkpointing |
| **Vesting schedules** | Built-in unlock mechanics in the token itself |
| **Allowlist/denylist** | Transfer restrictions for compliance |
| **Concentration limits** | Cap max holdings per address for distribution |
| **Editable metadata** | Rebrand name/symbol without redeploying |

### Example: Custom Token with Transfer Tax

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {Ownable} from "@openzeppelin/contracts/access/Ownable.sol";

contract TaxedProjectToken is ERC20, Ownable {
    uint256 public constant TAX_RATE = 100; // 1% (basis points)
    uint256 public constant TAX_DENOMINATOR = 10000;
    address public taxRecipient;
    address public controller;
    uint256 public projectId;

    constructor(
        string memory name,
        string memory symbol,
        address _controller,
        uint256 _projectId,
        address _taxRecipient
    ) ERC20(name, symbol) Ownable(msg.sender) {
        controller = _controller;
        projectId = _projectId;
        taxRecipient = _taxRecipient;
    }

    function decimals() public pure override returns (uint8) {
        return 18; // REQUIRED: Must be 18 decimals
    }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId; // Only allow for our project
    }

    function mint(address holder, uint256 amount) external {
        require(msg.sender == controller, "Only controller");
        _mint(holder, amount);
    }

    function burn(address holder, uint256 amount) external {
        require(msg.sender == controller || msg.sender == holder, "Not authorized");
        _burn(holder, amount);
    }

    function _update(address from, address to, uint256 amount) internal override {
        // Skip tax for mints, burns, and controller operations
        if (from == address(0) || to == address(0) || msg.sender == controller) {
            super._update(from, to, amount);
            return;
        }

        // Apply transfer tax
        uint256 tax = (amount * TAX_RATE) / TAX_DENOMINATOR;
        uint256 netAmount = amount - tax;

        super._update(from, taxRecipient, tax);
        super._update(from, to, netAmount);
    }
}
```

### Example: Integrating Existing Community Token

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {AccessControl} from "@openzeppelin/contracts/access/AccessControl.sol";

/// @notice Wrapper to make an existing token compatible with Juicebox.
/// @dev For tokens that already exist - create a wrapper that the JB controller can mint.
contract JBCompatibleToken is ERC20, AccessControl {
    bytes32 public constant MINTER_ROLE = keccak256("MINTER_ROLE");
    uint256 public immutable targetProjectId;

    constructor(
        string memory name,
        string memory symbol,
        uint256 _projectId,
        address controller
    ) ERC20(name, symbol) {
        targetProjectId = _projectId;
        _grantRole(DEFAULT_ADMIN_ROLE, msg.sender);
        _grantRole(MINTER_ROLE, controller);
    }

    function decimals() public pure override returns (uint8) {
        return 18;
    }

    function canBeAddedTo(uint256 projectId) external view returns (bool) {
        return projectId == targetProjectId;
    }

    function mint(address to, uint256 amount) external onlyRole(MINTER_ROLE) {
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external onlyRole(MINTER_ROLE) {
        _burn(from, amount);
    }
}
```

### Example: Editable Name/Symbol Token

Allows project owners to rebrand without redeploying or migrating liquidity:

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {ERC20} from "@openzeppelin/contracts/token/ERC20/ERC20.sol";
import {IJBProjects} from "@bananapus/core/src/interfaces/IJBProjects.sol";

contract EditableProjectToken is ERC20 {
    IJBProjects public immutable PROJECTS;
    address public immutable controller;
    uint256 public immutable projectId;

    string private _tokenName;
    string private _tokenSymbol;

    event NameUpdated(string oldName, string newName);
    event SymbolUpdated(string oldSymbol, string newSymbol);

    constructor(
        string memory initialName,
        string memory initialSymbol,
        address _controller,
        uint256 _projectId,
        IJBProjects projects
    ) ERC20(initialName, initialSymbol) {
        _tokenName = initialName;
        _tokenSymbol = initialSymbol;
        controller = _controller;
        projectId = _projectId;
        PROJECTS = projects;
    }

    modifier onlyProjectOwner() {
        require(msg.sender == PROJECTS.ownerOf(projectId), "NOT_OWNER");
        _;
    }

    function name() public view override returns (string memory) { return _tokenName; }
    function symbol() public view override returns (string memory) { return _tokenSymbol; }
    function decimals() public pure override returns (uint8) { return 18; }

    function canBeAddedTo(uint256 _projectId) external view returns (bool) {
        return _projectId == projectId;
    }

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _mint(to, amount);
    }

    function burn(address from, uint256 amount) external {
        require(msg.sender == controller, "UNAUTHORIZED");
        _burn(from, amount);
    }

    /// @notice Update token name. Only callable by project owner.
    function setName(string calldata newName) external onlyProjectOwner {
        emit NameUpdated(_tokenName, newName);
        _tokenName = newName;
    }

    /// @notice Update token symbol. Only callable by project owner.
    function setSymbol(string calldata newSymbol) external onlyProjectOwner {
        emit SymbolUpdated(_tokenSymbol, newSymbol);
        _tokenSymbol = newSymbol;
    }
}
```

**Note**: Some DEXs/aggregators cache metadata. Changes may take time to propagate.

### Tradeoffs

| Approach | Pros | Cons |
|----------|------|------|
| **Credits only** | Zero deployment cost, simplest | Not transferable, no DeFi integration |
| **Standard JBERC20** | Simple, compatible, audited | No custom mechanics |
| **Custom ERC20** | Full control over tokenomics | More complexity, audit burden, must maintain 18 decimals |

### Critical Considerations

1. **Controller must have mint/burn access** - The JBController needs to mint tokens on payments and burn on cash outs
2. **18 decimals is mandatory** - The entire Juicebox math assumes 18 decimal tokens
3. **One token per project** - A token can only be assigned to one project
4. **Credits convert to tokens** - Existing credit holders can claim tokens after ERC20 is set
5. **Token can't be changed** - Once set, you cannot swap to a different token contract

## Other Project Operations

### Transfer Ownership

Project ownership is an ERC-721 NFT. Transfer using standard ERC-721:

```solidity
IJBProjects(PROJECTS).transferFrom(currentOwner, newOwner, projectId);
```

### Set Project Metadata

```solidity
IJBProjects(PROJECTS).setTokenURI(projectId, "ipfs://newUri");
```

### Add Terminals

```solidity
IJBDirectory(DIRECTORY).setTerminalsOf(projectId, terminals);
```

## Generation Guidelines

1. **Ask about project requirements** - ownership model, token economics, payout structure
2. **Consider Revnets** if autonomous operation is desired
3. **Configure appropriate metadata** - reserved rate, cash out tax, permissions
4. **Set up splits** for payouts and reserved tokens
5. **Generate deployment scripts** using Foundry

## Example Prompts

- "Create a project that mints 1000 tokens per ETH with 10% reserved"
- "Set up a project with weekly payout cycles to 3 addresses"
- "Deploy a project with a 3-day approval delay for ruleset changes"
- "Create a project that accepts both ETH and USDC"

## Reference

- **nana-core-v5**: https://github.com/Bananapus/nana-core-v5
- **revnet-core-v5**: https://github.com/rev-net/revnet-core-v5

### jb-protocol-fees/SKILL.md

---
name: jb-protocol-fees
description: |
  Juicebox V5 and Revnet protocol fee structures and UI integration patterns.
  Use when: (1) implementing payout limits with fee calculations, (2) building cash out/redeem UIs,
  (3) building loan interfaces for revnets, (4) displaying fee breakdowns to users,
  (5) calculating net amounts after fees, (6) adding custom UI fees on top of protocol fees.
  Covers the 2.5% NANA fee, 2.5% Revnet cash out fee, 1% REV loan fee, and variable loan fees.
---

# Juicebox V5 & Revnet Protocol Fees

Complete guide to protocol fees and how UIs should handle them.

## Problem

Juicebox V5 and Revnet have multiple fee layers that UIs must correctly calculate and display:
- NANA 2.5% fee on payouts
- Revnet 2.5% fee on cash outs
- Revnet 1% + 2.5% fees on loans
- Variable loan fees over time

UIs need to show users accurate net amounts and provide transparent fee breakdowns.

## Fee Structure Overview

| Fee | Rate | Source Contract | Recipient |
|-----|------|-----------------|-----------|
| NANA payout fee | 2.5% | `JBMultiTerminal.sol:86` | Project #1 (JBX) |
| Revnet cash out fee | 2.5% | `REVDeployer.sol:95` | REV revnet |
| REV loan fee | 1% | `REVLoans.sol:89` | REV revnet |
| Source loan fee | 2.5%-50% | `REVLoans.sol:92` | Source revnet |
| Variable loan fee | 0-100% | `REVLoans.sol:377-403` | Source revnet |

---

## 1. NANA Fee (2.5%)

### Contract Definition

**File:** `nana-core-v5/src/JBMultiTerminal.sol:86`
```solidity
uint256 public constant override FEE = 25; // 2.5% (out of MAX_FEE = 1000)
```

### When Applied

- Payouts to wallet addresses (not Juicebox projects)
- Payouts to split hooks
- Surplus allowance usage
- Cash outs when `cashOutTaxRate > 0`

### When NOT Applied

- Payouts to other Juicebox projects (inter-project transfers are fee-free)
- Feeless addresses (managed by `JBFeelessAddresses` contract)
- Cash outs with 100% redemption rate (`cashOutTaxRate == 0`)

### Fee Calculation Library

**File:** `nana-core-v5/src/libraries/JBFees.sol`

```solidity
// Calculate fee from gross amount: fee = amount * 25 / 1000
function feeAmountFrom(uint256 amountBeforeFee, uint256 feePercent) internal pure returns (uint256) {
    return mulDiv(amountBeforeFee, feePercent, JBConstants.MAX_FEE);
}

// Calculate fee needed to achieve specific net amount
function feeAmountResultingIn(uint256 amountAfterFee, uint256 feePercent) internal pure returns (uint256) {
    return mulDiv(amountAfterFee, JBConstants.MAX_FEE, JBConstants.MAX_FEE - feePercent) - amountAfterFee;
}
```

### UI Implementation (juice-interface)

**File:** `juice-interface/src/packages/v4/utils/distributions.ts`

```typescript
export const JB_FEE = 0.025

// Subtract fee from gross amount
export function deriveAmountAfterFee(amount: number) {
  return amount - amount * JB_FEE  // amount * 0.975
}

// Calculate gross amount needed to achieve net
export function deriveAmountBeforeFee(amount: number) {
  return amount / (1 - JB_FEE)  // amount / 0.975
}

// Apply fee conditionally based on split type
export function derivePayoutAmount({ payoutSplit, distributionLimit, dontApplyFee }) {
  const amountBeforeFee = payoutSplit.percent.toFloat() * distributionLimit
  if (isJuiceboxProjectSplit(payoutSplit) || dontApplyFee)
    return amountBeforeFee  // No fee for project splits
  return deriveAmountAfterFee(amountBeforeFee)
}
```

### UI Display Pattern

Show fee tooltip on payout amounts:
```
Amount: 100 ETH
→ "97.5 ETH after 2.5% JBX membership fee"
```

Tooltip explanation:
> "Payouts to Ethereum addresses incur a 2.5% fee. Your project will receive JBX in return."

---

## 2. Revnet Cash Out Fee (2.5%)

### Contract Definition

**File:** `revnet-core-v5/src/REVDeployer.sol:95`
```solidity
uint256 public constant override FEE = 25; // 2.5%
```

### How It Works

1. User initiates cash out of X tokens
2. 2.5% of tokens (X * 0.025) are redirected to pay the REV revnet
3. User receives REV tokens in return for the fee portion
4. Remaining 97.5% of tokens are cashed out for the underlying asset

### Exemptions

- **Suckers** (cross-chain bridge contracts) do NOT pay cash out fees
- Check at `REVDeployer.sol:282-283`

### UI Implementation (revnet-app)

**File:** `revnet-app/src/lib/feeHelpers.ts`

```typescript
import { REVNET_CASHOUT_FEE_PERCENT } from "@/app/constants"; // 0.025

export function applyRevFee(tokenAmount: bigint) {
  return (tokenAmount * BigInt((1 - REVNET_CASHOUT_FEE_PERCENT) * 1000)) / 1000n;
}

export function applyNanaFee(reclaimableAmount: bigint) {
  return (reclaimableAmount * BigInt((1 - JBDAO_CASHOUT_FEE_PERCENT) * 1000)) / 1000n;
}
```

### Layered Fee Application

For cash outs, apply BOTH fees:
```typescript
// In reclaimableSurplus.ts
const afterRevFee = applyRevFee(tokenAmountWei)    // 2.5% Revnet fee
const afterAllFees = applyNanaFee(afterRevFee)     // 2.5% NANA fee on remainder
```

### UI Display Pattern

Show net amount directly:
```
Cash out: 1000 tokens
→ "You'll get ~X ETH"
```

The displayed amount should have both fees pre-applied.

---

## 3. Revnet Loan Fees

### Contract Definitions

**File:** `revnet-core-v5/src/REVLoans.sol:83-92`

```solidity
uint256 public constant override LOAN_LIQUIDATION_DURATION = 3650 days;  // 10 years
uint256 public constant override MAX_PREPAID_FEE_PERCENT = 500;          // 50% max
uint256 public constant override REV_PREPAID_FEE_PERCENT = 10;           // 1% REV fee
uint256 public constant override MIN_PREPAID_FEE_PERCENT = 25;           // 2.5% min source fee
```

### Fee Components

| Fee | Rate | When Charged | Recipient |
|-----|------|--------------|-----------|
| REV fee | 1% | At borrow time | REV revnet |
| Source fee | 2.5%-50% | At borrow time (prepaid) | Source revnet |
| Variable fee | 0-100% | After prepaid period expires | Source revnet |

### Prepaid Fee Mechanics

- User chooses prepaid percentage (2.5% to 50%)
- Higher prepaid = longer fee-free period
- Prepaid period = `(prepaidPercent / 50%) * 10 years`

Examples:
- 2.5% prepaid → 6 months fee-free
- 25% prepaid → 5 years fee-free
- 50% prepaid → 10 years fee-free (no variable fees ever)

### Variable Fee Calculation

**File:** `revnet-core-v5/src/REVLoans.sol:377-403`

After prepaid period expires:
```
variableFee = (elapsedAfterPrepaid / remainingTime) * amountAfterFixedFees
```

The fee increases linearly from 0% to 100% over the remaining time until 10 years.

### UI Implementation (revnet-app)

**File:** `revnet-app/src/lib/feeHelpers.ts`

```typescript
export function generateFeeData({
  grossBorrowedEth,
  prepaidPercent,
  fixedLoanFee = 0.035,  // 3.5% = 1% REV + 2.5% source
}: {
  grossBorrowedEth: number;
  prepaidPercent: string;
  fixedLoanFee?: number;
}) {
  const MAX_YEARS = 10;
  const monthsToPrepay = (parseFloat(prepaidPercent) / 50) * 120;
  const prepaidDuration = monthsToPrepay / 12;

  // Fixed fees come off immediately
  const fixedFee = grossBorrowedEth * fixedLoanFee;

  // Prepaid fee calculation
  const feeBpsBigInt = calcPrepaidFee(Math.round(monthsToPrepay));
  const prepaidFee = (grossBorrowedEth * Number(feeBpsBigInt)) / 10000;

  // Amount user actually receives
  const amountUserReceives = grossBorrowedEth - fixedFee - prepaidFee;

  // Generate fee curve data points
  const data = [];
  for (let year = 0; year <= MAX_YEARS; year += 0.25) {
    let variableFee = 0;
    if (year > prepaidDuration) {
      const elapsedAfterPrepaid = year - prepaidDuration;
      const remainingTime = MAX_YEARS - prepaidDuration;
      variableFee = amountUserReceives * (elapsedAfterPrepaid / remainingTime);
    }
    const totalCostToUnlock = grossBorrowedEth + variableFee;
    data.push({ year, totalCost: totalCostToUnlock });
  }
  return data;
}
```

### UI Display Pattern

**SimulatedLoanCard** shows inline breakdown:
```
Amount borrowed: 1.0 ETH
To beneficiary after fees: 0.945 ETH

[Tooltip]
- Collateral used: 1000 REVNET
- Protocol & project fees: 0.055 ETH (5.5%)
- Max cost to unlock before 10 years: 1.945 ETH
```

**LoanFeeChart** visualizes the fee curve:
- X-axis: Years (0-10)
- Y-axis: Total cost to unlock collateral
- Slider: Prepaid percentage (2.5%-50%)

---

## 4. Adding Custom UI Fees

UIs are welcome to add fees on top of protocol fees. Pattern:

```typescript
const UI_FEE = 0.005 // 0.5% UI operator fee

function applyAllFees(amount: bigint, includeUIFee = true) {
  // Apply protocol fees first
  let result = applyNanaFee(amount)  // 2.5%

  // Optionally apply UI fee
  if (includeUIFee) {
    result = result - (result * BigInt(UI_FEE * 10000)) / 10000n
  }

  return result
}
```

**Best practices:**
1. Be transparent - show users the full breakdown
2. Apply UI fee after protocol fees (on the remainder)
3. Route UI fee to your operator address
4. Display separately: "Protocol fee: 2.5% | Platform fee: 0.5%"

---

## 5. Fee Display Best Practices

### Payout Tables (juice-interface pattern)

```
Sub-total:           100.00 ETH
Owner remainder:      10.00 ETH
Fees (2.5%):           2.75 ETH
─────────────────────────────
Total:               112.75 ETH
```

### Cash Out Preview

```
Cashing out: 1,000 tokens
You'll receive: ~0.95 ETH
  └─ After 2.5% Revnet fee + 2.5% JBX fee
```

### Loan Summary

```
Borrowing: 1.0 ETH
You'll receive: 0.945 ETH
Fees paid now:
  - REV fee (1%): 0.01 ETH
  - Prepaid fee (4.5%): 0.045 ETH
To unlock collateral: 1.0 ETH (+ variable fees after 1 year)
```

---

## Key Source Files

### Contracts
| File | Purpose |
|------|---------|
| `nana-core-v5/src/JBMultiTerminal.sol` | NANA fee logic (lines 86, 555, 587, 1129, 2028) |
| `nana-core-v5/src/libraries/JBFees.sol` | Fee calculation library |
| `nana-core-v5/src/JBFeelessAddresses.sol` | Feeless address management |
| `revnet-core-v5/src/REVDeployer.sol` | Cash out fee (lines 95, 270-333, 567-624) |
| `revnet-core-v5/src/REVLoans.sol` | Loan fees (lines 83-92, 377-403, 821-851) |

### UI Implementations
| File | Purpose |
|------|---------|
| `juice-interface/src/packages/v4/utils/distributions.ts` | Payout fee calculations |
| `juice-interface/src/packages/v4/components/FeeTooltipLabel.tsx` | Fee display component |
| `revnet-app/src/lib/feeHelpers.ts` | Revnet fee helpers |
| `revnet-app/src/app/[slug]/components/Value/SimulatedLoanCard.tsx` | Loan fee display |
| `revnet-app/src/app/[slug]/components/Value/LoanFeeChart.tsx` | Fee curve visualization |

---

## Common Mistakes to Avoid

1. **Forgetting project splits are fee-free**: Always check `isJuiceboxProjectSplit()` before applying fees
2. **Double-applying fees**: Protocol fees are applied on-chain; UI should only display, not re-apply
3. **Ignoring the NANA fee on cash outs**: Cash outs have BOTH Revnet (2.5%) and NANA (2.5%) fees
4. **Showing gross instead of net**: Users care about what they receive, not what they send
5. **Missing the variable loan fee**: Loan costs increase over time after prepaid period

## Verification

To verify fee calculations match on-chain behavior:
1. Compare UI-calculated amounts with actual transaction results
2. Test with feeless addresses to confirm exemptions work
3. Verify loan fee curves match contract's `_determineSourceFeeAmount()` logic

### jb-query/SKILL.md

---
name: jb-query
description: Query Juicebox V5 project state from the blockchain. Read project configurations, rulesets, terminal balances, token holder data, and splits using cast or ethers.js. Supports mainnet and testnets.
---

# Juicebox V5 Chain Queries

Query on-chain state for Juicebox V5 projects.

## Quick Reference - Contract Functions

### JBProjects (ERC-721)
```solidity
count() → uint256                    // Total projects created
ownerOf(projectId) → address         // Project owner
tokenURI(projectId) → string         // Project metadata URI
```

### JBDirectory
```solidity
controllerOf(projectId) → address              // Project's controller (CRITICAL for version detection!)
terminalsOf(projectId) → IJBTerminal[]         // All terminals
primaryTerminalOf(projectId, token) → address  // Primary terminal for token
isTerminalOf(projectId, terminal) → bool       // Check terminal validity
```

**IMPORTANT**: `controllerOf()` is the ONLY authoritative way to determine which contract version
a project uses. Compare the returned address against known V5/V5.1 controller addresses:
- V5.0: `0x27da30646502e2f642be5281322ae8c394f7668a`
- V5.1: `0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1`

Some non-revnet projects use V5.0 contracts. Never assume version based on ownership.

### JBController
```solidity
currentRulesetOf(projectId) → (JBRuleset, JBRulesetMetadata)
getRulesetOf(projectId, rulesetId) → (JBRuleset, JBRulesetMetadata)
upcomingRulesetOf(projectId) → (JBRuleset, JBRulesetMetadata)
latestQueuedRulesetOf(projectId) → (JBRuleset, JBRulesetMetadata, approvalStatus)
totalTokenSupplyWithReservedTokensOf(projectId) → uint256
pendingReservedTokenBalanceOf(projectId) → uint256
```

### JBTokens
```solidity
tokenOf(projectId) → address         // ERC-20 token address
totalBalanceOf(holder, projectId) → uint256   // Holder's token balance
totalCreditSupplyOf(projectId) → uint256      // Unclaimed credits
```

### JBMultiTerminal
```solidity
currentSurplusOf(projectId, accountingContexts, decimals, currency) → uint256
```

### JBSplits
```solidity
splitsOf(projectId, rulesetId, groupId) → JBSplit[]
```

### JBFundAccessLimits
```solidity
payoutLimitOf(projectId, rulesetId, terminal, token, currency) → uint256
usedPayoutLimitOf(projectId, terminal, token, rulesetCycleNumber) → uint256
surplusAllowanceOf(projectId, rulesetId, terminal, token, currency) → uint256
usedSurplusAllowanceOf(projectId, terminal, token, rulesetId) → uint256
```

## Cast Commands (Foundry)

### Get Project Owner
```bash
cast call $JB_PROJECTS "ownerOf(uint256)(address)" $PROJECT_ID --rpc-url $RPC_URL
```

### Get Current Ruleset
```bash
cast call $JB_CONTROLLER "currentRulesetOf(uint256)" $PROJECT_ID --rpc-url $RPC_URL
```

### Get Project Token
```bash
cast call $JB_TOKENS "tokenOf(uint256)(address)" $PROJECT_ID --rpc-url $RPC_URL
```

### Get Terminal Balance
```bash
cast call $JB_TERMINAL "currentSurplusOf(uint256,address[],uint256,uint256)" \
    $PROJECT_ID \
    "[$NATIVE_TOKEN]" \
    18 \
    $NATIVE_TOKEN \
    --rpc-url $RPC_URL
```

### Get Splits
```bash
# Reserved token splits (groupId = 1, JBSplitGroupIds.RESERVED_TOKENS)
cast call $JB_SPLITS "splitsOf(uint256,uint256,uint256)" \
    $PROJECT_ID $RULESET_ID 1 \
    --rpc-url $RPC_URL

# Payout splits - groupId = uint256(uint160(token))
# For ETH payouts: groupId = uint256(uint160(0x000000000000000000000000000000000000EEEe))
# The payout split group is derived from the token address being paid out
NATIVE_TOKEN="0x000000000000000000000000000000000000EEEe"
ETH_PAYOUT_GROUP=$(cast --to-uint256 $NATIVE_TOKEN)
cast call $JB_SPLITS "splitsOf(uint256,uint256,uint256)" \
    $PROJECT_ID $RULESET_ID $ETH_PAYOUT_GROUP \
    --rpc-url $RPC_URL

# For USDC payouts (example on mainnet):
USDC_ADDRESS="0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
USDC_PAYOUT_GROUP=$(cast --to-uint256 $USDC_ADDRESS)
cast call $JB_SPLITS "splitsOf(uint256,uint256,uint256)" \
    $PROJECT_ID $RULESET_ID $USDC_PAYOUT_GROUP \
    --rpc-url $RPC_URL
```

### Get Token Balance
```bash
cast call $JB_TOKENS "totalBalanceOf(address,uint256)(uint256)" \
    $HOLDER_ADDRESS $PROJECT_ID \
    --rpc-url $RPC_URL
```

## TypeScript Examples (ethers.js)

### Setup
```typescript
import { ethers } from 'ethers';

const provider = new ethers.JsonRpcProvider(process.env.RPC_URL);

// Contract ABIs (simplified)
const PROJECTS_ABI = ['function ownerOf(uint256) view returns (address)'];
const CONTROLLER_ABI = ['function currentRulesetOf(uint256) view returns (tuple, tuple)'];
const TOKENS_ABI = ['function tokenOf(uint256) view returns (address)'];

const projects = new ethers.Contract(JB_PROJECTS, PROJECTS_ABI, provider);
const controller = new ethers.Contract(JB_CONTROLLER, CONTROLLER_ABI, provider);
const tokens = new ethers.Contract(JB_TOKENS, TOKENS_ABI, provider);
```

### Query Project Info
```typescript
async function getProjectInfo(projectId: number) {
    const owner = await projects.ownerOf(projectId);
    const [ruleset, metadata] = await controller.currentRulesetOf(projectId);
    const tokenAddress = await tokens.tokenOf(projectId);

    return {
        owner,
        ruleset: {
            cycleNumber: ruleset.cycleNumber,
            weight: ruleset.weight,
            duration: ruleset.duration,
        },
        metadata: {
            reservedRate: metadata.reservedRate,
            cashOutTaxRate: metadata.cashOutTaxRate,
            dataHook: metadata.dataHook,
        },
        tokenAddress,
    };
}
```

### Query Token Holders
```typescript
async function getTokenBalance(holder: string, projectId: number) {
    const balance = await tokens.totalBalanceOf(holder, projectId);
    return ethers.formatEther(balance);
}
```

## Common Queries

### "Which contract version does project X use?"
**ALWAYS start here before making any other queries that involve versioned contracts.**
```bash
# Check JBDirectory.controllerOf() - the authoritative source
cast call 0x0061e516886a0540f63157f112c0588ee0651dcf \
  "controllerOf(uint256)(address)" $PROJECT_ID --rpc-url $RPC_URL

# V5.0 controller: 0x27da30646502e2f642be5281322ae8c394f7668a
# V5.1 controller: 0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1
```
Then use the matching versioned contracts (terminal, rulesets, etc.) for all subsequent queries.

### "What's the current state of project X?"
1. **First**: Get controller version via `JBDirectory.controllerOf(projectId)` - determines which contracts to use
2. Get owner: `JBProjects.ownerOf(projectId)`
3. Get ruleset: Use correct versioned `JBController.currentRulesetOf(projectId)`
4. Get token: `JBTokens.tokenOf(projectId)`
5. Get terminals: `JBDirectory.terminalsOf(projectId)`
6. Get surplus: Use correct versioned `JBMultiTerminal.currentSurplusOf(...)`

### "Who are the split recipients?"
1. Get current ruleset ID from `currentRulesetOf`
2. Query reserved splits: `JBSplits.splitsOf(projectId, rulesetId, 1)` (group 1 = RESERVED_TOKENS)
3. Query payout splits: `JBSplits.splitsOf(projectId, rulesetId, uint256(uint160(token)))`
   - For native token (ETH): group = uint256(uint160(JBConstants.NATIVE_TOKEN))
   - For USDC: group = uint256(uint160(USDC_ADDRESS))

### "How much can be paid out?"
1. Get payout limit: `JBFundAccessLimits.payoutLimitOf(...)`
2. Get used amount: `JBFundAccessLimits.usedPayoutLimitOf(...)`
3. Remaining = limit - used

### "What hooks are configured?"
1. Get ruleset metadata from `currentRulesetOf`
2. Check `useDataHookForPay` and `useDataHookForCashOut`
3. Get hook address from `dataHook`

## Network RPC URLs

| Network | RPC URL |
|---------|---------|
| Ethereum | `https://eth.llamarpc.com` |
| Sepolia | `https://rpc.sepolia.org` |
| Optimism | `https://mainnet.optimism.io` |
| Arbitrum | `https://arb1.arbitrum.io/rpc` |
| Base | `https://mainnet.base.org` |

## Generation Guidelines

1. **Identify the data needed** from user's question
2. **Determine which contracts** to query
3. **Provide cast commands** for quick CLI queries
4. **Provide TypeScript** for programmatic access
5. **Use the /jb-docs skill** to get current contract addresses

## Example Prompts

- "What's the current ruleset for project 123?"
- "Who owns project 456?"
- "How much surplus does project 789 have?"
- "List all payout splits for project 42"
- "What's my token balance in project 100?"

### jb-relayr/SKILL.md

---
name: jb-relayr
description: Relayr API reference for multi-chain transaction bundling. Pay gas on one chain, execute on many. Used for omnichain deployments, cross-chain operations, and meta-transactions.
---

# Relayr: Multi-Chain Transaction Bundling

Relayr is a meta-transaction relay service by 0xBASED that bundles transactions across chains. Users sign transactions for multiple chains, pay gas on one chain, and Relayr relayers execute on all others.

## Overview

```
1. User signs ERC2771 forward requests for each target chain
2. POST to Relayr API to get quote with payment options
3. User selects which chain to pay on
4. User sends single payment transaction
5. Relayr relayers execute on all other chains
6. Poll for bundle completion status
```

## API Base URLs

```
Production API: https://api.relayr.ba5ed.com
Dashboard: https://relayr.ba5ed.com
```

## Authentication

**No API key required.** Relayr is permissionless. Anyone can submit bundles.

---

## API Endpoints

### 1. Create Bundle Quote

```
POST /v1/bundle/prepaid
```

Creates a bundle of transactions and returns payment options.

**Request Body:**
```json
{
  "transactions": [
    {
      "chain": 1,
      "target": "0x...",
      "data": "0x...",
      "value": "0"
    }
  ],
  "virtual_nonce_mode": "Disabled"
}
```

**Fields:**
| Field | Type | Description |
|-------|------|-------------|
| `chain` | number | Target chain ID |
| `target` | string | Contract to call (usually ERC2771Forwarder) |
| `data` | string | Encoded calldata |
| `value` | string | ETH value in wei (usually "0" for meta-txs) |
| `virtual_nonce_mode` | string | "Disabled" or "Enabled" for sequential ordering |

**Response:**
```json
{
  "bundle_uuid": "550e8400-e29b-41d4-a716-446655440000",
  "payment_info": [
    {
      "chain": 1,
      "target": "0x...",
      "amount": "1234567890",
      "calldata": "0x..."
    },
    {
      "chain": 10,
      "target": "0x...",
      "amount": "987654321",
      "calldata": "0x..."
    }
  ],
  "per_txn": [
    {
      "txn_uuid": "...",
      "chain": 1,
      "gas_cost": "500000",
      "status": "Quoted"
    }
  ],
  "txn_uuids": ["uuid1", "uuid2"]
}
```

**Response Fields:**
| Field | Description |
|-------|-------------|
| `bundle_uuid` | Unique identifier for tracking |
| `payment_info` | Array of payment options (one per supported chain) |
| `payment_info[].chain` | Chain ID to pay on |
| `payment_info[].target` | Address to send payment to |
| `payment_info[].amount` | Wei amount to pay |
| `payment_info[].calldata` | Transaction data for payment |
| `per_txn` | Per-transaction details |
| `txn_uuids` | Array of transaction UUIDs |

---

### 2. Get Bundle Status

```
GET /v1/bundle/{bundle_uuid}
```

Poll this endpoint to check execution status.

**Response:**
```json
{
  "bundle_uuid": "550e8400-e29b-41d4-a716-446655440000",
  "payment_received": true,
  "payment_chain": 1,
  "transactions": [
    {
      "txn_uuid": "...",
      "chain": 1,
      "status": "Success",
      "tx_hash": "0x...",
      "block_number": 12345678
    },
    {
      "txn_uuid": "...",
      "chain": 10,
      "status": "Pending",
      "tx_hash": null,
      "block_number": null
    }
  ]
}
```

---

### 3. Get Transaction Status

```
GET /v1/transaction/{txn_uuid}
```

Get status of individual transaction within a bundle.

---

## Transaction Status Values

| Status | Meaning |
|--------|---------|
| `Quoted` | Bundle created, awaiting payment |
| `PaymentReceived` | Payment confirmed, queued for execution |
| `Pending` | Transaction submitted, awaiting confirmation |
| `Success` | Transaction confirmed on-chain |
| `Completed` | Alias for Success |
| `Failed` | Transaction reverted |
| `Expired` | Payment not received within deadline (48h) |

---

## ERC2771 Forward Request Format

Relayr uses ERC2771 meta-transactions. The forwarder contract validates signatures and executes calls with the original sender preserved via `_msgSender()`.

### TypedData Domain

```javascript
const domain = {
  name: 'Juicebox',           // Or actual contract name
  version: '1',
  chainId: 1,                 // Target chain ID
  verifyingContract: '0x...'  // ERC2771Forwarder address
};
```

### TypedData Types

```javascript
const types = {
  ForwardRequest: [
    { name: 'from', type: 'address' },
    { name: 'to', type: 'address' },
    { name: 'value', type: 'uint256' },
    { name: 'gas', type: 'uint256' },
    { name: 'nonce', type: 'uint256' },
    { name: 'deadline', type: 'uint48' },
    { name: 'data', type: 'bytes' }
  ]
};
```

### Message Fields

| Field | Type | Description |
|-------|------|-------------|
| `from` | address | Original signer address |
| `to` | address | Target contract to call |
| `value` | uint256 | ETH to forward (usually 0) |
| `gas` | uint256 | Gas limit for execution |
| `nonce` | uint256 | User's forwarder nonce (query from contract) |
| `deadline` | uint48 | Unix timestamp expiry (max 48 hours from now) |
| `data` | bytes | Encoded function calldata |

### Getting the Nonce

Query the forwarder contract for the user's current nonce:

```javascript
const forwarder = new ethers.Contract(forwarderAddress, [
  'function nonces(address) view returns (uint256)'
], provider);

const nonce = await forwarder.nonces(userAddress);
```

---

## Complete JavaScript Example

```javascript
import { ethers } from 'ethers';

const RELAYR_API = 'https://api.relayr.ba5ed.com';

// ERC2771Forwarder addresses (same on all chains - deterministic deployment)
const FORWARDER = {
  1: '0x...', // Ethereum mainnet
  10: '0x...', // Optimism
  8453: '0x...', // Base
  42161: '0x...' // Arbitrum
};

/**
 * Deploy or execute across multiple chains with single payment
 */
async function executeOmnichain(signer, targetChains, targetContract, calldata) {
  const address = await signer.getAddress();
  const signedRequests = [];

  // Step 1: Sign forward request for each chain
  for (const chainId of targetChains) {
    // Get nonce from forwarder contract
    const nonce = await getNonce(chainId, address);

    const domain = {
      name: 'Juicebox',
      version: '1',
      chainId: chainId,
      verifyingContract: FORWARDER[chainId]
    };

    const types = {
      ForwardRequest: [
        { name: 'from', type: 'address' },
        { name: 'to', type: 'address' },
        { name: 'value', type: 'uint256' },
        { name: 'gas', type: 'uint256' },
        { name: 'nonce', type: 'uint256' },
        { name: 'deadline', type: 'uint48' },
        { name: 'data', type: 'bytes' }
      ]
    };

    // 48-hour deadline (maximum allowed)
    const deadline = Math.floor(Date.now() / 1000) + 48 * 60 * 60;

    const message = {
      from: address,
      to: targetContract,
      value: '0',
      gas: '1000000',
      nonce: nonce,
      deadline: deadline,
      data: calldata
    };

    // Sign the typed data
    const signature = await signer.signTypedData(domain, types, message);

    // Encode for forwarder.execute()
    const forwarderAbi = [
      'function execute((address from, address to, uint256 value, uint256 gas, uint256 nonce, uint48 deadline, bytes data) request, bytes signature)'
    ];
    const iface = new ethers.Interface(forwarderAbi);
    const encodedData = iface.encodeFunctionData('execute', [
      [message.from, message.to, message.value, message.gas, message.nonce, message.deadline, message.data],
      signature
    ]);

    signedRequests.push({
      chain: chainId,
      target: FORWARDER[chainId],
      data: encodedData,
      value: '0'
    });
  }

  // Step 2: Get quote from Relayr
  const quoteResponse = await fetch(`${RELAYR_API}/v1/bundle/prepaid`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      transactions: signedRequests,
      virtual_nonce_mode: 'Disabled'
    })
  });

  if (!quoteResponse.ok) {
    throw new Error(`Quote failed: ${quoteResponse.statusText}`);
  }

  const quote = await quoteResponse.json();
  console.log('Bundle UUID:', quote.bundle_uuid);
  console.log('Payment options:', quote.payment_info.map(p =>
    `Chain ${p.chain}: ${ethers.formatEther(p.amount)} ETH`
  ));

  return quote;
}

/**
 * Execute payment on chosen chain
 */
async function payForBundle(signer, paymentInfo) {
  const tx = await signer.sendTransaction({
    to: paymentInfo.target,
    value: paymentInfo.amount,
    data: paymentInfo.calldata
  });

  console.log('Payment tx:', tx.hash);
  await tx.wait();
  console.log('Payment confirmed');

  return tx;
}

/**
 * Poll until all transactions complete
 */
async function waitForCompletion(bundleUuid, onUpdate) {
  while (true) {
    const response = await fetch(`${RELAYR_API}/v1/bundle/${bundleUuid}`);
    const status = await response.json();

    if (onUpdate) onUpdate(status);

    const allDone = status.transactions.every(
      tx => ['Success', 'Completed', 'Failed'].includes(tx.status)
    );

    if (allDone) {
      const anyFailed = status.transactions.some(tx => tx.status === 'Failed');
      if (anyFailed) {
        const failed = status.transactions.filter(tx => tx.status === 'Failed');
        throw new Error(`Transactions failed on chains: ${failed.map(t => t.chain).join(', ')}`);
      }
      return status;
    }

    console.log('Status:', status.transactions.map(t => `Chain ${t.chain}: ${t.status}`).join(', '));
    await new Promise(r => setTimeout(r, 3000));
  }
}

/**
 * Helper: Get nonce from forwarder on specific chain
 */
async function getNonce(chainId, address) {
  const rpcUrls = {
    1: 'https://eth.llamarpc.com',
    10: 'https://mainnet.optimism.io',
    8453: 'https://mainnet.base.org',
    42161: 'https://arb1.arbitrum.io/rpc'
  };

  const provider = new ethers.JsonRpcProvider(rpcUrls[chainId]);
  const forwarder = new ethers.Contract(
    FORWARDER[chainId],
    ['function nonces(address) view returns (uint256)'],
    provider
  );

  return await forwarder.nonces(address);
}

/**
 * Complete flow example
 */
async function main() {
  const provider = new ethers.BrowserProvider(window.ethereum);
  const signer = await provider.getSigner();

  // Example: Deploy to Ethereum, Optimism, and Base
  const targetChains = [1, 10, 8453];
  const targetContract = '0x...'; // JBController
  const calldata = '0x...'; // launchProjectFor encoded

  // Get quote
  const quote = await executeOmnichain(signer, targetChains, targetContract, calldata);

  // Find cheapest payment option
  const cheapest = quote.payment_info.reduce((min, p) =>
    BigInt(p.amount) < BigInt(min.amount) ? p : min
  );

  console.log(`Paying ${ethers.formatEther(cheapest.amount)} ETH on chain ${cheapest.chain}`);

  // Switch chain if needed and pay
  // ... chain switching logic ...
  await payForBundle(signer, cheapest);

  // Wait for all chains to complete
  const result = await waitForCompletion(quote.bundle_uuid, (status) => {
    console.log('Update:', status.transactions.map(t => t.status));
  });

  console.log('All transactions complete!');
  console.log('Tx hashes:', result.transactions.map(t => `${t.chain}: ${t.tx_hash}`));
}
```

---

## RelayrClient Class

```javascript
class RelayrClient {
  constructor(apiUrl = 'https://api.relayr.ba5ed.com') {
    this.api = apiUrl;
  }

  async createBundle(transactions) {
    const response = await fetch(`${this.api}/v1/bundle/prepaid`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        transactions,
        virtual_nonce_mode: 'Disabled'
      })
    });

    if (!response.ok) {
      throw new Error(`Relayr quote failed: ${response.statusText}`);
    }

    return await response.json();
  }

  async getBundleStatus(bundleUuid) {
    const response = await fetch(`${this.api}/v1/bundle/${bundleUuid}`);
    return await response.json();
  }

  async getTransactionStatus(txnUuid) {
    const response = await fetch(`${this.api}/v1/transaction/${txnUuid}`);
    return await response.json();
  }

  async waitForCompletion(bundleUuid, options = {}) {
    const { pollInterval = 3000, timeout = 600000, onUpdate } = options;
    const startTime = Date.now();

    while (Date.now() - startTime < timeout) {
      const status = await this.getBundleStatus(bundleUuid);

      if (onUpdate) onUpdate(status);

      const allDone = status.transactions.every(
        tx => ['Success', 'Completed', 'Failed'].includes(tx.status)
      );

      if (allDone) {
        return status;
      }

      await new Promise(r => setTimeout(r, pollInterval));
    }

    throw new Error('Bundle completion timeout');
  }
}
```

---

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `Quote failed` | Invalid transaction data | Check calldata encoding |
| `Nonce too low` | Nonce already used | Query fresh nonce from forwarder |
| `Deadline expired` | Signature expired | Re-sign with new deadline |
| `Insufficient payment` | Gas price changed | Request new quote |
| `Transaction reverted` | Contract execution failed | Debug on target chain explorer |

---

## Best Practices

1. **Always quote fresh** - Gas prices fluctuate, get a new quote immediately before paying
2. **Set reasonable gas limits** - Too low causes reverts, too high is expensive
3. **Use 48-hour deadlines** - Maximum allowed, gives time for execution
4. **Handle chain switching** - Users may need to switch wallets to pay on different chain
5. **Poll with backoff** - Start at 2-3s, increase to 10s after 30 seconds
6. **Verify nonces** - Always query fresh nonce from forwarder contract
7. **Handle partial failures** - Some chains may succeed while others fail

---

## Use Cases

- **Omnichain project deployment** - Deploy Juicebox project to multiple chains at once
- **Cross-chain configuration** - Update settings across all chains simultaneously
- **Multi-chain token operations** - Coordinate token actions across networks
- **Batch transactions** - Execute multiple transactions with single payment

---

## Related Skills

- `/jb-bendystraw` - Query cross-chain data after deployment
- `/jb-omnichain-ui` - Build UIs using Relayr
- `/jb-project` - Project deployment configurations

### jb-revloans/SKILL.md

---
name: jb-revloans
description: |
  REVLoans contract mechanics for Juicebox V5 revnets. Use when: (1) implementing loan
  borrow/repay/refinance flows, (2) calculating loan fees and prepaid amounts, (3) understanding
  collateral burn/remint mechanics, (4) building loan-related UIs, (5) explaining loan solvency.
  Covers borrowFrom, repayLoan, reallocateCollateralFromLoan, and liquidation mechanics.
---

# REVLoans Contract Mechanics

## Problem

Building loan functionality for revnets requires understanding the REVLoans contract's
specific mechanics: how collateral works (burn vs lock), fee structures, and the
functions for borrowing, repaying, and refinancing.

## Context / Trigger Conditions

- Implementing borrow flow in a revnet UI
- Building repay or refinance functionality
- Explaining how loan fees work to users
- Calculating prepaid fee amounts
- Understanding collateral mechanics (why tokens are burned, not locked)
- Implementing liquidation detection

## Solution

### Contract Constants

```solidity
// Liquidation timeline
uint256 constant LOAN_LIQUIDATION_DURATION = 3650 days  // 10 years

// Prepaid fee bounds (basis points)
uint256 constant MIN_PREPAID_FEE_PERCENT = 25   // 0.25% minimum (6 months)
uint256 constant MAX_PREPAID_FEE_PERCENT = 500  // 5% maximum (10 years)

// REV protocol fee on prepaid amount
uint256 constant REV_PREPAID_FEE_PERCENT = 10   // 0.1% to REV
```

### Fee Structure

When a loan is taken:

1. **Prepaid Fee** (2.5% - 50%): Paid upfront, covers interest for prepaid duration
2. **REV Fee** (0.1%): Goes to REV protocol from prepaid amount
3. **Internal Fee** (2.5%): Added back to treasury as revenue

```
Total Fee = prepaidFee + revFee
Net to Borrower = borrowAmount - prepaidFee - revFee
Treasury Impact = -borrowAmount + internalFee
```

### Key Functions

#### borrowFrom - Take a Loan

```solidity
function borrowFrom(
    uint256 projectId,
    address terminal,
    address token,
    uint256 amount,           // Amount to borrow (in base token)
    uint256 collateral,       // Tokens to lock as collateral
    address beneficiary,      // Who receives borrowed funds
    uint256 prepaidFeePercent // Fee percent (25-500 basis points)
) external returns (uint256 loanId)
```

**Collateral Mechanics:**
- Collateral tokens are **BURNED** at origination, not locked
- This is key: the loan is secured by the right to remint tokens on repayment
- Burning increases floor price for all remaining holders

#### repayLoan - Repay and Unlock Collateral

```solidity
function repayLoan(
    uint256 loanId,
    uint256 collateralToReturn, // Portion of collateral to unlock
    address beneficiary         // Who receives the unlocked tokens
) external payable
```

**Repayment Mechanics:**
- Can repay partially (return some collateral)
- Tokens are **REMINTED** to beneficiary pro rata
- Repayment amount = proportional share of original borrow

```
repaymentRequired = (collateralToReturn / totalCollateral) * borrowAmount
```

#### reallocateCollateralFromLoan - Refinance

```solidity
function reallocateCollateralFromLoan(
    uint256 loanId,
    uint256 collateralToReallocate, // Collateral to move
    uint256 minBorrowAmount,        // Min additional borrow (slippage)
    address beneficiary,            // Who receives new funds
    uint256 newPrepaidFeePercent    // New prepaid duration
) external returns (uint256 newLoanId)
```

**Refinancing Mechanics:**
- Extracts value from appreciated collateral
- Original loan collateral partially/fully moved to new loan
- "Headroom" = borrowable amount - current debt

```typescript
// Calculate headroom
const borrowableNow = revLoans.borrowableAmountFrom(projectId, collateral, ...)
const headroom = borrowableNow - originalBorrowAmount
// If headroom > 0, can refinance to extract the difference
```

#### liquidateExpiredLoansFrom - Liquidate Old Loans

```solidity
function liquidateExpiredLoansFrom(
    uint256 projectId,
    uint256[] calldata loanIds,
    address payable beneficiary
) external
```

**Liquidation Mechanics:**
- Only callable after `LOAN_LIQUIDATION_DURATION` (10 years)
- Collateral is permanently burned (already was, just can't be reclaimed)
- Original borrowed funds were already withdrawn

### Calculating Borrowable Amount

The amount borrowable for a given collateral depends on the current cash-out value:

```typescript
// On-chain: REVLoans.borrowableAmountFrom()
function borrowableAmountFrom(
    uint256 projectId,
    uint256 collateral,      // Token amount as collateral
    uint256 decimals,        // Token decimals (18 for ETH)
    uint256 currency         // 1 = ETH, 2 = USDC
) external view returns (uint256)

// The borrowable amount ≈ cash-out value of collateral
// Uses bonding curve formula internally
```

### Loan State Tracking

Each loan is an ERC-721 NFT with this state:

```solidity
struct REVLoan {
    uint256 projectId;
    uint256 collateral;       // Remaining collateral
    uint256 borrowAmount;     // Original borrow amount
    uint256 prepaidDuration;  // Seconds of prepaid time remaining
    uint256 prepaidFeePercent;
    uint256 createdAt;        // Timestamp
    address terminal;
    address token;
    string tokenUri;
}
```

### Solvency Guarantee

From the academic whitepaper:

> "The revnet remains solvent for any sequence of loans, regardless of their
> number, sizes, or whether they default."

This is because:
1. Collateral is burned at origination (reduces supply)
2. Borrow amount ≤ cash-out value of burned collateral
3. Treasury backing never drops below zero

### UI Implementation Pattern

```typescript
// BorrowDialog flow
function BorrowDialog({ projectId, userBalance }) {
  const [collateral, setCollateral] = useState(0n)

  // Get borrowable amount for selected collateral
  const { data: borrowable } = useReadContract({
    address: REVLOANS_ADDRESS,
    abi: revLoansAbi,
    functionName: 'borrowableAmountFrom',
    args: [projectId, collateral, 18, 1],
  })

  // Calculate fees
  const prepaidFeePercent = 250 // 2.5% = 6 months
  const prepaidFee = (borrowable * BigInt(prepaidFeePercent)) / 10000n
  const revFee = (prepaidFee * 10n) / 10000n // 0.1%
  const netReceived = borrowable - prepaidFee - revFee

  // Execute borrow
  const { write: borrow } = useContractWrite({
    address: REVLOANS_ADDRESS,
    abi: revLoansAbi,
    functionName: 'borrowFrom',
    args: [projectId, terminal, token, borrowable, collateral, beneficiary, prepaidFeePercent],
  })

  return (
    <Dialog>
      <CollateralInput value={collateral} max={userBalance} onChange={setCollateral} />
      <BorrowableDisplay amount={borrowable} />
      <FeeBreakdown prepaid={prepaidFee} rev={revFee} net={netReceived} />
      <Button onClick={() => borrow()}>Borrow</Button>
    </Dialog>
  )
}
```

## Verification

1. Check `loanOf(loanId)` returns correct state after borrow
2. Verify `borrowableAmountFrom` matches expected cash-out value
3. Test partial repayment correctly returns proportional collateral
4. Confirm refinance extracts correct headroom amount

## Example

Complete borrow transaction:

```typescript
import { revLoansAbi } from '@/abi/revLoans'

async function borrowFromRevnet(
  wallet: WalletClient,
  params: {
    projectId: bigint
    terminal: Address
    token: Address
    collateral: bigint
    prepaidMonths: number // 6-120 months
  }
) {
  // Calculate prepaid fee percent (25 BPS = 6 months, 500 BPS = 10 years)
  const prepaidFeePercent = Math.min(
    500,
    Math.max(25, Math.floor(params.prepaidMonths / 6 * 25))
  )

  // Get borrowable amount
  const borrowable = await revLoans.read.borrowableAmountFrom([
    params.projectId,
    params.collateral,
    18n,
    1n
  ])

  // Execute borrow
  const txHash = await wallet.writeContract({
    address: REVLOANS_ADDRESS,
    abi: revLoansAbi,
    functionName: 'borrowFrom',
    args: [
      params.projectId,
      params.terminal,
      params.token,
      borrowable,
      params.collateral,
      wallet.account.address, // beneficiary
      BigInt(prepaidFeePercent)
    ]
  })

  return txHash
}
```

## Notes

- Loans are non-custodial: no one can take your collateral except you (until liquidation)
- Collateral burn is what makes loans "self-liquidating" - they secure themselves
- The 10-year liquidation duration is extremely long - most DeFi loans liquidate quickly
- Prepaid fee scales linearly: 2.5% for 6 months, 5% for 10 years
- Interest after prepaid period: 5% annual, added to repayment amount
- Multi-chain: loans exist on specific chains, can't be moved cross-chain

## References

- [REVLoans.sol](https://github.com/rev-net/revnet-core-v5/blob/main/src/REVLoans.sol)
- [useBorrowDialog.tsx](https://github.com/rev-net/revnet-app/blob/main/src/app/[slug]/components/Value/hooks/useBorrowDialog.tsx)
- Whitepaper: "Cryptoeconomics of Revnets" - Section on Loan Solvency

### jb-ruleset-timeline-ui/SKILL.md

---
name: jb-ruleset-timeline-ui
description: Visual timeline explorer for Juicebox project ruleset history. Shows configuration evolution, upcoming changes, and enables ruleset comparison.
---

# Juicebox V5 Ruleset Timeline UI

Visual timeline explorer for Juicebox project ruleset history. Shows the evolution of project configurations over time.

## Uses Shared Components

This skill uses components from `/shared/`:

| Component | Purpose |
|-----------|---------|
| `styles.css` | Dark theme, cards, buttons, badges |
| `wallet-utils.js` | Chain config, formatting utilities |
| `chain-config.json` | RPC URLs, contract addresses |
| `abis/JBController.json` | Ruleset query functions |

## Overview

This skill generates vanilla JS/HTML interfaces for visualizing:
- Complete ruleset history for any project
- Timeline of configuration changes
- Upcoming queued rulesets
- Ruleset approval status
- Parameter comparisons between rulesets

## Ruleset Timeline UI Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Juicebox Ruleset Timeline</title>
  <link rel="stylesheet" href="/shared/styles.css">
  <style>
    /* Timeline-specific styles */
    .project-header { display: none; }
    .project-header.visible { display: block; }
    .project-name { font-size: 1.5rem; font-weight: 600; color: var(--text-secondary); }
    .project-id { color: var(--text-muted); margin-top: 5px; }

    .timeline-container { position: relative; padding-left: 40px; }
    .timeline-line { position: absolute; left: 15px; top: 0; bottom: 0; width: 2px; background: linear-gradient(180deg, var(--jb-yellow) 0%, var(--border-color) 100%); }

    .ruleset-card { position: relative; border-left: 3px solid var(--border-color); margin-bottom: var(--space-md); }
    .ruleset-card.current { border-left-color: var(--success); background: linear-gradient(90deg, var(--success-bg) 0%, var(--bg-secondary) 20%); }
    .ruleset-card.upcoming { border-left-color: var(--jb-yellow); background: linear-gradient(90deg, rgba(255,204,0,0.1) 0%, var(--bg-secondary) 20%); }
    .ruleset-card.past { opacity: 0.7; }

    .timeline-dot { position: absolute; left: -33px; top: 20px; width: 16px; height: 16px; border-radius: 50%; background: var(--border-color); border: 3px solid var(--bg-secondary); }
    .ruleset-card.current .timeline-dot { background: var(--success); }
    .ruleset-card.upcoming .timeline-dot { background: var(--jb-yellow); }

    .ruleset-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: var(--space-md); }
    .ruleset-title { font-size: 1.1rem; font-weight: 600; color: var(--text-secondary); }
    .ruleset-status { padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600; }
    .ruleset-status.current { background: var(--success-bg); color: var(--success); }
    .ruleset-status.upcoming { background: rgba(255,204,0,0.2); color: var(--jb-yellow); }
    .ruleset-status.past { background: rgba(136,136,136,0.2); color: var(--text-muted); }
    .ruleset-status.pending { background: var(--warning-bg); color: var(--warning); }

    .ruleset-dates { display: flex; gap: 20px; margin-bottom: var(--space-md); font-size: 13px; color: var(--text-muted); }
    .params-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); gap: var(--space-md); }
    .param-item { background: var(--bg-tertiary); padding: 12px; border-radius: var(--radius-md); }
    .param-label { font-size: 11px; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 5px; }
    .param-value { font-size: 14px; font-weight: 600; color: var(--text-secondary); }
    .param-value.changed { color: var(--jb-yellow); }

    .expand-btn { background: none; border: 1px solid var(--border-color); color: var(--text-muted); padding: 8px 16px; border-radius: 6px; cursor: pointer; margin-top: var(--space-md); font-size: 13px; }
    .expand-btn:hover { border-color: var(--jb-yellow); color: var(--jb-yellow); }
    .expanded-details { display: none; margin-top: var(--space-md); padding-top: var(--space-md); border-top: 1px solid var(--border-color); }
    .expanded-details.visible { display: block; }

    .legend { display: flex; gap: 20px; margin-bottom: var(--space-md); font-size: 13px; }
    .legend-item { display: flex; align-items: center; gap: 8px; }
    .legend-dot { width: 12px; height: 12px; border-radius: 50%; }
    .legend-dot.current { background: var(--success); }
    .legend-dot.upcoming { background: var(--jb-yellow); }
    .legend-dot.past { background: #666; }

    .compare-btn { background: var(--bg-tertiary); border: 1px solid var(--border-color); color: var(--text-primary); padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 12px; margin-left: 10px; }
    .compare-btn:hover { border-color: var(--jb-yellow); }

    .compare-modal { display: none; position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,0.8); z-index: 1000; padding: 20px; overflow-y: auto; }
    .compare-modal.visible { display: flex; justify-content: center; align-items: flex-start; }
    .compare-content { background: var(--bg-secondary); border-radius: var(--radius-lg); padding: 20px; max-width: 900px; width: 100%; margin-top: 40px; }
    .compare-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-md); }
    .close-btn { background: none; border: none; color: var(--text-muted); font-size: 24px; cursor: pointer; }
    .compare-table { width: 100%; border-collapse: collapse; }
    .compare-table th, .compare-table td { padding: 12px; text-align: left; border-bottom: 1px solid var(--border-color); }
    .compare-table th { color: var(--text-muted); font-weight: 500; }
    .compare-table td.changed { color: var(--jb-yellow); }
  </style>
</head>
<body>
  <div class="container">
    <h1>Ruleset Timeline</h1>

    <div class="card">
      <div class="row">
        <input type="number" id="projectId" placeholder="Project ID" min="1" style="flex: 1;">
        <select id="chainSelect" style="width: 150px;">
          <option value="1">Ethereum</option>
          <option value="10">Optimism</option>
          <option value="8453">Base</option>
          <option value="42161">Arbitrum</option>
          <option value="11155111">Sepolia</option>
        </select>
        <button onclick="loadTimeline()">Load Timeline</button>
      </div>
    </div>

    <div class="card project-header" id="projectHeader">
      <div class="project-name" id="projectName">-</div>
      <div class="project-id" id="projectIdDisplay">-</div>
    </div>

    <div class="legend" id="legend" style="display: none;">
      <div class="legend-item"><div class="legend-dot current"></div><span>Current Ruleset</span></div>
      <div class="legend-item"><div class="legend-dot upcoming"></div><span>Queued/Upcoming</span></div>
      <div class="legend-item"><div class="legend-dot past"></div><span>Past Rulesets</span></div>
    </div>

    <div id="timelineContainer"><div class="loading">Enter a project ID to load timeline</div></div>
  </div>

  <div class="compare-modal" id="compareModal">
    <div class="compare-content">
      <div class="compare-header">
        <h2>Compare Rulesets</h2>
        <button class="close-btn" onclick="closeCompare()">&times;</button>
      </div>
      <div id="compareBody"></div>
    </div>
  </div>

  <script type="module">
    import { createPublicClient, http, getContract, zeroAddress } from 'https://esm.sh/viem';
    import { CHAIN_CONFIGS, loadChainConfig } from '/shared/wallet-utils.js';

    const CONTROLLER_ABI = [
      { name: 'currentRulesetOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'projectId', type: 'uint256' }], outputs: [{ name: 'ruleset', type: 'tuple', components: [{ name: 'cycleNumber', type: 'uint256' }, { name: 'id', type: 'uint256' }, { name: 'basedOnId', type: 'uint256' }, { name: 'start', type: 'uint256' }, { name: 'duration', type: 'uint256' }, { name: 'weight', type: 'uint256' }, { name: 'weightCutPercent', type: 'uint256' }, { name: 'approvalHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }, { name: 'metadata', type: 'tuple', components: [{ name: 'reservedRate', type: 'uint256' }, { name: 'cashOutTaxRate', type: 'uint256' }, { name: 'baseCurrency', type: 'uint256' }, { name: 'pausePay', type: 'bool' }, { name: 'pauseCashOut', type: 'bool' }, { name: 'pauseTransfers', type: 'bool' }, { name: 'allowOwnerMinting', type: 'bool' }, { name: 'allowTerminalMigration', type: 'bool' }, { name: 'allowSetTerminals', type: 'bool' }, { name: 'allowSetController', type: 'bool' }, { name: 'allowAddAccountingContexts', type: 'bool' }, { name: 'allowAddPriceFeed', type: 'bool' }, { name: 'ownerMustSendPayouts', type: 'bool' }, { name: 'holdFees', type: 'bool' }, { name: 'useTotalSurplusForCashOuts', type: 'bool' }, { name: 'useDataHookForPay', type: 'bool' }, { name: 'useDataHookForCashOut', type: 'bool' }, { name: 'dataHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }] },
      { name: 'upcomingRulesetOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'projectId', type: 'uint256' }], outputs: [{ name: 'ruleset', type: 'tuple', components: [{ name: 'cycleNumber', type: 'uint256' }, { name: 'id', type: 'uint256' }, { name: 'basedOnId', type: 'uint256' }, { name: 'start', type: 'uint256' }, { name: 'duration', type: 'uint256' }, { name: 'weight', type: 'uint256' }, { name: 'weightCutPercent', type: 'uint256' }, { name: 'approvalHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }, { name: 'metadata', type: 'tuple', components: [{ name: 'reservedRate', type: 'uint256' }, { name: 'cashOutTaxRate', type: 'uint256' }, { name: 'baseCurrency', type: 'uint256' }, { name: 'pausePay', type: 'bool' }, { name: 'pauseCashOut', type: 'bool' }, { name: 'pauseTransfers', type: 'bool' }, { name: 'allowOwnerMinting', type: 'bool' }, { name: 'allowTerminalMigration', type: 'bool' }, { name: 'allowSetTerminals', type: 'bool' }, { name: 'allowSetController', type: 'bool' }, { name: 'allowAddAccountingContexts', type: 'bool' }, { name: 'allowAddPriceFeed', type: 'bool' }, { name: 'ownerMustSendPayouts', type: 'bool' }, { name: 'holdFees', type: 'bool' }, { name: 'useTotalSurplusForCashOuts', type: 'bool' }, { name: 'useDataHookForPay', type: 'bool' }, { name: 'useDataHookForCashOut', type: 'bool' }, { name: 'dataHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }] },
      { name: 'latestQueuedRulesetOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'projectId', type: 'uint256' }], outputs: [{ name: 'ruleset', type: 'tuple', components: [{ name: 'cycleNumber', type: 'uint256' }, { name: 'id', type: 'uint256' }, { name: 'basedOnId', type: 'uint256' }, { name: 'start', type: 'uint256' }, { name: 'duration', type: 'uint256' }, { name: 'weight', type: 'uint256' }, { name: 'weightCutPercent', type: 'uint256' }, { name: 'approvalHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }, { name: 'metadata', type: 'tuple', components: [{ name: 'reservedRate', type: 'uint256' }, { name: 'cashOutTaxRate', type: 'uint256' }, { name: 'baseCurrency', type: 'uint256' }, { name: 'pausePay', type: 'bool' }, { name: 'pauseCashOut', type: 'bool' }, { name: 'pauseTransfers', type: 'bool' }, { name: 'allowOwnerMinting', type: 'bool' }, { name: 'allowTerminalMigration', type: 'bool' }, { name: 'allowSetTerminals', type: 'bool' }, { name: 'allowSetController', type: 'bool' }, { name: 'allowAddAccountingContexts', type: 'bool' }, { name: 'allowAddPriceFeed', type: 'bool' }, { name: 'ownerMustSendPayouts', type: 'bool' }, { name: 'holdFees', type: 'bool' }, { name: 'useTotalSurplusForCashOuts', type: 'bool' }, { name: 'useDataHookForPay', type: 'bool' }, { name: 'useDataHookForCashOut', type: 'bool' }, { name: 'dataHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }, { name: 'approvalStatus', type: 'uint256' }] },
      { name: 'allRulesetsOf', type: 'function', stateMutability: 'view', inputs: [{ name: 'projectId', type: 'uint256' }, { name: 'startingId', type: 'uint256' }, { name: 'size', type: 'uint256' }], outputs: [{ name: '', type: 'tuple[]', components: [{ name: 'ruleset', type: 'tuple', components: [{ name: 'cycleNumber', type: 'uint256' }, { name: 'id', type: 'uint256' }, { name: 'basedOnId', type: 'uint256' }, { name: 'start', type: 'uint256' }, { name: 'duration', type: 'uint256' }, { name: 'weight', type: 'uint256' }, { name: 'weightCutPercent', type: 'uint256' }, { name: 'approvalHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }, { name: 'metadata', type: 'tuple', components: [{ name: 'reservedRate', type: 'uint256' }, { name: 'cashOutTaxRate', type: 'uint256' }, { name: 'baseCurrency', type: 'uint256' }, { name: 'pausePay', type: 'bool' }, { name: 'pauseCashOut', type: 'bool' }, { name: 'pauseTransfers', type: 'bool' }, { name: 'allowOwnerMinting', type: 'bool' }, { name: 'allowTerminalMigration', type: 'bool' }, { name: 'allowSetTerminals', type: 'bool' }, { name: 'allowSetController', type: 'bool' }, { name: 'allowAddAccountingContexts', type: 'bool' }, { name: 'allowAddPriceFeed', type: 'bool' }, { name: 'ownerMustSendPayouts', type: 'bool' }, { name: 'holdFees', type: 'bool' }, { name: 'useTotalSurplusForCashOuts', type: 'bool' }, { name: 'useDataHookForPay', type: 'bool' }, { name: 'useDataHookForCashOut', type: 'bool' }, { name: 'dataHook', type: 'address' }, { name: 'metadata', type: 'uint256' }] }] }] }
    ];

    let allRulesets = [];
    let currentRulesetId = null;

    // Expose functions globally
    window.loadTimeline = loadTimeline;
    window.toggleDetails = toggleDetails;
    window.compareRulesets = compareRulesets;
    window.closeCompare = closeCompare;

    async function loadTimeline() {
      const projectId = document.getElementById('projectId').value;
      const chainId = parseInt(document.getElementById('chainSelect').value);

      if (!projectId) { alert('Please enter a project ID'); return; }

      const container = document.getElementById('timelineContainer');
      container.innerHTML = '<div class="loading"><div class="spinner"></div>Loading ruleset history...</div>';

      try {
        const config = await loadChainConfig();
        const chainConfig = config.chains[chainId];
        const chain = CHAIN_CONFIGS[chainId];

        const client = createPublicClient({ chain, transport: http(chainConfig.rpc) });
        const controllerAddress = chainConfig.contracts.JBController;

        const controller = getContract({ address: controllerAddress, abi: CONTROLLER_ABI, client });

        // Load project name
        document.getElementById('projectName').textContent = `Project ${projectId}`;
        document.getElementById('projectIdDisplay').textContent = `ID: ${projectId} on ${chainConfig.name}`;
        document.getElementById('projectHeader').classList.add('visible');

        // Load current ruleset
        const [currentRuleset, currentMetadata] = await controller.read.currentRulesetOf([BigInt(projectId)]);
        currentRulesetId = currentRuleset.id.toString();

        // Load upcoming and queued rulesets
        let upcomingRuleset = null, queuedRuleset = null;
        try {
          const [upcoming, upcomingMeta] = await controller.read.upcomingRulesetOf([BigInt(projectId)]);
          if (upcoming.id.toString() !== currentRulesetId) {
            upcomingRuleset = { ruleset: upcoming, metadata: upcomingMeta, status: 'upcoming' };
          }
        } catch (e) {}

        try {
          const [queued, queuedMeta, approvalStatus] = await controller.read.latestQueuedRulesetOf([BigInt(projectId)]);
          const queuedId = queued.id.toString();
          if (queuedId !== currentRulesetId && (!upcomingRuleset || queuedId !== upcomingRuleset.ruleset.id.toString())) {
            queuedRuleset = { ruleset: queued, metadata: queuedMeta, approvalStatus, status: 'pending' };
          }
        } catch (e) {}

        // Load historical rulesets
        const historicalRulesets = await controller.read.allRulesetsOf([BigInt(projectId), 0n, 50n]);

        // Combine and sort
        allRulesets = [];
        if (queuedRuleset) allRulesets.push(queuedRuleset);
        if (upcomingRuleset) allRulesets.push(upcomingRuleset);
        allRulesets.push({ ruleset: currentRuleset, metadata: currentMetadata, status: 'current' });

        for (const rs of historicalRulesets) {
          if (rs.ruleset.id.toString() !== currentRulesetId) {
            if (!allRulesets.find(r => r.ruleset.id.toString() === rs.ruleset.id.toString())) {
              allRulesets.push({ ...rs, status: 'past' });
            }
          }
        }

        allRulesets.sort((a, b) => Number(b.ruleset.start) - Number(a.ruleset.start));
        renderTimeline();
        document.getElementById('legend').style.display = 'flex';

      } catch (error) {
        console.error(error);
        container.innerHTML = `<div class="empty">Error loading rulesets: ${error.message}</div>`;
      }
    }

    function renderTimeline() {
      const container = document.getElementById('timelineContainer');
      if (allRulesets.length === 0) {
        container.innerHTML = '<div class="empty">No rulesets found for this project</div>';
        return;
      }

      let html = '<div class="timeline-container"><div class="timeline-line"></div>';

      allRulesets.forEach((rs, index) => {
        const { ruleset, metadata, status, approvalStatus } = rs;
        const startDate = new Date(Number(ruleset.start) * 1000);
        const endDate = ruleset.duration > 0n ? new Date((Number(ruleset.start) + Number(ruleset.duration)) * 1000) : null;
        const statusLabel = status === 'pending' ? getApprovalStatusLabel(approvalStatus) : status;

        html += `
          <div class="card ruleset-card ${status}">
            <div class="timeline-dot"></div>
            <div class="ruleset-header">
              <div>
                <div class="ruleset-title">Ruleset #${ruleset.cycleNumber.toString()}
                  ${index < allRulesets.length - 1 ? `<button class="compare-btn" onclick="compareRulesets(${index}, ${index + 1})">Compare with previous</button>` : ''}
                </div>
              </div>
              <span class="ruleset-status ${status}">${statusLabel}</span>
            </div>
            <div class="ruleset-dates">
              <span>Start: ${startDate.toLocaleString()}</span>
              ${endDate ? `<span>End: ${endDate.toLocaleString()}</span>` : '<span>Duration: Indefinite</span>'}
              ${ruleset.duration > 0n ? `<span>Cycle: ${formatDuration(Number(ruleset.duration))}</span>` : ''}
            </div>
            <div class="params-grid">
              <div class="param-item"><div class="param-label">Weight</div><div class="param-value">${formatWeight(ruleset.weight)}</div></div>
              <div class="param-item"><div class="param-label">Weight Cut %</div><div class="param-value">${(Number(ruleset.weightCutPercent) / 10000000).toFixed(2)}%</div></div>
              <div class="param-item"><div class="param-label">Reserved Rate</div><div class="param-value">${(Number(metadata.reservedRate) / 100).toFixed(2)}%</div></div>
              <div class="param-item"><div class="param-label">Cash Out Tax</div><div class="param-value">${(Number(metadata.cashOutTaxRate) / 100).toFixed(2)}%</div></div>
            </div>
            <button class="expand-btn" onclick="toggleDetails(${index})">Show more details</button>
            <div class="expanded-details" id="details-${index}">
              <div class="params-grid">
                <div class="param-item"><div class="param-label">Pause Pay</div><div class="param-value">${metadata.pausePay ? 'Yes' : 'No'}</div></div>
                <div class="param-item"><div class="param-label">Pause Cash Out</div><div class="param-value">${metadata.pauseCashOut ? 'Yes' : 'No'}</div></div>
                <div class="param-item"><div class="param-label">Owner Minting</div><div class="param-value">${metadata.allowOwnerMinting ? 'Allowed' : 'Disabled'}</div></div>
                <div class="param-item"><div class="param-label">Terminal Migration</div><div class="param-value">${metadata.allowTerminalMigration ? 'Allowed' : 'Disabled'}</div></div>
                <div class="param-item"><div class="param-label">Set Terminals</div><div class="param-value">${metadata.allowSetTerminals ? 'Allowed' : 'Disabled'}</div></div>
                <div class="param-item"><div class="param-label">Set Controller</div><div class="param-value">${metadata.allowSetController ? 'Allowed' : 'Disabled'}</div></div>
                <div class="param-item"><div class="param-label">Hold Fees</div><div class="param-value">${metadata.holdFees ? 'Yes' : 'No'}</div></div>
                <div class="param-item"><div class="param-label">Data Hook (Pay)</div><div class="param-value">${metadata.useDataHookForPay ? 'Enabled' : 'Disabled'}</div></div>
                <div class="param-item"><div class="param-label">Data Hook (Cash Out)</div><div class="param-value">${metadata.useDataHookForCashOut ? 'Enabled' : 'Disabled'}</div></div>
                ${metadata.dataHook !== zeroAddress ? `<div class="param-item"><div class="param-label">Data Hook</div><div class="param-value mono" style="font-size: 11px;">${metadata.dataHook}</div></div>` : ''}
                ${ruleset.approvalHook !== zeroAddress ? `<div class="param-item"><div class="param-label">Approval Hook</div><div class="param-value mono" style="font-size: 11px;">${ruleset.approvalHook}</div></div>` : ''}
              </div>
            </div>
          </div>`;
      });

      html += '</div>';
      container.innerHTML = html;
    }

    function toggleDetails(index) {
      const details = document.getElementById(`details-${index}`);
      details.classList.toggle('visible');
      const btn = details.previousElementSibling;
      btn.textContent = details.classList.contains('visible') ? 'Hide details' : 'Show more details';
    }

    function compareRulesets(index1, index2) {
      const rs1 = allRulesets[index1], rs2 = allRulesets[index2];
      const fields = [
        { key: 'weight', label: 'Weight', format: formatWeight },
        { key: 'weightCutPercent', label: 'Weight Cut %', format: v => (Number(v) / 10000000).toFixed(2) + '%' },
        { key: 'duration', label: 'Duration', format: v => Number(v) === 0 ? 'Indefinite' : formatDuration(Number(v)) },
        { key: 'reservedRate', label: 'Reserved Rate', format: v => (Number(v) / 100).toFixed(2) + '%', metadata: true },
        { key: 'cashOutTaxRate', label: 'Cash Out Tax', format: v => (Number(v) / 100).toFixed(2) + '%', metadata: true },
        { key: 'pausePay', label: 'Pause Pay', format: v => v ? 'Yes' : 'No', metadata: true },
        { key: 'pauseCashOut', label: 'Pause Cash Out', format: v => v ? 'Yes' : 'No', metadata: true },
        { key: 'allowOwnerMinting', label: 'Owner Minting', format: v => v ? 'Allowed' : 'Disabled', metadata: true },
      ];

      let html = `<table class="compare-table"><thead><tr><th>Parameter</th><th>Ruleset #${rs1.ruleset.cycleNumber.toString()}</th><th>Ruleset #${rs2.ruleset.cycleNumber.toString()}</th></tr></thead><tbody>`;

      fields.forEach(field => {
        const val1 = field.metadata ? rs1.metadata[field.key] : rs1.ruleset[field.key];
        const val2 = field.metadata ? rs2.metadata[field.key] : rs2.ruleset[field.key];
        const f1 = field.format(val1), f2 = field.format(val2);
        html += `<tr><td>${field.label}</td><td class="${f1 !== f2 ? 'changed' : ''}">${f1}</td><td>${f2}</td></tr>`;
      });

      html += '</tbody></table>';
      document.getElementById('compareBody').innerHTML = html;
      document.getElementById('compareModal').classList.add('visible');
    }

    function closeCompare() { document.getElementById('compareModal').classList.remove('visible'); }

    function formatWeight(weight) {
      const tokens = Number(weight) / 1e18;
      if (tokens >= 1000000) return (tokens / 1000000).toFixed(2) + 'M';
      if (tokens >= 1000) return (tokens / 1000).toFixed(2) + 'K';
      return tokens.toFixed(4);
    }

    function formatDuration(seconds) {
      if (seconds < 3600) return Math.round(seconds / 60) + ' minutes';
      if (seconds < 86400) return Math.round(seconds / 3600) + ' hours';
      if (seconds < 604800) return Math.round(seconds / 86400) + ' days';
      return Math.round(seconds / 604800) + ' weeks';
    }

    function getApprovalStatusLabel(status) {
      const labels = { 0: 'Empty', 1: 'Upcoming', 2: 'Active', 3: 'ApprovalExpected', 4: 'Approved', 5: 'Failed' };
      return labels[Number(status)] || 'pending';
    }

    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeCompare(); });
    document.getElementById('compareModal').addEventListener('click', (e) => { if (e.target.id === 'compareModal') closeCompare(); });
  </script>
</body>
</html>
```

## Key Features

### Timeline Visualization
- Vertical timeline with visual indicators
- Color-coded status (current, upcoming, past)
- Chronological ordering

### Ruleset Comparison
- Side-by-side parameter comparison
- Highlights changed values
- Compare any two rulesets

### Detailed Information
- Expandable details for each ruleset
- All metadata fields displayed
- Approval hook status

## Data Sources

The timeline uses on-chain data via:
- `currentRulesetOf()` - Active ruleset
- `upcomingRulesetOf()` - Next ruleset
- `latestQueuedRulesetOf()` - Queued with approval status
- `allRulesetsOf()` - Historical rulesets

## Related Skills

- `/jb-explorer-ui` - Contract read/write interface
- `/jb-event-explorer-ui` - Event history
- `/jb-query` - Query project data via CLI

### jb-ruleset/SKILL.md

---
name: jb-ruleset
description: Configure and queue Juicebox V5 rulesets. Design ruleset parameters including issuance rate, reserved rate, cash out tax rate, splits, payout limits, and approval hooks. Generate scripts for queueing new rulesets.
---

# Juicebox V5 Ruleset Configuration

Design and queue rulesets for Juicebox V5 projects.

## What Are Rulesets?

Rulesets are time-bounded configuration packages that define project behavior:
- **Token economics**: Weight (minting rate), reserved rate
- **Cash out behavior**: Cash out tax rate
- **Fund distribution**: Payout limits, splits
- **Governance**: Approval hooks for change control

When a ruleset ends, the next queued ruleset becomes active. If no ruleset is queued, the current one recycles (with optional issuance cut).

## Ruleset Parameters

### JBRuleset (Read-Only State)

```solidity
struct JBRuleset {
    uint256 cycleNumber;        // Increments each cycle
    uint256 id;                 // Unique ruleset ID
    uint256 basedOnId;          // Previous ruleset ID
    uint256 start;              // Start timestamp
    uint256 duration;           // Duration (0 = indefinite)
    uint256 weight;             // Token minting weight (18 decimals)
    uint256 weightCutPercent;   // Weight cut per cycle (0-1000000000, where 1e9 = 100%)
    IJBRulesetApprovalHook approvalHook;
    JBRulesetMetadata metadata;
}
```

### JBRulesetMetadata

```solidity
struct JBRulesetMetadata {
    uint256 reservedRate;       // Reserved tokens (0-10000, where 10000 = 100%)
    uint256 cashOutTaxRate;     // Tax on cash outs (0-10000)
    uint256 baseCurrency;       // Base currency for accounting
    bool pausePay;              // Pause payments
    bool pauseCashOut;          // Pause cash outs
    bool pauseTransfers;        // Pause token transfers
    bool allowOwnerMinting;     // Owner can mint tokens
    bool allowTerminalMigration;
    bool allowSetTerminals;
    bool allowSetController;
    bool allowAddAccountingContexts;
    bool allowAddPriceFeed;
    bool ownerMustSendPayouts;
    bool holdFees;              // Hold fees for potential refund
    bool useTotalSurplusForCashOuts;
    bool useDataHookForPay;     // Enable pay data hook
    bool useDataHookForCashOut; // Enable cash out data hook
    address dataHook;           // Data hook address
    uint256 metadata;           // Custom metadata bits
}
```

## Queue Rulesets

Use `JBController.queueRulesetsOf()` to queue future rulesets:

```solidity
function queueRulesetsOf(
    uint256 projectId,
    JBRulesetConfig[] calldata rulesetConfigurations,
    string calldata memo
) external returns (uint256 rulesetId);
```

## Configuration Examples

### Basic Ruleset (Indefinite Duration)

```solidity
JBRulesetMetadata memory metadata = JBRulesetMetadata({
    reservedRate: 1000,         // 10% reserved
    cashOutTaxRate: 0,          // No cash out tax
    baseCurrency: uint32(uint160(JBConstants.NATIVE_TOKEN)),
    pausePay: false,
    pauseCashOut: false,
    pauseTransfers: false,
    allowOwnerMinting: false,
    allowTerminalMigration: false,
    allowSetTerminals: false,
    allowSetController: false,
    allowAddAccountingContexts: false,
    allowAddPriceFeed: false,
    ownerMustSendPayouts: false,
    holdFees: false,
    useTotalSurplusForCashOuts: false,
    useDataHookForPay: false,
    useDataHookForCashOut: false,
    dataHook: address(0),
    metadata: 0
});

JBRulesetConfig memory config = JBRulesetConfig({
    mustStartAtOrAfter: 0,
    duration: 0,                // Indefinite
    weight: 1e18,               // 1 token per unit
    weightCutPercent: 0,
    approvalHook: IJBRulesetApprovalHook(address(0)),
    metadata: metadata,
    splitGroups: new JBSplitGroup[](0),
    fundAccessLimitGroups: new JBFundAccessLimitGroup[](0)
});
```

### Weekly Cycles with Weight Cut

```solidity
JBRulesetConfig memory config = JBRulesetConfig({
    mustStartAtOrAfter: 0,
    duration: 7 days,           // 1 week cycles
    weight: 1000e18,            // Start at 1000 tokens/ETH
    weightCutPercent: 50000000, // 5% weight cut per cycle (50000000 / 1e9)
    approvalHook: IJBRulesetApprovalHook(address(0)),
    metadata: metadata,
    splitGroups: splitGroups,
    fundAccessLimitGroups: fundAccessLimits
});
```

### With Approval Hook (3-Day Delay)

```solidity
// JBDeadline requires 3 days notice for ruleset changes
IJBRulesetApprovalHook approvalHook = IJBRulesetApprovalHook(JB_DEADLINE);

JBRulesetConfig memory config = JBRulesetConfig({
    mustStartAtOrAfter: 0,
    duration: 30 days,
    weight: 1e18,
    weightCutPercent: 0,
    approvalHook: approvalHook,  // Requires advance notice
    metadata: metadata,
    splitGroups: splitGroups,
    fundAccessLimitGroups: fundAccessLimits
});
```

### With Data Hook

```solidity
JBRulesetMetadata memory metadata = JBRulesetMetadata({
    // ... other fields
    useDataHookForPay: true,
    useDataHookForCashOut: false,
    dataHook: address(myBuybackHook),
    // ...
});
```

## Splits Configuration

### Payout Splits

Distribute funds when payouts are triggered:

```solidity
JBSplit[] memory payoutSplits = new JBSplit[](2);

// 50% to treasury
payoutSplits[0] = JBSplit({
    preferAddToBalance: false,
    percent: 500_000_000,       // 50% (out of 1e9)
    projectId: 0,               // Not a project
    beneficiary: payable(treasuryAddress),
    lockedUntil: 0,
    hook: IJBSplitHook(address(0))
});

// 50% to another project
payoutSplits[1] = JBSplit({
    preferAddToBalance: true,   // Add to balance, not pay
    percent: 500_000_000,
    projectId: otherProjectId,
    beneficiary: payable(address(0)),
    lockedUntil: 0,
    hook: IJBSplitHook(address(0))
});

JBSplitGroup[] memory splitGroups = new JBSplitGroup[](1);
splitGroups[0] = JBSplitGroup({
    groupId: 1,                 // Payout splits group
    splits: payoutSplits
});
```

### Reserved Token Splits

Distribute reserved tokens:

```solidity
JBSplit[] memory reservedSplits = new JBSplit[](1);

reservedSplits[0] = JBSplit({
    preferAddToBalance: false,
    percent: 1_000_000_000,     // 100%
    projectId: 0,
    beneficiary: payable(teamMultisig),
    lockedUntil: block.timestamp + 365 days,  // Locked for 1 year
    hook: IJBSplitHook(address(0))
});

splitGroups[1] = JBSplitGroup({
    groupId: 2,                 // Reserved tokens group
    splits: reservedSplits
});
```

## Fund Access Limits

Set payout limits and surplus allowance:

```solidity
JBCurrencyAmount[] memory payoutLimits = new JBCurrencyAmount[](1);
payoutLimits[0] = JBCurrencyAmount({
    amount: 10 ether,
    currency: uint32(uint160(JBConstants.NATIVE_TOKEN))
});

JBCurrencyAmount[] memory surplusAllowances = new JBCurrencyAmount[](1);
surplusAllowances[0] = JBCurrencyAmount({
    amount: 0,                  // No discretionary access
    currency: uint32(uint160(JBConstants.NATIVE_TOKEN))
});

JBFundAccessLimitGroup[] memory fundAccessLimits = new JBFundAccessLimitGroup[](1);
fundAccessLimits[0] = JBFundAccessLimitGroup({
    terminal: address(TERMINAL),
    token: JBConstants.NATIVE_TOKEN,
    payoutLimits: payoutLimits,
    surplusAllowances: surplusAllowances
});
```

## Queue Script Example

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.23;

import {Script} from "forge-std/Script.sol";
import {IJBController} from "@bananapus/core/src/interfaces/IJBController.sol";
// ... other imports

contract QueueRuleset is Script {
    IJBController constant CONTROLLER = IJBController(0x...);
    uint256 constant PROJECT_ID = 1;

    function run() external {
        vm.startBroadcast();

        // Build ruleset config...
        JBRulesetConfig[] memory configs = new JBRulesetConfig[](1);
        configs[0] = /* config */;

        CONTROLLER.queueRulesetsOf(PROJECT_ID, configs, "Update ruleset");

        vm.stopBroadcast();
    }
}
```

## Generation Guidelines

1. **Understand current ruleset** - check existing parameters before changes
2. **Consider timing** - rulesets activate when current one ends
3. **Use approval hooks** for governance-controlled projects
4. **Configure appropriate limits** - payout limits prevent rug pulls
5. **Lock critical splits** with `lockedUntil` timestamp

## Example Prompts

- "Queue a ruleset that increases reserved rate to 20%"
- "Set up monthly payout cycles of 5 ETH max"
- "Add a 3-day approval delay for ruleset changes"
- "Configure splits to send 30% to a DAO treasury"

## Reference

- **nana-core-v5**: https://github.com/Bananapus/nana-core-v5

### jb-simplify/SKILL.md

---
name: jb-simplify
description: Checklist to simplify Juicebox project designs. Reduce custom contracts by leveraging native protocol mechanics.
---

# Juicebox V5 Simplification Checklist

Before writing custom contracts, run through this checklist to find simpler solutions.

## The Simplification Principle

> **Native mechanics > Off-the-shelf hooks > Custom hooks > Custom contracts**

Every level of abstraction you can avoid:
- Reduces deployment costs
- Reduces attack surface
- Improves UI compatibility
- Makes the project easier to audit

---

## Pre-Implementation Checklist

### 1. Do You Need a Custom Pay Hook?

| What You Want | Simpler Solution |
|---------------|------------------|
| Mint NFTs on payment | Use `nana-721-hook-v5` directly |
| Buy tokens from DEX if cheaper | Use `nana-buyback-hook-v5` directly |
| Restrict who can pay | Use off-chain allowlists or payment metadata |
| Different tokens per tier | Use 721 hook tiers with different prices |
| Cap individual payments | Consider if this is actually needed |

**Only write a custom pay hook if**: You need logic that modifies payment recording that no existing hook provides.

---

### 2. Do You Need a Custom Cash Out Hook?

| What You Want | Simpler Solution |
|---------------|------------------|
| Burn NFT to redeem | Use `nana-721-hook-v5` - it already does this |
| Pro-rata redemption against surplus | Set `cashOutTaxRate: 0` - native behavior |
| Partial redemption (bonding curve) | Set `cashOutTaxRate` to desired value |
| Time-locked redemptions | Use ruleset with `pauseCashOut: true`, queue future ruleset |
| Redemption against external pool | This might actually need a custom hook |

**Only write a custom cash out hook if**: Redemption value must come from somewhere other than project surplus.

---

### 3. Do You Need a Custom Split Hook?

| What You Want | Simpler Solution |
|---------------|------------------|
| Send to multiple addresses | Use multiple splits with direct beneficiaries |
| Send to another JB project | Set `projectId` in the split |
| Add to project balance instead of paying | Set `preferAddToBalance: true` |
| Restrict who can claim | Set beneficiary to a multisig/contract |
| Swap tokens before forwarding | **Yes, need split hook** |
| Add to LP position | **Yes, need split hook** |

**Only write a custom split hook if**: You need to transform tokens or interact with external protocols.

---

### 4. Do You Need Multiple Queued Rulesets?

| What You Want | Simpler Solution |
|---------------|------------------|
| Monthly distributions | One ruleset with `duration: 30 days` |
| Increasing/decreasing token issuance | Use `weightCutPercent` for automatic issuance cut |
| Different phases over time | Queue rulesets only for actual changes |
| Vesting over 12 months | One cycling ruleset, NOT 12 queued rulesets |

**Only queue multiple rulesets if**: Configuration actually changes between periods.

---

### 5. Do You Need Custom NFT Logic?

| What You Want | Simpler Solution |
|---------------|------------------|
| NFT minting on payment | Use `nana-721-hook-v5` directly |
| Different prices per tier | Configure tiers in 721 hook |
| Static artwork per tier | Use `encodedIPFSUri` in tier config |
| Dynamic/generative art | Implement `IJB721TokenUriResolver` only |
| Composable/layered NFTs | Implement `IJB721TokenUriResolver` only |
| On-chain SVG | Implement `IJB721TokenUriResolver` only |
| Custom minting logic | This might need a custom hook |

**Only write a custom pay/data hook if**: You need to change how the 721 hook processes payments. For custom content, use the resolver interface.

**Reference**: [banny-retail-v5](https://github.com/mejango/banny-retail-v5) shows composable NFTs using only a custom resolver.

---

### 5b. When DO You Need to Extend 721-Hook?

Extending the 721-hook (not just resolver) is necessary when you need to change **treasury mechanics**, not just content:

| What You Want | Why You Need Custom Delegate |
|---------------|------------------------------|
| Dynamic cash out weights | Redemption value changes based on outcomes |
| First-owner tracking | Rewards go to original minter, not current holder |
| Phase-based restrictions | Different rules during different game phases |
| On-chain governance for outcomes | Scorecard voting determines payouts |

**Reference**: [defifa-collection-deployer-v5](https://github.com/BallKidz/defifa-collection-deployer-v5) shows prediction games with dynamic weights.

---

### 6. Do You Need a Custom Contract at All?

| What You Want | Simpler Solution |
|---------------|------------------|
| Vesting | Payout limits + cycling rulesets |
| Treasury reserve | Surplus allowance |
| NFT-gated treasury | 721 hook + native cash outs |
| Immutable configuration | Transfer ownership to burn address |
| Multi-sig control | Set owner to Safe/multisig |
| Governance | Use existing governance frameworks |

---

## Simplification Questions

Ask these questions in order. Stop at the first "yes":

### For Payments
1. Can the 721 hook handle this? → **Use 721 hook**
2. Can the buyback hook handle this? → **Use buyback hook**
3. Can payment metadata + off-chain logic handle this? → **Use native pay**
4. → Consider custom pay hook

### For Redemptions
1. Is it just burning NFTs for surplus? → **Use 721 hook**
2. Is it just tokens for surplus? → **Use native cash out with tax rate**
3. Does value come from project surplus? → **Use native cash out**
4. → Consider custom cash out hook

### For Distributions
1. Are recipients just addresses? → **Use native splits**
2. Are recipients other JB projects? → **Use splits with projectId**
3. Do you need token transformation? → **Use split hook**
4. → Consider custom split hook

### For Time-Based Logic
1. Is it recurring at fixed intervals? → **Use cycling ruleset**
2. Is it a one-time schedule change? → **Queue one future ruleset**
3. Is it conditional on external events? → **Consider approval hook**
4. → Consider custom logic

### For NFT Content
1. Is artwork static per tier? → **Use encodedIPFSUri in tier config**
2. Need dynamic/generative art? → **Implement IJB721TokenUriResolver**
3. Need composable NFTs? → **Implement IJB721TokenUriResolver**
4. Need to change minting logic? → Consider wrapping 721 hook

### For Games/Predictions
1. Fixed redemption values per tier? → **Use standard 721-hook**
2. Outcome determines payout distribution? → **Extend 721-hook (Defifa pattern)**
3. Need on-chain outcome voting? → **Add Governor contract**
4. Rewards to original minter only? → **Track first-owner in delegate**

---

## Common Over-Engineering Mistakes

### Mistake 1: Wrapping the 721 Hook

```
❌ WRONG: Create DataHookWrapper that delegates to 721 hook
✅ RIGHT: Use 721 hook directly, achieve goals via ruleset config
```

### Mistake 2: Vesting Split Hook

```
❌ WRONG: VestingSplitHook that holds funds and releases over time
✅ RIGHT: Payout limits reset each cycle, achieving the same result
```

### Mistake 3: Queue 12 Rulesets for 12-Month Vesting

```
❌ WRONG: Queue 12 identical rulesets with different start times
✅ RIGHT: One ruleset with duration: 30 days that cycles automatically
```

### Mistake 4: Split Hook for Simple Forwarding

```
❌ WRONG: Split hook that just forwards ETH to an address
✅ RIGHT: Set the address as the split beneficiary directly
```

### Mistake 5: Custom Redemption Math

```
❌ WRONG: Custom hook calculating pro-rata share of surplus
✅ RIGHT: cashOutTaxRate: 0 gives linear redemption natively
```

### Mistake 6: Custom Hook for NFT Artwork

```
❌ WRONG: Write custom pay hook to generate dynamic NFT metadata
✅ RIGHT: Use 721 hook + custom IJB721TokenUriResolver for content only
```

---

## Complexity Cost Table

| Solution | Gas Cost | Audit Risk | UI Support |
|----------|----------|------------|------------|
| Native config only | Lowest | Lowest | Full |
| Off-the-shelf hooks | Low | Low | Full |
| Custom token URI resolver | Low | Low | Full |
| Custom split hook | Medium | Medium | Partial |
| Custom pay hook | Medium | Medium | Partial |
| Extended 721-hook delegate | Medium-High | Medium-High | Custom UI needed |
| Custom cash out hook | High | High | Limited |
| Full custom system | Highest | Highest | None |

### When Higher Complexity Is Justified

Not all complexity is bad. These patterns justify extending hooks:

| Pattern | Justification |
|---------|---------------|
| Prediction games (Defifa) | Dynamic weights can't be done any other way |
| Composable NFTs (Banny) | Resolver-only keeps treasury mechanics standard |
| Phase-based games | Rulesets + custom delegate is cleaner than alternatives |

**Key insight**: Extend hooks for **treasury mechanics**, use resolvers for **content only**.

---

## Final Checklist

Before finalizing your design, verify:

- [ ] No custom hook where a direct beneficiary works
- [ ] No split hook where multiple native splits work
- [ ] No wrapped data hook where using the hook directly works
- [ ] No multiple queued rulesets where one cycling ruleset works
- [ ] No custom vesting where payout limits work
- [ ] No custom treasury where surplus allowance works
- [ ] No custom redemption where native cash out works
- [ ] No custom pay hook where IJB721TokenUriResolver handles content needs

If all boxes are checked and you still need custom code, proceed with confidence that it's actually necessary.

---

## Related Skills

- `/jb-patterns` - Common design patterns with examples
- `/jb-project` - Project deployment
- `/jb-pay-hook` - When you DO need a custom pay hook
- `/jb-cash-out-hook` - When you DO need a custom cash out hook
- `/jb-split-hook` - When you DO need a custom split hook

### jb-split-hook/SKILL.md

---
name: jb-split-hook
description: Generate custom Juicebox V5 split hooks from natural language specifications. Creates Solidity contracts implementing IJBSplitHook with Foundry tests. Split hooks process individual payout or reserved token splits with custom logic like DeFi integrations.
---

# Juicebox V5 Split Hook Generator

Generate custom split hooks for Juicebox V5 projects based on natural language specifications.

## What Are Split Hooks?

Split hooks allow custom processing when funds are distributed through payout splits or reserved token splits. They're useful for:

- **DeFi integrations**: Route payouts to liquidity pools, staking, or yield protocols
- **Multi-recipient routing**: Split a single split further among multiple addresses
- **Token swaps**: Convert received tokens before forwarding
- **Custom accounting**: Track or transform distributions

**Note**: Split hooks can be added to **Revnets** for token distribution just like any other Juicebox project.

## V5 Split Hook Architecture

Split hooks implement a single function that receives funds optimistically and processes them.

```solidity
interface IJBSplitHook is IERC165 {
    /// @notice Process a single split with custom logic.
    /// @dev Tokens and native currency are optimistically transferred to the hook.
    /// @param context The context passed by the terminal or controller.
    function processSplitWith(JBSplitHookContext calldata context) external payable;
}
```

## JBSplitHookContext Fields

```solidity
struct JBSplitHookContext {
    address token;          // Token being distributed (address(0) for native)
    uint256 amount;         // Amount sent to this split
    uint256 decimals;       // Token decimals
    uint256 projectId;      // Project distributing funds
    uint256 groupId;        // Split group ID
    JBSplit split;          // The split configuration
}
```

## JBSplit Configuration

```solidity
struct JBSplit {
    bool preferAddToBalance;    // Add to project balance instead of paying
    uint256 percent;            // Percent of distribution (out of 1000000000)
    uint256 projectId;          // Project to pay (0 for wallet)
    address payable beneficiary; // Wallet if projectId is 0
    uint256 lockedUntil;        // Timestamp until split is locked
    IJBSplitHook hook;          // This split hook address
}
```

## Design Patterns

### Basic Split Hook

```solidity
contract BasicSplitHook is IJBSplitHook, ERC165 {
    function processSplitWith(JBSplitHookContext calldata context) external payable override {
        // Funds have been transferred to this contract
        // Process them according to custom logic

        if (context.token == address(0)) {
            // Handle native currency (ETH)
            uint256 amount = address(this).balance;
            // ... custom logic
        } else {
            // Handle ERC20 token
            uint256 amount = IERC20(context.token).balanceOf(address(this));
            // ... custom logic
        }
    }

    function supportsInterface(bytes4 interfaceId) public view override returns (bool) {
        return interfaceId == type(IJBSplitHook).interfaceId || super.supportsInterface(interfaceId);
    }
}
```

### Uniswap V3 LP Split Hook Pattern

Route payouts to a Uniswap V3 liquidity position.

```solidity
contract UniswapV3LPSplitHook is IJBSplitHook, ERC165 {
    INonfungiblePositionManager public immutable POSITION_MANAGER;
    uint256 public tokenId; // LP position NFT ID

    function processSplitWith(JBSplitHookContext calldata context) external payable override {
        if (context.token == address(0)) {
            // Wrap ETH to WETH
            WETH.deposit{value: msg.value}();
        }

        // Add liquidity to existing position or create new one
        // ...
    }
}
```

### Multi-Recipient Split Hook

Split funds further among multiple recipients.

```solidity
contract MultiRecipientSplitHook is IJBSplitHook, ERC165 {
    struct Recipient {
        address payable addr;
        uint256 percent; // Out of 10000
    }

    Recipient[] public recipients;

    function processSplitWith(JBSplitHookContext calldata context) external payable override {
        uint256 total = context.amount;

        for (uint256 i; i < recipients.length; i++) {
            uint256 share = (total * recipients[i].percent) / 10000;

            if (context.token == address(0)) {
                recipients[i].addr.transfer(share);
            } else {
                IERC20(context.token).transfer(recipients[i].addr, share);
            }
        }
    }
}
```

### Token Swap Split Hook

Swap received tokens before forwarding.

```solidity
contract SwapSplitHook is IJBSplitHook, ERC165 {
    ISwapRouter public immutable ROUTER;
    address public immutable OUTPUT_TOKEN;
    address public immutable BENEFICIARY;

    function processSplitWith(JBSplitHookContext calldata context) external payable override {
        // Approve router
        IERC20(context.token).approve(address(ROUTER), context.amount);

        // Swap to output token
        uint256 amountOut = ROUTER.exactInputSingle(
            ISwapRouter.ExactInputSingleParams({
                tokenIn: context.token,
                tokenOut: OUTPUT_TOKEN,
                fee: 3000,
                recipient: BENEFICIARY,
                amountIn: context.amount,
                amountOutMinimum: 0,
                sqrtPriceLimitX96: 0
            })
        );
    }
}
```

## Configuring Split Hooks

To use a split hook, configure it in a project's split group:

```solidity
JBSplit memory split = JBSplit({
    preferAddToBalance: false,
    percent: 100_000_000, // 10% (out of 1_000_000_000)
    projectId: 0,
    beneficiary: payable(address(0)),
    lockedUntil: 0,
    hook: IJBSplitHook(address(mySplitHook))
});
```

## Generation Guidelines

1. **Understand the distribution flow** - splits receive funds during payout or reserved token distribution
2. **Handle both ETH and ERC20** - check `context.token` to determine token type
3. **Consider gas costs** - complex DeFi operations may be expensive
4. **Include proper error handling** - failed external calls should be handled gracefully
5. **Generate Foundry tests** with fork testing for DeFi integrations

## Example Prompts

- "Create a split hook that deposits ETH into Lido and sends stETH to a beneficiary"
- "I want to route 50% of payouts to a Uniswap V3 LP position"
- "Build a split hook that swaps tokens to USDC before sending to treasury"
- "Create a hook that splits incoming funds among 5 DAO multisigs"

## Reference Implementations

- **uniswapv3-lp-split-hook**: https://github.com/kyzooghost/uniswapv3-lp-split-hook

## Output Format

Generate:
1. Main contract in `src/`
2. Interface in `src/interfaces/` if needed
3. Test file in `test/`
4. Deployment script in `script/` if requested

Use Foundry project structure with forge-std.

### jb-suckers/SKILL.md

---
name: jb-suckers
description: |
  Juicebox V5 sucker contracts for cross-chain token bridging. Use when: (1) implementing bridge
  functionality, (2) understanding prepare/toRemote/claim flow, (3) working with merkle proofs for
  cross-chain claims, (4) querying sucker pairs from registry, (5) handling emergency exits,
  (6) debugging "claimable" vs "pending" states, (7) encoding sucker transaction calldata.
  Covers JBSucker, JBOptimismSucker, JBArbitrumSucker, JBCCIPSucker, and JBSuckerRegistry.
---

# Juicebox V5 Suckers - Cross-Chain Token Bridging

## Problem

Bridging project tokens between chains while maintaining their proportional treasury backing requires understanding a complex three-phase protocol with merkle proofs, chain-specific AMBs, and careful state management.

## Context / Trigger Conditions

Apply this knowledge when:
- Building cross-chain bridging UIs
- Encoding `prepare()`, `toRemote()`, or `claim()` transactions
- Querying pending/claimable bridge transactions
- Fetching merkle proofs from Juicerkle
- Understanding why a bridge is "stuck" in pending state
- Implementing emergency exit flows
- Working with JBSuckerRegistry to find bridge routes

## Solution

### What Are Suckers?

Suckers are specialized bridge contracts that **link Juicebox projects across chains** and move project tokens AND their proportional treasury backing between them.

**Why Suckers are necessary:** Project IDs cannot be coordinated across chains—each chain assigns the next available ID independently. If you deploy to Ethereum you might get project #42, and deploying to Optimism might give you project #17. Suckers connect these separate projects so they function as a single "omnichain project" with unified token bridging.

Unlike standard token bridges:

- Tokens are burned on source chain via cash-out
- Proportional ETH/USDC moves with the tokens
- Recipient receives newly minted tokens on destination
- Treasury value follows the tokens

### The Three-Phase Bridge Flow

```
PHASE 1: PREPARE (Source Chain)
┌─────────────────────────────────────────────────────────────┐
│ User calls: sucker.prepare(                                  │
│   projectTokenCount,  // Amount to bridge                   │
│   beneficiary,        // Recipient on remote chain          │
│   minTokensReclaimed, // Slippage protection                │
│   token               // Terminal token (ETH/USDC address)  │
│ )                                                           │
│                                                             │
│ What happens:                                               │
│ 1. Project tokens transferred from user to sucker           │
│ 2. Sucker calls terminal.cashOutTokensOf()                  │
│ 3. Receives proportional ETH/USDC from treasury             │
│ 4. Creates leaf in outbox merkle tree                       │
│ 5. Emits InsertToOutboxTree event                          │
│                                                             │
│ Status: PENDING                                             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
PHASE 2: EXECUTE (Cross-Chain Message)
┌─────────────────────────────────────────────────────────────┐
│ User/Relayer calls: sucker.toRemote(token)                  │
│                                                             │
│ What happens:                                               │
│ 1. Computes merkle root of all pending outbox leaves        │
│ 2. Increments nonce                                         │
│ 3. Sends JBMessageRoot via AMB:                             │
│    - OP Stack: IOPMessenger.sendMessage()                   │
│    - Arbitrum: IInbox.unsafeCreateRetryableTicket()         │
│    - CCIP: ICCIPRouter.ccipSend()                          │
│ 4. Transfers ETH/tokens to peer sucker                      │
│ 5. Emits RootToRemote event                                │
│                                                             │
│ Status: CLAIMABLE (on destination)                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
PHASE 3: CLAIM (Destination Chain)
┌─────────────────────────────────────────────────────────────┐
│ User calls: peerSucker.claim(claimData)                     │
│                                                             │
│ claimData = {                                               │
│   token: address,                                           │
│   leaf: { index, beneficiary, projectTokenCount,            │
│           terminalTokenAmount },                            │
│   proof: bytes32[32]  // Merkle proof from Juicerkle        │
│ }                                                           │
│                                                             │
│ What happens:                                               │
│ 1. Validates merkle proof against inbox root                │
│ 2. Checks leaf not already executed (prevents double-spend) │
│ 3. Marks leaf as executed in bitmap                         │
│ 4. Mints project tokens to beneficiary                      │
│ 5. Adds terminal tokens to project balance                  │
│ 6. Emits Claimed event                                      │
│                                                             │
│ Status: CLAIMED                                             │
└─────────────────────────────────────────────────────────────┘
```

### Key Contracts

| Contract | Purpose |
|----------|---------|
| `JBSucker` | Abstract base with core bridging logic |
| `JBOptimismSucker` | OP Stack bridges (Optimism, Base) |
| `JBArbitrumSucker` | Arbitrum Inbox/Outbox messaging |
| `JBCCIPSucker` | Chainlink CCIP for L2↔L2 |
| `JBSuckerRegistry` | Deploys and tracks sucker pairs |

### Querying Sucker Pairs

```javascript
// Get all bridge destinations for a project
const pairs = await publicClient.readContract({
  address: JB_SUCKER_REGISTRY,
  abi: [{
    name: 'suckerPairsOf',
    type: 'function',
    inputs: [{ name: 'projectId', type: 'uint256' }],
    outputs: [{
      name: 'pairs',
      type: 'tuple[]',
      components: [
        { name: 'local', type: 'address' },
        { name: 'remote', type: 'address' },
        { name: 'remoteChainId', type: 'uint256' }
      ]
    }],
    stateMutability: 'view'
  }],
  functionName: 'suckerPairsOf',
  args: [projectId]
});

// pairs = [
//   { local: '0x...', remote: '0x...', remoteChainId: 10n },
//   { local: '0x...', remote: '0x...', remoteChainId: 8453n }
// ]
```

### Encoding Transactions

**Prepare (Step 1):**
```javascript
import { encodeFunctionData } from 'viem';

const prepareData = encodeFunctionData({
  abi: [{
    name: 'prepare',
    type: 'function',
    inputs: [
      { name: 'projectTokenCount', type: 'uint256' },
      { name: 'beneficiary', type: 'address' },
      { name: 'minTokensReclaimed', type: 'uint256' },
      { name: 'token', type: 'address' }
    ],
    outputs: [],
    stateMutability: 'nonpayable'
  }],
  functionName: 'prepare',
  args: [
    parseUnits('100', 18),     // 100 project tokens
    beneficiaryAddress,
    parseUnits('0.9', 18),     // 10% slippage allowed
    NATIVE_TOKEN               // 0xEEEE...EEEe for ETH
  ]
});

// Send transaction
await walletClient.sendTransaction({
  to: suckerAddress,
  data: prepareData
});
```

**Execute (Step 2):**
```javascript
// Estimate fee via simulation (binary search)
async function estimateBridgeFee(sucker, token) {
  let low = 0n;
  let high = parseUnits('0.04', 18);

  for (let i = 0; i < 10; i++) {
    const mid = (low + high) / 2n;
    try {
      await publicClient.simulateContract({
        address: sucker,
        abi: SUCKER_ABI,
        functionName: 'toRemote',
        args: [token],
        value: mid
      });
      high = mid; // Success - try lower
    } catch {
      low = mid;  // Failed - try higher
    }
  }
  return (high * 110n) / 100n; // Add 10% buffer
}

const fee = await estimateBridgeFee(suckerAddress, NATIVE_TOKEN);

const toRemoteData = encodeFunctionData({
  abi: [{
    name: 'toRemote',
    type: 'function',
    inputs: [{ name: 'token', type: 'address' }],
    outputs: [],
    stateMutability: 'payable'
  }],
  functionName: 'toRemote',
  args: [NATIVE_TOKEN]
});

await walletClient.sendTransaction({
  to: suckerAddress,
  data: toRemoteData,
  value: fee
});
```

**Claim (Step 3):**
```javascript
// Fetch proof from Juicerkle
const JUICERKLE_API = 'https://juicerkle-production.up.railway.app';

// NOTE: Addresses must be lowercase for Juicerkle API
const proofResponse = await fetch(`${JUICERKLE_API}/claims`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    chainId: destinationChainId,
    sucker: peerSuckerAddress.toLowerCase(),
    token: NATIVE_TOKEN.toLowerCase(),
    beneficiary: userAddress.toLowerCase()
  })
});

// Response uses PascalCase
// interface JuicerkleClaim {
//   Token: string;
//   Leaf: { Index, Beneficiary, ProjectTokenCount, TerminalTokenAmount };
//   Proof: number[][]; // Array of 32-byte arrays
// }
const proofs = await proofResponse.json();
const claim = proofs[0];

// Convert Proof from number[][] to bytes32[]
const proofBytes = claim.Proof.map(arr => {
  const hex = arr.map(b => b.toString(16).padStart(2, '0')).join('');
  return `0x${hex}`;
});

const claimData = encodeFunctionData({
  abi: [{
    name: 'claim',
    type: 'function',
    inputs: [{
      name: 'claimData',
      type: 'tuple',
      components: [
        { name: 'token', type: 'address' },
        { name: 'leaf', type: 'tuple', components: [
          { name: 'index', type: 'uint256' },
          { name: 'beneficiary', type: 'address' },
          { name: 'projectTokenCount', type: 'uint256' },
          { name: 'terminalTokenAmount', type: 'uint256' }
        ]},
        { name: 'proof', type: 'bytes32[32]' }
      ]
    }],
    outputs: [],
    stateMutability: 'nonpayable'
  }],
  functionName: 'claim',
  args: [{
    token: claim.Token,
    leaf: {
      index: BigInt(claim.Leaf.Index),
      beneficiary: claim.Leaf.Beneficiary,
      projectTokenCount: BigInt(claim.Leaf.ProjectTokenCount),
      terminalTokenAmount: BigInt(claim.Leaf.TerminalTokenAmount)
    },
    proof: proofBytes
  }]
});

await walletClient.sendTransaction({
  to: peerSuckerAddress,
  data: claimData
});
```

### Querying Bridge Status (Bendystraw)

```graphql
query SuckerTransactions($suckerGroupId: String!, $status: suckerTransactionStatus) {
  suckerTransactions(
    where: { suckerGroupId: $suckerGroupId, status: $status }
    orderBy: "createdAt"
    orderDirection: "desc"
  ) {
    items {
      id
      chainId
      peerChainId
      sucker
      peer
      beneficiary
      projectTokenCount
      terminalTokenAmount
      token
      status        # "pending" | "claimable" | "claimed"
      index
      root
      createdAt
    }
  }
}
```

### State Transitions

| Status | Meaning | Next Action |
|--------|---------|-------------|
| `pending` | Prepared but not sent | Call `toRemote()` |
| `claimable` | Root arrived, awaiting claim | Call `claim()` with proof |
| `claimed` | Complete | None |

### Emergency Exit

If a bridge becomes non-functional:

```javascript
// 1. Project owner enables emergency hatch
await ownerClient.writeContract({
  address: suckerAddress,
  abi: SUCKER_ABI,
  functionName: 'enableEmergencyHatchFor',
  args: [token]
});

// 2. Users can exit locally (no bridging)
// Retrieves funds from outbox without crossing chains
await userClient.writeContract({
  address: suckerAddress,
  abi: SUCKER_ABI,
  functionName: 'exitThroughEmergencyHatch',
  args: [claimData] // Same structure as claim()
});
```

### Token Mapping

Projects must map which tokens can be bridged:

```javascript
const mapping = {
  localToken: USDC_MAINNET,
  remoteToken: USDC_OPTIMISM,
  minGas: 300000,        // Minimum gas for cross-chain call
  minBridgeAmount: 10e6  // Minimum 10 USDC to bridge
};

await ownerClient.writeContract({
  address: suckerAddress,
  abi: SUCKER_ABI,
  functionName: 'mapToken',
  args: [mapping]
});
```

### Chain-Specific Notes

**OP Stack (Optimism, Base):**
- Uses native OP Messenger
- Lowest fees (~0.0005-0.002 ETH)
- Fast finality

**Arbitrum:**
- Uses Retryable Tickets
- Dynamic gas pricing
- Requires calculating `maxSubmissionCost`

**CCIP (L2↔L2):**
- Highest fees but most flexible
- Works between any CCIP-supported chains
- Good for Optimism↔Arbitrum, Base↔Arbitrum

### Sucker Deprecation

```
ENABLED → DEPRECATION_PENDING → SENDING_DISABLED → DEPRECATED
```

- `DEPRECATION_PENDING`: Warning state, still functional
- `SENDING_DISABLED`: Cannot prepare new bridges, can still claim
- `DEPRECATED`: Only emergency exits allowed

## Verification

1. Check sucker state before bridging: `sucker.state()`
2. Verify token is mapped: `sucker.remoteTokenFor(localToken)`
3. Check outbox balance: `sucker.outboxOf(token).balance`
4. Verify claim proof via Juicerkle before submitting

## Example

**Complete bridge flow from React:**

```typescript
async function bridgeTokens({
  sourceChainId,
  destChainId,
  suckerAddress,
  amount,
  beneficiary
}: BridgeParams) {
  // 1. Approve project token
  await writeContract({
    address: projectToken,
    abi: erc20Abi,
    functionName: 'approve',
    args: [suckerAddress, amount]
  });

  // 2. Prepare
  await writeContract({
    address: suckerAddress,
    abi: suckerAbi,
    functionName: 'prepare',
    args: [amount, beneficiary, 0n, NATIVE_TOKEN]
  });

  // 3. Execute (can be batched with others)
  const fee = await estimateBridgeFee(suckerAddress, NATIVE_TOKEN);
  await writeContract({
    address: suckerAddress,
    abi: suckerAbi,
    functionName: 'toRemote',
    args: [NATIVE_TOKEN],
    value: fee
  });

  // 4. Wait for root to arrive (check Bendystraw)
  // 5. Claim on destination (separate transaction)
}
```

## Notes

- Merkle tree depth is 32 - proofs are always `bytes32[32]`
- Nonces are monotonically increasing - prevents replay attacks
- Each token has independent outbox/inbox trees
- `addToBalanceMode` can be `MANUAL` or `ON_CLAIM`
- Double-spend prevention via executed leaf bitmap
- Emergency hatch uses separate execution namespace

## Related Skills

- `/jb-omnichain-ui` - Building omnichain UIs with Relayr and Bendystraw
- `/jb-v5-currency-types` - Currency handling for cross-chain projects
- `/jb-bendystraw` - Querying cross-chain data

### jb-terminal-selection/SKILL.md

---
name: jb-terminal-selection
description: |
  Dynamic terminal selection for Juicebox V5 payments. Use when: (1) building payment UIs that support
  multiple tokens (ETH/USDC), (2) encountering JBMultiTerminal_TokenNotAccepted error, (3) paying a
  project that uses ETH-only accounting with non-ETH tokens, (4) implementing cross-token payments
  where the project may not directly accept the user's payment token. Covers JBDirectory.primaryTerminalOf()
  querying, JBSwapTerminal fallback logic, and permit2 integration with correct terminal addresses.
---

# Dynamic Terminal Selection for Juicebox V5 Payments

## Problem

When paying a Juicebox V5 project, users may want to pay with tokens (e.g., USDC) that the project
doesn't directly accept in its accounting context. Sending such payments to `JBMultiTerminal` results
in a `JBMultiTerminal_TokenNotAccepted(token)` revert.

Common symptom: Transaction simulation shows "likely to fail" after permit2 signing, with the
`TokenNotAccepted` error in Tenderly or other simulation tools.

## Context / Trigger Conditions

Apply this pattern when:
- Building a payment UI that supports multiple tokens (ETH, USDC, etc.)
- A project uses ETH accounting context but users want to pay with USDC
- You see `JBMultiTerminal_TokenNotAccepted` errors in transaction simulations
- MetaMask shows "This transaction is likely to fail" after permit2 signing
- You need to determine which terminal to use at runtime

## Solution

### Core Concept

Query `JBDirectory.primaryTerminalOf(projectId, tokenAddress)` to discover which terminal
accepts payments for a given token. If no terminal is registered (returns zero address),
use `JBSwapTerminal` which automatically swaps the payment token to what the project accepts.

### Implementation

```typescript
import { type PublicClient, type Address, zeroAddress } from 'viem'

// JBSwapTerminal addresses (same via CREATE2 across chains)
const JB_SWAP_TERMINAL: Record<number, Address> = {
  1: '0x259385b97dfbd5576bd717dc7b25967ec8b145dd',      // Ethereum
  10: '0x73d04584bde126242c36c2c7b219cbdec7aad774',     // Optimism
  8453: '0x4fd73d8b285e82471f08a4ef9861d6248b832edd',   // Base
  42161: '0x483c9b12c5bd2da73133aae30642ce0008c752ad',  // Arbitrum
}

// JBDirectory address (same on all chains via CREATE2)
const JB_DIRECTORY = '0x0061e516886a0540f63157f112c0588ee0651dcf'

const JB_DIRECTORY_ABI = [
  {
    name: 'primaryTerminalOf',
    type: 'function',
    stateMutability: 'view',
    inputs: [
      { name: 'projectId', type: 'uint256' },
      { name: 'token', type: 'address' },
    ],
    outputs: [{ name: '', type: 'address' }],
  },
] as const

type TerminalType = 'multi' | 'swap'

interface PaymentTerminal {
  address: Address
  type: TerminalType
}

/**
 * Determines which terminal to use for a payment.
 *
 * 1. Query JBDirectory.primaryTerminalOf(projectId, tokenAddress)
 * 2. If zero address → project doesn't accept this token directly → use SwapTerminal
 * 3. If non-zero → use the returned terminal (could be Multi or Swap)
 */
async function getPaymentTerminal(
  client: PublicClient,
  chainId: number,
  projectId: bigint,
  paymentToken: Address
): Promise<PaymentTerminal> {
  // Query directory for the primary terminal that accepts this token
  const terminal = await client.readContract({
    address: JB_DIRECTORY,
    abi: JB_DIRECTORY_ABI,
    functionName: 'primaryTerminalOf',
    args: [projectId, paymentToken],
  })

  const swapTerminal = JB_SWAP_TERMINAL[chainId]

  // No terminal registered for this token → use swap terminal
  if (terminal === zeroAddress) {
    return { address: swapTerminal, type: 'swap' }
  }

  // Check if the returned terminal IS the swap terminal
  const isSwapTerminal = terminal.toLowerCase() === swapTerminal?.toLowerCase()

  return {
    address: terminal,
    type: isSwapTerminal ? 'swap' : 'multi'
  }
}
```

### Permit2 Integration

When using permit2 for token approvals, the metadata ID computation must use the correct
terminal address as the spender:

```typescript
// Permit2 metadata ID = bytes4(bytes20(terminal) ^ bytes20(keccak256("permit2")))
function computePermit2MetadataId(terminalAddress: Address): `0x${string}` {
  const permit2Hash = keccak256(toBytes('permit2'))
  const terminalBytes = terminalAddress.slice(0, 42) // 0x + 40 hex chars
  const hashBytes = permit2Hash.slice(0, 42)

  // XOR the first 20 bytes
  const xorResult = BigInt(terminalBytes) ^ BigInt(hashBytes)
  const bytes4 = (xorResult >> 128n) & 0xffffffffn

  return `0x${bytes4.toString(16).padStart(8, '0')}`
}
```

### Usage in Payment Flow

```typescript
async function pay(projectId: string, amount: string, token: 'ETH' | 'USDC') {
  const tokenAddress = token === 'ETH'
    ? '0x000000000000000000000000000000000000EEEe'  // Native token
    : USDC_ADDRESSES[chainId]

  // 1. Detect correct terminal
  const terminal = await getPaymentTerminal(
    publicClient,
    chainId,
    BigInt(projectId),
    tokenAddress
  )

  // 2. For ERC20, sign permit2 with terminal as spender
  if (token !== 'ETH') {
    const permit = await signPermit2({
      spender: terminal.address,  // CRITICAL: use detected terminal
      token: tokenAddress,
      amount,
      // ...
    })
  }

  // 3. Call pay on the correct terminal
  await walletClient.writeContract({
    address: terminal.address,
    abi: terminal.type === 'swap' ? JB_SWAP_TERMINAL_ABI : JB_MULTI_TERMINAL_ABI,
    functionName: 'pay',
    args: [projectId, tokenAddress, amount, beneficiary, minTokens, memo, metadata],
  })
}
```

## Verification

1. Query `primaryTerminalOf` for ETH → should return JBMultiTerminal address
2. Query `primaryTerminalOf` for USDC on ETH-only project → should return zero address
3. Use SwapTerminal when zero address returned
4. Transaction simulation should no longer show `TokenNotAccepted` error

## Example

**Scenario**: User wants to pay NANA (Project ID 1) with USDC on Base. NANA only uses ETH accounting.

```typescript
// Query: What terminal accepts USDC for NANA?
const terminal = await getPaymentTerminal(
  publicClient,
  8453,  // Base
  1n,    // NANA project ID
  '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913'  // USDC on Base
)

// Result: { address: '0x4fd73d8b285e82471f08a4ef9861d6248b832edd', type: 'swap' }
// The SwapTerminal will swap USDC → ETH before paying NANA
```

## Notes

- JBSwapTerminal swaps tokens via Uniswap before crediting the project
- The swap uses TWAP pricing with slippage protection
- Projects can explicitly register JBSwapTerminal for tokens they want to accept via swaps
- Some projects register JBMultiTerminal for multiple tokens (e.g., both ETH and USDC)
- Always query at runtime; terminal registrations can change

## Related Skills

- `/jb-v5-impl` - Deep dive into terminal mechanics and payment flow internals
- `/jb-terminal-wrapper` - Pattern for wrapping terminals with custom logic
- `/jb-v5-api` - Core terminal interface signatures
- `/jb-query` - Querying project state from blockchain

## References

- [revnet-app terminal detection](https://github.com/rev-net/revnet-app/blob/main/src/lib/paymentTerminal.ts)
- [JBSwapTerminal implementation](https://github.com/Bananapus/nana-swap-terminal)
- [JBDirectory contract](https://github.com/Bananapus/nana-core-v5/blob/main/src/JBDirectory.sol)

### jb-terminal-wrapper/SKILL.md

---
name: jb-terminal-wrapper
description: |
  Terminal wrapper pattern for extending JBMultiTerminal functionality. Use when: (1) need dynamic
  splits at pay time, (2) revnet can't modify ruleset data hooks, (3) want atomic pay + distribute
  operations, (4) need to intercept/redirect tokens before delivery, (5) implementing pay-time
  configuration, (6) cash out + bridge/swap in one tx, (7) cash out + stake redeemed funds.
  Covers IJBTerminal implementation, _acceptFunds pattern from JBSwapTerminalRegistry, beneficiary
  manipulation for both pay and cash out flows, and the critical mental model that wrappers are
  additive (not restrictive).
---

# Terminal Wrapper Pattern

## Problem

Revnets and other projects often need extended payment functionality that can't be achieved through
ruleset data hooks alone. Common needs include:
- Dynamic splits specified at payment time
- Token interception and redirection
- Atomic multi-step operations (pay + distribute)
- Client-specific features without breaking permissionless access

## Context / Trigger Conditions

Apply this pattern when:
- Building payment flows that need dynamic configuration
- Working with revnets where ruleset hooks can't be edited
- Need to bundle multiple operations atomically
- Want to intercept tokens for further processing
- Implementing "pay and do X" flows

## Solution

### Core Architecture

Create a custom `IJBTerminal` that wraps `JBMultiTerminal`. Use a shared `_acceptFunds` helper
(pattern from JBSwapTerminalRegistry) to handle ETH/ERC20 consistently:

```solidity
contract PayWithSplitsTerminal is IJBTerminal {
    using SafeERC20 for IERC20;

    IJBMultiTerminal public immutable MULTI_TERMINAL;
    IJBController public immutable CONTROLLER;

    constructor(IJBMultiTerminal _multiTerminal, IJBController _controller) {
        MULTI_TERMINAL = _multiTerminal;
        CONTROLLER = _controller;
    }

    function pay(
        uint256 projectId,
        address token,
        uint256 amount,
        address beneficiary,
        uint256 minReturnedTokens,
        string calldata memo,
        bytes calldata metadata
    ) external payable returns (uint256 beneficiaryTokenCount) {
        // 1. Parse custom metadata
        (JBSplit[] memory splits, bytes memory innerMetadata) = _parseMetadata(metadata);

        // 2. Configure splits if provided
        if (splits.length > 0) {
            _configureSplits(projectId, splits);
        }

        // 3. Accept funds (handles ETH/ERC20 uniformly)
        uint256 valueToSend = _acceptFunds(token, amount, address(MULTI_TERMINAL));

        // 4. Forward to underlying terminal
        beneficiaryTokenCount = MULTI_TERMINAL.pay{value: valueToSend}(
            projectId,
            token,
            amount,
            beneficiary,
            minReturnedTokens,
            memo,
            innerMetadata
        );

        // 5. Distribute reserved tokens
        CONTROLLER.sendReservedTokensToSplitsOf(projectId);

        return beneficiaryTokenCount;
    }

    /// @notice Accept funds from caller and prepare for forwarding.
    /// @dev Pattern from JBSwapTerminalRegistry - consolidates token handling.
    function _acceptFunds(
        address token,
        uint256 amount,
        address spender
    ) internal returns (uint256 valueToSend) {
        if (token == JBConstants.NATIVE_TOKEN) {
            return msg.value; // Forward ETH
        }

        // ERC20: pull from sender, approve spender
        IERC20(token).safeTransferFrom(msg.sender, address(this), amount);
        IERC20(token).forceApprove(spender, amount);
        return 0; // No ETH to forward
    }
}
```

### Beneficiary Manipulation Pattern

Intercept tokens by setting beneficiary to the wrapper itself:

```solidity
function payAndStake(
    uint256 projectId,
    address token,
    uint256 amount,
    uint256 minReturnedTokens,
    bytes calldata metadata
) external payable returns (uint256 tokenCount) {
    // Parse user's desired destination from metadata
    (address finalDestination, bytes memory stakingParams) = abi.decode(
        metadata,
        (address, bytes)
    );

    // Receive tokens to this contract
    tokenCount = MULTI_TERMINAL.pay{value: msg.value}(
        projectId,
        token,
        amount,
        address(this),  // <-- Wrapper receives tokens
        minReturnedTokens,
        "",
        ""
    );

    // Do something with the tokens
    IERC20 projectToken = IERC20(CONTROLLER.TOKENS().tokenOf(projectId));

    // Example: stake them somewhere on behalf of user
    _stakeTokens(projectToken, tokenCount, finalDestination, stakingParams);

    return tokenCount;
}
```

### Metadata Encoding (Client Side)

```typescript
import { encodeAbiParameters, parseAbiParameters } from 'viem';

// For dynamic splits
const metadata = encodeAbiParameters(
  parseAbiParameters('(address preferredBeneficiary, uint256 percent, uint256 lockedUntil)[], bytes'),
  [
    [
      { preferredBeneficiary: '0x...', percent: 500000000n, lockedUntil: 0n }, // 50%
      { preferredBeneficiary: '0x...', percent: 500000000n, lockedUntil: 0n }, // 50%
    ],
    '0x' // Inner metadata for MultiTerminal
  ]
);

// For beneficiary redirection
const metadata = encodeAbiParameters(
  parseAbiParameters('address finalDestination, bytes stakingParams'),
  [userAddress, stakingCalldata]
);
```

### Critical Mental Model

```
┌─────────────────────────────────────────────────────────────────┐
│                    WRAPPER IS ADDITIVE                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   Client A ──► PayWithSplitsTerminal ──► JBMultiTerminal       │
│                    (gets special features)                      │
│                                                                 │
│   Client B ────────────────────────────► JBMultiTerminal       │
│                    (still works!)                               │
│                                                                 │
│   BOTH ARE VALID. The wrapper cannot block direct access.       │
│   This is a FEATURE, not a bug. Permissionless = good.          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Bad thinking**: "I'll use a wrapper to block payments that don't meet criteria X"
**Reality**: Users can always call `JBMultiTerminal.pay()` directly

**Good thinking**: "I'll use a wrapper to provide enhanced functionality for clients that opt in"

### Use Cases

| Use Case | How Wrapper Helps |
|----------|-------------------|
| **Pay Wrappers** | |
| Dynamic splits at pay time | Parse splits from metadata, configure before pay |
| Pay + distribute reserved | Atomic operation, no separate tx needed |
| Token interception | Receive to self, then stake/lock/forward |
| Referral tracking | Parse referrer from metadata, record on-chain |
| Conditional logic | Check conditions before forwarding to MultiTerminal |
| Multi-hop payments | Receive tokens, swap, pay another project |
| **Cash Out Wrappers** | |
| Cash out + bridge | Intercept redeemed funds, bridge to another chain |
| Cash out + swap | Swap redeemed ETH to stablecoin before delivery |
| Cash out + stake | Stake redeemed funds in another protocol |
| Cash out + LP | Add redeemed funds to liquidity pool |

### Cash Out Wrapper Pattern

Same beneficiary-to-self trick works for cash outs:

```solidity
/// @notice Cash out with automatic swap to different token.
function cashOutAndSwap(
    address holder,
    uint256 projectId,
    uint256 tokenCount,
    address tokenToReclaim,
    uint256 minTokensReclaimed,
    address tokenOut,       // Custom param: swap to this
    uint256 minAmountOut,   // Custom param: slippage
    address beneficiary,
    bytes calldata metadata
) external returns (uint256 amountOut) {
    // 1. Cash out to THIS contract (intercept funds)
    uint256 reclaimAmount = MULTI_TERMINAL.cashOutTokensOf(
        holder,
        projectId,
        tokenCount,
        tokenToReclaim,
        minTokensReclaimed,
        address(this),  // <-- Wrapper receives redeemed funds
        metadata
    );

    // 2. Swap redeemed tokens to desired output
    amountOut = _swap(tokenToReclaim, tokenOut, reclaimAmount, minAmountOut);

    // 3. Send swapped tokens to beneficiary
    _sendFunds(tokenOut, amountOut, beneficiary);

    return amountOut;
}

/// @notice Cash out with automatic bridging.
function cashOutAndBridge(
    address holder,
    uint256 projectId,
    uint256 tokenCount,
    address tokenToReclaim,
    uint256 minTokensReclaimed,
    address beneficiary,
    uint256 destChainId,
    bytes calldata metadata
) external returns (uint256 reclaimAmount) {
    // 1. Cash out to this contract
    reclaimAmount = MULTI_TERMINAL.cashOutTokensOf(
        holder,
        projectId,
        tokenCount,
        tokenToReclaim,
        minTokensReclaimed,
        address(this),
        metadata
    );

    // 2. Bridge funds to destination chain
    _bridgeFunds(tokenToReclaim, reclaimAmount, beneficiary, destChainId);

    return reclaimAmount;
}
```

### Comparison with Swap Terminal

Swap Terminal is a canonical example of this pattern:

```
User pays with USDC ──► SwapTerminal ──► Swaps to ETH ──► JBMultiTerminal
                        (wraps + transforms)
```

Your wrapper follows the same architecture but with different transformation logic.

## Verification

1. Deploy wrapper pointing to existing JBMultiTerminal
2. Test that direct MultiTerminal payments still work (permissionless)
3. Test that wrapper payments get enhanced behavior
4. Verify atomic operations complete or revert together
5. Test metadata parsing edge cases (empty, malformed)

## Example

**Complete implementation for pay-time splits:**

```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import {IJBTerminal} from "@bananapus/core/src/interfaces/IJBTerminal.sol";
import {IJBMultiTerminal} from "@bananapus/core/src/interfaces/IJBMultiTerminal.sol";
import {IJBController} from "@bananapus/core/src/interfaces/IJBController.sol";
import {IJBSplits} from "@bananapus/core/src/interfaces/IJBSplits.sol";
import {JBSplit} from "@bananapus/core/src/structs/JBSplit.sol";
import {JBSplitGroup} from "@bananapus/core/src/structs/JBSplitGroup.sol";

contract DynamicSplitsTerminal is IJBTerminal {
    IJBMultiTerminal public immutable MULTI_TERMINAL;
    IJBController public immutable CONTROLLER;

    // Split group ID for reserved tokens
    uint256 constant RESERVED_TOKEN_GROUP = 1;

    error InvalidSplitTotal();

    constructor(IJBMultiTerminal _multiTerminal, IJBController _controller) {
        MULTI_TERMINAL = _multiTerminal;
        CONTROLLER = _controller;
    }

    /// @notice Pay a project with dynamic splits specified in metadata
    /// @param projectId The project to pay
    /// @param token The token to pay with (use JBConstants.NATIVE_TOKEN for ETH)
    /// @param amount The amount to pay
    /// @param beneficiary Who receives the project tokens
    /// @param minReturnedTokens Minimum tokens to receive (slippage protection)
    /// @param memo Payment memo
    /// @param metadata ABI-encoded (JBSplit[], bytes innerMetadata)
    function pay(
        uint256 projectId,
        address token,
        uint256 amount,
        address beneficiary,
        uint256 minReturnedTokens,
        string calldata memo,
        bytes calldata metadata
    ) external payable returns (uint256 beneficiaryTokenCount) {
        bytes memory innerMetadata;

        // Parse and apply splits if metadata provided
        if (metadata.length > 0) {
            JBSplit[] memory splits;
            (splits, innerMetadata) = abi.decode(metadata, (JBSplit[], bytes));

            if (splits.length > 0) {
                _validateAndSetSplits(projectId, splits);
            }
        }

        // Forward payment to MultiTerminal
        beneficiaryTokenCount = MULTI_TERMINAL.pay{value: msg.value}(
            projectId,
            token,
            amount,
            beneficiary,
            minReturnedTokens,
            memo,
            innerMetadata
        );

        // Distribute reserved tokens to the new splits
        CONTROLLER.sendReservedTokensToSplitsOf(projectId);

        return beneficiaryTokenCount;
    }

    function _validateAndSetSplits(uint256 projectId, JBSplit[] memory splits) internal {
        // Validate splits sum to 100% (1e9 = JBConstants.SPLITS_TOTAL_PERCENT)
        uint256 total;
        for (uint256 i; i < splits.length; i++) {
            total += splits[i].percent;
        }
        if (total != 1e9) revert InvalidSplitTotal();

        // Get current ruleset
        uint256 rulesetId = CONTROLLER.currentRulesetOf(projectId).id;

        // Set splits for reserved token group
        JBSplitGroup[] memory groups = new JBSplitGroup[](1);
        groups[0] = JBSplitGroup({
            groupId: RESERVED_TOKEN_GROUP,
            splits: splits
        });

        CONTROLLER.setSplitGroupsOf(projectId, rulesetId, groups);
    }

    // Implement other IJBTerminal functions as pass-through...
    function addToBalanceOf(
        uint256 projectId,
        address token,
        uint256 amount,
        bool shouldReturnHeldFees,
        string calldata memo,
        bytes calldata metadata
    ) external payable {
        MULTI_TERMINAL.addToBalanceOf{value: msg.value}(
            projectId, token, amount, shouldReturnHeldFees, memo, metadata
        );
    }
}
```

## Notes

- Wrapper must be granted appropriate permissions if setting splits (add to project's permission system)
- Consider gas costs of extra operations
- Metadata parsing adds attack surface - validate carefully
- For revnets: this is often the ONLY way to add functionality post-deploy
- Multiple wrappers can exist for different purposes - they don't conflict
- Wrappers can be chained: WrapperA → WrapperB → MultiTerminal

## Related Skills

- `/jb-patterns` - All JB V5 design patterns (includes condensed version of this)
- `/jb-pay-hook` - Data hooks for pay-time logic (when ruleset allows)
- `/jb-split-hook` - Custom split distribution logic
- `/jb-v5-api` - Core terminal and controller interfaces

### jb-v5-api/SKILL.md

---
name: jb-v5-api
description: Juicebox V5 protocol API reference. Function signatures, parameters, and return values for all contracts. Use for "what functions exist?" and "what are the signatures?" questions. For internal mechanics and tradeoffs, use /jb-v5-impl instead.
---

# Juicebox V5 API Reference

Function signatures, parameters, and return values for the entire Juicebox V5 protocol ecosystem.

> **Note**: For deep implementation details, edge cases, and tradeoffs, use `/jb-v5-impl` instead.

## Protocol Architecture Overview

The V5 protocol consists of interconnected repositories:

| Repository | Purpose |
|------------|---------|
| **nana-core-v5** | Core infrastructure: projects, rulesets, tokens, terminals |
| **nana-suckers-v5** | Cross-chain token bridging via merkle proofs |
| **nana-buyback-hook-v5** | Uniswap V3 token buyback integration |
| **nana-swap-terminal-v5** | Accept any token, auto-swap to ETH |
| **nana-721-hook-v5** | Tiered NFT minting on payment |
| **nana-permission-ids-v5** | Permission ID constants |
| **nana-ownable-v5** | Juicebox-aware ownership pattern |
| **nana-omnichain-deployers-v5** | Multi-chain project deployment |
| **revnet-core-v5** | Autonomous tokenized treasury networks |
| **croptop-core-v5** | Public NFT posting and contribution |

---

## NANA-CORE-V5: Core Protocol

### Contract Layers

**Core Contracts** (State Management):
- `JBProjects` - ERC-721 project ownership
- `JBRulesets` - Time-bounded configuration queuing
- `JBTokens` - Credit and ERC-20 accounting
- `JBDirectory` - Terminal and controller mapping
- `JBPermissions` - Access control delegation
- `JBFundAccessLimits` - Withdrawal constraints
- `JBPrices` - Currency price feeds
- `JBSplits` - Payment distribution lists

**Surface Contracts** (User Entry Points):
- `JBController` - Ruleset and token coordination
- `JBMultiTerminal` - Payments, cash outs, distributions
- `JBTerminalStore` - Transaction bookkeeping

**Utility Contracts**:
- `JBDeadline` - Ruleset approval with advance notice
- `JBERC20` - Standard project token
- `JBFeelessAddresses` - Fee exemption registry
- `JBChainlinkV3PriceFeed` - Chainlink integration

---

### JBController Functions

#### Project Lifecycle

```solidity
// Create a new project with initial rulesets
function launchProjectFor(
    address owner,                              // Receives project NFT
    string calldata projectUri,                 // IPFS metadata URI
    JBRulesetConfig[] calldata rulesetConfigurations,
    JBTerminalConfig[] calldata terminalConfigurations,
    string calldata memo
) external returns (uint256 projectId);

// Queue rulesets for existing project (first time setup)
function launchRulesetsFor(
    uint256 projectId,
    JBRulesetConfig[] calldata rulesetConfigurations,
    JBTerminalConfig[] calldata terminalConfigurations,
    string calldata memo
) external returns (uint256 rulesetId);

// Add rulesets to end of queue
function queueRulesetsOf(
    uint256 projectId,
    JBRulesetConfig[] calldata rulesetConfigurations,
    string calldata memo
) external returns (uint256 rulesetId);

// Migrate to a different controller
function migrate(uint256 projectId, IERC165 to) external;
```

#### Token Operations

```solidity
// Mint tokens to beneficiary
function mintTokensOf(
    uint256 projectId,
    uint256 tokenCount,
    address beneficiary,
    string calldata memo,
    bool useReservedPercent    // Apply reserved rate?
) external returns (uint256 beneficiaryTokenCount);

// Burn tokens from holder
function burnTokensOf(
    address holder,
    uint256 projectId,
    uint256 tokenCount,
    string calldata memo
) external;

// Deploy ERC-20 for project (enables token claiming)
function deployERC20For(
    uint256 projectId,
    string calldata name,
    string calldata symbol,
    bytes32 salt              // For deterministic address
) external returns (IJBToken token);

// Convert credits to ERC-20 tokens
function claimTokensFor(
    address holder,
    uint256 projectId,
    uint256 tokenCount,
    address beneficiary
) external;

// Transfer credits between addresses
function transferCreditsFrom(
    address holder,
    uint256 projectId,
    address recipient,
    uint256 creditCount
) external;

// Distribute pending reserved tokens
function sendReservedTokensToSplitsOf(uint256 projectId)
    external returns (uint256);
```

#### Configuration

```solidity
// Update project metadata URI
function setUriOf(uint256 projectId, string calldata uri) external;

// Set project's ERC-20 token
function setTokenFor(uint256 projectId, IJBToken token) external;

// Update split groups
function setSplitGroupsOf(
    uint256 projectId,
    uint256 rulesetId,
    JBSplitGroup[] calldata splitGroups
) external;

// Add price feed for currency conversion
function addPriceFeed(
    uint256 projectId,
    uint256 pricingCurrency,
    uint256 unitCurrency,
    IJBPriceFeed feed
) external;
```

#### View Functions

```solidity
function currentRulesetOf(uint256 projectId)
    external view returns (JBRuleset, JBRulesetMetadata);

function upcomingRulesetOf(uint256 projectId)
    external view returns (JBRuleset, JBRulesetMetadata);

function latestQueuedRulesetOf(uint256 projectId)
    external view returns (JBRuleset, JBRulesetMetadata, JBApprovalStatus);

function getRulesetOf(uint256 projectId, uint256 rulesetId)
    external view returns (JBRuleset, JBRulesetMetadata);

function allRulesetsOf(uint256 projectId, uint256 startingId, uint256 size)
    external view returns (JBRulesetWithMetadata[]);

function totalTokenSupplyWithReservedTokensOf(uint256 projectId)
    external view returns (uint256);

function setTerminalsAllowed(uint256 projectId) external view returns (bool);
function setControllerAllowed(uint256 projectId) external view returns (bool);
```

---

### JBTokens Functions

Manages project token accounting, including credits (unclaimed balances) and ERC20 tokens.

#### Token Deployment

```solidity
// Deploy standard JBERC20 for a project
function deployERC20For(
    uint256 projectId,
    string calldata name,
    string calldata symbol,
    bytes32 salt              // For deterministic address (0 for non-deterministic)
) external returns (IJBToken token);

// Set a custom ERC20 as the project token
function setTokenFor(
    uint256 projectId,
    IJBToken token            // Must implement IJBToken interface
) external;
```

#### Token Operations

```solidity
// Mint tokens to a holder (called by controller)
function mintFor(
    address holder,
    uint256 projectId,
    uint256 count
) external;

// Burn tokens from a holder (called by controller)
function burnFrom(
    address holder,
    uint256 projectId,
    uint256 count
) external;

// Convert credits to ERC20 tokens
function claimTokensFor(
    address holder,
    uint256 projectId,
    uint256 count,
    address beneficiary
) external;

// Transfer credits between addresses
function transferCreditsFrom(
    address holder,
    uint256 projectId,
    address recipient,
    uint256 count
) external;
```

#### View Functions

```solidity
// Get the ERC20 token for a project (address(0) if credits-only)
function tokenOf(uint256 projectId) external view returns (IJBToken);

// Get the project ID for a token
function projectIdOf(IJBToken token) external view returns (uint256);

// Get credit balance for a holder
function creditBalanceOf(address holder, uint256 projectId) external view returns (uint256);

// Get total credit supply for a project
function totalCreditSupplyOf(uint256 projectId) external view returns (uint256);

// Get total balance (credits + ERC20) for a holder
function totalBalanceOf(address holder, uint256 projectId) external view returns (uint256);

// Get total supply (credits + ERC20) for a project
function totalSupplyOf(uint256 projectId) external view returns (uint256);
```

#### IJBToken Interface (for Custom Tokens)

Custom tokens must implement this interface:

```solidity
interface IJBToken is IERC20 {
    // Standard ERC20 functions (name, symbol, decimals, totalSupply, balanceOf, transfer, etc.)

    /// @notice Check if this token can be added to a project.
    /// @dev Must return true for setTokenFor() to succeed.
    function canBeAddedTo(uint256 projectId) external view returns (bool);

    /// @notice Mint tokens. Called by JBTokens on payments.
    function mint(address holder, uint256 amount) external;

    /// @notice Burn tokens. Called by JBTokens on cash outs.
    function burn(address holder, uint256 amount) external;
}
```

#### Custom Token Requirements

| Requirement | Details |
|-------------|---------|
| **18 decimals** | `decimals()` must return 18 |
| **canBeAddedTo** | Must return true for the target project ID |
| **Unique assignment** | Cannot be assigned to multiple projects |
| **Controller access** | Must allow JBController to mint/burn |

---

### JBMultiTerminal Functions

#### Payments

```solidity
// Pay a project
function pay(
    uint256 projectId,
    address token,              // address(0) for native
    uint256 amount,
    address beneficiary,        // Receives minted tokens
    uint256 minReturnedTokens,  // Slippage protection
    string calldata memo,
    bytes calldata metadata     // Hook data
) external payable returns (uint256 beneficiaryTokenCount);

// Add funds without minting tokens
function addToBalanceOf(
    uint256 projectId,
    address token,
    uint256 amount,
    bool shouldReturnHeldFees,
    string calldata memo,
    bytes calldata metadata
) external payable;
```

#### Cash Outs (Redemptions)

```solidity
// Cash out tokens for funds
function cashOutTokensOf(
    address holder,
    uint256 projectId,
    uint256 cashOutCount,       // Tokens to burn
    address tokenToReclaim,     // Which token to receive
    uint256 minTokensReclaimed, // Slippage protection
    address payable beneficiary,
    bytes calldata metadata
) external returns (uint256 reclaimAmount);
```

#### Distributions

```solidity
// Send payouts to splits (within payout limit)
function sendPayoutsOf(
    uint256 projectId,
    address token,
    uint256 amount,
    uint256 currency,
    uint256 minTokensPaidOut
) external returns (uint256 amountPaidOut);

// Use surplus allowance (discretionary withdrawal)
function useAllowanceOf(
    uint256 projectId,
    address token,
    uint256 amount,
    uint256 currency,
    uint256 minTokensPaidOut,
    address payable beneficiary,
    address payable feeBeneficiary,
    string calldata memo
) external returns (uint256 netAmountPaidOut);
```

#### Terminal Management

```solidity
// Add token accounting contexts
function addAccountingContextsFor(
    uint256 projectId,
    JBAccountingContext[] calldata accountingContexts
) external;

// Migrate to new terminal
function migrateBalanceOf(
    uint256 projectId,
    address token,
    IJBTerminal to
) external returns (uint256 balance);

// Process held fees
function processHeldFeesOf(
    uint256 projectId,
    address token,
    uint256 count
) external;
```

#### View Functions

```solidity
function currentSurplusOf(
    uint256 projectId,
    JBAccountingContext[] memory accountingContexts,
    uint256 decimals,
    uint256 currency
) external view returns (uint256);

function accountingContextsOf(uint256 projectId)
    external view returns (JBAccountingContext[]);

function accountingContextForTokenOf(uint256 projectId, address token)
    external view returns (JBAccountingContext);

function heldFeesOf(uint256 projectId, address token, uint256 count)
    external view returns (JBFee[]);
```

---

## NANA-SUCKERS-V5: Cross-Chain Bridging

### What Are Suckers?

Suckers enable cross-chain token transfers between Juicebox projects. When a user burns tokens on one chain, they receive equivalent tokens on another chain. The sucker redeems locally and bridges funds to the peer network.

### Supported Bridges

- `JBOptimismSucker` - Ethereum ↔ Optimism
- `JBBaseSucker` - Ethereum ↔ Base
- `JBArbitrumSucker` - Ethereum ↔ Arbitrum

### Core Functions

```solidity
// Prepare tokens for bridging (burns locally)
function prepare(
    uint256 projectTokenAmount,
    address beneficiary,
    uint256 minTokensReclaimed,
    address tokenToReclaim
) external returns (uint256 terminalTokenAmount);

// Bridge outbox tree to remote chain
function toRemote(address token) external payable;

// Claim tokens on remote chain with merkle proof
function claim(JBClaim[] calldata claims) external;

// Get merkle root for verification
function outboxTreeRoot(address token) external view returns (bytes32);
```

### Requirements for Projects

- Present on both chains with same project ID
- 100% cash out rate enabled
- Owner minting enabled
- ERC-20 tokens deployed on both chains

---

## NANA-BUYBACK-HOOK-V5: Token Buybacks

### Purpose

Automatically routes payments through Uniswap V3 when swapping yields more tokens than direct minting. Acts as both a data hook and pay hook.

### How It Works

1. `beforePayRecordedWith()` compares: mint tokens vs. swap tokens
2. If swap is better, specifies this contract as pay hook with swap amount
3. `afterPayRecordedWith()` executes swap, burns received tokens, re-mints with reserved rate

### Core Functions

```solidity
// Set Uniswap pool for a project
function setPoolFor(
    uint256 projectId,
    address token,
    uint24 fee,
    uint32 twapWindow,
    uint256 twapSlippageTolerance
) external;

// Get pool configuration
function poolOf(uint256 projectId, address token)
    external view returns (IUniswapV3Pool);

// Data hook: determine payment route
function beforePayRecordedWith(JBBeforePayRecordedContext calldata context)
    external view returns (uint256 weight, JBPayHookSpecification[]);

// Pay hook: execute swap if beneficial
function afterPayRecordedWith(JBAfterPayRecordedContext calldata context)
    external payable;
```

---

## NANA-SWAP-TERMINAL-V5: Multi-Token Acceptance

### Purpose

Accept payments in any ERC-20 token and automatically swap to ETH/native token via Uniswap V3.

### Flow

1. User pays with any token (e.g., USDC)
2. Terminal swaps to ETH via configured Uniswap pool
3. ETH forwarded to primary terminal
4. Tokens minted for beneficiary

### Core Functions

```solidity
// Pay with any token (auto-swaps to ETH)
function pay(
    uint256 projectId,
    address token,              // Any ERC-20
    uint256 amount,
    address beneficiary,
    uint256 minReturnedTokens,
    string calldata memo,
    bytes calldata metadata     // Can include swap params
) external returns (uint256 beneficiaryTokenCount);

// Configure default Uniswap pool for token
function addDefaultPool(
    uint256 projectId,
    address token,
    IUniswapV3Pool pool
) external;
```

---

## NANA-721-HOOK-V5: Tiered NFTs

### Purpose

Mint tiered NFTs (ERC-721) when payments are received. Each tier has configurable price, supply, artwork, and voting power.

### Tier Properties

- **price**: Cost to mint from this tier
- **initialSupply**: Maximum mintable quantity
- **votingUnits**: Governance votes per NFT
- **reserveFrequency**: Auto-mint 1 bonus per N purchased
- **category**: Grouping for organization
- **encodedIPFSUri**: Artwork/metadata location
- **allowOwnerMint**: Owner can mint directly
- **transfersPausable**: Can restrict transfers

### Core Functions

```solidity
// Data hook: specify NFT minting
function beforePayRecordedWith(JBBeforePayRecordedContext calldata context)
    external view returns (uint256 weight, JBPayHookSpecification[]);

// Pay hook: mint NFTs based on payment
function afterPayRecordedWith(JBAfterPayRecordedContext calldata context)
    external payable;

// Cash out hook: burn NFTs to reclaim funds
function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context)
    external payable;

// Get tiers for a hook
function tiersOf(
    address hook,
    uint256[] calldata categories,
    bool includeResolvedUri,
    uint256 startingId,
    uint256 size
) external view returns (JB721Tier[]);

// Adjust tiers (add/remove)
function adjustTiers(JB721TierConfig[] calldata tierConfigs) external;

// Owner mint from specific tiers
function mintFor(
    uint256[] calldata tierIds,
    address beneficiary
) external returns (uint256[] tokenIds);
```

---

## NANA-PERMISSION-IDS-V5: Access Control

### All Permission IDs

| ID | Name | Allows |
|----|------|--------|
| 1 | ROOT | All operations (superuser) |
| 2 | QUEUE_RULESETS | Queue new rulesets |
| 3 | CASH_OUT_TOKENS | Cash out tokens on behalf of holder |
| 4 | SEND_PAYOUTS | Trigger payout distributions |
| 5 | MIGRATE_TERMINAL | Migrate terminal balance |
| 6 | SET_PROJECT_URI | Update project metadata URI |
| 7 | DEPLOY_ERC20 | Deploy ERC-20 token for project |
| 8 | SET_TOKEN | Set project's token |
| 9 | MINT_TOKENS | Mint project tokens |
| 10 | BURN_TOKENS | Burn tokens |
| 11 | CLAIM_TOKENS | Convert credits to ERC-20 |
| 12 | TRANSFER_CREDITS | Transfer credits between addresses |
| 13 | SET_CONTROLLER | Change project controller |
| 14 | SET_TERMINALS | Modify project terminals |
| 15 | SET_PRIMARY_TERMINAL | Set primary terminal for token |
| 16 | USE_ALLOWANCE | Use surplus allowance |
| 17 | SET_SPLIT_GROUPS | Modify split groups |
| 18 | ADD_PRICE_FEED | Add currency price feed |
| 19 | ADD_ACCOUNTING_CONTEXTS | Add token acceptance |
| 20 | ADJUST_721_TIERS | Modify NFT tiers |
| 21 | SET_721_METADATA | Update NFT metadata |
| 22 | MINT_721 | Mint NFTs directly |
| 23 | SET_721_DISCOUNT_PERCENT | Set NFT discount |
| 24 | SET_BUYBACK_TWAP | Configure buyback TWAP |
| 25 | SET_BUYBACK_POOL | Set buyback Uniswap pool |
| 26 | ADD_SWAP_TERMINAL_POOL | Add swap terminal pool |
| 27 | ADD_SWAP_TERMINAL_TWAP_PARAMS | Set swap terminal TWAP |
| 28 | MAP_SUCKER_TOKEN | Map sucker token |
| 29 | DEPLOY_SUCKERS | Deploy cross-chain suckers |
| 30 | SUCKER_SAFETY | Sucker safety operations |

### Permission Ranges by Repository

| ID Range | Repository |
|----------|------------|
| 1 | ROOT (all contracts) |
| 2-19 | nana-core |
| 20-23 | nana-721-hook |
| 24-25 | nana-buyback-hook |
| 26-27 | nana-swap-terminal |
| 28-30 | nana-suckers |

### JBPermissions Functions

```solidity
// Grant permissions
function setPermissionsFor(
    address account,
    JBPermissionsData calldata permissionsData
) external;

// Check permission
function hasPermission(
    address operator,
    address account,
    uint256 projectId,
    uint256 permissionId,
    bool includeRoot,
    bool includeWildcardProjectId
) external view returns (bool);

// Get all permissions for operator
function permissionsOf(
    address operator,
    address account,
    uint256 projectId
) external view returns (uint256);
```

---

## NANA-OWNABLE-V5: Project-Based Ownership

### Purpose

Extend OpenZeppelin Ownable to support Juicebox project ownership and permission delegation.

### Key Features

1. **Project Ownership**: Transfer ownership to a Juicebox project (any project owner has access)
2. **Permission Delegation**: Grant `onlyOwner` access via JBPermissions
3. **Meta-Transaction Support**: Compatible with ERC-2771

### Contracts

- `JBOwnable` - For contracts without existing ownership
- `JBOwnableOverride` - For contracts inheriting OpenZeppelin Ownable

---

## NANA-OMNICHAIN-DEPLOYERS-V5: Multi-Chain Deployment

### Purpose

Deploy Juicebox projects with suckers across multiple chains in a single transaction.

### Supported Networks

- Ethereum Mainnet
- Sepolia Testnet
- Optimism Mainnet/Testnet

### Usage

Deploy project configuration that automatically sets up:
- Project on each target chain
- Sucker pairs for cross-chain bridging
- Consistent project configuration

---

## REVNET-CORE-V5: Autonomous Treasury Networks

### What Is a Revnet?

A Revnet is an **unowned Juicebox project** that operates autonomously after deployment. The deployer contract owns the project NFT, implementing hooks and delegating limited permissions.

### Deployer Options

| Deployer | Features |
|----------|----------|
| `BasicRevnetDeployer` | Standard revnet |
| `PayHookRevnetDeployer` | + custom pay hooks |
| `Tiered721RevnetDeployer` | + tiered NFT support |
| `CroptopRevnetDeployer` | + public posting |

### Key Concepts

**Stages**: Revnets progress through stages with different parameters
- Initial weight, price ceiling, price floor
- Reserved rate distribution
- Boost periods for early supporters

**Premint**: Tokens minted to beneficiaries at launch

**Boost**: Temporary increased token allocation for specified recipients

### REVDeployer Functions

```solidity
// Deploy a new revnet
function deployFor(
    uint256 revnetId,
    REVConfig calldata configuration,
    JBTerminalConfig[] calldata terminalConfigurations,
    REVBuybackHookConfig calldata buybackHookConfiguration,
    REVSuckerDeploymentConfig calldata suckerDeploymentConfiguration
) external returns (uint256 projectId);

// Data hook: route payments through buyback
function beforePayRecordedWith(JBBeforePayRecordedContext calldata context)
    external view returns (uint256 weight, JBPayHookSpecification[]);

// Cash out hook: extract fees
function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context)
    external payable;
```

---

## CROPTOP-CORE-V5: Public NFT Posting

### What Is Croptop?

Croptop opens a project's NFT collection for public contributions. Anyone can post new NFT tiers if they meet criteria set by the project owner.

### CTPublisher Functions

```solidity
// Configure posting criteria
function configurePostingCriteriaFor(
    IJB721TiersHook hook,
    uint256 category,
    uint256 minimumPrice,
    uint256 minimumTotalSupply,
    uint256 maximumTotalSupply,
    address[] calldata allowedAddresses
) external;

// Post new NFT and mint initial copies
function mintFrom(
    IJB721TiersHook hook,
    JBDeploy721TierConfig[] calldata tierConfigs,
    address beneficiary,
    address payable feeBeneficiary,
    bytes calldata additionalPayMetadata
) external payable;

// Get posting criteria
function allowanceFor(IJB721TiersHook hook, uint256 category)
    external view returns (CTAllowedPost);

// Get tier data for URIs
function tiersFor(IJB721TiersHook hook, string[] calldata uris)
    external view returns (JB721Tier[]);
```

### Posting Flow

1. Owner calls `configurePostingCriteriaFor()` with price/supply requirements
2. Anyone posts via `mintFrom()` with tier config and payment
3. System validates against criteria (price ≥ minimum, supply within range)
4. NFT tier created, fee (1/20th) sent to fee treasury
5. Beneficiary receives initial mint

---

## Fee Structure

### Standard Fees (2.5%)

Applied by JBMultiTerminal on:
- Payouts to wallets (project-to-project exempt)
- Surplus allowance withdrawals
- Cash outs with < 100% cash out rate

### Fee Processing

- Fees route to Project #1 (protocol treasury)
- "Held fees" mode allows 28-day refund window
- Feeless addresses can be registered for exemption

---

## Protocol Constants

```solidity
// Native token identifier
address constant NATIVE_TOKEN = 0x000000000000000000000000000000000000EEEe;

// Max values
uint256 constant MAX_RESERVED_RATE = 10000;      // 100%
uint256 constant MAX_CASH_OUT_TAX_RATE = 10000;  // 100%
uint256 constant MAX_FEE = 250;                   // 2.5%

// Split percent precision
uint256 constant SPLITS_TOTAL_PERCENT = 1_000_000_000;  // 100%
```

---

## Example Workflows

### Create Project with Buyback Hook

1. Deploy `JBBuybackHook` for your token
2. Call `launchProjectFor()` with ruleset metadata:
   - `useDataHookForPay: true`
   - `dataHook: buybackHookAddress`
3. Payments automatically route through Uniswap when beneficial

### Deploy a Revnet

1. Choose deployer (Basic, PayHook, Tiered721, Croptop)
2. Configure stages, premint, boost parameters
3. Call `deployFor()` with configuration
4. Revnet operates autonomously

### Enable Cross-Chain

1. Deploy project on both chains with same ID
2. Deploy sucker pair via `JBSuckerRegistry`
3. Enable 100% cash out rate and owner minting
4. Users can `prepare()` on one chain, `claim()` on other

---

## Source Repositories

- [nana-core-v5](https://github.com/Bananapus/nana-core-v5)
- [nana-suckers-v5](https://github.com/Bananapus/nana-suckers-v5)
- [nana-buyback-hook-v5](https://github.com/Bananapus/nana-buyback-hook-v5)
- [nana-swap-terminal-v5](https://github.com/Bananapus/nana-swap-terminal-v5)
- [nana-721-hook-v5](https://github.com/Bananapus/nana-721-hook-v5)
- [nana-permission-ids-v5](https://github.com/Bananapus/nana-permission-ids-v5)
- [nana-ownable-v5](https://github.com/Bananapus/nana-ownable-v5)
- [nana-omnichain-deployers-v5](https://github.com/Bananapus/nana-omnichain-deployers-v5)
- [revnet-core-v5](https://github.com/rev-net/revnet-core-v5)
- [croptop-core-v5](https://github.com/mejango/croptop-core-v5)

### jb-v5-currency-types/SKILL.md

---
name: jb-v5-currency-types
description: |
  Juicebox V5 currency system with two distinct types: real-world currencies and token-derived currencies.
  Use when: (1) configuring ruleset.baseCurrency, (2) setting up JBAccountingContext, (3) working with
  cross-chain projects, (4) confused about why currency values differ between chains, (5) seeing
  unexpected issuance rates across chains. Critical: baseCurrency must ALWAYS use real-world currencies
  (1=ETH, 2=USD), never token-derived currencies. Token currencies vary by chain address.
---

# Juicebox V5 Currency Types

## Problem

Juicebox V5 has two different currency systems that are easy to confuse, leading to:
- Inconsistent issuance rates across chains
- Projects vulnerable to stablecoin depegs
- Misconfigured accounting contexts
- Cross-chain ruleset interpretation failures

## Context / Trigger Conditions

Apply this knowledge when:
- Setting `ruleset.baseCurrency` for token issuance
- Configuring `JBAccountingContext.currency` for terminals
- Working with `JBCurrencyAmount` in payout limits or allowances
- Building cross-chain projects that need consistent behavior
- Debugging why issuance rates differ between chains
- Seeing different currency values for "the same" token on different chains

## Solution

### Two Currency Systems

**1. Real-World Currencies (JBCurrencies)**

Abstract values representing the concept of a currency, chain-agnostic:

| Currency | Value | Use For |
|----------|-------|---------|
| ETH | 1 | "Per ETH" pricing regardless of chain |
| USD | 2 | "Per dollar" pricing regardless of chain |

These are stable across ALL chains. `baseCurrency=2` means "issue X tokens per USD" whether you're on Ethereum, Base, Celo, or Polygon.

**2. Token-Derived Currencies**

Computed from token addresses, chain-specific:

```solidity
currency = uint32(uint160(tokenAddress))
```

| Token | Chain | Address | Currency |
|-------|-------|---------|----------|
| USDC | Ethereum | 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48 | 909516616 |
| USDC | Optimism | 0x0b2C639c533813f4Aa9D7837CAf62653d097Ff85 | 3530704773 |
| USDC | Base | 0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913 | 3169378579 |
| USDC | Arbitrum | 0xaf88d065e77c8cC2239327C5EDb3A432268e5831 | 1156540465 |
| NATIVE_TOKEN | All | 0xEEEE...EEEe | 4008636142 |

### When to Use Which

| Field | Use | Why |
|-------|-----|-----|
| `ruleset.baseCurrency` | **Real-world only** (1 or 2) | Rulesets must be interpretable consistently across ALL chains |
| `JBAccountingContext.currency` | **Token-derived** | You're tracking a specific token at a specific address |
| `JBCurrencyAmount.currency` | Either | Depends on whether you want abstract value or token-specific |
| `JBFundAccessLimitGroup` amounts | Either | Use real-world for cross-chain consistency |

### Critical Rules

1. **NEVER use token currencies for `baseCurrency`**
   - Token addresses change across chains
   - Would cause different issuance rates per chain
   - Breaks cross-chain project consistency

2. **NEVER use NATIVE_TOKEN's currency (4008636142) for `baseCurrency`**
   - Different chains have different native tokens (ETH, CELO, MATIC, etc.)
   - NATIVE_TOKEN represents "whatever is native on this chain" - not specifically ETH
   - If you want issuance relative to ETH, use `JBCurrencies.ETH` (which is `1`)
   - JBPrices provides a 1:1 price feed between NATIVE_TOKEN currency and ETH currency on chains where ETH is the native token

3. **ALWAYS use token currencies for `JBAccountingContext`**
   - Formula: `currency = uint32(uint160(token))`
   - The terminal needs to know exactly which token it's accounting for

4. **USD vs USDC distinction matters**
   - USD (2) = abstract dollar concept
   - USDC (token-derived) = specific stablecoin
   - If USDC depegs to $0.98, a project with `baseCurrency=2` still issues tokens per dollar (protected)
   - JBPrices handles the exchange rate between USD and USDC

### JBPrices

JBPrices manages exchange rates between:
- Real-world currencies (ETH ↔ USD)
- Token currencies (USDC ↔ USD, ETH token ↔ ETH concept)
- Cross-currency conversions for payments and cash outs

## Verification

To verify correct configuration:
1. Check `baseCurrency` is 1 or 2, never a large token-derived number
2. Check `JBAccountingContext.currency` matches `uint32(uint160(token))`
3. Deploy to testnet on two different chains and verify issuance rates match

## Example

**Correct cross-chain project configuration:**

```javascript
const rulesetConfig = {
  // ... other fields
  metadata: {
    baseCurrency: 2,  // USD - same on all chains
    // ...
  }
}

const terminalConfig = {
  terminal: JBMultiTerminal5_1,
  accountingContextsToAccept: [{
    token: USDC_ADDRESS[chainId],  // Different per chain
    decimals: 6,
    currency: uint32(uint160(USDC_ADDRESS[chainId]))  // Different per chain
  }]
}
```

**Wrong:**
```javascript
const rulesetConfig = {
  metadata: {
    baseCurrency: 909516616,  // WRONG! This is Ethereum USDC's token currency
    // This would break on other chains or if USDC depegs
  }
}
```

**Also wrong:**
```javascript
const rulesetConfig = {
  metadata: {
    baseCurrency: 4008636142,  // WRONG! This is NATIVE_TOKEN's currency
    // NATIVE_TOKEN is CELO on Celo, MATIC on Polygon, etc.
    // If you want "per ETH" issuance, use 1 (JBCurrencies.ETH)
  }
}
```

## Notes

- Price feeds between all currency types are managed by JBPrices contract
- The NATIVE_TOKEN address (0xEEEE...EEEe) is special and constant across chains, but represents different actual tokens per chain
- `baseCurrency=1` (ETH) means "issue tokens relative to ETH the asset" - JBPrices correlates NATIVE_TOKEN to ETH at 1:1 on ETH-native chains
- On non-ETH-native chains (Celo, Polygon), JBPrices provides the ETH/NATIVE_TOKEN exchange rate so issuance stays ETH-denominated
- This architecture enables truly portable rulesets that behave identically regardless of deployment chain
- The separation between "real-world currency concepts" and "token-derived currencies" is what makes cross-chain consistency possible

## Related Skills

- `/jb-suckers` - Cross-chain bridging mechanics via sucker contracts
- `/jb-omnichain-ui` - Building omnichain UIs with Relayr and Bendystraw

### jb-v5-impl/SKILL.md

---
name: jb-v5-impl
description: Deep implementation knowledge for Juicebox V5 protocol. Covers internal mechanics, edge cases, tradeoffs, gas considerations, and critical integration patterns. Use when reasoning about how things work internally.
---

# Juicebox V5 Implementation Deep Dive

This skill provides deep implementation knowledge for integrators, covering internal mechanics, edge cases, tradeoffs, and critical considerations.

---

## Payment Flow Internals

### JBMultiTerminal.pay() Execution

```
User calls pay()
  → _pay() internal
    → STORE.recordPaymentFrom()
      → Validates ruleset exists and !pausePay
      → Invokes data hook if useDataHookForPay
      → Calculates tokens: mulDiv(amount, weight, weightRatio)
      → Returns hook specifications
    → TOKENS.mintFor() via controller
    → Executes pay hook specifications
    → Emits Pay event
  → Validates minReturnedTokens
```

### Critical Implementation Details

**Weight Calculation**: Token minting uses fixed-point math with 18 decimals:
```solidity
tokenCount = mulDiv(amount.value, weight, 10**18)
```
The `weight` is the ruleset's configured weight (tokens per unit of currency).

**Data Hook Override**: When `useDataHookForPay` is true, the data hook can:
- Return a modified weight (affecting token count)
- Specify pay hooks to receive forwarded funds
- Pass custom metadata to pay hooks

**Hook Execution Order**: Pay hooks execute sequentially after token minting. Each hook receives its specified amount from the payment.

### Edge Cases

1. **Zero weight**: No tokens minted, but payment still accepted
2. **Data hook reverts**: Entire payment reverts
3. **Pay hook reverts**: Entire payment reverts (no partial execution)
4. **Insufficient minReturnedTokens**: Reverts after all execution (gas wasted)

### Gas Considerations

- Single payment without hooks: ~150k gas
- With data hook: +50-100k gas depending on hook complexity
- Each pay hook: +variable gas based on hook logic
- Metadata decoding adds ~5k gas per 32 bytes

---

## Cash Out (Redemption) Mechanics

### Bonding Curve Formula

The cash out calculation implements a modified bonding curve:

```
Base = (surplus × cashOutCount) / totalSupply

taxFactor = (MAX_RATE - taxRate) + (taxRate × cashOutCount / totalSupply)

reclaimAmount = base × taxFactor / MAX_RATE
```

Where `MAX_RATE = 10000` (representing 100%).

### Tax Rate Implications

| Tax Rate | Effect |
|----------|--------|
| 0% | Linear redemption: get proportional share of surplus |
| 50% | Partial penalty: larger redemptions penalized more |
| 100% | No redemption possible: returns 0 |

**Critical Insight**: The tax rate creates a curve where:
- Small redemptions get closer to proportional value
- Large redemptions (relative to supply) are penalized exponentially
- At 100% tax rate, surplus is locked forever

### Surplus Calculation

Surplus is calculated as:
```
surplus = balance - remainingPayoutLimit
```

The `useTotalSurplusForCashOuts` metadata flag determines whether to use:
- **Terminal surplus**: Only this terminal's balance minus its payout limit
- **Total surplus**: Aggregated across all project terminals

**Tradeoff**: Total surplus provides more accurate valuation but costs more gas due to multi-terminal queries.

### Edge Cases

1. **Zero surplus**: No reclaim possible regardless of token count
2. **100% tax rate**: Returns 0, tokens still burned
3. **Cash out count > total supply**: Reverts
4. **Paused cash outs**: Reverts via ruleset check

---

## Ruleset Transition Mechanics

### Approval Hook Flow

```
Queue ruleset
  → approvalHook.approvalStatusOf() called
  → If ApprovalExpected: queued but not yet active
  → If Approved: becomes current when start time reached
  → If Failed/Empty: reverts to base ruleset
```

**JBDeadline Implementation**: Requires `DURATION()` seconds between queue time and ruleset start. If queued too late, approval fails.

### Weight Cut Algorithm

Weight is cut exponentially each cycle:
```solidity
newWeight = weight × (MAX_CUT - weightCutPercent) / MAX_CUT
```

Applied iteratively for each cycle that has passed.

**Optimization**: For large cycle counts (>1000), the contract uses cached intermediate values to avoid O(n) computation:
```solidity
if (multiple > 1000) {
    // Use cached values at 50,000 interval checkpoints
}
```

### Ruleset Inheritance

When a ruleset is queued:
1. It inherits from the current (or latest approved) ruleset
2. Only changed parameters override inherited values
3. The `basedOnId` field tracks inheritance chain

**Critical Consideration**: If an approval hook rejects a ruleset, the system walks backward through the inheritance chain to find the latest approved ancestor.

### Cycle Number Derivation

```solidity
cycleNumber = 1 + (currentTime - start) / duration
```

For rulesets with `duration = 0` (infinite), cycle number stays at 1.

---

## Reserved Token Distribution

### Accumulation Model

Reserved tokens don't mint immediately. Instead:
```solidity
pendingReservedTokenBalanceOf[projectId] += (tokenCount × reservedRate) / MAX_RATE
```

Tokens accumulate until `sendReservedTokensToSplitsOf()` is called.

### Distribution Flow

```
sendReservedTokensToSplitsOf()
  → Reads pendingReservedTokenBalanceOf
  → Resets pending balance to 0
  → Mints all reserved tokens to controller
  → Distributes via _sendReservedTokensToSplitGroupOf()
    → For each split:
      → If projectId set: pay that project
      → If hook set: call hook
      → Else: transfer to beneficiary
  → Leftover sent to project owner
```

### Tradeoffs

**Batched Distribution**:
- Pro: Gas efficient (one mint operation)
- Con: Recipients wait for manual trigger
- Con: Large accumulations can hit gas limits

**Per-Payment Distribution** (alternative pattern):
- Pro: Immediate distribution
- Con: Higher per-payment gas cost

---

## Splits System Details

### Storage Packing

Splits use packed storage for gas efficiency:
```
Slot 1: percent (32) | projectId (64) | beneficiary (160)
Slot 2: preferAddToBalance (1) | lockedUntil (48) | hook (160)
```

### Locked Splits Behavior

When updating splits:
1. All currently locked splits must be included
2. Lock period can only be extended, never shortened
3. Other properties of locked splits cannot change

**Edge Case**: If a locked split's beneficiary becomes a contract that can't receive funds, those funds are stuck until lock expires.

### Split Execution

```solidity
for each split:
    amount = totalAmount × split.percent / SPLITS_TOTAL_PERCENT

    if (split.hook != address(0)):
        // Optimistically transfer to hook
        hook.processSplitWith(context)
    else if (split.projectId != 0):
        if (split.preferAddToBalance):
            terminal.addToBalanceOf(projectId, ...)
        else:
            terminal.pay(projectId, ...)
    else:
        // Direct transfer to beneficiary
```

**Critical**: Split hooks receive funds optimistically before `processSplitWith()` is called. Malicious hooks could steal funds.

---

## Buyback Hook Decision Logic

### Mint vs Swap Comparison

```
mintTokens = amount × weight / 10^18
swapTokens = TWAP_quote - slippageTolerance

if (swapTokens > mintTokens):
    route through swap
else:
    standard mint
```

### TWAP Calculation

1. Fetch oldest observation from Uniswap pool
2. If observation window < configured TWAP window, use available window
3. Calculate arithmetic mean tick over window
4. Convert tick to price quote
5. Apply slippage tolerance based on swap size vs. pool liquidity

### Slippage Tolerance Tiers

```
base = (amountIn × 10 × DENOMINATOR) / poolLiquidity

if base > 150 bps: tolerance = 12%
if base > 100 bps: tolerance = 33%
if base > 75 bps: tolerance = 5%
... (progressive reduction)
```

### Failure Handling

```solidity
try uniswapPool.swap(...) returns (int256 amount0, int256 amount1) {
    // Process successful swap
} catch {
    // Return 0, triggering fallback to standard mint
}
```

**Critical**: Failed swaps don't revert the entire payment. The hook gracefully falls back to standard minting.

### Leftover Handling

After swap execution:
```solidity
if (leftoverAmount > 0) {
    controller.mintTokensOf(projectId, leftoverAmount, beneficiary, ...)
}
```

Ensures no user funds are lost to rounding or partial swaps.

---

## 721 Hook Tier Mechanics

### Payment Processing Flow

```
afterPayRecordedWith()
  → Decode metadata for tier IDs
  → If no tiers specified: auto-select based on price
  → STORE.recordMint() validates:
    → Total tier prices ≤ payment amount
    → Tiers have remaining supply
    → Tiers are active
  → Mint NFTs to beneficiary
  → Handle leftover as credits or revert
```

### Credit System

```solidity
payCreditsOf[payer] += leftover

// On next payment:
effectiveAmount = payment + payCreditsOf[payer]
payCreditsOf[payer] = 0
```

**Tradeoff**: Credits provide flexibility but:
- Accumulate dust from rounding
- Can't be withdrawn, only used for NFTs
- Lost if hook is changed

### Cash Out Weight

Each NFT's cash out value equals its tier price:
```solidity
weight = tier.price × redemptionRate
```

The `totalCashOutWeight()` aggregates all outstanding NFT values for proportion calculations.

**Critical**: If NFT prices vary significantly, small-price NFT holders receive proportionally less than their initial payment.

---

## Fee Mechanics

### Fee Calculation

```solidity
FEE = 25  // 2.5% (out of 1000)
feeAmount = amount × FEE / (1000 + FEE)  // ~2.44% of gross
```

Note: Fee is calculated as a portion of the gross amount, not added on top.

### Fee Applicability

Fees apply to:
- Payouts to non-project addresses
- Surplus allowance usage
- Cash outs with tax rate < 100%

Fees exempt:
- Project-to-project payments
- Feeless addresses (registered in JBFeelessAddresses)
- Internal transfers

### Held Fees

When `holdFees` is true in ruleset metadata:
```solidity
heldFeesOf[projectId][token].push(fee)
// Fees held for 28 days
// Can be refunded by adding equivalent to balance
```

After 28 days, held fees can be processed to the fee beneficiary (Project #1).

---

## Integration Recommendations

### For Payment Integrators

1. **Always set reasonable minReturnedTokens** to protect against frontrunning
2. **Consider data hook gas costs** when estimating transaction costs
3. **Handle pay hook reverts** gracefully in UI
4. **Validate metadata encoding** matches hook expectations

### For Hook Developers

1. **Keep beforePayRecordedWith() view-only and light** - it runs on every payment
2. **Handle failures gracefully** in afterPayRecordedWith() - don't lock user funds
3. **Validate msg.sender** is an authorized terminal
4. **Consider reentrancy** - hooks receive funds before execution

### For Project Operators

1. **Lock critical splits** to prevent rug pulls
2. **Use approval hooks** for governance-controlled projects
3. **Monitor pending reserved tokens** and distribute regularly
4. **Set appropriate payout limits** to constrain risk

### Gas Optimization Tips

1. **Batch operations** when possible (queue multiple rulesets)
2. **Use credits** for 721 hook instead of exact payments
3. **Distribute reserved tokens** during low-gas periods
4. **Consider total vs terminal surplus** tradeoff for cash outs

---

## Common Pitfalls

1. **Setting minReturnedTokens = 0**: Vulnerable to sandwich attacks
2. **Forgetting to include locked splits**: Update transaction reverts
3. **Assuming immediate reserved distribution**: Tokens accumulate
4. **Not handling hook metadata correctly**: Silent failures or reverts
5. **Ignoring approval hook delays**: Rulesets rejected if queued late
6. **Underestimating gas for multi-hook payments**: Transaction fails
7. **Not validating surplus exists before cash out**: Wasted gas on revert

---

## Core Infrastructure Contracts

### JBDirectory

The directory manages terminal and controller assignments for projects.

#### Storage Architecture

```solidity
mapping(uint256 projectId => IJBController) public controllerOf;
mapping(uint256 projectId => IJBTerminal[]) internal _terminalsOf;
mapping(uint256 projectId => mapping(address token => IJBTerminal)) internal _primaryTerminalOf;
mapping(address => bool) public isAllowedToSetFirstController;
```

#### Terminal Management

**setTerminalsOf()** replaces the entire terminal array:
- Validates no duplicates via nested loop
- Requires `SET_TERMINALS` permission OR caller is project controller
- Checks ruleset's `setTerminalsAllowed` flag (bypassed if controller is caller)

**primaryTerminalOf()** resolution:
1. Return explicitly-set primary terminal if still valid
2. Otherwise, return first terminal accepting that token
3. Return zero address if none found

#### Controller Migration

**setControllerOf()** handles migration:
1. Validates `SET_CONTROLLER` permission OR first-time setup via allowlist
2. Checks ruleset's `setControllerAllowed` flag
3. Calls `IJBMigratable.migrate()` on old controller if interface supported

**Critical**: First controller can only be set by addresses on the `isAllowedToSetFirstController` allowlist.

---

### JBProjects

ERC-721 contract where each token represents a Juicebox project.

#### Project Creation

```solidity
function createFor(address owner) external returns (uint256 projectId) {
    projectId = ++count;
    _mint(owner, projectId);
}
```

The `count` variable acts as both total project counter and next project ID.

#### Metadata Resolution

```solidity
function tokenURI(uint256 projectId) public view override returns (string memory) {
    if (address(tokenUriResolver) == address(0)) return "";
    return tokenUriResolver.tokenUriOf(address(this), projectId);
}
```

**Graceful Degradation**: Returns empty string if no resolver set, preventing reverts.

#### ERC-2771 Support

Overrides `_msgSender()`, `_msgData()`, and `_contextSuffixLength()` for meta-transaction support via trusted forwarder.

---

### JBPermissions

Bitmap-based permission system enabling granular access control.

#### Storage Architecture

```solidity
mapping(
    address operator => mapping(
        address account => mapping(
            uint256 projectId => uint256 packedPermissions
        )
    )
) public permissionsOf;
```

Each bit in the `uint256` represents one of 256 possible permissions. Project ID `0` is the wildcard, granting permissions across all projects.

#### Permission Checking

**hasPermission()** implements hierarchical evaluation:

```
1. If includeRoot && operator has ROOT permission:
   → Check specific project OR wildcard project
   → Return true if ROOT found

2. Check specific permissionId bit on specific project

3. If includeWildcardProjectId:
   → Check specific permissionId bit on project 0
```

**hasPermissions()** (batch check):
- Returns true immediately if ROOT permission exists
- Iterates through all requested permissions
- Returns false if ANY permission missing

#### Security Constraints in setPermissionsFor()

```solidity
// Only account holder or authorized operators can modify
if (_msgSender() != account) {
    // Operators cannot grant ROOT permission
    if (permissionsData.permissionIds contains ROOT) revert;

    // ROOT operators cannot modify wildcard project
    if (projectId == 0) revert;

    // Must have ROOT on specific project to modify
    if (!hasPermission(ROOT, projectId)) revert;
}
```

**Edge Cases**:
- Permission ID 0 is reserved, cannot be set
- Permission IDs > 255 revert with `PermissionIdOutOfBounds`
- Empty permission arrays are valid (clears all permissions)

---

### JBTokens

Dual-balance system supporting both unclaimed credits and ERC-20 tokens.

#### Storage Design

```solidity
mapping(address holder => mapping(uint256 projectId => uint256)) public creditBalanceOf;
mapping(uint256 projectId => uint256) public totalCreditSupplyOf;
mapping(uint256 projectId => IJBToken) public tokenOf;
mapping(IJBToken token => uint256) public projectIdOf;
```

#### Minting Logic

**mintFor()** chooses based on ERC-20 existence:
```solidity
if (tokenOf[projectId] != address(0)) {
    token.mint(holder, count);  // Direct ERC-20 mint
} else {
    creditBalanceOf[holder][projectId] += count;  // Store as credits
    totalCreditSupplyOf[projectId] += count;
}
```

#### Burning Priority

**burnFrom()** burns credits first, then tokens:
```solidity
uint256 creditBalance = creditBalanceOf[holder][projectId];
uint256 tokensToBurn = creditBalance < count ? count - creditBalance : 0;
uint256 creditsToBurn = count - tokensToBurn;

// Burn credits
creditBalanceOf[holder][projectId] -= creditsToBurn;
totalCreditSupplyOf[projectId] -= creditsToBurn;

// Burn tokens
if (tokensToBurn > 0) token.burn(holder, tokensToBurn);
```

#### ERC-20 Deployment

**deployERC20For()** uses minimal proxy clones:
- Validates project doesn't already have token
- Deploys via `Clones.clone()` or `Clones.cloneDeterministic()`
- Links bidirectionally: `tokenOf[projectId]` and `projectIdOf[token]`

**setTokenFor()** validates external tokens:
- Token must use 18 decimals
- Token must return true from `canBeAddedTo(projectId)`
- Token must not be assigned to another project

---

### Custom ERC20 Token Integration

The JBTokens system supports custom ERC20 tokens, enabling advanced tokenomics while preserving Juicebox's payment and redemption mechanics.

#### How Custom Tokens Work

When `setTokenFor()` is called with a custom token:

```solidity
function setTokenFor(uint256 projectId, IJBToken token) external {
    // 1. Validate token is compatible
    if (token.decimals() != 18) revert JBTokens_TokensMustHave18Decimals();
    if (!token.canBeAddedTo(projectId)) revert JBTokens_TokenCannotBeAddedTo();
    if (projectIdOf[token] != 0) revert JBTokens_TokenAlreadyAssigned();

    // 2. Store bidirectional mapping
    tokenOf[projectId] = token;
    projectIdOf[token] = projectId;

    // 3. Existing credits remain claimable
    // totalCreditSupplyOf[projectId] stays unchanged
}
```

**Key Insight**: Setting a custom token doesn't migrate existing credits. Credit holders must call `claimTokensFor()` to convert credits to the ERC20.

#### Mint/Burn Flow with Custom Tokens

When payments are received:
```
pay() → mintTokensOf() → JBTokens.mintFor()
                              ↓
                         customToken.mint(holder, amount)
```

When cash outs occur:
```
cashOutTokensOf() → burnTokensOf() → JBTokens.burnFrom()
                                          ↓
                                     // Burns credits first, then tokens
                                     customToken.burn(holder, tokensToBurn)
```

**Critical**: The controller calls `mint()` and `burn()` directly on your token. Your token MUST grant these permissions to the controller address.

#### Custom Token Requirements

| Requirement | Reason |
|-------------|--------|
| **18 decimals** | All Juicebox math (weights, rates) assumes 18 decimals |
| **canBeAddedTo()** | Validates token agrees to serve this project |
| **mint(address, uint256)** | Controller must mint on payments |
| **burn(address, uint256)** | Controller must burn on cash outs |
| **Controller access** | Token must authorize JBController for mint/burn |

#### Common Custom Token Patterns

**1. Transfer Tax Token**
```solidity
function _update(address from, address to, uint256 amount) internal override {
    // Skip tax for controller operations (mints/burns)
    if (from == address(0) || to == address(0) || msg.sender == controller) {
        super._update(from, to, amount);
        return;
    }
    // Apply tax on transfers
    uint256 tax = (amount * TAX_RATE) / 10000;
    super._update(from, taxRecipient, tax);
    super._update(from, to, amount - tax);
}
```

**Tradeoff**: Tax revenue goes to `taxRecipient`, not the Juicebox treasury. Consider routing tax to the project via `addToBalanceOf()`.

**2. Rebasing Token**
```solidity
// Track shares instead of balances
mapping(address => uint256) private _shares;
uint256 public totalShares;
uint256 public rebaseIndex = 1e18; // Starts at 1:1

function balanceOf(address account) public view override returns (uint256) {
    return (_shares[account] * rebaseIndex) / 1e18;
}

function rebase(uint256 newIndex) external onlyOwner {
    rebaseIndex = newIndex;
    // All balances scale proportionally
}
```

**Tradeoff**: Cash out calculations use `totalSupply()`. Rebasing changes supply without minting, which affects redemption value.

**3. Governance Token (ERC20Votes)**
```solidity
import {ERC20Votes} from "@openzeppelin/contracts/token/ERC20/extensions/ERC20Votes.sol";

contract GovernanceProjectToken is ERC20Votes {
    address public controller;

    function mint(address to, uint256 amount) external {
        require(msg.sender == controller, "Only controller");
        _mint(to, amount);
    }

    // Inherits delegation, checkpointing, getPastVotes()
}
```

**Benefit**: Token holders can vote on external governance proposals while maintaining Juicebox treasury mechanics.

**4. Editable Name/Symbol Token**
```solidity
contract EditableProjectToken is ERC20 {
    string private _tokenName;
    string private _tokenSymbol;

    function name() public view override returns (string memory) { return _tokenName; }
    function symbol() public view override returns (string memory) { return _tokenSymbol; }

    function setName(string calldata newName) external onlyProjectOwner {
        _tokenName = newName;
    }

    function setSymbol(string calldata newSymbol) external onlyProjectOwner {
        _tokenSymbol = newSymbol;
    }
}
```

**Benefit**: Rebrand without redeploying token or migrating liquidity. Project owner controls metadata.

**5. Vesting Token with Per-Address Schedules**
```solidity
contract VestingProjectToken is ERC20 {
    struct VestingSchedule {
        uint256 totalAmount;     // Total tokens in this schedule
        uint256 released;        // Already released/transferred
        uint40 start;            // Vesting start timestamp
        uint40 cliff;            // Cliff end timestamp
        uint40 duration;         // Total vesting duration
    }

    mapping(address => VestingSchedule) public vestingOf;

    function vestedAmountOf(address account) public view returns (uint256) {
        VestingSchedule memory schedule = vestingOf[account];
        if (schedule.totalAmount == 0) return balanceOf(account);
        if (block.timestamp < schedule.cliff) return 0;
        if (block.timestamp >= schedule.start + schedule.duration) {
            return schedule.totalAmount;
        }
        uint256 elapsed = block.timestamp - schedule.start;
        return (schedule.totalAmount * elapsed) / schedule.duration;
    }

    function _update(address from, address to, uint256 amount) internal override {
        // Skip vesting checks for mints, burns, controller ops
        if (from == address(0) || to == address(0) || msg.sender == controller) {
            super._update(from, to, amount);
            return;
        }

        VestingSchedule storage schedule = vestingOf[from];
        if (schedule.totalAmount == 0) {
            super._update(from, to, amount);
            return;
        }

        require(block.timestamp >= schedule.cliff, "Cliff not reached");
        uint256 transferable = vestedAmountOf(from) - schedule.released;
        require(amount <= transferable, "Insufficient vested balance");
        schedule.released += amount;
        super._update(from, to, amount);
    }

    function setVestingSchedule(
        address beneficiary,
        uint256 totalAmount,
        uint40 start,
        uint40 cliffDuration,
        uint40 vestingDuration
    ) external onlyProjectOwner {
        vestingOf[beneficiary] = VestingSchedule({
            totalAmount: totalAmount,
            released: 0,
            start: start,
            cliff: start + cliffDuration,
            duration: vestingDuration
        });
    }
}
```

**Key Difference from Treasury Vesting**:
- **Treasury vesting** (payout limits): Controls when funds leave the treasury
- **Token vesting**: Controls when individual holders can transfer tokens

**Use Case**: Team allocations, investor lock-ups, contributor rewards where tokens should vest per-person with individual cliffs and durations. Can be combined with treasury vesting for layered protection.

**Tradeoff**: Does not prevent cash outs (controller operations bypass vesting). If you need to prevent recipients from cashing out, combine with a ruleset that has `pauseCashOut: true` during the vesting period, or set a high `cashOutTaxRate`.

#### Edge Cases and Gotchas

1. **Token assigned twice**: A token can only serve one project. `setTokenFor()` reverts if token already assigned.

2. **Credit/token split during cash out**: Burns credits first, then tokens:
   ```solidity
   // If user has 100 credits and 50 tokens, burning 120:
   // - Burns all 100 credits
   // - Burns 20 tokens
   ```

3. **Transfer restrictions**: If your token blocks certain transfers, ensure controller operations (mint/burn) are always allowed.

4. **Pausable tokens**: Pausing transfers will break cash outs if tokens can't be burned.

5. **Fee-on-transfer tokens**: Not directly supported. The minted amount must equal the amount the controller requested.

6. **Approval requirements**: JBTokens calls `burn()` directly. If your token requires approval for burns, this will fail. Use `burnFrom` pattern that allows controller without approval.

#### Integration Checklist

Before using a custom token:

- [ ] Token uses exactly 18 decimals
- [ ] `canBeAddedTo(projectId)` returns true for your project
- [ ] Controller address has mint permission
- [ ] Controller address has burn permission (without approval)
- [ ] Token not assigned to another project
- [ ] Mint/burn don't have unexpected side effects (fees, rebasing)
- [ ] Transfer restrictions exempt controller operations
- [ ] Considered interaction with cash out tax rate
- [ ] Tested credit → token claiming works
- [ ] Verified `totalSupply()` reflects actual redeemable tokens

---

### JBFundAccessLimits

Packed storage for payout limits and surplus allowances.

#### Bit Packing

```solidity
// Bits 0-223: amount (up to ~2^224 wei)
// Bits 224-255: currency (32-bit identifier)
uint256 packed = uint256(amount) | (uint256(currency) << 224);
```

#### Currency Ordering Enforcement

**setFundAccessLimitsFor()** requires strictly increasing currency order:
```solidity
for (uint256 i = 1; i < payoutLimits.length; i++) {
    if (payoutLimits[i].currency <= payoutLimits[i-1].currency) {
        revert JBFundAccessLimits_InvalidPayoutLimitCurrencyOrdering();
    }
}
```

This prevents duplicates and enables O(n) iteration during lookups.

#### Zero Filtering

Zero-amount limits are filtered during storage, not stored:
```solidity
if (limit.amount > 0) {
    _packedPayoutLimitsDataOf[projectId][rulesetId][terminal][token].push(packed);
}
```

---

## Fund Access Limit Lifecycle

Understanding the lifecycle of payout limits vs surplus allowances is critical for project design. **This is a common source of confusion.**

### Payout Limits: Reset Each Cycle

Payout limits reset when a new cycle begins:

```
Cycle 1: Payout limit = 10 ETH
  → Team sends 10 ETH payouts
  → Remaining limit = 0

Cycle 2: Payout limit = 10 ETH (RESET!)
  → Team can send another 10 ETH
  → This continues every cycle
```

**Key Insight**: The payout limit is defined per-ruleset, and when a cycling ruleset starts a new cycle, the limit refreshes. This enables **recurring distributions** without queuing multiple rulesets.

### Surplus Allowance: One-Time Per Ruleset

Surplus allowance does NOT reset each cycle:

```
Cycle 1: Surplus allowance = 20 ETH
  → Team uses 15 ETH from surplus
  → Remaining allowance = 5 ETH

Cycle 2: Surplus allowance = 5 ETH (NOT reset!)
  → Still only 5 ETH available
  → Allowance only resets if NEW RULESET is queued
```

**Key Insight**: Surplus allowance is a one-time budget per ruleset configuration. It's designed for **discretionary treasury access**, not recurring distributions.

### How Remaining Limits Are Tracked

The terminal store tracks used amounts separately from configured limits:

```solidity
// JBTerminalStore
mapping(address terminal =>
    mapping(uint256 projectId =>
        mapping(address token =>
            mapping(uint256 rulesetCycleNumber => uint256)
        )
    )
) public usedPayoutLimitOf;

mapping(address terminal =>
    mapping(uint256 projectId =>
        mapping(address token =>
            mapping(uint256 rulesetId => uint256)
        )
    )
) public usedSurplusAllowanceOf;
```

Notice the key difference:
- **Payout limit**: Keyed by `rulesetCycleNumber` → resets each cycle
- **Surplus allowance**: Keyed by `rulesetId` → persists across cycles

### Surplus Calculation

Surplus (redeemable amount) is calculated as:
```
surplus = balance - remainingPayoutLimit
```

Where `remainingPayoutLimit` is the configured limit minus used amount for the current cycle.

**Implication**: Payout limits **protect funds from cash outs**. If you set a 10 ETH payout limit, that 10 ETH cannot be cashed out by token holders until it's distributed or the cycle ends.

### Design Pattern: Vesting via Native Mechanics

Combine both limit types for sophisticated treasury management:

| Mechanism | Behavior | Use Case |
|-----------|----------|----------|
| Payout Limit | Resets each cycle | Recurring vesting/salaries |
| Surplus Allowance | One-time per ruleset | Emergency fund / discretionary |

**Example: 12-Month Vesting with Treasury Reserve**

```solidity
// Single cycling ruleset (NOT 12 separate rulesets!)
JBRulesetConfig({
    duration: 30 days,  // Monthly cycles
    // ...
    fundAccessLimitGroups: [
        JBFundAccessLimitGroup({
            terminal: address(TERMINAL),
            token: JBConstants.NATIVE_TOKEN,
            payoutLimits: [
                JBCurrencyAmount({
                    amount: 6.67 ether,   // Monthly vesting (80 ETH / 12)
                    currency: nativeCurrency
                })
            ],
            surplusAllowances: [
                JBCurrencyAmount({
                    amount: 20 ether,     // One-time treasury access
                    currency: nativeCurrency
                })
            ]
        })
    ]
});
```

**Result over 12 months:**
- Month 1: Team can withdraw 6.67 ETH (payout) + up to 20 ETH (surplus allowance)
- Month 2-12: Team can withdraw 6.67 ETH/month (payout limit resets each cycle)
- Surplus allowance does NOT reset - once used, it's gone until new ruleset

### Common Mistakes

1. **Queueing 12 rulesets for 12-month vesting**
   - Wrong: Queue separate ruleset for each month
   - Right: One cycling ruleset with monthly payout limit

2. **Expecting surplus allowance to reset**
   - Wrong: Plan to use 10 ETH each month from surplus allowance
   - Right: Use payout limits for recurring distributions

3. **Not understanding surplus protection**
   - Payout limits protect funds from redemption
   - Funds within the payout limit are NOT part of surplus

---

### JBPrices

Hierarchical price feed system with inverse calculation support.

#### Price Resolution Order

**pricePerUnitOf()** follows this order:
```
1. Same currency? Return 10^decimals (1:1 ratio)
2. Direct feed exists? Use feed.currentUnitPrice()
3. Inverse feed exists? Calculate reciprocal
4. Project-specific not found? Try default (projectId=0)
5. Nothing found? Revert with PriceFeedNotFound
```

#### Inverse Calculation

```solidity
// If only priceFeedFor[project][B][A] exists, calculate A→B:
price = mulDiv(10**decimals, 10**decimals, inverseFeed.currentUnitPrice(decimals));
```

#### Feed Immutability

Price feeds are append-only:
- Cannot modify existing feeds
- Cannot remove feeds
- Validates both direct and inverse don't already exist before adding

**Access Control**:
- Default feeds (projectId=0): Owner only
- Project-specific feeds: Controller only

---

## Hook & Terminal Implementations

### JBSwapTerminal Deep Dive

Wraps Uniswap V3 swaps into a Juicebox terminal interface.

#### Payment Flow

```
pay()/addToBalanceOf()
  → _acceptFundsFor() // Transfer or Permit2
  → _handleTokenTransfersAndSwap()
    → _beforeTransferFor() // Wrap ETH if needed
    → _swap() // Execute Uniswap swap
  → Forward to primary terminal for output token
```

#### TWAP Integration

```solidity
function _getQuote(IUniswapV3Pool pool, uint256 amountIn) internal view returns (uint256) {
    uint32 secondsAgo = OracleLibrary.getOldestObservationSecondsAgo(address(pool));

    // Cap at configured window (2 min to 2 days)
    if (secondsAgo > twapWindow) secondsAgo = twapWindow;

    (int24 arithmeticMeanTick,) = OracleLibrary.consult(pool, secondsAgo);
    return OracleLibrary.getQuoteAtTick(arithmeticMeanTick, amountIn, tokenIn, tokenOut);
}
```

#### Pool Configuration

**addDefaultPool()** setup:
1. Validates pool deployed by stored factory
2. Increases observation cardinality to minimum 10
3. Stores accounting context (decimals, etc.)

#### Hierarchical Defaults

Project-specific configs override global defaults:
```solidity
pool = poolOf[projectId][tokenIn][tokenOut];
if (pool == address(0)) {
    pool = poolOf[DEFAULT_PROJECT_ID][tokenIn][tokenOut];
}
```

---

### JB721TiersHook Deep Dive

Tiered NFT system with integrated payment processing and cash out support. Uses JBOwnable for flexible ownership.

#### Architecture

The 721 hook implements three hook interfaces:
- **IJBRulesetDataHook**: `beforePayRecordedWith()`, `beforeCashOutRecordedWith()`
- **IJBPayHook**: `afterPayRecordedWith()`
- **IJBCashOutHook**: `afterCashOutRecordedWith()`

Plus extends **JBOwnable** for project-based or EOA ownership with permission delegation.

#### Tier Storage (JB721TiersHookStore)

```solidity
struct JB721Tier {
    uint104 price;              // Price in terminal token
    uint32 initialSupply;       // Starting supply
    uint32 remainingSupply;     // Current available
    uint16 votingUnits;         // Governance weight
    uint16 reserveFrequency;    // Reserved mint ratio (1 in N)
    uint24 category;            // Grouping identifier
    bool transfersPausable;     // Can transfers be paused
    bool cannotBeRemoved;       // Permanent tier flag
}
```

#### Payment Processing (`_processPayment`)

```
afterPayRecordedWith()
  → _processPayment()
    → Normalize payment to tier pricing currency via JBPrices
    → Add existing payCreditsOf[beneficiary] if payer == beneficiary
    → Decode metadata for tier IDs to mint
    → If no tiers specified: auto-select best fit tiers
    → Call STORE.recordMint() for each tier
      → Validates tier active and has supply
      → Handles reserved mints (1 per reserveFrequency)
    → Mint NFTs via _mint()
    → Handle leftover:
      → If allowOverspending: add to payCreditsOf
      → Else: revert if leftover exists
```

#### Auto-Tier Selection

When payer doesn't specify tiers, the hook selects automatically:
```solidity
function _selectAutoTiers(uint256 amount) internal view returns (uint256[] tiers) {
    // Iterate tiers by price descending
    // Select highest-priced tier that fits remaining amount
    // Repeat until amount exhausted or no tier fits
}
```

**Tradeoff**: Auto-selection may not match user intent; explicit tier selection preferred for UX.

#### Credit System Implementation

```solidity
mapping(address payer => uint256) public payCreditsOf;

// On payment:
if (payer == beneficiary) {
    effectiveAmount = payment.amount + payCreditsOf[payer];
    payCreditsOf[payer] = 0;  // Use all credits
}

// After minting:
if (leftover > 0 && allowOverspending) {
    payCreditsOf[beneficiary] += leftover;
    emit AddPayCredits(beneficiary, leftover, ...);
}
```

**Edge Cases**:
- Credits lost if hook is replaced
- Credits cannot be withdrawn, only spent on NFTs
- Accumulated dust from rounding

#### Cash Out Weight Calculation

Each NFT's value equals its tier price:
```solidity
function cashOutWeightOf(uint256[] tokenIds) public view returns (uint256 weight) {
    for (uint256 i; i < tokenIds.length; i++) {
        JB721Tier tier = STORE.tierOfTokenId(tokenIds[i]);
        weight += tier.price;
    }
}
```

Total outstanding value:
```solidity
function totalCashOutWeight() public view returns (uint256) {
    return STORE.totalCashOutWeight(address(this));
}
```

**Cash Out Proportion**:
```
userShare = (userNFTWeight / totalCashOutWeight) × surplus × (1 - taxRate)
```

#### Reserved Minting

Tiers can reserve NFTs for the project:
```solidity
// If reserveFrequency = 10, every 10th mint goes to reserved beneficiary
if (mintCount % tier.reserveFrequency == 0) {
    _mint(reservedBeneficiary, tokenId);
} else {
    _mint(payer, tokenId);
}
```

Reserved NFTs are minted inline during payment, not accumulated.

#### Ownership via JBOwnable

The hook extends JBOwnable for flexible access control:
```solidity
// Project-based ownership (common pattern):
constructor(..., uint256 projectId, ...) {
    _transferOwnership(projectId);  // Owner = project NFT holder
}

// Permission delegation:
// Owner can grant ADJUST_721_TIERS to operators via JBPermissions
// Operators can then call adjustTiers() without being owner
```

**Permission IDs used**:
- `ADJUST_721_TIERS` (17): Add/remove tiers
- `SET_721_METADATA` (18): Update tier metadata
- `MINT_721` (19): Manual minting
- `SET_721_DISCOUNT_PERCENT` (27): Adjust pricing

#### Tier Adjustment

```solidity
function adjustTiers(JB721TierConfig[] tiersToAdd, uint256[] tierIdsToRemove) external {
    // Requires ADJUST_721_TIERS permission or owner

    // Remove tiers (if not cannotBeRemoved)
    for (uint256 id : tierIdsToRemove) {
        require(!tier.cannotBeRemoved, "TIER_LOCKED");
        STORE.recordRemoveTierOf(id);
    }

    // Add new tiers
    for (JB721TierConfig config : tiersToAdd) {
        STORE.recordAddTier(config);
    }
}
```

#### Metadata Encoding

Payer metadata structure for specifying tiers:
```solidity
bytes4 constant METADATA_ID = bytes4(keccak256("JB721TiersHook"));

// Encoded as: [METADATA_ID][allowOverspending (bool)][tierIds (uint16[])]
bytes memory metadata = abi.encode(
    true,                    // allowOverspending
    [uint16(1), uint16(3)]   // Mint tier 1 and tier 3
);
```

---

## Extending 721-Hook: Dynamic Cash Out Weights

When building prediction games or outcome-based systems, you need to extend the 721-hook to change treasury mechanics. This section covers the key implementation patterns from Defifa.

### Why Extend vs. Use Resolver Only

| Need | Resolver | Extended Hook |
|------|----------|---------------|
| Custom artwork/metadata | ✅ | ✅ |
| Dynamic cash out weights | ❌ | ✅ |
| First-owner tracking | ❌ | ✅ |
| Phase-based restrictions | ❌ | ✅ |
| Governor integration | ❌ | ✅ |

**Rule of thumb**: If you need to change how money flows, extend the hook. If you only need to change how tokens look, use a resolver.

### Dynamic Cash Out Weight Implementation

Standard 721-hook uses fixed weights based on tier price:
```solidity
// Standard: weight = tier.price
function cashOutWeightOf(uint256[] tokenIds) returns (uint256 weight) {
    for (uint256 i; i < tokenIds.length; i++) {
        weight += STORE.tierOfTokenId(tokenIds[i]).price;
    }
}
```

For dynamic weights (e.g., prediction games), override with configurable weights:
```solidity
// Extended: weight = configurable per tier
uint256 constant TOTAL_CASH_OUT_WEIGHT = 1e18; // 100% distributed among tiers

mapping(uint256 tierId => uint256) public tierCashOutWeight;

function cashOutWeightOf(uint256[] tokenIds) returns (uint256 weight) {
    for (uint256 i; i < tokenIds.length; i++) {
        uint256 tierId = STORE.tierIdOfToken(tokenIds[i]);
        weight += tierCashOutWeight[tierId];
    }
}

// Called by governor after outcome is known
function setTierCashOutWeightsTo(DefifaTierCashOutWeight[] calldata weights) external {
    // Verify caller is authorized (governor)
    // Verify total weights sum to TOTAL_CASH_OUT_WEIGHT
    for (uint256 i; i < weights.length; i++) {
        tierCashOutWeight[weights[i].id] = weights[i].cashOutWeight;
    }
}
```

### First-Owner Tracking

For games where rewards should go to original minters (not secondary buyers):

```solidity
// Track original minter
mapping(uint256 tokenId => address) public firstOwnerOf;

// In _processPayment() after minting:
function _processPayment(JBAfterPayRecordedContext calldata context) internal override {
    // ... mint logic ...

    // Record first owner
    for (uint256 i; i < mintedTokenIds.length; i++) {
        firstOwnerOf[mintedTokenIds[i]] = context.beneficiary;
    }
}

// In cash out, rewards go to first owner:
function afterCashOutRecordedWith(JBAfterCashOutRecordedContext calldata context) external {
    // Verify current owner initiated cash out
    // But send rewards to firstOwnerOf[tokenId]
    address rewardRecipient = firstOwnerOf[tokenId];

    // Transfer rewards to original minter
    _transferRewards(rewardRecipient, amount);
}
```

**Trade-off**: First-owner tracking adds storage costs but ensures fair game mechanics where secondary market purchases don't steal rewards from original participants.

### Phase-Based Cash Out Logic

Different phases have different cash out rules:

```solidity
enum GamePhase { COUNTDOWN, MINT, REFUND, SCORING, COMPLETE, NO_CONTEST }

function beforeCashOutRecordedWith(JBBeforeCashOutRecordedContext calldata context)
    external view override
    returns (uint256 cashOutTaxRate, uint256 cashOutCount, uint256 totalSupply, JBCashOutHookSpecification[] memory)
{
    GamePhase phase = currentPhase();

    if (phase == GamePhase.REFUND) {
        // During refund: return mint cost (full refund)
        return _refundCashOut(context);
    }

    if (phase == GamePhase.COMPLETE) {
        // After scoring: return weighted share of pot
        return _scoredCashOut(context);
    }

    // Other phases: no cash out allowed
    revert CashOutNotAllowed();
}
```

### Governor Integration Pattern

The governor contract calls into the delegate to set weights:

```solidity
// In Governor contract:
function ratifyScorecard(DefifaScorecard calldata scorecard) external {
    // Verify quorum reached
    require(attestationCount[scorecard.id] >= quorum(), "Quorum not reached");

    // Set weights on delegate
    IDefifaDelegate(delegate).setTierCashOutWeightsTo(scorecard.weights);

    // Emit event
    emit ScorecardRatified(scorecard.id);
}

// In Delegate contract:
function setTierCashOutWeightsTo(DefifaTierCashOutWeight[] calldata weights) external {
    // Only governor can set weights
    require(msg.sender == governor, "Only governor");

    // Only during SCORING phase
    require(currentPhase() == GamePhase.SCORING, "Wrong phase");

    // Verify weights sum to 100%
    uint256 total;
    for (uint256 i; i < weights.length; i++) {
        tierCashOutWeight[weights[i].id] = weights[i].cashOutWeight;
        total += weights[i].cashOutWeight;
    }
    require(total == TOTAL_CASH_OUT_WEIGHT, "Invalid total");

    // Transition to COMPLETE phase
    _setPhase(GamePhase.COMPLETE);
}
```

### Voting Power Calculation

NFT holders vote with power proportional to their holdings:

```solidity
// Voting power = (tokens owned in tier / total minted in tier) * MAX_POWER_PER_TIER
function getAttestationPowerOf(address account, uint256[] calldata tierIds)
    public view returns (uint256 power)
{
    for (uint256 i; i < tierIds.length; i++) {
        uint256 tierId = tierIds[i];
        uint256 owned = balanceOfTier(account, tierId);
        uint256 totalMinted = STORE.tier(tierId).initialSupply - STORE.tier(tierId).remainingSupply;

        if (totalMinted > 0) {
            power += (owned * MAX_ATTESTATION_POWER_TIER) / totalMinted;
        }
    }
}
```

### Reference Implementation

See [defifa-collection-deployer-v5](https://github.com/BallKidz/defifa-collection-deployer-v5) for complete implementation including:
- `DefifaDelegate.sol` - Extended 721-hook with all patterns above
- `DefifaGovernor.sol` - On-chain voting with tier-weighted power
- `DefifaDeployer.sol` - Factory for deploying games

---

## Contract-as-Owner Pattern

### REVDeployer Architecture

REVDeployer owns Juicebox projects (revnets), enabling autonomous governance.

#### Deployment Flow

```
deployFor()
  → Calculate next projectId via PROJECTS.count() + 1
  → CONTROLLER.launchProjectFor()
    → Creates project, transfers NFT to REVDeployer
  → _deployRevnetFor()
    → Deploy ERC-20 token
    → Configure buyback hook with pools
    → Set up split operator permissions
    → Deploy suckers for cross-chain
```

#### Permission Delegation Model

REVDeployer grants permissions to designated operators:
```solidity
function _setSplitOperatorOf(uint256 revnetId, address operator) internal {
    uint256[] memory permissions = _splitOperatorPermissionIndexesOf(revnetId);

    _setPermissionsFor(
        operator,
        revnetId,
        permissions
    );
}
```

**Default Split Operator Permissions** (6 total):
1. SET_SPLIT_GROUPS
2. SET_BUYBACK_POOL
3. SET_BUYBACK_TWAP
4. SET_PROJECT_URI
5. DEPLOY_SUCKERS
6. SET_CONTROLLER (for suckers)

Plus any custom permissions in `_extraOperatorPermissions[revnetId]`.

#### Stage Mechanics

Stages define temporal revenue phases:
```solidity
struct REVStageConfig {
    uint40 startsAtOrAfter;      // Stage start time
    uint16 splitPercent;          // Operator split %
    uint16 initialIssuance;       // Starting weight
    uint40 issuanceCutFrequency; // How often weight cuts
    uint16 issuanceCutPercent;    // Weight cut amount
    uint16 cashOutTaxRate;        // Cash out penalty
}
```

**Validation Rules**:
- Stages must have increasing start times
- Split percent requires non-empty splits
- Cash out tax rate must allow some cash outs (< 100%)

#### Auto-Issuance

Pre-mint tokens to beneficiaries after stage starts:
```solidity
function autoIssueFor(uint256 revnetId, uint256 stageId, address beneficiary) external {
    uint256 amount = amountToAutoIssue[revnetId][stageId][beneficiary];
    amountToAutoIssue[revnetId][stageId][beneficiary] = 0;

    CONTROLLER.mintTokensOf(revnetId, amount, beneficiary, "", true);
}
```

---

### REVLoans: Token-Backed Lending

#### Collateralization Model

Borrowers provide revnet tokens as collateral:
```
borrowable = cashOutValue(collateral) - existingDebt
```

Where `cashOutValue` considers surplus, tax rate, and total supply.

#### Three-Tier Fee Structure

```solidity
uint256 constant MIN_PREPAID_FEE_PERCENT = 25;   // 2.5% minimum
uint256 constant MAX_PREPAID_FEE_PERCENT = 500;  // 50% maximum
uint256 constant REV_PREPAID_FEE_PERCENT = 10;   // 1% to REV
```

Higher prepaid fees = longer interest-free periods:
```solidity
prepaidDuration = (prepaidFeePercent / MAX_PREPAID_FEE_PERCENT) × LOAN_LIQUIDATION_DURATION
```

#### Interest After Prepaid Period

Linear interpolation from 0% to 100% over remaining loan duration:
```solidity
timeSincePrepaid = block.timestamp - (loan.createdAt + prepaidDuration);
remainingDuration = LOAN_LIQUIDATION_DURATION - prepaidDuration;

feePercent = (timeSincePrepaid × 100%) / remainingDuration;
```

#### Liquidation

After 10 years (3,650 days):
- Anyone can call `liquidateExpiredLoansFrom()`
- ERC-721 loan token burned
- Collateral remains burned (not returned)
- Borrowed amount tracking decremented

---

## JBOwnable: Flexible Ownership

Shared utility for Juicebox-aware ownership. Used by JB721TiersHook, custom hooks, and any contract needing project-based access control.

#### Dual Ownership Modes

**Project-Based**:
```solidity
function owner() public view returns (address) {
    if (jbOwner.projectId != 0) {
        return PROJECTS.ownerOf(jbOwner.projectId);
    }
    return jbOwner.owner;
}
```

**EOA-Based**: Direct address stored in `jbOwner.owner`.

#### Permission Integration

Project-based ownership enables delegation:
```solidity
// Owner can grant permissions via JBPermissions
PERMISSIONS.setPermissionsFor(
    operator,
    jbOwner.projectId,
    [jbOwner.permissionId]
);

// Operator can now call onlyOwner functions
```

---

## Croptop Publisher

### CTPublisher: Permissioned NFT Publishing

#### Posting Flow

```
mintFrom(posts[])
  → For each post:
    → Validate against allowance (min/max price, supply)
    → Check caller in allowlist
    → Create or reuse tier via hook.adjustTiers()
    → Accumulate total price
  → Pay primary project (value - fee)
  → Pay fee project (5% via FEE_DIVISOR = 20)
```

#### Tier Deduplication

IPFS URIs map to tier IDs:
```solidity
if (tierIdOfEncodedIPFSUri[encodedUri] != 0) {
    // Mint from existing tier
} else {
    // Create new tier, store mapping
    tierIdOfEncodedIPFSUri[encodedUri] = newTierId;
}
```

#### Allowance Configuration

Packed configuration per project:
```
Bits 0-103:   minPrice
Bits 104-135: minTotalSupply
Bits 136-167: maxTotalSupply
+ Address[] allowlist
```

---

## Cross-Chain: Suckers

### JBSucker Architecture

Bidirectional cross-chain bridge using merkle trees.

#### Dual Merkle Tree System

**Outbox** (local → remote):
- Stores claims from `prepare()` calls
- Root sent via `toRemote()`
- Cleared after successful bridge

**Inbox** (remote → local):
- Receives roots via `fromRemote()`
- Claims validated against stored root
- BitMap prevents replay

#### Prepare & Bridge Flow

**Phase 1: prepare()**
```solidity
function prepare(uint256 projectTokenCount, address beneficiary, ...) external {
    // 1. Transfer tokens to sucker
    TOKENS.transferCreditsFrom(msg.sender, address(this), projectId, projectTokenCount);

    // 2. Cash out for backing assets
    terminal.cashOutTokensOf(projectId, projectTokenCount, ...);

    // 3. Insert into outbox tree
    _insertIntoTree(
        keccak256(abi.encode(projectTokenCount, terminalTokenAmount, beneficiary)),
        OUTBOX
    );
}
```

**Phase 2: toRemote()**
```solidity
function toRemote(JBRemoteToken[] remoteTokens) external {
    for each token:
        // Validate mapping and minimum amount
        // Send root + balance to remote peer
        _sendRootOverAMB(peer, root, balance, minGas);

        // Clear outbox
        outboxOf[token].balance = 0;
        outboxOf[token].nonce++;
}
```

#### Claiming on Destination

```solidity
function claim(JBClaim[] claims) external {
    for each claim:
        // 1. Validate merkle proof against inbox root
        _validate(leaf, proof, INBOX);

        // 2. Mark leaf as executed (prevent replay)
        _executedOf[token][leafIndex] = true;

        // 3. Mint project tokens
        CONTROLLER.mintTokensOf(projectId, tokenCount, beneficiary, ...);

        // 4. Optionally add backing to balance
        if (addToBalanceMode == ON_CLAIM) {
            terminal.addToBalanceOf(projectId, terminalAmount, ...);
        }
}
```

#### Emergency Exit

When bridge fails, users can reclaim from outbox:
```solidity
function emergencyExit(JBClaim[] claims, address token) external {
    // Must be enabled for this token
    require(emergencyHatchEnabledFor[token]);

    // Validate against OUTBOX tree (not inbox)
    _validateForEmergencyExit(leaf, proof);

    // Return terminal tokens directly
    terminal.pay(projectId, terminalAmount, beneficiary, ...);
}
```

**Critical**: Once emergency hatch is enabled, it cannot be disabled.

#### Deprecation Flow

Three-stage sunset:
1. **DEPRECATION_PENDING**: Warning state
2. **SENDING_DISABLED**: Accept incoming, prevent new sends
3. **DEPRECATED**: Reject all operations

Minimum delay enforced between stages for message propagation.

#### Token Mapping Constraints

```solidity
function mapToken(JBTokenMapping mapping) external {
    // Cannot remap if outbox has entries
    if (outboxOf[token].tree.count > 0) revert;

    // Native tokens can only map to native or zero
    if (token == JBConstants.NATIVE_TOKEN) {
        require(remoteToken == NATIVE_TOKEN || remoteToken == address(0));
    }
}
```

---

## Extended Integration Patterns

### When to Use Contract-as-Owner

**Use REVDeployer/Contract Owner When**:
- Project should operate autonomously without EOA control
- Structured access needed (split operators, loan contracts)
- Cross-chain deployment requires coordinated setup
- Token economics should be immutable after launch

**Use EOA Owner When**:
- Rapid iteration expected
- Full control required for governance
- Simple single-owner model sufficient

### Cross-Chain Deployment Checklist

1. Deploy suckers on each chain via REVDeployer
2. Map tokens with appropriate minimums and gas limits
3. Set up terminals on each chain
4. Verify peer addresses are correct
5. Test with small amounts before production

### Loan Integration Considerations

1. Collateral value depends on current surplus and supply
2. Higher prepaid fees reduce ongoing interest burden
3. Liquidation deadline is absolute (10 years)
4. Collateral is burned, not locked (can't be recovered)

### Croptop Integration

1. Configure allowances before enabling publishing
2. Set appropriate min/max prices for tier creation
3. Monitor tier creation for duplicate IPFS URIs
4. Fee extraction is automatic (5% to fee project)

### jb-v5-v51-contracts/SKILL.md

---
name: jb-v5-v51-contracts
description: |
  Juicebox V5 vs V5.1 contract version separation rules. Use when: (1) determining which
  contracts to use for a project, (2) versioned contracts show unexpected behavior,
  (3) transactions fail with "invalid terminal" or similar errors, (4) deploying new
  projects vs interacting with existing projects. CRITICAL: Versioned contracts must never mix.
---

# Juicebox V5 vs V5.1 Contract Separation

## Problem

Juicebox has two contract versions: V5 (original) and V5.1 (upgraded). When contracts
have both versions, mixing them causes transactions to fail. A project using
JBController5_1 MUST use JBMultiTerminal5_1, not the V5 terminal.

## Context / Trigger Conditions

- Deploying new projects or terminals
- Transactions failing with "invalid terminal" or permission errors
- Querying rulesets returns unexpected data
- Paying a project fails despite correct addresses
- Determining which contracts to use for a given project

## Solution

### The Rule

**When a contract has both V5 and V5.1 versions, you MUST use matching versions.**

Contracts that only have ONE version (no 5_1 variant) work with both V5 and V5.1 projects.

### Detecting Project Version (CRITICAL)

**IMPORTANT: Some non-revnet projects also use V5.0 contracts.** You cannot assume that
a project is on V5.1 just because it's not a revnet. The ONLY authoritative way to
determine which contracts a project uses is to query `JBDirectory.controllerOf()`.

**Always check JBDirectory.controllerOf() to get the actual controller address, then
compare against known V5 and V5.1 controller addresses.**

```typescript
const JB_DIRECTORY = '0x0061e516886a0540f63157f112c0588ee0651dcf'
const JB_CONTROLLER_V5 = '0x27da30646502e2f642be5281322ae8c394f7668a'
const JB_CONTROLLER_V5_1 = '0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1'

// Query JBDirectory for the project's controller
const controller = await publicClient.readContract({
  address: JB_DIRECTORY,
  abi: JB_DIRECTORY_ABI,
  functionName: 'controllerOf',
  args: [BigInt(projectId)],
})

// Determine version by comparing controller address
const isV5 = controller.toLowerCase() === JB_CONTROLLER_V5.toLowerCase()
const isV5_1 = controller.toLowerCase() === JB_CONTROLLER_V5_1.toLowerCase()

if (isV5) {
  // Use V5.0 contracts (JBMultiTerminal, JBRulesets, etc.)
} else if (isV5_1) {
  // Use V5.1 contracts (JBMultiTerminal5_1, JBRulesets5_1, etc.)
} else {
  // Unknown controller - handle edge case
}
```

**Why not check owner?** While revnets are owned by REVDeployer and always use V5.0,
some regular projects deployed before V5.1 also use V5.0. Checking the owner only
tells you if it's a revnet, not which contract version the project actually uses.

### Contract Address Reference

**Shared Contracts (work with BOTH V5 and V5.1)**

| Contract | Address |
|----------|---------|
| JBProjects | 0x885f707efa18d2cb12f05a3a8eba6b4b26c8c1d4 |
| JBTokens | 0x4d0edd347fb1fa21589c1e109b3474924be87636 |
| JBDirectory | 0x0061e516886a0540f63157f112c0588ee0651dcf |
| JBSplits | 0x7160a322fea44945a6ef9adfd65c322258df3c5e |
| JBFundAccessLimits | 0x3a46b21720c8b70184b0434a2293b2fdcc497ce7 |
| JBPermissions | 0xba948dab74e875b19cf0e2ca7a4546c0c2defc40 |
| JBPrices | 0x6e92e3b5ce1e7a4344c6d27c0c54efd00df92fb6 |
| JBFeelessAddresses | 0xf76f7124f73abc7c30b2f76121afd4c52be19442 |

**V5.1 Contracts (for NEW projects)**

| Contract | Address |
|----------|---------|
| JBController5_1 | 0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1 |
| JBMultiTerminal5_1 | 0x52869db3d61dde1e391967f2ce5039ad0ecd371c |
| JBRulesets5_1 | 0xd4257005ca8d27bbe11f356453b0e4692414b056 |
| JBTerminalStore5_1 | 0x82239c5a21f0e09573942caa41c580fa36e27071 |
| JBOmnichainDeployer5_1 | 0x587bf86677ec0d1b766d9ba0d7ac2a51c6c2fc71 |

**V5 Contracts (for REVNETS)**

| Contract | Address |
|----------|---------|
| JBController | 0x27da30646502e2f642be5281322ae8c394f7668a |
| JBMultiTerminal | 0x2db6d704058e552defe415753465df8df0361846 |
| JBRulesets | 0x6292281d69c3593fcf6ea074e5797341476ab428 |
| REVDeployer | 0x2ca27bde7e7d33e353b44c27acfcf6c78dde251d |

### Code Pattern

```typescript
// Known controller addresses (same on all chains via CREATE2)
const CONTROLLERS = {
  V5: '0x27da30646502e2f642be5281322ae8c394f7668a',
  V5_1: '0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1',
}

// Versioned contracts by version
const VERSIONED_CONTRACTS = {
  V5: {
    controller: '0x27da30646502e2f642be5281322ae8c394f7668a',  // JBController
    terminal: '0x2db6d704058e552defe415753465df8df0361846',    // JBMultiTerminal
    rulesets: '0x6292281d69c3593fcf6ea074e5797341476ab428',    // JBRulesets
  },
  V5_1: {
    controller: '0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1',  // JBController5_1
    terminal: '0x52869db3d61dde1e391967f2ce5039ad0ecd371c',    // JBMultiTerminal5_1
    rulesets: '0xd4257005ca8d27bbe11f356453b0e4692414b056',    // JBRulesets5_1
  },
}

// Shared contracts work with any project
const SHARED = {
  directory: '0x0061e516886a0540f63157f112c0588ee0651dcf',
  splits: '0x7160a322fea44945a6ef9adfd65c322258df3c5e',
  fundAccessLimits: '0x3a46b21720c8b70184b0434a2293b2fdcc497ce7',
  projects: '0x885f707efa18d2cb12f05a3a8eba6b4b26c8c1d4',
  tokens: '0x4d0edd347fb1fa21589c1e109b3474924be87636',
}

// Helper to get correct contracts for a project
// ALWAYS queries JBDirectory.controllerOf() - the ONLY authoritative source
async function getContractsForProject(projectId: number): Promise<{
  controller: `0x${string}`,
  terminal: `0x${string}`,
  rulesets: `0x${string}`,
  version: 'V5' | 'V5_1',
}> {
  // Step 1: Query JBDirectory for the project's actual controller
  const controller = await publicClient.readContract({
    address: SHARED.directory,
    abi: JB_DIRECTORY_ABI,
    functionName: 'controllerOf',
    args: [BigInt(projectId)],
  })

  // Step 2: Determine version by comparing controller address
  const controllerLower = controller.toLowerCase()

  if (controllerLower === CONTROLLERS.V5.toLowerCase()) {
    return { ...VERSIONED_CONTRACTS.V5, version: 'V5' }
  }

  if (controllerLower === CONTROLLERS.V5_1.toLowerCase()) {
    return { ...VERSIONED_CONTRACTS.V5_1, version: 'V5_1' }
  }

  // Unknown controller - this shouldn't happen for valid Juicebox projects
  throw new Error(`Unknown controller ${controller} for project ${projectId}`)
}
```

### Cast Command to Check Version

```bash
# Get controller for a project - this is the authoritative source
cast call 0x0061e516886a0540f63157f112c0588ee0651dcf \
  "controllerOf(uint256)(address)" $PROJECT_ID --rpc-url $RPC_URL

# Compare result:
# 0x27da30646502e2f642be5281322ae8c394f7668a = V5.0
# 0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1 = V5.1
```

## Verification

- Payment transactions succeed without "invalid terminal" errors
- Ruleset queries return expected data
- Project creation uses correct contract set

## Example

Paying NANA (Project #1, a Revnet):
```bash
cast call 0x0061e516886a0540f63157f112c0588ee0651dcf "controllerOf(uint256)(address)" 1
# Returns: 0x27da30646502e2f642be5281322ae8c394f7668a (V5 controller)
# → Use V5 contracts: JBMultiTerminal 0x2db6d704058e552defe415753465df8df0361846
```

Paying a project deployed with V5.1:
```bash
cast call 0x0061e516886a0540f63157f112c0588ee0651dcf "controllerOf(uint256)(address)" 123
# Returns: 0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1 (V5.1 controller)
# → Use V5.1 contracts: JBMultiTerminal5_1 0x52869db3d61dde1e391967f2ce5039ad0ecd371c
```

## Notes

- **CRITICAL**: Always check `JBDirectory.controllerOf()` to determine version - never assume based on ownership
- Some non-revnet projects use V5.0 contracts (deployed before V5.1 existed)
- All addresses are deterministic across all chains (Ethereum, Optimism, Base, Arbitrum)
- JBOmnichainDeployer5_1 deploys to all chains at once using V5.1 contracts
- Source of truth: [nana-core-v5/deployments](https://github.com/Bananapus/nana-core-v5/tree/main/deployments) and [docs.juicebox.money/dev/v5/addresses](https://docs.juicebox.money/dev/v5/addresses)

## References

- JBDirectory (for controllerOf lookup): 0x0061e516886a0540f63157f112c0588ee0651dcf
- JBController V5: 0x27da30646502e2f642be5281322ae8c394f7668a
- JBController V5.1: 0xf3cc99b11bd73a2e3b8815fb85fe0381b29987e1
- Official docs: https://docs.juicebox.money/dev/v5/addresses

### jbx-fee-flows/SKILL.md

---
name: jbx-fee-flows
description: |
  JBX ecosystem fee flows and revenue streams for investor understanding.
  Use when: (1) explaining how JBX captures ecosystem value, (2) describing protocol
  fee flows, (3) showing revenue streams to JBX holders, (4) explaining NANA and REV
  relationships, (5) explaining layered fees on revnet cash outs and loans. Covers
  V5 protocol fees, revnet external protocol fees, the NANA-REV feedback loop, and
  JBX ownership stakes across ecosystem tokens.
---

# JBX Fee Flows: How Fees Generate Value for JBX Holders

## Problem

JBX investors need to understand how fees throughout the Juicebox ecosystem flow back
to JBX token holders through the layered ownership structure of NANA and REV.

## Context / Trigger Conditions

- User asks "how does JBX make money?"
- Explaining JBX as a fund-of-funds
- Describing ecosystem fee flows
- Questions about NANA or REV relationship to JBX
- Investor due diligence on JBX value capture
- Explaining layered fees on revnet operations

## Solution

### The Protocol Stack

Understanding the fee structure requires knowing how the layers relate:

```
┌─────────────────────────────────────────────────────────────────┐
│                     PROTOCOL STACK                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   LAYER 3: Individual Revnets                                   │
│   ─────────────────────────────                                 │
│   Any project using the Revnet framework                        │
│   (including NANA and REV themselves!)                          │
│                    │                                             │
│                    │ built on                                    │
│                    ▼                                             │
│   LAYER 2: Revnet Framework                                     │
│   ─────────────────────────                                     │
│   Adds loans, bonding curves, external protocol fees            │
│   REV collects fees from all revnet cash outs & loans           │
│   (REV is itself a Revnet!)                                     │
│                    │                                             │
│                    │ built on                                    │
│                    ▼                                             │
│   LAYER 1: Juicebox V5 Protocol                                 │
│   ─────────────────────────────                                 │
│   Base protocol for all projects                                │
│   NANA (Project #1) collects 2.5% on all outbound funds         │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

KEY INSIGHT: Both NANA and REV are themselves Revnets!
This creates a powerful compounding feedback loop.
```

### Layered Fees on Revnet Operations

When a revnet performs a cash out or loan, **BOTH** fee layers apply:

```
┌─────────────────────────────────────────────────────────────────┐
│           LAYERED FEES ON REVNET CASH OUT                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   User cashes out $1000 from a Revnet                           │
│                    │                                             │
│                    ▼                                             │
│   ┌────────────────────────────────────────┐                    │
│   │  LAYER 2 FEE: REV External Protocol    │                    │
│   │  2.5% = $25 ──▶ Goes to REV            │                    │
│   └────────────────────────────────────────┘                    │
│                    │                                             │
│                    │ $975 remaining                              │
│                    ▼                                             │
│   ┌────────────────────────────────────────┐                    │
│   │  LAYER 1 FEE: V5 Protocol Fee (2.5%)   │                    │
│   │  ~$24 ──▶ Goes to NANA                 │                    │
│   └────────────────────────────────────────┘                    │
│                    │                                             │
│                    ▼                                             │
│   User receives ~$951 (5% total)                                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│           LAYERED FEES ON REVNET LOAN                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   User takes $1000 loan from a Revnet                           │
│                    │                                             │
│                    ▼                                             │
│   ┌────────────────────────────────────────┐                    │
│   │  INTERNAL FEE: 2.5% = $25              │                    │
│   │  (Stays in revnet treasury)            │                    │
│   └────────────────────────────────────────┘                    │
│                    │                                             │
│                    ▼                                             │
│   ┌────────────────────────────────────────┐                    │
│   │  LAYER 2 FEE: REV External Protocol    │                    │
│   │  1% = $10 ──▶ Goes to REV              │                    │
│   └────────────────────────────────────────┘                    │
│                    │                                             │
│                    │ $965 remaining                              │
│                    ▼                                             │
│   ┌────────────────────────────────────────┐                    │
│   │  LAYER 1 FEE: V5 Protocol Fee (2.5%)   │                    │
│   │  ~$24 ──▶ Goes to NANA                 │                    │
│   └────────────────────────────────────────┘                    │
│                    │                                             │
│                    ▼                                             │
│   User receives ~$941 (3.5% external + 2.5% internal)           │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### The NANA-REV Feedback Loop

Both NANA and REV are themselves Revnets, creating a powerful compounding feedback loop:

```
┌─────────────────────────────────────────────────────────────────┐
│                    THE FEEDBACK LOOP                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌─────────────┐                      ┌─────────────┐          │
│   │             │   V5 fees (2.5%)     │             │          │
│   │  ALL V5     │ ─────────────────▶   │    NANA     │          │
│   │  PROJECTS   │                      │  (Revnet)   │          │
│   │             │                      │      │      │          │
│   └─────────────┘                      └──────┼──────┘          │
│                                               │      ▲          │
│                                               │      │          │
│                                               │      │ 2.5%     │
│                                               │      │ V5 fee   │
│                                               ▼      │          │
│   ┌─────────────┐                      ┌──────┴──────┐          │
│   │             │   2.5% cash outs     │             │          │
│   │  ALL        │   1% loans           │    REV      │          │
│   │  REVNETS    │ ─────────────────▶   │  (Revnet)   │          │
│   │ (inc NANA   │   (+ 2.5% NANA fee)  │             │          │
│   │  and REV!)  │                      └─────────────┘          │
│   └─────────────┘                                               │
│                                                                  │
│   REV is also a Revnet! When REV does cash outs or loans,       │
│   it pays 2.5% V5 fee back to NANA, completing the loop.        │
│                                                                  │
│   ┌─────────────────────────────────────────────────────────┐   │
│   │                                                         │   │
│   │   NANA ──── 62% issuance ────▶ JBX                     │   │
│   │                                  ▲                      │   │
│   │   REV ───── >30% ownership ──────┘                     │   │
│   │                                                         │   │
│   └─────────────────────────────────────────────────────────┘   │
│                                                                  │
│   JBX captures value from BOTH layers!                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Complete Fee Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     JBX ECOSYSTEM FEE FLOWS                                  │
└─────────────────────────────────────────────────────────────────────────────┘

                    ┌─────────────────────────────────────┐
                    │          JUICEBOX V5                │
                    │        All Projects                 │
                    │   (Payouts, Surplus Allowance,      │
                    │         Cash Outs)                  │
                    └─────────────────┬───────────────────┘
                                      │
                                      │ 2.5% Protocol Fee
                                      │ (on ALL outbound funds)
                                      ▼
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                              NANA                                        │
    │                     (Project ID 1 - A REVNET)                           │
    │                                                                          │
    │   Receives: 2.5% of all V5 outbound funds                               │
    │                                                                          │
    │   Issuance split:  ┌───────────┬───────────────┐                        │
    │                    │    62%    │      38%      │                        │
    │                    │   ──▶     │     ──▶       │                        │
    │                    │   JBX     │   Fee Payer   │                        │
    │                    └───────────┴───────────────┘                        │
    │                                                                          │
    │   As a Revnet, NANA also pays REV fees on its own cash outs & loans!   │
    └─────────────────────────────────┬───────────────────────────────────────┘
                                      │
                                      │ REV fees when NANA
                                      │ does cash outs/loans
                                      ▼
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                               REV                                        │
    │                      (Revnet Protocol Layer)                            │
    │                                                                          │
    │   Receives: External protocol fees from ALL revnets (including NANA)   │
    │   • 2.5% on cash outs (+ 2.5% NANA = 5% total to user)                 │
    │   • 1% on loans (+ 2.5% NANA = 3.5% total external to user)            │
    │                                                                          │
    │   NEW ISSUANCE    ┌───────────┬───────────────┐                         │
    │   (when fees      │    32%    │      68%      │                         │
    │    are paid):     │   ──▶     │     ──▶       │                         │
    │                   │ team.rev  │   Fee Payer   │                         │
    │                   │   .eth    │               │                         │
    │                   └───────────┴───────────────┘                         │
    │                                                                          │
    │   EXISTING OWNERSHIP: JBX CURRENTLY owns >30% of all REV tokens        │
    └─────────────────────────────────────────────────────────────────────────┘
```

### Revenue Stream #1: Juicebox V5 Protocol Fees

**Source:** All Juicebox V5 projects
**Fee Rate:** 2.5% on outbound funds
**Recipient:** NANA revnet (project ID 1)
**JBX Capture:** 62% of NANA token issuance

**When fees apply:**
- Payouts to non-project addresses
- Surplus allowance usage
- Cash outs (when cash out tax rate < 100%)

**Fee-exempt:**
- Project-to-project payments
- Feeless terminal addresses
- Internal transfers

**Fee calculation:**
```
feeAmount = amount × 25 / (1000 + 25)
         ≈ 2.44% of gross amount
```

### Revenue Stream #2: Revnet External Protocol Fees

**Source:** All Revnets (projects using revnet framework)
**Recipient:** REV revnet
**JBX Capture:** >30% ownership of all REV

**Fee breakdown:**

| Action | Internal Fee | REV Fee | NANA Fee (V5) | Total |
|--------|-------------|---------|---------------|-------|
| Cash out | N/A | **2.5%** | **2.5%** | 5% |
| Loan origination | 2.5% (to treasury) | **1%** | **2.5%** | 6% |
| Loan repayment | Interest (to treasury) | N/A | N/A | varies |

**How the layered fees work:**
- REV fee: 2.5% on cash outs, 1% on loans → goes to REV
- NANA fee: 2.5% V5 protocol fee on all outbound funds → goes to NANA
- These fees stack: user pays REV fee + NANA fee

**JBX and REV ownership:**
- JBX **currently** owns **>30% of existing REV supply** (from early participation)
- New REV issuance (when fees are paid): 32% → team.rev.eth, 68% → fee payer

### Revenue Stream #3: JBX Investment Holdings

JBX treasury holds tokens from ecosystem investments:
- **NANA:** 62% of issuance from V5 protocol fees
- **REV:** >30% of total supply
- **Other tokens:** Strategic ecosystem investments

This creates a "fund of funds" structure where JBX captures value from multiple layers.

---

## Revnet Fee Details (from Revnet Planner)

### Loan System Fees

1. **2.5% Upfront Internal Fee**
   - Goes to revnet treasury as revenue
   - Creates new tokens at current issuance price
   - Distributed according to stage splits

2. **1% External Protocol Fee on Loan Origination (to REV)**
   - Goes to REV (external entity)
   - Does NOT create tokens in the revnet
   - Leaves the revnet system entirely

3. **2.5% V5 Protocol Fee on Loan Disbursement (to NANA)**
   - Applied to outbound loan funds
   - Goes to NANA, 62% of issuance to JBX

4. **5% Annual Compounding Interest**
   - Begins after 6-month grace period
   - Applied to repayments
   - Goes to treasury as revenue (creates tokens)

### Cash Out System Fees

1. **2.5% External Protocol Fee on Cash Outs (to REV)**
   - Applied to the cash out amount
   - Goes to REV (external entity)
   - Does NOT create tokens in the revnet

2. **2.5% V5 Protocol Fee on Cash Out Disbursement (to NANA)**
   - Applied to outbound cash out funds
   - Goes to NANA, 62% of issuance to JBX

**Key distinction:**
- Internal fees = Revenue to revnet treasury = Token creation
- External protocol fees = Leave the system = No token creation

**Total fees paid by users:**
- Cash outs: 2.5% REV + 2.5% NANA = **5% total**
- Loans: 2.5% internal + 1% REV + 2.5% NANA = **6% total** (3.5% external)

---

## Value Flow Summary

```
┌────────────────────────────────────────────────────────────────┐
│                                                                │
│   ANY V5 PROJECT  ───2.5%──▶  NANA  ───62%──▶  JBX            │
│         │                       │               ▲              │
│         │                       │               │              │
│         ▼                       ▼               │              │
│   (if Revnet)     ───fees──▶  REV   ──>30%────┘              │
│                                 │                              │
│                                 │ 2.5% V5 fee                  │
│                                 │ (REV is a Revnet!)           │
│                                 └────────▶ NANA                │
│                                                                │
│   The loop: V5 → NANA → REV → NANA → ... → JBX               │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

JBX captures ecosystem value through:
1. Direct ownership of NANA (62% of issuance)
2. Significant ownership of REV (>30%)
3. The feedback loop where REV activity pays back to NANA
4. Additional ecosystem token holdings

---

## Verification

- Check NANA ownership: JBX split allocation in NANA ruleset
- Check REV ownership: JBX token balance in REV project
- Fee rates: Defined in protocol contracts (JBFees, REVLoans)

## Example

Explaining the layered fees to an investor:

> "The Juicebox ecosystem has a layered fee structure that benefits JBX holders.
> At the base layer, Juicebox V5 charges 2.5% on all outbound funds - this goes
> to NANA, and JBX receives 62% of all NANA tokens minted from those fees.
>
> On top of that, the Revnet framework adds its own external protocol fees on
> cash outs and loans - these go to REV, and JBX owns over 30% of REV.
>
> Here's the key insight: NANA itself is a Revnet! So when someone cashes out
> of NANA or takes a loan against NANA tokens, both fee layers apply - REV
> gets its fee, and that payment also generates NANA issuance. This creates a
> feedback loop where ecosystem activity compounds value back to JBX at multiple
> levels."

Explaining revnet cash out fees:

> "When you cash out from any revnet, there are two fees that apply in sequence:
> first the REV external protocol fee on your cash out amount, then the V5
> protocol fee (2.5%) on what's being sent out. Both of these ultimately benefit
> JBX holders through their ownership stakes in NANA and REV."

## Notes

- Fee percentages may be subject to governance changes
- JBX ownership percentages are based on current split configurations
- External protocol fees are configurable per revnet deployment
- The 2.5% V5 protocol fee is a protocol constant (FEE = 25 out of 1000)
- Both NANA and REV are Revnets - this creates a compounding feedback loop:
  - NANA pays REV fees when NANA holders cash out or take loans
  - REV pays NANA fees (V5 protocol fee) when REV holders cash out or take loans
  - This circular flow compounds value capture for JBX at multiple levels
- The layered structure means revnet users pay BOTH V5 fees (to NANA) AND revnet fees (to REV)

### revnet-economics/SKILL.md

---
name: revnet-economics
description: |
  Academic findings and economic thresholds for revnets from CryptoEconLab research.
  Use when: (1) explaining cash-out vs loan decision thresholds, (2) discussing loan
  solvency guarantees, (3) recommending revnet archetypes, (4) explaining price corridor
  dynamics, (5) citing academic sources for revnet mechanics. Includes bonding curve
  proofs, rational actor analysis, and the three revnet archetypes.
---

# Revnet Economics: Academic Findings

## Problem

Explaining revnet mechanics to sophisticated users requires citing academic sources and
understanding the mathematical foundations: why loans are always solvent, when rational
actors should choose loans vs cash-outs, and which revnet configurations suit different
use cases.

## Context / Trigger Conditions

- User asks "why are revnet loans safe?"
- Explaining when to take a loan vs cash out
- Recommending revnet configurations for specific use cases
- Discussing price floor/ceiling dynamics
- Citing academic research on revnet economics

## Solution

### Source Papers

All findings from CryptoEconLab (cryptoeconlab.com):

1. **"Cryptoeconomics of Revnets"** (34 pages) - Main whitepaper
2. **"Revnet Value Flows as a Continuous-Time Dynamical System"** (6 pages) - ODE formalization
3. **"Revnet Parameters Analysis"** (15 pages) - Archetype recommendations

---

### Bonding Curve Formula

The redemption (cash-out) curve is NOT linear. It's a convex bonding curve:

```
C_k(q; S, B) = (q/S) × B × [(1 - r_k) + r_k × (q/S)]
```

Where:
- `q` = tokens being cashed out
- `S` = total supply
- `B` = treasury backing (surplus)
- `r_k` = cash-out tax rate (0 to 1)

**Key insight:** Cashing out a larger fraction of supply returns proportionally less per token.

```
Example: r_k = 0.5 (50% tax)
- Cash out 1% of supply → get 0.505% of treasury (per-token: 50.5%)
- Cash out 50% of supply → get 37.5% of treasury (per-token: 75%)
- Cash out 100% of supply → get 50% of treasury (per-token: 50%)
```

---

### Price Corridor

Revnet tokens trade within a bounded price corridor:

```
P_floor ≤ P_AMM ≤ P_ceil
```

**Floor Price (P_floor):** Cash-out value per token
- Enforced by arbitrage: if AMM price < floor, buy from AMM → cash out for profit
- Increases monotonically as treasury grows and supply decreases

**Ceiling Price (P_ceil):** Issuance price (mint cost)
- Enforced by arbitrage: if AMM price > ceiling, pay revnet → sell tokens on AMM
- Increases over time via issuance cuts

> "These arbitrage mechanisms establish a self-enforcing price corridor that persists
> regardless of market conditions." - Cryptoeconomics of Revnets

---

### Loan Solvency Guarantee

**Theorem:** The revnet remains solvent for any sequence of loans, regardless of their
number, sizes, or whether they default.

**Proof sketch:**
1. Loan amount L ≤ cash-out value of collateral C
2. Collateral is burned at origination (reduces supply S)
3. Burning C tokens increases floor price for remaining holders
4. If loan defaults: treasury keeps L, collateral already burned
5. If loan repaid: treasury receives L back, collateral reminted

> "Since collateral tokens are burned upon loan origination, the effective supply decreases,
> which mechanically increases the floor price for all remaining token holders."

---

### Rational Actor Thresholds

#### Cash-Out vs Loan Decision

A rational actor should take a **loan instead of cashing out** when the cash-out tax
rate exceeds approximately **39.16%**.

```
r_k ≈ 0.3916 is the crossover point
```

- If `r_k < 39.16%`: Cash out is more efficient (lower tax)
- If `r_k ≥ 39.16%`: Loan is more efficient (avoid tax, keep upside)

**Mathematical basis:** At high tax rates, the bonding curve penalty on cash-outs exceeds
the loan fees. Loans preserve upside exposure while providing liquidity.

#### Loan vs Hold Decision

A rational actor should take a **loan instead of holding** when expected returns exceed
the fee cost:

```
R > (1 - a) / a
```

Where:
- `R` = expected return on borrowed capital
- `a` = loan-to-value ratio (typically 80-90%)

If you can deploy borrowed capital at returns exceeding this threshold, borrowing is rational.

---

### Three Revnet Archetypes

The papers identify three canonical configurations:

#### 1. Token Launchpad (Speculative)

**Characteristics:**
- High initial issuance rate
- Steep issuance cuts (5-10% per period)
- Low/no cash-out tax initially
- Time-limited reserved allocation

**Use case:** New token launches seeking price appreciation through supply scarcity.

**Example params:**
```
initialIssuance: 1_000_000 tokens/$
issuanceCutPercent: 10%
issuanceCutFrequency: 7 days
cashOutTaxRate: 0%
splitPercent: 20% (to team, decreasing)
```

#### 2. Stable-Commerce (Loyalty/Stablecoin)

**Characteristics:**
- Moderate, stable issuance rate
- Minimal or no issuance cuts
- High cash-out tax (70-90%)
- Focus on utility over speculation

**Use case:** Loyalty programs, stablecoins, commerce applications where price stability matters.

**Example params:**
```
initialIssuance: 100 tokens/$
issuanceCutPercent: 0%
cashOutTaxRate: 80%
splitPercent: 10% (to treasury operations)
```

#### 3. Periodic Fundraising

**Characteristics:**
- Multiple stages with different parameters
- Stage transitions at specific dates
- Varying split percentages per round
- Often mirrors traditional funding rounds

**Use case:** Projects wanting structured fundraising rounds (seed, series A, etc.)

**Example params:**
```
Stage 1 (Seed):
  duration: 90 days
  issuance: 500_000 tokens/$
  splitPercent: 30%

Stage 2 (Series A):
  duration: 180 days
  issuance: 250_000 tokens/$
  splitPercent: 20%

Stage 3 (Public):
  duration: unlimited
  issuance: 100_000 tokens/$
  issuanceCutPercent: 5%
  splitPercent: 10%
```

---

### Fee Structure Economic Impact

From the whitepaper analysis:

| Fee Type | Rate | Recipient | Economic Effect |
|----------|------|-----------|-----------------|
| NANA Network | 2.5% | NANA project | Protocol sustainability |
| REV | 1% | REV project | Cross-network value |
| Prepaid Interest | 2.5-50% | Treasury | Loan time-value compensation |
| Liquidation | N/A | Protocol | Bad debt prevention |

> "The fee structure is designed to align incentives: internal fees return value to the
> revnet, while external fees support the broader infrastructure."

---

### Dynamical System Behavior

The floor price follows an ODE:

```
dP_floor/dt = f(inflows, outflows, supply_changes)
```

**Key properties:**
- Floor price is monotonically non-decreasing if no cash-outs occur
- Each payment increases floor (adds backing, may add supply)
- Each cash-out can decrease floor (removes backing and supply)
- Loan defaults increase floor (backing kept, supply reduced)

---

## Verification

Test thresholds with modeler:
1. Set cash-out tax to 39% → verify loan vs cash-out break-even
2. Model loan defaults → verify floor price increases
3. Compare archetype configurations → verify expected dynamics

## Example

Citing findings in user explanation:

> "Based on the CryptoEconLab research, with your current 50% cash-out tax rate,
> taking a loan is more economically efficient than cashing out. The crossover
> point is approximately 39% - above that, loans preserve your upside exposure
> while still providing liquidity."

> "Revnet loans are mathematically proven to be solvent regardless of defaults.
> When you take a loan, your collateral is burned (not locked), which actually
> increases the floor price for all remaining holders. If you default, the
> treasury keeps your borrowed funds and the burned tokens stay burned."

## Notes

- The 39.16% threshold assumes standard fee parameters
- Archetype recommendations are guidelines, not requirements
- Price corridor bounds are theoretical; AMM liquidity affects practical trading
- Loan solvency proof assumes honest price oracle for collateral valuation

## References

- "Cryptoeconomics of Revnets" - CryptoEconLab (2024)
- "Revnet Value Flows as a Continuous-Time Dynamical System" - CryptoEconLab (2024)
- "Revnet Parameters Analysis" - CryptoEconLab (2024)
- Available at: cryptoeconlab.com/paper/pub-0

### revnet-modeler/SKILL.md

---
name: revnet-modeler
description: |
  Revnet simulation and planning tool for modeling token dynamics. Use when: (1) planning
  revnet parameters before deployment, (2) visualizing treasury/token dynamics over time,
  (3) comparing different scenarios (loans, cash-outs, investments), (4) understanding
  chart outputs, (5) explaining simulation results. Covers stage configuration, event
  sequences, and all chart types.
---

# Revnet Modeler: Simulation Tool

## Problem

Planning revnet parameters requires understanding how different configurations affect
treasury dynamics, token distribution, and participant outcomes over time. The modeler
simulates these dynamics before deployment.

## Context / Trigger Conditions

- Planning a new revnet deployment
- Comparing different parameter configurations
- Understanding how events (investments, loans, cash-outs) affect the system
- Visualizing treasury and token dynamics
- Explaining chart outputs to users

## Solution

### Tool Location

```
https://github.com/mejango/rev-sim/index.html
```

Open in browser to use the interactive modeler.

### Seven Economic Levers (Per Stage)

Each stage can configure:

| Lever | Description | Effect |
|-------|-------------|--------|
| **Stage Start Day** | When this stage begins | Defines stage transitions |
| **Initial Issuance Rate** | Tokens minted per $ | Higher = more tokens per payment |
| **Issuance Cut %** | % reduction per period | Creates supply scarcity over time |
| **Issuance Cut Frequency** | Days between cuts | Controls cut rate (7, 14, 28 days) |
| **Split %** | % of minted tokens to splits | Team/reserved allocation |
| **Cash-Out Tax Rate** | Bonding curve tax (0-100%) | Higher = more treasury retention |
| **Auto-Issuances** | Automatic token mints | Pre-scheduled distributions |

### Event Types

The modeler supports these event types:

| Event | Description | Treasury Effect |
|-------|-------------|-----------------|
| `investment` | External payment | + backing, + supply |
| `revenue` | Operating revenue | + backing, + supply |
| `loan` | Take loan against tokens | - backing (net of fees) |
| `payback-loan` | Repay loan | + backing |
| `cashout` | Redeem tokens | - backing, - supply |

Events are labeled by participant (e.g., "Team", "Investor A", "Customer").

### Available Charts

#### Treasury & Value Charts

| Chart | Shows | Key Insight |
|-------|-------|-------------|
| **Treasury Backing** | Total backing over time | Overall treasury health |
| **Cash Out Value** | Per-token redemption value | Floor price dynamics |
| **Issuance Price** | Token mint cost | Ceiling price with cuts |
| **Cash Flows** | Inflows/outflows by day | Event impact on treasury |

#### Token Charts

| Chart | Shows | Key Insight |
|-------|-------|-------------|
| **Token Distribution** | Tokens by holder (liquid + locked) | Who holds what |
| **Ownership %** | Percentage ownership over time | Dilution visualization |
| **Token Valuations** | Dollar value of holdings | Participant wealth |
| **Token Performance** | ROI % by participant | Investment returns |

#### Loan Charts

| Chart | Shows | Key Insight |
|-------|-------|-------------|
| **Loan Potential** | Max borrowable by holder | Available liquidity |
| **Loan Status** | Outstanding loan amounts | Current debt |
| **Outstanding Loans** | Loan values over time | Debt trajectory |
| **Tokens Backing Loans %** | % of tokens as collateral | Leverage exposure |

#### Fee Charts

| Chart | Shows | Key Insight |
|-------|-------|-------------|
| **Fee Flows** | Internal vs external fees | Fee destination breakdown |

### State Machine Calculations

The modeler uses a state machine (`StateMachine.getStateAtDay(day)`) that tracks:

```javascript
{
  day: number,
  revnetBacking: number,      // Treasury balance
  totalSupply: number,        // Total token supply
  tokensByLabel: {            // Tokens held by each participant
    "Team": 1000,
    "Investor A": 500,
    ...
  },
  dayLabeledInvestorLoans: {  // Outstanding loan amounts by participant
    "Team": 50000,
    ...
  },
  loanHistory: {              // Detailed loan records
    "Team": [
      { amount: 50000, remainingTokens: 100, ... }
    ]
  }
}
```

### Key Formulas

#### Cash-Out Value (Bonding Curve)

```javascript
calculateCashOutValueForEvent(tokensToCash, totalSupply, backing, cashOutTax) {
  const proportionalShare = backing * tokensToCash / totalSupply
  const taxMultiplier = (1 - cashOutTax) + (tokensToCash * cashOutTax / totalSupply)
  return proportionalShare * taxMultiplier
}
```

#### Loan Fees

```javascript
// Internal fee (to treasury)
const internalFee = loanAmount * 0.025  // 2.5%

// External fee (to protocol)
const externalFee = loanAmount * 0.035  // 3.5%

// Interest (after grace period)
const annualInterest = 0.05  // 5% after 6-month grace period
```

### Pre-Built Scenarios

The modeler includes pre-configured scenarios:

| Scenario | Description |
|----------|-------------|
| `conservative-growth` | Steady investment, gradual expansion |
| `hypergrowth` | Rapid investment, high volatility |
| `bootstrap-scale` | Small start, then scale-up |
| `vc-fueled` | Large early investment, then revenue |
| `community-driven` | Many small investments |
| `boom-bust` | Growth followed by cash-outs |

Each has variants: `-with-loans`, `-with-exits`

### Interpreting Results

#### Treasury Health
- **Healthy:** Backing grows over time, floor price increases
- **Warning:** Backing flat or declining, many cash-outs
- **Critical:** Large loan defaults, negative treasury trajectory

#### Token Distribution
- **Balanced:** No single holder > 50%
- **Concentrated:** Few holders control majority
- **Diluted:** Early holders significantly diluted

#### Loan Exposure
- **Safe:** < 20% of tokens backing loans
- **Moderate:** 20-50% collateralized
- **High:** > 50% collateralized (systemic risk)

### Using for Planning

1. **Set stages** matching your fundraising/growth plan
2. **Add events** representing expected investments, revenue, exits
3. **Run simulation** and review charts
4. **Iterate** on parameters until dynamics match goals
5. **Compare** multiple scenarios to stress-test

## Verification

1. Verify cash-out calculations match bonding curve formula
2. Check loan fees sum to expected percentages
3. Confirm token distribution adds to total supply
4. Validate treasury balance equals sum of inflows - outflows

## Example

Planning a revnet with team allocation and investor entry:

```
Stage 1 (Days 0-90):
  - Issuance: 1,000,000 tokens/$
  - Split: 30% to Team
  - Cash-out tax: 10%

Events:
  Day 1: Team invests $10,000
  Day 30: Investor A invests $50,000
  Day 60: Revenue $20,000
  Day 90: Team takes loan (50% of tokens)

Run simulation → Review:
  - Token Distribution: Team 30%, Investor A 50%, Revenue recipients 20%
  - Team's loan potential and actual loan
  - Treasury backing trajectory
  - Cash-out value for each participant
```

## Notes

- Modeler uses simplified fee model (may differ from exact contract implementation)
- Simulations are deterministic given same inputs
- Charts update automatically when parameters change
- Export scenarios for comparison and documentation
- The modeler runs entirely client-side (no data sent externally)

## References

- Tool: `https://github.com/mejango/rev-sim/index.html`
- State machine: `https://github.com/mejango/rev-sim/js/state.js`
- Charts: `https://github.com/mejango/rev-sim/js/chartManager.js`
- Academic validation: `/revnet-economics` skill


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mejango",
  "slug": "juicy",
  "displayName": "juicy",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769876994899,
    "commit": "https://github.com/clawdbot/skills/commit/202676c7f7ea42609942df8cc6216356f7ff4fb2"
  },
  "history": []
}
```

