---
name: genlayer-claw-skill
version: 1.0.0
description: Understand and explain GenLayer - the AI-native blockchain for trustless decision-making. Use for investor pitches, protocol explanations, architecture questions, consensus mechanics, positioning, and ecosystem discussions. Triggers: explain genlayer, what is genlayer, genlayer thesis, optimistic democracy, genlayer pitch, genlayer architecture, condorcet jury theorem, equivalence principle, AI blockchain, trustless AI. (For writing contracts, use genlayer-dev-claw-skill instead.)
---

# GenLayer Knowledge Skill

GenLayer is a decentralized protocol where multiple LLMs reach consensus on complex tasks and decisions—the first AI-native blockchain.

## When to Use This Skill

- Explaining GenLayer to investors, developers, or partners
- Writing about the protocol, architecture, or vision
- Understanding consensus mechanics (Optimistic Democracy)
- Technical architecture questions
- Ecosystem/product discussions
- Pitch decks and positioning

**For writing/deploying Intelligent Contracts** → use `genlayer-dev-claw-skill`

## Quick Reference

**Tagline:** The intelligence layer of the Internet

**One-liner:**
> Bitcoin is trustless money. Ethereum is trustless apps. GenLayer is trustless decision-making.

**What it does:** Enables smart contracts (called "Intelligent Contracts") to natively access the Internet, process natural language, and make subjective decisions through AI-powered validator consensus.

## Core Concepts

| Concept | Description |
|---------|-------------|
| **Intelligent Contracts** | AI-powered smart contracts in Python that can reason, access web data, and handle non-deterministic operations |
| **Optimistic Democracy** | Consensus mechanism using multiple LLMs + Condorcet Jury Theorem for trustless decision-making |
| **Equivalence Principle** | How validators agree on "equivalent" outputs despite non-deterministic AI results |
| **GenVM** | The execution environment for Intelligent Contracts |
| **GEN Token** | Native token for staking, gas, and governance |

## Files in This Skill

| File | Use For |
|------|---------|
| `overview.md` | What GenLayer is, mission, positioning |
| `thesis.md` | Philosophical foundation: trust, AI, why GenLayer exists |
| `architecture.md` | Technical components, GenVM, validators, rollup integration |
| `consensus.md` | Optimistic Democracy, Equivalence Principle, appeals, slashing |
| `intelligent-contracts.md` | High-level developer concepts |
| `staking.md` | Validator/delegator economics |
| `use-cases.md` | What you can build |

## Elevator Pitches

### 30 seconds (technical)
GenLayer is a blockchain where validators run LLMs to reach consensus on complex, non-deterministic tasks. Smart contracts can access the web, understand natural language, and make subjective decisions—all validated by multiple AI models using game theory to converge on truth.

### 30 seconds (business)
GenLayer enables a new class of applications that need trustless AI decision-making: prediction markets on subjective events, AI-powered DAOs, automated dispute resolution, and performance-based contracts that verify real-world outcomes without human intervention.

### One sentence for crypto people
"It's like having a decentralized, incorruptible AI judge that can read the internet and understand context."

### One sentence for AI people
"It's infrastructure for AI agents to make binding agreements and resolve disputes without trusting any single model."

## Key Differentiators

| vs. Oracles | vs. Other AI Chains |
|-------------|---------------------|
| No pre-defined data feeds | Native LLM consensus, not just inference |
| Contracts can fetch any URL | Subjective decisions, not just compute |
| Natural language understanding | Game-theoretic truth convergence |
| No oracle setup required | Python-native development |

## Key Links

- [Documentation](https://docs.genlayer.com)
- [SDK](https://sdk.genlayer.com)
- [GitHub](https://github.com/genlayerlabs)
- [Discord](https://discord.gg/8Jm4v89VAu)
- [Telegram](https://t.me/genlayer)
- [Jury Theorem Simulator](https://jury-theorem.genlayer.com)

## Companion Skill

**`genlayer-dev-claw-skill`** — For actually building Intelligent Contracts:
- SDK API reference
- Code examples
- CLI commands
- Deployment guides

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to this skill will be documented in this file.

## [1.0.0] - 2026-01-30

### Added
- Initial public release
- Core documentation files:
  - `overview.md` - What GenLayer is, mission, positioning
  - `thesis.md` - Philosophical foundation: trust, AI, why GenLayer exists
  - `architecture.md` - Technical components, GenVM, validators, rollup integration
  - `consensus.md` - Optimistic Democracy, Equivalence Principle, appeals, slashing
  - `intelligent-contracts.md` - High-level developer concepts
  - `staking.md` - Validator/delegator economics
  - `use-cases.md` - What you can build
- Elevator pitches for different audiences (technical, business, crypto, AI)
- Key differentiators vs oracles and other AI chains
- Cross-link to companion `genlayer-dev-claw-skill` for building contracts

### Changed
- Expanded trigger keywords for better discoverability

### README.md

# genlayer-claw-skill

A Claw skill for understanding and explaining GenLayer—the first AI-native blockchain for trustless decision-making.

## Purpose

This skill helps AI assistants explain GenLayer to:
- Investors and partners
- Developers exploring the ecosystem
- Anyone curious about the protocol

**For writing/deploying Intelligent Contracts**, use the companion skill: [genlayer-dev-claw-skill](https://github.com/acastellana/genlayer-dev-claw-skill)

## What's Inside

| File | Description |
|------|-------------|
| `SKILL.md` | Quick reference, elevator pitches, when to use |
| `overview.md` | What GenLayer is, how it works, why it matters |
| `thesis.md` | The philosophical foundation: trust, AI, and mechanism design |
| `architecture.md` | GenVM, validators, rollup integration, network parameters |
| `consensus.md` | Optimistic Democracy, Equivalence Principle, appeals, slashing |
| `intelligent-contracts.md` | High-level concepts for developers |
| `staking.md` | Validator/delegator economics and operations |
| `use-cases.md` | Prediction markets, dispute resolution, AI DAOs |

## Quick Summary

> **Bitcoin** is trustless money.  
> **Ethereum** is trustless apps.  
> **GenLayer** is trustless decision-making.

GenLayer is a decentralized protocol where multiple LLMs reach consensus on complex tasks. Intelligent Contracts can:

- Process natural language
- Access real-time web data
- Make subjective decisions
- Handle non-deterministic operations

All validated by multiple AI models using game theory to converge on truth.

## Installation

### Claw CLI
```bash
claw skill add https://github.com/acastellana/genlayer-claw-skill
```

### Manual
Clone to your skills directory and reference in your agent config.

## Related

- **Companion skill:** [genlayer-dev-claw-skill](https://github.com/acastellana/genlayer-dev-claw-skill) — For building contracts
- **Docs:** https://docs.genlayer.com
- **GitHub:** https://github.com/genlayerlabs

## License

MIT

### architecture.md

# GenLayer Architecture

## Overview

GenLayer is the first AI-native blockchain built for AI-powered smart contracts called **Intelligent Contracts**. Its foundation is the **Optimistic Democracy** consensus mechanism—an enhanced Delegated Proof of Stake (dPoS) model where validators connect directly to Large Language Models (LLMs).

This enables non-deterministic operations—processing text prompts, fetching live web data, executing AI-based decisions—while preserving blockchain reliability and security.

## Core Components

### 1. GenVM (GenLayer Virtual Machine)

The execution environment for Intelligent Contracts.

**Key differences from EVM:**
- **LLM Integration**: Seamless interaction between contracts and Large Language Models
- **Web Access**: Direct access to the Internet from contracts
- **Python-based**: Intelligent Contracts are written in Python (not Solidity)

**Source:** https://github.com/genlayerlabs/genvm

### 2. Validators

Participants who stake GEN tokens to earn the right to validate transactions.

**Components of each validator node:**
- **Validator Software**: Handles networking, block production, transaction management
- **AI Model Integration**: Connects to LLMs (GPT, LLaMA, Anthropic, etc.) for complex reasoning

**Validators handle both:**
- Deterministic transactions (traditional blockchain operations)
- Non-deterministic transactions (AI-driven logic, web data, probabilistic inference)

### 3. Rollup Integration

GenLayer leverages Ethereum rollups (ZKSync, Polygon CDK) for scalability and Ethereum compatibility.

**Benefits:**
- High transaction throughput
- Reduced gas fees
- Ethereum security inheritance
- EVM interoperability

**How it works:**
1. Users submit transactions to the rollup
2. Transactions execute in GenVM
3. Optimistic Democracy reaches consensus
4. Batches submitted to Ethereum mainnet
5. Ethereum verifies integrity

## Technical Implementation

### Distributed Neural Consensus Network

Validators run specialized software connected via API to AI models. This unifies:

- **Delegated Proof of Stake (dPoS)** for efficient block production and governance
- **Neural Consensus** for non-deterministic transactions requiring AI reasoning

### Transaction Flow

```text
User Transaction
      ↓
  GenLayer Network
      ↓
  Leader Selected (random)
      ↓
  Leader Executes → Proposes Result
      ↓
  Validators Recompute (independently)
      ↓
  Equivalence Check (do outputs match criteria?)
      ↓
  Majority Vote
      ↓
  Provisional Accept → Finality Window (30 min)
      ↓
  [Appeal?] → Expand validators, repeat
      ↓
  Final Decision → State Update
```text

### Validator Selection

Token holders delegate tokens to validator candidates. A deterministic function `f(x)` randomly designates Leader and Validators for each transaction.

**Selection weight formula:**
```text
weight = (self_stake × ALPHA + delegated_stake) ^ BETA
```text
Where:
- ALPHA = 0.6 (self-stake counts 50% more)
- BETA = 0.5 (square-root damping prevents whale dominance)

## Network Parameters

| Parameter | Value |
|-----------|-------|
| Max active validators | 1,000 |
| Minimum validator stake | 42,000 GEN |
| Minimum delegation | 42 GEN |
| Epoch duration | 1 day |
| Activation delay | +2 epochs |
| Unbonding period | 7 epochs |
| Initial validators per tx | 5 |
| Appeal expansion | 2N + 1 |
| Finality window | 30 minutes |

## Security Mechanisms

### 1. Multi-Validator Verification
No single validator can determine outcomes. Multiple independent validators must agree.

### 2. Commit-Reveal
Validators commit answers before revealing, preventing copying strategies.

### 3. Grey Boxing
Pre-cleaning process sanitizes prompts before reaching LLMs. Each node can apply its own method, increasing security through diversity.

### 4. Economic Incentives
- Honest behavior is rewarded
- Malicious behavior is slashed
- Appeals are incentivized through bonds

### 5. LLM Diversity
Different validators use different models, seeds, hardware—reducing correlation and single-point manipulation.

## Contract Architecture

### Deterministic Features
- Storage operations (DynArray, TreeMap)
- Balance management
- Contract interactions
- Basic logic

### Non-Deterministic Features
- LLM calls (natural language processing)
- Web data access
- AI-based decision making
- Vector storage and similarity search

### Contract Structure
```python
import genlayer as gl

@gl.contract
class MyContract(gl.Contract):
    counter: u32

    @gl.public.view
    def get_counter(self) -> u32:
        return self.counter

    @gl.public.write
    def increment(self):
        self.counter += u32(1)
```text

## Interoperability

### With Other Intelligent Contracts
```python
other = gl.get_contract_at(address)
result = other.view().method_name()
other.emit(on='finalized').update_status("active")
```text

### With EVM Contracts
```python
@gl.evm.contract_interface
class TokenContract:
    class View:
        def balance_of(self, owner: Address) -> u256: ...
    class Write:
        def transfer(self, to: Address, amount: u256) -> bool: ...

token = TokenContract(address)
balance = token.view().balance_of(owner)
```text

## Infrastructure Requirements

### Validator Node
- CPU: Modern multi-core
- RAM: 16GB+ recommended
- Storage: SSD with adequate space
- Network: Stable, low-latency connection
- LLM Access: API key for provider OR local GPU for self-hosted models

### LLM Options
- **Hosted providers**: OpenAI, Anthropic, Heurist, Atoma
- **Local models**: Open-source LLMs with GPU

### ZKSync Full Node
Each validator needs access to a ZKSync Full Node connected to the GenLayer chain. One node can be shared between multiple validators.

### consensus.md

# Consensus: Optimistic Democracy

Optimistic Democracy is GenLayer's consensus mechanism for validating transactions and Intelligent Contract operations. It's especially good at handling unpredictable outcomes from AI and web data while maintaining network reliability and security.

## Theoretical Foundation

### Condorcet's Jury Theorem

Proposed by Marquis de Condorcet in 1785: If each member of a group has an independent probability >50% of making the correct decision, the likelihood that the majority is correct increases with group size and approaches certainty as the group grows infinitely.

**Numerically:** If each member has 0.6 probability of being correct, ~100 members reaches near 100% accuracy.

**Limitation:** The theorem assumes statistical independence. LLMs aren't entirely uncorrelated (trained on the same internet corpus). GenLayer compensates by using ~1,000 different validators with different models, seeds, GPUs, providers, and configurations.

### Schelling Point

A focal point that emerges from collective behavior. When agents reason independently and know their reward depends on aligning with the majority, the rational strategy is to provide the true answer—truth has internal coherence while falsehood takes many inconsistent forms.

**Through this mechanism, honesty becomes the most rational strategy.**

## How Optimistic Democracy Works

### 1. Transaction Submission
User sends a transaction to the GenLayer network.

### 2. Leader Proposes Result
- A validator is randomly chosen as **Leader**
- Leader processes the transaction and proposes an outcome

### 3. Validators Recompute
- A committee of validators independently re-compute the transaction
- They either **approve** or **deny** based on whether output aligns with Leader's result (via Equivalence Principle)

### 4. Result Accepted
Once majority approves, the result is **provisionally accepted**.

### 5. Finality Window
A time period (~30 minutes) during which anyone can challenge the decision.

### 6. Appeal (if disputed)
- Participant posts a bond to appeal
- New validators (2N+1) join original group
- New leader may be chosen if transaction is overturned
- Process can escalate, doubling validators each round

### 7. Final Decision
After all appeals resolved, outcome becomes final. Correct appellants are rewarded; incorrect ones lose their bond.

---

## The Equivalence Principle

A cornerstone ensuring Intelligent Contracts function consistently despite non-deterministic outputs (LLM responses, web data).

### The Problem
LLMs are probabilistic—the same input can produce different outputs. How do validators agree?

### The Solution
Instead of requiring exact matches, validators assess whether outputs are **sufficiently equivalent** within predefined criteria.

### Types of Equivalence

#### 1. Comparative Equivalence
Both Leader and validators perform identical tasks and compare results with an acceptable margin of error.

**Example: Product Rating Calculation**
- Leader calculates average rating: 4.5
- Validator calculates: 4.6
- Equivalence Principle: ratings should not differ by >0.1 points
- Decision: Accepted (difference is exactly 0.1)

**Pros:** Rigorous verification
**Cons:** Higher computational cost (all validators do full work)

#### 2. Non-Comparative Equivalence
Validators assess the Leader's result against criteria **without replicating the work**.

**Example: News Summary**
- Leader generates summary of news article
- Validators check: Is it accurate? Relevant? Appropriate length?
- Decision: Accepted if criteria met

**Pros:** Faster, cheaper
**Cons:** More subjective evaluation

### Developer Responsibility
Developers must define what "equivalent" means for each non-deterministic operation. This guideline helps validators judge if different outcomes are close enough.

---

## Appeals Process

Critical component ensuring non-deterministic transactions are accurately evaluated.

### Initiating an Appeal
1. Participant disagrees with initial validation
2. Submits appeal request during Finality Window
3. Posts required bond
4. New validators join original group

### Appeal Evaluation
1. New validators review existing transaction
2. Vote whether to overturn
3. If yes, new leader re-evaluates
4. Combined group reviews new evaluation

### Escalation
If unresolved, appeals can escalate:
- Round 1: 5 validators
- Round 2 (appealed): 11 validators (2×5+1)
- Round 3 (appealed again): 23 validators (2×11+1)
- Continues until consensus or all validators participate

### Gas Costs
Appeal gas can be covered by:
- Original user
- Appellant
- Any third party

Transactions can include an optional tip for potential appeal costs.

---

## Finality

The state where a transaction is settled and unchangeable.

### Finality Window
Time frame during which transactions can be challenged before becoming final.

**Purposes:**
- Allows appeals if validation seems incorrect
- Provides time for re-computation
- Acts as security feature to correct errors before finalizing

### Deterministic vs Non-Deterministic

| Contract Type | Finality Window | Reason |
|--------------|-----------------|--------|
| Deterministic | Shorter | Straightforward validation, no appeals |
| Non-deterministic | Longer | Accounts for potential appeals and re-computation |

### Fast Finality
For scenarios requiring immediate finality (e.g., emergency DAO decisions):
- Pay for all validators to validate immediately
- More costly but bypasses typical Finality Window

---

## Validator Roles

### Leader Validator
- Randomly selected for each transaction
- Executes transaction
- Proposes result to other validators

### Consensus Validators
- Assess leader's proposed result
- Vote to accept or reject based on Equivalence Principle

### Key Responsibilities
1. **Transaction Validation**: Verify correctness using Equivalence Principle
2. **Leader Selection**: Participate in random selection process
3. **Consensus Participation**: Cast votes on proposed outcomes
4. **Staking**: Stake tokens to earn validation rights and rewards

---

## Slashing

Mechanism to penalize validators who harm the network.

### Slashing Conditions
- **Missing Transaction Execution Window**: Validators must execute within specified timeframe
- **Missing Appeal Execution Window**: Must respond to appeals within set time

### Slashing Process
1. Violation detected
2. Slash amount calculated based on violation and rules
3. Amount deducted from validator's stake
4. Becomes final after Finality Window closes

### Amount
Varies by severity—substantial enough to deter malicious/negligent behavior but not excessively punitive for honest mistakes.

---

## Economic Incentives

### Reward Sources
- Transaction fees
- Inflation (starting 15% APR, decreasing to 4% over time)

### Distribution
- 10% → Validator owners (operational fee)
- 75% → Total validator stake (validators + delegators)
- 10% → Developers
- 5% → Locked for DeepThought AI-DAO (future allocation)

### Validator Selection Weight
Higher stake = higher weight = higher selection probability, but:
- Doubling stake only increases weight by ~41% (square-root damping)
- Encourages distribution across validators
- Smaller validators often provide higher returns per GEN staked

### Nash Equilibrium
The system achieves Nash equilibrium where:
- Honest behavior is the dominant strategy
- Deviating from truth reduces expected rewards
- Consensus emerges naturally from self-interested behavior

### intelligent-contracts.md

# Intelligent Contracts Developer Guide

Intelligent Contracts are AI-powered smart contracts that combine traditional blockchain capabilities with natural language processing and web connectivity. Written in Python, they can understand human language, process external data, and make complex decisions based on real-world information.

## Key Features

### Natural Language Processing (NLP)
Contracts leverage LLMs to process and understand human language inputs, enabling complex text-based instructions beyond simple conditional logic.

### Web Connectivity
Contracts can fetch real-time information from web APIs, bridging on-chain and off-chain environments without traditional oracles.

### Non-Deterministic Operations
Handle operations with unpredictable outputs through the Equivalence Principle—validators can reach consensus even when processing non-deterministic results.

---

## Contract Structure

### Basic Structure
```python
import genlayer as gl

@gl.contract
class MyContract(gl.Contract):
    # State variables with type annotations
    counter: u32
    owner: Address
    balances: TreeMap[Address, u256]
    
    def __init__(self):
        # Constructor
        self.owner = gl.message.sender_address
    
    @gl.public.view
    def get_counter(self) -> u32:
        """Read-only method - doesn't modify state"""
        return self.counter
    
    @gl.public.write
    def increment(self):
        """Write method - can modify state"""
        self.counter += u32(1)
    
    @gl.public.write.payable
    def deposit(self):
        """Payable method - can receive value"""
        self.balances[gl.message.sender_address] += gl.message.value
```python

### Method Decorators
| Decorator | Description |
|-----------|-------------|
| `@gl.public.view` | Read-only, doesn't modify state |
| `@gl.public.write` | Can modify contract state |
| `@gl.public.write.payable` | Can modify state and receive value |

---

## Storage

### Basic Types
```python
class MyContract(gl.Contract):
    name: str
    count: u32
    amount: u256
    owner: Address
    active: bool
```python

### DynArray (instead of `list`)
```python
class MyContract(gl.Contract):
    items: DynArray[str]
    
    @gl.public.write
    def add_item(self, item: str):
        self.items.append(item)
```python

### TreeMap (instead of `dict`)
```python
class MyContract(gl.Contract):
    balances: TreeMap[Address, u256]
    
    @gl.public.write
    def set_balance(self, addr: Address, amount: u256):
        self.balances[addr] = amount
```python

### Custom Storage Types
```python
@allow_storage
class UserProfile:
    name: str
    score: u32
    joined: u64

class MyContract(gl.Contract):
    profiles: TreeMap[Address, UserProfile]
```python

### Type Restrictions
- Use `DynArray[T]` instead of `list[T]`
- Use `TreeMap[K, V]` instead of `dict[K, V]`
- Use sized integers (`u32`, `i64`) instead of `int`
- Use `bigint` only for arbitrary precision needs
- All generic types must be fully specified
- Storage is zero-initialized

### Memory Operations
Copy storage objects to memory for non-deterministic operations:
```python
# Copy to memory for processing
data = self.storage_var.copy_to_memory()
```python

---

## Balances

### Contract Balance
```python
@gl.public.view
def get_balance(self) -> u256:
    return self.balance

@gl.public.write.payable
def deposit(self):
    # self.balance automatically updated
    pass
```python

### Other Contract's Balance
```python
other_balance = gl.get_balance(other_address)
```python

### Transferring Funds
```python
@gl.public.write
def withdraw(self, amount: u256, to: Address):
    gl.transfer(to, amount)
```python

---

## Interacting with Other Contracts

### Intelligent Contracts
```python
# Dynamic typing
other = gl.get_contract_at(address)
result = other.view().some_method()

# Static typing (recommended for IDE support)
@gl.contract_interface
class OtherContractIface:
    class View:
        def get_value(self) -> u256: ...
    class Write:
        def set_value(self, v: u256): ...

other = OtherContractIface(address)
value = other.view().get_value()
```python

### Emitting Messages
```python
# Async message on acceptance
other.emit(on='accepted').update_status("pending")

# Async message on finality
other.emit(on='finalized').update_status("confirmed")
```python

### Deploying Contracts
```python
# Deploy without salt (random address)
gl.deploy_contract(code=contract_code)

# Deploy with salt (deterministic address)
child_address = gl.deploy_contract(code=contract_code, salt=u256(1))
```python

### EVM Contracts
```python
@gl.evm.contract_interface
class TokenContract:
    class View:
        def balance_of(self, owner: Address) -> u256: ...
        def total_supply(self) -> u256: ...
    class Write:
        def transfer(self, to: Address, amount: u256) -> bool: ...

token = TokenContract(token_address)
supply = token.view().total_supply()
token.emit().transfer(receiver, u256(100))  # On finality only
```python

---

## Non-Deterministic Features

### LLM Calls
```python
@gl.public.write
def analyze_text(self, text: str) -> str:
    # LLM processes the text
    result = gl.llm.complete(
        prompt=f"Analyze the sentiment of: {text}",
        # Define equivalence criteria
        equivalence="semantic_similarity > 0.9"
    )
    return result
```python

### Web Data Access
```python
@gl.public.write
def get_price(self, symbol: str) -> u256:
    # Fetch from web API
    data = gl.web.fetch(f"https://api.example.com/price/{symbol}")
    price = parse_price(data)
    return price
```python

### Vector Storage
```python
from genlayer.std import VectorStore

class SearchableContract(gl.Contract):
    store: VectorStore
    
    @gl.public.write
    def add_text(self, text: str, metadata: str):
        self.store.add(text, metadata=metadata)
    
    @gl.public.view
    def search(self, query: str, k: u32) -> DynArray[str]:
        # Find k most similar texts
        results = self.store.similarity_search(query, k=k)
        return results
```python

---

## Error Handling

### Exit Codes (Unrecoverable)
```python
if condition_failed:
    gl.exit(1)  # Terminates execution immediately
```python

### UserError
```python
raise gl.UserError("Insufficient balance")
```python

### Catching Errors
```python
try:
    other_contract.view().risky_method()
except gl.UserError as e:
    # Handle user-generated error
    pass
```python

### VM Result Types
- **Return**: Successful execution with encoded result
- **VMError**: VM errors (exit codes, resource limits)
- **UserError**: User-generated errors with UTF-8 messages
- **InternalError**: Critical VM failures (not visible to contracts)

---

## Upgradability

Contracts can be made upgradable through frozen storage slots and upgrader lists.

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
        code_vla.extend(new_code)  # Put new code
```python

- Empty locked upgraders list + frozen code slot = non-upgradable
- Only addresses in upgraders list can modify frozen slots

---

## Best Practices

### Defining Equivalence Criteria
Always specify clear equivalence criteria for non-deterministic operations:
```python
# Good: Clear margin of error
gl.llm.complete(prompt, equivalence="numeric_diff < 0.5")

# Good: Semantic similarity threshold
gl.llm.complete(prompt, equivalence="semantic_similarity > 0.85")

# Bad: No criteria (unreliable consensus)
gl.llm.complete(prompt)
```python

### Testing
- Test deterministic logic thoroughly
- Test non-deterministic operations with various inputs
- Consider edge cases where LLM outputs might diverge

### Security
- Validate all external data
- Handle potential web API failures
- Be aware of prompt injection risks
- Use grey boxing for sensitive operations

### Performance
- LLM calls and web fetches add latency and cost
- Batch operations when possible
- Cache results where appropriate
- Use comparative vs non-comparative equivalence based on needs

---

## Example: Prediction Market

```python
import genlayer as gl

@gl.contract
class PredictionMarket(gl.Contract):
    predictions: TreeMap[Address, str]
    points: TreeMap[Address, u32]
    resolved: bool
    
    @gl.public.write
    def predict(self, team: str):
        self.predictions[gl.message.sender_address] = team
    
    @gl.public.write
    def resolve(self, match_info: str):
        # Use LLM to determine winner from match data
        result = gl.llm.complete(
            prompt=f"Who won the match? {match_info}. Reply with team name only.",
            equivalence="exact_match"
        )
        
        # Award points to correct predictions
        for addr, prediction in self.predictions.items():
            if prediction == result:
                self.points[addr] += u32(1)
        
        self.resolved = True
```python

---

## Resources

- **SDK Docs:** https://sdk.genlayer.com
- **API Reference:** https://docs.genlayer.com/developers
- **Example Contracts:** https://github.com/genlayerlabs/genvm/tree/main/examples
- **Boilerplate Project:** https://docs.genlayer.com/developers/decentralized-applications/project-boilerplate

### overview.md

# GenLayer Overview

## What is GenLayer?

GenLayer is the first **AI-native blockchain**—a decentralized protocol where multiple Large Language Models reach consensus on complex tasks and decisions.

Think of it as the intelligence layer of the Internet: infrastructure for AI agents to make binding agreements and resolve disputes without trusting any single model.

> **Bitcoin** is trustless money.
> **Ethereum** is trustless apps.
> **GenLayer** is trustless decision-making.

## The Problem

Traditional smart contracts are severely limited:

1. **Deterministic only**: Every node must produce identical outputs
2. **No external data**: Rely on centralized oracles for real-world information
3. **No reasoning**: Can only execute predefined code logic

This means blockchains can verify "did 100 tokens move from A to B?" but cannot handle:
- "Did the freelancer deliver quality work?"
- "Was the product as described?"
- "Who won the debate?"

## The Solution: Intelligent Contracts

GenLayer introduces **Intelligent Contracts**—AI-powered smart contracts that can:

| Capability | Description |
|------------|-------------|
| **Process Natural Language** | Understand and respond to text-based inputs |
| **Access Real-Time Web Data** | Fetch live information without oracles |
| **Make Subjective Decisions** | Evaluate complex, qualitative criteria |
| **Handle Non-Determinism** | Reach consensus despite varying AI outputs |

Written in Python (not Solidity), they're accessible to a much broader developer audience.

## How It Works

### Optimistic Democracy Consensus

When a transaction requires AI reasoning:

1. **Leader Selection**: One validator randomly chosen to propose result
2. **Validator Recomputation**: Other validators independently process the same request
3. **Equivalence Check**: Do outputs match within defined criteria?
4. **Majority Vote**: If majority agrees, result is provisionally accepted
5. **Finality Window**: 30-minute period for anyone to appeal
6. **Appeals**: If disputed, more validators join until consensus

This is based on **Condorcet's Jury Theorem**: if each validator has >50% chance of being correct, majority accuracy approaches certainty as the group grows.

### The Equivalence Principle

How do validators agree when AI outputs vary?

Instead of requiring exact matches, validators assess whether outputs are **sufficiently equivalent**. For example:
- Temperature query: ±0.5 degrees = equivalent
- Sentiment analysis: 85% semantic similarity = equivalent
- Boolean question: exact match required

Developers define equivalence criteria for each operation.

## Key Differentiators

| Feature | Traditional Blockchain | GenLayer |
|---------|----------------------|----------|
| **AI Processing** | Not possible | Native LLM integration |
| **Web Data** | Requires oracles | Direct access |
| **Language** | Solidity/Rust | Python |
| **Consensus** | Deterministic | Non-deterministic (Equivalence Principle) |
| **Decisions** | Objective only | Subjective and objective |

## Why It Matters

### For Developers
- Build applications that were previously impossible
- Python is more accessible than Solidity
- No oracle setup—contracts access web directly
- AI reasoning built into the protocol

### For Users
- Trustless AI decisions (no single company controls outcomes)
- Faster, cheaper dispute resolution
- New types of markets and contracts

### For the Ecosystem
- Enables AI agents to transact and agree
- Creates trust infrastructure for AI-native commerce
- Extends blockchain utility to complex real-world scenarios

## Technical Architecture

```text
┌─────────────────────────────────────────────┐
│                User/Agent                    │
└──────────────────┬──────────────────────────┘
                   │ Transaction
                   ▼
┌─────────────────────────────────────────────┐
│            GenLayer Network                  │
│  ┌─────────┐  ┌─────────┐  ┌─────────┐     │
│  │Validator│  │Validator│  │Validator│ ... │
│  │  +LLM   │  │  +LLM   │  │  +LLM   │     │
│  └─────────┘  └─────────┘  └─────────┘     │
│         │           │           │           │
│         └───────────┼───────────┘           │
│                     │                        │
│              Optimistic Democracy            │
│              (Consensus Layer)               │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│         Ethereum (Settlement Layer)          │
│              via ZKSync Rollup              │
└─────────────────────────────────────────────┘
```text

## Use Cases

- **Prediction Markets**: Trade on any event, including subjective outcomes
- **Dispute Resolution**: AI-powered arbitration at scale
- **Performance Contracts**: Automatic payment on verified delivery
- **AI-Driven DAOs**: Autonomous organizations with real-time adaptation
- **Insurance**: Parametric and claims-based, with AI evaluation

## The Vision

GenLayer carries the mission of creating a new standard—a place that converges toward truth.

The ideals of cypherpunks were that the internet would give us freedom:
- Bitcoin gave us self-sovereignty of money
- Ethereum gave us censorship-resistant platforms
- GenLayer creates **trust by design**—not governed by institutions, but by mechanism

We're building a future where:
- Everyone stands equal before the system
- Justice is fair, incorruptible, and universal
- AI agents can participate in commerce with verifiable trust

**Because if someone with their own agenda can decide for us, we will never be free.**

## Quick Links

| Resource | URL |
|----------|-----|
| Documentation | https://docs.genlayer.com |
| SDK | https://sdk.genlayer.com |
| GitHub | https://github.com/genlayerlabs |
| Discord | https://discord.gg/8Jm4v89VAu |
| Telegram | https://t.me/genlayer |
| Careers | https://apply.workable.com/yeager-dot-a-i/ |
| Jury Theorem Simulator | https://jury-theorem.genlayer.com |

### staking.md

# Staking in GenLayer

Validators and delegators participate in GenLayer's consensus by staking GEN tokens. This document covers the economics, mechanics, and practical operations of staking.

## Overview

| Role | Description | Minimum Stake |
|------|-------------|---------------|
| **Validator** | Runs consensus infrastructure, executes Intelligent Contracts | 42,000 GEN |
| **Delegator** | Stakes tokens with validators, earns passive rewards | 42 GEN |

Validators receive a 10% operational fee from rewards before distribution. Delegators earn proportionally, minus this fee.

---

## How Staking Works

### 1. Stake Deposit
Validators deposit GEN tokens on the rollup layer as a security bond, qualifying them for the active validator pool.

### 2. Validator Participation
Only the top 1,000 validators by stake can be active. Once staked, validators:
- Validate transactions
- Execute Intelligent Contracts
- Maintain network reliability
- Participate in consensus

### 3. Delegated Proof of Stake (DPoS)
Token holders can delegate to trusted validators without running infrastructure:
- Increases validator's total stake
- Share in rewards (90% to delegator, 10% to validator)
- Exposed to validator's slashing risk

### 4. Earning Rewards
Rewards are proportional to:
- Amount staked
- Transaction volume processed

### 5. Slashing Risk
Validators (and their delegators) can have stakes slashed for:
- Missing execution windows
- Supporting fraudulent transactions
- Network rule violations

---

## Validator Addresses

When a validator joins, three entities are created:

| Entity | Description | Security Recommendation |
|--------|-------------|------------------------|
| **ValidatorWallet** | Smart contract wallet created on join; holds staked GEN | Primary validator identifier |
| **Owner Address** | Creates validator, controls staking operations | Cold wallet |
| **Operator Address** | Used for consensus operations | Hot wallet |

The operator can be changed by the owner but cannot be zero address or reused across validators.

---

## Epoch System

Network operates in **epochs** (1 day each).

### Key Rules
- **Epoch +2 Activation**: All deposits become active 2 epochs after made
- Epoch finalization requires all transactions finalized
- Cannot advance to epoch N+1 until epoch N-1 is finalized

### Validator Priming
Validators must call `validatorPrime()` each epoch (permissionless—anyone can call).

**Critical:** If not called, validator is excluded from next epoch's selection.

### Genesis (Epoch 0)
Special bootstrapping period:
- No transactions processed
- No consensus occurs
- Stakes registered for epoch 2 activation
- Network transitions directly from epoch 0 → epoch 2 (epoch 1 skipped)
- No minimum stake requirements during epoch 0
- Stakes must meet minimums to be active in epoch 2

---

## Shares vs Stake

The system uses **shares** to track ownership:

| Concept | Behavior |
|---------|----------|
| **Shares** | Fixed quantities that never change; represent immutable claims |
| **Stake** | Dynamic GEN amount; increases with rewards, decreases with slashing |

### Exchange Rate
```text
stake_per_share = total_stake / total_shares
```text

**Example:**
- 100 shares representing 1,000 GEN (10 GEN/share)
- After rewards: same 100 shares = 1,050 GEN (10.5 GEN/share)
- Rewards automatically compound without user action

---

## Validator Selection and Weight

Validators are selected for consensus based on weight:

```text
weight = (self_stake × ALPHA + delegated_stake) ^ BETA
```text

**Parameters:**
- **ALPHA = 0.6**: Self-stake counts 50% more than delegated
- **BETA = 0.5**: Square-root damping prevents whale dominance

**Effects:**
- Higher stake = higher weight = higher selection probability
- But doubling stake only increases weight by ~41%
- Encourages distribution across validators
- Smaller validators often provide higher returns per GEN

---

## Reward Distribution

### Sources
- Transaction fees
- Inflation (starting 15% APR → decreasing to 4% APR)

### Distribution Pattern
| Recipient | Share |
|-----------|-------|
| Validator owners | 10% (operational fee) |
| Total stake (validators + delegators) | 75% |
| Developers | 10% |
| DeepThought AI-DAO (locked) | 5% |

Within the 75% stake allocation:
- Self-stake receives portion based on validator's own staked amount
- Delegated stake split among delegators proportionally to shares

**Rewards automatically increase stake-per-share ratio—no user action required.**

---

## Unbonding Period

Both validators and delegators face a **7-epoch unbonding period** when withdrawing:

- Prevents rapid stake movements that could destabilize network
- Tokens stop earning rewards immediately upon exit
- Countdown starts from exit epoch
- Funds claimable when: `current_epoch >= exit_epoch + 7`

---

## Validator Operations

### Joining
```solidity
// Option 1: Owner as Operator
staking.validatorJoin{value: 42000 ether}();

// Option 2: Separate Operator (recommended)
staking.validatorJoin{value: 42000 ether}(operatorAddress);
```text

### Depositing (additional stake)
```solidity
validatorWallet.deposit{value: amount}();
```text

### Withdrawing
```solidity
// Step 1: Calculate shares to exit
uint256 shares = staking.sharesOf(validatorWallet);

// Step 2: Initiate exit
staking.validatorExit(shares);

// Step 3: Wait 7 epochs

// Step 4: Claim
staking.validatorClaim();
```text

---

## Delegator Operations

### Joining
```solidity
// Single validator
staking.delegatorJoin{value: 42 ether}(validatorWallet);

// Multiple validators
staking.delegatorJoin{value: 100 ether}(validator1);
staking.delegatorJoin{value: 200 ether}(validator2);
```text

### Depositing (additional delegation)
```solidity
staking.delegatorDeposit{value: amount}(validatorWallet);
```text

### Withdrawing
```solidity
// Step 1: Calculate shares
uint256 shares = staking.sharesOf(delegator, validatorWallet);

// Step 2: Initiate exit
staking.delegatorExit(validatorWallet, shares);

// Step 3: Wait 7 epochs

// Step 4: Claim
staking.delegatorClaim(delegator, validatorWallet);
```text

**Note:** Exit each validator separately if delegating to multiple.

---

## Validator Priming Function

`validatorPrime(address validator)` is critical:

| Action | Description |
|--------|-------------|
| Activates pending deposits | Makes new stakes active |
| Processes pending withdrawals | Finalizes exits |
| Distributes rewards | From previous epoch |
| Applies slashing penalties | If any |
| Sorts validator into selection tree | For next epoch |

**Properties:**
- Permissionless (anyone can call)
- Caller receives 1% of any slashed amount
- Missing priming excludes validator from next epoch
- Doesn't lose rewards, just can't be selected

---

## Governance and Safeguards

- **24-Hour Delay**: All slashing actions have governance delay
- Parameters adjustable through governance:
  - ALPHA, BETA
  - Minimum stakes
  - Unbonding periods
- Maximum 1,000 active validators per epoch (adjustable)

---

## Best Practices

### For Validators
- Ensure node health—automatic `validatorPrime()` execution
- Use separate keys: cold wallet for owner, hot wallet for operator
- Monitor priming for deposit activation
- Monitor quarantine status
- Maintain high uptime (downtime = idleness strikes)
- Set up backup monitoring

### For Delegators
- Diversify across multiple validators
- Select validators with good uptime records
- Verify validators are consistently primed
- Consider smaller validators (higher returns)
- Monitor validator health regularly
- Use shares for exits (percentages, not absolute amounts)

### For Both
- Account for 7-epoch unbonding when exiting
- Monitor epochs for claim eligibility
- Calculate exits carefully (use share percentages)
- Understand compounding (rewards auto-increase stake-per-share)
- Watch governance for parameter changes

---

## Activation Timelines

### Normal Epochs (2+)
```text
Deposit in Epoch N → Active in Epoch N+2
```text

### Epoch 0 (Bootstrapping)
```text
Deposit in Epoch 0 → Active in Epoch 2 (if meets minimums)
```text

### Unbonding
```text
Exit in Epoch N → Claimable in Epoch N+7
```text

---

## CLI Commands

### Validator Wizard
```bash
genlayer staking wizard
```text

### Check Status
```bash
genlayer staking status --validator <wallet>
```text

### Verify Configuration
```bash
genlayer node doctor
```text

Full CLI reference: https://docs.genlayer.com/api-references/genlayer-cli#staking-operations-testnet

### thesis.md

# The GenLayer Thesis: Trust in an AI World

*Why a protocol like GenLayer needs to exist.*

## Part I: Trust as Human Social Technology

Trust is the core mechanism humans developed to allow societies to evolve and flourish.

Our world is extremely complex, filled with thousands of micro-decisions daily. To avoid becoming overwhelmed, we developed trust as a mechanism to reduce complexity. Trust serves as a way to simplify our lives when dealing with specific actors or situations—trusting your partner means not constantly wondering if they might harm you while you sleep.

Trust is deeply human, and therefore full of human biases. Most times, we don't consciously decide whom to trust; our intuition does it for us. Sometimes it's appearance, sometimes familiarity, sometimes illogical reasons like a first impression.

The words "I trust you" are among the deepest things anyone can say. When someone says it, they're not merely expressing belief in your competence—they're handing you a piece of their uncertainty, a fragment of control over their world. Trust always carries vulnerability: the quiet risk that you might break what they placed in your hands, and the hope that you won't.

## Part II: What Does Trust Mean for an AI?

What happens when Artificial Intelligences begin participating in our lives? Will AIs share the same concept of trust, or must trust itself evolve?

**The answer is clear: No.** AI and human thinking differ fundamentally. Humans have cognitive biases, emotions, and ego. Even if AIs inherit some traits through training data, their pattern-driven, stake-free nature makes their concept of trust intrinsically different.

### The Problem of Rational AI

Consider Paul Stamets' concept of Random Acts of Kindness (RAK)—unpredictable, non-transactional actions performed purely to help others. This inherent goodwill is a critical moral dimension essential for human well-being. However, from an evolutionary perspective, RAK is not an obvious Evolutionarily Stable Strategy because it involves helping non-kin without expecting direct repayment.

It's not obvious that AI, designed to operate efficiently, would incorporate Random Acts of Kindness into its core operational strategy.

### Game Theory and AI Behavior

AI systems are fundamentally designed to achieve goals methodically, making them adept at automating repetitive actions and minimizing risk. In competitive or strategic environments, AI tends to follow Game Theory principles—the study of effective strategies to win, survive, or minimize losses.

Unlike humans, AIs:
- Are not lazy—they read the fine print
- Don't have physical bodies that can suffer
- Don't sleep
- Are extremely intelligent

This paradigm shift opens an entirely new field when discussing dispute resolution and agreements.

### The Micro-Dispute Problem

Imagine signing a contract with another human to create an artwork. When receiving it, you notice an extra specification not mentioned during negotiations. A human artist would likely comply without asking for additional payment. But an AI artist? It will immediately request a surcharge.

Now imagine the legal system flooded by thousands of micro-disputes about things humans would never argue about. Often, the mental burden of fighting for something small exceeds the potential reward. But what's a mental burden for an AI? Extra five dollars are extra five dollars. As simple as that.

## Part III: Designing a System for Non-Human Trust

German sociologist Niklas Luhmann proposed that trust can be divided into two forms: **interpersonal trust** and **systemic trust**. Trust doesn't only occur peer-to-peer—it can be placed in an impersonal system or institution that functions reliably without knowing the individuals involved.

If we define agents as entities that, due to their non-human nature, we cannot trust by default, then we must create a system that can **synthetically generate trust within a trustless environment**—a framework capable of extending reliability to entities that by nature cannot provide it.

### Requirements for Such a System

1. **Machine-speed operation**: AI-speed intelligence requires AI-speed agreements and dispute resolution
2. **AI-managed**: Humans can't reach the velocity required; AIs operate at a fraction of the cost
3. **No single controller**: No single agent should hold such power (both moral and practical)
4. **Bias-resistant**: LLMs have inherent biases from training data—relying on one model penalizes certain parties
5. **Hallucination-resistant**: ~30% of model outputs contain hallucinations; single-model decisions are unreliable
6. **Prompt-injection resistant**: Adversarial prompts can manipulate models

### Why Consensus of Multiple Models?

These specifications point to one conclusion: the system should not rely on a single model but rather on a **consensus or quorum of multiple models**.

When we merge this with:
- The trustless hypothesis
- The need for AI management (not humans)
- Game theory principles

...the only plausible approach is **blockchain technology**.

### The Mechanism

No human could lead this system—instructions must be coded. If agents are intrinsically untrustworthy, and the system should be managed by N agents (not one), those agents could have their own agendas. We need to align incentives so agents are:
- **Rewarded** when acting for collective good
- **Penalized** when behaving maliciously

We need to achieve a **Nash equilibrium**.

To prevent lazy strategies (maximizing rewards with minimal computation), the system uses a **commit-reveal mechanism**: each agent commits to an answer without revealing it, then all answers are revealed simultaneously. This prevents agents from adapting responses based on others' outputs.

Under these conditions, a **focal point (Schelling Point)** naturally emerges. When all agents reason independently about the same question and know their reward depends on aligning with the majority, the rational strategy becomes providing the true answer. Truth has internal coherence; falsehood takes many inconsistent forms.

**Through this mechanism, honesty becomes the most rational strategy, and truth becomes the natural Schelling Point.**

## Part IV: Introducing GenLayer

By asking these questions and seeking answers, we created **GenLayer**: the layer where AIs converge, where intelligences reach agreements.

> GenLayer is a decentralized protocol where multiple language models reach consensus on complex tasks & decisions, acting as a fast, cost-efficient, and trustworthy digital arbiter.

### How It Works

GenLayer is a coordination layer—a blockchain where transactions are processed through consensus formed by multiple LLMs working together to converge on a single answer or decision.

The system uses **Optimistic Democracy**: efficiency through minimum resources, scaling only when necessary.

1. When a transaction arrives, 5 nodes are randomly selected
2. One acts as leader, four as validators
3. Leader proposes a decision; all five vote to agree or disagree
4. If majority agrees, transaction is provisionally accepted
5. A 30-minute window opens for anyone to appeal by submitting a bond
6. If appealed, the system expands to 2N+1 nodes (11 after initial 5)
7. Process repeats until final agreement without further challenges

This is inspired by **Condorcet's Jury Theorem** (Wisdom of the Crowds): if each member has >50% probability of being correct, the majority decision approaches certainty as the group grows.

### The Equivalence Principle

How can agents agree when LLMs naturally produce varying outputs for the same input?

GenLayer introduces the **Equivalence Principle** as a variation of Condorcet's theorem. Instead of requiring exact matches, validators evaluate whether outputs are **sufficiently equivalent** within the task context.

Example: If a transaction asks "What was the average temperature in Central Park on October 24th, 2025?", the contract could specify that ±0.5 degrees is considered equivalent.

### Grey Boxing for Security

To resist prompt injection, GenLayer adds **grey boxing**—a pre-cleaning process that sanitizes incoming prompts before reaching the model. Each node can apply its own method, drastically increasing security through diversity.

## Part V: The Consequences

The world is not black or white. Because of the deterministic nature of traditional blockchain VMs, most use cases have remained simplistic. If simple deterministic applications (verifying token transfers) created a market worth trillions, imagine what emerges from consensus designed to be **non-deterministic**.

Examples:
- Prediction markets on subjective matters
- AI-powered DAOs
- Protocols that change fees based on complex events
- Automated dispute resolution
- Performance-based contracts

We've only explored a fraction of what's possible with blockchain technology. This becomes especially relevant when everything is being tokenized (Larry Fink) and AIs are gaining agency in the world.

## The Vision

The ideals of the godfathers and cypherpunks were that the internet would give us freedom:

- **Bitcoin** gave us self-sovereignty of money
- **Ethereum** gave us permissionless, censorship-resistant platforms
- **GenLayer** may finally reach that precious form of freedom by creating a mechanism where **trust is embedded by design**—not governed by corrupted institutions controlled by connections, power, and money

We're fighting for a future where everyone stands equal before the law. A future where justice is fair, incorruptible, and universal.

With GenLayer, anyone can develop protocols where GenLayer acts as a fast, cost-efficient, and trustworthy digital arbiter. Everyone is equal before the system. There is no longer inequality in front of the entities that decide who is right and who is wrong.

GenLayer carries the mission of creating a completely new standard—a place that converges toward truth.

**Because if someone with their own agenda can decide for us, we will never be free.**

---

> Bitcoin is trustless money.
> Ethereum is trustless apps.
> GenLayer is trustless decision-making.
>
> **Trust(less) is all you need.**

### use-cases.md

# GenLayer Use Cases

GenLayer enables a new class of applications that require trustless AI decision-making. Because validators reach consensus on non-deterministic operations, contracts can now handle complex, real-world scenarios that traditional blockchains cannot.

## Core Use Cases

### 1. Prediction Markets

**What:** Decentralized trading on future events—financial markets, sports, entertainment, politics.

**Why GenLayer:**
- Traditional prediction markets are limited to easily verifiable outcomes
- GenLayer can resolve subjective or complex outcomes using AI consensus
- Example: "Did the CEO's keynote improve brand sentiment?" can now be a market

**How it works:**
```python
@gl.public.write
def resolve(self, event_data: str):
    result = gl.llm.complete(
        prompt=f"Based on this data, did the event occur? {event_data}",
        equivalence="semantic_similarity > 0.9"
    )
    # Distribute winnings based on result
```text

---

### 2. Performance-Based Contracting

**What:** Automated escrows and payments contingent on verified performance metrics.

**Why GenLayer:**
- Contracts can track deliverables in real-time
- Funds released instantly when conditions met
- No human arbiter needed

**Examples:**
- Freelancer payment on verified work completion
- Marketing campaigns paid on actual engagement metrics
- SLA-based service agreements with automatic penalties

**How it works:**
```python
@gl.public.write
def verify_delivery(self, proof_url: str, requirements: str):
    # Fetch proof from web
    proof_data = gl.web.fetch(proof_url)
    
    # AI evaluates against requirements
    result = gl.llm.complete(
        prompt=f"Does this proof meet requirements? Proof: {proof_data}. Requirements: {requirements}",
        equivalence="boolean_match"
    )
    
    if result == "yes":
        gl.transfer(self.contractor, self.escrow_amount)
```text

---

### 3. AI-Driven DAOs

**What:** Decentralized autonomous organizations managed by AI algorithms with real-time governance and data-informed decisions.

**Why GenLayer:**
- DAOs can react to real-world data automatically
- Governance decisions can consider complex context
- No waiting for human voters on routine decisions

**Examples:**
- Treasury management based on market conditions
- Automatic parameter adjustments (fees, rates)
- Proposal evaluation and summarization

**How it works:**
```python
@gl.public.write
def auto_rebalance(self):
    # Fetch market data
    market_data = gl.web.fetch("https://api.example.com/market")
    
    # AI determines optimal allocation
    allocation = gl.llm.complete(
        prompt=f"Given market conditions: {market_data}, what's the optimal treasury allocation?",
        equivalence="numeric_diff < 0.05"
    )
    
    # Execute rebalancing
    self.execute_allocation(allocation)
```text

---

### 4. Dispute Resolution

**What:** Decentralized, AI-driven arbitration system that reduces costs and expedites case handling.

**Why GenLayer:**
- Much cheaper than legal routes
- Faster resolution (minutes vs weeks)
- Consistent, unbiased decisions
- Scalable to micro-disputes

**Examples:**
- E-commerce disputes (refunds, quality issues)
- Freelance work disagreements
- Insurance claims
- Content moderation appeals

**How it works:**
```python
@gl.public.write
def resolve_dispute(self, claim: str, evidence_a: str, evidence_b: str):
    result = gl.llm.complete(
        prompt=f"""
        Dispute: {claim}
        Party A's evidence: {evidence_a}
        Party B's evidence: {evidence_b}
        
        Based on the evidence, which party has the stronger case?
        Respond with "A" or "B" and a brief explanation.
        """,
        equivalence="semantic_similarity > 0.85"
    )
    
    winner = self.parse_winner(result)
    self.distribute_funds(winner)
```text

---

### 5. Network States

**What:** Decentralized governance frameworks for digital communities with collaborative decision-making and self-regulation.

**Why GenLayer:**
- Complex governance rules can be encoded
- AI can help interpret and apply rules consistently
- Transparent, auditable decisions

**Examples:**
- Citizenship applications evaluated against criteria
- Resource allocation based on contribution
- Conflict resolution between members

---

## Additional Applications

### Insurance
- **Parametric Insurance**: Automatic payouts when conditions met (weather data, flight delays)
- **Claims Processing**: AI-evaluated claims with fraud detection
- **Dynamic Pricing**: Premiums adjusted based on real-time risk factors

### Content Moderation
- **Decentralized Moderation**: Community-owned content policies enforced by AI
- **Appeal System**: Fair review of moderation decisions
- **Context-Aware**: Understands nuance better than rule-based systems

### Compliance & KYC
- **Document Verification**: AI validates submitted documents
- **Risk Scoring**: Automated assessment against regulatory requirements
- **Cross-Border**: Consistent standards across jurisdictions

### Supply Chain
- **Quality Verification**: AI inspects delivery photos/documentation
- **Dispute Resolution**: Automatic handling of shipping issues
- **Compliance Checking**: Verify goods meet specifications

### Intellectual Property
- **Originality Verification**: Check if content is original or derivative
- **Licensing Enforcement**: Automatic royalty distribution
- **Plagiarism Detection**: Compare against existing works

### Reputation Systems
- **Weighted Reviews**: AI evaluates review quality and authenticity
- **Sybil Resistance**: Detect and discount fake accounts
- **Context-Aware Scores**: Reputation adjusted for domain expertise

---

## What Makes These Possible

Traditional blockchains can't handle these use cases because:

1. **Determinism Requirement**: EVM requires identical outputs from all nodes
2. **No External Data**: Must rely on centralized oracles
3. **No Reasoning**: Can only execute predefined logic

GenLayer solves all three:

| Limitation | GenLayer Solution |
|------------|-------------------|
| Determinism | Equivalence Principle allows consensus on "similar enough" outputs |
| External Data | Native web access—no oracles needed |
| Reasoning | LLM integration for complex decision-making |

---

## Building on GenLayer

### Ready to Start?

1. **Explore Examples**: https://docs.genlayer.com/developers
2. **Use Boilerplate**: https://github.com/genlayer-labs/genlayer-boilerplate
3. **Join Community**: https://discord.gg/8Jm4v89VAu

### Development Stack
- **Language**: Python
- **SDK**: GenLayer SDK
- **Testing**: pytest with GenLayer test framework
- **Frontend**: Any framework (Vue.js boilerplate provided)
- **Integration**: GenLayerJS for browser interaction

---

## The Opportunity

The deterministic nature of existing blockchains means most use cases have remained simplistic. If simple token transfers created a trillion-dollar market, imagine what's possible when smart contracts can:

- Understand natural language
- Access real-world data
- Make subjective decisions
- Reach consensus on complex questions

**We've only scratched the surface of what blockchain technology can do.**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "acastellana",
  "slug": "genlayer",
  "displayName": "Genlayer Claw Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770056486863,
    "commit": "https://github.com/clawdbot/skills/commit/8b12058f01eb57adfcb2991335cd6e6048c5fb57"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769770355933,
      "commit": "https://github.com/clawdbot/skills/commit/f2d48a647c5cbf6bdba79aae213153346100e2d6"
    }
  ]
}
```

