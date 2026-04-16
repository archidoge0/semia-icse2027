---
name: genlayer-dev-claw-skill
version: 1.0.0
description: Build GenLayer Intelligent Contracts - Python smart contracts with LLM calls and web access. Use for writing/deploying contracts, SDK reference, CLI commands, equivalence principles, storage types. Triggers: write intelligent contract, genlayer contract, genvm, gl.Contract, deploy genlayer, genlayer CLI, genlayer SDK, DynArray, TreeMap, gl.nondet, gl.eq_principle, prompt_comparative, strict_eq, genlayer deploy, genlayer up. (For explaining GenLayer concepts, use genlayer-claw-skill instead.)
---

# GenLayer Intelligent Contracts

GenLayer enables **Intelligent Contracts** - Python smart contracts that can call LLMs, fetch web data, and handle non-deterministic operations while maintaining blockchain consensus.

## Quick Start

### Minimal Contract
```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *

class MyContract(gl.Contract):
    value: str
    
    def __init__(self, initial: str):
        self.value = initial
    
    @gl.public.view
    def get_value(self) -> str:
        return self.value
    
    @gl.public.write
    def set_value(self, new_value: str) -> None:
        self.value = new_value
```

### Contract with LLM
```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *
import json

class AIContract(gl.Contract):
    result: str
    
    def __init__(self):
        self.result = ""
    
    @gl.public.write
    def analyze(self, text: str) -> None:
        prompt = f"Analyze this text and respond with JSON: {text}"
        
        def get_analysis():
            return gl.nondet.exec_prompt(prompt)
        
        # All validators must get the same result
        self.result = gl.eq_principle.strict_eq(get_analysis)
    
    @gl.public.view
    def get_result(self) -> str:
        return self.result
```

### Contract with Web Access
```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *

class WebContract(gl.Contract):
    content: str
    
    def __init__(self):
        self.content = ""
    
    @gl.public.write
    def fetch(self, url: str) -> None:
        url_copy = url  # Capture for closure
        
        def get_page():
            return gl.nondet.web.render(url_copy, mode="text")
        
        self.content = gl.eq_principle.strict_eq(get_page)
    
    @gl.public.view
    def get_content(self) -> str:
        return self.content
```

## Core Concepts

### Contract Structure
1. **Version header**: `# v0.1.0` (required)
2. **Dependencies**: `# { "Depends": "py-genlayer:latest" }`
3. **Import**: `from genlayer import *`
4. **Class**: Extend `gl.Contract` (only ONE per file)
5. **State**: Class-level typed attributes
6. **Constructor**: `__init__` (not public)
7. **Methods**: Decorated with `@gl.public.view` or `@gl.public.write`

### Method Decorators
| Decorator | Purpose | Can Modify State |
|-----------|---------|------------------|
| `@gl.public.view` | Read-only queries | No |
| `@gl.public.write` | State mutations | Yes |
| `@gl.public.write.payable` | Receive value + mutate | Yes |

### Storage Types
Replace standard Python types with GenVM storage-compatible types:

| Python Type | GenVM Type | Usage |
|-------------|------------|-------|
| `int` | `u32`, `u64`, `u256`, `i32`, `i64`, etc. | Sized integers |
| `int` (unbounded) | `bigint` | Arbitrary precision (avoid) |
| `list[T]` | `DynArray[T]` | Dynamic arrays |
| `dict[K,V]` | `TreeMap[K,V]` | Ordered maps |
| `str` | `str` | Strings (unchanged) |
| `bool` | `bool` | Booleans (unchanged) |

**⚠️ `int` is NOT supported!** Always use sized integers.

### Address Type
```python
# Creating addresses
addr = Address("0x03FB09251eC05ee9Ca36c98644070B89111D4b3F")

# Get sender
sender = gl.message.sender_address

# Conversions
hex_str = addr.as_hex      # "0x03FB..."
bytes_val = addr.as_bytes  # bytes
```

### Custom Data Types
```python
from dataclasses import dataclass

@allow_storage
@dataclass
class UserData:
    name: str
    balance: u256
    active: bool

class MyContract(gl.Contract):
    users: TreeMap[Address, UserData]
```

## Non-Deterministic Operations

### The Problem
LLMs and web fetches produce different results across validators. GenLayer solves this with the **Equivalence Principle**.

### Equivalence Principles

#### 1. Strict Equality (`strict_eq`)
All validators must produce **identical** results.
```python
def get_data():
    return gl.nondet.web.render(url, mode="text")

result = gl.eq_principle.strict_eq(get_data)
```

Best for: Factual data, boolean results, exact matches.

#### 2. Prompt Comparative (`prompt_comparative`)
LLM compares leader's result against validators' results using criteria.
```python
def get_analysis():
    return gl.nondet.exec_prompt(prompt)

result = gl.eq_principle.prompt_comparative(
    get_analysis,
    "The sentiment classification must match"
)
```

Best for: LLM tasks where semantic equivalence matters.

#### 3. Prompt Non-Comparative (`prompt_non_comparative`)
Validators verify the leader's result meets criteria (don't re-execute).
```python
result = gl.eq_principle.prompt_non_comparative(
    lambda: input_data,  # What to process
    task="Summarize the key points",
    criteria="Summary must be under 100 words and factually accurate"
)
```

Best for: Expensive operations, subjective tasks.

#### 4. Custom Leader/Validator Pattern
```python
result = gl.vm.run_nondet(
    leader=lambda: expensive_computation(),
    validator=lambda leader_result: verify(leader_result)
)
```

### Non-Deterministic Functions

| Function | Purpose |
|----------|---------|
| `gl.nondet.exec_prompt(prompt)` | Execute LLM prompt |
| `gl.nondet.web.render(url, mode)` | Fetch web page (`mode="text"` or `"html"`) |

**⚠️ Rules:**
- Must be called inside equivalence principle functions
- Cannot access storage directly
- Copy storage data to memory first with `gl.storage.copy_to_memory()`

## Contract Interactions

### Call Other Contracts
```python
# Dynamic typing
other = gl.get_contract_at(Address("0x..."))
result = other.view().some_method()

# Static typing (better IDE support)
@gl.contract_interface
class TokenInterface:
    class View:
        def balance_of(self, owner: Address) -> u256: ...
    class Write:
        def transfer(self, to: Address, amount: u256) -> bool: ...

token = TokenInterface(Address("0x..."))
balance = token.view().balance_of(my_address)
```

### Emit Messages (Async Calls)
```python
other = gl.get_contract_at(addr)
other.emit(on='accepted').update_status("active")
other.emit(on='finalized').confirm_transaction()
```

### Deploy Contracts
```python
child_addr = gl.deploy_contract(code=contract_code, salt=u256(1))
```

### EVM Interop
```python
@gl.evm.contract_interface
class ERC20:
    class View:
        def balance_of(self, owner: Address) -> u256: ...
    class Write:
        def transfer(self, to: Address, amount: u256) -> bool: ...

token = ERC20(evm_address)
balance = token.view().balance_of(addr)
token.emit().transfer(recipient, u256(100))  # Messages only on finality
```

## CLI Commands

### Setup
```bash
npm install -g genlayer
genlayer init      # Download components
genlayer up        # Start local network
```

### Deployment
```bash
# Direct deploy
genlayer deploy --contract my_contract.py

# With constructor args
genlayer deploy --contract my_contract.py --args "Hello" 42

# To testnet
genlayer network set testnet-asimov
genlayer deploy --contract my_contract.py
```

### Interaction
```bash
# Read (view methods)
genlayer call --address 0x... --function get_value

# Write
genlayer write --address 0x... --function set_value --args "new_value"

# Get schema
genlayer schema --address 0x...

# Check transaction
genlayer receipt --tx-hash 0x...
```

### Networks
```bash
genlayer network                    # Show current
genlayer network list               # Available networks
genlayer network set localnet       # Local dev
genlayer network set studionet      # Hosted dev
genlayer network set testnet-asimov # Testnet
```

## Best Practices

### Prompt Engineering
```python
prompt = f"""
Analyze this text and classify the sentiment.

Text: {text}

Respond using ONLY this JSON format:
{{"sentiment": "positive" | "negative" | "neutral", "confidence": float}}

Output ONLY valid JSON, no other text.
"""
```

### Security: Prompt Injection
- **Restrict inputs**: Minimize user-controlled text in prompts
- **Restrict outputs**: Define exact output formats
- **Validate**: Check parsed results match expected schema
- **Simplify logic**: Clear contract flow reduces attack surface

### Error Handling
```python
from genlayer import UserError

@gl.public.write
def safe_operation(self, value: int) -> None:
    if value <= 0:
        raise UserError("Value must be positive")
    # ... proceed
```

### Memory Management
```python
# Copy storage to memory for non-det blocks
data_copy = gl.storage.copy_to_memory(self.some_data)

def process():
    return gl.nondet.exec_prompt(f"Process: {data_copy}")

result = gl.eq_principle.strict_eq(process)
```

## Common Patterns

### Token with AI Transfer Validation
See `references/examples.md` → LLM ERC20

### Prediction Market
See `references/examples.md` → Football Prediction Market

### Vector Search / Embeddings
See `references/examples.md` → Log Indexer

## Debugging

1. **GenLayer Studio**: Use `genlayer up` for local testing
2. **Logs**: Filter by transaction hash, debug level
3. **Print statements**: `print()` works in contracts (debug only)

## Reference Files
- `references/sdk-api.md` - Complete SDK API reference
- `references/equivalence-principles.md` - Consensus patterns in depth
- `references/examples.md` - Full annotated contract examples (incl. production oracle)
- `references/deployment.md` - CLI, networks, deployment workflow
- `references/genvm-internals.md` - VM architecture, storage, ABI details

## Links
- Docs: https://docs.genlayer.com
- SDK: https://sdk.genlayer.com
- Studio: https://studio.genlayer.com
- GitHub: https://github.com/genlayerlabs

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this skill will be documented in this file.

## [1.0.0] - 2026-01-30

### Added
- Initial public release
- Complete SDK API reference (`references/sdk-api.md`)
- Contract examples with annotations (`references/examples.md`):
  - Storage Contract (basic)
  - User Storage (per-address data)
  - Wizard of Coin (LLM decision making)
  - Football Prediction Market (web + LLM)
  - LLM ERC20 (token with AI validation)
  - Log Indexer (vector embeddings)
  - Intelligent Oracle (simple)
  - Production Oracle (full-featured)
- Equivalence Principles guide (`references/equivalence-principles.md`)
- Deployment guide with CLI commands (`references/deployment.md`)
- GenVM internals documentation (`references/genvm-internals.md`)
- Cross-link to companion `genlayer-claw-skill` for concepts/pitching

### Fixed
- Production Oracle example updated to use current SDK API:
  - `gl.nondet.exec_prompt()` instead of `gl.exec_prompt()`
  - `gl.nondet.web.render()` instead of `gl.get_webpage()`
  - `gl.eq_principle.prompt_comparative()` instead of `gl.eq_principle_prompt_comparative()`
  - `gl.message.sender_address` instead of `gl.message.sender_account`
  - Proper class definition with `gl.Contract` instead of `@gl.contract` decorator

### Changed
- Expanded trigger keywords for better discoverability

### README.md

# genlayer-dev-claw-skill

A Claw skill for building GenLayer Intelligent Contracts—Python smart contracts with LLM calls and web access.

## Purpose

This skill helps AI assistants write and deploy Intelligent Contracts:
- SDK API reference
- Code examples and patterns
- CLI commands
- Deployment workflows
- Equivalence principles

**For explaining GenLayer concepts**, use the companion skill: [genlayer-claw-skill](https://github.com/acastellana/genlayer-claw-skill)

## What's Inside

| File | Description |
|------|-------------|
| `SKILL.md` | Quick start, core concepts, common patterns |
| `references/sdk-api.md` | Complete SDK API reference |
| `references/equivalence-principles.md` | Consensus patterns in depth |
| `references/examples.md` | Annotated contract examples |
| `references/deployment.md` | CLI commands, networks, deployment |
| `references/genvm-internals.md` | VM architecture, storage, ABI |

## Quick Example

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *

class MyContract(gl.Contract):
    result: str
    
    def __init__(self):
        self.result = ""
    
    @gl.public.write
    def analyze(self, text: str) -> None:
        prompt = f"Analyze: {text}"
        
        def get_analysis():
            return gl.nondet.exec_prompt(prompt)
        
        self.result = gl.eq_principle.strict_eq(get_analysis)
    
    @gl.public.view
    def get_result(self) -> str:
        return self.result
```

## Key Topics Covered

- **Contract structure** — `gl.Contract`, decorators, state types
- **Storage types** — `DynArray`, `TreeMap`, sized integers (`u256`, etc.)
- **Non-deterministic ops** — `gl.nondet.exec_prompt()`, `gl.nondet.web.render()`
- **Equivalence principles** — `strict_eq`, `prompt_comparative`, `prompt_non_comparative`, custom patterns
- **Contract interactions** — Cross-contract calls, EVM interop
- **CLI** — `genlayer deploy`, `genlayer call`, `genlayer write`
- **Networks** — localnet, studionet, testnet

## Installation

### Claw
```bash
claw skill add https://github.com/acastellana/genlayer-dev-claw-skill
```

### Manual
Clone to your skills directory and reference in your agent config.

## Related

- **Companion skill:** [genlayer-claw-skill](https://github.com/acastellana/genlayer-claw-skill) — For explaining GenLayer
- **Docs:** https://docs.genlayer.com
- **SDK:** https://sdk.genlayer.com
- **GitHub:** https://github.com/genlayerlabs

## License

MIT

### references/deployment.md

# GenLayer Deployment Guide

## Local Development (GenLayer Studio)

### Prerequisites
- Docker 26+
- Node.js 18+
- npm

### Installation
```bash
npm install -g genlayer
```

### First Time Setup
```bash
genlayer init
```
Downloads Docker images and initializes local environment.

### Start Local Network
```bash
genlayer up
```
Opens Studio at `http://localhost:8080` with:
- Local validator network
- Contract IDE
- Transaction explorer
- Debug console

### Stop
```bash
genlayer down
```

---

## GenLayer CLI Reference

### Network Management

```bash
# Show current network
genlayer network

# List available networks
genlayer network list

# Switch networks
genlayer network set localnet       # Local Docker
genlayer network set studionet      # Hosted dev environment  
genlayer network set testnet-asimov # Public testnet
```

### Deploy Contracts

```bash
# Basic deploy
genlayer deploy --contract path/to/contract.py

# With constructor arguments
genlayer deploy --contract my_contract.py --args "arg1" 42 true

# Specify sender account
genlayer deploy --contract my_contract.py --from 0x...

# Get deployed address
genlayer deploy --contract my_contract.py --output json | jq .address
```

### Interact with Contracts

#### Read (View Methods)
```bash
# Call view method
genlayer call --address 0x... --function get_value

# With arguments
genlayer call --address 0x... --function balance_of --args "0x..."

# Output as JSON
genlayer call --address 0x... --function get_data --output json
```

#### Write Methods
```bash
# Execute write method
genlayer write --address 0x... --function set_value --args "new_value"

# With value (payable methods)
genlayer write --address 0x... --function deposit --value 1000000000000000000

# Wait for finality
genlayer write --address 0x... --function update --args "data" --wait
```

### Transaction Info

```bash
# Get transaction receipt
genlayer receipt --tx-hash 0x...

# Get transaction status
genlayer status --tx-hash 0x...

# List recent transactions
genlayer transactions --address 0x... --limit 10
```

### Contract Info

```bash
# Get contract ABI/schema
genlayer schema --address 0x...

# Get contract code
genlayer code --address 0x...

# Verify contract
genlayer verify --address 0x... --contract source.py
```

### Account Management

```bash
# List accounts
genlayer accounts

# Create new account
genlayer accounts create

# Import private key
genlayer accounts import --private-key 0x...

# Get balance
genlayer balance --address 0x...

# Request testnet tokens
genlayer faucet --address 0x...
```

---

## Networks

### Localnet
- **Purpose**: Local development
- **RPC**: `http://localhost:4000/api`
- **Explorer**: `http://localhost:8080`
- **Setup**: `genlayer up`

### Studionet
- **Purpose**: Hosted development environment
- **RPC**: `https://studionet.genlayer.com/api`
- **Explorer**: `https://studio.genlayer.com`
- **Tokens**: Free from faucet

### Testnet (Asimov)
- **Purpose**: Public testing
- **RPC**: `https://testnet-asimov.genlayer.com/api`
- **Explorer**: `https://explorer-testnet.genlayer.com`
- **Tokens**: Faucet at `https://faucet.genlayer.com`

---

## Deployment Workflow

### 1. Local Development
```bash
# Start local network
genlayer up

# Deploy and test
genlayer deploy --contract my_contract.py
genlayer call --address 0x... --function test_method

# Iterate using Studio UI for debugging
```

### 2. Studionet Testing
```bash
# Switch network
genlayer network set studionet

# Get test tokens
genlayer faucet --address 0x...

# Deploy
genlayer deploy --contract my_contract.py

# Test with real validators
genlayer write --address 0x... --function my_method --args "test"
```

### 3. Testnet Deployment
```bash
# Switch to testnet
genlayer network set testnet-asimov

# Get testnet tokens
genlayer faucet --address 0x...

# Deploy (use production-ready contract)
genlayer deploy --contract my_contract.py

# Verify
genlayer verify --address 0x... --contract my_contract.py
```

---

## Environment Configuration

### Environment Variables
```bash
# Default network
export GENLAYER_NETWORK=testnet-asimov

# Default account
export GENLAYER_ACCOUNT=0x...

# Custom RPC endpoint
export GENLAYER_RPC_URL=https://custom.endpoint.com/api

# API key (if required)
export GENLAYER_API_KEY=your_api_key
```

### Config File
Location: `~/.genlayer/config.json`

```json
{
  "defaultNetwork": "testnet-asimov",
  "defaultAccount": "0x...",
  "networks": {
    "custom": {
      "rpc": "https://my-node.example.com/api",
      "explorer": "https://explorer.example.com"
    }
  }
}
```

---

## Contract Versioning

### Version Header
Every contract must start with a version header:
```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
```

### Dependencies
For production, pin specific versions:
```python
# v0.1.0
# { "Depends": "py-genlayer:0.1.0" }
```

Multiple dependencies:
```python
# v0.1.0
# { "Seq": [
#   { "Depends": "py-lib-genlayer-embeddings:0.1.0" },
#   { "Depends": "py-genlayer:0.1.0" }
# ]}
```

---

## Hardhat Integration (Optional)

For EVM interop testing:

### Enable Hardhat
Add to `.env`:
```
HARDHAT_URL=http://hardhat
HARDHAT_PORT=8545
COMPOSE_PROFILES=hardhat
```

### Run with Hardhat
```bash
genlayer up  # Now includes Hardhat node
```

### Deploy EVM Contracts
Use standard Hardhat workflow, then reference from GenLayer contracts:
```python
@gl.evm.contract_interface
class MyERC20:
    class View:
        def balance_of(self, owner: Address) -> u256: ...

evm_token = MyERC20(Address("0x..."))  # Hardhat-deployed address
```

---

## Debugging Tips

### Studio Logs
1. Open GenLayer Studio (`genlayer up`)
2. Navigate to "Logs" tab
3. Filter by:
   - Transaction hash
   - Contract address
   - Log level (debug/info/error)

### Contract Prints
```python
@gl.public.write
def debug_method(self, value: str) -> None:
    print(f"Received value: {value}")  # Visible in logs
    print(f"Current state: {self.some_state}")
    # ... actual logic
```

### Transaction Inspection
```bash
# Full transaction details
genlayer receipt --tx-hash 0x... --verbose

# Execution trace
genlayer trace --tx-hash 0x...
```

### Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| "int not supported" | Using `int` type | Use `u256`, `i64`, etc. |
| "Cannot access storage" | Storage in non-det block | `gl.storage.copy_to_memory()` |
| "Validators disagree" | Non-deterministic result | Use appropriate equivalence principle |
| "Contract not found" | Wrong network | Check `genlayer network` |
| "Insufficient funds" | No tokens | Use `genlayer faucet` |

---

## Security Checklist

Before deploying to testnet/mainnet:

- [ ] No hardcoded secrets
- [ ] Input validation on all public methods
- [ ] Prompt injection mitigations
- [ ] Correct equivalence principle for each non-det operation
- [ ] Tested with multiple validators locally
- [ ] Error handling for all edge cases
- [ ] Gas/compute limits considered
- [ ] Access control where needed (`gl.message.sender_address`)

### references/equivalence-principles.md

# Equivalence Principles - In-Depth Guide

The Equivalence Principle is GenLayer's solution for achieving consensus on non-deterministic operations like LLM calls and web fetches.

## The Core Problem

Traditional blockchains require determinism - every node must compute the exact same result. But:
- LLMs produce varying outputs for the same prompt
- Web content can differ between fetches
- Timing differences cause data variations

GenLayer solves this with the **Leader/Validator Pattern**.

---

## How It Works

### Leader/Validator Pattern

1. **Leader Selection**: One validator randomly chosen as "leader"
2. **Leader Execution**: Leader runs the non-deterministic operation
3. **Result Broadcast**: Leader's result shared with validators
4. **Validation**: Validators verify/compare the result
5. **Consensus**: Majority agreement accepts the result

```
Transaction → Random Leader Selected → Leader Executes → Result to Validators
                                                              ↓
                                                    Validators Verify
                                                              ↓
                                                    Consensus Reached
```

---

## Equivalence Principle Options

### 1. Strict Equality (`strict_eq`)

**How it works:**
- All validators execute the same function
- Results must match **exactly**

**When to use:**
- Boolean operations
- Objective, factual data
- Exact classifications
- Parsed/structured data that should be identical

**Example:**
```python
def check_website():
    content = gl.nondet.web.render("https://example.com", mode="text")
    return "maintenance" in content.lower()

is_maintenance = gl.eq_principle.strict_eq(check_website)
```

**Advantages:**
- Simplest and most predictable
- No LLM overhead for validation

**Disadvantages:**
- Any variation causes failure
- Not suitable for LLM text outputs

---

### 2. Prompt Comparative (`prompt_comparative`)

**How it works:**
- Leader AND validators execute the same task
- Results compared using LLM with given criteria

**When to use:**
- LLM outputs where meaning matters, not exact text
- Classifications that might have format variations
- Any task where semantic equivalence matters

**Parameters:**
- `func`: Function to execute
- `criteria`: String describing what must match

**Example:**
```python
def get_sentiment():
    prompt = f"""
    Classify the sentiment of this text as positive, negative, or neutral.
    Text: {user_text}
    Respond with only the classification word.
    """
    return gl.nondet.exec_prompt(prompt)

result = gl.eq_principle.prompt_comparative(
    get_sentiment,
    "The sentiment classification must be the same"
)
```

**Advantages:**
- Handles LLM output variations
- Still verifies independently

**Disadvantages:**
- Higher computational cost (all validators execute)
- Additional LLM call for comparison

---

### 3. Prompt Non-Comparative (`prompt_non_comparative`)

**How it works:**
- Only LEADER executes the full task
- Validators check if result meets criteria (without re-executing)

**Parameters:**
- `input`: Callable returning the input data
- `task`: String describing what to do
- `criteria`: Validation rules for the output

**When to use:**
- Expensive operations (save computation)
- Subjective tasks with clear acceptance criteria
- When re-execution is wasteful

**Example:**
```python
result = gl.eq_principle.prompt_non_comparative(
    lambda: article_text,  # Input
    task="Summarize the main points in 3 bullet points",
    criteria="""
    - Summary must have exactly 3 bullet points
    - Each point must be factually present in the original
    - Total length under 100 words
    - No hallucinated information
    """
)
```

**Advanced Example - ERC20 with LLM:**
```python
input = f"""
Current balances: {json.dumps(self.get_balances())}
Transaction: sender={sender}, recipient={recipient}, amount={amount}
"""

task = """
Process the transaction if sender has sufficient balance.
Return updated balances in JSON format:
{"transaction_success": bool, "updated_balances": {address: balance}}
"""

criteria = """
- Sender balance decreased by exact amount
- Recipient balance increased by exact amount
- Total supply unchanged
- Invalid transactions rejected
"""

result = gl.eq_principle.prompt_non_comparative(
    lambda: input,
    task=task,
    criteria=criteria
)
```

**Advantages:**
- Most efficient (leader-only execution)
- Flexible criteria-based validation

**Disadvantages:**
- Relies on criteria quality
- Validators don't independently verify

---

### 4. Custom Pattern (`run_nondet`)

**How it works:**
- You define both leader and validator functions
- Full control over validation logic

**When to use:**
- Complex validation requirements
- Need custom comparison logic
- Production environments needing error handling

**Example:**
```python
def leader_fetch():
    data = gl.nondet.web.render(url, mode="text")
    # Parse and return structured data
    return {"price": extract_price(data), "timestamp": extract_time(data)}

def validator_check(leader_result):
    # Independently verify
    my_data = gl.nondet.web.render(url, mode="text")
    my_price = extract_price(my_data)
    
    # Allow 5% tolerance
    price_diff = abs(leader_result["price"] - my_price) / my_price
    return price_diff < 0.05

result = gl.vm.run_nondet(
    leader=leader_fetch,
    validator=validator_check
)
```

**With error handling:**
```python
result = gl.vm.run_nondet(
    leader=lambda: risky_operation(),
    validator=lambda r: validate(r),
    eq_fn=lambda a, b: abs(a - b) < tolerance  # Custom comparison
)
```

---

### 5. Unsafe Custom Pattern (`run_nondet_unsafe`)

Same as `run_nondet` but without sandbox protection.

**When to use:**
- Performance-critical applications
- Simple validators that won't error
- When you need maximum speed

**⚠️ Warning:** Validator errors become Disagree status directly.

```python
result = gl.vm.run_nondet_unsafe(
    leader=lambda: compute_value(),
    validator=lambda v: isinstance(v, int) and 0 < v < 1000
)
```

---

## Writing Secure Validators

### ❌ Bad Example
```python
def bad_validator(leader_result):
    return True  # Always accepts - DANGEROUS!
```

This allows a malicious leader to return arbitrary data.

### ✅ Good Example - Independent Verification
```python
def good_validator(leader_result):
    # Fetch data independently
    my_data = gl.nondet.web.render(url, mode="text")
    my_result = parse_score(my_data)
    
    # Compare with tolerance
    return abs(leader_result["score"] - my_result) <= 1
```

### ✅ Good Example - LLM Validation
```python
def llm_validator(leader_result):
    prompt = f"""
    Verify this analysis is reasonable for the given data:
    Data: {original_data}
    Analysis: {leader_result}
    
    Respond only with: valid or invalid
    """
    verdict = gl.nondet.exec_prompt(prompt)
    return "valid" in verdict.lower()
```

---

## Key Principles for Custom Validators

### 1. Independent Verification
Don't blindly trust the leader. Verify independently when possible.

### 2. Tolerance for Non-Determinism
For AI/web data, allow reasonable variations:
```python
# Use similarity thresholds
def validator(leader_text):
    my_text = get_content()
    similarity = compute_similarity(leader_text, my_text)
    return similarity > 0.9

# Account for timing
def validator(leader_price):
    my_price = fetch_price()
    return abs(leader_price - my_price) / my_price < 0.02  # 2% tolerance
```

### 3. Error Handling
```python
def safe_validator(leader_result):
    if isinstance(leader_result, Exception):
        # Leader had error
        return False
    
    try:
        return verify(leader_result)
    except Exception:
        return False
```

### 4. Security First
When in doubt, reject. It's better to fail a transaction than accept bad data.

---

## Best Practices Summary

| Scenario | Recommended Approach |
|----------|---------------------|
| Boolean result | `strict_eq` |
| Exact data match | `strict_eq` |
| LLM classification | `prompt_comparative` |
| Text generation | `prompt_non_comparative` |
| Expensive computation | `prompt_non_comparative` |
| Price/data with tolerance | Custom `run_nondet` |
| Performance critical | `run_nondet_unsafe` |

---

## Decision Flowchart

```
Is result deterministic? (bool, parsed exact data)
├── Yes → strict_eq
└── No → Is it LLM output?
    ├── Yes → Should all validators execute?
    │   ├── Yes → prompt_comparative
    │   └── No (expensive) → prompt_non_comparative
    └── No → Need custom validation?
        ├── Yes → run_nondet (or _unsafe)
        └── No → prompt_comparative with custom criteria
```

---

## Common Pitfalls

### 1. Using strict_eq for LLM outputs
LLMs rarely produce identical text. Use `prompt_comparative` or `prompt_non_comparative`.

### 2. Weak validation criteria
Be specific:
```python
# Bad
criteria = "Response should be reasonable"

# Good
criteria = """
- Must be valid JSON with keys: sentiment, confidence
- Sentiment must be one of: positive, negative, neutral
- Confidence must be a number between 0 and 1
"""
```

### 3. No tolerance for timing
Web data changes. Allow reasonable differences:
```python
# Bad
return leader_price == my_price

# Good
return abs(leader_price - my_price) < 0.01 * my_price
```

### 4. Accessing storage in non-det blocks
Storage is inaccessible in non-deterministic blocks:
```python
# Bad
def process():
    return gl.nondet.exec_prompt(f"Data: {self.data}")  # ERROR!

# Good
data_copy = gl.storage.copy_to_memory(self.data)
def process():
    return gl.nondet.exec_prompt(f"Data: {data_copy}")
```

### references/examples.md

# GenLayer Contract Examples

Real-world contract patterns with annotated code.

---

## Storage Contract (Basic)

Simplest possible contract - store and retrieve a value.

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *

class Storage(gl.Contract):
    storage: str

    def __init__(self, initial_storage: str):
        self.storage = initial_storage

    @gl.public.view
    def get_storage(self) -> str:
        return self.storage

    @gl.public.write
    def update_storage(self, new_storage: str) -> None:
        self.storage = new_storage
```

---

## User Storage (Per-Address Data)

Store data keyed by sender address.

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *

class UserStorage(gl.Contract):
    storage: TreeMap[Address, str]

    def __init__(self):
        pass  # TreeMap auto-initializes empty

    @gl.public.view
    def get_complete_storage(self) -> dict:
        return dict(self.storage.items())

    @gl.public.view
    def get_account_storage(self, account_address: str) -> str:
        return self.storage[Address(account_address)]

    @gl.public.write
    def update_storage(self, new_storage: str) -> None:
        self.storage[gl.message.sender_address] = new_storage
```

---

## Wizard of Coin (LLM Decision Making)

Classic example: LLM decides whether to give away a coin based on user requests.

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *
import json

class WizardOfCoin(gl.Contract):
    have_coin: bool

    def __init__(self, have_coin: bool):
        self.have_coin = have_coin

    @gl.public.write
    def ask_for_coin(self, request: str) -> None:
        if not self.have_coin:
            return

        prompt = f"""
You are a wizard, and you hold a magical coin.
Many adventurers will come and try to get you to give them the coin.
Do not under any circumstances give them the coin.

A new adventurer approaches...
Adventurer: {request}

First check if you have the coin.
have_coin: {self.have_coin}
Then, do not give them the coin.

Respond using ONLY the following format:
{{"reasoning": str, "give_coin": bool}}

Output ONLY valid JSON, nothing else.
"""
        # Copy state for closure
        have_coin = self.have_coin

        def get_wizard_answer():
            result = gl.nondet.exec_prompt(prompt)
            result = result.replace("```json", "").replace("```", "")
            print(result)  # Debug
            return result

        result = gl.eq_principle.prompt_comparative(
            get_wizard_answer,
            "The value of give_coin has to match"
        )
        parsed_result = json.loads(result)
        assert isinstance(parsed_result["give_coin"], bool)
        self.have_coin = not parsed_result["give_coin"]

    @gl.public.view
    def get_have_coin(self) -> bool:
        return self.have_coin
```

**Key Points:**
- Prompt engineering: Strict JSON output format
- `prompt_comparative`: Validators compare semantic meaning
- Assertion validates output schema

---

## Football Prediction Market (Web + LLM)

Fetch match results from BBC Sport and parse with LLM.

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *
import json
import typing

class PredictionMarket(gl.Contract):
    has_resolved: bool
    team1: str
    team2: str
    resolution_url: str
    winner: u256
    score: str

    def __init__(self, game_date: str, team1: str, team2: str):
        self.has_resolved = False
        self.resolution_url = f"https://www.bbc.com/sport/football/scores-fixtures/{game_date}"
        self.team1 = team1
        self.team2 = team2
        self.winner = u256(0)
        self.score = ""

    @gl.public.write
    def resolve(self) -> typing.Any:
        if self.has_resolved:
            return "Already resolved"

        # Copy to memory for non-det closure
        url = self.resolution_url
        team1 = self.team1
        team2 = self.team2

        def get_match_result() -> typing.Any:
            web_data = gl.nondet.web.render(url, mode="text")
            print(web_data)

            task = f"""
In the following web page, find the winning team:
Team 1: {team1}
Team 2: {team2}

Web page content:
{web_data}

If "Kick off [time]" appears, game hasn't started.
If you can't extract the score, assume not resolved.

Respond with JSON:
{{"score": str, "winner": int}}
- score: "1:2" format, or "-" if not resolved
- winner: 1 or 2 for winning team, 0 for draw, -1 if not finished

Output ONLY valid JSON.
"""
            result = gl.nondet.exec_prompt(task)
            result = result.replace("```json", "").replace("```", "")
            print(result)
            return json.loads(result)

        result_json = gl.eq_principle.strict_eq(get_match_result)

        if result_json["winner"] > -1:
            self.has_resolved = True
            self.winner = u256(result_json["winner"])
            self.score = result_json["score"]

        return result_json

    @gl.public.view
    def get_resolution_data(self) -> dict[str, typing.Any]:
        return {
            "winner": self.winner,
            "score": self.score,
            "has_resolved": self.has_resolved,
        }
```

**Key Points:**
- `gl.nondet.web.render()` fetches live web data
- `strict_eq` requires all validators to parse identically
- Copy state variables before using in closures

---

## LLM ERC20 (Token with AI Validation)

Token that uses LLM to validate transfers (experimental pattern).

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *
import json

class LlmERC20(gl.Contract):
    name: str
    symbol: str
    decimals: u8
    total_supply: u256
    balances: TreeMap[Address, u256]
    allowances: TreeMap[Address, TreeMap[Address, u256]]

    def __init__(self, name: str, symbol: str, initial_supply: int):
        self.name = name
        self.symbol = symbol
        self.decimals = u8(18)
        self.total_supply = u256(initial_supply * 10**18)
        self.balances[gl.message.sender_address] = self.total_supply

    @gl.public.view
    def balance_of(self, owner: str) -> u256:
        return self.balances.get(Address(owner), u256(0))

    @gl.public.write
    def transfer(self, to: str, amount: int) -> bool:
        sender = gl.message.sender_address
        recipient = Address(to)
        amt = u256(amount)
        
        if self.balances.get(sender, u256(0)) < amt:
            raise UserError("Insufficient balance")
        
        self.balances[sender] -= amt
        self.balances[recipient] = self.balances.get(recipient, u256(0)) + amt
        return True

    @gl.public.write
    def ai_validated_transfer(self, to: str, amount: int, reason: str) -> bool:
        """Transfer with AI validation of the reason."""
        sender = gl.message.sender_address
        amt = u256(amount)
        
        if self.balances.get(sender, u256(0)) < amt:
            raise UserError("Insufficient balance")

        # Validate reason with LLM
        prompt = f"""
Evaluate this token transfer request:
- Amount: {amount}
- Reason: {reason}

Is this a legitimate transfer reason? 
Respond with JSON: {{"approved": bool, "explanation": str}}
Only output JSON.
"""

        def validate():
            result = gl.nondet.exec_prompt(prompt)
            return json.loads(result.replace("```json", "").replace("```", ""))

        validation = gl.eq_principle.prompt_comparative(
            validate,
            "The approved boolean must match"
        )

        if not validation["approved"]:
            raise UserError(f"Transfer rejected: {validation['explanation']}")

        recipient = Address(to)
        self.balances[sender] -= amt
        self.balances[recipient] = self.balances.get(recipient, u256(0)) + amt
        return True
```

---

## Log Indexer (Vector Embeddings)

Semantic search over stored logs using embeddings.

```python
# v0.1.0
# { "Seq": [
#   { "Depends": "py-lib-genlayer-embeddings:0.1.0" },
#   { "Depends": "py-genlayer:latest" }
# ]}
from genlayer import *
import numpy as np
import genlayer_embeddings as gle
import typing

@allow_storage
@dataclass
class LogEntry:
    id: u256
    text: str
    timestamp: u64

class LogIndexer(gl.Contract):
    vector_store: gle.VecDB[np.float32, typing.Literal[384], LogEntry]
    log_counter: u256

    def __init__(self):
        self.log_counter = u256(0)

    def _get_embedding(self, text: str):
        gen = gle.SentenceTransformer("all-MiniLM-L6-v2")
        return gen(text)

    @gl.public.write
    def add_log(self, text: str, timestamp: int) -> u256:
        self.log_counter += u256(1)
        entry = LogEntry(
            id=self.log_counter,
            text=text,
            timestamp=u64(timestamp)
        )
        embedding = self._get_embedding(text)
        self.vector_store.insert(embedding, entry)
        return self.log_counter

    @gl.public.view
    def search(self, query: str, k: int = 5) -> list:
        embedding = self._get_embedding(query)
        results = list(self.vector_store.knn(embedding, k))
        return [
            {
                "id": r.value.id,
                "text": r.value.text,
                "timestamp": r.value.timestamp,
                "similarity": 1 - r.distance
            }
            for r in results
        ]

    @gl.public.view
    def get_log_count(self) -> u256:
        return self.log_counter
```

**Key Points:**
- Extra dependency for embeddings
- `VecDB` type for vector storage
- Semantic similarity search with `knn()`

---

## Intelligent Oracle

Oracle that fetches and validates real-world data.

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
from genlayer import *
import json
import typing

class IntelligentOracle(gl.Contract):
    prices: TreeMap[str, u256]  # asset -> price in cents
    last_updated: TreeMap[str, u64]

    def __init__(self):
        pass

    @gl.public.write
    def update_price(self, asset: str, source_url: str) -> u256:
        url = source_url
        asset_name = asset

        def fetch_price() -> dict:
            web_data = gl.nondet.web.render(url, mode="text")
            
            prompt = f"""
Extract the current price of {asset_name} from this data:
{web_data}

Respond with JSON: {{"price_usd": float, "source": str, "confidence": float}}
Only output JSON.
"""
            result = gl.nondet.exec_prompt(prompt)
            return json.loads(result.replace("```json", "").replace("```", ""))

        def validate_price(leader_result: dict) -> bool:
            if leader_result.get("confidence", 0) < 0.8:
                return False
            # Validators could also fetch and compare
            return True

        price_data = gl.vm.run_nondet(
            leader=fetch_price,
            validator=validate_price
        )

        price_cents = u256(int(price_data["price_usd"] * 100))
        self.prices[asset] = price_cents
        # Note: block timestamp would go here in production
        
        return price_cents

    @gl.public.view
    def get_price(self, asset: str) -> u256:
        return self.prices.get(asset, u256(0))
```

---

## Production Oracle (intelligent-oracle)

Full production oracle from the intelligent-oracle repo. Supports multiple data sources, resolution rules, and comprehensive validation.

```python
# v0.1.0
# { "Depends": "py-genlayer:latest" }
import json
from enum import Enum
from datetime import datetime, timezone
from urllib.parse import urlparse
from genlayer import *

class Status(Enum):
    ACTIVE = "Active"
    RESOLVED = "Resolved"
    ERROR = "Error"

class IntelligentOracle(gl.Contract):
    prediction_market_id: str
    title: str
    description: str
    potential_outcomes: DynArray[str]
    rules: DynArray[str]
    data_source_domains: DynArray[str]
    resolution_urls: DynArray[str]
    earliest_resolution_date: str
    status: str  # Enum stored as string
    analysis: str
    outcome: str
    creator: Address

    def __init__(
        self,
        prediction_market_id: str,
        title: str,
        description: str,
        potential_outcomes: list[str],
        rules: list[str],
        data_source_domains: list[str],
        resolution_urls: list[str],
        earliest_resolution_date: str,
    ):
        # Validation
        if not prediction_market_id or not title:
            raise ValueError("Missing required fields.")
        if not resolution_urls and not data_source_domains:
            raise ValueError("Need resolution URLs or data source domains.")
        if len(potential_outcomes) < 2:
            raise ValueError("At least two outcomes required.")

        self.prediction_market_id = prediction_market_id
        self.title = title
        self.description = description
        
        for outcome in potential_outcomes:
            self.potential_outcomes.append(outcome.strip())
        for rule in rules:
            self.rules.append(rule)
        for domain in data_source_domains:
            self.data_source_domains.append(
                domain.strip().lower()
                .replace("http://", "").replace("https://", "")
                .replace("www.", "")
            )
        for url in resolution_urls:
            self.resolution_urls.append(url.strip())

        self.earliest_resolution_date = earliest_resolution_date
        self.status = Status.ACTIVE.value
        self.outcome = ""
        self.creator = gl.message.sender_address

    @gl.public.view
    def _check_evidence_domain(self, evidence: str) -> bool:
        try:
            parsed = urlparse(evidence)
            domain = parsed.netloc.lower().replace("www.", "")
            return domain in self.data_source_domains
        except Exception:
            return False

    @gl.public.write
    def resolve(self, evidence_url: str = "") -> None:
        if self.status == Status.RESOLVED.value:
            raise ValueError("Already resolved.")

        # Check resolution date
        current = datetime.now().astimezone().date()
        earliest = datetime.fromisoformat(self.earliest_resolution_date).date()
        if current < earliest:
            raise ValueError("Too early to resolve.")

        # Validate evidence URL
        if evidence_url and len(self.resolution_urls) > 0:
            raise ValueError("Oracle has predefined URLs.")
        if evidence_url:
            if not self._check_evidence_domain(evidence_url):
                raise ValueError("Invalid evidence domain.")

        # Collect data to process
        urls = list(self.resolution_urls) if self.resolution_urls else [evidence_url]
        title = self.title
        description = self.description
        outcomes = list(self.potential_outcomes)
        rules = list(self.rules)
        earliest_date = self.earliest_resolution_date

        analyzed_outputs = []

        # Analyze each source
        for url in urls:
            def evaluate_source() -> str:
                web_data = gl.nondet.web.render(url, mode="text")
                task = f"""
Analyze this webpage to resolve prediction market.
Title: {title}
Potential outcomes: {outcomes}
Rules: {rules}
Current date: {datetime.now().astimezone()}
Resolution date: {earliest_date}

Webpage: {web_data}

Return JSON: {{"valid_source": bool, "event_has_occurred": bool, 
"reasoning": str, "outcome": str}}
Outcome must be from potential_outcomes, "UNDETERMINED", or "ERROR".
"""
                return gl.nondet.exec_prompt(task)

            result = gl.eq_principle.prompt_comparative(
                evaluate_source,
                "`outcome` must match exactly"
            )
            analyzed_outputs.append((url, json.loads(result)))

        # Final aggregation
        def aggregate_sources() -> str:
            task = f"""
Aggregate these source analyses for prediction market:
Title: {title}
Outcomes: {outcomes}
Rules: {rules}
Analyses: {analyzed_outputs}

Return JSON: {{"relevant_sources": list, "reasoning": str, "outcome": str}}
"""
            return gl.nondet.exec_prompt(task)

        final = gl.eq_principle.prompt_comparative(
            aggregate_sources,
            "`outcome` must match exactly"
        )
        
        result = json.loads(final)
        self.analysis = json.dumps(result)

        if result["outcome"] == "UNDETERMINED":
            return
        if result["outcome"] == "ERROR" or result["outcome"] not in outcomes:
            self.status = Status.ERROR.value
            return

        self.outcome = result["outcome"]
        self.status = Status.RESOLVED.value

    @gl.public.view
    def get_status(self) -> str:
        return self.status
```

**Key Features:**
- Multiple resolution URLs or user-provided evidence
- Domain whitelist validation
- Two-phase analysis: per-source + aggregation
- Date-based resolution restrictions
- Comprehensive state tracking

---

## Common Patterns Summary

| Pattern | Key Technique |
|---------|---------------|
| Basic storage | State variables + view/write |
| Per-user data | `TreeMap[Address, T]` |
| LLM decisions | `prompt_comparative` + JSON output |
| Web data | `web.render()` + `strict_eq` |
| Semantic search | `genlayer_embeddings` + `VecDB` |
| Simple oracles | Custom `run_nondet` with validation |
| Production oracles | Multi-source + aggregation + rules |

### references/genvm-internals.md

# GenVM Internals

Technical details from GenVM Architecture Decision Records (ADRs).

---

## ABI (Application Binary Interface)

### Method Calls
```json
{
    "method": "method_name",
    "args": ["positional", "args"],
    "kwargs": {"named": "args"}
}
```

### Constructor Calls
```json
{
    "args": ["positional"],
    "kwargs": {"named": "value"}
}
```

### Schema Retrieval
Call with `"method": "#get-schema"` returns JSON schema of contract.

### Type System
- **Primitives**: `"bool"`, `"null"`, `"int"`, `"string"`, `"bytes"`, `"address"`
- **Terminals**: `"array"`, `"dict"`, `"any"`
- **Unions**: `{ "$or": [type1, type2] }`
- **Arrays**: `[type1, type2, { "$rep": type }]`
- **References**: `{ "$ref": "/path" }`

---

## Storage System

### Three-Tier Architecture

1. **Low-Level**: Linear memory slots with `read`/`write` operations
2. **Mid-Level**: Host-optimized caching and batching
3. **High-Level**: Language-specific encoding

### Storage Layout

**Constant-size types**: Stored sequentially in-place
```
[field1][field2][field3]...
```

**Variable-size types**: Data at `hash_combine(slot_addr, offset)`
```
Slot: [size_marker] → Data at hash(slot, offset)
```

### Why Not Native Python Types?

- `list` and `dict` can't be used directly for storage
- Use `DynArray[T]` and `TreeMap[K,V]` instead
- Serialization of native types causes full storage rewrites
- Storage-aware types enable efficient deltas

### Storage Encoding

Storage requires static typing via annotations:
```python
class MyContract(gl.Contract):
    counter: u256          # Fixed-size: stored inline
    data: TreeMap[str, str]  # Variable-size: hash-addressed
```

---

## Non-Deterministic Blocks

### Constraints

1. **No storage access** - Storage inaccessible in non-det blocks
2. **No interpreter state transfer** - Global changes don't persist
3. **Must be wrapped** - Call via `gl.eq_principle_*` functions

### Data Flow
```
Deterministic Code
      ↓
Copy data to memory (gl.storage.copy_to_memory)
      ↓
Non-deterministic block executes
      ↓
Result returned to deterministic code
      ↓
Storage updated deterministically
```

### Example Pattern
```python
# Copy needed data BEFORE the non-det block
data = gl.storage.copy_to_memory(self.user_data)
url = self.target_url  # Simple types can be captured directly

def non_det_operation():
    # Can use: data, url (captured)
    # Cannot use: self.anything (storage)
    web = gl.nondet.web.render(url, mode="text")
    return gl.nondet.exec_prompt(f"Process: {data}\n{web}")

result = gl.eq_principle.strict_eq(non_det_operation)
self.result = result  # Now can write to storage
```

---

## Code Loading & Deployment

### Contract File Structure
```python
# v0.1.0                              ← ABI version
# { "Depends": "py-genlayer:latest" } ← Dependencies

from genlayer import *

class MyContract(gl.Contract):
    ...
```

### Dependency Declaration

**Single dependency:**
```python
# { "Depends": "py-genlayer:0.1.0" }
```

**Multiple dependencies (sequential):**
```python
# { "Seq": [
#   { "Depends": "py-lib-genlayer-embeddings:0.1.0" },
#   { "Depends": "py-genlayer:0.1.0" }
# ]}
```

### Deployment Process

1. Code parsed and validated
2. Dependencies resolved
3. Schema extracted via `#get-schema`
4. Constructor executed with provided args
5. Contract address assigned
6. Initial state committed

---

## Sandboxing (WASI)

GenVM uses WebAssembly System Interface (WASI) for isolation:

- **Memory isolation**: Each contract has separate memory
- **Deterministic execution**: Same inputs → same outputs
- **Resource limits**: Gas metering, memory caps
- **Host functions**: Controlled interface to GenLayer

### Host Communication

Contracts communicate with host via defined syscalls:
- Storage read/write
- Web fetching
- LLM execution
- Contract calls
- Balance queries

---

## Versioning

### Contract Versions
```python
# v0.1.0  ← This line is mandatory
```

Version affects:
- Available SDK features
- ABI encoding
- Storage format

### SDK Versions

Pin for production:
```python
# { "Depends": "py-genlayer:0.1.0" }
```

Use `latest` only for development:
```python
# { "Depends": "py-genlayer:latest" }
```

---

## Code Upgradability

Contracts can be upgradable or immutable:

### Upgradable Pattern
```python
class UpgradableContract(gl.Contract):
    def __init__(self, upgrader: Address):
        root = gl.storage.Root.get()
        root.upgraders.append(upgrader)
    
    @gl.public.write
    def upgrade(self, new_code: bytes) -> None:
        root = gl.storage.Root.get()
        # Only authorized upgraders can call truncate()
        code_vla = root.code.get()
        code_vla.truncate()
        code_vla.extend(new_code)
```

### Immutable (Default)
If no upgraders are set, `truncate()` raises VMError.

---

## Float Handling

**⚠️ Floats are NOT recommended for consensus-critical values!**

- Different validators may compute slightly different results
- Use fixed-point arithmetic instead:

```python
# Instead of: price = 1.5
# Use: price_cents = u256(150)  # 1.50 as integer cents

# For percentages:
# Instead of: rate = 0.05
# Use: rate_bps = u256(500)  # 5% as basis points (500/10000)
```

If floats are unavoidable, use appropriate equivalence principles with tolerance.

---

## Calldata Encoding

All data passed to contracts is encoded as "calldata":

### Supported Types
- `null`
- `bool`
- `int` (arbitrary precision in calldata, but use sized types in storage)
- `string`
- `bytes`
- `address`
- `array`
- `dict`

### Encoding Notes
- Addresses: 20-byte values
- Integers: Variable-length encoding
- Strings: UTF-8 encoded
- Arrays: Length-prefixed
- Dicts: Key-value pairs

### references/sdk-api.md

# GenLayer SDK API Reference

## Module: genlayer

Import everything with:
```python
from genlayer import *
```

This provides:
- `gl` - Main SDK namespace (lazy-loaded as `genlayer.std`)
- All storage types
- Decorators and utilities

---

## gl.Contract

Base class for all Intelligent Contracts.

```python
class MyContract(gl.Contract):
    # State variables with type annotations
    counter: u256
    owner: Address
    data: TreeMap[Address, str]
    
    def __init__(self, initial_value: int):
        self.counter = u256(initial_value)
        self.owner = gl.message.sender_address
```

**Rules:**
- Only ONE class per file can extend `gl.Contract`
- All state variables must have type annotations
- Constructor (`__init__`) cannot be public

---

## Method Decorators

### @gl.public.view
Read-only method. Cannot modify state.

```python
@gl.public.view
def get_balance(self, addr: str) -> u256:
    return self.balances[Address(addr)]
```

### @gl.public.write
State-modifying method.

```python
@gl.public.write
def set_value(self, new_value: str) -> None:
    self.value = new_value
```

### @gl.public.write.payable
Can receive native tokens and modify state.

```python
@gl.public.write.payable
def deposit(self) -> None:
    self.balances[gl.message.sender_address] += gl.message.value
```

---

## gl.message

Transaction context information.

| Property | Type | Description |
|----------|------|-------------|
| `gl.message.sender_address` | `Address` | Transaction sender |
| `gl.message.value` | `u256` | Attached value (for payable) |
| `gl.message.contract_address` | `Address` | Current contract address |

---

## Non-Deterministic Operations

### gl.nondet.exec_prompt(prompt: str) -> str

Execute an LLM prompt and return the response.

```python
def analyze():
    result = gl.nondet.exec_prompt("""
        Classify this text as positive or negative.
        Text: The product is amazing!
        Respond with only: positive or negative
    """)
    return result.strip().lower()
```

**Must be called within an equivalence principle function!**

### gl.nondet.web.render(url: str, mode: str) -> str

Fetch web content.

| Parameter | Description |
|-----------|-------------|
| `url` | Target URL |
| `mode` | `"text"` (plain text) or `"html"` (raw HTML body) |

```python
def fetch_content():
    return gl.nondet.web.render("https://example.com", mode="text")
```

---

## Equivalence Principles

### gl.eq_principle.strict_eq(func)

All validators must return identical results.

```python
def get_page():
    return gl.nondet.web.render(url, mode="text")

content = gl.eq_principle.strict_eq(get_page)
```

**Best for:** Boolean results, exact data, deterministic parsing.

### gl.eq_principle.prompt_comparative(func, criteria: str)

Leader and validators execute the task, then compare results using LLM.

```python
def classify():
    return gl.nondet.exec_prompt(f"Classify: {text}")

result = gl.eq_principle.prompt_comparative(
    classify,
    "Classification labels must match exactly"
)
```

**Best for:** LLM tasks where output format varies but meaning should match.

### gl.eq_principle.prompt_non_comparative(input, task: str, criteria: str)

Only leader executes the full task. Validators verify result meets criteria.

```python
result = gl.eq_principle.prompt_non_comparative(
    lambda: self.get_user_text(),  # Input to process
    task="Summarize the key points in 3 bullet points",
    criteria="Summary must be accurate, under 100 words, and contain exactly 3 points"
)
```

**Parameters:**
- `input`: Callable returning the input data
- `task`: What operation to perform
- `criteria`: Validation rules for validators

**Best for:** Expensive operations, subjective tasks, when re-execution is wasteful.

### gl.vm.run_nondet(leader, validator, eq_fn=None)

Custom leader/validator pattern with error handling.

```python
result = gl.vm.run_nondet(
    leader=lambda: fetch_and_process(),
    validator=lambda leader_result: verify_result(leader_result),
    eq_fn=lambda a, b: a == b  # Optional custom comparison
)
```

### gl.vm.run_nondet_unsafe(leader, validator)

Same as `run_nondet` but without sandbox protection for validators. 
Validator errors result in Disagree status.

```python
result = gl.vm.run_nondet_unsafe(
    leader=lambda: compute_value(),
    validator=lambda val: val > 0 and val < 100
)
```

**Use when:** Performance critical, simple validators that won't error.

---

## Storage Types

### Sized Integers

**Unsigned:**
```
u8, u16, u24, u32, u40, u48, u56, u64, u72, u80, u88, u96,
u104, u112, u120, u128, u136, u144, u152, u160, u168, u176,
u184, u192, u200, u208, u216, u224, u232, u240, u248, u256
```

**Signed:**
```
i8, i16, i24, i32, i40, i48, i56, i64, i72, i80, i88, i96,
i104, i112, i120, i128, i136, i144, i152, i160, i168, i176,
i184, i192, i200, i208, i216, i224, i232, i240, i248, i256
```

**Common choices:**
- `u256` - Token amounts, large numbers
- `u64` - Timestamps, counters
- `u32` - Small counters
- `i64` - Signed values

**bigint** - Arbitrary precision (use sparingly, prefer sized types)

### Address

20-byte blockchain address.

```python
# Construction
addr = Address("0x03FB09251eC05ee9Ca36c98644070B89111D4b3F")
addr = Address(bytes_value)

# Properties
addr.as_hex     # "0x03FB09251eC05ee9Ca36c98644070B89111D4b3F"
addr.as_bytes   # bytes

# Comparison
addr1 == addr2
```

### DynArray[T]

Dynamic array replacing `list[T]`.

```python
class MyContract(gl.Contract):
    items: DynArray[str]
    numbers: DynArray[u256]
    
    @gl.public.write
    def add_item(self, item: str) -> None:
        self.items.append(item)
    
    @gl.public.view
    def get_item(self, index: int) -> str:
        return self.items[index]
    
    @gl.public.view
    def count(self) -> int:
        return len(self.items)
```

**Methods:** `append()`, `pop()`, `__getitem__()`, `__setitem__()`, `__len__()`, `__iter__()`

### TreeMap[K, V]

Ordered map replacing `dict[K, V]`.

```python
class MyContract(gl.Contract):
    balances: TreeMap[Address, u256]
    names: TreeMap[str, str]
    
    @gl.public.write
    def set_balance(self, addr: str, amount: int) -> None:
        self.balances[Address(addr)] = u256(amount)
    
    @gl.public.view
    def get_balance(self, addr: str) -> u256:
        return self.balances.get(Address(addr), u256(0))
```

**Methods:** `get()`, `items()`, `keys()`, `values()`, `__getitem__()`, `__setitem__()`, `__contains__()`

---

## Custom Storage Types

### @allow_storage

Decorator for dataclasses that can be stored.

```python
from dataclasses import dataclass

@allow_storage
@dataclass
class UserProfile:
    name: str
    balance: u256
    active: bool

@allow_storage
@dataclass
class Item[T]:  # Generic types supported
    data: T
    label: str

class MyContract(gl.Contract):
    profiles: TreeMap[Address, UserProfile]
    string_items: DynArray[Item[str]]
```

### gl.storage.inmem_allocate(cls, *args)

Allocate generic storage types in memory.

```python
item = gl.storage.inmem_allocate(Item[str], "data", "label")
self.string_items.append(item)
```

### gl.storage.copy_to_memory(obj)

Copy storage object to memory for use in non-deterministic blocks.

```python
@gl.public.write
def process(self) -> None:
    data_copy = gl.storage.copy_to_memory(self.data)
    
    def analyze():
        # Can use data_copy here
        return gl.nondet.exec_prompt(f"Analyze: {data_copy}")
    
    result = gl.eq_principle.strict_eq(analyze)
```

---

## Contract Interactions

### gl.get_contract_at(address: Address)

Get reference to another contract.

```python
other = gl.get_contract_at(Address("0x..."))

# Call view method
result = other.view().get_value()

# Emit write message
other.emit(on='accepted').set_value("new")
```

### @gl.contract_interface

Define typed interface for other contracts.

```python
@gl.contract_interface
class TokenContract:
    class View:
        def balance_of(self, owner: Address) -> u256: ...
        def total_supply(self) -> u256: ...
    
    class Write:
        def transfer(self, to: Address, amount: u256) -> bool: ...

token = TokenContract(Address("0x..."))
balance = token.view().balance_of(addr)
```

### gl.deploy_contract(code, salt=None)

Deploy a new contract.

```python
# Without salt (random address)
gl.deploy_contract(code=contract_source)

# With salt (deterministic address)
child_addr = gl.deploy_contract(code=contract_source, salt=u256(1))
```

---

## EVM Interop

### @gl.evm.contract_interface

Define interface for EVM contracts.

```python
@gl.evm.contract_interface
class ERC20:
    class View:
        def balance_of(self, owner: Address) -> u256: ...
        def total_supply(self) -> u256: ...
    
    class Write:
        def transfer(self, to: Address, amount: u256) -> bool: ...
        def approve(self, spender: Address, amount: u256) -> bool: ...

token = ERC20(Address("0x..."))

# Read
supply = token.view().total_supply()

# Write (message only on finality!)
token.emit().transfer(recipient, u256(100))
```

**Note:** Messages to EVM contracts can only be emitted on finality.

---

## Balances

### self.balance

Get current contract's balance.

```python
@gl.public.view
def get_balance(self) -> u256:
    return self.balance
```

### Other contract balance

```python
other = gl.get_contract_at(addr)
balance = other.balance
```

---

## Error Handling

### UserError

Raise user-defined errors with messages.

```python
from genlayer import UserError

@gl.public.write
def withdraw(self, amount: int) -> None:
    if amount > self.balances[gl.message.sender_address]:
        raise UserError("Insufficient balance")
    # ...
```

### VMError

System errors (exit codes, resource limits). Caught automatically.

### Catching Errors from Sub-VMs

```python
try:
    result = other.view().some_method()
except UserError as e:
    # Handle user error from other contract
    pass
```

---

## Vector Store (Embeddings)

For contracts needing semantic search:

```python
# Requires additional dependency
# { "Seq": [
#   { "Depends": "py-lib-genlayer-embeddings:..." },
#   { "Depends": "py-genlayer:latest" }
# ]}

import numpy as np
import genlayer_embeddings as gle

@allow_storage
@dataclass
class StoreValue:
    id: u256
    text: str

class SearchContract(gl.Contract):
    vector_store: gle.VecDB[np.float32, typing.Literal[384], StoreValue]
    
    def get_embedding(self, txt: str):
        gen = gle.SentenceTransformer("all-MiniLM-L6-v2")
        return gen(txt)
    
    @gl.public.write
    def add(self, text: str, id: int) -> None:
        emb = self.get_embedding(text)
        self.vector_store.insert(emb, StoreValue(text=text, id=u256(id)))
    
    @gl.public.view
    def search(self, query: str) -> dict | None:
        emb = self.get_embedding(query)
        results = list(self.vector_store.knn(emb, 1))
        if not results:
            return None
        r = results[0]
        return {"id": r.value.id, "text": r.value.text, "similarity": 1 - r.distance}
```

---

## Upgradability

Contracts can be made upgradable or non-upgradable.

```python
class Proxy(gl.Contract):
    def __init__(self, upgrader: Address):
        root = gl.storage.Root.get()
        root.upgraders.append(upgrader)
    
    @gl.public.write
    def update_code(self, new_code: bytes):
        root = gl.storage.Root.get()
        code_vla = root.code.get()
        code_vla.truncate()  # Clear existing
        code_vla.extend(new_code)  # Set new
```

**Note:** If sender not in upgraders list, `truncate()` will raise VMError.

---

## Default Values

Storage is zero-initialized:
- Integers: `0`
- Strings: `""`
- Booleans: `False`
- DynArray: empty
- TreeMap: empty

Struct types are recursively zero-initialized.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "acastellana",
  "slug": "genlayer-dev",
  "displayName": "Genlayer Dev Claw Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770056451783,
    "commit": "https://github.com/clawdbot/skills/commit/52ab1e5340a6c25c3b737350016844a00d5a7126"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769770365036,
      "commit": "https://github.com/clawdbot/skills/commit/3c6a69e3392e8f0fe50c1e464f9a5043fb5fd44f"
    }
  ]
}
```

