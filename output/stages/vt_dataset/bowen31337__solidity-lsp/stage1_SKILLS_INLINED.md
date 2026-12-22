---
name: solidity-lsp
description: Solidity language server providing smart contract development support including compilation, linting, security analysis, and code intelligence for .sol files. Use when working with Ethereum smart contracts, Substrate pallets, or any Solidity code that needs compilation, security checks, gas optimization, or code navigation. Essential for ClawChain pallet development.
---

# Solidity LSP

Solidity language server integration providing comprehensive smart contract development support through solc (Solidity compiler) and solhint (linter).

## Capabilities

- **Compilation**: Compile Solidity smart contracts with solc
- **Linting**: Static analysis with solhint for best practices and security
- **Security**: Detect common vulnerabilities (reentrancy, overflow, etc.)
- **Gas optimization**: Identify expensive operations
- **Code intelligence**: Syntax highlighting, error detection
- **Supported extensions**: `.sol`

## Installation

Install Solidity compiler and linter:

```bash
# Solidity compiler
npm install -g solc

# Solidity linter
npm install -g solhint
```

Verify installation:
```bash
solcjs --version
solhint --version
```

## Usage

### Compile Solidity Contract

```bash
solcjs --bin --abi contract.sol
```

Compile with optimization:
```bash
solcjs --optimize --bin --abi contract.sol
```

### Lint Contract

Run solhint on a file:
```bash
solhint contracts/MyContract.sol
```

Run on entire project:
```bash
solhint 'contracts/**/*.sol'
```

### Security Analysis

solhint includes security rules by default. For advanced security analysis, consider:

```bash
# Install slither (requires Python)
pip3 install slither-analyzer

# Run security analysis
slither contracts/
```

## Configuration

### solhint Configuration

Create `.solhint.json` in project root:

```json
{
  "extends": "solhint:recommended",
  "rules": {
    "compiler-version": ["error", "^0.8.0"],
    "func-visibility": ["warn", {"ignoreConstructors": true}],
    "max-line-length": ["warn", 120],
    "not-rely-on-time": "warn",
    "avoid-low-level-calls": "warn",
    "no-inline-assembly": "warn"
  }
}
```

### Hardhat/Foundry Integration

For full development environments, see `references/frameworks.md`.

## Integration Pattern

When developing smart contracts:

1. **Write**: Edit Solidity code
2. **Lint**: Run `solhint` to catch issues early
3. **Compile**: Use `solcjs` to verify compilation
4. **Analyze**: Run security tools before deployment
5. **Test**: Write comprehensive unit tests

## Common Issues

- **Compiler version mismatch**: Specify pragma version in contract
- **Gas optimization**: Use `view`/`pure` where possible
- **Security**: Never use `tx.origin` for authentication
- **Best practices**: Follow Checks-Effects-Interactions pattern

## More Information

- [Solidity Documentation](https://docs.soliditylang.org/)
- [Solhint GitHub](https://github.com/protofire/solhint)
- [Solidity Security Best Practices](https://consensys.github.io/smart-contract-best-practices/)
- See `references/frameworks.md` for Hardhat/Foundry setup

## [Additional Markdown]

### references/frameworks.md

# Solidity Development Frameworks

## Hardhat

Full-featured Ethereum development environment.

### Installation

```bash
npm install --save-dev hardhat
npx hardhat
```

### Configuration

`hardhat.config.js`:
```javascript
module.exports = {
  solidity: "0.8.19",
  networks: {
    hardhat: {},
    sepolia: {
      url: process.env.SEPOLIA_URL,
      accounts: [process.env.PRIVATE_KEY]
    }
  }
};
```

### Commands

```bash
npx hardhat compile       # Compile contracts
npx hardhat test          # Run tests
npx hardhat node          # Start local node
npx hardhat run scripts/deploy.js --network sepolia
```

---

## Foundry

Fast Rust-based toolkit for Ethereum development.

### Installation

```bash
curl -L https://foundry.paradigm.xyz | bash
foundryup
```

### Project Structure

```
project/
├── src/          # Solidity contracts
├── test/         # Solidity tests
├── script/       # Deployment scripts
└── foundry.toml  # Configuration
```

### Commands

```bash
forge build           # Compile
forge test            # Run tests
forge test -vvv       # Verbose test output
forge coverage        # Code coverage
forge script script/Deploy.s.sol --broadcast
```

### Configuration

`foundry.toml`:
```toml
[profile.default]
src = "src"
out = "out"
libs = ["lib"]
solc_version = "0.8.19"
optimizer = true
optimizer_runs = 200
```

---

## Substrate/Ink! (for ClawChain)

Smart contracts on Substrate-based chains use ink!.

### Installation

```bash
cargo install cargo-contract --force
```

### Create Contract

```bash
cargo contract new my_contract
cd my_contract
cargo contract build
```

### Test

```bash
cargo test
```

### Deploy

```bash
cargo contract instantiate --constructor new \
  --args "initial_value" \
  --suri //Alice
```

---

## Comparison

| Framework | Language | Speed | Use Case |
|-----------|----------|-------|----------|
| Hardhat | JS/TS | Medium | Full-featured, plugins |
| Foundry | Rust | Fast | Testing, gas optimization |
| Ink! | Rust | Fast | Substrate/Polkadot chains |

**For ClawChain development**: Use ink! for on-chain pallets, Foundry for gas analysis of equivalent EVM logic.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "bowen31337",
  "slug": "solidity-lsp",
  "displayName": "Solidity LSP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770606397875,
    "commit": "https://github.com/openclaw/skills/commit/633f82fb8d44da06ee7b416fd200596a557b445b"
  },
  "history": []
}
```

