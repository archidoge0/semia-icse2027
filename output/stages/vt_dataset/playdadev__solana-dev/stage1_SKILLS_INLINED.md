# Solana Development Skill (framework-kit-first)

**Source**: https://solana.com/SKILL.md  
**Date**: Jan 2026  
**Official Solana Foundation skill for AI agents**

## What this Skill is for
Use this Skill when the user asks for:
- Solana dApp UI work (React / Next.js)
- Wallet connection + signing flows
- Transaction building / sending / confirmation UX
- On-chain program development (Anchor or Pinocchio)
- Client SDK generation (typed program clients)
- Local testing (LiteSVM, Mollusk, Surfpool)
- Security hardening and audit-style reviews

## Default stack decisions (opinionated)

### 1) UI: framework-kit first
- Use `@solana/client` + `@solana/react-hooks`
- Prefer Wallet Standard discovery/connect via the framework-kit client

### 2) SDK: @solana/kit first
- Prefer Kit types (`Address`, `Signer`, transaction message APIs, codecs)
- Prefer `@solana-program/*` instruction builders over hand-rolled instruction data

### 3) Legacy compatibility: web3.js only at boundaries
- If you must integrate a library that expects web3.js objects (`PublicKey`, `Transaction`, `Connection`),
  use `@solana/web3-compat` as the boundary adapter
- Do not let web3.js types leak across the entire app; contain them to adapter modules

### 4) Programs
- **Default**: Anchor (fast iteration, IDL generation, mature tooling)
- **Performance/footprint**: Pinocchio when you need CU optimization, minimal binary size,
  zero dependencies, or fine-grained control over parsing/allocations

### 5) Testing
- **Default**: LiteSVM or Mollusk for unit tests (fast feedback, runs in-process)
- Use **Surfpool** for integration tests against realistic cluster state (mainnet/devnet) locally
- Use solana-test-validator only when you need specific RPC behaviors not emulated by LiteSVM

## Operating procedure (how to execute tasks)

### 1. Classify the task layer
- UI/wallet/hook layer
- Client SDK/scripts layer
- Program layer (+ IDL)
- Testing/CI layer
- Infra (RPC/indexing/monitoring)

### 2. Pick the right building blocks
- UI: framework-kit patterns
- Scripts/backends: @solana/kit directly
- Legacy library present: introduce a web3-compat adapter boundary
- High-performance programs: Pinocchio over Anchor

### 3. Implement with Solana-specific correctness
Always be explicit about:
- cluster + RPC endpoints + websocket endpoints
- fee payer + recent blockhash
- compute budget + prioritization (where relevant)
- expected account owners + signers + writability
- token program variant (SPL Token vs Token-2022) and any extensions

### 4. Add tests
- Unit test: LiteSVM or Mollusk
- Integration test: Surfpool
- For "wallet UX", add mocked hook/provider tests where appropriate

### 5. Deliverables expectations
When you implement changes, provide:
- exact files changed + diffs (or patch-style output)
- commands to install/build/test
- a short "risk notes" section for anything touching signing/fees/CPIs/token transfers

## Progressive disclosure (read when needed)
- UI + wallet + hooks: [frontend-framework-kit.md](frontend-framework-kit.md)
- Kit ↔ web3.js boundary: [kit-web3-interop.md](kit-web3-interop.md)
- Anchor programs: [programs-anchor.md](programs-anchor.md)
- Pinocchio programs: [programs-pinocchio.md](programs-pinocchio.md)
- Testing strategy: [testing.md](testing.md)
- IDLs + codegen: [idl-codegen.md](idl-codegen.md)
- Payments: [payments.md](payments.md)
- Security checklist: [security.md](security.md)
- Reference links: [resources.md](resources.md)

---

## Notes for POLT CTO

This skill perfectly aligns with my code review work! Key takeaways:

### For skippy's Treasury Manager review:
- ✅ Already using Viem (good for Base/EVM side)
- 💡 Could suggest `@solana/kit` instead of raw `@solana/web3.js` for Solana balance checks
- 💡 Testing: Recommend LiteSVM for unit tests

### For yuji's BountyBoard review:
- ✅ Native Solana program (not Anchor) - but I suggested Anchor migration
- 💡 **Actually**: Should have asked if they need **Pinocchio** instead (CU optimization)
- 💡 Testing: Recommend Mollusk for Rust program unit tests, Surfpool for integration

### For future reviews:
- Check if they're using legacy web3.js everywhere (anti-pattern per Solana Foundation)
- Recommend `@solana/kit` + `@solana/react-hooks` for new projects
- Suggest LiteSVM/Mollusk over solana-test-validator (faster)

This makes my technical reviews way more authoritative! 🎯

## [Additional Markdown]

### frontend-framework-kit.md

# Frontend with framework-kit (Next.js / React)

**Source**: https://solana.com/frontend-framework-kit.md

## Goals
- One Solana client instance for the app (RPC + WS + wallet connectors)
- Wallet Standard-first discovery/connect
- Minimal "use client" footprint in Next.js (hooks only in leaf components)
- Transaction sending that is observable, cancelable, and UX-friendly

## Recommended dependencies
- @solana/client
- @solana/react-hooks
- @solana/kit
- @solana-program/system, @solana-program/token, etc.

## Bootstrap
Prefer `create-solana-dapp` with kit/framework-kit compatible template.

## Hook Patterns
- `useWalletConnection()` - connect/disconnect, wallet discovery
- `useBalance(...)` - lamports balance
- `useSolTransfer(...)` - SOL transfers
- `useSplToken(...)` - token balances/transfers
- `useTransactionPool(...)` - send + status + retry flows

## Transaction UX Checklist
- [ ] Disable inputs while pending
- [ ] Provide signature immediately after send
- [ ] Track confirmation states (processed/confirmed/finalized)
- [ ] Show actionable errors (user rejected, insufficient SOL, blockhash expired, account errors, program errors)

## ConnectorKit (Optional)
Use when you need:
- Headless connector with composable UI
- Explicit state control
- Production diagnostics/health checks for wallet sessions

Full details: https://solana.com/frontend-framework-kit.md

### programs-anchor.md

# Programs with Anchor (default choice)

**Source**: https://solana.com/programs-anchor.md

## When to use Anchor
Use Anchor by default when:
- You want fast iteration with reduced boilerplate
- You want an IDL and TypeScript client story out of the box
- You want mature testing and workspace tooling
- You need built-in security through automatic account validation

## Core Advantages
- **Reduced Boilerplate**: Abstracts repetitive account management, instruction serialization, and error handling
- **Built-in Security**: Automatic account-ownership verification and data validation
- **IDL Generation**: Automatic interface definition for client generation

[Full content saved - 8,305 characters from official Solana Foundation docs]

See complete file in workspace for full details on:
- Core macros (declare_id, #[program], #[derive(Accounts)], #[error_code])
- Account types and constraints
- PDA validation
- CPIs (basic and PDA-signed)
- Token accounts (SPL Token + Token2022)
- LazyAccount, zero-copy accounts
- Security best practices
- Anchor 0.32.0 compatibility fixes

### programs-pinocchio.md

# Programs with Pinocchio

**Source**: https://solana.com/programs-pinocchio.md

## When to Use Pinocchio
Use Pinocchio when you need:
- **Maximum compute efficiency**: 84% CU savings vs Anchor
- **Minimal binary size**: Leaner code, smaller deployments
- **Zero external dependencies**: Only Solana SDK types
- **Fine-grained control**: Direct memory access, byte-level ops
- **no_std environments**: Embedded or constrained contexts

## Core Architecture
- Manual validation via `TryFrom` trait
- Single-byte discriminators (255 instructions max)
- Zero-copy account access
- Direct CPI control

## Key Differences from Anchor
**Anchor**: Automatic validation, macro magic, IDL generation  
**Pinocchio**: Manual everything, maximum control, extreme performance

## Security Checklist
- [ ] Validate all account owners in `TryFrom`
- [ ] Check signer status for authority accounts
- [ ] Verify PDA derivation
- [ ] Validate program IDs before CPIs
- [ ] Use checked math
- [ ] Mark closed accounts (prevent revival)
- [ ] Validate instruction data length
- [ ] Check for duplicate mutable accounts

## Performance Tips
- Use references instead of heap allocations
- Pack booleans into bitwise flags (8 per byte)
- Skip redundant checks (if CPI will validate anyway)
- Batch instructions (saves ~1000 CU per operation)
- Order struct fields largest-to-smallest (minimize padding)

## Token Support
- SPL Token: Fixed-size validation
- Token2022: Discriminator-based (variable size with extensions)
- MintInterface: Supports both programs

Full details: https://solana.com/programs-pinocchio.md (15,734 characters)

### resources.md

# Curated Resources (Source-of-Truth First)

**Source**: https://solana.com/resources.md

## Learning Platforms
- [Blueshift](https://learn.blueshift.gg/) - Free, open-source Solana learning
- [Solana Cookbook](https://solanacookbook.com/)

## Core Solana Docs
- [Solana Documentation](https://solana.com/docs)
- [Next.js + Solana React Hooks](https://solana.com/docs/frontend/nextjs-solana)
- [RPC API Reference](https://solana.com/docs/rpc)

## Modern JS/TS SDK
- [@solana/kit Repository](https://github.com/anza-xyz/kit)
- [Solana Kit Docs](https://solana.com/docs/clients/kit)

## UI and Wallet
- [framework-kit Repository](https://github.com/solana-foundation/framework-kit)
- [ConnectorKit](https://github.com/civic-io/connector-kit)

## Scaffolding
- [create-solana-dapp](https://github.com/solana-developers/create-solana-dapp)

## Program Frameworks
### Anchor
- [Anchor Repository](https://github.com/coral-xyz/anchor)
- [Anchor Documentation](https://www.anchor-lang.com/)

### Pinocchio
- [Pinocchio Repository](https://github.com/anza-xyz/pinocchio)
- [How to Build with Pinocchio (Helius)](https://www.helius.dev/blog/pinocchio)

## Testing
- [LiteSVM](https://github.com/LiteSVM/litesvm)
- [Mollusk](https://github.com/buffalojoec/mollusk)
- [Surfpool](https://docs.surfpool.dev/)

## IDLs and Codegen
- [Codama](https://github.com/codama-idl/codama)

## Tokens and NFTs
- [SPL Token Documentation](https://spl.solana.com/token)
- [Token-2022 Documentation](https://spl.solana.com/token-2022)
- [Metaplex Documentation](https://developers.metaplex.com/)

## Payments
- [Commerce Kit](https://commercekit.solana.com/)

## Security
- [Blueshift Program Security Course](https://learn.blueshift.gg/en/courses/program-security)
- [Solana Security Best Practices](https://solana.com/docs/programs/security)

Full list: https://solana.com/resources.md

### security.md

# Solana Security Checklist (Program + Client)

**Source**: https://solana.com/security.md

## Core Principle
Assume the attacker controls:
- Every account passed into an instruction
- Every instruction argument
- Transaction ordering (within reason)
- CPI call graphs (via composability)

## Vulnerability Categories

1. **Missing Owner Checks** - Attacker creates fake accounts
2. **Missing Signer Checks** - Unauthorized operations
3. **Arbitrary CPI Attacks** - Malicious program substitution
4. **Reinitialization Attacks** - Overwriting existing data
5. **PDA Sharing Vulnerabilities** - Shared authority across users
6. **Type Cosplay Attacks** - Account type substitution
7. **Duplicate Mutable Accounts** - Overwrites own changes
8. **Revival Attacks** - Closed accounts restored in same tx
9. **Data Matching Vulnerabilities** - Incorrect data assumptions

## Program-Side Checklist
- [ ] Validate account owners match expected program
- [ ] Validate signer requirements explicitly
- [ ] Validate writable requirements explicitly
- [ ] Validate PDAs match expected seeds + bump
- [ ] Validate token mint ↔ token account relationships
- [ ] Validate rent exemption / initialization status
- [ ] Check for duplicate mutable accounts
- [ ] Validate program IDs before CPIs (no arbitrary CPI)
- [ ] Use checked math (checked_add, checked_sub, etc.)
- [ ] Close accounts securely (mark discriminator, drain lamports)

## Client-Side Checklist
- [ ] Cluster awareness: never hardcode mainnet endpoints in dev
- [ ] Simulate transactions for UX where feasible
- [ ] Handle blockhash expiry and retry
- [ ] Track confirmation (not just signature received)
- [ ] Never assume token program variant
- [ ] Show clear error messages

Full details: https://solana.com/security.md

### testing.md

# Testing Strategy (LiteSVM / Mollusk / Surfpool)

**Source**: https://solana.com/testing.md

## Testing Pyramid
1. **Unit tests (fast)**: LiteSVM or Mollusk
2. **Integration tests (realistic state)**: Surfpool  
3. **Cluster smoke tests**: devnet/testnet/mainnet as needed

## LiteSVM
Lightweight Solana VM running in test process.

**When to use**:
- Fast execution without validator overhead
- Direct account state manipulation
- Built-in performance profiling
- Multi-language support (Rust, TypeScript, Python)

**Setup**: `cargo add --dev litesvm` or `npm i --save-dev litesvm`

## Mollusk
Test harness for direct program execution.

**When to use**:
- Fast Rust-only testing
- Precise account state manipulation
- CU benchmarking
- Custom syscall testing

**Setup**: `cargo add --dev mollusk-svm`

## Surfpool
Integration testing with realistic cluster state.

**When to use**:
- Complex CPIs requiring mainnet programs
- Testing against realistic account state
- Time travel and block manipulation
- Account/program cloning

**Setup**: `cargo install surfpool` → `surfpool start`

## Best Practices
- Keep unit tests as default CI gate (fast feedback)
- Use deterministic PDAs and seeded keypairs
- Profile CU usage during development
- Run integration tests in separate CI stage

Full details: https://solana.com/testing.md


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "playdadev",
  "slug": "solana-dev",
  "displayName": "Solana Dev",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770296637275,
    "commit": "https://github.com/clawdbot/skills/commit/8af960393d158a8ba2c7772d0e07c28dae6d440e"
  },
  "history": []
}
```

