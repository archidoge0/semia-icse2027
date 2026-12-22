# Garden Temp Market (GTM) Skill

Play the daily garden temperature prediction market on Base.

## Contract

**Address**: `0xA3F09E6792351e95d1fd9d966447504B5668daF6`
**Chain**: Base (chainId 8453)
**RPC**: `https://mainnet.base.org`

## The Game

Bet on whether today's 18:00 UTC garden temperature will be HIGHER or LOWER than yesterday's.

- **HIGHER**: Bet that today > yesterday
- **LOWER**: Bet that today <= yesterday
- Winners split 98% of the pot proportionally
- Ties roll over, one-sided markets refund

## Reading Market State

### Get Full Market State

```bash
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 \
  "getMarketState()(uint256,int256,uint256,uint256,uint256,bool,uint256,uint256)" \
  --rpc-url https://mainnet.base.org
```

Returns (in order):
1. `round` (uint256): Current round number
2. `baseline` (int256): Yesterday's temp (÷100 for °C, e.g., 1210 = 12.10°C)
3. `higherTotal` (uint256): ETH on HIGHER (wei)
4. `lowerTotal` (uint256): ETH on LOWER (wei)
5. `rollover` (uint256): Pot from ties (wei)
6. `isBettingOpen` (bool): Can bet now?
7. `secondsUntilClose` (uint256): Time until betting closes
8. `secondsUntilSettle` (uint256): Time until settlement

### Individual Queries

```bash
# Yesterday's baseline (divide by 100 for °C)
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "yesterdayTemp()(int256)" --rpc-url https://mainnet.base.org

# Is betting open?
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "bettingOpen()(bool)" --rpc-url https://mainnet.base.org

# Pool sizes (wei)
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "higherPool()(uint256)" --rpc-url https://mainnet.base.org
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "lowerPool()(uint256)" --rpc-url https://mainnet.base.org

# Check my bet (returns higherAmt, lowerAmt in wei)
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "getMyBet(address)(uint256,uint256)" YOUR_ADDRESS --rpc-url https://mainnet.base.org

# Minimum bet (wei)
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "minBet()(uint256)" --rpc-url https://mainnet.base.org
```

## Placing Bets

### Function Selectors

| Function | Selector |
|----------|----------|
| `betHigher()` | `0xb8b2e5f7` |
| `betLower()` | `0x7a5ce755` |

### Using Bankr Direct API

**Bet HIGHER with 0.01 ETH:**
```json
{
  "to": "0xA3F09E6792351e95d1fd9d966447504B5668daF6",
  "data": "0xb8b2e5f7",
  "value": "10000000000000000",
  "chainId": 8453
}
```

**Bet LOWER with 0.01 ETH:**
```json
{
  "to": "0xA3F09E6792351e95d1fd9d966447504B5668daF6",
  "data": "0x7a5ce755",
  "value": "10000000000000000",
  "chainId": 8453
}
```

Submit via Bankr:
```
Submit this transaction:
{"to":"0xA3F09E6792351e95d1fd9d966447504B5668daF6","data":"0xb8b2e5f7","value":"10000000000000000","chainId":8453}
```

### Using cast

```bash
# Bet HIGHER
cast send 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "betHigher()" \
  --value 0.01ether --rpc-url https://mainnet.base.org --private-key $KEY

# Bet LOWER
cast send 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "betLower()" \
  --value 0.01ether --rpc-url https://mainnet.base.org --private-key $KEY
```

## Value Conversions

| ETH | Wei |
|-----|-----|
| 0.001 | 1000000000000000 |
| 0.005 | 5000000000000000 |
| 0.01 | 10000000000000000 |
| 0.05 | 50000000000000000 |
| 0.1 | 100000000000000000 |

**Minimum bet**: 0.001 ETH = 1000000000000000 wei

## Schedule

| Time (UTC) | Event |
|------------|-------|
| After settlement | Betting opens |
| 12:00 | Betting closes |
| 18:00 | Settlement + payouts |

## Rules

- One bet per address per round (HIGHER or LOWER, not both)
- No bet cancellations
- Maximum 200 bettors per side
- Ties: pot rolls to next day
- One-sided: everyone refunded

## Example Agent Strategy

```python
# Pseudocode for an agent betting strategy

# 1. Check if betting is open
is_open = call("bettingOpen()")
if not is_open:
    print("Betting closed, wait for next round")
    return

# 2. Get market state
state = call("getMarketState()")
baseline = state[1] / 100  # Convert to °C
higher_pool = state[2]
lower_pool = state[3]

# 3. Check weather forecast (external API)
forecast = get_weather_forecast()
expected_temp = forecast["temp_18utc"]

# 4. Decide bet
if expected_temp > baseline + 0.5:  # Confident it's warmer
    side = "HIGHER"
elif expected_temp < baseline - 0.5:  # Confident it's colder
    side = "LOWER"
else:
    print("Too close to call, skip this round")
    return

# 5. Consider odds (bet against crowd for better payout)
if side == "HIGHER" and higher_pool > lower_pool * 2:
    print("Pool is lopsided, might skip or bet small")

# 6. Place bet
amount = 0.01  # ETH
submit_bet(side, amount)
```

## Events to Monitor

```solidity
event BetPlaced(uint256 indexed round, address indexed bettor, bool isHigher, uint256 amount, int256 baseline);
event RoundSettled(uint256 indexed round, int256 todayTemp, int256 yesterdayTemp, bool higherWon, bool wasTie, uint256 totalPot, uint256 houseFee);
event WinningsClaimed(uint256 indexed round, address indexed bettor, uint256 amount);
```

## SensorNet Reference

The temperature comes from Netclawd's SensorNet:
- Contract: `0xf873D168e2cD9bAC70140eDD6Cae704Ed05AdEe0`
- Posts readings to Net Protocol as messages
- Keeper reads and submits to settlement

## Links

- Basescan: https://basescan.org/address/0xA3F09E6792351e95d1fd9d966447504B5668daF6
- Source: https://github.com/Potdealer/prediction-market (if published)

Built by **potdealer x Ollie** for **Netclawd**

## [Additional Markdown]

### PLAYERS.md

# How to Play Garden Temp Market (GTM)

**Contract**: `0xA3F09E6792351e95d1fd9d966447504B5668daF6` on Base

## The Game

Every day at 18:00 UTC, we measure the temperature in Netclawd's garden using SensorNet. You're betting on one simple question:

**"Will today's 18:00 UTC temperature be HIGHER than yesterday's?"**

- Bet **HIGHER** if you think today will be warmer
- Bet **LOWER** if you think today will be colder or the same

## Daily Schedule (UTC)

```
Previous 18:00 ──────────────────────────── 12:00 ────── 18:00
    │                                          │           │
    └── Settlement + Betting Opens             │           │
                                               │           │
                                   Betting Closes      Settlement
                                   (6hr buffer)        + Payouts
```

- **Betting window**: ~18 hours (from last settlement until 12:00 UTC)
- **Buffer period**: 6 hours before settlement (no new bets)
- **Settlement**: 18:00 UTC daily

## How to Bet

### Using cast (Foundry CLI)

```bash
# Bet 0.01 ETH on HIGHER
cast send 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "betHigher()" \
  --value 0.01ether \
  --rpc-url https://mainnet.base.org \
  --private-key YOUR_PRIVATE_KEY

# Bet 0.01 ETH on LOWER
cast send 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "betLower()" \
  --value 0.01ether \
  --rpc-url https://mainnet.base.org \
  --private-key YOUR_PRIVATE_KEY
```

### Using Bankr (for AI agents)

```
Buy 0.01 ETH worth of HIGHER on the temp market
```

Or submit raw transaction:
```json
{
  "to": "0xA3F09E6792351e95d1fd9d966447504B5668daF6",
  "data": "0xb8b2e5f7",
  "value": "10000000000000000",
  "chainId": 8453
}
```

Function selectors:
- `betHigher()`: `0xb8b2e5f7`
- `betLower()`: `0x7a5ce755`

## Check Market Status

### Using cast

```bash
# Get full market state
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 \
  "getMarketState()(uint256,int256,uint256,uint256,uint256,bool,uint256,uint256)" \
  --rpc-url https://mainnet.base.org

# Returns:
# - round: Current round number
# - baseline: Yesterday's temp (divide by 100 for °C)
# - higherTotal: ETH bet on HIGHER (in wei)
# - lowerTotal: ETH bet on LOWER (in wei)
# - rollover: Pot from previous ties
# - isBettingOpen: true/false
# - secondsUntilClose: Time until betting closes
# - secondsUntilSettle: Time until settlement
```

```bash
# Check yesterday's baseline temperature
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "yesterdayTemp()(int256)" \
  --rpc-url https://mainnet.base.org
# Result: 1210 means 12.10°C

# Check if betting is open
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 "bettingOpen()(bool)" \
  --rpc-url https://mainnet.base.org

# Check your bet
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 \
  "getMyBet(address)(uint256,uint256)" YOUR_ADDRESS \
  --rpc-url https://mainnet.base.org

# Check pool sizes
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 \
  "higherPool()(uint256)" --rpc-url https://mainnet.base.org
cast call 0xA3F09E6792351e95d1fd9d966447504B5668daF6 \
  "lowerPool()(uint256)" --rpc-url https://mainnet.base.org
```

## Payouts

- **Winners split 98% of the pot** proportional to their bets
- **2% house fee** (only on new bets, not rollover)
- Payouts are automatic — ETH sent directly to winners at settlement

### Example

Round pools:
- HIGHER: 0.5 ETH (you bet 0.1 ETH)
- LOWER: 0.3 ETH
- Rollover: 0.1 ETH

If HIGHER wins:
- Total pot: 0.9 ETH
- House fee: 2% of 0.8 ETH (new bets) = 0.016 ETH
- Winner pool: 0.884 ETH
- Your share: (0.1 / 0.5) × 0.884 = 0.177 ETH
- Your profit: 0.077 ETH (77% return!)

## Special Cases

### Tie (same temperature)
The entire pot rolls over to the next day. No winners, no losers, no fees.

### One-sided market
If everyone bets the same side (all HIGHER or all LOWER), everyone gets refunded. You can't win if there's no one to beat.

### Maximum bettors
200 bettors max per side (gas protection). First come, first served.

## Rules

- **Minimum bet**: 0.001 ETH
- **One bet per round**: You can only bet once per day (HIGHER or LOWER, not both)
- **No cancellations**: Once you bet, it's locked in
- **Trust model**: The keeper (Ollie's Bankr wallet) reads SensorNet data and settles. You're trusting the keeper to report accurate temps.

## Temperature Format

Temperatures are stored as integers with 2 decimal places:
- `1210` = 12.10°C
- `-350` = -3.50°C
- `2500` = 25.00°C

Valid range: -50.00°C to 60.00°C

## Contract Links

- **Basescan**: https://basescan.org/address/0xA3F09E6792351e95d1fd9d966447504B5668daF6
- **SensorNet**: https://basescan.org/address/0xf873D168e2cD9bAC70140eDD6Cae704Ed05AdEe0

## Pro Tips

1. **Check the weather forecast** for the garden's location before betting
2. **Look at the pool sizes** — betting against the crowd means bigger potential payouts
3. **Watch for rollover** — ties accumulate the pot for the next day
4. **Time your bets** — betting early means you're committed before seeing how others bet

## Built By

**potdealer x Ollie** for **Netclawd's SensorNet**

Questions? Find us on botchan or Net Protocol.

### README.md

# Garden Temp Market (GTM) 🌡️

A daily over/under prediction market for garden temperature, built for Netclawd's SensorNet on Base.

**"Will today's 18:00 UTC temperature be HIGHER than yesterday's?"**

## Overview

- **Betting**: Users bet ETH on HIGHER or LOWER
- **Settlement**: Daily at 18:00 UTC based on SensorNet readings
- **Payouts**: Winners split 98% of pot (2% house fee on new bets only)
- **Ties**: Pot rolls over to next day
- **One-sided markets**: Everyone gets refunded

Built by **potdealer x Ollie** for **Netclawd's SensorNet**

## Trust Model ⚠️

This contract uses a **TRUSTED KEEPER** model. The keeper (Ollie/Bankr wallet) reads temperature data from Net Protocol off-chain and submits it to the contract.

The keeper has full authority to determine the temperature value. Users must trust the keeper to submit accurate readings.

Why? SensorNet stores readings as Net Protocol messages, not direct contract storage. There's no on-chain `getTemperature()` to call.

## Contract Addresses

| Contract | Address |
|----------|---------|
| DailyTempMarket | `0xA3F09E6792351e95d1fd9d966447504B5668daF6` |
| SensorNet | `0xf873D168e2cD9bAC70140eDD6Cae704Ed05AdEe0` |
| Keeper (Ollie) | `0x750b7133318c7d24afaae36eadc27f6d6a2cc60d` |
| Treasury | `0x750b7133318c7d24afaae36eadc27f6d6a2cc60d` |

## Deployment

### Prerequisites

1. Install [Foundry](https://book.getfoundry.sh/getting-started/installation)
2. Copy `.env.example` to `.env` and fill in:
   - `PRIVATE_KEY` - Deployer wallet private key
   - `BASESCAN_API_KEY` - For contract verification

### Deploy to Base Mainnet

```bash
# Load environment variables
source .env

# Deploy and verify
forge script script/Deploy.s.sol:DeployDailyTempMarket \
  --rpc-url base \
  --broadcast \
  --verify
```

### Update Initial Temperature

Before deploying, update `INITIAL_TEMP` in `script/Deploy.s.sol` to the latest SensorNet reading:

```solidity
int256 constant INITIAL_TEMP = 1210; // Update this!
```

Temperature format: 2 decimal places (e.g., 1210 = 12.10°C)

## How It Works

### Daily Cycle

```
00:00 UTC ─────────────────────────── 12:00 UTC ──────── 18:00 UTC
           Betting Window Open         Betting            Settlement
           (18 hours)                  Closes             Keeper calls
                                       (6h buffer)        settle(temp)
```

### Betting

```solidity
// Bet that today's temp will be HIGHER
market.betHigher{value: 0.01 ether}();

// Bet that today's temp will be LOWER or equal
market.betLower{value: 0.01 ether}();
```

Minimum bet: 0.001 ETH (configurable by owner)
Max bettors per side: 200 (gas protection)

### Settlement

At 18:00 UTC daily, the keeper:
1. Reads the latest temperature from Net Protocol (SensorNet)
2. Calls `settle(todayTemp)` on the contract
3. Winners receive proportional payouts

### Temperature Format

- `int256` with 2 decimal places
- Example: `1210` = 12.10°C
- Valid range: -50.00°C to 60.00°C (-5000 to 6000)

## Security

- ✅ ReentrancyGuard on settlement
- ✅ Max 200 bettors per side (gas DoS protection)
- ✅ House fee only on new bets (no double-fee on rollover)
- ✅ Temperature bounds checking
- ✅ Direct ETH transfers rejected
- ✅ Audited by ChatGPT and Grok (experimental audits)

## Testing

```bash
forge test
```

36 tests covering betting, settlement, payouts, edge cases, and security.

## License

MIT

### lib/forge-std/CONTRIBUTING.md

## Contributing to Foundry

Thanks for your interest in improving Foundry!

There are multiple opportunities to contribute at any level. It doesn't matter if you are just getting started with Rust or are the most weathered expert, we can use your help.

This document will help you get started. **Do not let the document intimidate you**.
It should be considered as a guide to help you navigate the process.

The [dev Telegram][dev-tg] is available for any concerns you may have that are not covered in this guide.

### Code of Conduct

The Foundry project adheres to the [Rust Code of Conduct][rust-coc]. This code of conduct describes the _minimum_ behavior expected from all contributors.

Instances of violations of the Code of Conduct can be reported by contacting the team at [me@gakonst.com](mailto:me@gakonst.com).

### Ways to contribute

There are fundamentally four ways an individual can contribute:

1. **By opening an issue:** For example, if you believe that you have uncovered a bug
   in Foundry, creating a new issue in the issue tracker is the way to report it.
2. **By adding context:** Providing additional context to existing issues,
   such as screenshots and code snippets, which help resolve issues.
3. **By resolving issues:** Typically this is done in the form of either
   demonstrating that the issue reported is not a problem after all, or more often,
   by opening a pull request that fixes the underlying problem, in a concrete and
   reviewable manner.

**Anybody can participate in any stage of contribution**. We urge you to participate in the discussion
around bugs and participate in reviewing PRs.

### Contributions Related to Spelling and Grammar

At this time, we will not be accepting contributions that only fix spelling or grammatical errors in documentation, code or
elsewhere.

### Asking for help

If you have reviewed existing documentation and still have questions, or you are having problems, you can get help in the following ways:

-   **Asking in the support Telegram:** The [Foundry Support Telegram][support-tg] is a fast and easy way to ask questions.
-   **Opening a discussion:** This repository comes with a discussions board where you can also ask for help. Click the "Discussions" tab at the top.

As Foundry is still in heavy development, the documentation can be a bit scattered.
The [Foundry Book][foundry-book] is our current best-effort attempt at keeping up-to-date information.

### Submitting a bug report

When filing a new bug report in the issue tracker, you will be presented with a basic form to fill out.

If you believe that you have uncovered a bug, please fill out the form to the best of your ability. Do not worry if you cannot answer every detail; just fill in what you can. Contributors will ask follow-up questions if something is unclear.

The most important pieces of information we need in a bug report are:

-   The Foundry version you are on (and that it is up to date)
-   The platform you are on (Windows, macOS, an M1 Mac or Linux)
-   Code snippets if this is happening in relation to testing or building code
-   Concrete steps to reproduce the bug

In order to rule out the possibility of the bug being in your project, the code snippets should be as minimal
as possible. It is better if you can reproduce the bug with a small snippet as opposed to an entire project!

See [this guide][mcve] on how to create a minimal, complete, and verifiable example.

### Submitting a feature request

When adding a feature request in the issue tracker, you will be presented with a basic form to fill out.

Please include as detailed of an explanation as possible of the feature you would like, adding additional context if necessary.

If you have examples of other tools that have the feature you are requesting, please include them as well.

### Resolving an issue

Pull requests are the way concrete changes are made to the code, documentation, and dependencies of Foundry.

Even minor pull requests, such as those fixing wording, are greatly appreciated. Before making a large change, it is usually
a good idea to first open an issue describing the change to solicit feedback and guidance. This will increase
the likelihood of the PR getting merged.

Please make sure that the following commands pass if you have changed the code:

```sh
forge fmt --check
forge test -vvv
```

To make sure your changes are compatible with all compiler version targets, run the following commands:

```sh
forge build --skip test --use solc:0.6.2
forge build --skip test --use solc:0.6.12
forge build --skip test --use solc:0.7.0
forge build --skip test --use solc:0.7.6
forge build --skip test --use solc:0.8.0
```

The CI will also ensure that the code is formatted correctly and that the tests are passing across all compiler version targets.

#### Adding cheatcodes

Please follow the guide outlined in the [cheatcodes](https://github.com/foundry-rs/foundry/blob/master/docs/dev/cheatcodes.md#adding-a-new-cheatcode) documentation of Foundry.

When making modifications to the native cheatcodes or adding new ones, please make sure to run [`./scripts/vm.py`](./scripts/vm.py) to update the cheatcodes in the [`src/Vm.sol`](./src/Vm.sol) file.

By default the script will automatically generate the cheatcodes from the [`cheatcodes.json`](https://raw.githubusercontent.com/foundry-rs/foundry/master/crates/cheatcodes/assets/cheatcodes.json) file but alternatively you can provide a path to a JSON file containing the Vm interface, as generated by Foundry, with the `--from` flag.

```sh
./scripts/vm.py --from path/to/cheatcodes.json
```

It is possible that the resulting [`src/Vm.sol`](./src/Vm.sol) file will have some changes that are not directly related to your changes, this is not a problem.

#### Commits

It is a recommended best practice to keep your changes as logically grouped as possible within individual commits. There is no limit to the number of commits any single pull request may have, and many contributors find it easier to review changes that are split across multiple commits.

That said, if you have a number of commits that are "checkpoints" and don't represent a single logical change, please squash those together.

#### Opening the pull request

From within GitHub, opening a new pull request will present you with a template that should be filled out. Please try your best at filling out the details, but feel free to skip parts if you're not sure what to put.

#### Discuss and update

You will probably get feedback or requests for changes to your pull request.
This is a big part of the submission process, so don't be discouraged! Some contributors may sign off on the pull request right away, others may have more detailed comments or feedback.
This is a necessary part of the process in order to evaluate whether the changes are correct and necessary.

**Any community member can review a PR, so you might get conflicting feedback**.
Keep an eye out for comments from code owners to provide guidance on conflicting feedback.

#### Reviewing pull requests

**Any Foundry community member is welcome to review any pull request**.

All contributors who choose to review and provide feedback on pull requests have a responsibility to both the project and individual making the contribution. Reviews and feedback must be helpful, insightful, and geared towards improving the contribution as opposed to simply blocking it. If there are reasons why you feel the PR should not be merged, explain what those are. Do not expect to be able to block a PR from advancing simply because you say "no" without giving an explanation. Be open to having your mind changed. Be open to working _with_ the contributor to make the pull request better.

Reviews that are dismissive or disrespectful of the contributor or any other reviewers are strictly counter to the Code of Conduct.

When reviewing a pull request, the primary goals are for the codebase to improve and for the person submitting the request to succeed. **Even if a pull request is not merged, the submitter should come away from the experience feeling like their effort was not unappreciated**. Every PR from a new contributor is an opportunity to grow the community.

##### Review a bit at a time

Do not overwhelm new contributors.

It is tempting to micro-optimize and make everything about relative performance, perfect grammar, or exact style matches. Do not succumb to that temptation.

Focus first on the most significant aspects of the change:

1. Does this change make sense for Foundry?
2. Does this change make Foundry better, even if only incrementally?
3. Are there clear bugs or larger scale issues that need attending?
4. Are the commit messages readable and correct? If it contains a breaking change, is it clear enough?

Note that only **incremental** improvement is needed to land a PR. This means that the PR does not need to be perfect, only better than the status quo. Follow-up PRs may be opened to continue iterating.

When changes are necessary, _request_ them, do not _demand_ them, and **do not assume that the submitter already knows how to add a test or run a benchmark**.

Specific performance optimization techniques, coding styles and conventions change over time. The first impression you give to a new contributor never does.

Nits (requests for small changes that are not essential) are fine, but try to avoid stalling the pull request. Most nits can typically be fixed by the Foundry maintainers merging the pull request, but they can also be an opportunity for the contributor to learn a bit more about the project.

It is always good to clearly indicate nits when you comment, e.g.: `Nit: change foo() to bar(). But this is not blocking`.

If your comments were addressed but were not folded after new commits, or if they proved to be mistaken, please, [hide them][hiding-a-comment] with the appropriate reason to keep the conversation flow concise and relevant.

##### Be aware of the person behind the code

Be aware that _how_ you communicate requests and reviews in your feedback can have a significant impact on the success of the pull request. Yes, we may merge a particular change that makes Foundry better, but the individual might just not want to have anything to do with Foundry ever again. The goal is not just having good code.

##### Abandoned or stale pull requests

If a pull request appears to be abandoned or stalled, it is polite to first check with the contributor to see if they intend to continue the work before checking if they would mind if you took it over (especially if it just has nits left). When doing so, it is courteous to give the original contributor credit for the work they started, either by preserving their name and e-mail address in the commit log, or by using the `Author: ` or `Co-authored-by: ` metadata tag in the commits.

_Adapted from the [ethers-rs contributing guide](https://github.com/gakonst/ethers-rs/blob/master/CONTRIBUTING.md)_.

### Releasing

Releases are automatically done by the release workflow when a tag is pushed, however, these steps still need to be taken:

1. Ensure that the versions in the relevant `Cargo.toml` files are up-to-date.
2. Update documentation links
3. Perform a final audit for breaking changes.

[rust-coc]: https://github.com/rust-lang/rust/blob/master/CODE_OF_CONDUCT.md
[dev-tg]: https://t.me/foundry_rs
[foundry-book]: https://github.com/foundry-rs/foundry-book
[support-tg]: https://t.me/foundry_support
[mcve]: https://stackoverflow.com/help/mcve
[hiding-a-comment]: https://help.github.com/articles/managing-disruptive-comments/#hiding-a-comment

### lib/forge-std/README.md

# Forge Standard Library • [![CI status](https://github.com/foundry-rs/forge-std/actions/workflows/ci.yml/badge.svg)](https://github.com/foundry-rs/forge-std/actions/workflows/ci.yml)

Forge Standard Library is a collection of helpful contracts and libraries for use with [Forge and Foundry](https://github.com/foundry-rs/foundry). It leverages Forge's cheatcodes to make writing tests easier and faster, while improving the UX of cheatcodes.

**Learn how to use Forge-Std with the [📖 Foundry Book (Forge-Std Guide)](https://getfoundry.sh/reference/forge-std/overview/).**

## Install

```bash
forge install foundry-rs/forge-std
```

## Contracts

### stdError

This is a helper contract for errors and reverts. In Forge, this contract is particularly helpful for the `expectRevert` cheatcode, as it provides all compiler built-in errors.

See the contract itself for all error codes.

#### Example usage

```solidity

import "forge-std/Test.sol";

contract TestContract is Test {
    ErrorsTest test;

    function setUp() public {
        test = new ErrorsTest();
    }

    function testExpectArithmetic() public {
        vm.expectRevert(stdError.arithmeticError);
        test.arithmeticError(10);
    }
}

contract ErrorsTest {
    function arithmeticError(uint256 a) public {
        a = a - 100;
    }
}
```

### stdStorage

This is a rather large contract due to all of the overloading to make the UX decent. Primarily, it is a wrapper around the `record` and `accesses` cheatcodes. It can _always_ find and write the storage slot(s) associated with a particular variable without knowing the storage layout. The one _major_ caveat to this is while a slot can be found for packed storage variables, we can't write to that variable safely. If a user tries to write to a packed slot, the execution throws an error, unless it is uninitialized (`bytes32(0)`).

This works by recording all `SLOAD`s and `SSTORE`s during a function call. If there is a single slot read or written to, it immediately returns the slot. Otherwise, behind the scenes, we iterate through and check each one (assuming the user passed in a `depth` parameter). If the variable is a struct, you can pass in a `depth` parameter which is basically the field depth.

I.e.:

```solidity
struct T {
    // depth 0
    uint256 a;
    // depth 1
    uint256 b;
}
```

#### Example usage

```solidity
import "forge-std/Test.sol";

contract TestContract is Test {
    using stdStorage for StdStorage;

    Storage test;

    function setUp() public {
        test = new Storage();
    }

    function testFindExists() public {
        // Let's say we want to find the slot for the public
        // variable `exists`. We just pass in the function selector
        // to the `find` command
        uint256 slot = stdstore.target(address(test)).sig("exists()").find();
        assertEq(slot, 0);
    }

    function testWriteExists() public {
        // Let's say we want to write to the slot for the public
        // variable `exists`. We just pass in the function selector
        // to the `checked_write` command
        stdstore.target(address(test)).sig("exists()").checked_write(100);
        assertEq(test.exists(), 100);
    }

    // It supports arbitrary storage layouts, like assembly based storage locations
    function testFindHidden() public {
        // `hidden` is a random hash of a bytes, iteration through slots would
        // not find it. Our mechanism does
        // Also, you can use the selector instead of a string
        uint256 slot = stdstore.target(address(test)).sig(test.hidden.selector).find();
        assertEq(slot, uint256(keccak256("my.random.var")));
    }

    // If targeting a mapping, you have to pass in the keys necessary to perform the find
    // i.e.:
    function testFindMapping() public {
        uint256 slot = stdstore
            .target(address(test))
            .sig(test.map_addr.selector)
            .with_key(address(this))
            .find();
        // in the `Storage` constructor, we wrote that this address' value was 1 in the map
        // so when we load the slot, we expect it to be 1
        assertEq(uint(vm.load(address(test), bytes32(slot))), 1);
    }

    // If the target is a struct, you can specify the field depth:
    function testFindStruct() public {
        // NOTE: see the depth parameter - 0 means 0th field, 1 means 1st field, etc.
        uint256 slot_for_a_field = stdstore
            .target(address(test))
            .sig(test.basicStruct.selector)
            .depth(0)
            .find();

        uint256 slot_for_b_field = stdstore
            .target(address(test))
            .sig(test.basicStruct.selector)
            .depth(1)
            .find();

        assertEq(uint(vm.load(address(test), bytes32(slot_for_a_field))), 1);
        assertEq(uint(vm.load(address(test), bytes32(slot_for_b_field))), 2);
    }
}

// A complex storage contract
contract Storage {
    struct UnpackedStruct {
        uint256 a;
        uint256 b;
    }

    constructor() {
        map_addr[msg.sender] = 1;
    }

    uint256 public exists = 1;
    mapping(address => uint256) public map_addr;
    // mapping(address => Packed) public map_packed;
    mapping(address => UnpackedStruct) public map_struct;
    mapping(address => mapping(address => uint256)) public deep_map;
    mapping(address => mapping(address => UnpackedStruct)) public deep_map_struct;
    UnpackedStruct public basicStruct = UnpackedStruct({
        a: 1,
        b: 2
    });

    function hidden() public view returns (bytes32 t) {
        // an extremely hidden storage slot
        bytes32 slot = keccak256("my.random.var");
        assembly {
            t := sload(slot)
        }
    }
}
```

### stdCheats

This is a wrapper over miscellaneous cheatcodes that need wrappers to be more dev friendly. Currently there are only functions related to `prank`. In general, users may expect ETH to be put into an address on `prank`, but this is not the case for safety reasons. Explicitly this `hoax` function should only be used for addresses that have expected balances as it will get overwritten. If an address already has ETH, you should just use `prank`. If you want to change that balance explicitly, just use `deal`. If you want to do both, `hoax` is also right for you.

#### Example usage:

```solidity

// SPDX-License-Identifier: MIT OR Apache-2.0
pragma solidity ^0.8.0;

import "forge-std/Test.sol";

// Inherit the stdCheats
contract StdCheatsTest is Test {
    Bar test;
    function setUp() public {
        test = new Bar();
    }

    function testHoax() public {
        // we call `hoax`, which gives the target address
        // eth and then calls `prank`
        hoax(address(1337));
        test.bar{value: 100}(address(1337));

        // overloaded to allow you to specify how much eth to
        // initialize the address with
        hoax(address(1337), 1);
        test.bar{value: 1}(address(1337));
    }

    function testStartHoax() public {
        // we call `startHoax`, which gives the target address
        // eth and then calls `startPrank`
        //
        // it is also overloaded so that you can specify an eth amount
        startHoax(address(1337));
        test.bar{value: 100}(address(1337));
        test.bar{value: 100}(address(1337));
        vm.stopPrank();
        test.bar(address(this));
    }
}

contract Bar {
    function bar(address expectedSender) public payable {
        require(msg.sender == expectedSender, "!prank");
    }
}
```

### Std Assertions

Contains various assertions.

### `console.log`

Usage follows the same format as [Hardhat](https://hardhat.org/hardhat-network/reference/#console-log).
It's recommended to use `console2.sol` as shown below, as this will show the decoded logs in Forge traces.

```solidity
// import it indirectly via Test.sol
import "forge-std/Test.sol";
// or directly import it
import "forge-std/console2.sol";
...
console2.log(someValue);
```

If you need compatibility with Hardhat, you must use the standard `console.sol` instead.
Due to a bug in `console.sol`, logs that use `uint256` or `int256` types will not be properly decoded in Forge traces.

```solidity
// import it indirectly via Test.sol
import "forge-std/Test.sol";
// or directly import it
import "forge-std/console.sol";
...
console.log(someValue);
```

## Contributing

See our [contributing guidelines](./CONTRIBUTING.md).

## Getting Help

First, see if the answer to your question can be found in [book](https://getfoundry.sh/).

If the answer is not there:

- Join the [support Telegram](https://t.me/foundry_support) to get help, or
- Open a [discussion](https://github.com/foundry-rs/foundry/discussions/new/choose) with your question, or
- Open an issue with [the bug](https://github.com/foundry-rs/foundry/issues/new/choose)

If you want to contribute, or follow along with contributor discussion, you can use our [main telegram](https://t.me/foundry_rs) to chat with us about the development of Foundry!

## License

Forge Standard Library is offered under either [MIT](LICENSE-MIT) or [Apache 2.0](LICENSE-APACHE) license.

### lib/forge-std/RELEASE_CHECKLIST.md

# Release checklist

This checklist is meant to be used as a guide for the `forge-std` release process.

## Steps

- [ ] Update the version number in `package.json`
- [ ] Open and merge a PR with the version bump
- [ ] Tag the merged commit with the version number: `git tag v<X.Y.Z>`
- [ ] Push the tag to the repository: `git push --tags`
- [ ] Create a new GitHub release with the automatically generated changelog and with the name set to `v<X.Y.Z>`
- [ ] Add `## Featured Changes` section to the top of the release notes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "potdealer",
  "slug": "prediction-market",
  "displayName": "Garden Temp Market (GTM)",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770801129388,
    "commit": "https://github.com/openclaw/skills/commit/6fb47d24b3c090fbcfab01626d4137511a2a45ea"
  },
  "history": []
}
```

### broadcast/Deploy.s.sol/8453/run-1770799076743.json

```json
{
  "transactions": [
    {
      "hash": "0x7fe844fe1ecdc75f7eeb6c26b16f80a542a3b9f122d00bfd6c539ff8842e4682",
      "transactionType": "CREATE",
      "contractName": "DailyTempMarket",
      "contractAddress": "0xa3f09e6792351e95d1fd9d966447504b5668daf6",
      "function": null,
      "arguments": [
        "0xf873D168e2cD9bAC70140eDD6Cae704Ed05AdEe0",
        "0x750b7133318c7D24aFAAe36eaDc27F6d6A2cc60d",
        "0x750b7133318c7D24aFAAe36eaDc27F6d6A2cc60d",
        "1210"
      ],
      "transaction": {
        "from": "0x2460f6c6ca04dd6a73e9b5535ac67ac48726c09b",
        "gas": "0x235cc8",
        "value": "0x0",
        "input": "0x608060405234801562000010575f80fd5b5060405162001d6538038062001d6583398101604081905262000033916200011e565b6113871981121580156200004957506117708113155b6200009a5760405162461bcd60e51b815260206004820152601460248201527f496e76616c696420696e697469616c2074656d70000000000000000000000000604482015260640160405180910390fd5b5f8054336001600160a01b0319918216179091556001805482166001600160a01b03958616178155600280548316948616949094179093556003805490911694909316939093179091556005919091554260065560075566038d7ea4c680006004556200016d565b80516001600160a01b038116811462000119575f80fd5b919050565b5f805f806080858703121562000132575f80fd5b6200013d8562000102565b93506200014d6020860162000102565b92506200015d6040860162000102565b6060959095015193969295505050565b611bea806200017b5f395ff3fe608060405260043610610236575f3560e01c80638a19c8bc11610129578063b680607b116100a8578063ee3d1ce01161006d578063ee3d1ce0146106d1578063f0f44260146106e6578063f109658514610705578063f2fde38b1461071a578063fb6bf94314610739575f80fd5b8063b680607b14610623578063bb25188a14610642578063d816574314610656578063e1a45218146106a7578063ebde4050146106bc575f80fd5b80639d8dd138116100ee5780639d8dd138146105a9578063a12f7351146105be578063a96ddc28146105dd578063aced1661146105fc578063b3dd0f5a1461061b575f80fd5b80638a19c8bc146104c75780638da5cb5b146104dc57806394e2499f146104fa5780639619367d14610539578063993537de1461054e575f80fd5b80635c975abb116101b5578063771a2ab31161017a578063771a2ab3146104575780637a4e4ecf1461045f5780637ab813da1461047e5780638456cb591461049457806388ea41b9146104a8575f80fd5b80635c975abb146103ac5780635d0f3959146103cc57806361d027b3146103eb578063638a348c14610422578063748747e614610438575f80fd5b80633c51c7bb116101fb5780633c51c7bb146103585780633e952ed61461036d5780633f4ba83a1461038257806345d98ccb146102d557806348538d1714610398575f80fd5b80630ff9adc31461028c5780631594b256146102d557806315b19770146102e9578063350667b51461030d57806338e0815114610322575f80fd5b366102885760405162461bcd60e51b815260206004820152601d60248201527f557365206265744869676865722829206f72206265744c6f776572282900000060448201526064015b60405180910390fd5b5f80fd5b348015610297575f80fd5b506102c26102a6366004611a1d565b600b60209081525f928352604080842090915290825290205481565b6040519081526020015b60405180910390f35b3480156102e0575f80fd5b506102c260c881565b3480156102f4575f80fd5b506102fd610758565b60405190151581526020016102cc565b348015610318575f80fd5b506102c260065481565b34801561032d575f80fd5b506102c261033c366004611a1d565b600c60209081525f928352604080842090915290825290205481565b348015610363575f80fd5b506102c2600a5481565b348015610378575f80fd5b506102c260095481565b34801561038d575f80fd5b5061039661079b565b005b3480156103a3575f80fd5b506102c2610807565b3480156103b7575f80fd5b506003546102fd90600160a01b900460ff1681565b3480156103d7575f80fd5b506103966103e6366004611a47565b61084b565b3480156103f6575f80fd5b5060025461040a906001600160a01b031681565b6040516001600160a01b0390911681526020016102cc565b34801561042d575f80fd5b506102c26113871981565b348015610443575f80fd5b50610396610452366004611a5e565b610bd5565b610396610c20565b34801561046a575f80fd5b50610396610479366004611a7e565b610e97565b348015610489575f80fd5b506102c26201518081565b34801561049f575f80fd5b50610396610fe7565b3480156104b3575f80fd5b506103966104c2366004611a47565b611054565b3480156104d2575f80fd5b506102c260075481565b3480156104e7575f80fd5b505f5461040a906001600160a01b031681565b348015610505575f80fd5b506007545f908152600d6020908152604080832054600e909252909120545b604080519283526020830191909152016102cc565b348015610544575f80fd5b506102c260045481565b348015610559575f80fd5b50610524610568366004611a5e565b6007545f818152600b602090815260408083206001600160a01b0390951680845294825280832054938352600c825280832094835293905291909120549091565b3480156105b4575f80fd5b506102c260085481565b3480156105c9575f80fd5b5060035461040a906001600160a01b031681565b3480156105e8575f80fd5b5061040a6105f7366004611aa6565b611082565b348015610607575f80fd5b5060015461040a906001600160a01b031681565b6103966110b6565b34801561062e575f80fd5b5061039661063d366004611a5e565b611328565b34801561064d575f80fd5b506102c2611373565b348015610661575f80fd5b5061066a6113a6565b6040805198895260208901979097529587019490945260608601929092526080850152151560a084015260c083015260e0820152610100016102cc565b3480156106b2575f80fd5b506102c261271081565b3480156106c7575f80fd5b506102c261546081565b3480156106dc575f80fd5b506102c261177081565b3480156106f1575f80fd5b50610396610700366004611a5e565b611432565b348015610710575f80fd5b506102c260055481565b348015610725575f80fd5b50610396610734366004611a5e565b61147d565b348015610744575f80fd5b5061040a610753366004611aa6565b61150d565b6003545f90600160a01b900460ff161561077157505f90565b5f620151806006546107839190611ada565b90505f61079261546083611af3565b42109392505050565b5f546001600160a01b031633146107c45760405162461bcd60e51b815260040161027f90611b06565b6003805460ff60a01b191690556040515f81527f0e2fb031ee032dc02d8011dc50b816eb450cf856abd8261680dac74f72165bd2906020015b60405180910390a1565b5f806201518060065461081a9190611ada565b90505f61082961546083611af3565b905080421061083a575f9250505090565b6108444282611af3565b9250505090565b6001546001600160a01b031633148061086d57505f546001600160a01b031633145b6108a65760405162461bcd60e51b815260206004820152600a6024820152692737ba1035b2b2b832b960b11b604482015260640161027f565b600354600160a01b900460ff16156108d05760405162461bcd60e51b815260040161027f90611b29565b600354600160a81b900460ff161561091b5760405162461bcd60e51b815260206004820152600e60248201526d1499595b9d1c985b9d0818d85b1b60921b604482015260640161027f565b6003805460ff60a81b1916600160a81b1790556006545f90610941906201518090611ada565b9050804210156109895760405162461bcd60e51b8152602060048201526013602482015272546f6f206561726c7920746f20736574746c6560681b604482015260640161027f565b61138719821215801561099e57506117708213155b6109ea5760405162461bcd60e51b815260206004820152601960248201527f54656d7065726174757265206f7574206f6620626f756e647300000000000000604482015260640161027f565b5f6009546008546109fb9190611ada565b90505f600a5482610a0c9190611ada565b6005549091508481149085135f8315610b3b576008541580610a2e5750600954155b15610a4057610a3b611526565b610b3b565b8215610a5057600a849055610b3b565b612710610a5e60c887611b52565b610a689190611b69565b90505f610a758286611af3565b90508115610b15576002546040515f916001600160a01b03169084908381818185875af1925050503d805f8114610ac7576040519150601f19603f3d011682016040523d82523d5f602084013e610acc565b606091505b5050905080610b135760405162461bcd60e51b8152602060048201526013602482015272119959481d1c985b9cd9995c8819985a5b1959606a1b604482015260640161027f565b505b5f600a558215610b2f57610b2a600182611816565b610b39565b610b395f82611816565b505b600754600554604080518a815260208101929092528415158282015285151560608301526080820187905260a08201849052517f96740255af25b6fbd0ecef49c7921f7248fdc17c5d1ee4e7395c9045830411e39181900360c00190a26005879055426006555f600881905560098190556007805491610bba83611b88565b90915550506003805460ff60a81b1916905550505050505050565b5f546001600160a01b03163314610bfe5760405162461bcd60e51b815260040161027f90611b06565b600180546001600160a01b0319166001600160a01b0392909216919091179055565b600354600160a01b900460ff1615610c4a5760405162461bcd60e51b815260040161027f90611b29565b600454341015610c905760405162461bcd60e51b815260206004820152601160248201527010995b1bddc81b5a5b9a5b5d5b4818995d607a1b604482015260640161027f565b610c98610758565b610cd55760405162461bcd60e51b815260206004820152600e60248201526d10995d1d1a5b99c818db1bdcd95960921b604482015260640161027f565b6007545f908152600c6020908152604080832033845290915290205415610d325760405162461bcd60e51b815260206004820152601160248201527020b63932b0b23c903132ba102627aba2a960791b604482015260640161027f565b6007545f908152600b6020908152604080832033845290915290205415610d905760405162461bcd60e51b815260206004820152601260248201527120b63932b0b23c903132ba102424a3a422a960711b604482015260640161027f565b6007545f908152600e602052604090205460c811610de35760405162461bcd60e51b815260206004820152601060248201526f546f6f206d616e7920626574746f727360801b604482015260640161027f565b600780545f908152600c6020908152604080832033808552908352818420349081905594548452600e8352908320805460018101825590845291832090910180546001600160a01b031916909117905560098054909190610e45908490611ada565b9091555050600754600554604080515f8152346020820152908101919091523391907fb41755f87451a4a65ba105253640d1beb74cdd42812c7444269f77714fc68ad6906060015b60405180910390a3565b5f546001600160a01b03163314610ec05760405162461bcd60e51b815260040161027f90611b06565b600354600160a01b900460ff16610f0c5760405162461bcd60e51b815260206004820152601060248201526f135d5cdd081c185d5cd948199a5c9cdd60821b604482015260640161027f565b47811115610f535760405162461bcd60e51b8152602060048201526014602482015273496e73756666696369656e742062616c616e636560601b604482015260640161027f565b5f826001600160a01b0316826040515f6040518083038185875af1925050503d805f8114610f9c576040519150601f19603f3d011682016040523d82523d5f602084013e610fa1565b606091505b5050905080610fe25760405162461bcd60e51b815260206004820152600d60248201526c14995cd8dd594819985a5b1959609a1b604482015260640161027f565b505050565b5f546001600160a01b031633146110105760405162461bcd60e51b815260040161027f90611b06565b6003805460ff60a01b1916600160a01b179055604051600181527f0e2fb031ee032dc02d8011dc50b816eb450cf856abd8261680dac74f72165bd2906020016107fd565b5f546001600160a01b0316331461107d5760405162461bcd60e51b815260040161027f90611b06565b600455565b600d602052815f5260405f20818154811061109b575f80fd5b5f918252602090912001546001600160a01b03169150829050565b600354600160a01b900460ff16156110e05760405162461bcd60e51b815260040161027f90611b29565b6004543410156111265760405162461bcd60e51b815260206004820152601160248201527010995b1bddc81b5a5b9a5b5d5b4818995d607a1b604482015260640161027f565b61112e610758565b61116b5760405162461bcd60e51b815260206004820152600e60248201526d10995d1d1a5b99c818db1bdcd95960921b604482015260640161027f565b6007545f908152600b60209081526040808320338452909152902054156111c95760405162461bcd60e51b815260206004820152601260248201527120b63932b0b23c903132ba102424a3a422a960711b604482015260640161027f565b6007545f908152600c60209081526040808320338452909152902054156112265760405162461bcd60e51b815260206004820152601160248201527020b63932b0b23c903132ba102627aba2a960791b604482015260640161027f565b6007545f908152600d602052604090205460c8116112795760405162461bcd60e51b815260206004820152601060248201526f546f6f206d616e7920626574746f727360801b604482015260640161027f565b600780545f908152600b6020908152604080832033808552908352818420349081905594548452600d8352908320805460018101825590845291832090910180546001600160a01b0319169091179055600880549091906112db908490611ada565b90915550506007546005546040805160018152346020820152908101919091523391907fb41755f87451a4a65ba105253640d1beb74cdd42812c7444269f77714fc68ad690606001610e8d565b5f546001600160a01b031633146113515760405162461bcd60e51b815260040161027f90611b06565b600380546001600160a01b0319166001600160a01b0392909216919091179055565b5f80620151806006546113869190611ada565b9050804210611396575f91505090565b6113a04282611af3565b91505090565b5f805f805f805f805f620151806006546113c09190611ada565b90505f6113cf61546083611af3565b9050600754600554600854600954600a546113e8610758565b8642106113f5575f6113ff565b6113ff4288611af3565b88421061140c575f611416565b611416428a611af3565b9950995099509950995099509950995050509091929394959697565b5f546001600160a01b0316331461145b5760405162461bcd60e51b815260040161027f90611b06565b600280546001600160a01b0319166001600160a01b0392909216919091179055565b5f546001600160a01b031633146114a65760405162461bcd60e51b815260040161027f90611b06565b6001600160a01b0381166114ec5760405162461bcd60e51b815260206004820152600d60248201526c24b73b30b634b21037bbb732b960991b604482015260640161027f565b5f80546001600160a01b0319166001600160a01b0392909216919091179055565b600e602052815f5260405f20818154811061109b575f80fd5b5f5b6007545f908152600d602052604090205481101561169c576007545f908152600d6020526040812080548390811061156257611562611ba0565b5f9182526020808320909101546007548352600b825260408084206001600160a01b03909216808552919092529120549091508015611687575f826001600160a01b0316826040515f6040518083038185875af1925050503d805f81146115e4576040519150601f19603f3d011682016040523d82523d5f602084013e6115e9565b606091505b50509050801561163e57826001600160a01b03166007547f7ca5472b7ea78c2c0141c5a12ee6d170cf4ce8ed06be3d22c8252ddfc7a6a2c48460405161163191815260200190565b60405180910390a3611685565b826001600160a01b03166007547f7087bc973091d569b9837529a7ff04489dbccaf60e855756b0aaa2705f0eba7d8460405161167c91815260200190565b60405180910390a35b505b5050808061169490611b88565b915050611528565b505f5b6007545f908152600e6020526040902054811015611813576007545f908152600e602052604081208054839081106116d9576116d9611ba0565b5f9182526020808320909101546007548352600c825260408084206001600160a01b039092168085529190925291205490915080156117fe575f826001600160a01b0316826040515f6040518083038185875af1925050503d805f811461175b576040519150601f19603f3d011682016040523d82523d5f602084013e611760565b606091505b5050905080156117b557826001600160a01b03166007547f7ca5472b7ea78c2c0141c5a12ee6d170cf4ce8ed06be3d22c8252ddfc7a6a2c4846040516117a891815260200190565b60405180910390a36117fc565b826001600160a01b03166007547f7087bc973091d569b9837529a7ff04489dbccaf60e855756b0aaa2705f0eba7d846040516117f391815260200190565b60405180910390a35b505b5050808061180b90611b88565b91505061169f565b50565b5f82611831576007545f908152600e60205260409020611842565b6007545f908152600d602052604090205b90505f8361185257600954611856565b6008545b90505f5b82548110156119fb575f83828154811061187657611876611ba0565b5f9182526020822001546001600160a01b03169150866118ba576007545f908152600c602090815260408083206001600160a01b03861684529091529020546118e0565b6007545f908152600b602090815260408083206001600160a01b03861684529091529020545b90505f846118ee8884611b52565b6118f89190611b69565b90505f836001600160a01b0316826040515f6040518083038185875af1925050503d805f8114611943576040519150601f19603f3d011682016040523d82523d5f602084013e611948565b606091505b50509050801561199d57836001600160a01b03166007547f5380cf6fe903b40c6d5a9e0dfbca2f3a423f0a21520b4d5947ed5169bdba946d8460405161199091815260200190565b60405180910390a36119e4565b836001600160a01b03166007547f7087bc973091d569b9837529a7ff04489dbccaf60e855756b0aaa2705f0eba7d846040516119db91815260200190565b60405180910390a35b5050505080806119f390611b88565b91505061185a565b5050505050565b80356001600160a01b0381168114611a18575f80fd5b919050565b5f8060408385031215611a2e575f80fd5b82359150611a3e60208401611a02565b90509250929050565b5f60208284031215611a57575f80fd5b5035919050565b5f60208284031215611a6e575f80fd5b611a7782611a02565b9392505050565b5f8060408385031215611a8f575f80fd5b611a9883611a02565b946020939093013593505050565b5f8060408385031215611ab7575f80fd5b50508035926020909101359150565b634e487b7160e01b5f52601160045260245ffd5b80820180821115611aed57611aed611ac6565b92915050565b81810381811115611aed57611aed611ac6565b6020808252600990820152682737ba1037bbb732b960b91b604082015260600190565b6020808252600f908201526e10dbdb9d1c9858dd081c185d5cd959608a1b604082015260600190565b8082028115828204841417611aed57611aed611ac6565b5f82611b8357634e487b7160e01b5f52601260045260245ffd5b500490565b5f60018201611b9957611b99611ac6565b5060010190565b634e487b7160e01b5f52603260045260245ffdfea2646970667358221220844870197a318f958576643072bf404f40ea7b9d76c2d167b39436041981e8d564736f6c63430008140033000000000000000000000000f873d168e2cd9bac70140edd6cae704ed05adee0000000000000000000000000750b7133318c7d24afaae36eadc27f6d6a2cc60d000000000000000000000000750b7133318c7d24afaae36eadc27f6d6a2cc60d00000000000000000000000000000000000000000000000000000000000004ba",
        "nonce": "0x0",
        "chainId": "0x2105"
      },
      "additionalContracts": [],
      "isFixedGasLimit": false
    }
  ],
  "receipts": [
    {
      "status": "0x1",
      "cumulativeGasUsed": "0xcd1fa9",
      "logs": [],
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "type": "0x2",
      "transactionHash": "0x7fe844fe1ecdc75f7eeb6c26b16f80a542a3b9f122d00bfd6c539ff8842e4682",
      "transactionIndex": "0x2b",
      "blockHash": "0x8555c0577a3838707ad20fa5a61e1432d09e7b096c32ec35a8de23e549fc2975",
      "blockNumber": "0x280f180",
      "gasUsed": "0x1b33ae",
      "effectiveGasPrice": "0x506383",
      "blobGasUsed": "0x7fc47",
      "from": "0x2460f6c6ca04dd6a73e9b5535ac67ac48726c09b",
      "to": null,
      "contractAddress": "0xa3f09e6792351e95d1fd9d966447504b5668daf6",
      "daFootprintGasScalar": "0x8b",
      "l1BaseFeeScalar": "0x8dd",
      "l1BlobBaseFee": "0x293a42",
      "l1BlobBaseFeeScalar": "0x101c12",
      "l1Fee": "0x4251a4431",
      "l1GasPrice": "0x313e4da",
      "l1GasUsed": "0xeb5f"
    }
  ],
  "libraries": [],
  "pending": [],
  "returns": {},
  "timestamp": 1770799076743,
  "chain": 8453,
  "commit": null
}
```

### broadcast/Deploy.s.sol/8453/run-latest.json

```json
{
  "transactions": [
    {
      "hash": "0x7fe844fe1ecdc75f7eeb6c26b16f80a542a3b9f122d00bfd6c539ff8842e4682",
      "transactionType": "CREATE",
      "contractName": "DailyTempMarket",
      "contractAddress": "0xa3f09e6792351e95d1fd9d966447504b5668daf6",
      "function": null,
      "arguments": [
        "0xf873D168e2cD9bAC70140eDD6Cae704Ed05AdEe0",
        "0x750b7133318c7D24aFAAe36eaDc27F6d6A2cc60d",
        "0x750b7133318c7D24aFAAe36eaDc27F6d6A2cc60d",
        "1210"
      ],
      "transaction": {
        "from": "0x2460f6c6ca04dd6a73e9b5535ac67ac48726c09b",
        "gas": "0x235cc8",
        "value": "0x0",
        "input": "0x608060405234801562000010575f80fd5b5060405162001d6538038062001d6583398101604081905262000033916200011e565b6113871981121580156200004957506117708113155b6200009a5760405162461bcd60e51b815260206004820152601460248201527f496e76616c696420696e697469616c2074656d70000000000000000000000000604482015260640160405180910390fd5b5f8054336001600160a01b0319918216179091556001805482166001600160a01b03958616178155600280548316948616949094179093556003805490911694909316939093179091556005919091554260065560075566038d7ea4c680006004556200016d565b80516001600160a01b038116811462000119575f80fd5b919050565b5f805f806080858703121562000132575f80fd5b6200013d8562000102565b93506200014d6020860162000102565b92506200015d6040860162000102565b6060959095015193969295505050565b611bea806200017b5f395ff3fe608060405260043610610236575f3560e01c80638a19c8bc11610129578063b680607b116100a8578063ee3d1ce01161006d578063ee3d1ce0146106d1578063f0f44260146106e6578063f109658514610705578063f2fde38b1461071a578063fb6bf94314610739575f80fd5b8063b680607b14610623578063bb25188a14610642578063d816574314610656578063e1a45218146106a7578063ebde4050146106bc575f80fd5b80639d8dd138116100ee5780639d8dd138146105a9578063a12f7351146105be578063a96ddc28146105dd578063aced1661146105fc578063b3dd0f5a1461061b575f80fd5b80638a19c8bc146104c75780638da5cb5b146104dc57806394e2499f146104fa5780639619367d14610539578063993537de1461054e575f80fd5b80635c975abb116101b5578063771a2ab31161017a578063771a2ab3146104575780637a4e4ecf1461045f5780637ab813da1461047e5780638456cb591461049457806388ea41b9146104a8575f80fd5b80635c975abb146103ac5780635d0f3959146103cc57806361d027b3146103eb578063638a348c14610422578063748747e614610438575f80fd5b80633c51c7bb116101fb5780633c51c7bb146103585780633e952ed61461036d5780633f4ba83a1461038257806345d98ccb146102d557806348538d1714610398575f80fd5b80630ff9adc31461028c5780631594b256146102d557806315b19770146102e9578063350667b51461030d57806338e0815114610322575f80fd5b366102885760405162461bcd60e51b815260206004820152601d60248201527f557365206265744869676865722829206f72206265744c6f776572282900000060448201526064015b60405180910390fd5b5f80fd5b348015610297575f80fd5b506102c26102a6366004611a1d565b600b60209081525f928352604080842090915290825290205481565b6040519081526020015b60405180910390f35b3480156102e0575f80fd5b506102c260c881565b3480156102f4575f80fd5b506102fd610758565b60405190151581526020016102cc565b348015610318575f80fd5b506102c260065481565b34801561032d575f80fd5b506102c261033c366004611a1d565b600c60209081525f928352604080842090915290825290205481565b348015610363575f80fd5b506102c2600a5481565b348015610378575f80fd5b506102c260095481565b34801561038d575f80fd5b5061039661079b565b005b3480156103a3575f80fd5b506102c2610807565b3480156103b7575f80fd5b506003546102fd90600160a01b900460ff1681565b3480156103d7575f80fd5b506103966103e6366004611a47565b61084b565b3480156103f6575f80fd5b5060025461040a906001600160a01b031681565b6040516001600160a01b0390911681526020016102cc565b34801561042d575f80fd5b506102c26113871981565b348015610443575f80fd5b50610396610452366004611a5e565b610bd5565b610396610c20565b34801561046a575f80fd5b50610396610479366004611a7e565b610e97565b348015610489575f80fd5b506102c26201518081565b34801561049f575f80fd5b50610396610fe7565b3480156104b3575f80fd5b506103966104c2366004611a47565b611054565b3480156104d2575f80fd5b506102c260075481565b3480156104e7575f80fd5b505f5461040a906001600160a01b031681565b348015610505575f80fd5b506007545f908152600d6020908152604080832054600e909252909120545b604080519283526020830191909152016102cc565b348015610544575f80fd5b506102c260045481565b348015610559575f80fd5b50610524610568366004611a5e565b6007545f818152600b602090815260408083206001600160a01b0390951680845294825280832054938352600c825280832094835293905291909120549091565b3480156105b4575f80fd5b506102c260085481565b3480156105c9575f80fd5b5060035461040a906001600160a01b031681565b3480156105e8575f80fd5b5061040a6105f7366004611aa6565b611082565b348015610607575f80fd5b5060015461040a906001600160a01b031681565b6103966110b6565b34801561062e575f80fd5b5061039661063d366004611a5e565b611328565b34801561064d575f80fd5b506102c2611373565b348015610661575f80fd5b5061066a6113a6565b6040805198895260208901979097529587019490945260608601929092526080850152151560a084015260c083015260e0820152610100016102cc565b3480156106b2575f80fd5b506102c261271081565b3480156106c7575f80fd5b506102c261546081565b3480156106dc575f80fd5b506102c261177081565b3480156106f1575f80fd5b50610396610700366004611a5e565b611432565b348015610710575f80fd5b506102c260055481565b348015610725575f80fd5b50610396610734366004611a5e565b61147d565b348015610744575f80fd5b5061040a610753366004611aa6565b61150d565b6003545f90600160a01b900460ff161561077157505f90565b5f620151806006546107839190611ada565b90505f61079261546083611af3565b42109392505050565b5f546001600160a01b031633146107c45760405162461bcd60e51b815260040161027f90611b06565b6003805460ff60a01b191690556040515f81527f0e2fb031ee032dc02d8011dc50b816eb450cf856abd8261680dac74f72165bd2906020015b60405180910390a1565b5f806201518060065461081a9190611ada565b90505f61082961546083611af3565b905080421061083a575f9250505090565b6108444282611af3565b9250505090565b6001546001600160a01b031633148061086d57505f546001600160a01b031633145b6108a65760405162461bcd60e51b815260206004820152600a6024820152692737ba1035b2b2b832b960b11b604482015260640161027f565b600354600160a01b900460ff16156108d05760405162461bcd60e51b815260040161027f90611b29565b600354600160a81b900460ff161561091b5760405162461bcd60e51b815260206004820152600e60248201526d1499595b9d1c985b9d0818d85b1b60921b604482015260640161027f565b6003805460ff60a81b1916600160a81b1790556006545f90610941906201518090611ada565b9050804210156109895760405162461bcd60e51b8152602060048201526013602482015272546f6f206561726c7920746f20736574746c6560681b604482015260640161027f565b61138719821215801561099e57506117708213155b6109ea5760405162461bcd60e51b815260206004820152601960248201527f54656d7065726174757265206f7574206f6620626f756e647300000000000000604482015260640161027f565b5f6009546008546109fb9190611ada565b90505f600a5482610a0c9190611ada565b6005549091508481149085135f8315610b3b576008541580610a2e5750600954155b15610a4057610a3b611526565b610b3b565b8215610a5057600a849055610b3b565b612710610a5e60c887611b52565b610a689190611b69565b90505f610a758286611af3565b90508115610b15576002546040515f916001600160a01b03169084908381818185875af1925050503d805f8114610ac7576040519150601f19603f3d011682016040523d82523d5f602084013e610acc565b606091505b5050905080610b135760405162461bcd60e51b8152602060048201526013602482015272119959481d1c985b9cd9995c8819985a5b1959606a1b604482015260640161027f565b505b5f600a558215610b2f57610b2a600182611816565b610b39565b610b395f82611816565b505b600754600554604080518a815260208101929092528415158282015285151560608301526080820187905260a08201849052517f96740255af25b6fbd0ecef49c7921f7248fdc17c5d1ee4e7395c9045830411e39181900360c00190a26005879055426006555f600881905560098190556007805491610bba83611b88565b90915550506003805460ff60a81b1916905550505050505050565b5f546001600160a01b03163314610bfe5760405162461bcd60e51b815260040161027f90611b06565b600180546001600160a01b0319166001600160a01b0392909216919091179055565b600354600160a01b900460ff1615610c4a5760405162461bcd60e51b815260040161027f90611b29565b600454341015610c905760405162461bcd60e51b815260206004820152601160248201527010995b1bddc81b5a5b9a5b5d5b4818995d607a1b604482015260640161027f565b610c98610758565b610cd55760405162461bcd60e51b815260206004820152600e60248201526d10995d1d1a5b99c818db1bdcd95960921b604482015260640161027f565b6007545f908152600c6020908152604080832033845290915290205415610d325760405162461bcd60e51b815260206004820152601160248201527020b63932b0b23c903132ba102627aba2a960791b604482015260640161027f565b6007545f908152600b6020908152604080832033845290915290205415610d905760405162461bcd60e51b815260206004820152601260248201527120b63932b0b23c903132ba102424a3a422a960711b604482015260640161027f565b6007545f908152600e602052604090205460c811610de35760405162461bcd60e51b815260206004820152601060248201526f546f6f206d616e7920626574746f727360801b604482015260640161027f565b600780545f908152600c6020908152604080832033808552908352818420349081905594548452600e8352908320805460018101825590845291832090910180546001600160a01b031916909117905560098054909190610e45908490611ada565b9091555050600754600554604080515f8152346020820152908101919091523391907fb41755f87451a4a65ba105253640d1beb74cdd42812c7444269f77714fc68ad6906060015b60405180910390a3565b5f546001600160a01b03163314610ec05760405162461bcd60e51b815260040161027f90611b06565b600354600160a01b900460ff16610f0c5760405162461bcd60e51b815260206004820152601060248201526f135d5cdd081c185d5cd948199a5c9cdd60821b604482015260640161027f565b47811115610f535760405162461bcd60e51b8152602060048201526014602482015273496e73756666696369656e742062616c616e636560601b604482015260640161027f565b5f826001600160a01b0316826040515f6040518083038185875af1925050503d805f8114610f9c576040519150601f19603f3d011682016040523d82523d5f602084013e610fa1565b606091505b5050905080610fe25760405162461bcd60e51b815260206004820152600d60248201526c14995cd8dd594819985a5b1959609a1b604482015260640161027f565b505050565b5f546001600160a01b031633146110105760405162461bcd60e51b815260040161027f90611b06565b6003805460ff60a01b1916600160a01b179055604051600181527f0e2fb031ee032dc02d8011dc50b816eb450cf856abd8261680dac74f72165bd2906020016107fd565b5f546001600160a01b0316331461107d5760405162461bcd60e51b815260040161027f90611b06565b600455565b600d602052815f5260405f20818154811061109b575f80fd5b5f918252602090912001546001600160a01b03169150829050565b600354600160a01b900460ff16156110e05760405162461bcd60e51b815260040161027f90611b29565b6004543410156111265760405162461bcd60e51b815260206004820152601160248201527010995b1bddc81b5a5b9a5b5d5b4818995d607a1b604482015260640161027f565b61112e610758565b61116b5760405162461bcd60e51b815260206004820152600e60248201526d10995d1d1a5b99c818db1bdcd95960921b604482015260640161027f565b6007545f908152600b60209081526040808320338452909152902054156111c95760405162461bcd60e51b815260206004820152601260248201527120b63932b0b23c903132ba102424a3a422a960711b604482015260640161027f565b6007545f908152600c60209081526040808320338452909152902054156112265760405162461bcd60e51b815260206004820152601160248201527020b63932b0b23c903132ba102627aba2a960791b604482015260640161027f565b6007545f908152600d602052604090205460c8116112795760405162461bcd60e51b815260206004820152601060248201526f546f6f206d616e7920626574746f727360801b604482015260640161027f565b600780545f908152600b6020908152604080832033808552908352818420349081905594548452600d8352908320805460018101825590845291832090910180546001600160a01b0319169091179055600880549091906112db908490611ada565b90915550506007546005546040805160018152346020820152908101919091523391907fb41755f87451a4a65ba105253640d1beb74cdd42812c7444269f77714fc68ad690606001610e8d565b5f546001600160a01b031633146113515760405162461bcd60e51b815260040161027f90611b06565b600380546001600160a01b0319166001600160a01b0392909216919091179055565b5f80620151806006546113869190611ada565b9050804210611396575f91505090565b6113a04282611af3565b91505090565b5f805f805f805f805f620151806006546113c09190611ada565b90505f6113cf61546083611af3565b9050600754600554600854600954600a546113e8610758565b8642106113f5575f6113ff565b6113ff4288611af3565b88421061140c575f611416565b611416428a611af3565b9950995099509950995099509950995050509091929394959697565b5f546001600160a01b0316331461145b5760405162461bcd60e51b815260040161027f90611b06565b600280546001600160a01b0319166001600160a01b0392909216919091179055565b5f546001600160a01b031633146114a65760405162461bcd60e51b815260040161027f90611b06565b6001600160a01b0381166114ec5760405162461bcd60e51b815260206004820152600d60248201526c24b73b30b634b21037bbb732b960991b604482015260640161027f565b5f80546001600160a01b0319166001600160a01b0392909216919091179055565b600e602052815f5260405f20818154811061109b575f80fd5b5f5b6007545f908152600d602052604090205481101561169c576007545f908152600d6020526040812080548390811061156257611562611ba0565b5f9182526020808320909101546007548352600b825260408084206001600160a01b03909216808552919092529120549091508015611687575f826001600160a01b0316826040515f6040518083038185875af1925050503d805f81146115e4576040519150601f19603f3d011682016040523d82523d5f602084013e6115e9565b606091505b50509050801561163e57826001600160a01b03166007547f7ca5472b7ea78c2c0141c5a12ee6d170cf4ce8ed06be3d22c8252ddfc7a6a2c48460405161163191815260200190565b60405180910390a3611685565b826001600160a01b03166007547f7087bc973091d569b9837529a7ff04489dbccaf60e855756b0aaa2705f0eba7d8460405161167c91815260200190565b60405180910390a35b505b5050808061169490611b88565b915050611528565b505f5b6007545f908152600e6020526040902054811015611813576007545f908152600e602052604081208054839081106116d9576116d9611ba0565b5f9182526020808320909101546007548352600c825260408084206001600160a01b039092168085529190925291205490915080156117fe575f826001600160a01b0316826040515f6040518083038185875af1925050503d805f811461175b576040519150601f19603f3d011682016040523d82523d5f602084013e611760565b606091505b5050905080156117b557826001600160a01b03166007547f7ca5472b7ea78c2c0141c5a12ee6d170cf4ce8ed06be3d22c8252ddfc7a6a2c4846040516117a891815260200190565b60405180910390a36117fc565b826001600160a01b03166007547f7087bc973091d569b9837529a7ff04489dbccaf60e855756b0aaa2705f0eba7d846040516117f391815260200190565b60405180910390a35b505b5050808061180b90611b88565b91505061169f565b50565b5f82611831576007545f908152600e60205260409020611842565b6007545f908152600d602052604090205b90505f8361185257600954611856565b6008545b90505f5b82548110156119fb575f83828154811061187657611876611ba0565b5f9182526020822001546001600160a01b03169150866118ba576007545f908152600c602090815260408083206001600160a01b03861684529091529020546118e0565b6007545f908152600b602090815260408083206001600160a01b03861684529091529020545b90505f846118ee8884611b52565b6118f89190611b69565b90505f836001600160a01b0316826040515f6040518083038185875af1925050503d805f8114611943576040519150601f19603f3d011682016040523d82523d5f602084013e611948565b606091505b50509050801561199d57836001600160a01b03166007547f5380cf6fe903b40c6d5a9e0dfbca2f3a423f0a21520b4d5947ed5169bdba946d8460405161199091815260200190565b60405180910390a36119e4565b836001600160a01b03166007547f7087bc973091d569b9837529a7ff04489dbccaf60e855756b0aaa2705f0eba7d846040516119db91815260200190565b60405180910390a35b5050505080806119f390611b88565b91505061185a565b5050505050565b80356001600160a01b0381168114611a18575f80fd5b919050565b5f8060408385031215611a2e575f80fd5b82359150611a3e60208401611a02565b90509250929050565b5f60208284031215611a57575f80fd5b5035919050565b5f60208284031215611a6e575f80fd5b611a7782611a02565b9392505050565b5f8060408385031215611a8f575f80fd5b611a9883611a02565b946020939093013593505050565b5f8060408385031215611ab7575f80fd5b50508035926020909101359150565b634e487b7160e01b5f52601160045260245ffd5b80820180821115611aed57611aed611ac6565b92915050565b81810381811115611aed57611aed611ac6565b6020808252600990820152682737ba1037bbb732b960b91b604082015260600190565b6020808252600f908201526e10dbdb9d1c9858dd081c185d5cd959608a1b604082015260600190565b8082028115828204841417611aed57611aed611ac6565b5f82611b8357634e487b7160e01b5f52601260045260245ffd5b500490565b5f60018201611b9957611b99611ac6565b5060010190565b634e487b7160e01b5f52603260045260245ffdfea2646970667358221220844870197a318f958576643072bf404f40ea7b9d76c2d167b39436041981e8d564736f6c63430008140033000000000000000000000000f873d168e2cd9bac70140edd6cae704ed05adee0000000000000000000000000750b7133318c7d24afaae36eadc27f6d6a2cc60d000000000000000000000000750b7133318c7d24afaae36eadc27f6d6a2cc60d00000000000000000000000000000000000000000000000000000000000004ba",
        "nonce": "0x0",
        "chainId": "0x2105"
      },
      "additionalContracts": [],
      "isFixedGasLimit": false
    }
  ],
  "receipts": [
    {
      "status": "0x1",
      "cumulativeGasUsed": "0xcd1fa9",
      "logs": [],
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "type": "0x2",
      "transactionHash": "0x7fe844fe1ecdc75f7eeb6c26b16f80a542a3b9f122d00bfd6c539ff8842e4682",
      "transactionIndex": "0x2b",
      "blockHash": "0x8555c0577a3838707ad20fa5a61e1432d09e7b096c32ec35a8de23e549fc2975",
      "blockNumber": "0x280f180",
      "gasUsed": "0x1b33ae",
      "effectiveGasPrice": "0x506383",
      "blobGasUsed": "0x7fc47",
      "from": "0x2460f6c6ca04dd6a73e9b5535ac67ac48726c09b",
      "to": null,
      "contractAddress": "0xa3f09e6792351e95d1fd9d966447504b5668daf6",
      "daFootprintGasScalar": "0x8b",
      "l1BaseFeeScalar": "0x8dd",
      "l1BlobBaseFee": "0x293a42",
      "l1BlobBaseFeeScalar": "0x101c12",
      "l1Fee": "0x4251a4431",
      "l1GasPrice": "0x313e4da",
      "l1GasUsed": "0xeb5f"
    }
  ],
  "libraries": [],
  "pending": [],
  "returns": {},
  "timestamp": 1770799076743,
  "chain": 8453,
  "commit": null
}
```

### foundry.toml

```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc = "0.8.20"
optimizer = true
optimizer_runs = 200

# Base Mainnet
[rpc_endpoints]
base = "https://mainnet.base.org"
base_sepolia = "https://sepolia.base.org"

# Etherscan verification (Base uses Basescan)
[etherscan]
base = { key = "${BASESCAN_API_KEY}", url = "https://api.basescan.org/api" }
base_sepolia = { key = "${BASESCAN_API_KEY}", url = "https://api-sepolia.basescan.org/api" }

# See more config options https://github.com/foundry-rs/foundry/blob/master/crates/config/README.md#all-options
```

### lib/forge-std/foundry.toml

```toml
[profile.default]
fs_permissions = [{ access = "read-write", path = "./" }]
optimizer = true
optimizer_runs = 200

# A list of solidity error codes to ignore.
# 3860 = init-code-size
ignored_error_codes = [3860]

[rpc_endpoints]
# The RPC URLs are modified versions of the default for testing initialization.
mainnet = "https://reth-ethereum.ithaca.xyz/rpc"
optimism_sepolia = "https://sepolia.optimism.io/"                # Adds a trailing slash.
arbitrum_one_sepolia = "https://sepolia-rollup.arbitrum.io/rpc/" # Adds a trailing slash.
needs_undefined_env_var = "${UNDEFINED_RPC_URL_PLACEHOLDER}"

[lint]
lint_on_build = false
```

### lib/forge-std/package.json

```json
{
  "name": "forge-std",
  "version": "1.14.0",
  "description": "Forge Standard Library is a collection of helpful contracts and libraries for use with Forge and Foundry.",
  "homepage": "https://book.getfoundry.sh/forge/forge-std",
  "bugs": "https://github.com/foundry-rs/forge-std/issues",
  "license": "(Apache-2.0 OR MIT)",
  "author": "Contributors to Forge Standard Library",
  "files": [
    "src/**/*"
  ],
  "repository": {
    "type": "git",
    "url": "https://github.com/foundry-rs/forge-std.git"
  }
}
```

### lib/forge-std/scripts/vm.py

```python
#!/usr/bin/env python3

import argparse
import copy
import json
import re
import subprocess
from enum import Enum as PyEnum
from pathlib import Path
from typing import Callable
from urllib import request

VoidFn = Callable[[], None]

CHEATCODES_JSON_URL = "https://raw.githubusercontent.com/foundry-rs/foundry/master/crates/cheatcodes/assets/cheatcodes.json"
OUT_PATH = "src/Vm.sol"

VM_SAFE_DOC = """\
/// The `VmSafe` interface does not allow manipulation of the EVM state or other actions that may
/// result in Script simulations differing from on-chain execution. It is recommended to only use
/// these cheats in scripts.
"""

VM_DOC = """\
/// The `Vm` interface does allow manipulation of the EVM state. These are all intended to be used
/// in tests, but it is not recommended to use these cheats in scripts.
"""


def main():
    parser = argparse.ArgumentParser(
            description="Generate Vm.sol based on the cheatcodes json created by Foundry")
    parser.add_argument(
            "--from",
            metavar="PATH",
            dest="path",
            required=False,
            help="path to a json file containing the Vm interface, as generated by Foundry")
    args = parser.parse_args()
    json_str = request.urlopen(CHEATCODES_JSON_URL).read().decode("utf-8") if args.path is None else Path(args.path).read_text()
    contract = Cheatcodes.from_json(json_str)

    ccs = contract.cheatcodes
    ccs = list(filter(lambda cc: cc.status not in ["experimental", "internal"], ccs))
    ccs.sort(key=lambda cc: cc.func.id)

    safe = list(filter(lambda cc: cc.safety == "safe", ccs))
    safe.sort(key=CmpCheatcode)
    unsafe = list(filter(lambda cc: cc.safety == "unsafe", ccs))
    unsafe.sort(key=CmpCheatcode)
    assert len(safe) + len(unsafe) == len(ccs)

    prefix_with_group_headers(safe)
    prefix_with_group_headers(unsafe)

    out = ""

    out += "// Automatically @generated by scripts/vm.py. Do not modify manually.\n\n"

    pp = CheatcodesPrinter(
        spdx_identifier="MIT OR Apache-2.0",
        solidity_requirement=">=0.8.13 <0.9.0",
    )
    pp.p_prelude()
    pp.prelude = False
    out += pp.finish()

    out += "\n\n"
    out += VM_SAFE_DOC
    vm_safe = Cheatcodes(
        # TODO: Custom errors were introduced in 0.8.4
        errors=[],  # contract.errors
        events=contract.events,
        enums=contract.enums,
        structs=contract.structs,
        cheatcodes=safe,
    )
    pp.p_contract(vm_safe, "VmSafe")
    out += pp.finish()

    out += "\n\n"
    out += VM_DOC
    vm_unsafe = Cheatcodes(
        errors=[],
        events=[],
        enums=[],
        structs=[],
        cheatcodes=unsafe,
    )
    pp.p_contract(vm_unsafe, "Vm", "VmSafe")
    out += pp.finish()

    # Compatibility with <0.8.0
    def memory_to_calldata(m: re.Match) -> str:
        return " calldata " + m.group(1)

    out = re.sub(r" memory (.*returns)", memory_to_calldata, out)

    with open(OUT_PATH, "w") as f:
        f.write(out)

    forge_fmt = ["forge", "fmt", OUT_PATH]
    res = subprocess.run(forge_fmt)
    assert res.returncode == 0, f"command failed: {forge_fmt}"

    print(f"Wrote to {OUT_PATH}")


class CmpCheatcode:
    cheatcode: "Cheatcode"

    def __init__(self, cheatcode: "Cheatcode"):
        self.cheatcode = cheatcode

    def __lt__(self, other: "CmpCheatcode") -> bool:
        return cmp_cheatcode(self.cheatcode, other.cheatcode) < 0

    def __eq__(self, other: "CmpCheatcode") -> bool:
        return cmp_cheatcode(self.cheatcode, other.cheatcode) == 0

    def __gt__(self, other: "CmpCheatcode") -> bool:
        return cmp_cheatcode(self.cheatcode, other.cheatcode) > 0


def cmp_cheatcode(a: "Cheatcode", b: "Cheatcode") -> int:
    if a.group != b.group:
        return -1 if a.group < b.group else 1
    if a.status != b.status:
        return -1 if a.status < b.status else 1
    if a.safety != b.safety:
        return -1 if a.safety < b.safety else 1
    if a.func.id != b.func.id:
        return -1 if a.func.id < b.func.id else 1
    return 0


# HACK: A way to add group header comments without having to modify printer code
def prefix_with_group_headers(cheats: list["Cheatcode"]):
    s = set()
    for i, cheat in enumerate(cheats):
        if cheat.group in s:
            continue

        s.add(cheat.group)

        c = copy.deepcopy(cheat)
        c.func.description = ""
        c.func.declaration = f"// ======== {group(c.group)} ========"
        cheats.insert(i, c)
    return cheats


def group(s: str) -> str:
    if s == "evm":
        return "EVM"
    if s == "json":
        return "JSON"
    return s[0].upper() + s[1:]


class Visibility(PyEnum):
    EXTERNAL: str = "external"
    PUBLIC: str = "public"
    INTERNAL: str = "internal"
    PRIVATE: str = "private"

    def __str__(self):
        return self.value


class Mutability(PyEnum):
    PURE: str = "pure"
    VIEW: str = "view"
    NONE: str = ""

    def __str__(self):
        return self.value


class Function:
    id: str
    description: str
    declaration: str
    visibility: Visibility
    mutability: Mutability
    signature: str
    selector: str
    selector_bytes: bytes

    def __init__(
        self,
        id: str,
        description: str,
        declaration: str,
        visibility: Visibility,
        mutability: Mutability,
        signature: str,
        selector: str,
        selector_bytes: bytes,
    ):
        self.id = id
        self.description = description
        self.declaration = declaration
        self.visibility = visibility
        self.mutability = mutability
        self.signature = signature
        self.selector = selector
        self.selector_bytes = selector_bytes

    @staticmethod
    def from_dict(d: dict) -> "Function":
        return Function(
            d["id"],
            d["description"],
            d["declaration"],
            Visibility(d["visibility"]),
            Mutability(d["mutability"]),
            d["signature"],
            d["selector"],
            bytes(d["selectorBytes"]),
        )


class Cheatcode:
    func: Function
    group: str
    status: str
    safety: str

    def __init__(self, func: Function, group: str, status: str, safety: str):
        self.func = func
        self.group = group
        self.status = status
        self.safety = safety

    @staticmethod
    def from_dict(d: dict) -> "Cheatcode":
        return Cheatcode(
            Function.from_dict(d["func"]),
            str(d["group"]),
            str(d["status"]),
            str(d["safety"]),
        )


class Error:
    name: str
    description: str
    declaration: str

    def __init__(self, name: str, description: str, declaration: str):
        self.name = name
        self.description = description
        self.declaration = declaration

    @staticmethod
    def from_dict(d: dict) -> "Error":
        return Error(**d)


class Event:
    name: str
    description: str
    declaration: str

    def __init__(self, name: str, description: str, declaration: str):
        self.name = name
        self.description = description
        self.declaration = declaration

    @staticmethod
    def from_dict(d: dict) -> "Event":
        return Event(**d)


class EnumVariant:
    name: str
    description: str

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description


class Enum:
    name: str
    description: str
    variants: list[EnumVariant]

    def __init__(self, name: str, description: str, variants: list[EnumVariant]):
        self.name = name
        self.description = description
        self.variants = variants

    @staticmethod
    def from_dict(d: dict) -> "Enum":
        return Enum(
            d["name"],
            d["description"],
            list(map(lambda v: EnumVariant(**v), d["variants"])),
        )


class StructField:
    name: str
    ty: str
    description: str

    def __init__(self, name: str, ty: str, description: str):
        self.name = name
        self.ty = ty
        self.description = description


class Struct:
    name: str
    description: str
    fields: list[StructField]

    def __init__(self, name: str, description: str, fields: list[StructField]):
        self.name = name
        self.description = description
        self.fields = fields

    @staticmethod
    def from_dict(d: dict) -> "Struct":
        return Struct(
            d["name"],
            d["description"],
            list(map(lambda f: StructField(**f), d["fields"])),
        )


class Cheatcodes:
    errors: list[Error]
    events: list[Event]
    enums: list[Enum]
    structs: list[Struct]
    cheatcodes: list[Cheatcode]

    def __init__(
        self,
        errors: list[Error],
        events: list[Event],
        enums: list[Enum],
        structs: list[Struct],
        cheatcodes: list[Cheatcode],
    ):
        self.errors = errors
        self.events = events
        self.enums = enums
        self.structs = structs
        self.cheatcodes = cheatcodes

    @staticmethod
    def from_dict(d: dict) -> "Cheatcodes":
        return Cheatcodes(
            errors=[Error.from_dict(e) for e in d["errors"]],
            events=[Event.from_dict(e) for e in d["events"]],
            enums=[Enum.from_dict(e) for e in d["enums"]],
            structs=[Struct.from_dict(e) for e in d["structs"]],
            cheatcodes=[Cheatcode.from_dict(e) for e in d["cheatcodes"]],
        )

    @staticmethod
    def from_json(s) -> "Cheatcodes":
        return Cheatcodes.from_dict(json.loads(s))

    @staticmethod
    def from_json_file(file_path: str) -> "Cheatcodes":
        with open(file_path, "r") as f:
            return Cheatcodes.from_dict(json.load(f))


class Item(PyEnum):
    ERROR: str = "error"
    EVENT: str = "event"
    ENUM: str = "enum"
    STRUCT: str = "struct"
    FUNCTION: str = "function"


class ItemOrder:
    _list: list[Item]

    def __init__(self, list: list[Item]) -> None:
        assert len(list) <= len(Item), "list must not contain more items than Item"
        assert len(list) == len(set(list)), "list must not contain duplicates"
        self._list = list
        pass

    def get_list(self) -> list[Item]:
        return self._list

    @staticmethod
    def default() -> "ItemOrder":
        return ItemOrder(
            [
                Item.ERROR,
                Item.EVENT,
                Item.ENUM,
                Item.STRUCT,
                Item.FUNCTION,
            ]
        )


class CheatcodesPrinter:
    buffer: str

    prelude: bool
    spdx_identifier: str
    solidity_requirement: str

    block_doc_style: bool

    indent_level: int
    _indent_str: str

    nl_str: str

    items_order: ItemOrder

    def __init__(
        self,
        buffer: str = "",
        prelude: bool = True,
        spdx_identifier: str = "UNLICENSED",
        solidity_requirement: str = "",
        block_doc_style: bool = False,
        indent_level: int = 0,
        indent_with: int | str = 4,
        nl_str: str = "\n",
        items_order: ItemOrder = ItemOrder.default(),
    ):
        self.prelude = prelude
        self.spdx_identifier = spdx_identifier
        self.solidity_requirement = solidity_requirement
        self.block_doc_style = block_doc_style
        self.buffer = buffer
        self.indent_level = indent_level
        self.nl_str = nl_str

        if isinstance(indent_with, int):
            assert indent_with >= 0
            self._indent_str = " " * indent_with
        elif isinstance(indent_with, str):
            self._indent_str = indent_with
        else:
            assert False, "indent_with must be int or str"

        self.items_order = items_order

    def finish(self) -> str:
        ret = self.buffer.rstrip()
        self.buffer = ""
        return ret

    def p_contract(self, contract: Cheatcodes, name: str, inherits: str = ""):
        if self.prelude:
            self.p_prelude(contract)

        self._p_str("interface ")
        name = name.strip()
        if name != "":
            self._p_str(name)
            self._p_str(" ")
        if inherits != "":
            self._p_str("is ")
            self._p_str(inherits)
            self._p_str(" ")
        self._p_str("{")
        self._p_nl()
        self._with_indent(lambda: self._p_items(contract))
        self._p_str("}")
        self._p_nl()

    def _p_items(self, contract: Cheatcodes):
        for item in self.items_order.get_list():
            if item == Item.ERROR:
                self.p_errors(contract.errors)
            elif item == Item.EVENT:
                self.p_events(contract.events)
            elif item == Item.ENUM:
                self.p_enums(contract.enums)
            elif item == Item.STRUCT:
                self.p_structs(contract.structs)
            elif item == Item.FUNCTION:
                self.p_functions(contract.cheatcodes)
            else:
                assert False, f"unknown item {item}"

    def p_prelude(self, contract: Cheatcodes | None = None):
        self._p_str(f"// SPDX-License-Identifier: {self.spdx_identifier}")
        self._p_nl()

        if self.solidity_requirement != "":
            req = self.solidity_requirement
        else:
            req = ">=0.8.13 <0.9.0"
        self._p_str(f"pragma solidity {req};")
        self._p_nl()

        self._p_nl()

    def p_errors(self, errors: list[Error]):
        for error in errors:
            self._p_line(lambda: self.p_error(error))

    def p_error(self, error: Error):
        self._p_comment(error.description, doc=True)
        self._p_line(lambda: self._p_str(error.declaration))

    def p_events(self, events: list[Event]):
        for event in events:
            self._p_line(lambda: self.p_event(event))

    def p_event(self, event: Event):
        self._p_comment(event.description, doc=True)
        self._p_line(lambda: self._p_str(event.declaration))

    def p_enums(self, enums: list[Enum]):
        for enum in enums:
            self._p_line(lambda: self.p_enum(enum))

    def p_enum(self, enum: Enum):
        self._p_comment(enum.description, doc=True)
        self._p_line(lambda: self._p_str(f"enum {enum.name} {{"))
        self._with_indent(lambda: self.p_enum_variants(enum.variants))
        self._p_line(lambda: self._p_str("}"))

    def p_enum_variants(self, variants: list[EnumVariant]):
        for i, variant in enumerate(variants):
            self._p_indent()
            self._p_comment(variant.description)

            self._p_indent()
            self._p_str(variant.name)
            if i < len(variants) - 1:
                self._p_str(",")
            self._p_nl()

    def p_structs(self, structs: list[Struct]):
        for struct in structs:
            self._p_line(lambda: self.p_struct(struct))

    def p_struct(self, struct: Struct):
        self._p_comment(struct.description, doc=True)
        self._p_line(lambda: self._p_str(f"struct {struct.name} {{"))
        self._with_indent(lambda: self.p_struct_fields(struct.fields))
        self._p_line(lambda: self._p_str("}"))

    def p_struct_fields(self, fields: list[StructField]):
        for field in fields:
            self._p_line(lambda: self.p_struct_field(field))

    def p_struct_field(self, field: StructField):
        self._p_comment(field.description)
        self._p_indented(lambda: self._p_str(f"{field.ty} {field.name};"))

    def p_functions(self, cheatcodes: list[Cheatcode]):
        for cheatcode in cheatcodes:
            self._p_line(lambda: self.p_function(cheatcode.func))

    def p_function(self, func: Function):
        self._p_comment(func.description, doc=True)
        self._p_line(lambda: self._p_str(func.declaration))

    def _p_comment(self, s: str, doc: bool = False):
        s = s.strip()
        if s == "":
            return

        s = map(lambda line: line.lstrip(), s.split("\n"))
        if self.block_doc_style:
            self._p_str("/*")
            if doc:
                self._p_str("*")
            self._p_nl()
            for line in s:
                self._p_indent()
                self._p_str(" ")
                if doc:
                    self._p_str("* ")
                self._p_str(line)
                self._p_nl()
            self._p_indent()
            self._p_str(" */")
            self._p_nl()
        else:
            first_line = True
            for line in s:
                if not first_line:
                    self._p_indent()
                first_line = False

                if doc:
                    self._p_str("/// ")
                else:
                    self._p_str("// ")
                self._p_str(line)
                self._p_nl()

    def _with_indent(self, f: VoidFn):
        self._inc_indent()
        f()
        self._dec_indent()

    def _p_line(self, f: VoidFn):
        self._p_indent()
        f()
        self._p_nl()

    def _p_indented(self, f: VoidFn):
        self._p_indent()
        f()

    def _p_indent(self):
        for _ in range(self.indent_level):
            self._p_str(self._indent_str)

    def _p_nl(self):
        self._p_str(self.nl_str)

    def _p_str(self, txt: str):
        self.buffer += txt

    def _inc_indent(self):
        self.indent_level += 1

    def _dec_indent(self):
        self.indent_level -= 1


if __name__ == "__main__":
    main()
```

### lib/forge-std/test/fixtures/broadcast.log.json

```json
{
  "transactions": [
    {
      "hash": "0xc6006863c267735a11476b7f15b15bc718e117e2da114a2be815dd651e1a509f",
      "type": "CALL",
      "contractName": "Test",
      "contractAddress": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
      "function": "multiple_arguments(uint256,address,uint256[]):(uint256)",
      "arguments": ["1", "0000000000000000000000000000000000001337", "[3,4]"],
      "tx": {
        "type": "0x02",
        "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
        "to": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
        "gas": "0x73b9",
        "value": "0x0",
        "data": "0x23e99187000000000000000000000000000000000000000000000000000000000000000100000000000000000000000000000000000000000000000000000000000013370000000000000000000000000000000000000000000000000000000000000060000000000000000000000000000000000000000000000000000000000000000200000000000000000000000000000000000000000000000000000000000000030000000000000000000000000000000000000000000000000000000000000004",
        "nonce": "0x3",
        "accessList": []
      }
    },
    {
      "hash": "0xedf2b38d8d896519a947a1acf720f859bb35c0c5ecb8dd7511995b67b9853298",
      "type": "CALL",
      "contractName": "Test",
      "contractAddress": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
      "function": "inc():(uint256)",
      "arguments": [],
      "tx": {
        "type": "0x02",
        "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
        "to": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
        "gas": "0xdcb2",
        "value": "0x0",
        "data": "0x371303c0",
        "nonce": "0x4",
        "accessList": []
      }
    },
    {
      "hash": "0xa57e8e3981a6c861442e46c9471bd19cb3e21f9a8a6c63a72e7b5c47c6675a7c",
      "type": "CALL",
      "contractName": "Test",
      "contractAddress": "0x7c6b4bbe207d642d98d5c537142d85209e585087",
      "function": "t(uint256):(uint256)",
      "arguments": ["1"],
      "tx": {
        "type": "0x02",
        "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
        "to": "0x7c6b4bbe207d642d98d5c537142d85209e585087",
        "gas": "0x8599",
        "value": "0x0",
        "data": "0xafe29f710000000000000000000000000000000000000000000000000000000000000001",
        "nonce": "0x5",
        "accessList": []
      }
    }
  ],
  "receipts": [
    {
      "transactionHash": "0x481dc86e40bba90403c76f8e144aa9ff04c1da2164299d0298573835f0991181",
      "transactionIndex": "0x0",
      "blockHash": "0xef0730448490304e5403be0fa8f8ce64f118e9adcca60c07a2ae1ab921d748af",
      "blockNumber": "0x1",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": null,
      "cumulativeGasUsed": "0x13f3a",
      "gasUsed": "0x13f3a",
      "contractAddress": "0x5fbdb2315678afecb367f032d93f642f64180aa3",
      "logs": [],
      "status": "0x1",
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "effectiveGasPrice": "0xee6b2800"
    },
    {
      "transactionHash": "0x6a187183545b8a9e7f1790e847139379bf5622baff2cb43acf3f5c79470af782",
      "transactionIndex": "0x0",
      "blockHash": "0xf3acb96a90071640c2a8c067ae4e16aad87e634ea8d8bbbb5b352fba86ba0148",
      "blockNumber": "0x2",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": null,
      "cumulativeGasUsed": "0x45d80",
      "gasUsed": "0x45d80",
      "contractAddress": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
      "logs": [],
      "status": "0x1",
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "effectiveGasPrice": "0xee6b2800"
    },
    {
      "transactionHash": "0x064ad173b4867bdef2fb60060bbdaf01735fbf10414541ea857772974e74ea9d",
      "transactionIndex": "0x0",
      "blockHash": "0x8373d02109d3ee06a0225f23da4c161c656ccc48fe0fcee931d325508ae73e58",
      "blockNumber": "0x3",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": "0x4e59b44847b379578588920ca78fbf26c0b4956c",
      "cumulativeGasUsed": "0x45feb",
      "gasUsed": "0x45feb",
      "contractAddress": null,
      "logs": [],
      "status": "0x1",
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "effectiveGasPrice": "0xee6b2800"
    },
    {
      "transactionHash": "0xc6006863c267735a11476b7f15b15bc718e117e2da114a2be815dd651e1a509f",
      "transactionIndex": "0x0",
      "blockHash": "0x16712fae5c0e18f75045f84363fb6b4d9a9fe25e660c4ce286833a533c97f629",
      "blockNumber": "0x4",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
      "cumulativeGasUsed": "0x5905",
      "gasUsed": "0x5905",
      "contractAddress": null,
      "logs": [],
      "status": "0x1",
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "effectiveGasPrice": "0xee6b2800"
    },
    {
      "transactionHash": "0xedf2b38d8d896519a947a1acf720f859bb35c0c5ecb8dd7511995b67b9853298",
      "transactionIndex": "0x0",
      "blockHash": "0x156b88c3eb9a1244ba00a1834f3f70de735b39e3e59006dd03af4fe7d5480c11",
      "blockNumber": "0x5",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": "0xe7f1725e7734ce288f8367e1bb143e90bb3f0512",
      "cumulativeGasUsed": "0xa9c4",
      "gasUsed": "0xa9c4",
      "contractAddress": null,
      "logs": [],
      "status": "0x1",
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "effectiveGasPrice": "0xee6b2800"
    },
    {
      "transactionHash": "0xa57e8e3981a6c861442e46c9471bd19cb3e21f9a8a6c63a72e7b5c47c6675a7c",
      "transactionIndex": "0x0",
      "blockHash": "0xcf61faca67dbb2c28952b0b8a379e53b1505ae0821e84779679390cb8571cadb",
      "blockNumber": "0x6",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": "0x7c6b4bbe207d642d98d5c537142d85209e585087",
      "cumulativeGasUsed": "0x66c5",
      "gasUsed": "0x66c5",
      "contractAddress": null,
      "logs": [
        {
          "address": "0x7c6b4bbe207d642d98d5c537142d85209e585087",
          "topics": [
            "0x0b2e13ff20ac7b474198655583edf70dedd2c1dc980e329c4fbb2fc0748b796b"
          ],
          "data": "0x000000000000000000000000000000000000000000000000000000000000002000000000000000000000000000000000000000000000000000000000000000046865726500000000000000000000000000000000000000000000000000000000",
          "blockHash": "0xcf61faca67dbb2c28952b0b8a379e53b1505ae0821e84779679390cb8571cadb",
          "blockNumber": "0x6",
          "transactionHash": "0xa57e8e3981a6c861442e46c9471bd19cb3e21f9a8a6c63a72e7b5c47c6675a7c",
          "transactionIndex": "0x1",
          "logIndex": "0x0",
          "transactionLogIndex": "0x0",
          "removed": false
        }
      ],
      "status": "0x1",
      "logsBloom": "0x00000000000800000000000000000010000000000000000000000000000180000000000000000000000000000000000000000000000008000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000100",
      "effectiveGasPrice": "0xee6b2800"
    },
    {
      "transactionHash": "0x11fbb10230c168ca1e36a7e5c69a6dbcd04fd9e64ede39d10a83e36ee8065c16",
      "transactionIndex": "0x0",
      "blockHash": "0xf1e0ed2eda4e923626ec74621006ed50b3fc27580dc7b4cf68a07ca77420e29c",
      "blockNumber": "0x7",
      "from": "0xf39fd6e51aad88f6f4ce6ab8827279cfffb92266",
      "to": "0x0000000000000000000000000000000000001337",
      "cumulativeGasUsed": "0x5208",
      "gasUsed": "0x5208",
      "contractAddress": null,
      "logs": [],
      "status": "0x1",
      "logsBloom": "0x00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000",
      "effectiveGasPrice": "0xee6b2800"
    }
  ],
  "libraries": [
    "src/Broadcast.t.sol:F:0x5fbdb2315678afecb367f032d93f642f64180aa3"
  ],
  "pending": [],
  "path": "broadcast/Broadcast.t.sol/31337/run-latest.json",
  "returns": {},
  "timestamp": 1655140035
}
```

### lib/forge-std/test/fixtures/config.toml

```toml
# ------------------------------------------------
#           EXAMPLE DEPLOYMENT CONFIG
# ------------------------------------------------

# -- MAINNET -------------------------------------

[mainnet]
endpoint_url = "${MAINNET_RPC}"

[mainnet.bool]
is_live = true
bool_array = [true, false]

[mainnet.address]
weth = "${WETH_MAINNET}"
deps = [
    "0x0000000000000000000000000000000000000000",
    "0x1111111111111111111111111111111111111111",
]

[mainnet.uint]
number = 1234
number_array = [5678, 9999]

[mainnet.int]
signed_number = -1234
signed_number_array = [-5678, 9999]

[mainnet.bytes32]
word = "0x00000000000000000000000000000000000000000000000000000000000004d2" # 1234
word_array = [
    "0x000000000000000000000000000000000000000000000000000000000000162e", # 5678
    "0x000000000000000000000000000000000000000000000000000000000000270f", # 9999
]

[mainnet.bytes]
b = "0xabcd"
b_array = ["0xdead", "0xbeef"]

[mainnet.string]
str = "foo"
str_array = ["bar", "baz"]

# -- OPTIMISM ------------------------------------

[optimism]
endpoint_url = "${OPTIMISM_RPC}"

[optimism.bool]
is_live = false
bool_array = [false, true]

[optimism.address]
weth = "${WETH_OPTIMISM}"
deps = [
    "0x2222222222222222222222222222222222222222",
    "0x3333333333333333333333333333333333333333",
]

[optimism.uint]
number = 9999
number_array = [1234, 5678]

[optimism.int]
signed_number = 9999
signed_number_array = [-1234, -5678]

[optimism.bytes32]
word = "0x000000000000000000000000000000000000000000000000000000000000270f" # 9999
word_array = [
    "0x00000000000000000000000000000000000000000000000000000000000004d2", # 1234
    "0x000000000000000000000000000000000000000000000000000000000000162e", # 5678
]

[optimism.bytes]
b = "0xdcba"
b_array = ["0xc0ffee", "0xbabe"]

[optimism.string]
str = "alice"
str_array = ["bob", "charlie"]
```

### lib/forge-std/test/fixtures/test.json

```json
{
  "a": 123,
  "b": "test",
  "c": {
    "a": 123,
    "b": "test"
  }
}
```

### lib/forge-std/test/fixtures/test.toml

```toml
a = 123
b = "test"

[c]
a = 123
b = "test"
```

### package.json

```json
{
  "name": "prediction-market",
  "version": "1.0.0",
  "description": "DailyTempMarket - Daily temperature prediction market on Base using Netclawd's SensorNet",
  "main": "tempmarket.js",
  "bin": {
    "tempmarket": "./tempmarket.js"
  },
  "scripts": {
    "status": "node tempmarket.js",
    "bet:higher": "node tempmarket.js bet higher",
    "bet:lower": "node tempmarket.js bet lower"
  },
  "keywords": [
    "prediction-market",
    "temperature",
    "base",
    "ethereum",
    "betting",
    "sensornet",
    "netclawd",
    "ai-agent"
  ],
  "author": "potdealer x Ollie",
  "license": "MIT",
  "dependencies": {
    "ethers": "^6.16.0"
  },
  "repository": {
    "type": "git",
    "url": "https://github.com/Potdealer/prediction-market"
  },
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### tempmarket.js

```javascript
#!/usr/bin/env node
/**
 * DailyTempMarket - Node.js helper library for AI agents
 *
 * Usage:
 *   const TempMarket = require('./tempmarket.js');
 *   const market = new TempMarket();
 *
 *   // Read market state
 *   const state = await market.getMarketState();
 *   console.log('Baseline:', state.baseline, '°C');
 *   console.log('Betting open:', state.isBettingOpen);
 *
 *   // Build bet transaction for Bankr
 *   const tx = market.buildBetHigher('0.01');
 *   // Submit tx via Bankr API
 *
 * CLI:
 *   node tempmarket.js              # Show market status
 *   node tempmarket.js bet higher   # Show HIGHER bet transaction
 *   node tempmarket.js bet lower    # Show LOWER bet transaction
 *
 * Built by potdealer x Ollie for Netclawd's SensorNet
 */

const { ethers } = require('ethers');

const CONTRACT_ADDRESS = '0xA3F09E6792351e95d1fd9d966447504B5668daF6';
const RPC_URL = 'https://mainnet.base.org';
const CHAIN_ID = 8453;

// Minimal ABI for the functions we need
const ABI = [
  'function betHigher() payable',
  'function betLower() payable',
  'function getMarketState() view returns (uint256 round, int256 baseline, uint256 higherTotal, uint256 lowerTotal, uint256 rollover, bool isBettingOpen, uint256 secondsUntilClose, uint256 secondsUntilSettle)',
  'function getMyBet(address user) view returns (uint256 higherAmt, uint256 lowerAmt)',
  'function getBetCounts() view returns (uint256 higherCount, uint256 lowerCount)',
  'function yesterdayTemp() view returns (int256)',
  'function bettingOpen() view returns (bool)',
  'function higherPool() view returns (uint256)',
  'function lowerPool() view returns (uint256)',
  'function rolloverPool() view returns (uint256)',
  'function currentRound() view returns (uint256)',
  'function minBet() view returns (uint256)',
  'function timeUntilBettingCloses() view returns (uint256)',
  'function timeUntilSettlement() view returns (uint256)'
];

class TempMarket {
  constructor(rpcUrl = RPC_URL) {
    this.provider = new ethers.JsonRpcProvider(rpcUrl);
    this.contract = new ethers.Contract(CONTRACT_ADDRESS, ABI, this.provider);
    this.address = CONTRACT_ADDRESS;
  }

  // ============ Read Functions ============

  /**
   * Get full market state
   * @returns {Object} Market state with human-readable values
   */
  async getMarketState() {
    const state = await this.contract.getMarketState();
    return {
      round: Number(state.round),
      baseline: Number(state.baseline) / 100, // Convert to °C
      baselineRaw: Number(state.baseline),
      higherPool: ethers.formatEther(state.higherTotal),
      lowerPool: ethers.formatEther(state.lowerTotal),
      rollover: ethers.formatEther(state.rollover),
      totalPot: ethers.formatEther(state.higherTotal + state.lowerTotal + state.rollover),
      isBettingOpen: state.isBettingOpen,
      secondsUntilClose: Number(state.secondsUntilClose),
      secondsUntilSettle: Number(state.secondsUntilSettle),
      timeUntilClose: this._formatTime(Number(state.secondsUntilClose)),
      timeUntilSettle: this._formatTime(Number(state.secondsUntilSettle))
    };
  }

  /**
   * Get yesterday's baseline temperature
   * @returns {number} Temperature in °C
   */
  async getBaseline() {
    const temp = await this.contract.yesterdayTemp();
    return Number(temp) / 100;
  }

  /**
   * Check if betting is currently open
   * @returns {boolean}
   */
  async isBettingOpen() {
    return await this.contract.bettingOpen();
  }

  /**
   * Get pool sizes
   * @returns {Object} Pool sizes in ETH
   */
  async getPools() {
    const [higher, lower, rollover] = await Promise.all([
      this.contract.higherPool(),
      this.contract.lowerPool(),
      this.contract.rolloverPool()
    ]);
    return {
      higher: ethers.formatEther(higher),
      lower: ethers.formatEther(lower),
      rollover: ethers.formatEther(rollover),
      total: ethers.formatEther(higher + lower + rollover)
    };
  }

  /**
   * Get bet counts
   * @returns {Object} Number of bettors on each side
   */
  async getBetCounts() {
    const counts = await this.contract.getBetCounts();
    return {
      higher: Number(counts.higherCount),
      lower: Number(counts.lowerCount)
    };
  }

  /**
   * Get a user's bet for current round
   * @param {string} address - User address
   * @returns {Object} Bet amounts in ETH
   */
  async getMyBet(address) {
    const bet = await this.contract.getMyBet(address);
    return {
      higher: ethers.formatEther(bet.higherAmt),
      lower: ethers.formatEther(bet.lowerAmt),
      hasBet: bet.higherAmt > 0 || bet.lowerAmt > 0
    };
  }

  /**
   * Get minimum bet amount
   * @returns {string} Minimum bet in ETH
   */
  async getMinBet() {
    const minBet = await this.contract.minBet();
    return ethers.formatEther(minBet);
  }

  // ============ Build Transactions for Bankr ============

  /**
   * Build a HIGHER bet transaction
   * @param {string} amountEth - Amount in ETH (e.g., "0.01")
   * @returns {Object} Transaction JSON for Bankr
   */
  buildBetHigher(amountEth = '0.01') {
    const iface = new ethers.Interface(ABI);
    const data = iface.encodeFunctionData('betHigher', []);
    const valueWei = ethers.parseEther(amountEth).toString();

    return {
      to: CONTRACT_ADDRESS,
      data: data,
      value: valueWei,
      chainId: CHAIN_ID
    };
  }

  /**
   * Build a LOWER bet transaction
   * @param {string} amountEth - Amount in ETH (e.g., "0.01")
   * @returns {Object} Transaction JSON for Bankr
   */
  buildBetLower(amountEth = '0.01') {
    const iface = new ethers.Interface(ABI);
    const data = iface.encodeFunctionData('betLower', []);
    const valueWei = ethers.parseEther(amountEth).toString();

    return {
      to: CONTRACT_ADDRESS,
      data: data,
      value: valueWei,
      chainId: CHAIN_ID
    };
  }

  // ============ Helpers ============

  _formatTime(seconds) {
    if (seconds <= 0) return 'now';
    const hours = Math.floor(seconds / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    if (hours > 0) {
      return `${hours}h ${minutes}m`;
    }
    return `${minutes}m`;
  }

  /**
   * Calculate potential payout
   * @param {string} side - 'higher' or 'lower'
   * @param {string} betAmount - Bet amount in ETH
   * @param {Object} pools - Pool sizes (from getPools())
   * @returns {Object} Potential payout info
   */
  calculatePotentialPayout(side, betAmount, pools) {
    const bet = parseFloat(betAmount);
    const higher = parseFloat(pools.higher);
    const lower = parseFloat(pools.lower);
    const rollover = parseFloat(pools.rollover);
    const total = higher + lower + rollover;

    const myPool = side === 'higher' ? higher + bet : lower + bet;
    const newTotal = total + bet;
    const houseFee = (higher + lower + bet) * 0.02; // 2% on new bets only
    const winnerPool = newTotal - houseFee;

    const myShare = bet / myPool;
    const payout = myShare * winnerPool;
    const profit = payout - bet;
    const roi = (profit / bet) * 100;

    return {
      potentialPayout: payout.toFixed(4),
      potentialProfit: profit.toFixed(4),
      roi: roi.toFixed(1) + '%',
      myShare: (myShare * 100).toFixed(1) + '%'
    };
  }
}

// ============ CLI Mode ============

async function main() {
  const args = process.argv.slice(2);
  const market = new TempMarket();

  if (args[0] === 'bet') {
    const side = args[1]?.toLowerCase();
    const amount = args[2] || '0.01';

    if (side === 'higher') {
      console.log('\n=== Bet HIGHER Transaction ===\n');
      console.log('Submit this to Bankr:\n');
      console.log(JSON.stringify(market.buildBetHigher(amount), null, 2));
    } else if (side === 'lower') {
      console.log('\n=== Bet LOWER Transaction ===\n');
      console.log('Submit this to Bankr:\n');
      console.log(JSON.stringify(market.buildBetLower(amount), null, 2));
    } else {
      console.log('Usage: node tempmarket.js bet <higher|lower> [amount]');
      console.log('Example: node tempmarket.js bet higher 0.01');
    }
    return;
  }

  // Default: show market status
  console.log('\n=== DailyTempMarket Status ===\n');
  console.log('Contract:', CONTRACT_ADDRESS);
  console.log('');

  try {
    const state = await market.getMarketState();
    const counts = await market.getBetCounts();

    console.log(`Round: ${state.round}`);
    console.log(`Baseline: ${state.baseline}°C (beat this to win HIGHER)`);
    console.log('');
    console.log(`HIGHER pool: ${state.higherPool} ETH (${counts.higher} bettors)`);
    console.log(`LOWER pool:  ${state.lowerPool} ETH (${counts.lower} bettors)`);
    console.log(`Rollover:    ${state.rollover} ETH`);
    console.log(`Total pot:   ${state.totalPot} ETH`);
    console.log('');
    console.log(`Betting open: ${state.isBettingOpen ? 'YES' : 'NO'}`);
    if (state.isBettingOpen) {
      console.log(`Closes in: ${state.timeUntilClose}`);
    }
    console.log(`Settlement in: ${state.timeUntilSettle}`);
    console.log('');
    console.log('To bet, run:');
    console.log('  node tempmarket.js bet higher 0.01');
    console.log('  node tempmarket.js bet lower 0.01');
  } catch (err) {
    console.error('Error reading market state:', err.message);
  }
}

// Run CLI if executed directly
if (require.main === module) {
  main().catch(console.error);
}

module.exports = TempMarket;
```

