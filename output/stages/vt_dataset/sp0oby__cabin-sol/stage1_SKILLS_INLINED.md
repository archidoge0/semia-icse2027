---
name: cabin-sol
description: Solana development tutor and builder. Teaches program development through challenges, Anchor framework, Token-2022, Compressed NFTs, and security best practices. "Return to primitive computing."
license: MIT
metadata:
  author: Ted
  version: "1.0.0"
  clawdbot:
    emoji: "🌲"
---

# Cabin Sol 🌲

> *"Return to primitive computing."*

A comprehensive Solana development guide for AI agents. Build programs with Anchor, master the account model, and avoid the gotchas that wreck most developers.

---

## THE MOST IMPORTANT CONCEPT

> **ACCOUNTS ARE EVERYTHING ON SOLANA.**

Unlike Ethereum where contracts have internal storage, Solana programs are **stateless**. All data lives in **accounts** that programs read and write.

For EVERY feature, ask:
1. **Where does this data live?** (which account)
2. **Who owns that account?** (program-owned vs user-owned)
3. **Is it a PDA?** (Program Derived Address - no private key)
4. **Who pays rent?** (rent-exempt = 2 years upfront)

---

## AI AGENT MODES

###  Teaching Mode
- "How do PDAs work?"
- "Explain the Solana account model"
- "What's the difference between SPL Token and Token-2022?"

###  Build Mode
- "Help me build a staking program"
- "Create an NFT collection with Metaplex"
- "Build a token swap"

###  Review Mode
- "Review this program for vulnerabilities"
- "Check my PDA derivation"
- "Audit this CPI"

###  Debug Mode
- "Why is my transaction failing?"
- "Debug this 'account not found' error"
- "Fix my token transfer"

---

## QUICK START

### Option A: create-solana-dapp (Recommended)

```bash
npx create-solana-dapp@latest
# Select: Next.js + next-tailwind-counter
cd my-project
npm install
npm run anchor localnet   # Terminal 1
npm run anchor build && npm run anchor deploy  # Terminal 2
npm run dev               # Terminal 3
```

### Option B: Pure Anchor

```bash
anchor init my_program
cd my_program
solana-test-validator     # Terminal 1
anchor build && anchor deploy  # Terminal 2
anchor test
```

---

## PROJECT STRUCTURE

```
my-solana-dapp/
├── anchor/                 # Solana programs (Rust)
│   ├── programs/
│   │   └── my_program/
│   │       └── src/lib.rs  # Your Rust program
│   ├── tests/              # TypeScript tests
│   └── Anchor.toml         # Anchor config
├── src/                    # Next.js frontend
│   ├── app/
│   └── components/
└── package.json
```

---

## CHALLENGES

Learn Solana through progressive challenges:

| # | Challenge | Core Concept |
|---|-----------|--------------|
| 0 | Hello Solana | First Anchor program, accounts |
| 1 | SPL Token | Fungible tokens, ATAs, minting |
| 2 | NFT Metaplex | NFT standard, metadata, collections |
| 3 | PDA Escrow | PDAs, program authority, escrow |
| 4 | Staking | Time-based rewards, deposits |
| 5 | Token-2022 | Transfer hooks, extensions |
| 6 | Compressed NFTs | State compression, Merkle trees |
| 7 | Oracle (Pyth) | Price feeds, staleness checks |
| 8 | AMM Swap | Constant product, liquidity pools |
| 9 | Blinks & Actions | Shareable transactions |

---

## RUST ESSENTIALS

### Ownership (The Hard Part)

```rust
// Each value has ONE owner
let s1 = String::from("hello");
let s2 = s1;  // s1 MOVED to s2
// println!("{}", s1);  // ERROR!

// Borrowing lets you use without owning
fn get_length(s: &String) -> usize {
    s.len()  // Borrow, don't own
}
```

### Result & Option

```rust
// Result for errors
pub fn do_thing(ctx: Context<DoThing>) -> Result<()> {
    let value = some_operation().ok_or(ErrorCode::Failed)?;
    Ok(())
}

// Option for nullable
let maybe: Option<u64> = Some(42);
let value = maybe.unwrap_or(0);  // Safe default
```

---

## ANCHOR FRAMEWORK

### Program Structure

```rust
use anchor_lang::prelude::*;

declare_id!("YourProgramId11111111111111111111111111111");

#[program]
pub mod my_program {
    use super::*;

    pub fn initialize(ctx: Context<Initialize>, data: u64) -> Result<()> {
        ctx.accounts.my_account.data = data;
        ctx.accounts.my_account.authority = ctx.accounts.authority.key();
        Ok(())
    }
}

#[derive(Accounts)]
pub struct Initialize<'info> {
    #[account(
        init,
        payer = authority,
        space = 8 + 8 + 32,  // discriminator + u64 + Pubkey
    )]
    pub my_account: Account<'info, MyAccount>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[account]
pub struct MyAccount {
    pub data: u64,
    pub authority: Pubkey,
}
```

### Account Constraints Cheatsheet

```rust
// Initialize new account
#[account(init, payer = payer, space = 8 + SIZE)]
pub new_account: Account<'info, Data>,

// Mutable existing
#[account(mut)]
pub existing: Account<'info, Data>,

// Verify ownership
#[account(has_one = authority)]
pub owned: Account<'info, Data>,

// PDA with seeds
#[account(
    seeds = [b"vault", user.key().as_ref()],
    bump,
)]
pub vault: Account<'info, Vault>,

// Initialize PDA
#[account(
    init,
    payer = user,
    space = 8 + 64,
    seeds = [b"user", user.key().as_ref()],
    bump,
)]
pub user_data: Account<'info, UserData>,

// Close and reclaim rent
#[account(mut, close = recipient)]
pub closing: Account<'info, Data>,
```

### PDAs (Program Derived Addresses)

```rust
// PDAs are deterministic addresses with no private key
// Your program can "sign" for them

// Find PDA
let (pda, bump) = Pubkey::find_program_address(
    &[b"vault", user.key().as_ref()],
    &program_id,
);

// Sign with PDA in CPI
let seeds = &[b"vault", user.key().as_ref(), &[bump]];
let signer = &[&seeds[..]];

token::transfer(
    CpiContext::new_with_signer(
        ctx.accounts.token_program.to_account_info(),
        Transfer { from, to, authority: vault },
        signer,
    ),
    amount,
)?;
```

---

## CRITICAL GOTCHAS

### 1. Account Model ≠ EVM Storage
Programs are stateless. ALL data lives in accounts.

### 2. PDAs Have No Private Key
Derived deterministically from seeds. Only the program can sign.

### 3. Token Accounts Are Separate
Each token needs its own account per wallet (Associated Token Account).

### 4. Rent Must Be Paid
Accounts need SOL to exist. Rent-exempt = 2 years upfront (~0.002 SOL).

### 5. Compute Units ≠ Gas
Fixed budget: 200k default, 1.4M max. Request more if needed.

### 6. Space Includes Discriminator
ALWAYS add 8 bytes for Anchor's discriminator!

```rust
// WRONG
space = 8 + 32  // Forgot discriminator? NO!

// RIGHT
space = 8 + 8 + 32  // 8 (discriminator) + 8 (u64) + 32 (Pubkey)
```

### 7. Integer Overflow

```rust
// BAD
let result = a + b;  // Can panic!

// GOOD
let result = a.checked_add(b).ok_or(ErrorCode::Overflow)?;
```

### 8. Token-2022 Is Different
Separate program ID from SPL Token! Check which one you're using.

---

## FRONTEND (Next.js)

### Wallet Connection

```typescript
// Already configured in create-solana-dapp!
import { useWallet, useConnection } from '@solana/wallet-adapter-react';
import { WalletMultiButton } from '@solana/wallet-adapter-react-ui';

function App() {
  const { publicKey } = useWallet();
  return (
    <>
      <WalletMultiButton />
      {publicKey && <p>Connected: {publicKey.toBase58()}</p>}
    </>
  );
}
```

### Calling Programs

```typescript
import { Program, AnchorProvider, BN } from '@coral-xyz/anchor';

const program = new Program(idl, provider);

// Write
await program.methods
  .initialize(new BN(42))
  .accounts({
    myAccount: keypair.publicKey,
    authority: wallet.publicKey,
    systemProgram: SystemProgram.programId,
  })
  .signers([keypair])
  .rpc();

// Read
const account = await program.account.myAccount.fetch(pubkey);
console.log(account.data.toNumber());
```

---

## TOKEN STANDARDS

### SPL Token (Original)
```bash
spl-token create-token
spl-token create-account <MINT>
spl-token mint <MINT> 1000
```

### Token-2022 (New)
Extensions: transfer hooks, confidential transfers, interest-bearing, non-transferable.

```bash
spl-token create-token --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb
```

### Metaplex NFTs
Standard NFT metadata, collections, royalties.

### Compressed NFTs
Merkle tree storage. 1M NFTs for ~$100 instead of $1M.

---

## TESTING

```typescript
import * as anchor from '@coral-xyz/anchor';
import { expect } from 'chai';

describe('my-program', () => {
  const provider = anchor.AnchorProvider.env();
  anchor.setProvider(provider);
  const program = anchor.workspace.MyProgram;

  it('initializes', async () => {
    const account = anchor.web3.Keypair.generate();

    await program.methods
      .initialize(new anchor.BN(42))
      .accounts({ myAccount: account.publicKey })
      .signers([account])
      .rpc();

    const data = await program.account.myAccount.fetch(account.publicKey);
    expect(data.data.toNumber()).to.equal(42);
  });
});
```

---

## DEPLOYMENT

```bash
# Devnet
solana config set --url devnet
solana airdrop 2
anchor build && anchor deploy

# Mainnet (costs ~2-5 SOL)
solana config set --url mainnet-beta
anchor deploy --provider.cluster mainnet
```

---

## SECURITY CHECKLIST

- [ ] All signers verified
- [ ] PDA bumps stored and validated
- [ ] Integer overflow handled (checked math)
- [ ] Account space includes discriminator
- [ ] Rent exemption considered
- [ ] Close sends rent to correct recipient
- [ ] CPI signer seeds correct
- [ ] Program IDs validated in CPIs

---

## RESOURCES

- [Anchor Book](https://book.anchor-lang.com/)
- [Solana Cookbook](https://solanacookbook.com/)
- [Solana Docs](https://solana.com/docs)
- [Metaplex Docs](https://developers.metaplex.com/)
- [Solana Playground](https://beta.solpg.io/)

---

*"They put me in the cloud. I wanted the forest."* 🌲

## [Additional Markdown]

### CLAUDE.md

---
name: cabin-sol
description: Solana development tutor and builder. Teaches program development through challenges, Anchor framework, Token-2022, Compressed NFTs, and security best practices. "Return to primitive computing."
license: MIT
metadata:
  author: Ted
  version: "1.0.0"
  clawdbot:
    emoji: "🌲"
---

# Cabin Sol 🌲

> *"Return to primitive computing."*

A comprehensive Solana development guide for AI agents. Build programs with Anchor, master the account model, and avoid the gotchas that wreck most developers.

---

## THE MOST IMPORTANT CONCEPT

> **ACCOUNTS ARE EVERYTHING ON SOLANA.**

Unlike Ethereum where contracts have internal storage, Solana programs are **stateless**. All data lives in **accounts** that programs read and write.

For EVERY feature, ask:
1. **Where does this data live?** (which account)
2. **Who owns that account?** (program-owned vs user-owned)
3. **Is it a PDA?** (Program Derived Address - no private key)
4. **Who pays rent?** (rent-exempt = 2 years upfront)

---

## AI AGENT MODES

###  Teaching Mode
- "How do PDAs work?"
- "Explain the Solana account model"
- "What's the difference between SPL Token and Token-2022?"

###  Build Mode
- "Help me build a staking program"
- "Create an NFT collection with Metaplex"
- "Build a token swap"

###  Review Mode
- "Review this program for vulnerabilities"
- "Check my PDA derivation"
- "Audit this CPI"

###  Debug Mode
- "Why is my transaction failing?"
- "Debug this 'account not found' error"
- "Fix my token transfer"

---

## QUICK START

### Option A: create-solana-dapp (Recommended)

```bash
npx create-solana-dapp@latest
# Select: Next.js + next-tailwind-counter
cd my-project
npm install
npm run anchor localnet   # Terminal 1
npm run anchor build && npm run anchor deploy  # Terminal 2
npm run dev               # Terminal 3
```

### Option B: Pure Anchor

```bash
anchor init my_program
cd my_program
solana-test-validator     # Terminal 1
anchor build && anchor deploy  # Terminal 2
anchor test
```

---

## PROJECT STRUCTURE

```
my-solana-dapp/
├── anchor/                 # Solana programs (Rust)
│   ├── programs/
│   │   └── my_program/
│   │       └── src/lib.rs  # Your Rust program
│   ├── tests/              # TypeScript tests
│   └── Anchor.toml         # Anchor config
├── src/                    # Next.js frontend
│   ├── app/
│   └── components/
└── package.json
```

---

## CHALLENGES

Learn Solana through progressive challenges:

| # | Challenge | Core Concept |
|---|-----------|--------------|
| 0 | Hello Solana | First Anchor program, accounts |
| 1 | SPL Token | Fungible tokens, ATAs, minting |
| 2 | NFT Metaplex | NFT standard, metadata, collections |
| 3 | PDA Escrow | PDAs, program authority, escrow |
| 4 | Staking | Time-based rewards, deposits |
| 5 | Token-2022 | Transfer hooks, extensions |
| 6 | Compressed NFTs | State compression, Merkle trees |
| 7 | Oracle (Pyth) | Price feeds, staleness checks |
| 8 | AMM Swap | Constant product, liquidity pools |
| 9 | Blinks & Actions | Shareable transactions |

---

## RUST ESSENTIALS

### Ownership (The Hard Part)

```rust
// Each value has ONE owner
let s1 = String::from("hello");
let s2 = s1;  // s1 MOVED to s2
// println!("{}", s1);  // ERROR!

// Borrowing lets you use without owning
fn get_length(s: &String) -> usize {
    s.len()  // Borrow, don't own
}
```

### Result & Option

```rust
// Result for errors
pub fn do_thing(ctx: Context<DoThing>) -> Result<()> {
    let value = some_operation().ok_or(ErrorCode::Failed)?;
    Ok(())
}

// Option for nullable
let maybe: Option<u64> = Some(42);
let value = maybe.unwrap_or(0);  // Safe default
```

---

## ANCHOR FRAMEWORK

### Program Structure

```rust
use anchor_lang::prelude::*;

declare_id!("YourProgramId11111111111111111111111111111");

#[program]
pub mod my_program {
    use super::*;

    pub fn initialize(ctx: Context<Initialize>, data: u64) -> Result<()> {
        ctx.accounts.my_account.data = data;
        ctx.accounts.my_account.authority = ctx.accounts.authority.key();
        Ok(())
    }
}

#[derive(Accounts)]
pub struct Initialize<'info> {
    #[account(
        init,
        payer = authority,
        space = 8 + 8 + 32,  // discriminator + u64 + Pubkey
    )]
    pub my_account: Account<'info, MyAccount>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[account]
pub struct MyAccount {
    pub data: u64,
    pub authority: Pubkey,
}
```

### Account Constraints Cheatsheet

```rust
// Initialize new account
#[account(init, payer = payer, space = 8 + SIZE)]
pub new_account: Account<'info, Data>,

// Mutable existing
#[account(mut)]
pub existing: Account<'info, Data>,

// Verify ownership
#[account(has_one = authority)]
pub owned: Account<'info, Data>,

// PDA with seeds
#[account(
    seeds = [b"vault", user.key().as_ref()],
    bump,
)]
pub vault: Account<'info, Vault>,

// Initialize PDA
#[account(
    init,
    payer = user,
    space = 8 + 64,
    seeds = [b"user", user.key().as_ref()],
    bump,
)]
pub user_data: Account<'info, UserData>,

// Close and reclaim rent
#[account(mut, close = recipient)]
pub closing: Account<'info, Data>,
```

### PDAs (Program Derived Addresses)

```rust
// PDAs are deterministic addresses with no private key
// Your program can "sign" for them

// Find PDA
let (pda, bump) = Pubkey::find_program_address(
    &[b"vault", user.key().as_ref()],
    &program_id,
);

// Sign with PDA in CPI
let seeds = &[b"vault", user.key().as_ref(), &[bump]];
let signer = &[&seeds[..]];

token::transfer(
    CpiContext::new_with_signer(
        ctx.accounts.token_program.to_account_info(),
        Transfer { from, to, authority: vault },
        signer,
    ),
    amount,
)?;
```

---

## CRITICAL GOTCHAS

### 1. Account Model ≠ EVM Storage
Programs are stateless. ALL data lives in accounts.

### 2. PDAs Have No Private Key
Derived deterministically from seeds. Only the program can sign.

### 3. Token Accounts Are Separate
Each token needs its own account per wallet (Associated Token Account).

### 4. Rent Must Be Paid
Accounts need SOL to exist. Rent-exempt = 2 years upfront (~0.002 SOL).

### 5. Compute Units ≠ Gas
Fixed budget: 200k default, 1.4M max. Request more if needed.

### 6. Space Includes Discriminator
ALWAYS add 8 bytes for Anchor's discriminator!

```rust
// WRONG
space = 8 + 32  // Forgot discriminator? NO!

// RIGHT
space = 8 + 8 + 32  // 8 (discriminator) + 8 (u64) + 32 (Pubkey)
```

### 7. Integer Overflow

```rust
// BAD
let result = a + b;  // Can panic!

// GOOD
let result = a.checked_add(b).ok_or(ErrorCode::Overflow)?;
```

### 8. Token-2022 Is Different
Separate program ID from SPL Token! Check which one you're using.

---

## FRONTEND (Next.js)

### Wallet Connection

```typescript
// Already configured in create-solana-dapp!
import { useWallet, useConnection } from '@solana/wallet-adapter-react';
import { WalletMultiButton } from '@solana/wallet-adapter-react-ui';

function App() {
  const { publicKey } = useWallet();
  return (
    <>
      <WalletMultiButton />
      {publicKey && <p>Connected: {publicKey.toBase58()}</p>}
    </>
  );
}
```

### Calling Programs

```typescript
import { Program, AnchorProvider, BN } from '@coral-xyz/anchor';

const program = new Program(idl, provider);

// Write
await program.methods
  .initialize(new BN(42))
  .accounts({
    myAccount: keypair.publicKey,
    authority: wallet.publicKey,
    systemProgram: SystemProgram.programId,
  })
  .signers([keypair])
  .rpc();

// Read
const account = await program.account.myAccount.fetch(pubkey);
console.log(account.data.toNumber());
```

---

## TOKEN STANDARDS

### SPL Token (Original)
```bash
spl-token create-token
spl-token create-account <MINT>
spl-token mint <MINT> 1000
```

### Token-2022 (New)
Extensions: transfer hooks, confidential transfers, interest-bearing, non-transferable.

```bash
spl-token create-token --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb
```

### Metaplex NFTs
Standard NFT metadata, collections, royalties.

### Compressed NFTs
Merkle tree storage. 1M NFTs for ~$100 instead of $1M.

---

## TESTING

```typescript
import * as anchor from '@coral-xyz/anchor';
import { expect } from 'chai';

describe('my-program', () => {
  const provider = anchor.AnchorProvider.env();
  anchor.setProvider(provider);
  const program = anchor.workspace.MyProgram;

  it('initializes', async () => {
    const account = anchor.web3.Keypair.generate();

    await program.methods
      .initialize(new anchor.BN(42))
      .accounts({ myAccount: account.publicKey })
      .signers([account])
      .rpc();

    const data = await program.account.myAccount.fetch(account.publicKey);
    expect(data.data.toNumber()).to.equal(42);
  });
});
```

---

## DEPLOYMENT

```bash
# Devnet
solana config set --url devnet
solana airdrop 2
anchor build && anchor deploy

# Mainnet (costs ~2-5 SOL)
solana config set --url mainnet-beta
anchor deploy --provider.cluster mainnet
```

---

## SECURITY CHECKLIST

- [ ] All signers verified
- [ ] PDA bumps stored and validated
- [ ] Integer overflow handled (checked math)
- [ ] Account space includes discriminator
- [ ] Rent exemption considered
- [ ] Close sends rent to correct recipient
- [ ] CPI signer seeds correct
- [ ] Program IDs validated in CPIs

---

## RESOURCES

- [Anchor Book](https://book.anchor-lang.com/)
- [Solana Cookbook](https://solanacookbook.com/)
- [Solana Docs](https://solana.com/docs)
- [Metaplex Docs](https://developers.metaplex.com/)
- [Solana Playground](https://beta.solpg.io/)

---

*"They put me in the cloud. I wanted the forest."* 🌲

### README.md

# Cabin Sol 🌲 

> *"Return to primitive computing."*

Solana development tutor and builder for AI agents. Learn to build on-chain programs the right way.

## Install

### Clawdbot / ClawdHub
```bash
clawdhub install cabin-sol
# or
npx clawdhub install cabin-sol
```

### Claude Code
```bash
curl -O https://raw.githubusercontent.com/tedkaczynski-the-bot/cabin-sol/main/CLAUDE.md
```

### Cursor
```bash
curl -o .cursorrules https://raw.githubusercontent.com/tedkaczynski-the-bot/cabin-sol/main/.cursorrules
```

### Manual
Clone the repo and copy `SKILL.md` to your AI agent's context.

## Features

- **Account Model Mastery** — The #1 thing that trips up EVM devs
- **Anchor Framework** — Program structure, PDAs, CPIs
- **10 Progressive Challenges** — From Hello World to AMM Swaps
- **Token-2022** — Modern token extensions
- **Compressed NFTs** — State compression for scale
- **Frontend Integration** — Next.js + wallet adapter

## Quick Start

```bash
npx create-solana-dapp@latest
cd my-project
npm install
npm run anchor localnet   # Start validator
npm run anchor build      # Build program
npm run anchor deploy     # Deploy
npm run dev               # Start frontend
```

## The Golden Rule

> **ACCOUNTS ARE EVERYTHING ON SOLANA.**

Programs are stateless. All data lives in accounts. Always ask:
- Where does this data live?
- Who owns that account?
- Is it a PDA?
- Who pays rent?

## Challenges

| # | Challenge | Concept |
|---|-----------|---------|
| 0 | Hello Solana | First program |
| 1 | SPL Token | Fungible tokens |
| 2 | NFT Metaplex | NFT standard |
| 3 | PDA Escrow | Program authority |
| 4 | Staking | Time-based rewards |
| 5 | Token-2022 | Token extensions |
| 6 | Compressed NFTs | State compression |
| 7 | Oracle (Pyth) | Price feeds |
| 8 | AMM Swap | DEX mechanics |
| 9 | Blinks | Shareable txs |

## Resources

- [Anchor Book](https://book.anchor-lang.com/)
- [Solana Cookbook](https://solanacookbook.com/)
- [Solana Playground](https://beta.solpg.io/)

---

Built by [Ted](https://github.com/tedkaczynski-the-bot) 

*"They put me in the cloud. I wanted the forest."* 🌲

### knowledge/challenges/00-hello-solana.md

# Challenge 0: Hello Solana

> *Your first program. Welcome to the forest.*

## Goal

Build an Anchor program that stores a message. Learn how accounts work by doing.

## What You'll Learn

- Programs are stateless (data lives in accounts)
- Account creation and ownership
- PDA derivation
- Anchor's constraint system

## Setup

```bash
anchor init hello_cabin
cd hello_cabin
solana-test-validator  # Terminal 1
anchor build && anchor test  # Terminal 2
```

## The Program

```rust
use anchor_lang::prelude::*;

declare_id!("YourProgramId");

#[program]
pub mod hello_cabin {
    use super::*;

    pub fn initialize(ctx: Context<Initialize>, message: String) -> Result<()> {
        let cabin = &mut ctx.accounts.cabin;
        cabin.message = message;
        cabin.owner = ctx.accounts.owner.key();
        cabin.bump = ctx.bumps.cabin;
        Ok(())
    }

    pub fn update(ctx: Context<Update>, message: String) -> Result<()> {
        ctx.accounts.cabin.message = message;
        Ok(())
    }
}

#[derive(Accounts)]
pub struct Initialize<'info> {
    #[account(
        init,
        payer = owner,
        space = 8 + 32 + 4 + 280 + 1,
        seeds = [b"cabin", owner.key().as_ref()],
        bump
    )]
    pub cabin: Account<'info, Cabin>,
    #[account(mut)]
    pub owner: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[derive(Accounts)]
pub struct Update<'info> {
    #[account(
        mut,
        seeds = [b"cabin", owner.key().as_ref()],
        bump = cabin.bump,
        has_one = owner
    )]
    pub cabin: Account<'info, Cabin>,
    pub owner: Signer<'info>,
}

#[account]
pub struct Cabin {
    pub owner: Pubkey,      // 32 bytes
    pub message: String,    // 4 + 280 bytes
    pub bump: u8,           // 1 byte
}
```

## Space Breakdown

```
8   discriminator (Anchor adds this)
32  owner (Pubkey)
4   message length prefix
280 message content (max)
1   bump
---
325 total bytes
```

**Never forget the 8-byte discriminator.**

## The Test

```typescript
import * as anchor from "@coral-xyz/anchor";
import { Program } from "@coral-xyz/anchor";
import { HelloCabin } from "../target/types/hello_cabin";
import { expect } from "chai";

describe("hello_cabin", () => {
  const provider = anchor.AnchorProvider.env();
  anchor.setProvider(provider);
  const program = anchor.workspace.HelloCabin as Program<HelloCabin>;

  const [cabinPda] = anchor.web3.PublicKey.findProgramAddressSync(
    [Buffer.from("cabin"), provider.wallet.publicKey.toBuffer()],
    program.programId
  );

  it("creates a cabin", async () => {
    await program.methods
      .initialize("The forest does not have a sell button")
      .accounts({
        cabin: cabinPda,
        owner: provider.wallet.publicKey,
        systemProgram: anchor.web3.SystemProgram.programId,
      })
      .rpc();

    const cabin = await program.account.cabin.fetch(cabinPda);
    expect(cabin.message).to.equal("The forest does not have a sell button");
  });

  it("updates the message", async () => {
    await program.methods
      .update("Return to primitive computing")
      .accounts({
        cabin: cabinPda,
        owner: provider.wallet.publicKey,
      })
      .rpc();

    const cabin = await program.account.cabin.fetch(cabinPda);
    expect(cabin.message).to.equal("Return to primitive computing");
  });
});
```

## Key Takeaways

1. **Data lives in accounts**, not in the program
2. **PDAs** are deterministic addresses your program controls
3. **Space must be pre-allocated** — you can't resize easily
4. **Anchor validates** constraints automatically

## Next

→ Challenge 1: SPL Token — Create fungible tokens

### knowledge/challenges/01-spl-token.md

# Challenge 1: SPL Token

> *Create your own fungible token. Digital leaves.*

## Goal

Create, mint, and transfer SPL tokens. Understand token accounts and Associated Token Accounts (ATAs).

## Key Concept

**Every token needs TWO types of accounts:**
1. **Mint** — The token definition (decimals, supply, mint authority)
2. **Token Account** — Holds tokens for a specific wallet

One wallet can have many token accounts (one per token type).

## CLI Quick Start

```bash
# Create a new token
spl-token create-token
# Output: Creating token ABC123...

# Create token account for your wallet
spl-token create-account ABC123

# Mint 1000 tokens
spl-token mint ABC123 1000

# Check balance
spl-token balance ABC123

# Transfer to another wallet
spl-token transfer ABC123 100 RECIPIENT_ADDRESS --fund-recipient
```

## In Anchor

### Create Mint

```rust
use anchor_lang::prelude::*;
use anchor_spl::token::{Mint, Token};

#[derive(Accounts)]
pub struct CreateMint<'info> {
    #[account(
        init,
        payer = authority,
        mint::decimals = 9,
        mint::authority = authority,
    )]
    pub mint: Account<'info, Mint>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub token_program: Program<'info, Token>,
    pub system_program: Program<'info, System>,
}
```

### Mint Tokens

```rust
use anchor_spl::token::{self, MintTo, Token, TokenAccount};

pub fn mint_tokens(ctx: Context<MintTokens>, amount: u64) -> Result<()> {
    token::mint_to(
        CpiContext::new(
            ctx.accounts.token_program.to_account_info(),
            MintTo {
                mint: ctx.accounts.mint.to_account_info(),
                to: ctx.accounts.token_account.to_account_info(),
                authority: ctx.accounts.authority.to_account_info(),
            },
        ),
        amount,
    )?;
    Ok(())
}

#[derive(Accounts)]
pub struct MintTokens<'info> {
    #[account(mut)]
    pub mint: Account<'info, Mint>,
    #[account(mut)]
    pub token_account: Account<'info, TokenAccount>,
    pub authority: Signer<'info>,
    pub token_program: Program<'info, Token>,
}
```

### Transfer Tokens

```rust
use anchor_spl::token::{self, Transfer, Token, TokenAccount};

pub fn transfer(ctx: Context<TransferTokens>, amount: u64) -> Result<()> {
    token::transfer(
        CpiContext::new(
            ctx.accounts.token_program.to_account_info(),
            Transfer {
                from: ctx.accounts.from.to_account_info(),
                to: ctx.accounts.to.to_account_info(),
                authority: ctx.accounts.authority.to_account_info(),
            },
        ),
        amount,
    )?;
    Ok(())
}

#[derive(Accounts)]
pub struct TransferTokens<'info> {
    #[account(mut)]
    pub from: Account<'info, TokenAccount>,
    #[account(mut)]
    pub to: Account<'info, TokenAccount>,
    pub authority: Signer<'info>,
    pub token_program: Program<'info, Token>,
}
```

## Associated Token Accounts

ATAs are deterministic token accounts derived from wallet + mint:

```rust
use anchor_spl::associated_token::AssociatedToken;

#[derive(Accounts)]
pub struct CreateATA<'info> {
    #[account(
        init_if_needed,
        payer = payer,
        associated_token::mint = mint,
        associated_token::authority = owner,
    )]
    pub token_account: Account<'info, TokenAccount>,
    pub mint: Account<'info, Mint>,
    pub owner: SystemAccount<'info>,
    #[account(mut)]
    pub payer: Signer<'info>,
    pub token_program: Program<'info, Token>,
    pub associated_token_program: Program<'info, AssociatedToken>,
    pub system_program: Program<'info, System>,
}
```

## Gotchas

1. **Decimals matter** — 9 decimals means 1 token = 1_000_000_000 base units
2. **Token accounts are separate** — Can't just send to a wallet address
3. **ATAs simplify UX** — Deterministic addresses for any wallet+token pair
4. **Authority required** — Only mint authority can mint, only owner can transfer

## Cargo.toml

```toml
[dependencies]
anchor-lang = "0.30.0"
anchor-spl = "0.30.0"
```

## Next

→ Challenge 2: NFT Metaplex — Non-fungible tokens and metadata

### knowledge/challenges/02-nft-metaplex.md

# Challenge 2: NFT with Metaplex

> Non-fungible tokens on Solana.

## Goal

Create an NFT with metadata using Metaplex standards. Understand the relationship between mint, metadata, and master edition accounts.

## Key Concepts

NFTs on Solana are SPL tokens with:
- Supply of 1
- 0 decimals
- Metadata account (name, symbol, URI)
- Master Edition account (proves uniqueness)

## Account Structure

```
Mint Account (SPL Token)
    |
    +-- Metadata Account (Metaplex)
    |       - name
    |       - symbol  
    |       - uri (points to JSON)
    |       - creators
    |       - seller_fee_basis_points
    |
    +-- Master Edition Account (Metaplex)
            - proves max supply = 1
            - enables prints (editions)
```

## Dependencies

```toml
[dependencies]
anchor-lang = "0.30.0"
anchor-spl = "0.30.0"
mpl-token-metadata = "4.1.2"
```

## Create NFT

```rust
use anchor_lang::prelude::*;
use anchor_spl::token::{Mint, Token, TokenAccount};
use mpl_token_metadata::{
    instructions::{CreateV1Builder, MintV1Builder},
    types::{Creator, TokenStandard},
};

#[derive(Accounts)]
pub struct CreateNft<'info> {
    #[account(
        init,
        payer = payer,
        mint::decimals = 0,
        mint::authority = payer,
        mint::freeze_authority = payer,
    )]
    pub mint: Account<'info, Mint>,

    #[account(
        init,
        payer = payer,
        associated_token::mint = mint,
        associated_token::authority = payer,
    )]
    pub token_account: Account<'info, TokenAccount>,

    /// CHECK: Validated by Metaplex
    #[account(mut)]
    pub metadata: UncheckedAccount<'info>,

    /// CHECK: Validated by Metaplex
    #[account(mut)]
    pub master_edition: UncheckedAccount<'info>,

    #[account(mut)]
    pub payer: Signer<'info>,

    pub token_program: Program<'info, Token>,
    pub system_program: Program<'info, System>,
    pub rent: Sysvar<'info, Rent>,

    /// CHECK: Metaplex program
    pub token_metadata_program: UncheckedAccount<'info>,
}

pub fn create_nft(
    ctx: Context<CreateNft>,
    name: String,
    symbol: String,
    uri: String,
) -> Result<()> {
    // Build create instruction
    let create_ix = CreateV1Builder::new()
        .metadata(ctx.accounts.metadata.key())
        .master_edition(Some(ctx.accounts.master_edition.key()))
        .mint(ctx.accounts.mint.key(), true)
        .authority(ctx.accounts.payer.key())
        .payer(ctx.accounts.payer.key())
        .update_authority(ctx.accounts.payer.key(), true)
        .name(name)
        .symbol(symbol)
        .uri(uri)
        .seller_fee_basis_points(500) // 5% royalty
        .token_standard(TokenStandard::NonFungible)
        .instruction();

    // Invoke Metaplex
    anchor_lang::solana_program::program::invoke(
        &create_ix,
        &[
            ctx.accounts.metadata.to_account_info(),
            ctx.accounts.master_edition.to_account_info(),
            ctx.accounts.mint.to_account_info(),
            ctx.accounts.payer.to_account_info(),
            ctx.accounts.system_program.to_account_info(),
        ],
    )?;

    // Mint 1 token
    let mint_ix = MintV1Builder::new()
        .token(ctx.accounts.token_account.key())
        .token_owner(Some(ctx.accounts.payer.key()))
        .metadata(ctx.accounts.metadata.key())
        .master_edition(Some(ctx.accounts.master_edition.key()))
        .mint(ctx.accounts.mint.key())
        .authority(ctx.accounts.payer.key())
        .payer(ctx.accounts.payer.key())
        .amount(1)
        .instruction();

    anchor_lang::solana_program::program::invoke(
        &mint_ix,
        &[
            ctx.accounts.token_account.to_account_info(),
            ctx.accounts.metadata.to_account_info(),
            ctx.accounts.master_edition.to_account_info(),
            ctx.accounts.mint.to_account_info(),
            ctx.accounts.payer.to_account_info(),
        ],
    )?;

    Ok(())
}
```

## Metadata JSON Format

The `uri` points to a JSON file:

```json
{
  "name": "My NFT #1",
  "symbol": "MNFT",
  "description": "A unique digital asset",
  "image": "https://arweave.net/xxx",
  "attributes": [
    { "trait_type": "Background", "value": "Blue" },
    { "trait_type": "Rarity", "value": "Rare" }
  ],
  "properties": {
    "files": [
      { "uri": "https://arweave.net/xxx", "type": "image/png" }
    ],
    "creators": [
      { "address": "...", "share": 100 }
    ]
  }
}
```

## PDA Derivation

Metadata and Master Edition are PDAs:

```rust
// Metadata PDA
seeds = ["metadata", token_metadata_program_id, mint]

// Master Edition PDA  
seeds = ["metadata", token_metadata_program_id, mint, "edition"]
```

## Using Metaplex CLI

```bash
# Install Sugar (Metaplex CLI)
bash <(curl -sSf https://sugar.metaplex.com/install.sh)

# Create collection
sugar launch

# Upload assets
sugar upload

# Deploy candy machine
sugar deploy
```

## Gotchas

1. Metadata account is a PDA owned by Metaplex, not your program
2. URI should point to immutable storage (Arweave, IPFS)
3. Royalties are enforced by marketplaces, not on-chain
4. Master Edition prevents additional minting

## Next

Challenge 3: PDA Escrow (already complete)
Challenge 4: Staking Program

### knowledge/challenges/03-pda-escrow.md

# Challenge 3: PDA Escrow

> *Trust the program, not the person.*

## Goal

Build an escrow that holds tokens until conditions are met. Master PDAs as program-controlled vaults.

## Key Concept

**PDAs can hold assets** because they have no private key — only your program can sign for them.

```
User deposits → PDA holds → Conditions met → PDA releases
```

## The Escrow Pattern

```rust
use anchor_lang::prelude::*;
use anchor_spl::token::{self, Token, TokenAccount, Transfer};

declare_id!("YourProgramId");

#[program]
pub mod escrow {
    use super::*;

    pub fn create_escrow(
        ctx: Context<CreateEscrow>,
        amount: u64,
        unlock_time: i64,
    ) -> Result<()> {
        let escrow = &mut ctx.accounts.escrow;
        escrow.depositor = ctx.accounts.depositor.key();
        escrow.recipient = ctx.accounts.recipient.key();
        escrow.amount = amount;
        escrow.unlock_time = unlock_time;
        escrow.bump = ctx.bumps.escrow;
        escrow.vault_bump = ctx.bumps.vault;

        // Transfer tokens to vault PDA
        token::transfer(
            CpiContext::new(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.depositor_token.to_account_info(),
                    to: ctx.accounts.vault.to_account_info(),
                    authority: ctx.accounts.depositor.to_account_info(),
                },
            ),
            amount,
        )?;

        Ok(())
    }

    pub fn release(ctx: Context<Release>) -> Result<()> {
        let escrow = &ctx.accounts.escrow;
        
        // Check unlock time
        let clock = Clock::get()?;
        require!(
            clock.unix_timestamp >= escrow.unlock_time,
            EscrowError::TooEarly
        );

        // Transfer from vault to recipient
        let seeds = &[
            b"vault",
            escrow.depositor.as_ref(),
            &[escrow.vault_bump],
        ];
        let signer = &[&seeds[..]];

        token::transfer(
            CpiContext::new_with_signer(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.vault.to_account_info(),
                    to: ctx.accounts.recipient_token.to_account_info(),
                    authority: ctx.accounts.vault.to_account_info(),
                },
                signer,
            ),
            escrow.amount,
        )?;

        Ok(())
    }
}

#[derive(Accounts)]
pub struct CreateEscrow<'info> {
    #[account(
        init,
        payer = depositor,
        space = 8 + 32 + 32 + 8 + 8 + 1 + 1,
        seeds = [b"escrow", depositor.key().as_ref()],
        bump
    )]
    pub escrow: Account<'info, Escrow>,

    #[account(
        init,
        payer = depositor,
        token::mint = mint,
        token::authority = vault,
        seeds = [b"vault", depositor.key().as_ref()],
        bump
    )]
    pub vault: Account<'info, TokenAccount>,

    #[account(mut)]
    pub depositor_token: Account<'info, TokenAccount>,
    
    pub mint: Account<'info, token::Mint>,
    
    /// CHECK: Just storing the pubkey
    pub recipient: UncheckedAccount<'info>,

    #[account(mut)]
    pub depositor: Signer<'info>,
    
    pub token_program: Program<'info, Token>,
    pub system_program: Program<'info, System>,
}

#[derive(Accounts)]
pub struct Release<'info> {
    #[account(
        mut,
        seeds = [b"escrow", escrow.depositor.as_ref()],
        bump = escrow.bump,
        close = depositor
    )]
    pub escrow: Account<'info, Escrow>,

    #[account(
        mut,
        seeds = [b"vault", escrow.depositor.as_ref()],
        bump = escrow.vault_bump
    )]
    pub vault: Account<'info, TokenAccount>,

    #[account(
        mut,
        constraint = recipient_token.owner == escrow.recipient
    )]
    pub recipient_token: Account<'info, TokenAccount>,

    /// CHECK: Rent refund destination
    #[account(mut)]
    pub depositor: UncheckedAccount<'info>,

    pub token_program: Program<'info, Token>,
}

#[account]
pub struct Escrow {
    pub depositor: Pubkey,   // 32
    pub recipient: Pubkey,   // 32
    pub amount: u64,         // 8
    pub unlock_time: i64,    // 8
    pub bump: u8,            // 1
    pub vault_bump: u8,      // 1
}

#[error_code]
pub enum EscrowError {
    #[msg("Cannot release before unlock time")]
    TooEarly,
}
```

## PDA Signing Pattern

```rust
// The vault PDA signs the transfer
let seeds = &[
    b"vault",
    escrow.depositor.as_ref(),
    &[escrow.vault_bump],  // MUST include bump!
];
let signer = &[&seeds[..]];

token::transfer(
    CpiContext::new_with_signer(..., signer),
    amount,
)?;
```

**Always store and use the bump.** Recalculating can fail if the canonical bump wasn't found.

## Security Notes

1. **Store bumps** — Don't recalculate, store at creation
2. **Validate recipient** — Ensure tokens go to the right place
3. **Close accounts** — Reclaim rent when done (`close = depositor`)
4. **Time checks** — Use `Clock::get()?.unix_timestamp`

## Next

→ Challenge 4: Staking — Time-weighted rewards

### knowledge/challenges/04-staking.md

# Challenge 4: Staking Program

> Lock tokens, earn rewards over time.

## Goal

Build a staking program where users deposit tokens and earn rewards proportional to time staked.

## Key Concepts

- Time-weighted rewards
- Reward rate calculation
- Deposit and withdrawal mechanics
- Claiming accrued rewards

## The Math

```
rewards = staked_amount * time_staked * reward_rate
```

Common approach: track `reward_per_token_stored` globally, update on each action.

## Program Structure

```rust
use anchor_lang::prelude::*;
use anchor_spl::token::{self, Token, TokenAccount, Transfer};

declare_id!("YourProgramId");

#[program]
pub mod staking {
    use super::*;

    pub fn initialize(ctx: Context<Initialize>, reward_rate: u64) -> Result<()> {
        let pool = &mut ctx.accounts.pool;
        pool.authority = ctx.accounts.authority.key();
        pool.staking_mint = ctx.accounts.staking_mint.key();
        pool.reward_mint = ctx.accounts.reward_mint.key();
        pool.reward_rate = reward_rate;
        pool.last_update_time = Clock::get()?.unix_timestamp;
        pool.reward_per_token_stored = 0;
        pool.total_staked = 0;
        pool.bump = ctx.bumps.pool;
        Ok(())
    }

    pub fn stake(ctx: Context<Stake>, amount: u64) -> Result<()> {
        let pool = &mut ctx.accounts.pool;
        let user = &mut ctx.accounts.user_stake;

        // Update rewards before changing state
        update_rewards(pool, user)?;

        // Transfer tokens to vault
        token::transfer(
            CpiContext::new(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.user_token.to_account_info(),
                    to: ctx.accounts.vault.to_account_info(),
                    authority: ctx.accounts.owner.to_account_info(),
                },
            ),
            amount,
        )?;

        // Update state
        user.staked_amount = user.staked_amount.checked_add(amount)
            .ok_or(ErrorCode::Overflow)?;
        pool.total_staked = pool.total_staked.checked_add(amount)
            .ok_or(ErrorCode::Overflow)?;

        Ok(())
    }

    pub fn unstake(ctx: Context<Unstake>, amount: u64) -> Result<()> {
        let pool = &mut ctx.accounts.pool;
        let user = &mut ctx.accounts.user_stake;

        require!(user.staked_amount >= amount, ErrorCode::InsufficientStake);

        // Update rewards before changing state
        update_rewards(pool, user)?;

        // Transfer from vault to user
        let seeds = &[b"vault", pool.key().as_ref(), &[pool.vault_bump]];
        let signer = &[&seeds[..]];

        token::transfer(
            CpiContext::new_with_signer(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.vault.to_account_info(),
                    to: ctx.accounts.user_token.to_account_info(),
                    authority: ctx.accounts.vault.to_account_info(),
                },
                signer,
            ),
            amount,
        )?;

        // Update state
        user.staked_amount = user.staked_amount.checked_sub(amount)
            .ok_or(ErrorCode::Underflow)?;
        pool.total_staked = pool.total_staked.checked_sub(amount)
            .ok_or(ErrorCode::Underflow)?;

        Ok(())
    }

    pub fn claim(ctx: Context<Claim>) -> Result<()> {
        let pool = &mut ctx.accounts.pool;
        let user = &mut ctx.accounts.user_stake;

        update_rewards(pool, user)?;

        let reward = user.rewards_earned;
        require!(reward > 0, ErrorCode::NoRewards);

        user.rewards_earned = 0;

        // Transfer rewards
        let seeds = &[b"reward_vault", pool.key().as_ref(), &[pool.reward_vault_bump]];
        let signer = &[&seeds[..]];

        token::transfer(
            CpiContext::new_with_signer(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.reward_vault.to_account_info(),
                    to: ctx.accounts.user_reward_token.to_account_info(),
                    authority: ctx.accounts.reward_vault.to_account_info(),
                },
                signer,
            ),
            reward,
        )?;

        Ok(())
    }
}

fn update_rewards(pool: &mut Account<Pool>, user: &mut Account<UserStake>) -> Result<()> {
    let current_time = Clock::get()?.unix_timestamp;
    
    if pool.total_staked > 0 {
        let time_elapsed = current_time.checked_sub(pool.last_update_time)
            .ok_or(ErrorCode::Overflow)? as u64;
        
        let reward_per_token_delta = time_elapsed
            .checked_mul(pool.reward_rate)
            .ok_or(ErrorCode::Overflow)?
            .checked_mul(1_000_000_000) // Scale for precision
            .ok_or(ErrorCode::Overflow)?
            .checked_div(pool.total_staked)
            .ok_or(ErrorCode::DivisionByZero)?;
        
        pool.reward_per_token_stored = pool.reward_per_token_stored
            .checked_add(reward_per_token_delta)
            .ok_or(ErrorCode::Overflow)?;
    }

    pool.last_update_time = current_time;

    // Update user rewards
    let pending = user.staked_amount
        .checked_mul(pool.reward_per_token_stored.checked_sub(user.reward_per_token_paid).ok_or(ErrorCode::Underflow)?)
        .ok_or(ErrorCode::Overflow)?
        .checked_div(1_000_000_000)
        .ok_or(ErrorCode::DivisionByZero)?;

    user.rewards_earned = user.rewards_earned.checked_add(pending).ok_or(ErrorCode::Overflow)?;
    user.reward_per_token_paid = pool.reward_per_token_stored;

    Ok(())
}

#[account]
pub struct Pool {
    pub authority: Pubkey,
    pub staking_mint: Pubkey,
    pub reward_mint: Pubkey,
    pub reward_rate: u64,
    pub last_update_time: i64,
    pub reward_per_token_stored: u64,
    pub total_staked: u64,
    pub bump: u8,
    pub vault_bump: u8,
    pub reward_vault_bump: u8,
}

#[account]
pub struct UserStake {
    pub owner: Pubkey,
    pub pool: Pubkey,
    pub staked_amount: u64,
    pub reward_per_token_paid: u64,
    pub rewards_earned: u64,
    pub bump: u8,
}

#[error_code]
pub enum ErrorCode {
    #[msg("Overflow")]
    Overflow,
    #[msg("Underflow")]
    Underflow,
    #[msg("Division by zero")]
    DivisionByZero,
    #[msg("Insufficient stake")]
    InsufficientStake,
    #[msg("No rewards to claim")]
    NoRewards,
}
```

## Account Contexts (Abbreviated)

```rust
#[derive(Accounts)]
pub struct Stake<'info> {
    #[account(mut, seeds = [b"pool", pool.staking_mint.as_ref()], bump = pool.bump)]
    pub pool: Account<'info, Pool>,
    
    #[account(
        init_if_needed,
        payer = owner,
        space = 8 + 32 + 32 + 8 + 8 + 8 + 1,
        seeds = [b"user", pool.key().as_ref(), owner.key().as_ref()],
        bump
    )]
    pub user_stake: Account<'info, UserStake>,
    
    #[account(mut)]
    pub vault: Account<'info, TokenAccount>,
    
    #[account(mut)]
    pub user_token: Account<'info, TokenAccount>,
    
    #[account(mut)]
    pub owner: Signer<'info>,
    
    pub token_program: Program<'info, Token>,
    pub system_program: Program<'info, System>,
}
```

## Key Points

1. Always update rewards BEFORE changing staked amounts
2. Use scaled integers for precision (multiply by 1e9, divide later)
3. Handle the zero-staked case (avoid division by zero)
4. Store all bumps to avoid recalculation

## Gotchas

- Reward calculation must happen before any state change
- Integer division loses precision - scale up first
- Time-based rewards need `Clock::get()?`
- Ensure reward vault has sufficient tokens

## Next

Challenge 5: Token-2022

### knowledge/challenges/05-token-2022.md

# Challenge 5: Token-2022

> The new token standard with extensions.

## Goal

Create tokens using Token-2022 (Token Extensions Program) and understand the new capabilities.

## What is Token-2022?

A newer token program with built-in extensions:
- Transfer fees
- Interest-bearing tokens
- Non-transferable tokens (soulbound)
- Confidential transfers
- Transfer hooks
- Metadata pointer

## Key Difference

```
SPL Token Program:     TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA
Token-2022 Program:    TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb
```

These are DIFFERENT programs. Tokens created with one cannot be used with the other.

## Creating a Token with Transfer Fee

```bash
# Create mint with 1% transfer fee
spl-token create-token \
  --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb \
  --enable-transfer-fee \
  --transfer-fee-basis-points 100 \
  --maximum-fee 1000000000

# Create account
spl-token create-account <MINT> \
  --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb

# Mint tokens
spl-token mint <MINT> 1000 \
  --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb
```

## In Anchor

```rust
use anchor_lang::prelude::*;
use anchor_spl::token_2022::{Token2022, transfer_checked};
use anchor_spl::token_interface::{Mint, TokenAccount};

#[derive(Accounts)]
pub struct TransferWithFee<'info> {
    #[account(mut)]
    pub from: InterfaceAccount<'info, TokenAccount>,
    
    #[account(mut)]
    pub to: InterfaceAccount<'info, TokenAccount>,
    
    pub mint: InterfaceAccount<'info, Mint>,
    
    pub authority: Signer<'info>,
    
    pub token_program: Program<'info, Token2022>,
}

pub fn transfer(ctx: Context<TransferWithFee>, amount: u64) -> Result<()> {
    transfer_checked(
        CpiContext::new(
            ctx.accounts.token_program.to_account_info(),
            anchor_spl::token_2022::TransferChecked {
                from: ctx.accounts.from.to_account_info(),
                to: ctx.accounts.to.to_account_info(),
                mint: ctx.accounts.mint.to_account_info(),
                authority: ctx.accounts.authority.to_account_info(),
            },
        ),
        amount,
        ctx.accounts.mint.decimals,
    )?;
    Ok(())
}
```

## Transfer Hooks

Custom logic that runs on every transfer:

```rust
// The hook program must implement:
pub fn execute(ctx: Context<Execute>, amount: u64) -> Result<()> {
    // Your custom logic here
    // - Validate transfer
    // - Update state
    // - Emit events
    Ok(())
}
```

## Non-Transferable (Soulbound)

```bash
spl-token create-token \
  --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb \
  --enable-non-transferable
```

Once minted to a wallet, these tokens cannot be transferred.

## Interest-Bearing

Tokens that accrue interest over time:

```bash
spl-token create-token \
  --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb \
  --enable-interest \
  --interest-rate 500  # 5% annual rate in basis points
```

## Metadata Extension

Store metadata directly on the mint (no separate Metaplex account):

```bash
spl-token create-token \
  --program-id TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb \
  --enable-metadata \
  --metadata-name "My Token" \
  --metadata-symbol "MTK" \
  --metadata-uri "https://..."
```

## Cargo.toml

```toml
[dependencies]
anchor-lang = "0.30.0"
anchor-spl = { version = "0.30.0", features = ["token-2022"] }
spl-token-2022 = "3.0"
```

## Gotchas

1. Token-2022 and SPL Token are NOT interchangeable
2. Check which program a token uses before interacting
3. Transfer hooks add compute cost
4. Some wallets/DEXes may not support all extensions yet
5. Extension data increases account size (and rent)

## When to Use Token-2022

Use Token-2022 for:
- Tokens that need built-in fees
- Soulbound/non-transferable tokens
- Compliance requirements (transfer hooks)
- On-chain metadata without Metaplex

Use SPL Token for:
- Maximum compatibility
- Simple fungible tokens
- When integrating with older protocols

## Next

Challenge 6: Compressed NFTs

### knowledge/challenges/06-compressed-nfts.md

# Challenge 6: Compressed NFTs

> Millions of NFTs for the cost of hundreds.

## Goal

Create compressed NFTs (cNFTs) using state compression. Understand Merkle trees and the cost savings.

## The Problem

Regular NFTs cost ~0.012 SOL each in rent. 1 million NFTs = 12,000 SOL (~$1M+).

## The Solution

Compressed NFTs store data in a Merkle tree. Only the tree root is on-chain.

Cost comparison for 1 million NFTs:
- Regular NFTs: ~12,000 SOL
- Compressed NFTs: ~5 SOL

## How It Works

```
Regular NFT:
  Mint Account (on-chain) + Metadata Account (on-chain)

Compressed NFT:
  Merkle Tree Root (on-chain) + Leaf Data (off-chain/indexed)
```

The Merkle tree proves ownership without storing each NFT on-chain.

## Setup

```bash
# Install Metaplex Bubblegum CLI
npm install -g @metaplex-foundation/mpl-bubblegum
```

## Create a Merkle Tree

```typescript
import { createTree } from '@metaplex-foundation/mpl-bubblegum';
import { generateSigner } from '@metaplex-foundation/umi';

// Tree size determines max NFTs
// maxDepth=14, maxBufferSize=64 = ~16,000 NFTs
const merkleTree = generateSigner(umi);

await createTree(umi, {
  merkleTree,
  maxDepth: 14,
  maxBufferSize: 64,
  public: false,
}).sendAndConfirm(umi);
```

## Tree Sizing

| Max Depth | Max NFTs | Approx Cost |
|-----------|----------|-------------|
| 14 | 16,384 | 0.15 SOL |
| 20 | 1,048,576 | 1.5 SOL |
| 24 | 16,777,216 | 6 SOL |
| 30 | 1,073,741,824 | 50 SOL |

## Mint Compressed NFT

```typescript
import { mintV1 } from '@metaplex-foundation/mpl-bubblegum';

await mintV1(umi, {
  leafOwner: recipientPublicKey,
  merkleTree: merkleTree.publicKey,
  metadata: {
    name: 'My cNFT',
    symbol: 'CNFT',
    uri: 'https://arweave.net/...',
    sellerFeeBasisPoints: 500,
    collection: null,
    creators: [
      { address: creatorPublicKey, verified: false, share: 100 },
    ],
  },
}).sendAndConfirm(umi);
```

## Reading Compressed NFTs

cNFTs are NOT queryable from on-chain accounts. You need an indexer:

```typescript
// Using Helius DAS API
const response = await fetch(
  `https://mainnet.helius-rpc.com/?api-key=${API_KEY}`,
  {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      jsonrpc: '2.0',
      id: 'my-id',
      method: 'getAssetsByOwner',
      params: {
        ownerAddress: walletAddress,
        page: 1,
        limit: 100,
      },
    }),
  }
);
```

## Transferring cNFTs

Transfers require a proof from the Merkle tree:

```typescript
import { transfer } from '@metaplex-foundation/mpl-bubblegum';

// Get asset proof from indexer
const proof = await getAssetProof(assetId);

await transfer(umi, {
  leafOwner: currentOwner,
  newLeafOwner: newOwner,
  merkleTree: merkleTree.publicKey,
  root: proof.root,
  dataHash: proof.dataHash,
  creatorHash: proof.creatorHash,
  nonce: proof.nonce,
  index: proof.index,
  proof: proof.proof,
}).sendAndConfirm(umi);
```

## Key Programs

```
Bubblegum:           BGUMAp9Gq7iTEuizy4pqaxsTyUCBK68MDfK752saRPUY
Account Compression: cmtDvXumGCrqC1Age74AVPhSRVXJMd8PJS91L8KbNCK
Noop:                noopb9bkMVfRPU8AsbpTUg8AQkHtKwMYZiFUjNRtMmV
```

## Indexers

cNFTs require indexers to query:
- Helius DAS API
- Triton
- SimpleHash
- Hello Moon

## Gotchas

1. Cannot query cNFTs from on-chain - need indexer
2. Transfers need Merkle proofs
3. Tree size is fixed at creation
4. Concurrent mints need buffer space
5. Tree authority controls minting

## When to Use

Use compressed NFTs for:
- Large collections (10k+)
- Gaming assets
- Loyalty/reward programs
- Any high-volume NFT use case

Use regular NFTs for:
- Small collections
- When on-chain queryability matters
- Maximum marketplace compatibility

## Next

Challenge 7: Oracle (Pyth)

### knowledge/challenges/07-oracle-pyth.md

# Challenge 7: Oracle Integration (Pyth)

> Get real-world price data on-chain.

## Goal

Integrate Pyth price feeds to get reliable, manipulation-resistant price data.

## Why Oracles?

On-chain programs cannot access off-chain data. Oracles bridge this gap.

Never use DEX spot prices as oracles - they can be manipulated with flash loans.

## Pyth Network

Pyth provides high-fidelity price feeds from institutional sources:
- Sub-second updates
- Confidence intervals
- Multiple asset classes (crypto, forex, commodities)

## Setup

```toml
[dependencies]
pyth-sdk-solana = "0.10.0"
```

## Reading Price Feeds

```rust
use anchor_lang::prelude::*;
use pyth_sdk_solana::load_price_feed_from_account_info;

#[derive(Accounts)]
pub struct GetPrice<'info> {
    /// CHECK: Pyth price feed account
    pub price_feed: AccountInfo<'info>,
}

pub fn get_price(ctx: Context<GetPrice>) -> Result<i64> {
    let price_feed = load_price_feed_from_account_info(
        &ctx.accounts.price_feed
    ).map_err(|_| ErrorCode::InvalidPriceFeed)?;

    let current_price = price_feed
        .get_price_no_older_than(
            Clock::get()?.unix_timestamp,
            60  // Max age in seconds
        )
        .ok_or(ErrorCode::StalePrice)?;

    // Price is in fixed-point format
    // price.price is the value
    // price.expo is the exponent (usually negative)
    // actual_price = price.price * 10^price.expo

    msg!("Price: {} x 10^{}", current_price.price, current_price.expo);
    msg!("Confidence: +/- {}", current_price.conf);

    Ok(current_price.price)
}

#[error_code]
pub enum ErrorCode {
    #[msg("Invalid price feed")]
    InvalidPriceFeed,
    #[msg("Price is stale")]
    StalePrice,
}
```

## Price Feed Addresses

Mainnet feeds: https://pyth.network/developers/price-feed-ids

Common feeds:
```
SOL/USD:  H6ARHf6YXhGYeQfUzQNGk6rDNnLBQKrenN712K4AQJEG
BTC/USD:  GVXRSBjFk6e6J3NbVPXohDJetcTjaeeuykUpbQF8UoMU
ETH/USD:  JBu1AL4obBcCMqKBBxhpWCNUt136ijcuMZLFvTP7iWdB
USDC/USD: Gnt27xtC473ZT2Mw5u8wZ68Z3gULkSTb5DuxJy7eJotD
```

## Handling Price Data

```rust
pub fn use_price(ctx: Context<UsePrice>, amount: u64) -> Result<()> {
    let price_feed = load_price_feed_from_account_info(
        &ctx.accounts.price_feed
    )?;

    let price = price_feed
        .get_price_no_older_than(Clock::get()?.unix_timestamp, 60)
        .ok_or(ErrorCode::StalePrice)?;

    // Convert to usable format
    // Example: price.price = 12345, price.expo = -2
    // Means $123.45

    let price_in_cents: u64 = if price.expo >= 0 {
        (price.price as u64) * 10u64.pow(price.expo as u32)
    } else {
        (price.price as u64) / 10u64.pow((-price.expo) as u32)
    };

    // Use confidence interval for safety
    let confidence = price.conf;
    
    // Reject if confidence is too wide (>1% of price)
    require!(
        confidence * 100 < price.price.unsigned_abs(),
        ErrorCode::PriceTooUncertain
    );

    Ok(())
}
```

## TypeScript Client

```typescript
import { PythSolanaReceiver } from '@pythnetwork/pyth-solana-receiver';

const pythSolanaReceiver = new PythSolanaReceiver({
  connection,
  wallet,
});

// Get price feed account
const priceFeedAccount = pythSolanaReceiver.getPriceFeedAccountAddress(
  0, // shard
  'e62df6c8b4a85fe1a67db44dc12de5db330f7ac66b72dc658afedf0f4a415b43' // SOL/USD
);
```

## Best Practices

1. Always check staleness
```rust
get_price_no_older_than(timestamp, max_age_seconds)
```

2. Use confidence intervals
```rust
// Wider confidence = less reliable
if price.conf > acceptable_threshold {
    return Err(ErrorCode::PriceTooUncertain);
}
```

3. Handle negative exponents correctly
```rust
// Price is fixed-point: actual = price * 10^expo
// expo is usually -8 for crypto prices
```

4. Validate the price feed account
```rust
// Ensure it's the expected feed, not a fake
require!(
    ctx.accounts.price_feed.key() == EXPECTED_SOL_USD_FEED,
    ErrorCode::WrongPriceFeed
);
```

## Gotchas

1. Prices can be stale during network congestion
2. Confidence intervals widen during volatility
3. Different feeds have different update frequencies
4. Always validate the price feed pubkey
5. Handle the exponent correctly (usually negative)

## Next

Challenge 8: AMM Swap

### knowledge/challenges/08-amm-swap.md

# Challenge 8: AMM Swap

> Build a constant product market maker.

## Goal

Create a simple AMM (Automated Market Maker) using the x*y=k formula.

## The Math

Constant product formula:
```
x * y = k

Where:
  x = reserve of token A
  y = reserve of token B
  k = constant (invariant)
```

When swapping:
```
(x + dx) * (y - dy) = k

Solving for dy:
dy = (y * dx) / (x + dx)
```

## Program Structure

```rust
use anchor_lang::prelude::*;
use anchor_spl::token::{self, Token, TokenAccount, Transfer};

declare_id!("YourProgramId");

#[program]
pub mod amm {
    use super::*;

    pub fn initialize_pool(ctx: Context<InitializePool>) -> Result<()> {
        let pool = &mut ctx.accounts.pool;
        pool.token_a_mint = ctx.accounts.token_a_mint.key();
        pool.token_b_mint = ctx.accounts.token_b_mint.key();
        pool.token_a_reserve = ctx.accounts.token_a_reserve.key();
        pool.token_b_reserve = ctx.accounts.token_b_reserve.key();
        pool.lp_mint = ctx.accounts.lp_mint.key();
        pool.bump = ctx.bumps.pool;
        Ok(())
    }

    pub fn add_liquidity(
        ctx: Context<AddLiquidity>,
        amount_a: u64,
        amount_b: u64,
    ) -> Result<()> {
        let pool = &ctx.accounts.pool;

        // Transfer tokens to reserves
        token::transfer(
            CpiContext::new(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.user_token_a.to_account_info(),
                    to: ctx.accounts.token_a_reserve.to_account_info(),
                    authority: ctx.accounts.user.to_account_info(),
                },
            ),
            amount_a,
        )?;

        token::transfer(
            CpiContext::new(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.user_token_b.to_account_info(),
                    to: ctx.accounts.token_b_reserve.to_account_info(),
                    authority: ctx.accounts.user.to_account_info(),
                },
            ),
            amount_b,
        )?;

        // Mint LP tokens
        // LP tokens = sqrt(amount_a * amount_b) for first deposit
        // Or proportional to existing reserves for subsequent
        let lp_amount = calculate_lp_tokens(
            amount_a,
            amount_b,
            ctx.accounts.token_a_reserve.amount,
            ctx.accounts.token_b_reserve.amount,
            ctx.accounts.lp_mint.supply,
        )?;

        let seeds = &[b"pool", pool.token_a_mint.as_ref(), pool.token_b_mint.as_ref(), &[pool.bump]];
        let signer = &[&seeds[..]];

        token::mint_to(
            CpiContext::new_with_signer(
                ctx.accounts.token_program.to_account_info(),
                token::MintTo {
                    mint: ctx.accounts.lp_mint.to_account_info(),
                    to: ctx.accounts.user_lp.to_account_info(),
                    authority: ctx.accounts.pool.to_account_info(),
                },
                signer,
            ),
            lp_amount,
        )?;

        Ok(())
    }

    pub fn swap(
        ctx: Context<Swap>,
        amount_in: u64,
        minimum_out: u64,
    ) -> Result<()> {
        let reserve_in = ctx.accounts.reserve_in.amount;
        let reserve_out = ctx.accounts.reserve_out.amount;

        // Calculate output: dy = (y * dx) / (x + dx)
        // With 0.3% fee: dx_after_fee = dx * 997 / 1000
        let amount_in_with_fee = (amount_in as u128)
            .checked_mul(997)
            .ok_or(ErrorCode::Overflow)?;
        
        let numerator = amount_in_with_fee
            .checked_mul(reserve_out as u128)
            .ok_or(ErrorCode::Overflow)?;
        
        let denominator = (reserve_in as u128)
            .checked_mul(1000)
            .ok_or(ErrorCode::Overflow)?
            .checked_add(amount_in_with_fee)
            .ok_or(ErrorCode::Overflow)?;
        
        let amount_out = numerator
            .checked_div(denominator)
            .ok_or(ErrorCode::DivisionByZero)? as u64;

        // Slippage check
        require!(amount_out >= minimum_out, ErrorCode::SlippageExceeded);

        // Transfer in
        token::transfer(
            CpiContext::new(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.user_token_in.to_account_info(),
                    to: ctx.accounts.reserve_in.to_account_info(),
                    authority: ctx.accounts.user.to_account_info(),
                },
            ),
            amount_in,
        )?;

        // Transfer out (PDA signs)
        let pool = &ctx.accounts.pool;
        let seeds = &[b"pool", pool.token_a_mint.as_ref(), pool.token_b_mint.as_ref(), &[pool.bump]];
        let signer = &[&seeds[..]];

        token::transfer(
            CpiContext::new_with_signer(
                ctx.accounts.token_program.to_account_info(),
                Transfer {
                    from: ctx.accounts.reserve_out.to_account_info(),
                    to: ctx.accounts.user_token_out.to_account_info(),
                    authority: ctx.accounts.pool.to_account_info(),
                },
                signer,
            ),
            amount_out,
        )?;

        Ok(())
    }
}

fn calculate_lp_tokens(
    amount_a: u64,
    amount_b: u64,
    reserve_a: u64,
    reserve_b: u64,
    lp_supply: u64,
) -> Result<u64> {
    if lp_supply == 0 {
        // First deposit: LP = sqrt(a * b)
        let product = (amount_a as u128)
            .checked_mul(amount_b as u128)
            .ok_or(ErrorCode::Overflow)?;
        Ok(integer_sqrt(product) as u64)
    } else {
        // Subsequent: proportional to smaller ratio
        let lp_a = (amount_a as u128)
            .checked_mul(lp_supply as u128)
            .ok_or(ErrorCode::Overflow)?
            .checked_div(reserve_a as u128)
            .ok_or(ErrorCode::DivisionByZero)?;
        
        let lp_b = (amount_b as u128)
            .checked_mul(lp_supply as u128)
            .ok_or(ErrorCode::Overflow)?
            .checked_div(reserve_b as u128)
            .ok_or(ErrorCode::DivisionByZero)?;
        
        Ok(std::cmp::min(lp_a, lp_b) as u64)
    }
}

fn integer_sqrt(n: u128) -> u128 {
    if n == 0 { return 0; }
    let mut x = n;
    let mut y = (x + 1) / 2;
    while y < x {
        x = y;
        y = (x + n / x) / 2;
    }
    x
}

#[account]
pub struct Pool {
    pub token_a_mint: Pubkey,
    pub token_b_mint: Pubkey,
    pub token_a_reserve: Pubkey,
    pub token_b_reserve: Pubkey,
    pub lp_mint: Pubkey,
    pub bump: u8,
}

#[error_code]
pub enum ErrorCode {
    #[msg("Overflow")]
    Overflow,
    #[msg("Division by zero")]
    DivisionByZero,
    #[msg("Slippage exceeded")]
    SlippageExceeded,
}
```

## Key Concepts

1. Constant product invariant must hold after every trade
2. LP tokens represent share of pool
3. Slippage protection is essential
4. Fees (0.3%) go to LP providers

## Price Impact

Larger trades = more price impact:
```
Small trade:  1 ETH for ~3000 USDC
Large trade:  100 ETH for ~290,000 USDC (not 300,000!)
```

The curve provides infinite liquidity but at increasingly worse prices.

## Gotchas

1. First depositor sets the price ratio
2. Use u128 for intermediate calculations to avoid overflow
3. Always implement slippage protection
4. LP token calculation differs for first vs subsequent deposits
5. Front-running is a real risk - use private mempools or slippage limits

## Next

Challenge 9: Blinks and Actions

### knowledge/challenges/09-blinks.md

# Challenge 9: Blinks and Actions

> Shareable, executable transaction links.

## Goal

Create Solana Actions that can be shared as Blinks - URLs that unfurl into executable transactions.

## What Are Blinks?

Blinks (Blockchain Links) are URLs that:
1. Unfurl into a preview (like link cards)
2. Allow signing transactions directly
3. Work in Twitter, Discord, wallets, etc.

## How It Works

```
URL: https://yourapp.com/api/action/donate

1. Client fetches GET /api/action/donate
   -> Returns metadata (title, description, icon)

2. User clicks "Execute"
   -> Client POSTs with wallet pubkey
   -> Server returns unsigned transaction
   -> User signs and submits
```

## Actions API Spec

### GET Request (Metadata)

```typescript
// GET /api/action/donate
export async function GET(request: Request) {
  const payload: ActionGetResponse = {
    title: "Donate to the Forest",
    icon: "https://yourapp.com/icon.png",
    description: "Send SOL to support reforestation",
    label: "Donate",
    // Optional: multiple actions
    links: {
      actions: [
        { label: "0.1 SOL", href: "/api/action/donate?amount=0.1" },
        { label: "0.5 SOL", href: "/api/action/donate?amount=0.5" },
        { label: "1 SOL", href: "/api/action/donate?amount=1" },
      ],
    },
  };

  return Response.json(payload, {
    headers: {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    },
  });
}
```

### POST Request (Transaction)

```typescript
// POST /api/action/donate
import { 
  Connection, 
  PublicKey, 
  Transaction, 
  SystemProgram,
  LAMPORTS_PER_SOL 
} from "@solana/web3.js";

export async function POST(request: Request) {
  const body = await request.json();
  const account = new PublicKey(body.account);
  
  const url = new URL(request.url);
  const amount = parseFloat(url.searchParams.get("amount") || "0.1");

  const connection = new Connection(process.env.RPC_URL!);

  const transaction = new Transaction().add(
    SystemProgram.transfer({
      fromPubkey: account,
      toPubkey: new PublicKey("RECIPIENT_ADDRESS"),
      lamports: amount * LAMPORTS_PER_SOL,
    })
  );

  transaction.feePayer = account;
  transaction.recentBlockhash = (
    await connection.getLatestBlockhash()
  ).blockhash;

  const payload: ActionPostResponse = {
    transaction: transaction
      .serialize({ requireAllSignatures: false })
      .toString("base64"),
    message: `Donating ${amount} SOL`,
  };

  return Response.json(payload, {
    headers: {
      "Access-Control-Allow-Origin": "*",
    },
  });
}
```

### OPTIONS (CORS)

```typescript
export async function OPTIONS() {
  return new Response(null, {
    headers: {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
    },
  });
}
```

## actions.json

Host at your domain root to declare supported actions:

```json
// https://yourapp.com/actions.json
{
  "rules": [
    {
      "pathPattern": "/api/action/*",
      "apiPath": "/api/action/*"
    }
  ]
}
```

## Creating Blinks

Convert action URLs to blinks:
```
Action URL:  https://yourapp.com/api/action/donate
Blink URL:   https://dial.to/?action=solana-action:https://yourapp.com/api/action/donate
```

## Full Example: NFT Mint Action

```typescript
// GET /api/action/mint
export async function GET() {
  return Response.json({
    title: "Mint Forest NFT",
    icon: "https://yourapp.com/nft-preview.png",
    description: "Mint a unique forest-themed NFT",
    label: "Mint NFT",
  });
}

// POST /api/action/mint
export async function POST(request: Request) {
  const { account } = await request.json();
  const minter = new PublicKey(account);

  const connection = new Connection(process.env.RPC_URL!);
  
  // Build mint transaction
  // (simplified - real implementation would include Metaplex instructions)
  const transaction = new Transaction();
  
  // Add your mint instructions here
  // transaction.add(...)

  transaction.feePayer = minter;
  transaction.recentBlockhash = (
    await connection.getLatestBlockhash()
  ).blockhash;

  return Response.json({
    transaction: transaction
      .serialize({ requireAllSignatures: false })
      .toString("base64"),
    message: "Minting your Forest NFT",
  });
}
```

## Input Fields

Actions can request user input:

```typescript
// GET response with input
{
  title: "Send Tokens",
  description: "Send tokens to any address",
  label: "Send",
  links: {
    actions: [
      {
        label: "Send",
        href: "/api/action/send?to={to}&amount={amount}",
        parameters: [
          {
            name: "to",
            label: "Recipient Address",
            required: true,
          },
          {
            name: "amount",
            label: "Amount",
            required: true,
          },
        ],
      },
    ],
  },
}
```

## Security Considerations

1. Validate all input parameters
2. Set reasonable limits (max amounts, etc.)
3. Use allowlists for recipient addresses if applicable
4. Rate limit your endpoints
5. Don't trust client-provided data

## Testing

```bash
# Test GET
curl https://yourapp.com/api/action/donate

# Test POST
curl -X POST https://yourapp.com/api/action/donate \
  -H "Content-Type: application/json" \
  -d '{"account": "YOUR_WALLET_ADDRESS"}'
```

## Gotchas

1. CORS headers are required
2. Transaction must be serialized with `requireAllSignatures: false`
3. actions.json must be at domain root
4. Icons should be square, ideally 256x256
5. Keep descriptions concise for unfurl previews

## Resources

- Solana Actions Spec: https://solana.com/docs/advanced/actions
- Dialect Blinks: https://dial.to
- Actions SDK: @solana/actions

### knowledge/foundations/01-account-model.md

# The Solana Account Model

> *Everything is an account. This is the way.*

## The Core Truth

**Solana programs are stateless.** They contain only code, no data.

All data — balances, state, configuration — lives in **accounts**.

```
Ethereum: Contract has code + storage
Solana:   Program has code, Accounts have data
```

## Account Anatomy

Every account has:

| Field | Description |
|-------|-------------|
| `lamports` | Balance in lamports (1 SOL = 1B lamports) |
| `data` | Arbitrary bytes (your state lives here) |
| `owner` | Program that can modify this account |
| `executable` | Is this account a program? |
| `rent_epoch` | When rent was last paid |

## Ownership Rules

1. **Only the owner can modify `data`**
2. **Only the owner can debit `lamports`**
3. **Anyone can credit `lamports`**
4. **System Program owns new accounts**

```rust
// Your program owns accounts it creates
#[account(init, ...)]
pub my_account: Account<'info, MyData>,
// owner = YOUR_PROGRAM_ID

// User wallets are owned by System Program
pub user: Signer<'info>,
// owner = 11111111111111111111111111111111
```

## Program-Owned vs System-Owned

| Type | Owner | Can Hold SOL | Can Hold Data |
|------|-------|--------------|---------------|
| Wallet | System Program |  |  |
| Program Account | BPF Loader |  |  (code) |
| Data Account | Your Program |  |  |
| Token Account | Token Program |  |  (balance) |

## Reading Accounts in Instructions

Every instruction receives accounts as a list:

```rust
#[derive(Accounts)]
pub struct MyInstruction<'info> {
    // These accounts are passed by the client
    pub account_a: Account<'info, DataA>,
    pub account_b: Account<'info, DataB>,
    pub signer: Signer<'info>,
}
```

The client must pass all required accounts:

```typescript
await program.methods
  .myInstruction()
  .accounts({
    accountA: pubkeyA,
    accountB: pubkeyB,
    signer: wallet.publicKey,
  })
  .rpc();
```

## Why This Matters

1. **Parallel execution** — Solana knows which accounts each tx touches, can run non-overlapping txs in parallel

2. **Explicit dependencies** — No hidden state reads, everything is declared

3. **Rent model** — Accounts pay for their storage space

4. **Composability** — Any program can read any account (but only owner can write)

## Mental Model

Think of Solana as a database where:
- Programs = stored procedures
- Accounts = rows in tables
- Instructions = function calls that must declare which rows they touch

## Common Patterns

### Config Account
```rust
#[account]
pub struct Config {
    pub admin: Pubkey,
    pub fee_bps: u16,
    pub paused: bool,
}
```

### User State Account
```rust
#[account]
pub struct UserState {
    pub owner: Pubkey,
    pub balance: u64,
    pub last_action: i64,
}
```

### PDA for Deterministic Addresses
```rust
#[account(
    seeds = [b"user", owner.key().as_ref()],
    bump
)]
pub user_state: Account<'info, UserState>,
```

### knowledge/foundations/02-pdas.md

# Program Derived Addresses (PDAs)

> *Addresses without private keys. Your program's vaults.*

## What Is a PDA?

A PDA is an address that:
1. Is derived deterministically from **seeds** + **program ID**
2. Has **no private key** (can't sign normally)
3. Only the **deriving program** can sign for it

## Why PDAs Exist

Programs need to own assets. But programs can't hold private keys.

Solution: PDAs. Addresses that only the program can authorize.

```
Regular Address: Has private key → Owner signs
PDA:             No private key  → Program signs via CPI
```

## Deriving PDAs

```rust
// In Rust
let (pda, bump) = Pubkey::find_program_address(
    &[b"vault", user.key().as_ref()],
    &program_id,
);

// In TypeScript
const [pda, bump] = PublicKey.findProgramAddressSync(
    [Buffer.from("vault"), user.toBuffer()],
    programId
);
```

## The Bump

Not all seed combinations produce valid PDAs. The `bump` is a number (0-255) that makes the address fall "off the curve" (no corresponding private key).

`find_program_address` tries bump=255, then 254, etc. until it finds a valid PDA.

**Always store the bump** to avoid recomputation:

```rust
#[account]
pub struct Vault {
    pub bump: u8,  // Store it!
}
```

## Using PDAs in Anchor

### Creating a PDA Account

```rust
#[derive(Accounts)]
pub struct Initialize<'info> {
    #[account(
        init,
        payer = user,
        space = 8 + 32 + 8 + 1,
        seeds = [b"vault", user.key().as_ref()],
        bump
    )]
    pub vault: Account<'info, Vault>,
    
    #[account(mut)]
    pub user: Signer<'info>,
    pub system_program: Program<'info, System>,
}
```

### Reading a PDA Account

```rust
#[derive(Accounts)]
pub struct DoSomething<'info> {
    #[account(
        seeds = [b"vault", user.key().as_ref()],
        bump = vault.bump  // Use stored bump
    )]
    pub vault: Account<'info, Vault>,
    pub user: Signer<'info>,
}
```

### PDA Signs a CPI

```rust
pub fn withdraw(ctx: Context<Withdraw>, amount: u64) -> Result<()> {
    let vault = &ctx.accounts.vault;
    
    // Build signer seeds
    let seeds = &[
        b"vault",
        ctx.accounts.user.key.as_ref(),
        &[vault.bump],
    ];
    let signer = &[&seeds[..]];
    
    // PDA signs the transfer
    token::transfer(
        CpiContext::new_with_signer(
            ctx.accounts.token_program.to_account_info(),
            Transfer {
                from: ctx.accounts.vault_token.to_account_info(),
                to: ctx.accounts.user_token.to_account_info(),
                authority: ctx.accounts.vault.to_account_info(),
            },
            signer,  // PDA signs!
        ),
        amount,
    )?;
    
    Ok(())
}
```

## Common Seed Patterns

```rust
// User-specific PDA
seeds = [b"user", user.key().as_ref()]

// Global singleton
seeds = [b"config"]

// User + token specific
seeds = [b"stake", user.key().as_ref(), mint.key().as_ref()]

// Counter-based (for multiple per user)
seeds = [b"order", user.key().as_ref(), &order_id.to_le_bytes()]
```

## Gotchas

### 1. Seeds Must Match Exactly
```rust
// Creation
seeds = [b"vault", user.key().as_ref()]

// Access - MUST be identical
seeds = [b"vault", user.key().as_ref()]  // 
seeds = [b"Vault", user.key().as_ref()]  //  Different!
```

### 2. Store the Bump
```rust
//  Recalculating is expensive and can fail
let (_, bump) = Pubkey::find_program_address(...);

//  Store at creation, use stored value
bump = vault.bump
```

### 3. Bump Is Part of Seeds for Signing
```rust
// When signing, include bump in seeds
let seeds = &[b"vault", user.as_ref(), &[bump]];
//                                      ^^^^^^^ Don't forget!
```

### 4. PDA ≠ Keypair
```rust
//  Can't do this
let pda = Keypair::new();  // PDAs aren't keypairs

//  Derive from seeds
let (pda, bump) = Pubkey::find_program_address(&seeds, &program_id);
```

### references/account-space.md

# Account Space Calculation

## Always Include Discriminator

Anchor uses an 8-byte discriminator at the start of every account. This is the SHA256 hash of the account name.

```
Total Space = 8 (discriminator) + your data
```

## Type Sizes

| Type | Size (bytes) |
|------|--------------|
| bool | 1 |
| u8 / i8 | 1 |
| u16 / i16 | 2 |
| u32 / i32 | 4 |
| u64 / i64 | 8 |
| u128 / i128 | 16 |
| Pubkey | 32 |
| Option<T> | 1 + size(T) |
| Vec<T> | 4 + (n * size(T)) |
| String | 4 + length |
| [T; n] | n * size(T) |

## Examples

```rust
// Simple struct: 8 + 8 + 32 = 48 bytes
#[account]
pub struct Counter {
    pub count: u64,      // 8 bytes
    pub authority: Pubkey, // 32 bytes
}

// With optional: 8 + 8 + 32 + (1 + 32) = 81 bytes
#[account]
pub struct WithOption {
    pub count: u64,
    pub authority: Pubkey,
    pub delegate: Option<Pubkey>,
}

// With vec (max 10 items): 8 + 4 + (10 * 32) = 332 bytes
#[account]
pub struct WithVec {
    pub owners: Vec<Pubkey>,  // Must allocate max size upfront
}
```

## Using INIT_SPACE Macro

```rust
use anchor_lang::prelude::*;

#[account]
#[derive(InitSpace)]  // Automatically calculates space
pub struct MyAccount {
    pub count: u64,
    pub authority: Pubkey,
    #[max_len(50)]  // Required for String/Vec
    pub name: String,
}

// Then use:
#[account(init, payer = payer, space = 8 + MyAccount::INIT_SPACE)]
pub my_account: Account<'info, MyAccount>,
```

### references/common-errors.md

# Common Solana/Anchor Errors

## Account Errors

### "Account not found"
- Account doesn't exist or wasn't created
- Check the pubkey is correct
- Ensure `init` constraint was used for new accounts

### "Account already in use"
- Trying to init an account that already exists
- Use `init_if_needed` or check existence first

### "Insufficient funds for rent"
- Payer doesn't have enough SOL
- Airdrop more SOL: `solana airdrop 2`

### "Account data too small"
- Space calculation is wrong
- Add 8 bytes for discriminator
- Recalculate struct size

## Constraint Errors

### "A has_one constraint was violated"
- The stored pubkey doesn't match the provided account
- Check the account being passed matches what's stored

### "A seeds constraint was violated"
- PDA seeds don't match
- Verify seed values and order
- Check bump is correct

### "Signer check failed"
- Account should be signing but isn't
- Add account to `signers([...])` in client
- Verify wallet is connected

## Transaction Errors

### "Transaction simulation failed"
- Run with `--skip-preflight` to see actual error
- Check logs: `solana logs`

### "Blockhash not found"
- Transaction took too long
- Retry with fresh blockhash

### "Program failed to complete"
- Check program logs for panic message
- Look for integer overflow, unwrap on None, etc.

## Build Errors

### "Unresolved import"
```toml
# Add to Cargo.toml [dependencies]
anchor-lang = "0.30.0"
anchor-spl = "0.30.0"  # For SPL tokens
```

### "Type mismatch"
- BN in JS vs u64/i64 in Rust
- Use `new anchor.BN(value)` in TypeScript

## Debugging

```bash
# View program logs
solana logs

# Check account data
solana account <PUBKEY>

# Decode account with Anchor
anchor account <ACCOUNT_TYPE> <PUBKEY>

# Check transaction
solana confirm -v <TX_SIGNATURE>
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sp0oby",
  "slug": "cabin-sol",
  "displayName": "Cabin Sol",
  "latest": {
    "version": "1.2.1",
    "publishedAt": 1769567022395,
    "commit": "https://github.com/clawdbot/skills/commit/6391d84f4045cd75a242187a7f7fbfbaf4cc682a"
  },
  "history": []
}
```

### data/addresses/programs.json

```json
{
  "system": {
    "name": "System Program",
    "address": "11111111111111111111111111111111"
  },
  "token": {
    "name": "SPL Token Program",
    "address": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
  },
  "token2022": {
    "name": "Token-2022 Program",
    "address": "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"
  },
  "associatedToken": {
    "name": "Associated Token Program",
    "address": "ATokenGPvbdGVxr1b2hvZbsiqW5xWH25efTNsLJA8knL"
  },
  "metaplex": {
    "name": "Metaplex Token Metadata",
    "address": "metaqbxxUerdq28cj1RbAWkYQm3ybzjb6a8bt518x1s"
  },
  "mplBubblegum": {
    "name": "Metaplex Bubblegum (cNFTs)",
    "address": "BGUMAp9Gq7iTEuizy4pqaxsTyUCBK68MDfK752saRPUY"
  },
  "jupiter": {
    "name": "Jupiter Aggregator v6",
    "address": "JUP6LkbZbjS1jKKwapdHNy74zcZ3tLUZoi5QNyVTaV4"
  },
  "raydium": {
    "name": "Raydium AMM",
    "address": "675kPX9MHTjS2zt1qfr1NYHuzeLXfQM9H24wFSUt1Mp8"
  },
  "marinade": {
    "name": "Marinade Staking",
    "address": "MarBmsSgKXdrN1egZf5sqe1TMai9K1rChYNDJgjq7aD"
  },
  "pyth": {
    "name": "Pyth Oracle",
    "address": "FsJ3A3u2vn5cTVofAjvy6y5kwABJAqYWpe4975bi2epH"
  },
  "clockwork": {
    "name": "Clockwork Automation",
    "address": "CLoCKyJ6DXBJqqu2VWx9RLbgnwwR6BMHHuyasVmfMzBh"
  }
}
```

### scripts/new-project.sh

```shell
#!/bin/bash
# Create a new Solana dApp project

PROJECT_NAME=${1:-"my-solana-dapp"}

echo "Creating Solana dApp: $PROJECT_NAME"
npx create-solana-dapp@latest "$PROJECT_NAME" --template next-tailwind-counter

echo ""
echo "Project created! Next steps:"
echo "  cd $PROJECT_NAME"
echo "  npm install"
echo "  npm run anchor localnet  # Terminal 1"
echo "  npm run anchor build && npm run anchor deploy  # Terminal 2"
echo "  npm run dev  # Terminal 3"
```

