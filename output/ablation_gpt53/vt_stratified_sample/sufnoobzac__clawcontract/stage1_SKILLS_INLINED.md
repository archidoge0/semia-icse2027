---
name: clawcontract
description: AI-powered smart contract generator, analyzer, and deployer for BNB Chain (BSC/opBNB). Use when you need to generate Solidity from natural language, run security analysis, compile and deploy contracts, verify source on BscScan/opBNBScan, interact with deployed contracts, or run the full generate→analyze→deploy→verify pipeline. Supports bsc-mainnet, bsc-testnet, opbnb-mainnet, opbnb-testnet.
homepage: https://github.com/cvpfus/clawcontract
metadata: {"openclaw":{"requires":{"bins":["clawcontract"],"env":["CLAWCONTRACT_OPENROUTER_API_KEY","CLAWCONTRACT_PRIVATE_KEY","CLAWCONTRACT_BSCSCAN_API_KEY"]},"install":[{"id":"clawcontract","kind":"node","package":"clawcontract","bins":["clawcontract"],"label":"Install clawcontract (npm)"}]}}
---

# ClawContract

Generate, analyze, deploy, and verify smart contracts on BNB Chain via CLI.

**Source & install:** <https://github.com/cvpfus/clawcontract> — clone the repo, run `pnpm install && pnpm build && npm link`.

## Quick Start

Generate a contract:

    clawcontract generate "escrow contract for peer to peer trades with dispute resolution and timeout auto release"

Full pipeline (generate → analyze → deploy → verify):

    clawcontract full "escrow contract for peer to peer trades with dispute resolution and timeout auto release" --chain bsc-testnet

Deploy an existing contract:

    clawcontract deploy ./contracts/VibeToken.sol --chain bsc-testnet

Interact with a deployed contract:

    clawcontract interact 0xABC... name --chain bsc-testnet

List deployment records:

    clawcontract list
    clawcontract list --chain bsc-testnet

Delete a deployment record:

    clawcontract delete 0xABC...def

## References

- **Full command reference (all flags, examples, notes):** See `{baseDir}/references/commands.md`

## Supported Chains

| Key | Chain | Testnet |
|-----|-------|---------|
| `bsc-mainnet` | BNB Smart Chain | No |
| `bsc-testnet` | BNB Smart Chain Testnet | Yes |
| `opbnb-mainnet` | opBNB | No |
| `opbnb-testnet` | opBNB Testnet | Yes |

Default: `bsc-testnet`.

## Env Vars

Configure via `docker-compose.yml` or set directly in the environment.

| Variable | Required | Purpose |
|----------|----------|---------|
| `CLAWCONTRACT_OPENROUTER_API_KEY` | Yes | AI contract generation |
| `CLAWCONTRACT_PRIVATE_KEY` | For deploy | Wallet for deployment — must be supplied by user |
| `CLAWCONTRACT_BSCSCAN_API_KEY` | For verify | Contract verification on BscScan/opBNBScan |
| `CLAWCONTRACT_OPENROUTER_MODEL` | No | Model override (default: anthropic/claude-sonnet-4-20250514) |

## Artifacts

The CLI writes the following files to disk during normal operation:

| Path | When | Contents |
|------|------|----------|
| `contracts/*.sol` | `generate`, `full` | Generated Solidity source |
| `.deployments/*.json` | `deploy`, `full` | Deployment metadata (address, chain, tx hash) |

## Safety

- **No auto-generated keys.** `CLAWCONTRACT_PRIVATE_KEY` must be explicitly provided by the user via environment variable. The CLI will not generate or persist a private key on its own.
- **Mainnet warning (non-blocking).** Deployment to mainnet chains prints a bold warning about real costs but does **not** block on a prompt — the deploy proceeds automatically. This is by design: the CLI targets agent-driven pipelines where stdin is unavailable. Users control mainnet exposure by choosing `--chain` explicitly (default is `bsc-testnet`).
- **`delete` confirmation prompt.** `delete` is the sole interactive command — it shows deployment details and asks `Remove this deployment? (y/N)`. Use `--force` to skip the prompt (agent-friendly). This is safe because `delete` only removes local metadata; it cannot affect on-chain state.
- **Automatic fix attempts.** During `full`, if high-severity issues are found the AI attempts to fix and re-analyze (up to 3 rounds). This means the agent may modify generated source before deploy. Mitigations:
  - Use `--skip-fix` to disable auto-fix entirely.
  - Use `--skip-deploy` to review the final source and analysis before any on-chain action.
  - Fixes only target the generated file in `contracts/`; no other files are modified.
- **Accidental live-deploy risk.** Because `CLAWCONTRACT_PRIVATE_KEY` is mandatory for deploy and the default chain is `bsc-testnet`, accidental mainnet deploys require the user to **both** set a funded mainnet key **and** explicitly pass `--chain bsc-mainnet` or `--chain opbnb-mainnet`. Neither can happen silently.
- Prefer testnet chains and throwaway keys for initial trials.

## [Additional Markdown]

### references/commands.md

# ClawContract CLI Commands

## Table of Contents

- [generate](#generate)
- [analyze](#analyze)
- [deploy](#deploy)
- [verify](#verify)
- [full](#full)
- [interact](#interact)
- [list](#list)
- [delete](#delete)

---

## generate

```bash
clawcontract generate "<description>"
```

Creates a Solidity contract from a natural language description and writes it to `./contracts/`.

Override output directory with `--output <dir>`.

Example:

```bash
clawcontract generate "ERC-20 token called VibeToken with 1M supply and burn functionality"
```

---

## analyze

```bash
clawcontract analyze <file>
```

Runs security analysis on a Solidity file using Slither (falls back to regex-based analysis if Python/Slither is unavailable).

Example:

```bash
clawcontract analyze ./contracts/VibeToken.sol
```

---

## deploy

```bash
clawcontract deploy <file> --chain <chain>
```

Compiles and deploys the contract to the specified chain. Shows gas estimation and deploys automatically. `PRIVATE_KEY` must be set in the environment or `.env` — the CLI will error if it is missing.

Supported chains: `bsc-mainnet`, `bsc-testnet`, `opbnb-mainnet`, `opbnb-testnet`.

Default chain: `bsc-testnet`.

Deployment to mainnet chains shows an extra warning message.

Example:

```bash
clawcontract deploy ./contracts/VibeToken.sol --chain bsc-testnet
```

---

## verify

```bash
clawcontract verify <address> --file <file> --chain <chain>
```

Verifies deployed contract source on BscScan or opBNBScan. Requires `BSCSCAN_API_KEY`.

Example:

```bash
clawcontract verify 0xAbC123...def --file ./contracts/VibeToken.sol --chain bsc-testnet
```

---

## full

```bash
clawcontract full "<description>" --chain <chain>
```

Runs the complete pipeline in one command: generate → analyze → deploy → verify.

If high-severity issues are found during analysis, the AI automatically attempts to fix them (up to 3 attempts) before proceeding.

Optional flags:
- `--skip-deploy` — stop after analysis, do not deploy or verify (useful for review before deploying)
- `--skip-fix` — do not auto-fix high-severity issues found during analysis

Example:

```bash
clawcontract full "staking contract for BNB with 10% APY" --chain bsc-testnet
```

---

## interact

```bash
clawcontract interact <address> <function> [args...] --chain <chain> [--value <wei>] [--file <source.sol>]
```

Calls a function on a deployed contract. Read-only functions (`view`/`pure`) execute without gas. State-changing functions execute as signed transactions.

ABI is resolved from stored deployment metadata or from `--file` if provided.

Use `--value <wei>` to send BNB with payable function calls.

Examples:

```bash
clawcontract interact 0xABC... name --chain bsc-testnet
clawcontract interact 0xABC... transfer 0xDEF... 1000 --chain bsc-testnet
clawcontract interact 0xABC... fundTrade 1 --value 100000000000000 --chain bsc-testnet
```

---

## list

```bash
clawcontract list [--chain <chain>] [--json]
```

Lists all stored deployment records. Shows address, contract name, chain, deployer, and deployment date.

Use `--chain <chain>` to filter by a specific chain. Use `--json` for machine-readable output (ABI excluded for brevity).

Examples:

```bash
clawcontract list
clawcontract list --chain bsc-testnet
clawcontract list --json
```

---

## delete

```bash
clawcontract delete <address> [--force]
```

Removes a deployment record from the local store. Shows deployment details and asks for confirmation. Orphaned ABI files are automatically cleaned up. Use `--force` to skip the confirmation prompt.

Examples:

```bash
clawcontract delete 0xABC...def
clawcontract delete 0xABC...def --force
```

---

## Notes

- Default chain is `bsc-testnet` if `--chain` is not specified.
- Generated contracts are written to `./contracts/` by default (override with `--output <dir>`).
- All commands except `delete` are fully non-interactive. `delete` prompts for confirmation unless `--force` is passed.
- Deployment metadata is saved to `.deployments/` in the contracts directory (directory-based store with deduplicated ABIs and fast index). Legacy `.deployments.json` files are auto-migrated.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sufnoobzac",
  "slug": "clawcontract",
  "displayName": "clawcontract",
  "latest": {
    "version": "1.0.8",
    "publishedAt": 1771074700485,
    "commit": "https://github.com/openclaw/skills/commit/375a3d1bd108913fc190a70adf3730bf24d4f63e"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1771005753442,
      "commit": "https://github.com/openclaw/skills/commit/6175b1ccf4cb3ee3de10f5dc082def662cec7da1"
    }
  ]
}
```

