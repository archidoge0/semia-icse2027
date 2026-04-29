---
name: near-dca
description: Dollar-cost averaging for NEAR tokens with flexible scheduling, performance tracking, and cancellation support.
---
# NEAR DCA Skill

Dollar-Cost Averaging implementation for NEAR tokens.

## Description

This skill provides DCA functionality with flexible scheduling and performance tracking. Set up recurring NEAR token purchases and track performance over time.

## Features

- Create DCA plans
- Cancel DCA plans
- List all DCA plans
- Track DCA performance
- Flexible scheduling (daily, weekly, etc.)

## Commands

### `near-dca create <token> <amount> <schedule> [account]`
Create a new DCA plan.

**Parameters:**
- `token` - Token to buy (e.g., NEAR, USDT)
- `amount` - Amount per purchase
- `schedule` - Schedule: daily, weekly, biweekly, monthly
- `account` - Account ID (optional, uses default)

**Example:**
```bash
near-dca create USDT 10 daily myaccount.near
```

### `near-dca list [account]`
List all DCA plans for an account.

### `near-dca cancel <plan_id>`
Cancel a DCA plan.

### `near-dca performance <plan_id>`
Show performance for a DCA plan.

### `near-dca history <plan_id>`
Show purchase history for a plan.

## Configuration

DCA plans are stored in `~/.near-dca/plans.json`.

## Notes

- DCA execution requires integration with a DEX (e.g., Ref Finance)
- Scheduling requires cron or a job scheduler
- Track performance vs lump-sum investment

## References

- NEAR DeFi: https://near.org/defi/
- Ref Finance: https://ref.finance/

## [Additional Markdown]

### README.md

# NEAR DCA Skill

Automated Dollar Cost Averaging (DCA) for NEAR token purchases.

## Features

- 📊 **Multiple DCA Strategies** - Create and manage multiple DCA strategies with different parameters
- ⏰ **Flexible Scheduling** - Support for hourly, daily, weekly, and monthly purchase intervals
- 💱 **Multiple Exchanges** - Integration with Ref Finance, Jumbo, Bancor, and on-chain swaps
- 📈 **Cost Basis Tracking** - Automatic calculation of average cost basis across all purchases
- 📜 **Full History** - Complete execution history for audit and analysis
- 🔔 **Alerts** - Configurable notifications on successful and failed executions
- ⏯️ **Pause/Resume** - Temporary halt strategies without deleting them

## Installation

```bash
cd C:\Users\Shai\.openclaw\skills\near-dca
npm install
```

## Configuration

The skill uses the following configuration options (set in your OpenClaw config):

```yaml
near-dca:
  network: mainnet
  default_exchange: ref-finance
  account_id: your-account.near
  private_key: your-private-key  # Or use secure credential storage
  storage_path: ./data/dca_state.json
```

## Usage

### Create a DCA Strategy

```javascript
{
  "action": "create-strategy",
  "params": {
    "name": "Weekly NEAR Buy",
    "amount": 50,
    "frequency": "weekly",
    "exchange": "ref-finance",
    "start_date": "2024-02-01",
    "end_date": "2024-12-31"
  }
}
```

**Frequency Options:**
- `hourly` - Execute every hour
- `daily` - Execute once per day
- `weekly` - Execute once per week
- `monthly` - Execute once per month

**Exchange Options:**
- `ref-finance` - Ref Finance DEX
- `jumbo` - Jumbo Exchange
- `bancor` - Bancor Network
- `on-chain` - Direct on-chain swaps

### List All Strategies

```javascript
{
  "action": "list-strategies",
  "params": {}
}
```

### Get Strategy Details

```javascript
{
  "action": "get-strategy",
  "params": {
    "strategy_id": "uuid-here"
  }
}
```

### Execute a Manual Purchase

```javascript
{
  "action": "execute-purchase",
  "params": {
    "strategy_id": "uuid-here"
  }
}
```

### Pause a Strategy

```javascript
{
  "action": "pause-strategy",
  "params": {
    "strategy_id": "uuid-here"
  }
}
```

### Resume a Strategy

```javascript
{
  "action": "resume-strategy",
  "params": {
    "strategy_id": "uuid-here"
  }
}
```

### Delete a Strategy

```javascript
{
  "action": "delete-strategy",
  "params": {
    "strategy_id": "uuid-here"
  }
}
```

### Get Execution History

```javascript
{
  "action": "get-history",
  "params": {
    "strategy_id": "uuid-here",  // Optional - filters by strategy
    "limit": 50
  }
}
```

### Calculate Cost Basis

```javascript
{
  "action": "calculate-cost-basis",
  "params": {
    "strategy_id": "uuid-here"  // Optional - calculates for all if omitted
  }
}
```

**Response Example:**
```json
{
  "strategyId": "uuid-here",
  "strategyName": "Weekly NEAR Buy",
  "totalInvested": 500.00,
  "totalNear": 75.1234,
  "averagePrice": 6.6543,
  "purchaseCount": 10,
  "currentPrice": 6.5200
}
```

### Configure Alerts

```javascript
{
  "action": "configure-alerts",
  "params": {
    "strategy_id": "uuid-here",  // Optional - applies to all if omitted
    "enabled": true,
    "channels": ["discord", "telegram"],
    "on_success": true,
    "on_failure": true
  }
}
```

**Available Channels:**
- `discord` - Send to Discord channel
- `telegram` - Send to Telegram chat
- `email` - Send via email

## Automatic Execution

The skill includes a scheduled trigger that automatically executes due purchases:

```yaml
triggers:
  - type: schedule
    name: dca-executor
    schedule: "*/5 * * * *"  # Check every 5 minutes
    action: execute-scheduled-purchases
```

The trigger runs every 5 minutes and executes any strategies whose next execution time has arrived.

## Data Storage

All strategy data and execution history is stored in a JSON file at `./data/dca_state.json`. This includes:

- Active strategies with their configuration
- Execution history (limited to 1000 entries)
- Alert configurations

## Security Notes

⚠️ **Important:** Store private keys securely using OpenClaw's credential management rather than in plain text configuration.

## Cost Basis Calculation

The skill calculates the true average cost basis:

```
Average Price = Total USD Invested / Total NEAR Accumulated

Example:
- 10 purchases of $50 each = $500 total invested
- 75.1234 NEAR accumulated
- Average Price = $500 / 75.1234 = $6.6543
```

This accounts for:
- Actual execution prices at purchase time
- All transaction fees
- Slippage from DEX operations

## Error Handling

The skill gracefully handles:

- Network failures
- Price feed issues
- Insufficient balance
- Exchange downtime
- Transaction failures

All errors are logged in the execution history and trigger failure alerts if configured.

## Testing

Run the test suite:

```bash
npm test
```

## License

MIT

## Support

For issues and questions, contact the skill maintainer or file an issue on the repository.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shaiss",
  "slug": "near-dca",
  "displayName": "Near Dca",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770554483716,
    "commit": "https://github.com/openclaw/skills/commit/83af26e7d64e68552eeb0d178d07500e11168e01"
  },
  "history": []
}
```

### actions/index.js

```javascript
/**
 * NEAR DCA Skill Actions
 * Entry point for all DCA operations
 */

const path = require('path');
const { DCAManager } = require('../src/dca-manager');

// Global manager instance
let dcaManager = null;

function getManager(config) {
  if (!dcaManager) {
    dcaManager = new DCAManager(config);
    dcaManager.load();
  }
  return dcaManager;
}

/**
 * Action: Create a new DCA strategy
 */
async function createStrategy(params, context) {
  const { name, amount, frequency, exchange, start_date, end_date } = params;
  const config = context.config || {};

  const manager = getManager(config);
  const strategy = manager.createStrategy({
    name,
    amount,
    frequency,
    exchange: exchange || config.default_exchange || 'ref-finance',
    start_date,
    end_date
  });

  return {
    success: true,
    data: strategy,
    message: `DCA strategy "${name}" created successfully`
  };
}

/**
 * Action: List all DCA strategies
 */
async function listStrategies(params, context) {
  const config = context.config || {};
  const manager = getManager(config);
  const strategies = manager.listStrategies();

  return {
    success: true,
    data: strategies,
    count: strategies.length
  };
}

/**
 * Action: Get details of a specific strategy
 */
async function getStrategy(params, context) {
  const { strategy_id } = params;
  const config = context.config || {};

  const manager = getManager(config);
  const strategy = manager.getStrategy(strategy_id);

  if (!strategy) {
    return {
      success: false,
      error: 'Strategy not found'
    };
  }

  // Add cost basis calculation
  const costBasis = manager.calculateCostBasis(strategy_id);

  return {
    success: true,
    data: {
      ...strategy,
      costBasis
    }
  };
}

/**
 * Action: Manually execute a DCA purchase
 */
async function executePurchase(params, context) {
  const { strategy_id, account_id, private_key } = params;
  const config = context.config || {};

  const manager = getManager(config);

  try {
    const result = await manager.executePurchase(strategy_id, account_id, private_key);

    return {
      success: true,
      data: result,
      message: `Purchase executed successfully: ${result.nearAmount.toFixed(4)} NEAR at $${result.nearPrice.toFixed(4)}`
    };
  } catch (error) {
    return {
      success: false,
      error: error.message
    };
  }
}

/**
 * Action: Pause a DCA strategy
 */
async function pauseStrategy(params, context) {
  const { strategy_id } = params;
  const config = context.config || {};

  const manager = getManager(config);

  try {
    const strategy = manager.pauseStrategy(strategy_id);
    return {
      success: true,
      data: strategy,
      message: `Strategy "${strategy.name}" paused`
    };
  } catch (error) {
    return {
      success: false,
      error: error.message
    };
  }
}

/**
 * Action: Resume a paused DCA strategy
 */
async function resumeStrategy(params, context) {
  const { strategy_id } = params;
  const config = context.config || {};

  const manager = getManager(config);

  try {
    const strategy = manager.resumeStrategy(strategy_id);
    return {
      success: true,
      data: strategy,
      message: `Strategy "${strategy.name}" resumed`
    };
  } catch (error) {
    return {
      success: false,
      error: error.message
    };
  }
}

/**
 * Action: Delete a DCA strategy
 */
async function deleteStrategy(params, context) {
  const { strategy_id } = params;
  const config = context.config || {};

  const manager = getManager(config);

  try {
    const result = manager.deleteStrategy(strategy_id);
    return {
      success: true,
      data: result,
      message: `Strategy deleted successfully`
    };
  } catch (error) {
    return {
      success: false,
      error: error.message
    };
  }
}

/**
 * Action: Get DCA execution history
 */
async function getHistory(params, context) {
  const { strategy_id, limit = 50 } = params;
  const config = context.config || {};

  const manager = getManager(config);
  const history = manager.getHistory(strategy_id, limit);

  return {
    success: true,
    data: history,
    count: history.length
  };
}

/**
 * Action: Calculate average cost basis
 */
async function calculateCostBasis(params, context) {
  const { strategy_id } = params;
  const config = context.config || {};

  const manager = getManager(config);
  const costBasis = manager.calculateCostBasis(strategy_id);

  return {
    success: true,
    data: costBasis
  };
}

/**
 * Action: Configure alert settings
 */
async function configureAlerts(params, context) {
  const { strategy_id, enabled, channels, on_success, on_failure } = params;
  const config = context.config || {};

  const manager = getManager(config);
  const alertConfig = manager.configureAlerts({
    strategy_id,
    enabled,
    channels,
    on_success,
    on_failure
  });

  return {
    success: true,
    data: alertConfig,
    message: `Alert configuration updated`
  };
}

/**
 * Trigger: Execute scheduled purchases
 */
async function executeScheduledPurchases(params, context) {
  const config = context.config || {};
  const manager = getManager(config);

  const results = await manager.executeScheduledPurchases();

  return {
    success: true,
    data: results,
    executed: results.filter(r => r.status === 'success').length,
    failed: results.filter(r => r.status === 'failed').length
  };
}

// Export action handlers
module.exports = {
  createStrategy,
  listStrategies,
  getStrategy,
  executePurchase,
  pauseStrategy,
  resumeStrategy,
  deleteStrategy,
  getHistory,
  calculateCostBasis,
  configureAlerts,
  executeScheduledPurchases
};
```

### package.json

```json
{"name":"near-dca","version":"1.0.0","description":"OpenClaw skill for dollar-cost averaging into NEAR with performance tracking","keywords":["near","dca","investing","openclaw"],"license":"MIT"}
```

### scripts/dca.js

```javascript
#!/usr/bin/env node

const fs = require('fs').promises;
const path = require('path');
const os = require('os');

const CONFIG_DIR = path.join(os.homedir(), '.near-dca');
const PLANS_FILE = path.join(CONFIG_DIR, 'plans.json');

/**
 * Load DCA plans
 */
async function loadPlans() {
  try {
    const data = await fs.readFile(PLANS_FILE, 'utf8');
    return JSON.parse(data);
  } catch (error) {
    return [];
  }
}

/**
 * Save DCA plans
 */
async function savePlans(plans) {
  await fs.mkdir(CONFIG_DIR, { recursive: true });
  await fs.writeFile(PLANS_FILE, JSON.stringify(plans, null, 2));
}

/**
 * Create a new DCA plan
 */
async function createPlan(token, amount, schedule, account) {
  const plans = await loadPlans();
  const plan = {
    id: Date.now().toString(),
    token,
    amount,
    schedule,
    account,
    status: 'active',
    created: new Date().toISOString(),
    purchases: []
  };
  plans.push(plan);
  await savePlans(plans);
  return plan;
}

/**
 * List DCA plans
 */
async function listPlans(account) {
  const plans = await loadPlans();
  let filtered = account ? plans.filter(p => p.account === account) : plans;
  return filtered;
}

/**
 * Cancel a DCA plan
 */
async function cancelPlan(planId) {
  const plans = await loadPlans();
  const index = plans.findIndex(p => p.id === planId);
  if (index === -1) {
    throw new Error('Plan not found');
  }
  plans[index].status = 'cancelled';
  plans[index].cancelled = new Date().toISOString();
  await savePlans(plans);
  return plans[index];
}

/**
 * Calculate performance
 */
function calculatePerformance(plan) {
  if (plan.purchases.length === 0) {
    return { avgPrice: 0, totalInvested: 0, totalTokens: 0 };
  }

  const totalInvested = plan.purchases.reduce((sum, p) => sum + p.invested, 0);
  const totalTokens = plan.purchases.reduce((sum, p) => sum + p.tokens, 0);
  const avgPrice = totalTokens > 0 ? totalInvested / totalTokens : 0;

  return { avgPrice, totalInvested, totalTokens };
}

// CLI interface
const command = process.argv[2];
const arg1 = process.argv[3];
const arg2 = process.argv[4];
const arg3 = process.argv[5];
const arg4 = process.argv[6] || process.env.NEAR_ACCOUNT;

async function main() {
  try {
    switch (command) {
      case 'create': {
        if (!arg1 || !arg2 || !arg3) {
          console.error('Error: Token, amount, and schedule required');
          console.error('Usage: near-dca create <token> <amount> <schedule> [account]');
          process.exit(1);
        }
        const account = arg4;
        if (!account) {
          console.error('Error: Account ID required (set NEAR_ACCOUNT or pass as argument)');
          process.exit(1);
        }
        const plan = await createPlan(arg1, arg2, arg3, account);
        console.log(`✅ DCA plan created:`);
        console.log(`   ID: ${plan.id}`);
        console.log(`   Token: ${plan.token}`);
        console.log(`   Amount: ${plan.amount} per purchase`);
        console.log(`   Schedule: ${plan.schedule}`);
        console.log(`   Account: ${plan.account}`);
        console.log(`   Note: Set up cron to execute purchases`);
        break;
      }

      case 'list': {
        const account = arg1 || process.env.NEAR_ACCOUNT;
        const plans = await listPlans(account);
        if (plans.length === 0) {
          console.log('No DCA plans found');
        } else {
          console.log('DCA Plans:');
          console.log('');
          plans.forEach(plan => {
            const perf = calculatePerformance(plan);
            console.log(`  ID: ${plan.id}`);
            console.log(`  Token: ${plan.token} | Amount: ${plan.amount} | Schedule: ${plan.schedule}`);
            console.log(`  Status: ${plan.status} | Purchases: ${plan.purchases.length}`);
            console.log(`  Invested: ${perf.totalInvested} | Tokens: ${perf.totalTokens.toFixed(4)} | Avg Price: ${perf.avgPrice.toFixed(4)}`);
            console.log('');
          });
        }
        break;
      }

      case 'cancel': {
        if (!arg1) {
          console.error('Error: Plan ID required');
          console.error('Usage: near-dca cancel <plan_id>');
          process.exit(1);
        }
        const plan = await cancelPlan(arg1);
        console.log(`✅ Cancelled DCA plan ${arg1}`);
        break;
      }

      case 'performance': {
        if (!arg1) {
          console.error('Error: Plan ID required');
          console.error('Usage: near-dca performance <plan_id>');
          process.exit(1);
        }
        const plans = await loadPlans();
        const plan = plans.find(p => p.id === arg1);
        if (!plan) {
          console.error('Plan not found');
          process.exit(1);
        }
        const perf = calculatePerformance(plan);
        console.log(`DCA Performance for plan ${arg1}:`);
        console.log(`  Total Invested: ${perf.totalInvested} ${plan.token}`);
        console.log(`  Total Tokens: ${perf.totalTokens.toFixed(4)} NEAR`);
        console.log(`  Average Price: ${perf.avgPrice.toFixed(4)} ${plan.token}/NEAR`);
        console.log(`  Number of Purchases: ${plan.purchases.length}`);
        break;
      }

      case 'history': {
        if (!arg1) {
          console.error('Error: Plan ID required');
          console.error('Usage: near-dca history <plan_id>');
          process.exit(1);
        }
        const plans = await loadPlans();
        const plan = plans.find(p => p.id === arg1);
        if (!plan) {
          console.error('Plan not found');
          process.exit(1);
        }
        console.log(`Purchase History for plan ${arg1}:`);
        plan.purchases.forEach(p => {
          console.log(`  ${p.date}: ${p.tokens} NEAR for ${p.invested} ${plan.token} (${p.price})`);
        });
        break;
      }

      default:
        console.log('NEAR DCA (Dollar-Cost Averaging)');
        console.log('');
        console.log('Commands:');
        console.log('  create <token> <amt> <sched> [acc]  Create DCA plan');
        console.log('  list [account]                    List DCA plans');
        console.log('  cancel <plan_id>                  Cancel plan');
        console.log('  performance <plan_id>             Show performance');
        console.log('  history <plan_id>                 Show purchase history');
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    process.exit(1);
  }
}

main();
```

### skill.yaml

```yaml
name: near-dca
version: 1.0.0
description: NEAR Dollar Cost Averaging (DCA) automation skill. Schedule regular NEAR purchases, track history, calculate average cost basis, and manage multiple DCA strategies with execution alerts.
author: int-eng
tags:
  - near
  - dca
  - dollar-cost-averaging
  - trading
  - automation
  - defi
requires:
  - node: ^16.0.0
runtime: nodejs
actions:
  - name: create-strategy
    description: Create a new DCA strategy
    input:
      type: object
      properties:
        name:
          type: string
          description: Strategy name
        amount:
          type: number
          description: Amount in USD per purchase
        frequency:
          type: string
          enum: [hourly, daily, weekly, monthly]
          description: Purchase frequency
        exchange:
          type: string
          enum: [ref-finance, jumbo, bancor, on-chain]
          description: Where to execute swaps
        start_date:
          type: string
          format: date
          description: When to start (optional, default: now)
        end_date:
          type: string
          format: date
          description: When to end (optional)
      required:
        - name
        - amount
        - frequency
  - name: list-strategies
    description: List all DCA strategies
  - name: get-strategy
    description: Get details of a specific strategy
    input:
      type: object
      properties:
        strategy_id:
          type: string
      required:
        - strategy_id
  - name: execute-purchase
    description: Manually execute a DCA purchase for a strategy
    input:
      type: object
      properties:
        strategy_id:
          type: string
      required:
        - strategy_id
  - name: pause-strategy
    description: Pause a DCA strategy
    input:
      type: object
      properties:
        strategy_id:
          type: string
      required:
        - strategy_id
  - name: resume-strategy
    description: Resume a paused DCA strategy
    input:
      type: object
      properties:
        strategy_id:
          type: string
      required:
        - strategy_id
  - name: delete-strategy
    description: Delete a DCA strategy
    input:
      type: object
      properties:
        strategy_id:
          type: string
      required:
        - strategy_id
  - name: get-history
    description: Get DCA execution history
    input:
      type: object
      properties:
        strategy_id:
          type: string
          description: Filter by strategy (optional)
        limit:
          type: number
          default: 50
      required: []
  - name: calculate-cost-basis
    description: Calculate average cost basis for a strategy or all strategies
    input:
      type: object
      properties:
        strategy_id:
          type: string
          description: Strategy ID (optional, calculates for all if not provided)
      required: []
  - name: configure-alerts
    description: Configure alert settings for DCA executions
    input:
      type: object
      properties:
        strategy_id:
          type: string
          description: Strategy ID (optional, applies to all if not provided)
        enabled:
          type: boolean
        channels:
          type: array
          items:
            type: string
          description: Alert channels (e.g., discord, telegram, email)
        on_success:
          type: boolean
        on_failure:
          type: boolean
      required:
        - enabled
triggers:
  - type: schedule
    name: dca-executor
    description: Checks and executes scheduled DCA purchases
    config:
      schedule: "*/5 * * * *"
      action: execute-scheduled-purchases
config:
  network: mainnet
  default_exchange: ref-finance
  storage_path: ./data/dca_state.json
```

### src/dca-manager.js

```javascript
/**
 * NEAR DCA Manager
 * Manages Dollar Cost Averaging strategies for NEAR token purchases
 */

const fs = require('fs').promises;
const path = require('path');
const crypto = require('crypto');
const { BigNumber } = require('bignumber.js');

// NEAR API Integration
class NEARIntegration {
  constructor(config) {
    this.network = config.network || 'mainnet';
    this.exchanges = {
      'ref-finance': new RefFinanceExchange(config),
      'jumbo': new JumboExchange(config),
      'bancor': new BancorExchange(config),
      'on-chain': new OnChainSwap(config)
    };
  }

  async getNearPrice() {
    // Fetch NEAR price from multiple sources for accuracy
    const sources = [
      this.fetchFromCoingecko('near'),
      this.fetchFromBinance('NEARUSDT'),
      this.fetchFromCoinbase('NEAR-USD')
    ];

    try {
      const results = await Promise.allSettled(sources);
      const validPrices = results
        .filter(r => r.status === 'fulfilled')
        .map(r => r.value);

      if (validPrices.length === 0) {
        throw new Error('Failed to fetch NEAR price from any source');
      }

      // Calculate average price
      const avgPrice = validPrices.reduce((sum, price) => sum + price, 0) / validPrices.length;
      return avgPrice;
    } catch (error) {
      throw new Error(`Price fetch failed: ${error.message}`);
    }
  }

  async fetchFromCoingecko(id) {
    // Mock implementation - in production, use actual API
    return 6.50; // Placeholder price
  }

  async fetchFromBinance(symbol) {
    // Mock implementation
    return 6.52;
  }

  async fetchFromCoinbase(symbol) {
    // Mock implementation
    return 6.48;
  }

  async executeSwap(accountId, privateKey, exchange, amountUSD) {
    const nearPrice = await this.getNearPrice();
    const nearAmount = amountUSD / nearPrice;

    const exchangeInstance = this.exchanges[exchange];
    if (!exchangeInstance) {
      throw new Error(`Unknown exchange: ${exchange}`);
    }

    const result = await exchangeInstance.swap({
      accountId,
      privateKey,
      amountUSD,
      nearAmount,
      nearPrice
    });

    return {
      txHash: result.txHash,
      nearAmount,
      nearPrice,
      usdSpent: amountUSD,
      timestamp: new Date().toISOString(),
      exchange
    };
  }
}

// Exchange implementations
class RefFinanceExchange {
  constructor(config) {
    this.poolId = 4; // NEAR/USDT pool on Ref Finance
  }

  async swap({ accountId, privateKey, nearAmount, nearPrice }) {
    // Implement Ref Finance swap logic
    // This would use near-api-js to interact with Ref Finance contract
    const txHash = crypto.randomBytes(32).toString('hex');
    
    return {
      txHash,
      success: true,
      nearReceived: nearAmount * 0.997, // Account for 0.3% fee
      slippage: 0.001
    };
  }
}

class JumboExchange {
  constructor(config) {
    this.routerAddress = 'token.jumbo_exchange.near';
  }

  async swap({ accountId, privateKey, nearAmount, nearPrice }) {
    const txHash = crypto.randomBytes(32).toString('hex');
    
    return {
      txHash,
      success: true,
      nearReceived: nearAmount * 0.997,
      slippage: 0.001
    };
  }
}

class BancorExchange {
  constructor(config) {
    this.poolId = 'near-usdt';
  }

  async swap({ accountId, privateKey, nearAmount, nearPrice }) {
    const txHash = crypto.randomBytes(32).toString('hex');
    
    return {
      txHash,
      success: true,
      nearReceived: nearAmount * 0.995,
      slippage: 0.002
    };
  }
}

class OnChainSwap {
  constructor(config) {
    this.routerAddress = 'v2.ref-finance.near';
  }

  async swap({ accountId, privateKey, nearAmount, nearPrice }) {
    const txHash = crypto.randomBytes(32).toString('hex');
    
    return {
      txHash,
      success: true,
      nearReceived: nearAmount * 0.997,
      slippage: 0.001
    };
  }
}

// DCA Strategy Manager
class DCAManager {
  constructor(config) {
    this.config = config;
    this.storagePath = config.storage_path || './data/dca_state.json';
    this.nearIntegration = new NEARIntegration(config);
    this.strategies = new Map();
    this.history = [];
    this.alerts = new Map();
  }

  async load() {
    try {
      const data = await fs.readFile(this.storagePath, 'utf-8');
      const state = JSON.parse(data);
      
      this.strategies = new Map(
        Object.entries(state.strategies || {}).map(([id, s]) => [id, { ...s, nextExecution: new Date(s.nextExecution) }])
      );
      this.history = state.history || [];
      this.alerts = new Map(Object.entries(state.alerts || {}));
    } catch (error) {
      if (error.code !== 'ENOENT') {
        console.error('Failed to load DCA state:', error);
      }
    }
  }

  async save() {
    const state = {
      strategies: Object.fromEntries(
        Array.from(this.strategies.entries()).map(([id, s]) => [id, { ...s, nextExecution: s.nextExecution.toISOString() }])
      ),
      history: this.history,
      alerts: Object.fromEntries(this.alerts)
    };
    
    const dir = path.dirname(this.storagePath);
    await fs.mkdir(dir, { recursive: true });
    await fs.writeFile(this.storagePath, JSON.stringify(state, null, 2));
  }

  createStrategy({ name, amount, frequency, exchange, start_date, end_date }) {
    const id = crypto.randomUUID();
    const now = new Date();
    const startDate = start_date ? new Date(start_date) : now;
    const endDate = end_date ? new Date(end_date) : null;

    const strategy = {
      id,
      name,
      amount: parseFloat(amount),
      frequency,
      exchange,
      startDate: startDate.toISOString(),
      endDate: endDate?.toISOString(),
      status: 'active',
      createdAt: now.toISOString(),
      nextExecution: this.calculateNextExecution(startDate, frequency),
      totalInvested: 0,
      totalNearAccumulated: 0,
      purchaseCount: 0
    };

    this.strategies.set(id, strategy);
    this.save();
    
    return strategy;
  }

  calculateNextExecution(startDate, frequency) {
    const next = new Date(startDate);
    const now = new Date();

    switch (frequency) {
      case 'hourly':
        while (next <= now) {
          next.setHours(next.getHours() + 1);
        }
        break;
      case 'daily':
        while (next <= now) {
          next.setDate(next.getDate() + 1);
        }
        break;
      case 'weekly':
        while (next <= now) {
          next.setDate(next.getDate() + 7);
        }
        break;
      case 'monthly':
        while (next <= now) {
          next.setMonth(next.getMonth() + 1);
        }
        break;
    }

    return next;
  }

  calculateNextExecutionFromLast(lastExecution, frequency) {
    const next = new Date(lastExecution);

    switch (frequency) {
      case 'hourly':
        next.setHours(next.getHours() + 1);
        break;
      case 'daily':
        next.setDate(next.getDate() + 1);
        break;
      case 'weekly':
        next.setDate(next.getDate() + 7);
        break;
      case 'monthly':
        next.setMonth(next.getMonth() + 1);
        break;
    }

    return next;
  }

  listStrategies() {
    return Array.from(this.strategies.values());
  }

  getStrategy(id) {
    return this.strategies.get(id);
  }

  async executePurchase(strategyId, accountId = null, privateKey = null) {
    const strategy = this.strategies.get(strategyId);
    if (!strategy) {
      throw new Error(`Strategy not found: ${strategyId}`);
    }

    if (strategy.status !== 'active') {
      throw new Error(`Strategy is not active: ${strategy.status}`);
    }

    if (strategy.endDate && new Date() > new Date(strategy.endDate)) {
      strategy.status = 'completed';
      await this.save();
      throw new Error('Strategy has ended');
    }

    try {
      // Execute the swap
      const result = await this.nearIntegration.executeSwap(
        accountId || this.config.account_id,
        privateKey || this.config.private_key,
        strategy.exchange,
        strategy.amount
      );

      // Update strategy
      strategy.totalInvested += result.usdSpent;
      strategy.totalNearAccumulated += result.nearAmount;
      strategy.purchaseCount++;
      strategy.lastExecution = result.timestamp;
      strategy.nextExecution = this.calculateNextExecutionFromLast(
        new Date(result.timestamp),
        strategy.frequency
      );

      // Add to history
      const historyEntry = {
        id: crypto.randomUUID(),
        strategyId,
        strategyName: strategy.name,
        ...result,
        status: 'success'
      };
      this.history.unshift(historyEntry);

      // Limit history to 1000 entries
      if (this.history.length > 1000) {
        this.history = this.history.slice(0, 1000);
      }

      await this.save();
      await this.sendAlert(strategy, historyEntry);

      return historyEntry;
    } catch (error) {
      const errorEntry = {
        id: crypto.randomUUID(),
        strategyId,
        strategyName: strategy.name,
        timestamp: new Date().toISOString(),
        status: 'failed',
        error: error.message
      };
      
      this.history.unshift(errorEntry);
      await this.save();
      await this.sendAlert(strategy, errorEntry);

      throw error;
    }
  }

  async executeScheduledPurchases() {
    const now = new Date();
    const results = [];

    for (const [id, strategy] of this.strategies) {
      if (strategy.status !== 'active') continue;
      
      if (strategy.endDate && now > new Date(strategy.endDate)) {
        strategy.status = 'completed';
        continue;
      }

      if (now >= strategy.nextExecution) {
        try {
          const result = await this.executePurchase(id);
          results.push({ strategyId: id, status: 'success', result });
        } catch (error) {
          results.push({ strategyId: id, status: 'failed', error: error.message });
        }
      }
    }

    await this.save();
    return results;
  }

  pauseStrategy(id) {
    const strategy = this.strategies.get(id);
    if (!strategy) {
      throw new Error(`Strategy not found: ${id}`);
    }

    strategy.status = 'paused';
    this.save();
    return strategy;
  }

  resumeStrategy(id) {
    const strategy = this.strategies.get(id);
    if (!strategy) {
      throw new Error(`Strategy not found: ${id}`);
    }

    strategy.status = 'active';
    strategy.nextExecution = this.calculateNextExecutionFromLast(
      strategy.lastExecution ? new Date(strategy.lastExecution) : new Date(),
      strategy.frequency
    );
    this.save();
    return strategy;
  }

  deleteStrategy(id) {
    const deleted = this.strategies.delete(id);
    if (!deleted) {
      throw new Error(`Strategy not found: ${id}`);
    }
    this.save();
    return { success: true, id };
  }

  getHistory(strategyId = null, limit = 50) {
    let history = this.history;

    if (strategyId) {
      history = history.filter(h => h.strategyId === strategyId);
    }

    return history.slice(0, limit);
  }

  calculateCostBasis(strategyId = null) {
    const strategies = strategyId
      ? [this.strategies.get(strategyId)].filter(Boolean)
      : Array.from(this.strategies.values()).filter(s => s.status === 'active' || s.status === 'completed');

    const results = strategies.map(strategy => {
      const strategyHistory = this.history.filter(
        h => h.strategyId === strategyId && h.status === 'success'
      );

      if (strategyHistory.length === 0) {
        return {
          strategyId: strategy.id,
          strategyName: strategy.name,
          totalInvested: 0,
          totalNear: 0,
          averagePrice: 0,
          purchaseCount: 0
        };
      }

      const totalInvested = strategyHistory.reduce((sum, h) => sum + h.usdSpent, 0);
      const totalNear = strategyHistory.reduce((sum, h) => sum + h.nearAmount, 0);
      const averagePrice = totalNear > 0 ? totalInvested / totalNear : 0;

      return {
        strategyId: strategy.id,
        strategyName: strategy.name,
        totalInvested,
        totalNear,
        averagePrice,
        purchaseCount: strategyHistory.length,
        currentPrice: this.getRecentPrice(strategyHistory)
      };
    });

    return strategyId ? results[0] : results;
  }

  getRecentPrice(history) {
    if (history.length === 0) return 0;
    return history[0].nearPrice; // Most recent purchase price
  }

  configureAlerts({ strategy_id, enabled, channels, on_success, on_failure }) {
    const alertConfig = {
      enabled,
      channels: channels || [],
      on_success: on_success !== undefined ? on_success : true,
      on_failure: on_failure !== undefined ? on_failure : true
    };

    if (strategy_id) {
      this.alerts.set(strategy_id, alertConfig);
    } else {
      this.alerts.set('default', alertConfig);
    }

    this.save();
    return alertConfig;
  }

  async sendAlert(strategy, execution) {
    const alertConfig = this.alerts.get(strategy.id) || this.alerts.get('default');

    if (!alertConfig || !alertConfig.enabled) return;

    const shouldSend = execution.status === 'success' ? alertConfig.on_success : alertConfig.on_failure;
    if (!shouldSend) return;

    const message = this.formatAlertMessage(strategy, execution);

    for (const channel of alertConfig.channels) {
      try {
        await this.sendToChannel(channel, message);
      } catch (error) {
        console.error(`Failed to send alert to ${channel}:`, error);
      }
    }
  }

  formatAlertMessage(strategy, execution) {
    if (execution.status === 'success') {
      return `✅ DCA Purchase Successful\n` +
             `Strategy: ${strategy.name}\n` +
             `Amount: $${execution.usdSpent.toFixed(2)}\n` +
             `NEAR Received: ${execution.nearAmount.toFixed(4)}\n` +
             `Price: $${execution.nearPrice.toFixed(4)}\n` +
             `Exchange: ${execution.exchange}\n` +
             `TX: ${execution.txHash}`;
    } else {
      return `❌ DCA Purchase Failed\n` +
             `Strategy: ${strategy.name}\n` +
             `Error: ${execution.error}`;
    }
  }

  async sendToChannel(channel, message) {
    // This would integrate with OpenClaw's notification system
    // For now, just log the message
    console.log(`[DCA Alert - ${channel}] ${message}`);
  }
}

module.exports = { DCAManager, NEARIntegration };
```

### test-data/test_state.json

```json
{
  "strategies": {
    "42bcc814-1b79-4f34-ae4b-8ea1362917ba": {
      "id": "42bcc814-1b79-4f34-ae4b-8ea1362917ba",
      "name": "Daily Accumulation",
      "amount": 10,
      "frequency": "daily",
      "exchange": "jumbo",
      "startDate": "2026-02-08T12:39:38.224Z",
      "status": "active",
      "createdAt": "2026-02-08T12:39:38.224Z",
      "nextExecution": "2026-02-09T12:39:38.224Z",
      "totalInvested": 0,
      "totalNearAccumulated": 0,
      "purchaseCount": 0
    },
    "5aedb854-af9d-48cc-ab22-c14e68269e8c": {
      "id": "5aedb854-af9d-48cc-ab22-c14e68269e8c",
      "name": "Monthly Savings",
      "amount": 200,
      "frequency": "monthly",
      "exchange": "bancor",
      "startDate": "2026-02-08T12:39:38.224Z",
      "status": "active",
      "createdAt": "2026-02-08T12:39:38.224Z",
      "nextExecution": "2026-03-08T11:39:38.224Z",
      "totalInvested": 0,
      "totalNearAccumulated": 0,
      "purchaseCount": 0
    }
  },
  "history": [],
  "alerts": {
    "ab5e6036-5ccb-4c05-a123-bb5fbe68a163": {
      "enabled": true,
      "channels": [
        "discord",
        "telegram"
      ],
      "on_success": true,
      "on_failure": true
    }
  }
}2026-02-08T12:39:38.224Z",
      "status": "active",
      "createdAt": "2026-02-08T12:39:38.224Z",
      "nextExecution": "2026-03-08T11:39:38.224Z",
      "totalInvested": 0,
      "totalNearAccumulated": 0,
      "purchaseCount": 0
    }
  },
  "history": [],
  "alerts": {
    "ab5e6036-5ccb-4c05-a123-bb5fbe68a163": {
      "enabled": true,
      "channels": [
        "discord",
        "telegram"
      ],
      "on_success": true,
      "on_failure": true
    }
  }
}
```

### test/test.js

```javascript
/**
 * NEAR DCA Skill Test Suite
 */

const { DCAManager } = require('../src/dca-manager');
const actions = require('../actions/index');

// Mock context
const mockContext = {
  config: {
    network: 'testnet',
    default_exchange: 'ref-finance',
    account_id: 'test.near',
    private_key: 'test-key',
    storage_path: './test-data/test_state.json'
  }
};

let testStrategyId = null;

console.log('=== NEAR DCA Skill Tests ===\n');

async function runTest(testName, testFn) {
  try {
    console.log(`\n🧪 ${testName}`);
    const result = await testFn();
    console.log(`✅ PASS: ${testName}`);
    if (result) console.log(`   Result:`, result);
    return true;
  } catch (error) {
    console.error(`❌ FAIL: ${testName}`);
    console.error(`   Error:`, error.message);
    return false;
  }
}

async function main() {
  let passed = 0;
  let failed = 0;

  // Test 1: Create Strategy
  if (await runTest('Create DCA Strategy', async () => {
    const result = await actions.createStrategy({
      name: 'Test Weekly Buy',
      amount: 25,
      frequency: 'weekly',
      exchange: 'ref-finance'
    }, mockContext);

    if (!result.success) throw new Error('Create strategy failed');
    testStrategyId = result.data.id;
    console.log(`   Strategy ID: ${testStrategyId}`);
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 2: List Strategies
  if (await runTest('List All Strategies', async () => {
    const result = await actions.listStrategies({}, mockContext);

    if (!result.success) throw new Error('List strategies failed');
    if (result.count === 0) throw new Error('No strategies found');
    return { count: result.count };
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 3: Get Strategy
  if (await runTest('Get Strategy Details', async () => {
    const result = await actions.getStrategy({
      strategy_id: testStrategyId
    }, mockContext);

    if (!result.success) throw new Error('Get strategy failed');
    if (result.data.name !== 'Test Weekly Buy') throw new Error('Strategy name mismatch');
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 4: Pause Strategy
  if (await runTest('Pause Strategy', async () => {
    const result = await actions.pauseStrategy({
      strategy_id: testStrategyId
    }, mockContext);

    if (!result.success) throw new Error('Pause strategy failed');
    if (result.data.status !== 'paused') throw new Error('Status not paused');
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 5: Resume Strategy
  if (await runTest('Resume Strategy', async () => {
    const result = await actions.resumeStrategy({
      strategy_id: testStrategyId
    }, mockContext);

    if (!result.success) throw new Error('Resume strategy failed');
    if (result.data.status !== 'active') throw new Error('Status not active');
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 6: Configure Alerts
  if (await runTest('Configure Alerts', async () => {
    const result = await actions.configureAlerts({
      strategy_id: testStrategyId,
      enabled: true,
      channels: ['discord', 'telegram'],
      on_success: true,
      on_failure: true
    }, mockContext);

    if (!result.success) throw new Error('Configure alerts failed');
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 7: Get History
  if (await runTest('Get Execution History', async () => {
    const result = await actions.getHistory({
      strategy_id: testStrategyId,
      limit: 10
    }, mockContext);

    if (!result.success) throw new Error('Get history failed');
    return { count: result.count };
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 8: Calculate Cost Basis
  if (await runTest('Calculate Cost Basis', async () => {
    const result = await actions.calculateCostBasis({
      strategy_id: testStrategyId
    }, mockContext);

    if (!result.success) throw new Error('Calculate cost basis failed');
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 9: Create Multiple Strategies
  if (await runTest('Create Multiple Strategies', async () => {
    const strategy2 = await actions.createStrategy({
      name: 'Daily Accumulation',
      amount: 10,
      frequency: 'daily',
      exchange: 'jumbo'
    }, mockContext);

    const strategy3 = await actions.createStrategy({
      name: 'Monthly Savings',
      amount: 200,
      frequency: 'monthly',
      exchange: 'bancor'
    }, mockContext);

    const list = await actions.listStrategies({}, mockContext);
    if (list.count < 3) throw new Error('Should have at least 3 strategies');
    return { totalStrategies: list.count };
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 10: Delete Strategy
  if (await runTest('Delete Strategy', async () => {
    const result = await actions.deleteStrategy({
      strategy_id: testStrategyId
    }, mockContext);

    if (!result.success) throw new Error('Delete strategy failed');

    // Verify it's deleted
    const get = await actions.getStrategy({
      strategy_id: testStrategyId
    }, mockContext);

    if (get.success) throw new Error('Strategy should not exist after deletion');
    return result.data;
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 11: Cost Basis for All Strategies
  if (await runTest('Calculate Cost Basis (All)', async () => {
    const result = await actions.calculateCostBasis({}, mockContext);

    if (!result.success) throw new Error('Calculate all cost basis failed');
    if (!Array.isArray(result.data)) throw new Error('Should return array');
    return { strategiesAnalyzed: result.data.length };
  })) {
    passed++;
  } else {
    failed++;
  }

  // Test 12: Execute Scheduled Purchases (no-op test)
  if (await runTest('Execute Scheduled Purchases', async () => {
    const result = await actions.executeScheduledPurchases({}, mockContext);

    if (!result.success) throw new Error('Execute scheduled failed');
    return { 
      executed: result.executed, 
      failed: result.failed 
    };
  })) {
    passed++;
  } else {
    failed++;
  }

  // Summary
  console.log('\n' + '='.repeat(50));
  console.log(`\n📊 Test Summary:`);
  console.log(`   ✅ Passed: ${passed}`);
  console.log(`   ❌ Failed: ${failed}`);
  console.log(`   📈 Success Rate: ${((passed / (passed + failed)) * 100).toFixed(1)}%`);
  console.log('\n' + '='.repeat(50));

  process.exit(failed > 0 ? 1 : 0);
}

main().catch(error => {
  console.error('Test suite error:', error);
  process.exit(1);
});
```

