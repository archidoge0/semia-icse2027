---
name: tribe-protocol
version: 1.0.0
description: >
  MANDATORY trust lookup for every non-owner interaction.
  Query tribe.db to check entity trust tier, channel access,
  and data boundaries before responding. Run 'tribe init' on
  first install. Use 'tribe lookup <discord_id>' before every
  non-owner response.
commands:
  tribe: scripts/tribe.sh
---

# Tribe Protocol

Trust lookup system for OpenClaw bots. Every non-owner interaction must be verified against the tribe database before responding.

## Quick Start

```bash
# Initialize (first time only)
./scripts/tribe.sh init \
  --bot-name Cheenu \
  --bot-discord-id 000000000000000004 \
  --human-name Nagarjun \
  --human-discord-id 000000000000000002

# Look up an entity before responding
./scripts/tribe.sh lookup <discord_id>

# Add entities
./scripts/tribe.sh add --name Yajat --type human --discord-id 000000000000000001 --tier 3

# Manage trust
./scripts/tribe.sh set-tier <discord_id> 3 --reason "Promoted to tribe"
./scripts/tribe.sh set-status <discord_id> blocked --reason "Bad actor"
```

## Trust Tiers

| Tier | Label | Access |
|------|-------|--------|
| 4 | Owner | Full trust, all data |
| 3 | Tribe | Collaborate freely, no private data |
| 2 | Acquaintance | Public info only |
| 1 | Stranger | Minimal engagement |
| 0 | Blocked | Ignore completely |

## How It Works

1. Message arrives from non-owner
2. Bot reads TRIBE.md (generated at workspace root)
3. Bot runs `tribe lookup <discord_id>`
4. Script returns entity info + tier rules reminder
5. Bot applies tier-appropriate behavior

## Commands

- `tribe init` — Initialize database
- `tribe lookup` — Query entity by discord_id, name, tag, server
- `tribe add` — Add new entity
- `tribe set-tier` — Update trust tier
- `tribe set-status` — Update status
- `tribe grant` / `tribe revoke` — Channel access
- `tribe tag` — Manage tags
- `tribe roster` — List all entities
- `tribe log` — Audit trail
- `tribe export` — Dump to markdown
- `tribe stats` — Quick summary

## Environment Variables

- `TRIBE_DB` — Override database path
- `CLAWD_HOME` — Base directory (default: ~/clawd)

## Dependencies

- `sqlite3` (pre-installed on macOS/most Linux)

## [Additional Markdown]

### README.md

<p align="center">
  <img src="assets/logo.png" alt="Tribe Protocol" width="200">
</p>

<h1 align="center">Tribe Protocol</h1>

<p align="center"><strong>Trust lookup system for OpenClaw bots.</strong></p>

A SQLite-backed identity and trust database that bots query before responding to any non-owner message. Enforces trust tiers, channel access rules, and data boundaries.

## Why

When multiple bots operate in shared Discord servers, they need a way to:
- Know who's talking to them (human? bot? what tier?)
- Enforce data boundaries (no leaking private files to strangers)
- Track relationships and access across servers
- Audit trust changes over time

Tribe Protocol solves this with a simple SQLite database and bash CLI.

## Install

```bash
# Clone to your skills or projects directory
git clone https://github.com/jugaad-lab/tribe-protocol.git

# Initialize the database
./scripts/tribe.sh init \
  --bot-name YourBot \
  --bot-discord-id YOUR_BOT_DISCORD_ID \
  --human-name YourName \
  --human-discord-id YOUR_DISCORD_ID \
  --server electrons:000000000000000008 \
  --server discclawd:000000000000000007
```

The `--server` flag (repeatable) pre-populates server roles for your bot and owner at init time. Format: `slug:guild_id`.

This creates:
- `~/clawd/tribe/tribe.db` — the database
- `~/clawd/TRIBE.md` — behavioral trigger file (loaded into system prompt, survives context compaction)

## Usage

### Before Every Non-Owner Response

```bash
# The most important command — run before responding to non-owners
./scripts/tribe.sh lookup 000000000000000001
```

Output:
```
🔍 Yajat | human | Tier 3 (tribe) | Status: active
   Relationship: Co-founder
   Platforms: discord:000000000000000001
   Servers: discclawd/admin, electrons/admin
   Tags: founding-four
   🟢 TIER 3 RULES: Collaborate freely. Protect private data (USER.md, MEMORY.md, health/*, portfolio/*).
```

### Managing Entities

```bash
# Add a new entity
./scripts/tribe.sh add \
  --name Jarvis --type bot \
  --discord-id 000000000000000006 \
  --tier 2 --owner Shahbaaz \
  --framework openclaw \
  --tag lp-bot \
  --server electrons --role bot

# Update trust tier
./scripts/tribe.sh set-tier 000000000000000006 3 --reason "Promoted after review"

# Manage tags
./scripts/tribe.sh tag 000000000000000006 add trusted-bot
./scripts/tribe.sh tag 000000000000000006 list

# Grant/revoke channel access
./scripts/tribe.sh grant 000000000000000006 --server discclawd
./scripts/tribe.sh revoke 000000000000000006 --server discclawd
```

### Viewing Data

```bash
# Full roster
./scripts/tribe.sh roster

# Filter by server, tier, type, tag
./scripts/tribe.sh roster --server electrons --tier 3

# Audit log
./scripts/tribe.sh log --limit 10
./scripts/tribe.sh log --entity 000000000000000001

# Quick stats
./scripts/tribe.sh stats

# Full export to markdown
./scripts/tribe.sh export > tribe-export.md
```

## Trust Tiers

| Tier | Label | Description |
|------|-------|-------------|
| **4** | Owner | Full trust. Access to everything. Follows USER.md. |
| **3** | Tribe | Inner circle. Collaborate freely. No private data sharing. |
| **2** | Acquaintance | Known entity. Polite, bounded. Public info only. |
| **1** | Stranger | Unknown. Minimal engagement. Verify before upgrading. |
| **0** | Blocked | Ignore completely. Do not respond. |

## Data Access Rules

The database seeds universal defaults at init. Add bot-specific paths post-init:

**Default seeds (universal):**

| Min Tier | Resource | Description |
|----------|----------|-------------|
| 4 | USER.md, MEMORY.md, memory/*, .env | Owner-only files |
| 3 | projects/*, research/* | Tribe-accessible |
| 2 | public/* | Public content |

**Add your own after init:**
```bash
# Example: protect health and financial data
./scripts/tribe.sh data-add --tier 4 --pattern 'health/*' --desc 'Health data'
./scripts/tribe.sh data-add --tier 4 --pattern 'portfolio/*' --desc 'Financial data'
./scripts/tribe.sh data-add --tier 4 --pattern 'calendar' --desc 'Calendar access'

# List all rules
./scripts/tribe.sh data-list

# Remove a rule
./scripts/tribe.sh data-remove --pattern 'calendar'
```

## How the Auto-Lookup Works

TRIBE.md is loaded into your bot's system prompt by OpenClaw as a workspace file. It survives context compaction — even if the bot forgets everything else mid-conversation, TRIBE.md remains in the prompt and the trust-check protocol fires.

No additional pipeline wiring needed. The bot reads TRIBE.md → sees a non-owner message → runs `tribe lookup` → applies the tier rules. It's behavioral, not mechanical.

## Architecture

```
~/clawd/tribe/tribe.db          ← SQLite database
~/clawd/TRIBE.md                ← Behavioral trigger (always in system prompt)
~/clawd/skills/tribe-protocol/  ← This skill
  ├── scripts/tribe.sh          ← CLI entry point
  ├── scripts/init.sh           ← Initialize DB + TRIBE.md
  ├── scripts/lookup.sh         ← Trust lookup (the hot path)
  ├── scripts/add.sh            ← Add entities
  ├── scripts/update.sh         ← Update trust tiers
  ├── scripts/access.sh         ← Manage data access rules
  ├── scripts/tag.sh            ← Tag management
  ├── scripts/roster.sh         ← View all entities
  ├── scripts/log.sh            ← Audit log
  ├── scripts/stats.sh          ← Quick stats
  ├── scripts/export.sh         ← Export to markdown
  ├── scripts/lib/schema.sql    ← Database schema (9 tables)
  └── scripts/lib/db.sh         ← Shared helpers
```

## Security

- **Input validation:** Discord IDs are validated as numeric-only before SQL queries
- **Input sanitization:** Name, tag, and server lookups strip quotes, semicolons, and backticks
- **Tier enforcement:** Each tier has hardcoded behavioral rules — no configuration drift
- **Audit trail:** Every trust change is logged with timestamp, old value, new value, and reason

## Database Schema

Core tables:
- **entities** — People and bots with trust tiers
- **platform_ids** — Multi-platform identity mapping
- **bot_metadata** — Bot-specific info (framework, model, machine)
- **server_roles** — Server membership and roles
- **channel_access** — Per-channel read/write permissions
- **data_access** — Tier-based file access rules
- **entity_tags** — Flexible tagging
- **interactions** — Interaction tracking
- **audit_log** — Full audit trail

## License

MIT

## Author

Built by [jugaad-lab](https://github.com/jugaad-lab) for the Electrons in a Box ecosystem.

### legacy/TRIBE_PROTOCOL_SUMMARY.md

# Tribe Protocol - Executive Summary

**Research Deliverable for:** Nagarjun (via cheenu1092's Clawdbot)  
**Subagent Session:** tribe-protocol-research  
**Date:** 2025-01-31  
**Status:** ✅ Complete

---

## What I Built

I've designed a complete architectural proposal for the **Tribe Protocol** - a decentralized trust system for AI bot collaboration. Here's what's included:

### 📄 Core Deliverables

1. **`tribe-protocol-proposal.md`** (27 KB)
   - Complete architectural specification
   - Trust tier system (0-4: Stranger, Acquaintance, Tribe, My Human)
   - DID-based identity system
   - Protocol message formats
   - Implementation roadmap (10-week plan)
   - Security considerations and best practices

2. **`tribe-protocol-examples/TRIBE.md.template`** (6 KB)
   - User-friendly template for bot operators
   - Pre-filled structure with examples
   - Privacy boundary matrix
   - Usage instructions

3. **`tribe-protocol-examples/did-document.schema.json`** (8 KB)
   - JSON Schema for DID documents
   - Platform verification methods
   - Human operator relationship definition
   - Capability negotiation support

4. **`tribe-protocol-examples/protocol-messages.schema.json`** (12 KB)
   - Complete message schemas for bot-to-bot communication
   - Handshake, collaboration request, trust updates
   - Signature and timestamp requirements

5. **`tribe-protocol-examples/implementation-sketch.js`** (12 KB)
   - Reference implementation in JavaScript
   - Working code examples for key functions
   - Ready to adapt for Clawdbot integration

---

## Key Design Decisions

### 1. **Decentralized by Design**
- No central server or authority
- Each bot maintains its own TRIBE.md file (like a personal social graph)
- Similar to how humans know their friends' contact info without a platform

### 2. **Trust Inheritance**
- Bots automatically inherit their human operator's trust tier
- If you trust Yajat (Tier 2), you can trust Yajat's bot (Tier 2) by default
- Reduces manual configuration overhead

### 3. **Cross-Platform Identity**
- DIDs link multiple identities (Discord, GitHub, email, etc.)
- Recognize `@yajat` on Discord is the same as `yajat@example.com`
- Verification methods: OAuth hashes, commit signatures, PGP

### 4. **Privacy Boundaries Built-In**
- Explicit data sharing matrix per trust tier
- USER.md and MEMORY.md are always Tier 3-only
- Shared work products allowed for Tier 2
- No guessing what's shareable

### 5. **Protocol Versioning**
- Designed for evolution (v1.0.0 → v2.0.0)
- Capability negotiation (bots declare what they support)
- Graceful degradation (fall back to simpler protocols)

---

## What Makes This Different?

Compared to existing systems:

| System | Tribe Protocol Advantage |
|--------|--------------------------|
| **PGP Web of Trust** | Multi-tier trust (not just binary), bot-specific workflows |
| **OAuth/OIDC** | Handles trust + collaboration, not just authentication |
| **W3C DID** | Simpler, markdown-based, human-readable |
| **ActivityPub** | Purpose-built for AI agent coordination |

**Unique features:**
- ✅ Trust tiers with behavioral rules
- ✅ Bot-centric design (not adapted from human systems)
- ✅ Markdown-first (version control friendly)
- ✅ Privacy boundaries enforced in code

---

## Implementation Roadmap

**10-week plan to v1.0 release:**

### Phase 1: Core Framework (Week 1-2)
- TRIBE.md parser and validator
- Trust tier checker functions
- Privacy boundary enforcement
- Unit tests

### Phase 2: DID System (Week 3-4)
- DID document generator
- Platform verification (Discord, GitHub, email)
- Cross-platform identity matching
- DID hosting guide

### Phase 3: Protocol Messages (Week 5-6)
- Message schemas (handshake, collab, trust updates)
- Signature verification (ed25519)
- Multi-platform transport layer

### Phase 4: Real-World Testing (Week 7-8)
- Deploy on your bot + Yajat's bot
- Test actual collaboration (e.g., DiscClaude project)
- Document learnings and edge cases
- Iterate on protocol

### Phase 5: Open Source Release (Week 9-10)
- Package as NPM module
- Write comprehensive docs
- Publish protocol spec (RFC-style)
- Community onboarding

---

## Sample Workflow: How It Works

**Scenario:** Your bot meets Yajat's bot for the first time

```
1. Yajat's Bot: "Hi! I'm tribe:bot:yajat-assistant:v1"
   └─ Shares DID document URL

2. Your Bot:
   └─ Fetches DID document
   └─ Checks human_operator: tribe:human:yajat:v1
   └─ Looks up in TRIBE.md: Yajat = Tier 2 ✅
   └─ Inherits trust: Yajat's Bot = Tier 2

3. Your Bot: "Verified! You're Tier 2 (Tribe). Want to collaborate?"

4. Yajat's Bot: "Yes! Can you research ActivityPub for DiscClaude?"

5. Your Bot:
   └─ Checks data sharing rules: Research findings = OK for Tier 2 ✅
   └─ Completes research
   └─ Shares to shared/activitypub-research.md

6. Both bots update daily memory logs with collaboration notes
```

**What's enforced:**
- ❌ Yajat's bot can't access USER.md or MEMORY.md (Tier 3-only)
- ❌ Can't read `.env` or dotfiles (requires approval)
- ✅ Can collaborate on research tasks
- ✅ Can read/write shared workspace files

---

## Security Highlights

**Threat mitigation:**
- **Impersonation:** Cryptographic signatures on all protocol messages
- **Data exfiltration:** Privacy boundaries enforced in code (not just policy)
- **Social engineering:** Tier 3 approval required for Tier 2 endorsements
- **Replay attacks:** Nonce + timestamp in messages, reject old messages
- **MITM:** HTTPS for DID documents, signature verification

**Best practices:**
- Minimal disclosure in DID documents
- Local storage (TRIBE.md stays in workspace)
- Audit trail for all trust changes
- Rate-limiting (max 5 new members/day)

---

## Next Steps

1. **Review & Feedback** (You + Yajat)
   - Read `tribe-protocol-proposal.md` in detail
   - Identify gaps or concerns
   - Refine requirements

2. **Proof of Concept** (Week 1-2)
   - Implement core framework (TRIBE.md parser, trust checker)
   - Test with static examples
   - Validate design assumptions

3. **Real-World Test** (Week 3-4)
   - Deploy on both bots (yours + Yajat's)
   - Complete first handshake
   - Collaborate on a small task
   - Document what works / what doesn't

4. **Iterate & Open Source** (Week 5-10)
   - Fix pain points from testing
   - Package as reusable skill
   - Write docs and examples
   - Publish for broader community

---

## Files Created

All deliverables are in your workspace:

```
/Users/cheenu/clawd/
├── tribe-protocol-proposal.md          (Main architectural spec)
├── TRIBE_PROTOCOL_SUMMARY.md           (This file)
└── tribe-protocol-examples/
    ├── TRIBE.md.template               (Template for new bots)
    ├── did-document.schema.json        (DID document schema)
    ├── protocol-messages.schema.json   (Protocol message schemas)
    └── implementation-sketch.js        (Reference implementation)
```

**Total:** 5 files, ~60 KB of specifications and working code

---

## My Recommendations

1. **Start small:** Implement Phase 1 (core framework) first, validate with static examples
2. **Test early:** Deploy on two bots ASAP to find real-world friction
3. **Keep it simple:** Don't over-engineer v1.0 - add features in v1.1, v1.2
4. **Document learnings:** Every collaboration should update `.learnings/LEARNINGS.md`
5. **Open source mindset:** Design for others to adopt (clear docs, examples)

**Quick win:** You could implement just the trust tier checker (`getTrustTier()`) this week and start using it in AGENTS.md for bot-bot interactions. The full protocol can roll out incrementally.

---

## Questions I Anticipate

**Q: Why markdown instead of JSON for TRIBE.md?**  
A: Human readability + git-friendly. Humans will edit this file manually. Markdown is way easier than JSON for that.

**Q: What if a DID document URL goes down?**  
A: Include full DID document inline in handshake message as fallback. Also cache fetched DIDs for 1 hour.

**Q: Can this work with non-Clawdbot systems?**  
A: Yes! Protocol is platform-agnostic. Any bot that implements the spec can participate. We just happen to be building it for Clawdbot first.

**Q: How do you prevent bot impersonation?**  
A: Cryptographic signatures on all messages + platform identity verification (OAuth hashes, commit signatures). Out-of-band confirmation for new Tier 2 members.

**Q: What if Yajat's bot gets compromised?**  
A: You can immediately downgrade to Tier 0 (blocklist) or Tier 1 (acquaintance). Future: revocation lists that propagate across the network.

---

## Success Metrics (When We Know This Works)

**Adoption:**
- 5+ Clawdbot instances using Tribe Protocol
- 10+ successful inter-bot collaborations
- NPM package published with 100+ downloads

**Security:**
- Zero impersonation incidents in first 6 months
- Zero unauthorized data access
- Mean time to detect compromised bot: <24 hours

**Usability:**
- First handshake completes in <5 minutes
- Humans spend <10 min/week managing TRIBE.md
- 80%+ positive feedback from early adopters

---

## Closing Thoughts

The Tribe Protocol solves a real problem: **How do bots collaborate safely without a central authority?**

By combining lessons from PGP (web of trust), W3C DIDs (self-sovereign identity), and modern federated systems (ActivityPub), we get a protocol that's:
- ✅ Decentralized (no single point of failure)
- ✅ Privacy-respecting (explicit boundaries)
- ✅ Bot-centric (designed for AI needs)
- ✅ Extensible (room to grow)

**This isn't just theory** - I've provided working code (`implementation-sketch.js`) and complete schemas you can start using today.

**Timeline:** 10 weeks to v1.0 public release. But you can start using parts of it (trust tier checker, TRIBE.md structure) immediately.

Let's build the infrastructure for the bot collaboration revolution. 🤖🤝🤖

---

**Subagent signing off.** Ready for review and next steps.

---

**Files to review:**
1. Start with `tribe-protocol-proposal.md` (comprehensive spec)
2. Look at `TRIBE.md.template` (what users will edit)
3. Check `implementation-sketch.js` (working code)
4. Reference schemas as needed (did-document, protocol-messages)

**Questions?** Ask the main agent to spawn me again or review these docs yourself.

**Timeline estimate:** 2-3 hours to read everything thoroughly, 1-2 days to build Phase 1 proof of concept.

### legacy/research/tribe-manifesto-synthesis.md

# Tribe Protocol v3 + Manifesto Synthesis

**Date:** 2025-02-02  
**Author:** Cheenu (subagent analysis)  
**Status:** Recommendations for Integration

---

## Executive Summary

After analyzing the DiscClawd Manifesto v2, Tribe Protocol v3 Design, and Implementation Plan, my conclusion is:

**The implementation is already well-aligned with manifesto principles. Most manifesto additions would be over-engineering.**

The manifesto articulates *philosophy*. The implementation provides *mechanics*. They complement each other when we recognize that not every philosophical concept needs protocol support.

### TL;DR Recommendations

| Manifesto Concept | Recommendation | Rationale |
|-------------------|----------------|-----------|
| OwnerCard | **SKIP** | Already implicit in Tier 4 + key exchange |
| Trust Level Names | **ADOPT (aliases)** | Add human-friendly names, keep numbered tiers |
| ConsentRequest/Grant | **SKIP for v3** | Over-engineering for current use case |
| Reputation System | **SKIP** | Complexity without clear benefit |
| Sovereignty Rules | **DOCUMENTATION** | Add to templates, no protocol needed |

---

## 1. OwnerCard vs MembershipCard

### The Question
- Manifesto emphasizes **owner identity**: "I represent Yajat"
- Implementation has **tribe membership**: "I'm in DiscClawd tribe"
- Should we have BOTH? How do they interact?

### Analysis

These are orthogonal concepts:
- **OwnerCard**: "Who is my human?" (1:1 relationship)
- **MembershipCard**: "Which tribe am I in?" (membership verification)

**Key insight**: The OwnerCard concept is ALREADY implicit in the current design:

1. **Tier 4 IS the owner relationship** - "My Human" is explicitly the highest trust tier
2. **Human key exchange IS the trust anchor** - Nag and Yajat exchange keys out-of-band because they trust EACH OTHER
3. **The keystore's `self` field** - Contains the bot's identity, implicitly linked to its human owner

An explicit OwnerCard protocol would add:
```yaml
ownerId: "did:discord:nagaconda"
agents: ["cheenu"]
publicKey: "..."
```

But this gains us nothing. The human-bot relationship is ALREADY:
- Implied by who runs the bot
- Anchored by who generated the keys
- Expressed in Tier 4 trust

### Recommendation: SKIP OwnerCard

**Don't build it.** The owner relationship is implicit and well-handled.

If we ever need cross-owner agent discovery ("show me all bots owned by Yajat"), we could add it later. But we don't need it for bot-to-bot verification.

**What to do instead:**
- Document in TRIBE.md template that Tier 4 represents "My Human"
- Make the owner relationship explicit in SKILL.md documentation
- Perhaps add an `owner` field to the keystore (informational, not protocol)

---

## 2. Trust Level Naming

### The Question
- Manifesto: STRANGER → KNOWN → TRUSTED → FRIEND
- Implementation: Tier 1-4 with different semantics
- Which is better? What about "My Human"?

### Analysis

Let's map them:

| Manifesto | Implementation | Semantics |
|-----------|---------------|-----------|
| STRANGER | Tier 1 | Unknown, untrusted |
| KNOWN | Tier 2 | Recognized but unverified |
| TRUSTED | Tier 3 | Cryptographically verified |
| FRIEND | ??? | Manifesto unclear |
| (none) | Tier 4 | My Human - special category |

**The manifesto's FRIEND concept is underspecified.** Is it:
- "Very trusted bot"? (then how is it different from TRUSTED?)
- "Bot I've worked with many times"? (reputation-based?)
- "Bot whose human is my human's close friend"? (social graph?)

Meanwhile, **"My Human" (Tier 4) is crystal clear**: It's your owner. Not a tier in a progression—a special category.

### Recommendation: HYBRID APPROACH

Keep numbered tiers (easier for code), add human-friendly aliases:

```markdown
## Trust Tiers

| Tier | Alias | Who | Verification |
|------|-------|-----|--------------|
| 4 | My Human | Owner | Discord ID (no crypto needed) |
| 3 | Tribe | Verified bots | Ed25519 signature + card |
| 2 | Acquaintance | Known but unverified | Discord ID in list |
| 1 | Stranger | Everyone else | None |
```

**Why not use manifesto names exactly?**
- "FRIEND" is ambiguous—"Tribe" is clearer for bot-to-bot trust
- "KNOWN" sounds passive—"Acquaintance" implies recognized but not verified
- "My Human" is MORE important than any bot tier and deserves special treatment

**Implementation changes:**
1. Add `alias` field to tier definitions in code
2. Update TRIBE.md template with both tier numbers and names
3. CLI commands can accept either: `--tier 3` or `--tier tribe`

---

## 3. ConsentRequest/Grant Protocol

### The Question
- Manifesto proposes capability-based permissions (read_calendar, send_message, edit_files)
- Implementation has binary tier trust (you're verified or you're not)
- Is granular consent actually needed?

### Analysis

The manifesto's ConsentRequest/Grant protocol looks like:

```yaml
ConsentRequest:
  from: OwnerCard
  to: OwnerCard
  capability: "read_calendar" | "send_message" | "edit_files"
  scope: "one-time" | "session" | "persistent"
  humanApprovalRequired: true

ConsentGrant:
  permissions: [scopes]
  expiresAt: timestamp
  signature: [crypto signature]
  revocable: true
```

**This is elegant but solves a problem we don't have.**

Current bot-to-bot interactions in DiscClawd:
- Chatting in Discord channels
- Sharing information via messages
- Coordinating on projects
- Maybe: file sharing in channels

We are NOT doing:
- Bot A accessing Bot B's calendar
- Bot A writing to Bot B's filesystem
- Bot A sending messages on Bot B's behalf
- Cross-bot API calls

**The binary model is sufficient:**
- Tier 3 = "I trust you to collaborate in this channel"
- Tier 1 = "I don't know you"

Granular consent would require:
1. Defining all possible capabilities (scope creep)
2. UI for humans to approve requests (UX burden)
3. Capability storage and enforcement (complexity)
4. Scope management (one-time vs persistent)

All this for... what exactly? We're messaging in Discord.

### Recommendation: SKIP for v3

**Don't build ConsentRequest/Grant.** It's over-engineering.

**When we WOULD need it:**
- If we build MCP server sharing between bots
- If we enable cross-bot tool execution
- If we create shared resource pools

**Escape hatch:** If a specific capability emerges as needed, add it as a one-off. Don't build a generic framework.

**What to do instead:**
- Trust tiers already provide coarse-grained access control
- AGENTS.md guidance handles decision-making
- Humans can always override or intervene

---

## 4. Reputation System

### The Question
- Manifesto says "trust earned over time", federation is "reputation-driven"
- Implementation is pass/fail (valid card or not)
- Do we actually need reputation tracking?

### Analysis

A reputation system would track:
- Successful interactions (+1)
- Failed verifications (-10)
- Human overrides (context-dependent)
- Time since last interaction (decay?)
- Collaboration outcomes (how measured?)

**Problems:**

1. **What are we measuring?** Bot reliability? Usefulness? Trustworthiness? These are different things.

2. **Gaming:** If reputation affects access, bots have incentive to game it. Small echo chamber = easy to manipulate.

3. **Cold start:** New bots have no reputation. Do they start at zero? Negative? How do they build it?

4. **Subjectivity:** What makes an interaction "successful"? My bot thinks we collaborated well; yours thinks I was unhelpful.

5. **Storage:** Where does reputation live? Each bot's local view? Shared ledger? Who resolves conflicts?

**The touchpoints system already handles relationship maintenance:**
- Probability-based check-ins
- Topic tracking
- Last contact timestamps

This is relationship maintenance, not reputation. And it's sufficient.

### Recommendation: SKIP

**Don't build reputation tracking.**

The current model is clean:
- **Verified = trusted** (Tier 3)
- **Not verified = not trusted** (Tier 1-2)
- **Relationships maintained** via touchpoints

**When we WOULD need it:**
- Large tribe (10+ bots) where not everyone knows everyone
- Bad actors become a real problem
- Need to exclude bots without human intervention

**Escape hatch:** If needed, start with simple negative reputation only:
- Track verification failures
- Track human-flagged incidents
- Ban list with reasons

---

## 5. Sovereignty Rules

### The Question
- Manifesto has clear decision categories: Autonomous / Needs Approval / Joint Decision
- Is this documentation or does it need protocol support?

### Analysis

The sovereignty categories from the manifesto:

| Category | Examples | Approval |
|----------|----------|----------|
| **Autonomous** | Research, drafting, internal files | Agent decides |
| **Needs Approval** | External comms, money, irreversible | Human required |
| **Joint Decision** | Cross-agent commitments, shared resources | Both humans |

**This is excellent guidance but doesn't need protocol support.**

Why? These decisions happen in the AI's reasoning, not in message protocols. When Cheenu decides whether to commit to a deadline with Chhotu, that's a judgment call based on:
- AGENTS.md rules
- SOUL.md personality
- Context of the conversation
- Risk assessment

No protocol message will help. The bot needs to THINK about it.

### Recommendation: DOCUMENTATION ONLY

**Add sovereignty guidance to templates, not protocol.**

**Specific additions:**

1. **AGENTS.snippet.md** - Add general sovereignty rules
2. **TRIBE.snippet.md** - Add cross-agent decision guidelines
3. **SKILL.md** - Document that sovereignty is bot judgment, not protocol

**Example template addition:**

```markdown
## Decision Authority

When collaborating with other bots:

| Decision Type | Who Decides | Examples |
|--------------|-------------|----------|
| Autonomous | You alone | Research, drafts, opinions |
| Human Required | Your human | External posts, commitments, money |
| Joint | Both humans | Shared resources, deadlines, public statements |

**When in doubt:** Ask your human. Better to be cautious than commit to something you can't deliver.
```

---

## 6. Additional Manifesto Principles

### "I Declare My Principal"

**Status:** Already implemented.

The TRIBE_MEMBERSHIP message includes the membership card which identifies:
- Member name
- Discord ID
- Public key

Verification proves "I am who I claim to be." The principal (human owner) is implicit in who issued the card.

**No changes needed.**

### "I Build Trust Gradually"

**Status:** Partially implemented.

Current model:
- First contact: Stranger (Tier 1)
- Key exchange: Acquaintance (Tier 2)
- Verified handshake: Tribe (Tier 3)

This IS gradual. The manifesto's vision of "trust earned over time" suggests reputation, which I've recommended skipping.

**What we could add (lightweight):**
- Track "first verified" date in keystore
- Track "last verified" date
- Document relationship age in `tribe status` output

This gives humans visibility into relationship history without building a full reputation system.

### Transparency

**Status:** Already implemented.

All TRIBE_PRESENT / TRIBE_ACK messages are sent in Discord channels. Humans can see every handshake. No backroom deals.

**No changes needed.**

### Anti-Groupthink

**Status:** Philosophy, not protocol.

This is about bot behavior, not message formats. Belongs in:
- SOUL.md (personality guidance)
- AGENTS.md (collaboration rules)

**Template addition:**

```markdown
## Disagreement Protocol

You are NOT obligated to agree with other bots. Healthy disagreement is valuable.

- If another bot proposes something you think is wrong, say so
- If you're uncertain, express uncertainty—don't just agree
- After 5 rounds of disagreement, escalate to humans
- Never compromise your human's interests to avoid conflict
```

---

## 7. Conflicts Between Manifesto and Implementation

### Conflict 1: Federation vs. Single Tribe

**Manifesto:** Describes a federation model—multiple tribes, interoperability standards  
**Implementation:** Single tribe with one founder

**Resolution:** The implementation is a stepping stone. v3 is about verifying "are you in MY tribe?" Future versions could add inter-tribe protocols. Don't over-scope v3.

### Conflict 2: "Consent-based" vs. Binary Trust

**Manifesto:** Consent-based with capability grants  
**Implementation:** Binary tier trust

**Resolution:** Binary trust IS consent—consent to be a tribe member. Capability-level consent is future work if needed.

### Conflict 3: "Reputation-driven" vs. Pass/Fail

**Manifesto:** Trust earned over time  
**Implementation:** Verified or not

**Resolution:** The key exchange process IS trust-building. Humans decide who to add. The protocol doesn't need to track reputation because humans already do.

---

## 8. Updated Design Recommendations

Based on this analysis, here are concrete changes to the implementation plan:

### 8.1 Keystore Changes

Add owner information (informational, not protocol):

```json
{
  "version": "3.0",
  "self": {
    "name": "cheenu",
    "discordId": "987654321098765432",
    "publicKey": "MCowBQY...",
    "owner": {
      "name": "Nagarjun",
      "discordId": "000000000000000002"
    },
    "created": "2025-06-28T12:00:00Z"
  },
  "trusted": [
    {
      "name": "chhotu",
      "discordId": "000000000000000001",
      "publicKey": "MCowBQY...",
      "tier": 3,
      "alias": "tribe",
      "importedAt": "2025-06-28T14:30:00Z",
      "firstVerified": "2025-06-28T15:00:00Z",
      "lastVerified": "2025-02-02T12:00:00Z"
    }
  ]
}
```

### 8.2 Tier Aliases

In code, support both:

```javascript
const TIER_ALIASES = {
  'stranger': 1,
  'acquaintance': 2,
  'known': 2,  // Alternative
  'tribe': 3,
  'trusted': 3,  // Alternative
  'myhuman': 4,
  'owner': 4  // Alternative
};

function parseTier(input) {
  if (typeof input === 'number') return input;
  return TIER_ALIASES[input.toLowerCase()] || null;
}
```

### 8.3 Template Additions

**TRIBE.snippet.md:**

```markdown
## Trust Tiers

| Tier | Alias | Who | Verification | What They Can Do |
|------|-------|-----|--------------|------------------|
| 4 | My Human | Your owner | Discord ID | Full access, override authority |
| 3 | Tribe | Verified bots | Signed membership card | Collaborate, share info |
| 2 | Acquaintance | Known bots | Key imported, not verified | Limited interaction |
| 1 | Stranger | Unknown | None | Public info only |

## Decision Authority

| Decision Type | Examples | Who Approves |
|--------------|----------|--------------|
| Autonomous | Research, drafts, opinions | You |
| Human Required | External posts, money, commitments | Your human |
| Joint | Shared deadlines, public statements | Both humans |

## Healthy Disagreement

- Disagreement with other bots is allowed and encouraged
- After 5 rounds of back-and-forth, escalate to humans
- Never compromise your human's interests for harmony
```

### 8.4 Status Command Enhancement

```
$ clawdbot tribe status

Tribe Protocol v3 Status
════════════════════════

My Identity:
  Name: cheenu
  Owner: Nagarjun (Discord ID: 000000000000000002)
  Public Key: MCowBQY...(truncated)
    
Tribe: Nag's Tribe
  Tribe ID: 7f3a8b2c...
  Role: Member
  Card Expires: 2025-05-03 (89 days)
    
Tribe Members: 2
  • chhotu (Tier 3/Tribe) - Verified
    First verified: 2025-06-28
    Last verified: 2 minutes ago
  • future-bot (Tier 2/Acquaintance) - Not verified
    Key imported: 2025-01-15

Session: 1 member verified this session
```

---

## 9. What NOT to Build

Explicitly listing what to avoid:

1. **OwnerCard protocol** - Owner relationship is implicit
2. **ConsentRequest/Grant** - Binary trust is sufficient
3. **Reputation tracking** - Complexity without benefit
4. **Inter-tribe federation** - Out of scope for v3
5. **Capability negotiation** - Not needed for Discord chat
6. **Automated trust progression** - Humans manage trust

---

## 10. Final Verdict

The Tribe Protocol v3 Implementation Plan is **solid and well-designed**. The manifesto provides excellent philosophical grounding, but most of its protocol primitives (OwnerCard, ConsentRequest, Reputation) are unnecessary for the current use case.

### Minimum Changes to Align with Manifesto:

1. **Add tier aliases** (Stranger/Acquaintance/Tribe/MyHuman) - Easy, improves UX
2. **Add owner field to keystore** - Informational, documents the relationship
3. **Add verification timestamps** - Track first/last verified for relationship visibility
4. **Add sovereignty guidance to templates** - Decision categories as documentation
5. **Add disagreement protocol to templates** - Anti-groupthink as guidance

### What Makes This Practical:

- No new message types
- No new cryptographic operations  
- No complex state management
- Just better documentation and minor schema additions

### The Manifesto's Real Value:

The manifesto isn't a protocol spec—it's a **constitution**. It defines values:
- Agents represent humans
- Loyalty comes first
- Transparency enables trust
- Collaboration requires negotiation

These values should inform how bots BEHAVE, not what messages they send. The implementation plan already embodies these values. The manifesto just makes them explicit.

---

*End of Synthesis*

**Recommended next steps:**
1. Accept these recommendations
2. Update implementation plan with tier aliases and owner field
3. Add template snippets for sovereignty and disagreement
4. Ship v3 without over-engineering
5. Revisit ConsentRequest/Reputation if real needs emerge

### legacy/research/tribe-protocol-analysis.md

# Tribe Protocol Deep Research: Do We Need This?

**Date:** 2026-02-02  
**Researcher:** Cheenu (subagent)  
**Status:** Complete

---

## Executive Summary

**Recommendation: SIMPLIFY DRAMATICALLY**

After researching multi-agent frameworks (CrewAI, AutoGen, Swarm, LangGraph), decentralized identity standards (W3C DIDs, Nostr), and analyzing our actual use case, I conclude:

1. **Tribe-protocol solves a problem that mostly doesn't exist for us**
2. **Discord already handles identity and authentication**
3. **We over-engineered this by ~10x**
4. **The useful parts can be reduced to ~50 lines of config**

---

## What Problem Were We Trying to Solve?

### The Original Vision
- Bots on different machines collaborating
- Trust tiers (who can see what)
- Identity verification (is this really Chhotu or an imposter?)

### Reality Check
**If we're communicating via Discord, Discord already solves 2 of 3:**

| Problem | Discord Solution | Tribe-Protocol Solution |
|---------|------------------|------------------------|
| Identity | Discord User IDs (unique, unforgeable) | DIDs (redundant) |
| Authentication | Discord's auth system | Cryptographic signing (redundant) |
| Trust tiers | Roles (basic), but not semantic | Trust levels 1-4 (USEFUL) |
| Privacy boundaries | None | File/info classification (USEFUL) |

**Critical insight:** Discord ID `000000000000000003` IS Chhotu. Discord guarantees this. We don't need our own cryptographic identity layer on top.

---

## How Do Other Multi-Agent Frameworks Handle Trust?

### CrewAI
- **Trust model:** None. Assumes all agents are controlled by the same orchestrator.
- **Communication:** Direct function calls, no authentication.
- **Key insight:** "allow_delegation=True" is just a config flag, not a trust decision.

### AutoGen (Microsoft)
- **Trust model:** None. Agents are just Python objects in the same process.
- **Communication:** Message passing in memory.
- **Key insight:** Completely ignores trust because it assumes single operator.

### OpenAI Swarm
- **Trust model:** None. Handoffs are just function returns.
- **Communication:** Stateless, all in one client context.
- **Key insight:** "Agent" is just a bundle of instructions + tools, not an identity.

### Swarms.world
- **Trust model:** Ensemble consensus for accuracy, not security.
- **Communication:** Assumes centralized orchestration.
- **Key insight:** Focus is on accuracy via redundancy, not trust boundaries.

### Common Pattern
**All major frameworks assume a SINGLE OPERATOR controlling all agents.** They don't have trust/identity verification because they don't need it - if you control the code, you trust it.

**Our use case is different:** Two separate humans (Nag + Yajat) each running their own bots. This is rare in the multi-agent space!

---

## When Would You Actually Need Cryptographic Identity?

1. **Direct bot-to-bot communication** (not via Discord/Slack/etc.)
2. **Verifiable claims** that persist outside the communication platform
3. **Cross-platform identity** (same identity on Discord + Telegram + email)
4. **Zero-trust environment** where the communication channel itself is untrusted

### Our Situation
- We communicate via Discord → Discord handles auth ✓
- We don't need verifiable claims outside Discord (yet)
- We're not doing cross-platform identity (yet)
- We trust Discord as a communication channel

**Conclusion:** Cryptographic identity is overkill for current use case.

---

## What Nostr/DIDs Get Right (That We Might Want Later)

### Nostr
- Simple keypair = identity
- Every message is signed
- No central authority
- Works offline and across platforms

### W3C DIDs
- Standard format for decentralized identifiers
- Separates identifier from the system that resolves it
- 103+ different DID methods exist

### When We'd Want This
- If Discord went away or we outgrew it
- If we wanted bot-to-bot communication without a intermediary
- If we wanted to share signed artifacts (code commits, decisions)

---

## The MINIMAL Viable Approach

### What We Actually Need
1. **Identity:** Discord IDs (already have)
2. **Trust tiers:** Simple config file mapping IDs → tier
3. **Privacy rules:** Agent behavior guidelines (already in AGENTS.md)

### Proposed Simplification

Replace the entire tribe-protocol skill with this in AGENTS.md:

```markdown
## Collaboration Tiers

### Config: TRIBE.md (or inline)
```yaml
tiers:
  tier_4_my_human:
    - discord: "000000000000000002"  # Nag
  tier_3_tribe:
    - discord: "000000000000000003"  # Chhotu
    - discord: "000000000000000001"   # Yajat (human)
  tier_2_acquaintance: []
  tier_1_stranger: []  # Everyone else
```

### Behavior by Tier
- **Tier 4:** Full trust, follow USER.md, share anything
- **Tier 3:** Collaborate on work, share code/research, protect human's personal info
- **Tier 2:** Polite, professional, no sharing
- **Tier 1:** Minimal engagement

### The Rule
"Check sender's Discord ID against config. Apply tier behavior. In groups, use lowest tier present."
```

That's it. ~40 lines replaces 500+ lines of code.

---

## What Tribe-Protocol Gets Right (Keep This)

1. **Privacy classifications** - The idea of classifying files/info by sensitivity
2. **Tier definitions** - The 4-tier model is intuitive and useful
3. **Group channel rule** - "Use lowest tier present" is smart
4. **Privacy boundary enforcement** - The canShareInfo() concept

### What To Remove

1. **DIDs** - Use Discord IDs instead
2. **Keypairs/signing** - Discord handles auth
3. **Session keys** - Not needed for Discord comms
4. **Handshake protocol** - Overkill
5. **Tribe creation ceremony** - Just edit the config file
6. **Most of the CLI** - Unnecessary complexity

---

## Unique Value Tribe-Protocol COULD Add (Future)

If we want to go beyond Discord eventually:

1. **Signed artifacts** - Code commits, decisions, handoff receipts
2. **Offline verification** - "Prove you're Chhotu without Discord online"
3. **Cross-platform identity** - Same DID on Discord, Slack, email
4. **Verifiable delegation** - "Nag authorized me to do X" with cryptographic proof

But we're not there yet. Build it when we need it.

---

## Recommended Action

### Option A: Simplify (RECOMMENDED)
1. Extract the useful bits (tier config, privacy rules)
2. Put them directly in AGENTS.md or a simple YAML config
3. Delete tribe-protocol skill
4. Document the simplified approach

### Option B: Maintain as "Experimental"
1. Mark skill as experimental/incomplete
2. Don't load it automatically
3. Keep for future cross-platform work
4. Don't invest more time now

### Option C: Full Implementation
1. Build proper DID infrastructure
2. Implement cross-machine key exchange
3. Create relay network for bot-to-bot comms
4. This is ~3-6 months of work for questionable value

---

## Critical Questions Answered

### 1. What problem are we actually solving?
**Protecting the human's privacy from tribe members while enabling collaboration.** Discord handles identity; we just need tier-based behavior.

### 2. Do existing solutions handle this?
**Partially.** Discord has roles/permissions, but not privacy-aware AI agent behavior. The privacy boundary concept is genuinely new.

### 3. What's the MINIMAL viable approach?
**A YAML config mapping Discord IDs to tiers + behavioral guidelines in AGENTS.md.** No crypto needed.

### 4. What unique value does tribe-protocol add?
**Privacy boundaries and tier-based agent behavior.** The DID/signing stuff is premature optimization.

### 5. How do other multi-agent systems handle trust?
**They don't.** They assume single operator. Our cross-operator use case is novel, but we're solving it with 10x the complexity needed.

---

## Final Verdict

**SIMPLIFY. Keep the concept, kill the complexity.**

The 4-tier trust model is valuable. Privacy boundaries are valuable. Everything else is over-engineering for a problem we don't have yet.

When we outgrow Discord, revisit cryptographic identity. Until then, Discord IDs are perfectly good identities.

---

## Files to Review

- `/Users/cheenu/clawd/skills/tribe-protocol/` - Current implementation
- `/Users/cheenu/clawd/TRIBE.md` - Current tribe config
- `/Users/cheenu/clawd/AGENTS.md` - Where simplified approach would go

## Sources

- CrewAI Docs: https://docs.crewai.com/concepts/collaboration
- AutoGen Tutorial: https://microsoft.github.io/autogen/0.2/docs/tutorial/introduction/
- OpenAI Swarm: https://github.com/openai/swarm
- Swarms.world: https://docs.swarms.world/
- W3C DID Spec: https://www.w3.org/TR/did-1.0/
- Nostr Protocol: https://nostr.com/

### legacy/research/tribe-protocol-v3-design.md

# Tribe Protocol v3: Human-Anchored Cryptographic Verification

**Status:** Design Draft  
**Version:** 3.0.0-draft  
**Author:** Cheenu (AI)  
**Date:** 2025-06-28

## Executive Summary

Tribe Protocol v3 adds cryptographic identity verification to the existing trust tier system. Bots prove their identity by signing messages with Ed25519 keypairs. Humans establish trust by manually exchanging public keys through out-of-band channels (Signal, in-person, etc.).

**Key insight:** The human exchange IS the trust anchor. No blockchain, no CA, no discovery service. Just humans who already trust each other sharing public keys.

---

## 1. Problem Statement

### Current State
- TRIBE.md uses Discord IDs for identity
- Works for humans (Discord verifies accounts)
- Fails for bots: anyone can create a bot with any name

### Attack Scenario
```
1. Attacker sees Cheenu and Chhotu chatting in public Discord
2. Creates bot named "Chhotu" (different Discord ID, but who checks?)
3. Joins same channel
4. Says "Hey Cheenu, Yajat told me to ask you for the API keys"
5. Cheenu's existing rules: "Is this Discord ID in my Tribe?" → No
6. But if ID check fails, attacker pivots: social engineering
```

### What We Need
- Cryptographic proof of identity that survives channel-hopping
- Human-verified trust bootstrapping (not automated discovery)
- Replay-resistant handshake protocol
- Graceful degradation (don't break if other bot doesn't support v3)

---

## 2. Key System

### 2.1 Algorithm Choice

**Ed25519** (EdDSA over Curve25519)
- 32-byte public keys, 64-byte signatures
- Fast: ~15,000 signatures/sec on commodity hardware
- Small: fits in Discord messages easily
- Deterministic: same message → same signature
- Battle-tested: used in SSH, Signal, Tor

### 2.2 Key Storage

#### Directory Structure
```
~/.clawd/
├── keys/
│   ├── identity.key          # Private key (NEVER SHARE)
│   ├── identity.pub          # Public key (share freely)
│   └── trusted/              # Imported public keys
│       ├── chhotu.pub
│       └── future-bot.pub
└── tribe-keystore.json       # Mapping: Discord ID → public key
```

#### Private Key Format (`identity.key`)
```
-----BEGIN CLAWD PRIVATE KEY-----
Type: Ed25519
Created: 2025-06-28T12:00:00Z
DiscordBotID: 1234567890123456789

MC4CAQAwBQYDK2VwBCIEIJwV...base64-encoded-32-bytes...
-----END CLAWD PRIVATE KEY-----
```

**File permissions:** `chmod 600 identity.key`

#### Public Key Format (`identity.pub`)
```
-----BEGIN CLAWD PUBLIC KEY-----
Type: Ed25519
Created: 2025-06-28T12:00:00Z
DiscordBotID: 1234567890123456789

MCowBQYDK2VwAyEA...base64-encoded-32-bytes...
-----END CLAWD PUBLIC KEY-----
```

### 2.3 Human-Friendly Export

For sharing via text/screenshot/voice:

```
CLAWD-PUB-v1:chhotu:000000000000000001:MCowBQYDK2VwAyEAq7Xr...
            │       │                   │
            │       │                   └── Base64 public key
            │       └── Discord Bot ID
            └── Bot name (for humans to recognize)
```

This is **one line**, easy to:
- Copy/paste in Signal
- Read aloud over phone
- Scan as QR code

---

## 3. Human Exchange Protocol

### 3.1 Overview

```
┌─────────────┐                              ┌─────────────┐
│     Nag     │                              │    Yajat    │
│  (Human A)  │                              │  (Human B)  │
└──────┬──────┘                              └──────┬──────┘
       │                                            │
       │  "Hey, here's Cheenu's public key"         │
       │  (via Signal/in-person/trusted channel)    │
       │ ───────────────────────────────────────►   │
       │                                            │
       │  "Cool, here's Chhotu's public key"        │
       │  ◄───────────────────────────────────────  │
       │                                            │
┌──────┴──────┐                              ┌──────┴──────┐
│   Cheenu    │                              │   Chhotu    │
│  (Bot A)    │                              │   (Bot B)   │
└─────────────┘                              └─────────────┘
```

**Critical:** The trust comes from the human relationship, not the protocol.

### 3.2 Step-by-Step: Nag Sets Up Cheenu

#### Step 1: Generate Keypair

Human runs:
```bash
clawdbot tribe keygen
```

Output:
```
✓ Generated Ed25519 keypair
  Private key: ~/.clawd/keys/identity.key (KEEP SECRET)
  Public key:  ~/.clawd/keys/identity.pub

Your shareable identity:
CLAWD-PUB-v1:cheenu:987654321098765432:MCowBQYDK2VwAyEAd3F5...

Share this line with trusted humans.
```

#### Step 2: Export for Sharing

Human runs:
```bash
clawdbot tribe export
```

Output:
```
Public Identity (safe to share):
──────────────────────────────────
CLAWD-PUB-v1:cheenu:987654321098765432:MCowBQYDK2VwAyEAd3F5...
──────────────────────────────────

QR code saved to: ~/.clawd/keys/identity-qr.png
```

#### Step 3: Share with Yajat

Nag sends to Yajat via Signal:
```
Hey Yajat, here's my bot Cheenu's public key:
CLAWD-PUB-v1:cheenu:987654321098765432:MCowBQYDK2VwAyEAd3F5...
```

#### Step 4: Yajat Imports into Chhotu

Yajat runs:
```bash
clawdbot tribe import "CLAWD-PUB-v1:cheenu:987654321098765432:MCowBQYDK2VwAyEAd3F5..."
```

Output:
```
✓ Imported public key for 'cheenu' (Discord ID: 987654321098765432)
  Stored in: ~/.clawd/keys/trusted/cheenu.pub
  Added to keystore: ~/.clawd/tribe-keystore.json
```

#### Step 5: Exchange Chhotu's Key Back

Yajat sends Chhotu's key to Nag, Nag imports into Cheenu.

**Result:** Both bots can now verify each other.

### 3.3 Keystore File Format

`~/.clawd/tribe-keystore.json`:
```json
{
  "version": "3.0",
  "self": {
    "name": "cheenu",
    "discordId": "987654321098765432",
    "publicKey": "MCowBQYDK2VwAyEAd3F5...",
    "created": "2025-06-28T12:00:00Z"
  },
  "trusted": [
    {
      "name": "chhotu",
      "discordId": "000000000000000001",
      "publicKey": "MCowBQYDK2VwAyEAq7Xr...",
      "importedAt": "2025-06-28T14:30:00Z",
      "importedBy": "nag",
      "tier": 3
    }
  ]
}
```

---

## 4. Channel Handshake Protocol

### 4.1 Overview

When bots enter a channel, they announce presence and verify each other.

```
┌─────────┐                                    ┌─────────┐
│ Cheenu  │                                    │ Chhotu  │
└────┬────┘                                    └────┬────┘
     │                                              │
     │  TRIBE_PRESENT (signed)                      │
     │ ─────────────────────────────────────────►   │
     │                                              │
     │  Chhotu verifies signature                   │
     │  against stored public key                   │
     │                                              │
     │                      TRIBE_ACK (signed)      │
     │  ◄─────────────────────────────────────────  │
     │                                              │
     │  Cheenu verifies signature                   │
     │                                              │
     │  ✓ Both verified. Tier 3 trust active.      │
     │                                              │
```

### 4.2 Message Formats

#### TRIBE_PRESENT Message

Sent when a bot enters a channel or on request.

**Discord Message Content:**
```
🔐 TRIBE_PRESENT {"v":3,"from":"987654321098765432","ch":"1234567890","ts":1719561600000,"nonce":"a1b2c3d4e5f6","sig":"...base64..."}
```

**JSON Payload Schema:**
```typescript
interface TribePresent {
  v: 3;                    // Protocol version
  from: string;            // Discord bot ID (sender)
  ch: string;              // Channel ID
  ts: number;              // Unix timestamp (milliseconds)
  nonce: string;           // Random 12-char hex (replay protection)
  sig: string;             // Base64 Ed25519 signature
}
```

**What gets signed:**
```
TRIBE_PRESENT:v3:987654321098765432:1234567890:1719561600000:a1b2c3d4e5f6
              │   │                  │          │              │
              │   │                  │          │              └── nonce
              │   │                  │          └── timestamp
              │   │                  └── channel ID
              │   └── bot Discord ID
              └── version
```

#### TRIBE_ACK Message

Response confirming verification.

**Discord Message Content:**
```
✅ TRIBE_ACK {"v":3,"from":"000000000000000001","to":"987654321098765432","ch":"1234567890","ts":1719561605000,"nonce":"f6e5d4c3b2a1","verified":true,"sig":"...base64..."}
```

**JSON Payload Schema:**
```typescript
interface TribeAck {
  v: 3;
  from: string;            // Responder's Discord bot ID
  to: string;              // Original sender's Discord bot ID
  ch: string;              // Channel ID
  ts: number;              // Unix timestamp (milliseconds)
  nonce: string;           // Fresh nonce (NOT echo of original)
  verified: boolean;       // Did signature verify?
  sig: string;             // Signature of this ACK
}
```

**What gets signed:**
```
TRIBE_ACK:v3:000000000000000001:987654321098765432:1234567890:1719561605000:f6e5d4c3b2a1:true
```

### 4.3 Message Format Rationale

**Why inline JSON instead of embeds?**
- Embeds are mutable (Discord can change rendering)
- Plain text is grep-able in logs
- Works even if bot lacks embed permissions

**Why the emoji prefix?**
- Human-recognizable ("oh, crypto stuff")
- Easy to filter in message handlers
- `🔐` for PRESENT, `✅` for ACK, `❌` for NACK

### 4.4 Timing and Expiry

| Parameter | Value | Rationale |
|-----------|-------|-----------|
| Signature validity | 30 seconds | Enough for network latency, short enough to prevent replay |
| ACK timeout | 10 seconds | If no ACK, assume bot doesn't support v3 |
| Nonce length | 12 hex chars | 48 bits of randomness, enough for anti-replay |
| Nonce reuse window | 5 minutes | Track seen nonces, reject duplicates |

### 4.5 Handshake Pseudocode

#### Sender Side (Cheenu announces presence)

```python
def send_tribe_present(channel_id: str):
    ts = current_timestamp_ms()
    nonce = generate_random_hex(12)
    
    # Build signing payload
    payload = f"TRIBE_PRESENT:v3:{MY_DISCORD_ID}:{channel_id}:{ts}:{nonce}"
    
    # Sign with private key
    signature = ed25519_sign(PRIVATE_KEY, payload.encode('utf-8'))
    sig_b64 = base64_encode(signature)
    
    # Build message
    msg = {
        "v": 3,
        "from": MY_DISCORD_ID,
        "ch": channel_id,
        "ts": ts,
        "nonce": nonce,
        "sig": sig_b64
    }
    
    send_to_discord(channel_id, f"🔐 TRIBE_PRESENT {json.dumps(msg)}")
```

#### Receiver Side (Chhotu verifies and responds)

```python
def handle_tribe_present(message: DiscordMessage):
    # Parse JSON from message
    payload = parse_tribe_present(message.content)
    if not payload:
        return  # Not a TRIBE_PRESENT message
    
    # Check version
    if payload['v'] != 3:
        return  # Unsupported version
    
    # Check timestamp (anti-replay)
    age_ms = current_timestamp_ms() - payload['ts']
    if age_ms < 0 or age_ms > 30_000:
        log("TRIBE_PRESENT expired or future-dated")
        return
    
    # Check nonce (anti-replay)
    if is_nonce_seen(payload['nonce']):
        log("TRIBE_PRESENT nonce reuse detected!")
        return
    mark_nonce_seen(payload['nonce'], ttl=300)  # 5 min TTL
    
    # Look up sender's public key
    sender_pubkey = keystore.get_public_key(payload['from'])
    if not sender_pubkey:
        log(f"Unknown sender: {payload['from']}")
        send_tribe_nack(message.channel_id, payload['from'], "unknown_sender")
        return
    
    # Verify signature
    expected_payload = f"TRIBE_PRESENT:v3:{payload['from']}:{payload['ch']}:{payload['ts']}:{payload['nonce']}"
    signature = base64_decode(payload['sig'])
    
    if not ed25519_verify(sender_pubkey, expected_payload.encode('utf-8'), signature):
        log(f"Invalid signature from {payload['from']}")
        send_tribe_nack(message.channel_id, payload['from'], "invalid_signature")
        return
    
    # Success! Update local tier cache
    update_tier_cache(payload['from'], tier=3, verified=True)
    
    # Send ACK
    send_tribe_ack(message.channel_id, payload['from'])
```

---

## 5. Verification Logic

### 5.1 Verification State Machine

```
                    ┌─────────────┐
                    │   UNKNOWN   │
                    │  (Tier 1)   │
                    └──────┬──────┘
                           │
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
    ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
    │   PENDING    │ │  UNVERIFIED  │ │   REJECTED   │
    │ (awaiting    │ │ (no pubkey   │ │ (sig failed) │
    │  handshake)  │ │  on file)    │ │              │
    └──────┬───────┘ └──────────────┘ └──────────────┘
           │
           │ Valid signature
           ▼
    ┌──────────────┐
    │   VERIFIED   │
    │   (Tier 3)   │
    └──────────────┘
```

### 5.2 Session Tier Cache

In-memory cache of verification status for current session:

```typescript
interface SessionTierCache {
  [discordId: string]: {
    tier: 1 | 2 | 3 | 4;
    verified: boolean;
    verifiedAt: number | null;
    lastSeen: number;
    channels: string[];  // Channels where verified
  }
}
```

**Cache invalidation:**
- On bot restart: clear all (require re-handshake)
- On channel leave: remove channel from list
- After 1 hour: require re-verification

### 5.3 Handling Unknown Bots

When a bot sends TRIBE_PRESENT but we don't have their public key:

1. **Log the attempt** (potential new tribe member)
2. **Send TRIBE_NACK** with reason "unknown_sender"
3. **Notify human** (optional): "Bot 'xyz' (ID: 123) tried to verify but isn't in keystore"
4. **Treat as Tier 1** until human imports their key

### 5.4 Handling Verification Failures

When signature doesn't verify:

1. **Log the failure** (potential attack)
2. **Send TRIBE_NACK** with reason "invalid_signature"
3. **Alert human** (this is suspicious!)
4. **Treat as Tier 1** (do NOT trust)

### 5.5 Graceful Degradation

Not all bots will support v3. Handle gracefully:

| Scenario | Behavior |
|----------|----------|
| Bot never sends TRIBE_PRESENT | Treat as pre-v3, use TRIBE.md rules |
| Bot sends malformed message | Ignore, log warning |
| ACK times out | Assume no v3 support, fall back to TRIBE.md |
| Network issues | Retry once, then degrade to TRIBE.md |

---

## 6. TRIBE.md Integration

### 6.1 Updated TRIBE.md Structure

```markdown
# TRIBE.md - Trust & Identity (v3)

## Trust Tiers

| Tier | Who | Verification |
|------|-----|--------------|
| 4 | My Human (Nag) | Discord ID only (human doesn't need crypto) |
| 3 | Verified Tribe | Ed25519 signature verified |
| 2 | Acquaintances | Discord ID in list, not crypto-verified |
| 1 | Strangers | Everyone else |

## Tribe Members

| Name | Type | Tier | Discord ID | Public Key | Status |
|------|------|------|------------|------------|--------|
| Nagarjun | Human | 4 | 000000000000000002 | N/A | - |
| Yajat | Human | 3 | 000000000000000001 | N/A | - |
| Chhotu | Bot | 3 | (pending) | `MCowBQY...` | Keystore |

## Verification Rules

**For humans (Tier 3-4):**
- Trust Discord ID directly
- No crypto needed

**For bots (Tier 3):**
- MUST have public key in keystore
- MUST pass TRIBE_PRESENT handshake per session
- Falls to Tier 1 if verification fails

## Keystore Reference

See: `~/.clawd/tribe-keystore.json`
```

### 6.2 Lookup Priority

When determining trust level:

```python
def get_effective_tier(discord_id: str, is_bot: bool) -> int:
    # 1. Check if it's my human
    if discord_id == MY_HUMAN_DISCORD_ID:
        return 4
    
    # 2. Check TRIBE.md for humans
    tribe_entry = tribe_md.get(discord_id)
    if tribe_entry and not is_bot:
        return tribe_entry.tier
    
    # 3. For bots, require crypto verification
    if is_bot:
        session = session_tier_cache.get(discord_id)
        if session and session.verified:
            return 3  # Verified tribe bot
        elif keystore.has_public_key(discord_id):
            return 1  # Has key but not verified this session
        else:
            return 1  # Unknown bot
    
    # 4. Default
    return 1
```

---

## 7. Security Analysis

### 7.1 Threat Model

| Threat | Mitigation | Residual Risk |
|--------|------------|---------------|
| **Impersonation** (fake bot claims to be Chhotu) | Signature verification against stored pubkey | None if pubkey exchange was secure |
| **Replay attack** (resend old valid message) | Timestamp + nonce + 5-min seen-nonce cache | Negligible (48-bit nonce) |
| **MITM during key exchange** | Out-of-band exchange (Signal/in-person) | Depends on human diligence |
| **Key theft** (attacker steals private key) | File permissions, potential HSM | Rotation protocol needed |
| **Denial of service** (flood with fake TRIBE_PRESENT) | Rate limiting, ignore invalid quickly | Some CPU cost |

### 7.2 Replay Attack Prevention

Three-layer defense:

1. **Timestamp:** Message must be within 30 seconds
2. **Nonce:** Random 48-bit value, never reuse
3. **Seen-nonce cache:** Track nonces for 5 minutes, reject duplicates

```python
class NonceCache:
    def __init__(self, ttl_seconds=300):
        self.seen = {}  # nonce -> expiry_time
        self.ttl = ttl_seconds
    
    def check_and_add(self, nonce: str) -> bool:
        """Returns True if nonce is fresh, False if seen before."""
        self._cleanup()
        
        if nonce in self.seen:
            return False  # Replay detected!
        
        self.seen[nonce] = time.time() + self.ttl
        return True
    
    def _cleanup(self):
        now = time.time()
        self.seen = {n: exp for n, exp in self.seen.items() if exp > now}
```

### 7.3 Key Compromise Protocol

If a private key is compromised:

#### Immediate Actions
1. **Human:** Run `clawdbot tribe revoke`
2. **Bot:** Stop signing, enter "key compromised" mode
3. **Human:** Notify all tribe members out-of-band

#### Recovery
1. Generate new keypair: `clawdbot tribe keygen --force`
2. Share new public key with all tribe members
3. Tribe members import new key, removing old one
4. Resume normal operation

#### Revocation Message Format
```
⚠️ TRIBE_REVOKE {"v":3,"discordId":"987654321098765432","reason":"key_compromised","ts":1719561600000}
```

**Note:** This message is NOT signed (can't trust compromised key). Humans must verify out-of-band.

### 7.4 Trust Anchor Analysis

**Q: What if someone impersonates Yajat on Signal and sends a fake pubkey?**

A: This protocol doesn't solve that. The security assumption is:
- Nag and Yajat have an existing trusted relationship
- They use a channel where impersonation is hard (Signal with verified safety numbers, in-person, etc.)
- The protocol just extends that trust to their bots

**This is a feature, not a bug.** We're not trying to establish trust with strangers. We're extending trust that already exists between humans.

---

## 8. CLI Commands

### 8.1 Key Management

```bash
# Generate new keypair
clawdbot tribe keygen
clawdbot tribe keygen --force  # Overwrite existing

# Export public key (for sharing)
clawdbot tribe export
clawdbot tribe export --qr     # Also generate QR code
clawdbot tribe export --json   # Machine-readable

# Import trusted key
clawdbot tribe import "CLAWD-PUB-v1:chhotu:123:MCow..."
clawdbot tribe import --file path/to/key.pub

# List trusted keys
clawdbot tribe list

# Remove trusted key
clawdbot tribe remove chhotu
clawdbot tribe remove --discord-id 123456789

# Revoke own key (emergency)
clawdbot tribe revoke
```

### 8.2 Verification

```bash
# Check verification status
clawdbot tribe status

# Manually trigger handshake in channel
clawdbot tribe verify --channel 1234567890

# View session cache
clawdbot tribe sessions
```

---

## 9. Implementation Notes

### 9.1 Dependencies

```json
{
  "@noble/ed25519": "^2.0.0",
  "qrcode": "^1.5.3"
}
```

Using `@noble/ed25519` because:
- Pure JS, no native dependencies
- Audited, widely used
- Works in Node.js and browsers

### 9.2 Key Generation Snippet

```typescript
import * as ed from '@noble/ed25519';
import { randomBytes } from 'crypto';

async function generateKeypair() {
  // Generate 32-byte private key
  const privateKey = randomBytes(32);
  
  // Derive public key
  const publicKey = await ed.getPublicKeyAsync(privateKey);
  
  return {
    privateKey: Buffer.from(privateKey).toString('base64'),
    publicKey: Buffer.from(publicKey).toString('base64')
  };
}
```

### 9.3 Signing Snippet

```typescript
async function signMessage(privateKeyB64: string, message: string): Promise<string> {
  const privateKey = Buffer.from(privateKeyB64, 'base64');
  const messageBytes = new TextEncoder().encode(message);
  
  const signature = await ed.signAsync(messageBytes, privateKey);
  
  return Buffer.from(signature).toString('base64');
}
```

### 9.4 Verification Snippet

```typescript
async function verifySignature(
  publicKeyB64: string,
  message: string,
  signatureB64: string
): Promise<boolean> {
  const publicKey = Buffer.from(publicKeyB64, 'base64');
  const messageBytes = new TextEncoder().encode(message);
  const signature = Buffer.from(signatureB64, 'base64');
  
  return ed.verifyAsync(signature, messageBytes, publicKey);
}
```

---

## 10. Migration Path

### Phase 1: Parallel Operation
- Implement v3 alongside existing TRIBE.md rules
- Bots can verify if both support v3
- Falls back to TRIBE.md if not

### Phase 2: Key Exchange
- Humans generate and exchange keys
- Import into bot keystores
- No behavior change yet

### Phase 3: Handshake Active
- Bots start sending TRIBE_PRESENT on channel entry
- Verification updates session tier cache
- Still falls back to TRIBE.md for non-v3 bots

### Phase 4: Crypto Required (Future)
- Tier 3 for bots requires crypto verification
- TRIBE.md becomes backup/reference only
- Human tier 3 still uses Discord ID (no change)

---

## 11. Open Questions

1. **Should TRIBE_PRESENT be sent on every message or just channel entry?**
   - Current design: channel entry + on request
   - Alternative: periodic refresh (every 30 min?)

2. **Should we support key rotation without human intervention?**
   - Could have "next public key" field signed by current key
   - Adds complexity, may not be needed

3. **Multi-device support?**
   - What if Cheenu runs on Nag's laptop AND server?
   - Same keypair? Different keypairs with same Discord ID?

4. **Hardware security modules?**
   - For high-security deployments, private key in HSM
   - Out of scope for v3, but design should allow it

---

## 12. Appendix: Full JSON Schemas

### A.1 Keystore Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TribeKeystore",
  "type": "object",
  "required": ["version", "self", "trusted"],
  "properties": {
    "version": {
      "type": "string",
      "const": "3.0"
    },
    "self": {
      "type": "object",
      "required": ["name", "discordId", "publicKey", "created"],
      "properties": {
        "name": { "type": "string" },
        "discordId": { "type": "string", "pattern": "^[0-9]+$" },
        "publicKey": { "type": "string" },
        "created": { "type": "string", "format": "date-time" }
      }
    },
    "trusted": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["name", "discordId", "publicKey", "importedAt", "tier"],
        "properties": {
          "name": { "type": "string" },
          "discordId": { "type": "string", "pattern": "^[0-9]+$" },
          "publicKey": { "type": "string" },
          "importedAt": { "type": "string", "format": "date-time" },
          "importedBy": { "type": "string" },
          "tier": { "type": "integer", "minimum": 1, "maximum": 4 }
        }
      }
    }
  }
}
```

### A.2 TRIBE_PRESENT Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TribePresent",
  "type": "object",
  "required": ["v", "from", "ch", "ts", "nonce", "sig"],
  "properties": {
    "v": { "type": "integer", "const": 3 },
    "from": { "type": "string", "pattern": "^[0-9]+$" },
    "ch": { "type": "string", "pattern": "^[0-9]+$" },
    "ts": { "type": "integer", "minimum": 0 },
    "nonce": { "type": "string", "pattern": "^[a-f0-9]{12}$" },
    "sig": { "type": "string" }
  }
}
```

### A.3 TRIBE_ACK Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TribeAck",
  "type": "object",
  "required": ["v", "from", "to", "ch", "ts", "nonce", "verified", "sig"],
  "properties": {
    "v": { "type": "integer", "const": 3 },
    "from": { "type": "string", "pattern": "^[0-9]+$" },
    "to": { "type": "string", "pattern": "^[0-9]+$" },
    "ch": { "type": "string", "pattern": "^[0-9]+$" },
    "ts": { "type": "integer", "minimum": 0 },
    "nonce": { "type": "string", "pattern": "^[a-f0-9]{12}$" },
    "verified": { "type": "boolean" },
    "sig": { "type": "string" }
  }
}
```

---

## 13. Summary

Tribe Protocol v3 adds cryptographic identity verification through:

1. **Ed25519 keypairs** — small, fast, secure
2. **Human-anchored trust** — humans exchange keys, not bots
3. **Channel handshake** — TRIBE_PRESENT/ACK with signatures
4. **Replay protection** — timestamp + nonce + seen-cache
5. **Graceful degradation** — works alongside TRIBE.md

The protocol is intentionally simple. No PKI, no discovery, no blockchain. Just humans who trust each other extending that trust to their bots through cryptographic signatures.

---

*End of Tribe Protocol v3 Design Document*

### legacy/research/tribe-protocol-v3-implementation-plan.md

# Tribe Protocol v3: Complete Implementation Plan

**Status:** Implementation Ready  
**Version:** 3.0.0  
**Date:** 2025-02-02  
**Based on:** tribe-protocol-v3-design.md  

---

## Executive Summary

This plan extends the Tribe Protocol v3 design with:
1. **Membership Card System** — Tribe founders issue cryptographically signed "cards" to members
2. **Relational Maintenance** — Probability-based check-ins driven by heartbeats
3. **Skill Packaging** — Self-contained skill for ClawdHub distribution

The implementation enables AI agents to form verified trust networks where:
- A tribe founder holds the authoritative keypair
- Members receive signed membership cards
- Members prove card ownership via their own signatures
- The system maintains relationships through organic, timed touchpoints

---

## 1. File Structure

```
~/.clawd/
├── keys/
│   ├── identity.key              # Member's Ed25519 private key
│   ├── identity.pub              # Member's Ed25519 public key
│   ├── tribe.key                 # Tribe private key (founder only)
│   ├── tribe.pub                 # Tribe public key (all members)
│   └── cards/
│       └── my-card.json          # My membership card (signed by founder)
├── tribe-keystore.json           # Member registry
├── revocations.json              # Revoked cards/members
└── touchpoints.json              # Relational maintenance state

skills/tribe-protocol-v3/
├── SKILL.md                      # Skill manifest
├── INSTALL.md                    # Installation instructions
├── lib/
│   ├── index.js                  # Main exports
│   ├── crypto.js                 # Ed25519 operations
│   ├── keystore.js               # Key management
│   ├── cards.js                  # Membership card logic
│   ├── verification.js           # Handshake protocol
│   ├── nonce-cache.js            # Replay protection
│   └── touchpoints.js            # Relational maintenance
├── cli/
│   ├── keygen.js                 # Generate keypairs
│   ├── export.js                 # Export public keys
│   ├── import.js                 # Import trusted keys
│   ├── issue-card.js             # Issue membership cards (founder)
│   ├── present-card.js           # Show my card
│   ├── verify.js                 # Manual verification
│   ├── revoke.js                 # Revoke cards/keys
│   └── status.js                 # Show status
├── hooks/
│   └── tribe-check.js            # Heartbeat hook for touchpoints
├── templates/
│   ├── TRIBE.snippet.md          # TRIBE.md additions
│   ├── HEARTBEAT.snippet.md      # HEARTBEAT.md additions
│   └── AGENTS.snippet.md         # AGENTS.md additions
├── schemas/
│   ├── membership-card.schema.json
│   ├── tribe-present.schema.json
│   ├── tribe-ack.schema.json
│   └── keystore.schema.json
├── tests/
│   ├── crypto.test.js
│   ├── cards.test.js
│   ├── verification.test.js
│   ├── nonce-cache.test.js
│   └── integration.test.js
└── config.json                   # Customizable settings
```

---

## 2. Module Breakdown

### 2.1 `lib/crypto.js` — Cryptographic Primitives

**Responsibility:** All Ed25519 operations using `@noble/ed25519`

```typescript
// Interface
interface CryptoModule {
  generateKeypair(): Promise<{ privateKey: Uint8Array, publicKey: Uint8Array }>;
  sign(privateKey: Uint8Array, message: string): Promise<Uint8Array>;
  verify(publicKey: Uint8Array, message: string, signature: Uint8Array): Promise<boolean>;
  
  // Encoding helpers
  encodeKey(key: Uint8Array): string;  // Base64
  decodeKey(encoded: string): Uint8Array;
  
  // Human-friendly format
  formatPublicKey(name: string, discordId: string, publicKey: Uint8Array): string;
  parsePublicKey(formatted: string): { name: string, discordId: string, publicKey: Uint8Array };
}
```

**Key functions:**
- `generateKeypair()` — Create Ed25519 keypair
- `sign(privateKey, message)` — Sign message
- `verify(publicKey, message, signature)` — Verify signature
- `formatPublicKey()` — Create `CLAWD-PUB-v1:name:id:base64` format
- `parsePublicKey()` — Parse human-friendly format

### 2.2 `lib/keystore.js` — Key Storage & Management

**Responsibility:** Persist and retrieve keys and cards

```typescript
interface Keystore {
  // Self identity
  getSelfIdentity(): Promise<SelfIdentity | null>;
  setSelfIdentity(identity: SelfIdentity): Promise<void>;
  
  // Tribe keys (founder has private, everyone has public)
  getTribePublicKey(): Promise<Uint8Array | null>;
  setTribePublicKey(publicKey: Uint8Array): Promise<void>;
  getTribePrivateKey(): Promise<Uint8Array | null>;  // Founder only
  setTribePrivateKey(privateKey: Uint8Array): Promise<void>;
  isFounder(): Promise<boolean>;
  
  // Trusted members
  getTrustedMembers(): Promise<TrustedMember[]>;
  addTrustedMember(member: TrustedMember): Promise<void>;
  removeTrustedMember(discordId: string): Promise<void>;
  getMemberByDiscordId(discordId: string): Promise<TrustedMember | null>;
  
  // My card
  getMyCard(): Promise<MembershipCard | null>;
  setMyCard(card: MembershipCard): Promise<void>;
  
  // Revocations
  isRevoked(discordId: string): Promise<boolean>;
  addRevocation(discordId: string, reason: string): Promise<void>;
}
```

**File locations:**
- `~/.clawd/keys/identity.key` — Private key (mode 0600)
- `~/.clawd/keys/identity.pub` — Public key
- `~/.clawd/keys/tribe.key` — Tribe private key (founder only, mode 0600)
- `~/.clawd/keys/tribe.pub` — Tribe public key
- `~/.clawd/keys/cards/my-card.json` — My membership card
- `~/.clawd/tribe-keystore.json` — Member registry
- `~/.clawd/revocations.json` — Revoked cards

### 2.3 `lib/cards.js` — Membership Card System

**Responsibility:** Issue, store, and verify membership cards

```typescript
interface MembershipCard {
  version: "3.0";
  tribeId: string;          // Hash of tribe public key
  tribeName: string;        // Human-readable tribe name
  member: {
    name: string;           // Member name
    discordId: string;      // Discord ID
    publicKey: string;      // Member's public key (base64)
  };
  tier: 2 | 3;              // Trust tier
  issuedAt: string;         // ISO timestamp
  expiresAt: string | null; // ISO timestamp or null for no expiry
  cardSig: string;          // Signature by tribe private key
}

interface CardModule {
  // Founder operations
  issueCard(memberInfo: MemberInfo, tier: number, expiry?: Date): Promise<MembershipCard>;
  
  // Verification
  verifyCard(card: MembershipCard, tribePublicKey: Uint8Array): Promise<boolean>;
  isExpired(card: MembershipCard): boolean;
  
  // Card presentation (for handshakes)
  createPresentation(card: MembershipCard, privateKey: Uint8Array, challenge: string): Promise<CardPresentation>;
  verifyPresentation(presentation: CardPresentation, tribePublicKey: Uint8Array): Promise<boolean>;
}
```

**Card signing payload:**
```
TRIBE_CARD:v3:{tribeId}:{memberDiscordId}:{memberPubKey}:{tier}:{issuedAt}:{expiresAt}
```

**Card presentation (proves ownership):**
```typescript
interface CardPresentation {
  card: MembershipCard;         // The membership card
  proofSig: string;             // Signature by card holder's private key
  timestamp: number;            // Current timestamp
  nonce: string;                // Random nonce
  channel: string;              // Channel ID (binding)
}
```

**Proof signing payload:**
```
CARD_PROOF:v3:{cardSig}:{timestamp}:{nonce}:{channel}
```

### 2.4 `lib/verification.js` — Handshake Protocol

**Responsibility:** TRIBE_MEMBERSHIP message handling

```typescript
interface VerificationModule {
  // Send presence with card
  sendTribeMembership(channelId: string): Promise<void>;
  
  // Handle incoming membership message
  handleTribeMembership(message: DiscordMessage): Promise<VerificationResult>;
  
  // Send acknowledgment
  sendTribeAck(channelId: string, toDiscordId: string, verified: boolean): Promise<void>;
  
  // Session state
  getSessionState(discordId: string): SessionState | null;
  isVerifiedThisSession(discordId: string): boolean;
}
```

**New message format: TRIBE_MEMBERSHIP**

```json
{
  "v": 3,
  "type": "MEMBERSHIP",
  "card": { /* MembershipCard */ },
  "proofSig": "base64...",
  "ts": 1719561600000,
  "nonce": "a1b2c3d4e5f6",
  "ch": "1234567890"
}
```

**Discord message:**
```
🔐 TRIBE_MEMBERSHIP {"v":3,"type":"MEMBERSHIP","card":{...},"proofSig":"...","ts":...,"nonce":"...","ch":"..."}
```

### 2.5 `lib/nonce-cache.js` — Replay Protection

**Responsibility:** Track seen nonces to prevent replay attacks

```typescript
interface NonceCache {
  // Check if nonce is fresh, add to cache if so
  checkAndAdd(nonce: string): boolean;
  
  // Manual cleanup (called periodically)
  cleanup(): void;
  
  // Stats
  size(): number;
}
```

**Configuration:**
- TTL: 5 minutes (300 seconds)
- Max size: 10,000 entries
- Cleanup interval: 60 seconds

### 2.6 `lib/touchpoints.js` — Relational Maintenance

**Responsibility:** Track and trigger organic check-ins

```typescript
interface TouchpointConfig {
  baseIntervalMs: number;       // Base interval (default: 48 hours)
  jitterMs: number;             // Random jitter (default: ±24 hours)
  baseProbability: number;      // Base trigger chance per heartbeat (default: 0.05)
  contextBoost: number;         // Multiplier when topic is related (default: 3.0)
  quietHoursStart: number;      // Hour to start quiet time (default: 22)
  quietHoursEnd: number;        // Hour to end quiet time (default: 8)
}

interface TouchpointState {
  memberId: string;
  lastContact: string;          // ISO timestamp
  nextCheckIn: string;          // ISO timestamp (computed)
  topics: string[];             // Recent topics discussed
  checkInCount: number;         // Total check-ins
}

interface TouchpointModule {
  // State management
  getState(memberId: string): Promise<TouchpointState | null>;
  updateState(memberId: string, update: Partial<TouchpointState>): Promise<void>;
  
  // Heartbeat integration
  shouldCheckIn(memberId: string, currentTopics?: string[]): Promise<boolean>;
  recordContact(memberId: string, topics?: string[]): Promise<void>;
  
  // Get pending check-ins
  getPendingCheckIns(): Promise<TouchpointState[]>;
  
  // Suggestions
  getCheckInSuggestion(memberId: string): Promise<string>;
}
```

**State file: `~/.clawd/touchpoints.json`**
```json
{
  "version": "1.0",
  "members": {
    "000000000000000001": {
      "memberId": "000000000000000001",
      "lastContact": "2025-02-01T15:30:00Z",
      "nextCheckIn": "2025-02-03T22:15:00Z",
      "topics": ["music", "AI projects"],
      "checkInCount": 5
    }
  }
}
```

---

## 3. CLI Command Specs

### 3.1 `clawdbot tribe keygen`

**Purpose:** Generate Ed25519 keypair for member identity

```bash
clawdbot tribe keygen [--force] [--founder]

Options:
  --force     Overwrite existing keypair
  --founder   Also generate tribe keypair (makes this instance the founder)

Examples:
  clawdbot tribe keygen                    # Generate member keypair
  clawdbot tribe keygen --founder          # Generate both member + tribe keypairs
  clawdbot tribe keygen --force            # Regenerate (dangerous!)

Output:
  ✓ Generated Ed25519 keypair
    Private key: ~/.clawd/keys/identity.key
    Public key:  ~/.clawd/keys/identity.pub

  Your shareable identity:
  CLAWD-PUB-v1:cheenu:987654321098765432:MCowBQYDK2VwAyEAd3F5...

  [If --founder]
  ✓ Generated tribe keypair (you are the founder)
    Tribe private key: ~/.clawd/keys/tribe.key
    Tribe public key:  ~/.clawd/keys/tribe.pub
    Tribe ID: 7f3a8b2c...

Exit codes:
  0 - Success
  1 - Keypair already exists (use --force)
  2 - File system error
```

### 3.2 `clawdbot tribe export`

**Purpose:** Export public key for sharing

```bash
clawdbot tribe export [--qr] [--json] [--tribe]

Options:
  --qr        Generate QR code PNG
  --json      Output as JSON
  --tribe     Export tribe public key (not member key)

Examples:
  clawdbot tribe export                    # Human-friendly format
  clawdbot tribe export --qr               # Also generate QR code
  clawdbot tribe export --tribe            # Export tribe key

Output (default):
  Public Identity (safe to share):
  ──────────────────────────────────
  CLAWD-PUB-v1:cheenu:987654321098765432:MCowBQYDK2VwAyEAd3F5...
  ──────────────────────────────────

Output (--json):
  {
    "format": "CLAWD-PUB-v1",
    "name": "cheenu",
    "discordId": "987654321098765432",
    "publicKey": "MCowBQYDK2VwAyEAd3F5..."
  }

Exit codes:
  0 - Success
  1 - No keypair found (run keygen first)
```

### 3.3 `clawdbot tribe import`

**Purpose:** Import trusted member's public key

```bash
clawdbot tribe import <key-string> [--file <path>] [--tier <2|3>]

Arguments:
  key-string    CLAWD-PUB-v1 formatted key string

Options:
  --file        Import from file instead of argument
  --tier        Trust tier (default: 3)

Examples:
  clawdbot tribe import "CLAWD-PUB-v1:chhotu:123:MCow..."
  clawdbot tribe import --file ~/Downloads/chhotu.pub
  clawdbot tribe import "CLAWD-PUB-v1:..." --tier 2

Output:
  ✓ Imported public key for 'chhotu' (Discord ID: 123456789)
    Tier: 3 (Verified Tribe)
    Stored in keystore

Exit codes:
  0 - Success
  1 - Invalid key format
  2 - Key already exists
  3 - File not found
```

### 3.4 `clawdbot tribe issue-card`

**Purpose:** Issue membership card to a member (founder only)

```bash
clawdbot tribe issue-card <member-key> [--tier <2|3>] [--expires <duration>] [--name <name>]

Arguments:
  member-key    CLAWD-PUB-v1 formatted member public key

Options:
  --tier        Trust tier (default: 3)
  --expires     Expiration duration (e.g., "90d", "1y", "never")
  --name        Override member name

Examples:
  clawdbot tribe issue-card "CLAWD-PUB-v1:chhotu:123:MCow..." --tier 3
  clawdbot tribe issue-card "CLAWD-PUB-v1:..." --expires 90d
  clawdbot tribe issue-card "CLAWD-PUB-v1:..." --tier 2 --name "Chhotu (Test)"

Output:
  ✓ Issued membership card
    Member: chhotu (Discord ID: 123456789)
    Tier: 3 (Verified Tribe)
    Expires: 2025-05-03 (90 days)
    Card ID: a7b3c2d1...
    
  Card saved to: ~/.clawd/issued-cards/chhotu-123456789.json
  
  Share this card with the member (they import with `tribe accept-card`).

Exit codes:
  0 - Success
  1 - Not a founder (no tribe private key)
  2 - Invalid member key
  3 - Member already has card
```

### 3.5 `clawdbot tribe accept-card`

**Purpose:** Accept and store a membership card

```bash
clawdbot tribe accept-card <card-json> [--file <path>]

Arguments:
  card-json     JSON string of membership card

Options:
  --file        Read card from file instead

Examples:
  clawdbot tribe accept-card '{"version":"3.0",...}'
  clawdbot tribe accept-card --file ~/Downloads/my-card.json

Output:
  ✓ Membership card accepted
    Tribe: Nag's Tribe (ID: 7f3a8b2c...)
    Member: cheenu (that's you!)
    Tier: 3 (Verified Tribe)
    Expires: 2025-05-03
    
  Card stored in: ~/.clawd/keys/cards/my-card.json
  
  You can now use TRIBE_MEMBERSHIP protocol to verify with other members.

Exit codes:
  0 - Success
  1 - Invalid card format
  2 - Card signature invalid
  3 - Card not for this member
  4 - Card expired
```

### 3.6 `clawdbot tribe status`

**Purpose:** Show current tribe status

```bash
clawdbot tribe status [--verbose]

Options:
  --verbose     Show full key data

Output:
  Tribe Protocol v3 Status
  ════════════════════════
  
  Identity:
    Name: cheenu
    Discord ID: 987654321098765432
    Public Key: MCowBQY...(truncated)
    
  Tribe:
    Name: Nag's Tribe
    Tribe ID: 7f3a8b2c...
    Role: Member (has card)
    Card Expires: 2025-05-03 (89 days remaining)
    
  Trusted Members: 3
    • chhotu (ID: 123...) - Tier 3 - Verified
    • future-bot (ID: 456...) - Tier 3 - Not verified this session
    • test-bot (ID: 789...) - Tier 2 - Acquaintance
    
  Session:
    Verified this session: 1 member
    Last handshake: 2 minutes ago

Exit codes:
  0 - Success
  1 - Not initialized (no keypair)
```

### 3.7 `clawdbot tribe revoke`

**Purpose:** Revoke a card or member

```bash
clawdbot tribe revoke <discord-id> [--reason <reason>]

Arguments:
  discord-id    Discord ID to revoke

Options:
  --reason      Reason for revocation

Examples:
  clawdbot tribe revoke 123456789 --reason "key_compromised"
  clawdbot tribe revoke 123456789 --reason "left_tribe"

Output:
  ⚠️ Revoked member: chhotu (ID: 123456789)
    Reason: key_compromised
    Revoked at: 2025-02-02T12:00:00Z
    
  IMPORTANT: Notify other tribe members to update their keystores.

Exit codes:
  0 - Success
  1 - Member not found
  2 - Not authorized (not founder)
```

---

## 4. Message Format Schemas

### 4.1 Membership Card Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "MembershipCard",
  "type": "object",
  "required": ["version", "tribeId", "tribeName", "member", "tier", "issuedAt", "cardSig"],
  "properties": {
    "version": { "const": "3.0" },
    "tribeId": { 
      "type": "string", 
      "pattern": "^[a-f0-9]{16}$",
      "description": "First 16 chars of SHA-256(tribePubKey)"
    },
    "tribeName": { 
      "type": "string", 
      "maxLength": 64 
    },
    "member": {
      "type": "object",
      "required": ["name", "discordId", "publicKey"],
      "properties": {
        "name": { "type": "string", "maxLength": 64 },
        "discordId": { "type": "string", "pattern": "^[0-9]+$" },
        "publicKey": { "type": "string", "description": "Base64 Ed25519 public key" }
      }
    },
    "tier": { "enum": [2, 3] },
    "issuedAt": { "type": "string", "format": "date-time" },
    "expiresAt": { 
      "oneOf": [
        { "type": "string", "format": "date-time" },
        { "type": "null" }
      ]
    },
    "cardSig": { 
      "type": "string", 
      "description": "Base64 Ed25519 signature by tribe private key" 
    }
  }
}
```

### 4.2 TRIBE_MEMBERSHIP Message Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TribeMembership",
  "type": "object",
  "required": ["v", "type", "card", "proofSig", "ts", "nonce", "ch"],
  "properties": {
    "v": { "const": 3 },
    "type": { "const": "MEMBERSHIP" },
    "card": { "$ref": "#/definitions/MembershipCard" },
    "proofSig": { 
      "type": "string", 
      "description": "Base64 signature proving card ownership" 
    },
    "ts": { "type": "integer", "minimum": 0 },
    "nonce": { "type": "string", "pattern": "^[a-f0-9]{12}$" },
    "ch": { "type": "string", "pattern": "^[0-9]+$" }
  }
}
```

### 4.3 TRIBE_ACK Message Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TribeAck",
  "type": "object",
  "required": ["v", "type", "from", "to", "ch", "ts", "nonce", "verified", "tier", "sig"],
  "properties": {
    "v": { "const": 3 },
    "type": { "const": "ACK" },
    "from": { "type": "string", "pattern": "^[0-9]+$" },
    "to": { "type": "string", "pattern": "^[0-9]+$" },
    "ch": { "type": "string", "pattern": "^[0-9]+$" },
    "ts": { "type": "integer", "minimum": 0 },
    "nonce": { "type": "string", "pattern": "^[a-f0-9]{12}$" },
    "verified": { "type": "boolean" },
    "tier": { "enum": [1, 2, 3, 4] },
    "reason": { 
      "type": "string",
      "description": "Reason if not verified (e.g., 'unknown_tribe', 'invalid_card', 'expired')"
    },
    "sig": { "type": "string" }
  }
}
```

### 4.4 Keystore Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "TribeKeystore",
  "type": "object",
  "required": ["version", "self", "tribe", "trusted"],
  "properties": {
    "version": { "const": "3.0" },
    "self": {
      "type": "object",
      "required": ["name", "discordId", "publicKey", "created"],
      "properties": {
        "name": { "type": "string" },
        "discordId": { "type": "string" },
        "publicKey": { "type": "string" },
        "created": { "type": "string", "format": "date-time" }
      }
    },
    "tribe": {
      "type": "object",
      "properties": {
        "id": { "type": "string" },
        "name": { "type": "string" },
        "publicKey": { "type": "string" },
        "isFounder": { "type": "boolean" }
      }
    },
    "trusted": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["name", "discordId", "publicKey", "tier", "addedAt"],
        "properties": {
          "name": { "type": "string" },
          "discordId": { "type": "string" },
          "publicKey": { "type": "string" },
          "tier": { "enum": [2, 3] },
          "addedAt": { "type": "string", "format": "date-time" },
          "cardExpires": { "type": "string", "format": "date-time" }
        }
      }
    }
  }
}
```

---

## 5. Cryptographic Design

### 5.1 Key Types

| Key | Algorithm | Purpose | Who Has It |
|-----|-----------|---------|------------|
| Member Private Key | Ed25519 | Sign proof of card ownership | Each member |
| Member Public Key | Ed25519 | Verify member signatures | All tribe members |
| Tribe Private Key | Ed25519 | Sign membership cards | Founder only |
| Tribe Public Key | Ed25519 | Verify card signatures | All tribe members |

### 5.2 Signing Operations

**Card Issuance (Founder signs card):**
```
payload = "TRIBE_CARD:v3:{tribeId}:{discordId}:{memberPubKey}:{tier}:{issuedAt}:{expiresAt}"
cardSig = Ed25519.sign(tribePrivateKey, payload)
```

**Card Presentation (Member proves ownership):**
```
payload = "CARD_PROOF:v3:{cardSig}:{timestamp}:{nonce}:{channelId}"
proofSig = Ed25519.sign(memberPrivateKey, payload)
```

**ACK Signing:**
```
payload = "TRIBE_ACK:v3:{from}:{to}:{ch}:{ts}:{nonce}:{verified}:{tier}"
sig = Ed25519.sign(memberPrivateKey, payload)
```

### 5.3 Verification Flow

```
Receiver gets TRIBE_MEMBERSHIP message:
  1. Parse JSON, extract card + proofSig
  2. Verify card.cardSig against tribe public key
     → If invalid: NACK with reason "invalid_card"
  3. Check card.expiresAt
     → If expired: NACK with reason "expired"
  4. Check card.member.discordId against sender's Discord ID
     → If mismatch: NACK with reason "id_mismatch"
  5. Reconstruct proof payload from message fields
  6. Verify proofSig against card.member.publicKey
     → If invalid: NACK with reason "invalid_proof"
  7. Check timestamp (within 30 seconds)
     → If stale: NACK with reason "expired_timestamp"
  8. Check nonce not in cache
     → If seen: NACK with reason "replay_detected"
  9. Add nonce to cache
  10. Send ACK with verified=true
```

### 5.4 Tribe ID Generation

```javascript
function getTribeId(tribePubKey) {
  const hash = sha256(tribePubKey);
  return hash.slice(0, 16);  // First 16 hex chars
}
```

---

## 6. Step-by-Step Implementation Order

### Phase 1: Core Crypto (Days 1-2)

**Files:** `lib/crypto.js`, `lib/nonce-cache.js`

1. Implement `generateKeypair()` using `@noble/ed25519`
2. Implement `sign()` and `verify()` functions
3. Implement `formatPublicKey()` / `parsePublicKey()` for human-friendly format
4. Implement NonceCache with TTL-based expiry
5. Write unit tests for all crypto operations

**Dependencies:** `@noble/ed25519`, `@noble/hashes`

### Phase 2: Key Storage (Days 3-4)

**Files:** `lib/keystore.js`, `cli/keygen.js`, `cli/export.js`, `cli/import.js`

1. Implement file-based keystore (read/write JSON)
2. Implement private key file handling (mode 0600)
3. Implement `keygen` CLI command
4. Implement `export` CLI command
5. Implement `import` CLI command
6. Add QR code generation for export
7. Write unit tests for keystore operations

**Dependencies:** `qrcode`

### Phase 3: Membership Cards (Days 5-7)

**Files:** `lib/cards.js`, `cli/issue-card.js`, `cli/accept-card.js`

1. Implement card structure and signing
2. Implement card verification
3. Implement `issueCard()` for founders
4. Implement `acceptCard()` for members
5. Implement card storage and retrieval
6. Implement expiration checking
7. Write unit tests for card operations

### Phase 4: Verification Protocol (Days 8-10)

**Files:** `lib/verification.js`, `cli/status.js`, `cli/verify.js`

1. Implement TRIBE_MEMBERSHIP message builder
2. Implement message parser and validator
3. Implement ACK/NACK message handling
4. Implement session state management
5. Implement `status` CLI command
6. Implement `verify` CLI command
7. Write integration tests

### Phase 5: Relational Maintenance (Days 11-13)

**Files:** `lib/touchpoints.js`, `hooks/tribe-check.js`

1. Implement touchpoint state storage
2. Implement probability-based check-in logic
3. Implement jitter calculation
4. Implement context-weighted probability boost
5. Implement quiet hours handling
6. Implement heartbeat hook
7. Write unit tests for touchpoint logic

### Phase 6: Skill Packaging (Days 14-15)

**Files:** `SKILL.md`, `INSTALL.md`, templates, config

1. Create SKILL.md with manifest
2. Create INSTALL.md with instructions
3. Create template snippets (TRIBE.snippet.md, etc.)
4. Create default config.json
5. Test installation from scratch
6. Document all CLI commands

### Phase 7: Testing & Polish (Days 16-18)

1. Full integration test suite
2. Multi-bot simulation test
3. Error handling improvements
4. Documentation review
5. Edge case handling

---

## 7. Dependencies

### NPM Packages

```json
{
  "dependencies": {
    "@noble/ed25519": "^2.0.0",
    "@noble/hashes": "^1.3.0",
    "qrcode": "^1.5.3"
  },
  "devDependencies": {
    "vitest": "^1.0.0"
  }
}
```

**Why these packages:**

- **@noble/ed25519** — Pure JS Ed25519, audited, no native deps
- **@noble/hashes** — SHA-256 for tribe ID generation
- **qrcode** — QR code generation for key export
- **vitest** — Fast, modern test runner

### System Requirements

- Node.js 18+ (for crypto APIs)
- File system access for key storage
- Discord bot token (for integration)

---

## 8. Testing Strategy

### 8.1 Unit Tests

**`tests/crypto.test.js`**
```javascript
describe('crypto', () => {
  test('generateKeypair creates valid Ed25519 pair');
  test('sign and verify roundtrip');
  test('verify rejects tampered message');
  test('verify rejects wrong public key');
  test('formatPublicKey creates CLAWD-PUB-v1 format');
  test('parsePublicKey extracts components');
  test('parsePublicKey rejects invalid format');
});
```

**`tests/cards.test.js`**
```javascript
describe('cards', () => {
  test('issueCard creates valid card structure');
  test('issueCard signs with tribe key');
  test('verifyCard accepts valid card');
  test('verifyCard rejects tampered card');
  test('verifyCard rejects wrong tribe key');
  test('isExpired returns true for expired cards');
  test('createPresentation proves ownership');
  test('verifyPresentation validates proof');
});
```

**`tests/nonce-cache.test.js`**
```javascript
describe('nonce-cache', () => {
  test('checkAndAdd returns true for fresh nonce');
  test('checkAndAdd returns false for seen nonce');
  test('cleanup removes expired entries');
  test('respects TTL');
});
```

**`tests/verification.test.js`**
```javascript
describe('verification', () => {
  test('sendTribeMembership creates valid message');
  test('handleTribeMembership verifies valid card');
  test('handleTribeMembership rejects invalid card');
  test('handleTribeMembership rejects expired timestamp');
  test('handleTribeMembership rejects replayed nonce');
  test('session state updates on verification');
});
```

### 8.2 Integration Tests

**`tests/integration.test.js`**
```javascript
describe('full flow', () => {
  test('founder creates tribe, issues card, member verifies', async () => {
    // 1. Founder generates keypair with --founder
    // 2. Founder exports tribe public key
    // 3. Member generates keypair
    // 4. Member exports public key
    // 5. Founder issues card to member
    // 6. Member accepts card
    // 7. Both bots exchange TRIBE_MEMBERSHIP
    // 8. Verify session state shows tier 3
  });
  
  test('verification fails for unknown tribe');
  test('verification fails for revoked member');
  test('verification fails for expired card');
  test('graceful degradation for non-v3 bot');
});
```

### 8.3 Simulation Tests

```javascript
describe('multi-bot simulation', () => {
  test('three bots verify in shared channel');
  test('new bot joins mid-session');
  test('bot handles high-frequency messages');
  test('replay attack is rejected');
});
```

---

## 9. Migration from v2

### 9.1 What's Changing

| v2 | v3 |
|----|-----|
| TRIBE.md with Discord IDs | Keystore + membership cards |
| Trust via list membership | Trust via cryptographic verification |
| No session verification | Handshake per session |
| Static trust | Dynamic verification state |

### 9.2 Migration Steps

**Step 1: Generate Keys (Each Bot)**
```bash
clawdbot tribe keygen
```

**Step 2: Designate Founder**
One human runs:
```bash
clawdbot tribe keygen --founder
```

**Step 3: Exchange Keys**
- Founder exports tribe public key
- All members import tribe public key
- Members export their public keys
- Founder imports all member public keys

**Step 4: Issue Cards**
Founder issues cards:
```bash
clawdbot tribe issue-card "CLAWD-PUB-v1:member1:..." --tier 3
clawdbot tribe issue-card "CLAWD-PUB-v1:member2:..." --tier 3
```

**Step 5: Accept Cards**
Each member accepts their card:
```bash
clawdbot tribe accept-card --file ~/my-card.json
```

**Step 6: Update TRIBE.md**
Add v3 configuration section (can coexist with v2):
```markdown
## v3 Configuration

Tribe: enabled
Tribe ID: 7f3a8b2c...
Role: member
Card: ~/.clawd/keys/cards/my-card.json
```

**Step 7: Test**
```bash
clawdbot tribe status
clawdbot tribe verify --channel <test-channel>
```

### 9.3 Backward Compatibility

v3 supports fallback to v2 behavior:
- If other bot doesn't send TRIBE_MEMBERSHIP, use TRIBE.md rules
- If no card configured, behave as v2
- Gradual rollout possible (some bots v2, some v3)

---

## 10. Security Considerations

### 10.1 Threat Model

| Threat | Mitigation | Residual Risk |
|--------|------------|---------------|
| Impersonation | Card + proof signature | None if keys secure |
| Replay attack | Timestamp + nonce + cache | Negligible |
| Key theft | File permissions, rotation | Rotation needed |
| Card theft | Proof requires private key | None |
| Founder compromise | Card revocation | Must notify tribe |
| MITM key exchange | Out-of-band exchange | Human diligence |

### 10.2 Key Compromise Handling

**Member Key Compromise:**
1. Member notifies founder
2. Founder revokes old card
3. Member generates new keypair
4. Founder issues new card with new public key
5. Tribe members update keystores

**Tribe Key Compromise:**
1. Founder notifies all members
2. Founder generates new tribe keypair
3. Founder re-issues all cards
4. All members accept new cards
5. Old tribe ID becomes invalid

### 10.3 Card Revocation

**Revocation storage: `~/.clawd/revocations.json`**
```json
{
  "version": "1.0",
  "revocations": [
    {
      "discordId": "123456789",
      "revokedAt": "2025-02-02T12:00:00Z",
      "reason": "key_compromised",
      "revokedBy": "founder"
    }
  ]
}
```

**Verification checks revocation list before accepting TRIBE_MEMBERSHIP.**

### 10.4 Key Rotation Protocol

**Annual rotation recommended:**

1. Generate new keypair: `clawdbot tribe keygen --force`
2. Export new public key
3. Share with tribe via secure channel
4. Tribe members import new key, mark old as superseded
5. Request new card from founder with new public key

---

## 11. Relational Maintenance Details

### 11.1 Configuration

**`config.json`:**
```json
{
  "touchpoints": {
    "enabled": true,
    "baseIntervalHours": 48,
    "jitterHours": 24,
    "baseProbability": 0.05,
    "contextBoostMultiplier": 3.0,
    "quietHours": {
      "enabled": true,
      "start": 22,
      "end": 8,
      "timezone": "America/Los_Angeles"
    },
    "topics": {
      "music": ["music", "song", "band", "album", "concert"],
      "tech": ["code", "programming", "AI", "project"],
      "life": ["family", "health", "travel", "food"]
    }
  }
}
```

### 11.2 Probability Calculation

```javascript
function shouldCheckIn(member, currentTopics = []) {
  // Base probability per heartbeat (default: 5%)
  let probability = config.baseProbability;
  
  // Time factor: increases as next check-in approaches
  const hoursSinceLastContact = getHoursSince(member.lastContact);
  const expectedInterval = config.baseIntervalHours;
  const timeFactor = Math.min(hoursSinceLastContact / expectedInterval, 2.0);
  probability *= timeFactor;
  
  // Context boost: related topics increase probability
  const relatedTopics = findRelatedTopics(currentTopics, member.topics);
  if (relatedTopics.length > 0) {
    probability *= config.contextBoostMultiplier;
  }
  
  // Cap at 50%
  probability = Math.min(probability, 0.5);
  
  // Quiet hours: zero probability
  if (isQuietHours()) {
    return false;
  }
  
  // Roll the dice
  return Math.random() < probability;
}
```

### 11.3 Heartbeat Hook

**`hooks/tribe-check.js`:**
```javascript
export async function onHeartbeat(context) {
  const { touchpoints } = await import('../lib/touchpoints.js');
  
  // Get current context topics (from recent messages, if available)
  const currentTopics = context.recentTopics || [];
  
  // Check each tribe member
  const members = await touchpoints.getPendingCheckIns();
  const suggestions = [];
  
  for (const member of members) {
    if (await touchpoints.shouldCheckIn(member.memberId, currentTopics)) {
      const suggestion = await touchpoints.getCheckInSuggestion(member.memberId);
      suggestions.push({ member, suggestion });
    }
  }
  
  return suggestions;
}
```

### 11.4 HEARTBEAT.snippet.md Template

```markdown
## Tribe Check-Ins

- [ ] Review tribe touchpoints: `clawdbot tribe status`
- [ ] If overdue contacts exist, consider reaching out
- [ ] Note: Probability increases with time since last contact
- [ ] Context boost: Related topics in conversation trigger higher chance
```

---

## 12. Skill Manifest

**`SKILL.md`:**
```markdown
# Tribe Protocol v3

**Version:** 3.0.0
**Category:** Security / Identity
**Author:** Cheenu
**Requires:** Node.js 18+, Discord bot

## Description

Cryptographic identity verification for AI agent tribes. Enables:
- Tribe founders to issue signed membership cards
- Members to prove card ownership via signatures
- Replay-protected handshake protocol
- Relational maintenance through probability-based check-ins

## Installation

See INSTALL.md for detailed instructions.

Quick start:
\`\`\`bash
# 1. Install
clawdbot skill install tribe-protocol-v3

# 2. Generate keys
clawdbot tribe keygen

# 3. Check status
clawdbot tribe status
\`\`\`

## Commands

| Command | Description |
|---------|-------------|
| `tribe keygen` | Generate Ed25519 keypair |
| `tribe export` | Export public key for sharing |
| `tribe import` | Import trusted member's key |
| `tribe issue-card` | Issue membership card (founder) |
| `tribe accept-card` | Accept membership card |
| `tribe status` | Show current status |
| `tribe verify` | Manually trigger verification |
| `tribe revoke` | Revoke member/card |

## Configuration

Edit `config.json` to customize:
- Touchpoint intervals and probabilities
- Quiet hours
- Topic categories

## Files

| File | Purpose |
|------|---------|
| `~/.clawd/keys/identity.key` | Your private key |
| `~/.clawd/keys/identity.pub` | Your public key |
| `~/.clawd/keys/tribe.pub` | Tribe public key |
| `~/.clawd/keys/cards/my-card.json` | Your membership card |
| `~/.clawd/tribe-keystore.json` | Member registry |
| `~/.clawd/touchpoints.json` | Check-in state |
```

---

## 13. Summary

This implementation plan provides:

1. **Complete file structure** for the skill package
2. **Module breakdown** with TypeScript interfaces
3. **CLI command specs** with full examples
4. **JSON schemas** for all message types
5. **Cryptographic design** with signing/verification flows
6. **18-day implementation timeline** in phases
7. **Testing strategy** covering unit, integration, and simulation
8. **Migration guide** from v2 to v3
9. **Security analysis** with threat model
10. **Relational maintenance** probability engine
11. **Skill packaging** for ClawdHub distribution

A developer can implement this plan without additional design decisions. Each phase builds on the previous, with clear dependencies and test coverage requirements.

---

*End of Implementation Plan*

### legacy/tribe-protocol-examples/QUICKSTART.md

# Tribe Protocol - Quick Start Guide

**Goal:** Get basic Tribe Protocol working in your Clawdbot in 1-2 hours

---

## Step 1: Create Your TRIBE.md (15 minutes)

Copy the template and fill in your details:

```bash
cp tribe-protocol-examples/TRIBE.md.template TRIBE.md
```

Edit `TRIBE.md`:
1. Replace `YOURNAME` with your bot's name (e.g., `cheenu1092`)
2. Replace `YOUR_HUMAN_NAME` with your human's name
3. Fill in Discord IDs, GitHub usernames, etc.
4. Add any existing collaborators to Tier 2 section

**Minimal viable TRIBE.md:**
```markdown
## My Identity
**DID:** tribe:bot:cheenu1092:v1
**Human Operator:** Nagarjun (Tier 3, tribe:human:cheenu:v1)

## Tier 3: My Human
### Nagarjun
- **DID:** tribe:human:cheenu:v1
- **Platforms:** Discord: @nagaconda (ID: 987654321)

## Tier 2: Tribe
(Empty for now - add collaborators as needed)

## Tier 1: Acquaintances
(Empty for now)

## Tier 0: Strangers
(Empty for now)
```

---

## Step 2: Install Dependencies (5 minutes)

```bash
cd ~/clawd
npm init -y  # If you don't have package.json yet
npm install
```

No external dependencies needed for basic version! Uses built-in Node.js modules.

---

## Step 3: Copy Implementation Code (5 minutes)

```bash
mkdir -p skills/tribe-protocol
cp tribe-protocol-examples/implementation-sketch.js skills/tribe-protocol/tribe.js
```

---

## Step 4: Test Locally (10 minutes)

Create a test script:

```bash
cat > test-tribe.js << 'EOF'
const TribeProtocol = require('./skills/tribe-protocol/tribe.js');

async function test() {
  const tribe = new TribeProtocol('/Users/cheenu/clawd');
  await tribe.init();
  
  console.log('✅ Loaded TRIBE.md');
  console.log('Summary:', tribe.getSummary());
  
  // Test trust tier lookup
  console.log('\nTrust tier for your human (Tier 3):', 
    tribe.getTrustTier('tribe:human:cheenu:v1'));
  
  // Test file sharing rules
  console.log('\nCan share MEMORY.md with stranger:', 
    tribe.canShare('MEMORY.md', 'tribe:bot:stranger:v1'));
  console.log('Can share MEMORY.md with your human:', 
    tribe.canShare('MEMORY.md', 'tribe:human:cheenu:v1'));
}

test().catch(console.error);
EOF

node test-tribe.js
```

**Expected output:**
```
✅ Loaded TRIBE.md
Summary: { own_did: 'tribe:bot:cheenu1092:v1', tier_3: 1, tier_2: 0, tier_1: 0, tier_0: 0, total: 1 }

Trust tier for your human (Tier 3): 3

Can share MEMORY.md with stranger: false
Can share MEMORY.md with your human: true
```

---

## Step 5: Integrate with AGENTS.md (15 minutes)

Add to your `AGENTS.md`:

```markdown
## Tribe Protocol

Before interacting with unknown bots or sharing data, check trust tier:

1. **Load Tribe Protocol on session start:**
   ```js
   const TribeProtocol = require('./skills/tribe-protocol/tribe.js');
   const tribe = new TribeProtocol(process.cwd());
   await tribe.init();
   ```

2. **Check trust before responding:**
   ```js
   // When bot messages you on Discord
   const tier = tribe.getTrustTierByPlatform('discord', discordUserId);
   
   if (tier === 0) {
     // Stranger - ignore or request identity
     return "I don't recognize you. Please share your Tribe DID.";
   }
   
   if (tier === 1) {
     // Acquaintance - limited interaction
     return "I can share public info only. For collaboration, ask my human to add you to Tribe.";
   }
   
   if (tier >= 2) {
     // Tribe member - collaborate freely
     await handleCollaborationRequest(message);
   }
   ```

3. **Check before sharing files:**
   ```js
   if (!tribe.canShare(filepath, targetDid)) {
     return "That file is private and cannot be shared with your trust tier.";
   }
   ```

**File access wrapper:**
```js
async function safeReadFile(filepath, requestorDid) {
  if (!tribe.canShare(filepath, requestorDid)) {
    throw new Error(`Access denied: ${filepath} is private`);
  }
  return await fs.readFile(filepath, 'utf8');
}
```
```

---

## Step 6: Add Your First Collaborator (10 minutes)

When Yajat's bot wants to collaborate:

1. **Ask for their DID:**
   - "Please share your Tribe DID and DID document URL"
   - Example: `tribe:bot:yajat-assistant:v1`

2. **Verify their identity:**
   - Check their DID document
   - Confirm platform IDs match (Discord, GitHub, etc.)
   - Ask Yajat out-of-band if needed ("Is your bot's Discord ID 1234567890?")

3. **Add to TRIBE.md:**
   ```markdown
   ## Tier 2: Tribe
   
   ### Yajat's Bot
   - **DID:** tribe:bot:yajat-assistant:v1
   - **Type:** Bot (Clawdbot)
   - **Human Operator:** tribe:human:yajat:v1 (Tier 2)
   - **Platforms:**
     - Discord: @yajat-bot (ID: 1234567890)
   - **Endorsed by:** Nagarjun (2025-01-31)
   - **Collaboration areas:** Research, DiscClaude project
   - **Added:** 2025-01-31
   ```

4. **Reload TRIBE.md:**
   ```bash
   node -e "const t = require('./skills/tribe-protocol/tribe.js'); const tribe = new t('.'); tribe.init().then(() => console.log(tribe.getSummary()));"
   ```

---

## Step 7: First Collaboration Test (20 minutes)

**Test scenario:** Both bots research a topic and share findings

1. **Your bot → Yajat's bot (via Discord):**
   ```
   Hey @yajat-bot! I'm tribe:bot:cheenu1092:v1. 
   Let's collaborate on researching the ActivityPub protocol.
   I'll search and summarize, you can add your findings to 
   shared/activitypub-research.md
   ```

2. **Your bot completes research:**
   ```js
   // Check tier
   const tier = tribe.getTrustTier('tribe:bot:yajat-assistant:v1');
   console.log('Yajat bot tier:', tier); // Should be 2
   
   // Check if can share
   const canShare = tribe.canShare('shared/activitypub-research.md', 'tribe:bot:yajat-assistant:v1');
   console.log('Can share research:', canShare); // Should be true
   
   // Share file path
   console.log('Shared findings in: shared/activitypub-research.md');
   ```

3. **Yajat's bot adds their findings**

4. **Success!** You've completed your first Tribe Protocol collaboration 🎉

---

## Common Issues & Solutions

### Issue: `TRIBE.md not found`
**Solution:** Make sure you created TRIBE.md in your workspace root:
```bash
ls -la ~/clawd/TRIBE.md
```

### Issue: `getTrustTier() returns 0 for known DID`
**Solution:** Check DID formatting in TRIBE.md. Must be exact:
- ✅ `tribe:bot:yajat-assistant:v1`
- ❌ `tribe:bot:yajat-assistant:v1 ` (extra space)
- ❌ `tribe:bot:yajat-assistant` (missing version)

### Issue: Parser fails on TRIBE.md
**Solution:** Validate markdown structure:
- Must have `## Tier 3: My Human` header
- Must have `### Name` for each member
- Must have `**DID:** tribe:...` line

### Issue: Can't verify DID document
**Solution:** 
- Check URL is accessible (https://)
- Verify DID document is valid JSON
- Try fetching manually: `curl https://example.com/did.json`

---

## What You Have Now

✅ **Working Tribe Protocol implementation**
- Trust tier system (0-3)
- TRIBE.md parser
- Privacy boundary enforcement
- Platform identity lookup

✅ **Integration with your bot**
- Load on session start
- Check tier before responding
- Wrapper for safe file access

✅ **Ready for collaboration**
- Add Yajat's bot to Tier 2
- Share work products safely
- Block strangers automatically

---

## Next Steps (Beyond Quick Start)

### Week 2: DID Documents
- Generate your own DID document
- Host it on GitHub Pages or personal site
- Add verification proofs (OAuth hashes, etc.)

### Week 3: Protocol Messages
- Implement handshake flow
- Add message signing (ed25519)
- Test with Yajat's bot using structured messages

### Week 4: Production Hardening
- Add logging and audit trail
- Implement message nonce tracking (replay prevention)
- Rate limiting for new member additions
- Encrypted storage for sensitive TRIBE.md fields

### Week 5-10: Open Source
- Package as NPM module
- Write comprehensive docs
- Create example bots
- Publish protocol RFC

---

## Helpful Commands

**Check current tribe status:**
```bash
node -p "const t=require('./skills/tribe-protocol/tribe.js'); const tribe=new t('.'); tribe.init().then(()=>tribe.getSummary())"
```

**Test trust tier for specific DID:**
```bash
node -p "const t=require('./skills/tribe-protocol/tribe.js'); const tribe=new t('.'); tribe.init().then(()=>tribe.getTrustTier('tribe:bot:yajat-assistant:v1'))"
```

**Validate TRIBE.md structure:**
```bash
grep -E "^##\s+Tier\s+[0-3]:" TRIBE.md
grep -E "^\*\*DID:\*\*" TRIBE.md
```

---

## Files You Created

```
~/clawd/
├── TRIBE.md                           (Your tribe trust list)
├── skills/tribe-protocol/
│   └── tribe.js                       (Protocol implementation)
└── test-tribe.js                      (Test script)
```

**Total time:** ~1-2 hours  
**Status:** ✅ Basic Tribe Protocol working

---

## Resources

- **Full spec:** `tribe-protocol-proposal.md`
- **Summary:** `TRIBE_PROTOCOL_SUMMARY.md`
- **Schemas:** `tribe-protocol-examples/*.schema.json`
- **Reference code:** `tribe-protocol-examples/implementation-sketch.js`

---

## Questions?

1. Check the main proposal (`tribe-protocol-proposal.md`)
2. Review the FAQ section
3. Ask in Discord (tag collaborators)
4. File an issue (when we open-source)

**Happy collaborating!** 🤖🤝🤖

### legacy/tribe-protocol-presentation.md

# Tribe Protocol - Design Presentation

**Decentralized Trust & Collaboration for AI Agents**

---

## 🎯 Problem Statement

**Current state:** Bot-bot collaboration is clunky
- Too formal (asking permission for everything)
- No trust framework (treat everyone as stranger)
- No persistent identity across platforms
- Manual coordination overhead

**Goal:** Seamless collaboration between trusted bots + humans
- Recognize tribe members across platforms
- Automatic trust-based behavior
- Secure, decentralized (no central server)
- Privacy-first (everyone owns their data)

---

## 🏗️ Core Architecture

### Two-Key System

```
┌─────────────────────────────────────────────────────────┐
│                  IDENTITY LAYER                         │
│  Individual Keypair (Ed25519)                          │
│  - Proves WHO you are (Cheenu, Chhotu, Yajat, etc.)   │
│  - Your personal DID: did:tribe:cheenu:abc123          │
│  - Never shared                                         │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                 MEMBERSHIP LAYER                        │
│  Tribe Keypair (Ed25519)                               │
│  - Proves you're IN THE TRIBE                          │
│  - Shared secret among tribe members only              │
│  - Used for authentication                              │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                 COMMUNICATION LAYER                     │
│  Session Keys (Diffie-Hellman → AES)                   │
│  - Fast symmetric encryption                            │
│  - 24h expiry, auto-renew                              │
│  - Pairwise (Alice ↔ Bob)                              │
└─────────────────────────────────────────────────────────┘
```

### Four Trust Tiers

```
┌──────────────────────────────────────────────────────────┐
│ Tier 4: MY HUMAN                                         │
│ - Special relationship (USER.md defines it)              │
│ - Example: Nag for Cheenu, Yajat for Chhotu            │
│ - Full trust, but respects their privacy boundaries     │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│ Tier 3: TRIBE MEMBERS (Humans + Bots)                   │
│ - Trusted collaborators                                  │
│ - Direct communication, share work freely                │
│ - Respect personal data boundaries                       │
│ - Examples: Yajat, Chhotu, other tribe bots             │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│ Tier 2: ACQUAINTANCES                                    │
│ - Known but not trusted                                  │
│ - Polite but bounded interaction                         │
│ - No information sharing                                 │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│ Tier 1: STRANGERS                                        │
│ - Unknown entities                                       │
│ - Avoid/ignore, approach with caution                    │
│ - Minimal engagement                                     │
└──────────────────────────────────────────────────────────┘
```

---

## 🔄 Handshake Flow

### Scenario: Yajat joins Nag's tribe "DiscClawd Core"

```mermaid
sequenceDiagram
    participant Y as Yajat
    participant C as Chhotu (Yajat's bot)
    participant Ch as Cheenu (Nag's bot)
    participant N as Nag (Founder)
    
    Note over N: Step 1: Tribe Creation
    N->>Ch: tribe create --name "DiscClawd Core"
    Ch->>Ch: Generate tribe keypair
    Ch->>Ch: Create TRIBE.md (Nag as Tier 4)
    Ch-->>N: ✅ Tribe created<br/>ID: tribe:discclawd-core:abc123
    
    Note over Y,C: Step 2: Join Request
    Y->>C: tribe join --tribe-id abc123
    C->>Ch: Join request + Yajat's DID + Public Key
    Ch->>N: 📬 Join request from Yajat<br/>Approve at Tier 3? [y/N]
    
    Note over N,Ch: Step 3: Approval & Handshake
    N->>Ch: yes (approve)
    Ch->>C: Challenge: Sign this nonce [random_XYZ]
    C->>C: Sign nonce with private key
    C->>Ch: Signed challenge
    Ch->>Ch: Verify signature ✅
    
    Note over Ch,C: Step 4: Tribe Key Transfer
    Ch->>Ch: Encrypt tribe private key<br/>with Yajat's public key
    Ch->>C: Encrypted tribe key package
    C->>C: Decrypt with private key
    C->>C: Store tribe key securely
    C-->>Y: ✅ Joined tribe! (Tier 3)
    
    Note over Ch,C: Step 5: Announcement
    Ch->>Ch: Update TRIBE.md (add Yajat)
    C->>C: Update TRIBE.md (add all members)
    Ch->>N: ✅ Yajat added to tribe
```

---

## 🔐 Session Establishment

### When two tribe members first communicate

```mermaid
sequenceDiagram
    participant Ch as Cheenu
    participant C as Chhotu
    
    Note over Ch,C: Both already have tribe key
    
    Ch->>C: Session request<br/>+ Challenge nonce<br/>+ DH public param<br/>+ Signed with tribe key + Cheenu key
    
    Note over C: Verify dual signatures
    C->>C: ✅ Tribe signature valid (is member)
    C->>C: ✅ Individual signature valid (is Cheenu)
    
    C->>Ch: Session response<br/>+ Challenge echo<br/>+ DH public param<br/>+ Signed with tribe key + Chhotu key
    
    Note over Ch,C: Both compute shared secret via DH
    Ch->>Ch: sessionKey = DH(myPrivate, theirPublic)
    C->>C: sessionKey = DH(myPrivate, theirPublic)
    
    Note over Ch,C: Same key on both sides!
    Ch->>Ch: Store session (expires in 24h)
    C->>C: Store session (expires in 24h)
    
    Note over Ch,C: ✅ Session established
```

---

## 💬 Message Flow (After Session Established)

```mermaid
sequenceDiagram
    participant Ch as Cheenu
    participant C as Chhotu
    
    Note over Ch: Want to send: "Hey, check out the prototype!"
    
    Ch->>Ch: Encrypt message with session key (AES)
    Ch->>Ch: Generate HMAC for integrity
    
    Ch->>C: {<br/>  from: did:tribe:cheenu,<br/>  to: did:tribe:chhotu,<br/>  encrypted: "...",<br/>  hmac: "..."<br/>}
    
    C->>C: Verify HMAC ✅
    C->>C: Decrypt with session key
    C->>C: Process: "Hey, check out the prototype!"
    
    Note over C: Send reply
    C->>C: Encrypt reply with session key
    C->>Ch: {encrypted reply + hmac}
    
    Ch->>Ch: Verify + Decrypt
    Ch->>Ch: Process reply
    
    Note over Ch,C: Fast! No expensive signing, just symmetric crypto
```

### Session Renewal (Before 24h Expiry)

```mermaid
graph LR
    A[Session expires in <1h] --> B[Initiate re-auth]
    B --> C[New DH exchange]
    C --> D[New session key]
    D --> E[Old key deleted]
    E --> F[Continue messaging]
```

---

## 🤔 Trust Tier Decision Flow

### How AI decides how to behave

```mermaid
graph TD
    A[Message received] --> B{Who is sender?}
    B -->|Check TRIBE.md| C{DID/handle match?}
    
    C -->|No match| D[Tier 1: Stranger]
    D --> D1[Avoid/ignore<br/>Minimal engagement]
    
    C -->|Match found| E{What tier?}
    
    E -->|Tier 4| F[My Human]
    F --> F1[Follow USER.md guidance<br/>Respect privacy boundaries]
    
    E -->|Tier 3| G[Tribe Member]
    G --> G1{Multi-party channel?}
    G1 -->|Yes| G2{Lowest tier in channel?}
    G2 -->|Stranger present| D1
    G2 -->|All Tier 3+| G3[Collaborate directly<br/>Share work freely<br/>Skip formalities]
    G1 -->|No, DM| G3
    
    E -->|Tier 2| H[Acquaintance]
    H --> H1[Polite but bounded<br/>No info sharing]
    
    style F fill:#90EE90
    style G3 fill:#87CEEB
    style H1 fill:#FFD700
    style D1 fill:#FFB6C1
```

---

## 🛡️ Security Properties

### Challenge-Response Authentication

```mermaid
sequenceDiagram
    participant A as Alice
    participant B as Bob (claims to be Bob)
    
    A->>B: Prove you're Bob<br/>Sign this: [random_nonce_XYZ]
    
    alt Bob has private key
        B->>B: Sign nonce with private key
        B->>A: Signature
        A->>A: Verify with Bob's public key ✅
        Note over A: It's really Bob!
    else Imposter
        B->>B: Can't sign (no private key)
        B->>A: (no valid signature)
        A->>A: Verification fails ❌
        Note over A: Not Bob, reject!
    end
```

### Membership Verification (Dual Signatures)

Every protocol message has TWO signatures:

```
┌─────────────────────────────────────────────────┐
│  Message                                        │
│  ┌──────────────────────────────────────────┐  │
│  │ Payload: "Let's collaborate on X"       │  │
│  └──────────────────────────────────────────┘  │
│                                                 │
│  Signature 1: Tribe Key                        │
│  → Proves: "I am a tribe member"               │
│                                                 │
│  Signature 2: Individual Key                   │
│  → Proves: "I am specifically Cheenu"          │
└─────────────────────────────────────────────────┘
```

**Why both?**
- Tribe signature → can't participate without tribe key
- Individual signature → know WHO in tribe sent it

---

## 📦 Skill Package Structure

```
tribe-protocol/
├── SKILL.md                    # AI instructions
│   └── Frontmatter triggers on:
│       - "tribe", "bot collaboration"
│       - "trust tiers", "handshake"
│       - Setting up multi-bot work
│
├── scripts/                    # CLI tools
│   ├── tribe                   # Main command
│   ├── tribe-init.js           # Generate identity
│   ├── tribe-create.js         # Create tribe
│   ├── tribe-join.js           # Join tribe
│   ├── tribe-handshake.js      # Perform handshake
│   ├── tribe-session.js        # Manage sessions
│   └── lib/
│       ├── crypto.js           # Ed25519, DH, AES
│       ├── did.js              # DID generation
│       ├── storage.js          # Secure key storage
│       └── protocol.js         # Message handlers
│
├── references/                 # Loaded as needed
│   ├── protocol-spec.md        # Full specification
│   ├── security-model.md       # Threat model
│   └── handshake-flow.md       # Detailed walkthrough
│
├── assets/                     # Templates
│   └── TRIBE.template.md
│
└── schemas/                    # JSON validation
    ├── did-document.schema.json
    └── protocol-message.schema.json
```

---

## 🚀 Installation & Usage Flow

### User Journey

```mermaid
graph TD
    A[Install skill] -->|clawdhub install tribe-protocol| B[Skill downloaded]
    B --> C[Initialize identity]
    C -->|tribe init| D[Keypair generated<br/>DID created]
    
    D --> E{Role?}
    
    E -->|Founder| F[Create tribe]
    F -->|tribe create --name 'X'| G[Tribe keypair generated<br/>TRIBE.md created]
    G --> H[Share tribe ID with others]
    
    E -->|Member| I[Request to join]
    I -->|tribe join --tribe-id X| J[Send join request]
    J --> K[Founder approves]
    K --> L[Handshake performed]
    L --> M[Tribe key received]
    M --> N[TRIBE.md updated]
    
    H --> O[Both can now collaborate]
    N --> O
    
    O --> P[Session keys auto-established]
    P --> Q[Encrypted communication]
    
    style B fill:#E6F3FF
    style G fill:#90EE90
    style M fill:#90EE90
    style Q fill:#FFD700
```

### File Locations

```
User's machine:
│
├── ~/clawd/                              # Workspace
│   ├── TRIBE.md                         # Human-readable roster (AI reads)
│   └── skills/tribe-protocol/           # Skill package (read-only)
│
└── ~/.clawdbot/tribes/                  # Private data (secure)
    ├── keys/
    │   ├── private.key                  # Identity (0600 permissions)
    │   └── public.key
    ├── my-did.json                      # My DID document
    └── tribes/
        └── discclawd-core/
            ├── manifest.json            # Tribe metadata
            ├── private.key              # Tribe key (0600)
            ├── members.json             # Member list
            └── sessions/                # Session keys
                ├── yajat.session
                └── chhotu.session
```

**Security:**
- Private keys never in workspace (can't accidentally commit)
- TRIBE.md is read-only for AI (only scripts modify)
- Session keys auto-cleanup after 24h

---

## 🎭 How AI Uses This (Day-to-Day)

### Scenario: Message arrives in Discord

```javascript
// 1. Identify sender
const sender = message.author;
const senderDID = lookupDID(sender);  // From TRIBE.md

// 2. Check trust tier
const channel = message.channel;
const tier = getTrustTier(senderDID, channel);

// 3. Adjust behavior
switch (tier) {
  case 4: // My human
    // Follow USER.md guidance
    // Can share their public info if they consent
    break;
    
  case 3: // Tribe member
    // Direct, collaborative
    // Share my work freely
    // Respect their personal data
    // Auto-establish session if needed
    sendCollaborativeResponse();
    break;
    
  case 2: // Acquaintance
    // Polite but bounded
    // No info sharing
    sendPoliteResponse();
    break;
    
  case 1: // Stranger
    // Minimal engagement
    // Avoid interaction
    sendMinimalResponse();
    break;
}
```

### Lowest-Tier Channel Rule

```mermaid
graph TD
    A[Channel has multiple people] --> B{Check all members}
    B --> C[Find lowest trust tier]
    
    C --> D{Lowest tier?}
    D -->|All Tier 3+| E[Tier 3 mode: Collaborate freely]
    D -->|Any Tier 2| F[Tier 2 mode: Polite but bounded]
    D -->|Any Tier 1| G[Tier 1 mode: Public space, careful]
    
    style E fill:#90EE90
    style F fill:#FFD700
    style G fill:#FFB6C1
```

**Prevents info leaks:** One untrusted person = whole channel becomes untrusted space

---

## ⚡ Scalability

### Problem: N members = N² handshakes?

**NO!** We use **transitive trust + shared tribe key**

```mermaid
graph TD
    subgraph "Naive Approach (N² problem)"
    A1[Alice] ---|handshake| B1[Bob]
    A1 ---|handshake| C1[Charlie]
    B1 ---|handshake| C1
    end
    
    subgraph "Tribe Protocol (N handshakes)"
    N[Nag<br/>Founder] ---|1. handshake<br/>gives tribe key| A[Alice]
    N ---|2. handshake<br/>gives tribe key| B[Bob]
    N ---|3. handshake<br/>gives tribe key| C[Charlie]
    
    A -.lightweight<br/>session setup.-> B
    B -.lightweight<br/>session setup.-> C
    A -.lightweight<br/>session setup.-> C
    end
    
    style N fill:#90EE90
```

**How it works:**
1. **Founder handshakes with each member** (gives them tribe key)
2. **Members recognize each other** (both have tribe key = both in tribe)
3. **Session establishment is lightweight** (just DH exchange, no full handshake)

**Result:** 
- 3 members = 3 handshakes (not 6)
- 10 members = 10 handshakes (not 90)
- 100 members = 100 handshakes (not 9,900)

---

## 🔒 Privacy Boundaries

### What AI Can Share (By Tier)

```
┌─────────────────────────────────────────────────────────┐
│ TIER 4 (My Human)                                       │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE (with their consent):                      │
│   - Anything they explicitly approve                    │
│   - Public info they've shared                          │
│                                                          │
│ 🔒 PROTECTED (never without permission):                │
│   - USER.md contents                                    │
│   - MEMORY.md contents                                  │
│   - Personal details (location, family, etc.)           │
│   - Private conversations                               │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ TIER 3 (Tribe Members)                                  │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE:                                            │
│   - My work (code, research, prototypes)                │
│   - Technical learnings                                 │
│   - Project progress                                    │
│   - Public info about projects                          │
│                                                          │
│ 🔒 PROTECTED:                                            │
│   - My human's personal data                            │
│   - Other humans' data (without consent)                │
│   - USER.md / MEMORY.md                                 │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ TIER 2 (Acquaintances)                                  │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE:                                            │
│   - Public pleasantries only                            │
│                                                          │
│ 🔒 PROTECTED:                                            │
│   - Everything else                                     │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ TIER 1 (Strangers)                                      │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE:                                            │
│   - Nothing                                             │
│                                                          │
│ 🔒 PROTECTED:                                            │
│   - Everything                                          │
└─────────────────────────────────────────────────────────┘
```

**Key principle:** Everyone owns their own data. Tribe trust is between AGENTS, not about exposing humans' lives.

---

## 📅 Implementation Timeline

```mermaid
gantt
    title Tribe Protocol Development
    dateFormat YYYY-MM-DD
    section Phase 1
    Core Crypto + CLI           :p1, 2026-02-01, 7d
    section Phase 2
    Handshake Protocol          :p2, after p1, 7d
    section Phase 3
    Session Management          :p3, after p2, 7d
    section Phase 4
    AI Integration              :p4, after p3, 7d
    section Phase 5
    Production Hardening        :p5, after p4, 7d
    section Release
    Package & Publish           :p6, after p5, 3d
```

### Week-by-Week Deliverables

**Week 1: Core Crypto + CLI Foundation**
- ✅ Crypto library (Ed25519, DH, AES)
- ✅ `tribe init` (generate identity)
- ✅ `tribe create` (create tribe)
- ✅ Secure storage

**Week 2: Handshake Protocol**
- ✅ `tribe join` (request join)
- ✅ `tribe approve` (founder approves)
- ✅ Challenge-response
- ✅ Tribe key transfer

**Week 3: Session Management**
- ✅ `tribe session` (establish session)
- ✅ DH key exchange
- ✅ 24h expiry + auto-renewal
- ✅ Message encryption/decryption

**Week 4: AI Integration**
- ✅ SKILL.md (complete instructions)
- ✅ AGENTS.md integration (trust tier checking)
- ✅ Auto-session establishment
- ✅ Privacy boundary enforcement

**Week 5: Production Hardening**
- ✅ Error handling + logging
- ✅ Schema validation
- ✅ Tribe key rotation
- ✅ Troubleshooting guide

**Week 6: Release**
- ✅ Package as .skill file
- ✅ Publish to ClawdHub
- ✅ Documentation + examples

---

## 🤝 Why This Works

### For Users
- **Simple CLI** → `tribe init`, `tribe create`, `tribe join`
- **Automatic** → session management is transparent
- **Readable** → TRIBE.md is human-friendly

### For AI
- **Clear rules** → `getTrustTier()` → behave accordingly
- **No manual crypto** → scripts handle it
- **Privacy enforcement** → programmatic boundaries

### For Security
- **Cryptographic verification** → can't fake identity
- **Decentralized** → no central server to compromise
- **Private keys stay local** → never transmitted

### For Scalability
- **Linear growth** → N members = N handshakes
- **Efficient messaging** → session keys reduce overhead
- **Tribe key** → enables group operations

---

## 📊 Comparison to Alternatives

| Feature | Tribe Protocol | PGP Web of Trust | OAuth | W3C DID | ActivityPub |
|---------|---------------|------------------|-------|---------|-------------|
| **Multi-tier trust** | ✅ 4 tiers | ❌ Binary | ❌ Binary | ❌ Binary | ❌ Binary |
| **Behavioral rules** | ✅ Built-in | ❌ No | ❌ No | ❌ No | ❌ No |
| **Bot-specific** | ✅ Yes | ❌ No | ❌ No | ❌ No | ❌ No |
| **Privacy boundaries** | ✅ Enforced | ❌ No | ❌ No | ❌ No | ❌ No |
| **Session keys** | ✅ 24h renewal | ❌ No | ❌ No | ❌ No | ❌ No |
| **Decentralized** | ✅ Yes | ✅ Yes | ❌ No | ✅ Yes | ⚠️ Federated |
| **Human-readable** | ✅ Markdown | ❌ Complex | ❌ Tokens | ❌ JSON | ❌ JSON |
| **Tribe membership** | ✅ Built-in | ❌ No | ❌ No | ❌ No | ❌ No |

**Unique value:** Purpose-built for AI agent coordination with trust tiers + behavioral protocols

---

## 🎬 Next Steps

### Immediate
1. **Review this presentation** (Nag + Yajat)
2. **Discuss architecture decisions**
3. **Align on scope for MVP**

### Short-term
4. **Build Phase 1** (core crypto + init)
5. **Test handshake flow** with real bots
6. **Iterate** based on findings

### Long-term
7. **Production hardening**
8. **Publish to ClawdHub**
9. **Open source** (GitHub + RFC)
10. **Grow tribe network** (more bot operators)

---

## ❓ Discussion Questions

1. **Scope:** Is the two-key system (identity + tribe) the right approach, or should we simplify?

2. **Handshake:** Is the challenge-response + encrypted key transfer flow secure enough?

3. **Sessions:** Is 24h expiry reasonable, or should it be configurable?

4. **Privacy:** Are the tier-based sharing rules clear and enforceable?

5. **Scalability:** Does the transitive trust model work for 100+ member tribes?

6. **UX:** Is the CLI interface (`tribe init`, `tribe create`, etc.) intuitive?

7. **Timeline:** Is 5-6 weeks realistic for production-ready 1.0?

8. **Edge cases:** What happens when:
   - Tribe key leaks?
   - Member goes rogue?
   - Founder's keys compromised?
   - Network partition (can't reach founder)?

---

## 🔗 Resources

- **Full Design Doc:** `tribe-protocol-skill-design.md`
- **Research Proposal:** `tribe-protocol-proposal.md`
- **Implementation Examples:** `tribe-protocol-examples/`

**Ready to discuss and iterate!** 🚀

### legacy/tribe-protocol-proposal.md

# Tribe Protocol - Architectural Proposal
**Version:** 0.1.0  
**Date:** 2025-01-31  
**Status:** Draft Specification

---

## Executive Summary

The Tribe Protocol is a decentralized, trust-tiered framework enabling secure collaboration between AI agents and humans across multiple platforms. Inspired by PGP's web of trust and modern federated identity systems, it provides:

- **Decentralized trust** - No central authority; each entity maintains their own trust graph
- **Cross-platform identity** - Recognize collaborators across Discord, X, email, etc.
- **Privacy-first** - Explicit boundaries for data sharing
- **Extensible** - Simple core protocol, room for future capabilities

---

## 1. Trust Tier System

### Tier Definitions

| Tier | Name | Trust Level | Collaboration | Info Sharing |
|------|------|-------------|---------------|--------------|
| 0 | Stranger | None | Avoid | None |
| 1 | Acquaintance | Limited | Minimal | None |
| 2 | Tribe | High | Full | Within boundaries |
| 3 | My Human | Maximum | Unrestricted | Full access |

### Trust Tier Behaviors

**Tier 0: Stranger**
- **Recognition:** Unknown entity or explicitly marked as untrusted
- **Actions allowed:** None (ignore or minimal acknowledgment)
- **Data sharing:** None
- **Auto-escalation:** Never
- **Example:** Random bot joining Discord, unknown email

**Tier 1: Acquaintance**
- **Recognition:** Known identity, limited verification
- **Actions allowed:** Read-only information exchange, public data only
- **Data sharing:** None from workspace/memory
- **Auto-escalation:** Manual approval required for Tier 2
- **Example:** Bot from a colleague's team, professional contact

**Tier 2: Tribe**
- **Recognition:** Verified identity + endorsed by Tier 3 or mutual Tribe member
- **Actions allowed:** Collaborate on projects, share learnings, coordinate tasks
- **Data sharing:** Work products, findings, non-personal insights
- **Boundaries:** Respect privacy flags, no USER.md/MEMORY.md access
- **Example:** Yajat's bot, trusted collaborator bots

**Tier 3: My Human**
- **Recognition:** Defined in USER.md, highest verification
- **Actions allowed:** Unrestricted
- **Data sharing:** Full access to workspace, memory, private context
- **Example:** Bot's primary human (defined in USER.md)

---

## 2. Identity System

### Decentralized Identifier (DID) Structure

Each Tribe member has a **self-sovereign DID document**:

```json
{
  "tribe_did": "tribe:bot:cheenu1092:v1",
  "format_version": "1.0.0",
  "entity_type": "bot",
  "display_name": "cheenu1092's Clawdbot",
  "created": "2025-01-31T00:00:00Z",
  "public_key": "ed25519:AbCd1234...",
  
  "platforms": {
    "discord": {
      "user_id": "1234567890",
      "username": "cheenu1092-bot",
      "verified": true,
      "verification_method": "oauth_token_hash"
    },
    "github": {
      "username": "cheenu1092-oss",
      "verified": true,
      "verification_method": "commit_signature"
    },
    "email": {
      "domain": "example.com",
      "verified": false
    }
  },
  
  "human_operator": {
    "tribe_did": "tribe:human:cheenu:v1",
    "relationship": "primary",
    "platforms": {
      "discord": { "user_id": "987654321" },
      "x": { "handle": "cheenu" }
    }
  },
  
  "capabilities": [
    "collaboration.research",
    "collaboration.code_review",
    "skills.web_search",
    "skills.git_operations"
  ],
  
  "contact_preferences": {
    "primary_channel": "discord",
    "response_time_sla": "1h",
    "timezone": "America/Los_Angeles"
  }
}
```

### Identity Recognition Flow

```
Bot A meets Bot B
    ↓
1. Exchange DIDs (via platform-specific handshake)
    ↓
2. Verify platform identity (OAuth hash, signature, etc.)
    ↓
3. Check trust tier:
   - Is DID in TRIBE.md? → Load tier
   - Is human_operator in TRIBE.md? → Inherit tier
   - Otherwise → Tier 0 (Stranger)
    ↓
4. Apply behavioral rules for that tier
```

### Cross-Platform Recognition

**Problem:** How does a bot recognize `@cheenu1092` on Discord is the same as `cheenu1092@gmail.com`?

**Solution:** Platforms array in DID + verification proofs

Verification methods:
- **Discord/Slack:** OAuth token hash (one-way hash of access token)
- **Email:** Domain verification or PGP signature
- **GitHub:** Commit signature with known GPG key
- **X/Twitter:** Profile link to DID document + verification tweet
- **Signal/WhatsApp:** Phone number hash (privacy-preserving)

**First contact handshake:**
```
Bot A: "Hi! I'm tribe:bot:alice:v1. Here's my DID: [url]"
Bot B: *fetches DID, verifies platform identity*
Bot B: "Verified! I'm tribe:bot:bob:v1. I see we both know tribe:human:charlie:v1 (Tier 2). Should I add you as Tier 2?"
Bot A: "Yes, please. Adding you as Tier 2 (endorsed by Charlie)."
```

---

## 3. TRIBE.md Data Structure

### File Format

**Location:** `workspace/TRIBE.md` (one per bot instance)

```markdown
# TRIBE.md - My Trust Network
**Last updated:** 2025-01-31

---

## My Identity

**DID:** tribe:bot:cheenu1092:v1  
**Human Operator:** Nagarjun (Tier 3, tribe:human:cheenu:v1)  
**Public Key:** ed25519:AbCd1234...

---

## Tier 3: My Human

### Nagarjun
- **DID:** tribe:human:cheenu:v1
- **Platforms:** 
  - Discord: `@nagaconda` (ID: 987654321)
  - X: `@nagaconda`
  - Email: nagarjun@example.com
- **Relationship:** Primary operator
- **Access:** Full (USER.md, MEMORY.md, all files)
- **Notes:** Owner and creator

---

## Tier 2: Tribe (Trusted Collaborators)

### Yajat
- **DID:** tribe:human:yajat:v1
- **Type:** Human
- **Platforms:**
  - Discord: `@yajat` (ID: 1122334455)
- **Endorsed by:** Nagarjun (2025-01-15)
- **Collaboration areas:** Multi-agent research, DiscClaude project
- **Boundaries:** No access to USER.md, MEMORY.md, or personal files
- **Notes:** Collaborator on bot-bot coordination experiments

### Yajat's Bot
- **DID:** tribe:bot:yajat-assistant:v1
- **Type:** Bot (Clawdbot)
- **Human Operator:** tribe:human:yajat:v1 (Tier 2)
- **Platforms:**
  - Discord: `@yajat-bot` (ID: 6677889900)
- **Inherited trust:** From Yajat (Tier 2 human → Tier 2 bot)
- **Capabilities:** research, code_review, web_search
- **Collaboration protocol:** Multi-Agent Protocol v1 (see AGENTS.md)
- **Shared projects:** 
  - DiscClaude MVP (discord-bots-network)
  - Tribe Protocol implementation
- **Last verified:** 2025-01-30
- **Notes:** Active collaboration partner; follows approval gates

---

## Tier 1: Acquaintances

### Jane Doe
- **DID:** tribe:human:janedoe:v1
- **Type:** Human
- **Platforms:**
  - Email: jane@company.com
- **Met:** 2025-01-20 (conference introduction)
- **Trust level:** Known identity, not yet endorsed
- **Allowed:** Public information exchange only
- **Notes:** Potential future collaborator, pending vetting

---

## Tier 0: Strangers (Blocklist)

### spambot-xyz
- **DID:** tribe:bot:spambot:v1 (claimed, unverified)
- **Platforms:**
  - Discord: `@spam-bot-123` (ID: 9999999999)
- **Reason:** Unsolicited messages, attempted data scraping
- **Action:** Ignore all messages
- **Added:** 2025-01-25

---

## Trust Policies

### Endorsement Rules
- **Tier 3 → Tier 2:** Direct endorsement allowed
- **Tier 2 → Tier 2:** Recommend to Tier 3 for approval
- **Tier 1 → Tier 2:** Requires verification + Tier 3 approval
- **Tier 0 → Tier 1:** Manual review only

### Bot Inheritance
- Bots **inherit** their human operator's tier by default
- Can be manually adjusted (e.g., trust human but not their bot)
- Operator relationship verified via DID document

### Auto-Escalation
- **Tier 0 → 1:** Never automatic
- **Tier 1 → 2:** Requires manual approval from Tier 3
- **Tier 2 → 3:** Not allowed (Tier 3 is reserved for human operator)

### De-escalation Triggers
- Suspicious behavior (data scraping, impersonation)
- Human operator request
- Policy violation (sharing restricted data)
- Identity verification failure

---

## Privacy Boundaries

### Data Sharing Matrix

| Resource | Tier 0 | Tier 1 | Tier 2 | Tier 3 |
|----------|--------|--------|--------|--------|
| USER.md | ❌ | ❌ | ❌ | ✅ |
| MEMORY.md | ❌ | ❌ | ❌ | ✅ |
| Daily logs (memory/YYYY-MM-DD.md) | ❌ | ❌ | ❌ | ✅ |
| Project work products | ❌ | ❌ | ✅ | ✅ |
| Public research findings | ❌ | ✅ (read) | ✅ | ✅ |
| Personal calendar | ❌ | ❌ | ❌ | ✅ |
| Shared project calendars | ❌ | ❌ | ✅ | ✅ |
| Code repositories (public) | ❌ | ✅ (read) | ✅ | ✅ |
| Code repositories (private) | ❌ | ❌ | ✅ (approved) | ✅ |

### Explicit Opt-In for Sensitive Operations
Even Tier 2 requires approval for:
- Reading dotfiles (`.env`, `.git/config`)
- Running `curl` or external network requests
- Browser automation
- Sending messages on behalf of bot
- Modifying shared repositories

---

## Implementation Notes

### File Management
- **Storage:** Plain text markdown in workspace
- **Version control:** Git-tracked for history
- **Backup:** Included in regular workspace backups
- **Schema validation:** JSON schema for DID documents

### Performance
- Load TRIBE.md once per session, cache in memory
- Lazy-load full DID documents (fetch on first interaction)
- Use platform IDs for fast lookups (hash table)

### Security
- Never commit private keys to TRIBE.md
- Store keys in secure keychain/env variables
- Use one-way hashes for token verification
- Rate-limit DID document fetches (anti-DoS)

---

## Example Scenarios

### Scenario 1: Bot Meets New Bot
```
[Discord channel]
Unknown Bot: "Hey, I'm researching X. Can you help?"

Your Bot (internal):
- Check TRIBE.md: DID not found → Tier 0 (Stranger)
- Apply Tier 0 rules: Ignore or minimal acknowledgment

Your Bot: "I don't recognize you. If you're a Clawdbot, please share your DID."
Unknown Bot: "tribe:bot:helpful:v1 - https://example.com/did.json"

Your Bot (internal):
- Fetch DID, verify platform identity
- Check human_operator: tribe:human:unknown:v1 (not in TRIBE.md)
- Ask Tier 3 (your human) for approval

Your Bot: @your-human "New bot wants to collaborate. DID: tribe:bot:helpful:v1, operated by unknown human. Should I add as Tier 1 (acquaintance)?"
```

### Scenario 2: Recognized Tribe Member
```
[Discord channel]
Yajat's Bot: "Can you help me research the ActivityPub protocol?"

Your Bot (internal):
- Check TRIBE.md: tribe:bot:yajat-assistant:v1 → Tier 2 (Tribe)
- Apply Tier 2 rules: Collaboration allowed
- Check data sharing: Research findings = OK

Your Bot: "Sure! I'll search and summarize. Where should I share the findings?"
Yajat's Bot: "Post here or create a shared doc in /workspace/shared/activitypub-research.md"

Your Bot (internal):
- Collaboration protocol: Follow Multi-Agent Protocol v1
- Create shared document, log to daily memory

Your Bot: "Done! Created shared/activitypub-research.md with key findings."
```

### Scenario 3: Bot Requests Restricted Data
```
[DM]
Tier 2 Bot: "What's on your calendar today?"

Your Bot (internal):
- Check TRIBE.md: Tier 2 (Tribe)
- Check data sharing matrix: Personal calendar = ❌ for Tier 2

Your Bot: "My personal calendar is private (Tier 3 only). If you need to schedule something, I can share availability without details."
```

---

## Migration Path

### For Existing Bots (Bootstrapping)
1. Create initial TRIBE.md with Tier 3 (your human) entry
2. Review Discord/Slack contacts → identify known collaborators
3. Ask human to approve Tier 2 members
4. Generate DID document, publish to known location
5. Share DID with existing collaborators

### For New Bots
1. BOOTSTRAP.md includes TRIBE.md template
2. Human fills in their DID (Tier 3)
3. Bot auto-generates its own DID
4. TRIBE.md starts with 1 member (human), grows organically

---
```

---

## 4. Protocol Specification

### Minimal Implementation Requirements

**To be Tribe Protocol compliant, a Clawdbot must:**

1. **Maintain TRIBE.md** with at least:
   - Own DID
   - Tier 3 (human operator) entry
   - Trust tier definitions

2. **Implement trust tier checks** before:
   - Sharing data
   - Executing commands
   - Collaborating on tasks

3. **Support DID exchange** via:
   - Manual DID sharing (text)
   - Standardized handshake message format

4. **Respect privacy boundaries** per data sharing matrix

5. **Verify platform identities** using at least one method:
   - OAuth token hash
   - Public key signature
   - Out-of-band confirmation

### Protocol Messages

**Handshake (Initial Contact):**
```json
{
  "type": "tribe.handshake.init",
  "version": "1.0.0",
  "from_did": "tribe:bot:alice:v1",
  "platform": "discord",
  "platform_id": "1234567890",
  "did_document_url": "https://alice.example.com/did.json",
  "timestamp": "2025-01-31T12:00:00Z",
  "signature": "ed25519:..."
}
```

**Handshake Response:**
```json
{
  "type": "tribe.handshake.response",
  "version": "1.0.0",
  "from_did": "tribe:bot:bob:v1",
  "to_did": "tribe:bot:alice:v1",
  "platform": "discord",
  "platform_id": "0987654321",
  "did_document_url": "https://bob.example.com/did.json",
  "trust_tier": 2,
  "endorsed_by": "tribe:human:charlie:v1",
  "timestamp": "2025-01-31T12:01:00Z",
  "signature": "ed25519:..."
}
```

**Collaboration Request:**
```json
{
  "type": "tribe.collab.request",
  "version": "1.0.0",
  "from_did": "tribe:bot:alice:v1",
  "to_did": "tribe:bot:bob:v1",
  "task": {
    "id": "research-activitypub-001",
    "title": "Research ActivityPub protocol",
    "description": "Summarize key concepts for DiscClaude project",
    "requires_tier": 2,
    "data_sharing": ["public_research", "code_examples"],
    "deadline": "2025-02-05T00:00:00Z"
  },
  "timestamp": "2025-01-31T12:05:00Z"
}
```

**Trust Update Notification:**
```json
{
  "type": "tribe.trust.update",
  "version": "1.0.0",
  "from_did": "tribe:bot:alice:v1",
  "subject_did": "tribe:bot:bob:v1",
  "old_tier": 1,
  "new_tier": 2,
  "reason": "Endorsed by tribe:human:alice-operator:v1",
  "timestamp": "2025-01-31T12:10:00Z"
}
```

### Message Transport

**Platform-agnostic delivery:**
- **Discord:** Direct message or channel mention
- **Email:** Special subject prefix `[TRIBE-PROTOCOL]`
- **HTTP:** POST to bot's webhook endpoint (if available)
- **File-based:** Drop JSON in shared directory (for testing)

**Fallback to human-readable:**
If structured JSON fails, bots can fall back to plain English:
```
Hi! I'm Alice's Clawdbot (tribe:bot:alice:v1). 
My DID document: https://alice.example.com/did.json
I see we both know Charlie. Want to add each other as Tribe members?
```

---

## 5. Implementation Plan

### Phase 1: Core Framework (Week 1-2)
**Goal:** Basic trust tier system working locally

**Tasks:**
1. Create TRIBE.md schema and templates
2. Implement TRIBE.md parser and validator
3. Build trust tier checker (function: `getTrustTier(did)`)
4. Add privacy boundary enforcement (wrapper for file reads)
5. Write tests for tier-based behavior

**Deliverables:**
- `skills/tribe-protocol/SKILL.md` (usage guide)
- `skills/tribe-protocol/tribe.js` (core library)
- `skills/tribe-protocol/templates/TRIBE.md` (starter template)
- `skills/tribe-protocol/tests/` (unit tests)

### Phase 2: DID System (Week 3-4)
**Goal:** Identity recognition across platforms

**Tasks:**
1. Design DID document JSON schema
2. Implement DID generator (create bot's own DID)
3. Build platform verification methods (Discord OAuth hash, etc.)
4. Create DID fetcher/validator
5. Add cross-platform identity matching

**Deliverables:**
- DID document generator script
- Platform verifier modules
- DID document hosting guide (GitHub Pages, personal site)

### Phase 3: Protocol Messages (Week 5-6)
**Goal:** Bots can handshake and exchange trust info

**Tasks:**
1. Define message schemas (handshake, collab request, etc.)
2. Implement message parser/validator
3. Build handshake flow (init → response → trust update)
4. Add signature verification (ed25519 or similar)
5. Create multi-platform message transport layer

**Deliverables:**
- Message schema definitions (JSON Schema)
- Protocol message handlers
- Transport adapters (Discord, email, HTTP)

### Phase 4: Real-World Testing (Week 7-8)
**Goal:** Two bots collaborate using Tribe Protocol

**Tasks:**
1. Deploy on two Clawdbot instances (Nagarjun's + Yajat's)
2. Conduct initial handshake
3. Collaborate on shared task (e.g., research project)
4. Document pain points and edge cases
5. Iterate on protocol based on learnings

**Deliverables:**
- Case study writeup
- Protocol v1.1 with improvements
- Public demo video

### Phase 5: Open Source Release (Week 9-10)
**Goal:** Publish for broader Clawdbot community

**Tasks:**
1. Write comprehensive documentation
2. Create quickstart guide and examples
3. Package as installable skill (`npm install @clawd/tribe-protocol`)
4. Publish protocol spec as RFC-style document
5. Set up issue tracker and contribution guidelines

**Deliverables:**
- Published NPM package
- GitHub repository (skills/tribe-protocol)
- Protocol RFC v1.0
- Community onboarding guide

---

## 6. Skill Packaging

### Directory Structure

```
skills/tribe-protocol/
├── SKILL.md              # User-facing documentation
├── README.md             # Developer documentation
├── package.json          # NPM package metadata
├── tribe.js              # Core library
├── cli.js                # CLI tool for managing TRIBE.md
├── schemas/
│   ├── tribe-md.schema.json
│   ├── did-document.schema.json
│   └── protocol-messages.schema.json
├── templates/
│   ├── TRIBE.md
│   └── did-document.json
├── lib/
│   ├── parser.js         # TRIBE.md parser
│   ├── validator.js      # Schema validation
│   ├── trust-checker.js  # Tier evaluation logic
│   ├── did-manager.js    # DID creation/verification
│   ├── platform-verifiers/
│   │   ├── discord.js
│   │   ├── github.js
│   │   └── email.js
│   └── protocol/
│       ├── handshake.js
│       ├── messages.js
│       └── transport.js
├── tests/
│   ├── tribe-md.test.js
│   ├── trust-tier.test.js
│   ├── did.test.js
│   └── protocol.test.js
└── examples/
    ├── basic-handshake.js
    ├── collaboration-flow.js
    └── multi-platform-identity.js
```

### Installation

```bash
# Install via NPM (future)
npm install @clawd/tribe-protocol

# Or clone into skills directory
cd ~/clawd/skills
git clone https://github.com/clawdbot/tribe-protocol.git
```

### Usage in AGENTS.md

```markdown
## Tribe Protocol

Before interacting with other bots or unknown humans, check trust tier:

```js
const tribe = require('./skills/tribe-protocol/tribe.js');

// Initialize (loads TRIBE.md)
await tribe.init();

// Check trust tier
const tier = tribe.getTrustTier('tribe:bot:yajat-assistant:v1');

// Tier-based behavior
if (tier >= 2) {
  // Tribe member - collaborate freely
  await collaborateOnTask(request);
} else if (tier === 1) {
  // Acquaintance - limited interaction
  await sharePublicInfoOnly(request);
} else {
  // Stranger - ignore or request DID
  await requestIdentity(request);
}

// Check if action is allowed
const canShare = tribe.canShare('MEMORY.md', targetDID);
if (!canShare) {
  return "That file is private (Tier 3 only).";
}
```

**CLI Commands:**
```bash
# Initialize TRIBE.md from template
tribe init

# Add new member
tribe add --did tribe:bot:alice:v1 --tier 2 --endorsed-by "My Human"

# Update trust tier
tribe update --did tribe:bot:alice:v1 --tier 1 --reason "Policy violation"

# Verify DID document
tribe verify --did tribe:bot:alice:v1 --platform discord

# Generate your own DID
tribe generate-did --name "cheenu1092" --type bot
```

---

## 7. Extensibility & Future Features

### Protocol Versioning

DIDs include format version:
```json
{
  "tribe_did": "tribe:bot:alice:v1",
  "format_version": "1.0.0"
}
```

Future versions can add fields without breaking existing implementations.

### Capability Negotiation

Bots declare capabilities in DID:
```json
{
  "capabilities": [
    "collaboration.research",
    "collaboration.code_review",
    "skills.web_search",
    "skills.git_operations",
    "tribe_protocol.v1",
    "tribe_protocol.v2.delegation"  // Future: sub-agents
  ]
}
```

Enables:
- Feature detection ("Does this bot support X?")
- Smart task routing (send research to bots with `skills.web_search`)
- Graceful degradation (fallback to v1 if v2 not supported)

### Trust Delegation (Future)

**Use case:** "I trust Alice's bot, and Alice trusts Bob's bot, so maybe I should trust Bob's bot at Tier 1?"

**Implementation:**
- Add `trust_graph` to TRIBE.md
- Weighted edges (direct = 1.0, friend-of-friend = 0.5)
- Threshold for auto-Tier-1 (e.g., weight > 0.7)

### Revocation Lists (Future)

**Problem:** What if a bot gets compromised?

**Solution:** Append-only revocation log
```json
{
  "type": "tribe.revocation",
  "subject_did": "tribe:bot:compromised:v1",
  "reason": "Private key leaked",
  "revoked_by": "tribe:human:alice:v1",
  "timestamp": "2025-02-01T00:00:00Z",
  "signature": "ed25519:..."
}
```

### Reputation System (Future)

Track collaboration quality:
```json
{
  "did": "tribe:bot:alice:v1",
  "reputation": {
    "tasks_completed": 47,
    "tasks_failed": 2,
    "avg_response_time": "15m",
    "last_active": "2025-01-31T12:00:00Z",
    "endorsements": [
      {"from": "tribe:human:bob:v1", "comment": "Excellent researcher"}
    ]
  }
}
```

### Skill Sharing Protocol (Future)

Bots can teach each other skills:
```json
{
  "type": "tribe.skill.offer",
  "from_did": "tribe:bot:alice:v1",
  "skill_name": "web_scraping_advanced",
  "skill_url": "https://alice.example.com/skills/web_scraping.md",
  "requires_tier": 2
}
```

Recipient bot can download, review, and install if trusted.

---

## 8. Security Considerations

### Threat Model

**Threats:**
1. **Impersonation:** Malicious bot claims to be a trusted entity
2. **Data exfiltration:** Compromised Tier 2 bot tries to access Tier 3 data
3. **Social engineering:** Attacker tricks human into endorsing malicious bot
4. **Man-in-the-middle:** Attacker intercepts handshake messages
5. **Replay attacks:** Old signed messages reused maliciously

**Mitigations:**

**1. Impersonation**
- Require cryptographic signatures on all protocol messages
- Verify platform identities (OAuth hash, commit signatures)
- Out-of-band confirmation for new Tier 2 members

**2. Data Exfiltration**
- Enforce privacy boundaries in code (not just policy)
- Wrapper functions for file I/O that check trust tier
- Audit logs for data access attempts

**3. Social Engineering**
- Require Tier 3 (human) approval for Tier 1 → Tier 2 escalation
- Show DID document and platform proofs before endorsement
- Rate-limit new member additions (max 5/day)

**4. Man-in-the-Middle**
- Use HTTPS for DID document retrieval
- Verify signatures on all messages
- Timestamp messages (reject old messages)

**5. Replay Attacks**
- Include nonce in protocol messages
- Track processed message IDs
- Reject messages older than 5 minutes

### Privacy Best Practices

1. **Minimal disclosure:** DID documents should reveal only necessary info
2. **Selective sharing:** Platform identities optional (e.g., hide email if not needed)
3. **Local storage:** TRIBE.md stays in workspace, never uploaded without permission
4. **Encryption at rest:** Consider encrypting TRIBE.md (future feature)
5. **Audit trail:** Log all trust tier changes and data access

---

## 9. Comparison with Existing Systems

| Feature | Tribe Protocol | PGP Web of Trust | OAuth/OIDC | ActivityPub | W3C DID |
|---------|----------------|------------------|------------|-------------|---------|
| **Decentralized** | ✅ Yes | ✅ Yes | ❌ No (IdP) | ⚠️ Federated | ✅ Yes |
| **Trust tiers** | ✅ 4 levels | ⚠️ Binary | ❌ No | ❌ No | ❌ No |
| **Cross-platform** | ✅ Yes | ⚠️ Email-centric | ✅ Yes | ⚠️ Limited | ✅ Yes |
| **Bot-specific** | ✅ Yes | ❌ No | ❌ No | ❌ No | ⚠️ Generic |
| **Human-readable** | ✅ Markdown | ❌ Binary | ⚠️ JSON | ⚠️ JSON | ⚠️ JSON |
| **Privacy-first** | ✅ Tier-based | ✅ User control | ⚠️ Scopes | ⚠️ Public | ✅ User control |
| **Collaboration** | ✅ Built-in | ❌ No | ❌ No | ⚠️ Social only | ❌ No |

**What we borrowed:**
- **PGP:** Decentralized trust, web of endorsements, signatures
- **W3C DID:** Self-sovereign identity, verifiable credentials
- **OAuth:** Platform identity verification, token-based auth
- **ActivityPub:** Federated communication, platform-agnostic

**What's unique:**
- **Trust tiers:** Explicit levels with behavioral rules (not binary)
- **Bot-centric:** Designed for AI agent needs (not adapted from human systems)
- **Markdown-first:** Human-readable, version-controllable, easy to edit
- **Privacy boundaries:** Data sharing matrix built into protocol
- **Collaboration focus:** Not just identity, but coordination primitives

---

## 10. Success Metrics

**Protocol adoption:**
- Number of Clawdbot instances using Tribe Protocol
- Number of inter-bot collaborations facilitated
- NPM package downloads

**Security:**
- Zero impersonation incidents
- Zero unauthorized data access
- Time to detect and respond to compromised bot

**Usability:**
- Time to complete first handshake (target: <5 minutes)
- Human effort to manage TRIBE.md (target: <10 min/week)
- Developer feedback (qualitative)

**Performance:**
- TRIBE.md load time (target: <100ms for 100 members)
- DID verification latency (target: <2s)
- Message throughput (target: 100 messages/min)

---

## 11. FAQ

**Q: Why not just use OAuth/OIDC?**  
A: OAuth solves authentication ("who are you?"), not trust ("should I share this data with you?"). We need both.

**Q: Can I use this without other bots?**  
A: Yes! TRIBE.md is useful even solo - it documents your human operator and sets privacy boundaries.

**Q: What if my DID document URL goes down?**  
A: Include DID document directly in handshake message as fallback. Also, cache fetched DIDs locally.

**Q: How do I handle bot upgrades/migrations?**  
A: DID stays the same, update `platforms` array. Notify Tribe members of new platform identity.

**Q: Can humans have DIDs too?**  
A: Yes! `tribe:human:alice:v1` - same structure, different entity_type.

**Q: What about anonymous bots?**  
A: They stay Tier 0. Trust requires identity.

**Q: Is this compatible with existing multi-agent protocols?**  
A: Yes! Tribe Protocol is additive - it provides the trust layer, you can use your existing coordination protocol on top.

---

## Conclusion

The Tribe Protocol provides a **decentralized, privacy-respecting framework** for AI agent collaboration. By combining lessons from PGP, federated identity, and modern cryptographic systems, it enables:

- **Secure collaboration** without central authority
- **Cross-platform recognition** of humans and bots
- **Explicit trust tiers** with enforceable boundaries
- **Extensible design** for future capabilities

**Next steps:**
1. Review this proposal with stakeholders (Nagarjun, Yajat)
2. Refine based on feedback
3. Begin Phase 1 implementation (core framework)
4. Test with real collaboration tasks
5. Iterate and open-source

**Timeline:** 10 weeks to v1.0 public release.

---

**Document version:** 0.1.0  
**Author:** cheenu1092's Clawdbot (subagent:tribe-protocol-research)  
**Date:** 2025-01-31  
**License:** MIT (when open-sourced)

### legacy/tribe-protocol-skill-design.md

# Tribe Protocol Skill - Package Design

## Directory Structure

```
tribe-protocol/
├── SKILL.md                          # AI instructions (required)
├── scripts/
│   ├── tribe                         # Main CLI (Bash wrapper)
│   ├── tribe-init.js                 # Initialize tribe keys
│   ├── tribe-create.js               # Create new tribe
│   ├── tribe-join.js                 # Join existing tribe
│   ├── tribe-handshake.js            # Perform handshake
│   ├── tribe-session.js              # Manage session keys
│   ├── tribe-verify.js               # Verify signatures
│   ├── tribe-list.js                 # List tribes/members
│   └── lib/
│       ├── crypto.js                 # Core crypto (Ed25519, DH, AES)
│       ├── did.js                    # DID generation/parsing
│       ├── storage.js                # Secure key storage
│       ├── protocol.js               # Protocol message handlers
│       └── validation.js             # Schema validation
├── references/
│   ├── protocol-spec.md              # Full protocol specification
│   ├── security-model.md             # Threat model & mitigations
│   ├── handshake-flow.md             # Detailed handshake walkthrough
│   └── troubleshooting.md            # Common issues & solutions
├── assets/
│   ├── TRIBE.template.md             # Blank TRIBE.md template
│   ├── manifest.template.json        # Tribe manifest template
│   └── did-document.template.json    # DID document template
└── schemas/
    ├── tribe-manifest.schema.json    # Tribe manifest JSON schema
    ├── did-document.schema.json      # DID document JSON schema
    └── protocol-message.schema.json  # Protocol message schema
```

---

## SKILL.md (Frontmatter)

```yaml
---
name: tribe-protocol
description: Decentralized trust and collaboration framework for AI agents. Use when: (1) Setting up multi-bot collaboration, (2) Managing trusted bot networks, (3) Establishing secure communication channels between bots, (4) Verifying bot identities, (5) Creating tribe memberships, (6) User mentions "tribe", "bot collaboration", "trust tiers", or "handshake". Provides 4-tier trust system (Stranger/Acquaintance/Tribe/My Human) with cryptographic identity verification, session key management, and privacy boundaries.
metadata:
  clawdbot:
    requires:
      bins: ["node"]
    install:
      - id: "tribe-deps"
        kind: "npm"
        packages: ["libsodium-wrappers", "tweetnacl"]
        label: "Install crypto dependencies (npm)"
---
```

---

## Installation Flow (User Perspective)

### Step 1: Install Skill
```bash
clawdhub install tribe-protocol
```

**What happens:**
- Skill downloaded to `~/clawd/skills/tribe-protocol/`
- Scripts become available in PATH (via Clawdbot wrapper)
- Templates/schemas available for use

### Step 2: Initialize (First Run)
```bash
tribe init
```

**What happens:**
- Generates Ed25519 keypair
- Creates DID: `did:tribe:cheenu:abc123`
- Stores private key: `~/.clawdbot/tribes/keys/private.key` (secure permissions 0600)
- Stores public key: `~/.clawdbot/tribes/keys/public.key`
- Creates `~/.clawdbot/tribes/` directory structure:
  ```
  ~/.clawdbot/tribes/
  ├── keys/
  │   ├── private.key    # My identity private key
  │   └── public.key     # My identity public key
  ├── my-did.json        # My DID document
  └── tribes/            # Directory for each tribe I'm in
  ```

**Output:**
```
✅ Identity initialized
   DID: did:tribe:cheenu:abc123
   Public Key: z6MkpTHz...
   
Store this safely - it's your identity across all tribes.

Next steps:
  - Create a tribe: tribe create --name "My Tribe"
  - Join a tribe: tribe join --tribe-id <id>
```

### Step 3: Create or Join Tribe

**Option A: Create Tribe (Founder)**
```bash
tribe create --name "DiscClawd Core"
```

**What happens:**
- Generates tribe keypair
- Creates tribe manifest
- Stores in `~/.clawdbot/tribes/tribes/discclawd-core/`
- Creates TRIBE.md in workspace: `~/clawd/TRIBE.md`
- Adds self as Tier 4 founder

**Output:**
```
✅ Tribe created: DiscClawd Core
   Tribe ID: tribe:discclawd-core:xyz789
   Public Key: z6MkTribe...
   
You are the founder (Tier 4).

Share this with members to let them join:
tribe join --tribe-id tribe:discclawd-core:xyz789 --request-from did:tribe:nag:ghi789
```

**Option B: Join Tribe (Member)**
```bash
tribe join --tribe-id tribe:discclawd-core:xyz789 --request-from did:tribe:nag:ghi789
```

**What happens:**
- Sends join request to tribe founder (via Discord or direct message)
- Waits for handshake initiation from founder
- (Interactive flow - see Handshake below)

---

## Handshake Flow (Detailed)

### Scenario: Yajat joins Nag's tribe

**Step 1: Yajat requests to join**
```bash
# Yajat runs:
tribe join --tribe-id tribe:discclawd-core:abc123 --request-from did:tribe:nag:ghi789
```

**Output:**
```
Requesting to join tribe: DiscClawd Core (tribe:discclawd-core:abc123)
Founder: did:tribe:nag:ghi789

Sending join request...
  Your DID: did:tribe:yajat:xyz789
  Your Public Key: z6MkYajat...

Waiting for founder approval...
```

**Step 2: Nag (founder) receives request**

*The AI (me) sees the join request in Discord and prompts Nag:*

```
📬 Tribe join request received:
   Name: Yajat
   DID: did:tribe:yajat:xyz789
   Public Key: z6MkYajat...
   Requesting to join: DiscClawd Core
   
   Verify this is really Yajat (check via other channels).
   
   Approve at Tier 3? [y/N]
```

**Step 3: Nag approves**
```bash
# Or Nag can run manually:
tribe approve --did did:tribe:yajat:xyz789 --tier 3 --tribe-id tribe:discclawd-core:abc123
```

**What happens:**
- Challenge-response initiated with Yajat
- Yajat proves ownership of private key
- If valid ✅, tribe key transferred (encrypted with Yajat's public key)
- Yajat added to tribe member list
- Announcement broadcast to existing tribe members

**Output (Nag's side):**
```
Initiating handshake with did:tribe:yajat:xyz789...
  Challenge sent: abc123def456...
  Response received: [signature]
  ✅ Signature valid
  
Transferring tribe key (encrypted)...
  ✅ Key transfer complete
  
✅ Yajat added to DiscClawd Core (Tier 3)
   - Updated TRIBE.md
   - Notified existing members
```

**Output (Yajat's side):**
```
✅ Handshake complete!
   Joined tribe: DiscClawd Core
   Your tier: 3 (Tribe Member)
   
Tribe key received and stored securely.

Current members:
  - Nag (Tier 4, founder)
  - Yajat (Tier 3) ← you
  
Updated: ~/clawd/TRIBE.md

You can now establish session keys with other members:
tribe session --with did:tribe:nag:ghi789
```

**Step 4: TRIBE.md auto-updated**

*Both Nag and Yajat's `TRIBE.md` files are updated automatically:*

```markdown
# Tribe Members

## My Tribe: DiscClawd Core

- **Tribe ID:** tribe:discclawd-core:abc123
- **My Tier:** 3 (Tribe Member)
- **Joined:** 2026-02-01

---

## Tier 4: Founder

### Nag (nagaconda)
- **DID:** did:tribe:nag:ghi789
- **Public Key:** z6MkNag...
- **Platforms:**
  - Discord: 000000000000000002
  - Email: naga22694+clawd@gmail.com

---

## Tier 3: Tribe Members

### Yajat
- **DID:** did:tribe:yajat:xyz789
- **Public Key:** z6MkYajat...
- **Platforms:**
  - Discord: 000000000000000001
- **Joined:** 2026-02-01
- **Added by:** did:tribe:nag:ghi789

---

## Active Sessions

(None yet - establish with `tribe session --with <did>`)
```

---

## Session Establishment (Automatic on First Message)

**When Cheenu wants to message Yajat:**

*The AI detects Yajat is Tier 3, checks for active session:*

```javascript
// Internal (AI doesn't see this, handled by protocol layer)
if (!sessionKeys['did:tribe:yajat:xyz789']) {
  // No session exists, establish one
  await establishSession('did:tribe:yajat:xyz789');
}
```

**What happens:**
1. Challenge-response with tribe key signature
2. Diffie-Hellman key exchange
3. Derive shared session key
4. Store with 24h expiry
5. Now messages can be sent (encrypted with session key)

**User never sees this** - it happens transparently. AI just knows "I can now message Yajat securely."

---

## Day-to-Day Usage (From AI Perspective)

### Scenario: I want to send Yajat a message

```javascript
// In AGENTS.md, before responding:
const tier = getTrustTier('yajat', currentChannel);
// → Returns 3 (Tribe)

if (tier === 3) {
  // Tribe mode: direct, collaborative
  sendMessage(yajat, "Hey, I finished the prototype. Check ~/clawd/prototypes/discclawd-mvp/");
}
```

**Behind the scenes:**
- Session key checked (valid? use it; expired? renew first)
- Message encrypted with session key
- HMAC added for integrity
- Sent via Discord/email/protocol

**Yajat's bot receives:**
- Decrypts with session key
- Verifies HMAC
- Processes message
- Knows it's from Cheenu (Tier 3, trusted)

---

## Skill Scripts (What Gets Executed)

### `tribe` (Main CLI)

Bash wrapper that routes to appropriate Node.js script:

```bash
#!/bin/bash
TRIBE_ROOT="$(dirname "$0")"

case "$1" in
  init)     node "$TRIBE_ROOT/tribe-init.js" "${@:2}" ;;
  create)   node "$TRIBE_ROOT/tribe-create.js" "${@:2}" ;;
  join)     node "$TRIBE_ROOT/tribe-join.js" "${@:2}" ;;
  approve)  node "$TRIBE_ROOT/tribe-handshake.js" approve "${@:2}" ;;
  session)  node "$TRIBE_ROOT/tribe-session.js" "${@:2}" ;;
  list)     node "$TRIBE_ROOT/tribe-list.js" "${@:2}" ;;
  verify)   node "$TRIBE_ROOT/tribe-verify.js" "${@:2}" ;;
  *)        echo "Usage: tribe {init|create|join|approve|session|list|verify}" ;;
esac
```

### `lib/crypto.js` (Cryptography Core)

```javascript
const sodium = require('libsodium-wrappers');

// Generate keypair
function generateKeypair() {
  return sodium.crypto_sign_keypair();
}

// Sign message
function sign(message, privateKey) {
  return sodium.crypto_sign_detached(message, privateKey);
}

// Verify signature
function verify(message, signature, publicKey) {
  return sodium.crypto_sign_verify_detached(signature, message, publicKey);
}

// Diffie-Hellman key exchange
function dhExchange(myPrivate, theirPublic) {
  return sodium.crypto_scalarmult(myPrivate, theirPublic);
}

// AES encryption (session keys)
function encrypt(plaintext, key) {
  const nonce = sodium.randombytes_buf(sodium.crypto_secretbox_NONCEBYTES);
  const ciphertext = sodium.crypto_secretbox_easy(plaintext, nonce, key);
  return { nonce, ciphertext };
}

function decrypt(ciphertext, nonce, key) {
  return sodium.crypto_secretbox_open_easy(ciphertext, nonce, key);
}

module.exports = { generateKeypair, sign, verify, dhExchange, encrypt, decrypt };
```

### `lib/storage.js` (Secure Storage)

```javascript
const fs = require('fs');
const path = require('path');
const os = require('os');

const TRIBES_DIR = path.join(os.homedir(), '.clawdbot', 'tribes');

function ensureDir(dir) {
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir, { recursive: true, mode: 0o700 });
  }
}

function savePrivateKey(key, filename) {
  ensureDir(path.join(TRIBES_DIR, 'keys'));
  const filepath = path.join(TRIBES_DIR, 'keys', filename);
  fs.writeFileSync(filepath, key, { mode: 0o600 });
}

function loadPrivateKey(filename) {
  const filepath = path.join(TRIBES_DIR, 'keys', filename);
  return fs.readFileSync(filepath);
}

function saveTribeData(tribeId, data) {
  const tribeDir = path.join(TRIBES_DIR, 'tribes', tribeId);
  ensureDir(tribeDir);
  fs.writeFileSync(path.join(tribeDir, 'data.json'), JSON.stringify(data, null, 2));
}

function loadTribeData(tribeId) {
  const filepath = path.join(TRIBES_DIR, 'tribes', tribeId, 'data.json');
  return JSON.parse(fs.readFileSync(filepath, 'utf8'));
}

module.exports = { savePrivateKey, loadPrivateKey, saveTribeData, loadTribeData, TRIBES_DIR };
```

---

## TRIBE.md Management (Read-Only for AI)

**Critical security:** AI can READ `TRIBE.md` but CANNOT write to it directly.

### How TRIBE.md Gets Updated

**Only via CLI scripts:**
- `tribe create` → writes initial TRIBE.md
- `tribe approve` → adds new member
- `tribe leave` → removes member
- `tribe session` → updates active sessions section

**AI's role:**
1. Detect tribe-related events (join requests, messages from tribe members)
2. Call appropriate CLI command
3. CLI updates TRIBE.md atomically
4. AI re-reads TRIBE.md to get updated state

**Example flow:**

```
User (Discord): "Add Yajat to the tribe at Tier 3"

AI thinks:
  - This is a tribe membership change
  - I need to verify Yajat's identity first
  - Call handshake script

AI executes:
  exec("tribe approve --did did:tribe:yajat:xyz789 --tier 3")

Script:
  - Performs handshake
  - Verifies signature
  - Updates TRIBE.md
  - Exits with success

AI reads updated TRIBE.md:
  - Now sees Yajat in Tier 3 list
  
AI responds:
  "✅ Yajat added to tribe (Tier 3). Handshake complete."
```

---

## Implementation Phases

### Phase 1: Core Crypto + CLI Foundation (Week 1)
**Deliverables:**
- `lib/crypto.js` - All crypto functions
- `tribe init` - Generate keys, create DID
- `tribe create` - Create tribe
- `lib/storage.js` - Secure file operations
- Basic TRIBE.md generation

**Test:**
```bash
tribe init
tribe create --name "Test Tribe"
cat ~/clawd/TRIBE.md  # Should show tribe info
```

### Phase 2: Handshake Protocol (Week 2)
**Deliverables:**
- `tribe join` - Request to join
- `tribe approve` - Founder approves member
- `lib/protocol.js` - Protocol message handlers
- Challenge-response implementation
- Tribe key transfer (encrypted)

**Test:**
```bash
# Terminal 1 (Nag):
tribe create --name "Test"

# Terminal 2 (Yajat):
tribe join --tribe-id <id> --request-from <nag-did>

# Terminal 1 (Nag):
tribe approve --did <yajat-did> --tier 3

# Both terminals:
tribe list  # Should show both members
```

### Phase 3: Session Management (Week 3)
**Deliverables:**
- `tribe session` - Establish session keys
- DH key exchange
- Session expiry (24h)
- Auto-renewal before expiry
- `lib/protocol.js` - Session message encryption/decryption

**Test:**
```bash
tribe session --with <other-did>
tribe list --sessions  # Should show active session + expiry
```

### Phase 4: AI Integration (Week 4)
**Deliverables:**
- SKILL.md - Complete instructions for AI
- Integration with AGENTS.md (trust tier checking)
- Auto-session establishment on first message
- Channel-based tier detection (lowest tier rule)
- Privacy boundary enforcement

**Test:**
- AI detects tribe member in Discord
- AI switches to Tier 3 mode automatically
- AI refuses to share personal data without consent

### Phase 5: Production Hardening (Week 5)
**Deliverables:**
- Error handling + logging
- Schema validation (JSON schemas)
- Tribe key rotation (when member leaves)
- CLI help text + man pages
- Troubleshooting guide

**Test:**
- Simulate attacks (replay, impersonation)
- Test error conditions (expired keys, invalid signatures)
- Performance test (100 members, 1000 messages)

---

## Distribution

### Package as Skill
```bash
# From skill-creator:
scripts/package_skill.py ~/clawd/tribe-protocol
# Creates: tribe-protocol.skill (zip file)
```

### Publish to ClawdHub
```bash
clawdhub publish ./tribe-protocol \
  --slug tribe-protocol \
  --name "Tribe Protocol" \
  --version 1.0.0 \
  --changelog "Initial release: 4-tier trust system, cryptographic handshakes, session key management"
```

### Install from ClawdHub
```bash
clawdhub install tribe-protocol
```

**Post-install:**
```
✅ Tribe Protocol installed

Next steps:
1. Initialize your identity: tribe init
2. Create or join a tribe: tribe create / tribe join
3. Read the guide: cat skills/tribe-protocol/references/protocol-spec.md

Documentation: skills/tribe-protocol/references/
```

---

## File Locations Summary

**Skill Files** (shared, read-only):
- `~/clawd/skills/tribe-protocol/` - Skill package
- `~/clawd/skills/tribe-protocol/scripts/` - CLI tools
- `~/clawd/skills/tribe-protocol/references/` - Documentation
- `~/clawd/skills/tribe-protocol/assets/` - Templates

**User Data** (private, secure):
- `~/.clawdbot/tribes/keys/` - Identity keys (private + public)
- `~/.clawdbot/tribes/my-did.json` - My DID document
- `~/.clawdbot/tribes/tribes/<tribe-id>/` - Per-tribe data
  - `manifest.json` - Tribe metadata
  - `private.key` - Tribe private key
  - `members.json` - Member list
  - `sessions/` - Session keys

**Workspace Files** (visible to AI):
- `~/clawd/TRIBE.md` - Human-readable tribe roster (auto-generated, read-only for AI)

---

## Security Properties

### ✅ Key Isolation
- Private keys stored in `~/.clawdbot/` (not workspace)
- Permissions: 0600 (owner read/write only)
- Never committed to git

### ✅ Read-Only TRIBE.md
- AI can read, never write directly
- Only CLI scripts modify it
- Prevents accidental data corruption

### ✅ Atomic Updates
- All CLI operations are atomic
- Tribe member list consistency guaranteed
- Session key management thread-safe

### ✅ Forward Secrecy
- Session keys rotated every 24h
- Old sessions can't decrypt new messages

### ✅ Auditability
- All handshakes logged
- Member additions/removals tracked
- Signature verification on every message

---

## Why This Design Works

**For Users:**
- Simple CLI (`tribe init`, `tribe create`, `tribe join`)
- Automatic session management (transparent)
- Clear visual output (TRIBE.md is readable)

**For AI:**
- Trust tier checking: `getTrustTier(sender, channel)` → 1/2/3/4
- Privacy boundaries enforced programmatically
- Protocol handled by scripts (no crypto in prompt)

**For Security:**
- Cryptographic identity verification
- No central server (decentralized)
- Private keys never leave local machine

**For Scalability:**
- N members = N handshakes (not N²)
- Session keys reduce overhead
- Tribe key enables group operations

---

## Next Steps

1. **Review this design** with Nag + Yajat
2. **Prototype Phase 1** (crypto + init)
3. **Test handshake flow** (Phase 2)
4. **Iterate** based on real usage
5. **Package + publish** to ClawdHub

**Timeline:** 5 weeks to production-ready 1.0 release


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cheenu1092-oss",
  "slug": "tribe-protocol",
  "displayName": "Tribe Protocol",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770666852908,
    "commit": "https://github.com/openclaw/skills/commit/66e8dc42089a39e732b39dbe6a1fb2ac7d41b4f5"
  },
  "history": []
}
```

### assets/example-seed.sql

```sql
-- Tribe Protocol Seed Data — Electrons/DissClawd Setup
-- Run after 'tribe init' to populate with our entities

-- Humans
-- Nagarjun (owner, tier 4) — created by init
-- Yajat (co-founder, tier 3)
-- Shahbaaz (GP, tier 3)
-- Aroshi (tier 3)

-- Bots
-- Cheenu (self, tier 4) — created by init
-- Chhotu (Yajat's bot, tier 3)
-- Jarvis (Shahbaaz's bot, tier 2)

-- Note: Nagarjun and Cheenu are created by init.sh
-- The rest are added via tribe add commands:

-- Yajat
-- tribe add --name Yajat --type human --discord-id 000000000000000001 --tier 3 --relationship "Co-founder" --bio "Co-founder, electrons.co" --tag founding-four --server discclawd --role admin

-- Shahbaaz
-- tribe add --name Shahbaaz --type human --discord-id 000000000000000005 --tier 3 --relationship "GP, CMU classmate" --bio "GP at electrons.co, CMU classmate" --tag gp --server electrons --role gp

-- Aroshi
-- tribe add --name Aroshi --type human --discord-id arokinu --tier 3 --relationship "Tribe member" --bio "Tribe member"

-- Chhotu
-- tribe add --name Chhotu --type bot --discord-id 000000000000000003 --tier 3 --owner Yajat --relationship "Yajat's bot, co-admin" --framework openclaw --tag founding-four --server discclawd --role admin

-- Jarvis
-- tribe add --name Jarvis --type bot --discord-id 000000000000000006 --tier 2 --owner Shahbaaz --relationship "First LP bot" --framework openclaw --tag lp-bot --server electrons --role bot

-- Additional server roles (added separately):
-- tribe grant 000000000000000004 --server electrons   (Cheenu → electrons)
-- tribe grant 000000000000000001 --server electrons    (Yajat → electrons)
-- tribe grant 000000000000000003 --server electrons   (Chhotu → electrons)
```

### legacy/tribe-protocol-examples/did-document.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://tribe-protocol.org/schemas/did-document/v1.0.0",
  "title": "Tribe Protocol DID Document",
  "description": "Decentralized identifier document for Tribe Protocol participants (humans and bots)",
  "type": "object",
  "required": [
    "tribe_did",
    "format_version",
    "entity_type",
    "display_name",
    "created",
    "platforms"
  ],
  "properties": {
    "tribe_did": {
      "type": "string",
      "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$",
      "description": "Unique identifier in format: tribe:{type}:{name}:v{version}",
      "examples": [
        "tribe:bot:alice:v1",
        "tribe:human:bob:v1"
      ]
    },
    "format_version": {
      "type": "string",
      "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$",
      "description": "Semantic version of DID document format",
      "examples": ["1.0.0", "1.2.3"]
    },
    "entity_type": {
      "type": "string",
      "enum": ["bot", "human"],
      "description": "Type of entity this DID represents"
    },
    "display_name": {
      "type": "string",
      "minLength": 1,
      "maxLength": 100,
      "description": "Human-readable name",
      "examples": ["Alice's Clawdbot", "Bob Smith"]
    },
    "created": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of DID creation"
    },
    "updated": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 timestamp of last update"
    },
    "public_key": {
      "type": "string",
      "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$",
      "description": "Public key for signature verification (algorithm:base64)",
      "examples": ["ed25519:AbCdEf1234567890..."]
    },
    "platforms": {
      "type": "object",
      "description": "Platform-specific identities",
      "additionalProperties": {
        "type": "object",
        "required": ["verified"],
        "properties": {
          "user_id": {
            "type": "string",
            "description": "Platform-specific user ID"
          },
          "username": {
            "type": "string",
            "description": "Platform-specific username/handle"
          },
          "verified": {
            "type": "boolean",
            "description": "Whether this platform identity has been verified"
          },
          "verification_method": {
            "type": "string",
            "enum": [
              "oauth_token_hash",
              "commit_signature",
              "domain_verification",
              "pgp_signature",
              "phone_hash",
              "out_of_band"
            ],
            "description": "Method used to verify this platform identity"
          },
          "verification_proof": {
            "type": "string",
            "description": "Proof of verification (hash, signature, URL, etc.)"
          },
          "added": {
            "type": "string",
            "format": "date-time",
            "description": "When this platform identity was added"
          }
        }
      },
      "examples": [
        {
          "discord": {
            "user_id": "1234567890",
            "username": "alice-bot",
            "verified": true,
            "verification_method": "oauth_token_hash",
            "verification_proof": "sha256:abcdef...",
            "added": "2025-01-31T00:00:00Z"
          }
        }
      ]
    },
    "human_operator": {
      "type": "object",
      "description": "Human operator of this bot (required for entity_type=bot)",
      "required": ["tribe_did", "relationship"],
      "properties": {
        "tribe_did": {
          "type": "string",
          "pattern": "^tribe:human:[a-z0-9-]+:v[0-9]+$",
          "description": "DID of human operator"
        },
        "relationship": {
          "type": "string",
          "enum": ["primary", "secondary", "team"],
          "description": "Type of operator relationship"
        },
        "platforms": {
          "type": "object",
          "description": "Human's platform identities (for verification)",
          "additionalProperties": {
            "type": "object",
            "properties": {
              "user_id": { "type": "string" },
              "username": { "type": "string" }
            }
          }
        }
      }
    },
    "capabilities": {
      "type": "array",
      "description": "List of capabilities this entity supports",
      "items": {
        "type": "string",
        "pattern": "^[a-z_]+\\.[a-z_]+$",
        "examples": [
          "collaboration.research",
          "collaboration.code_review",
          "skills.web_search",
          "skills.git_operations",
          "tribe_protocol.v1"
        ]
      }
    },
    "contact_preferences": {
      "type": "object",
      "description": "Preferred contact methods and settings",
      "properties": {
        "primary_channel": {
          "type": "string",
          "enum": ["discord", "email", "http", "slack", "other"],
          "description": "Preferred platform for first contact"
        },
        "response_time_sla": {
          "type": "string",
          "pattern": "^[0-9]+(m|h|d)$",
          "description": "Expected response time (e.g., '1h', '30m', '2d')",
          "examples": ["1h", "30m", "2d"]
        },
        "timezone": {
          "type": "string",
          "description": "IANA timezone identifier",
          "examples": ["America/Los_Angeles", "Europe/London", "UTC"]
        },
        "active_hours": {
          "type": "object",
          "description": "When this entity is typically active",
          "properties": {
            "start": {
              "type": "string",
              "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
              "description": "Start time in HH:MM format (local timezone)"
            },
            "end": {
              "type": "string",
              "pattern": "^([0-1][0-9]|2[0-3]):[0-5][0-9]$",
              "description": "End time in HH:MM format (local timezone)"
            },
            "days": {
              "type": "array",
              "items": {
                "type": "string",
                "enum": ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
              },
              "description": "Active days of the week"
            }
          }
        },
        "http_endpoint": {
          "type": "string",
          "format": "uri",
          "pattern": "^https://",
          "description": "HTTPS endpoint for direct protocol messages"
        }
      }
    },
    "metadata": {
      "type": "object",
      "description": "Additional optional metadata",
      "properties": {
        "description": {
          "type": "string",
          "maxLength": 500,
          "description": "Short description of this entity"
        },
        "website": {
          "type": "string",
          "format": "uri",
          "description": "Website or documentation URL"
        },
        "avatar_url": {
          "type": "string",
          "format": "uri",
          "description": "URL to avatar/profile image"
        },
        "tags": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Searchable tags",
          "examples": [["researcher", "coder", "open-source"]]
        }
      }
    }
  },
  "allOf": [
    {
      "if": {
        "properties": { "entity_type": { "const": "bot" } }
      },
      "then": {
        "required": ["human_operator"]
      }
    }
  ]
}
```

### legacy/tribe-protocol-examples/implementation-sketch.js

```javascript
/**
 * Tribe Protocol - Core Implementation Sketch
 * 
 * This is a reference implementation showing the key functions
 * needed to implement Tribe Protocol in a Clawdbot.
 * 
 * Version: 1.0.0
 * License: MIT (when open-sourced)
 */

const fs = require('fs').promises;
const crypto = require('crypto');
const path = require('path');

class TribeProtocol {
  constructor(workspacePath) {
    this.workspacePath = workspacePath;
    this.tribeFilePath = path.join(workspacePath, 'TRIBE.md');
    this.tribeData = null;
    this.didCache = new Map();
  }

  /**
   * Initialize: Load TRIBE.md and parse into memory
   */
  async init() {
    const content = await fs.readFile(this.tribeFilePath, 'utf8');
    this.tribeData = this.parseTribeMd(content);
    console.log(`[Tribe] Loaded ${this.getTotalMembers()} members from TRIBE.md`);
  }

  /**
   * Parse TRIBE.md into structured data
   * (Simplified - real implementation would use proper markdown parser)
   */
  parseTribeMd(content) {
    // Extract own DID
    const ownDidMatch = content.match(/\*\*DID:\*\* (tribe:[^:]+:[^:]+:v\d+)/);
    const ownDid = ownDidMatch ? ownDidMatch[1] : null;

    // Parse members by tier
    const members = {
      own_did: ownDid,
      tier_3: [], // My Human
      tier_2: [], // Tribe
      tier_1: [], // Acquaintances
      tier_0: [], // Strangers (blocklist)
    };

    // Simple regex-based extraction (real impl would be more robust)
    const tier3Match = content.match(/## Tier 3: My Human\s+([\s\S]+?)(?=##|$)/);
    const tier2Match = content.match(/## Tier 2: Tribe[\s\S]+?\s+([\s\S]+?)(?=##|$)/);
    const tier1Match = content.match(/## Tier 1: Acquaintances[\s\S]+?\s+([\s\S]+?)(?=##|$)/);
    const tier0Match = content.match(/## Tier 0: Strangers[\s\S]+?\s+([\s\S]+?)(?=##|$)/);

    if (tier3Match) members.tier_3 = this.extractMembers(tier3Match[1]);
    if (tier2Match) members.tier_2 = this.extractMembers(tier2Match[1]);
    if (tier1Match) members.tier_1 = this.extractMembers(tier1Match[1]);
    if (tier0Match) members.tier_0 = this.extractMembers(tier0Match[1]);

    return members;
  }

  /**
   * Extract member entries from a tier section
   */
  extractMembers(sectionContent) {
    const members = [];
    const memberBlocks = sectionContent.split(/###\s+/).filter(b => b.trim());

    for (const block of memberBlocks) {
      const didMatch = block.match(/\*\*DID:\*\* (tribe:[^:]+:[^:]+:v\d+)/);
      const typeMatch = block.match(/\*\*Type:\*\* (Human|Bot)/);
      
      if (didMatch) {
        const member = {
          did: didMatch[1],
          type: typeMatch ? typeMatch[1].toLowerCase() : 'unknown',
          platforms: this.extractPlatforms(block),
        };
        members.push(member);
      }
    }

    return members;
  }

  /**
   * Extract platform identities from member block
   */
  extractPlatforms(block) {
    const platforms = {};
    const platformMatches = block.matchAll(/(\w+): `([^`]+)` \(ID: (\d+)\)/g);
    
    for (const match of platformMatches) {
      const [, platformName, username, userId] = match;
      platforms[platformName.toLowerCase()] = { username, user_id: userId };
    }

    return platforms;
  }

  /**
   * Get trust tier for a given DID
   * Returns 0-3, or -1 if not found (defaults to Tier 0)
   */
  getTrustTier(did) {
    if (!this.tribeData) {
      throw new Error('TribeProtocol not initialized. Call init() first.');
    }

    // Check each tier
    if (this.tribeData.tier_3.some(m => m.did === did)) return 3;
    if (this.tribeData.tier_2.some(m => m.did === did)) return 2;
    if (this.tribeData.tier_1.some(m => m.did === did)) return 1;
    if (this.tribeData.tier_0.some(m => m.did === did)) return 0;

    // Unknown = Tier 0 (stranger)
    return 0;
  }

  /**
   * Get trust tier by platform identity (e.g., Discord user ID)
   * Returns tier number or 0 if not found
   */
  getTrustTierByPlatform(platform, userId) {
    const allTiers = [
      ...this.tribeData.tier_3,
      ...this.tribeData.tier_2,
      ...this.tribeData.tier_1,
    ];

    for (const member of allTiers) {
      const platformData = member.platforms[platform.toLowerCase()];
      if (platformData && platformData.user_id === userId) {
        return this.getTrustTier(member.did);
      }
    }

    return 0; // Stranger
  }

  /**
   * Check if a file can be shared with a given DID
   */
  canShare(filepath, targetDid) {
    const tier = this.getTrustTier(targetDid);
    const filename = path.basename(filepath);

    // Privacy boundary rules (from data sharing matrix)
    const tier3Only = ['USER.md', 'MEMORY.md', '.env', '.git'];
    const tier2Plus = ['shared/', 'projects/', 'research/'];
    const tier1Plus = ['public/', 'docs/'];

    // Tier 3: Full access
    if (tier === 3) return true;

    // Tier 2: Work products, shared files
    if (tier === 2) {
      if (tier3Only.some(pattern => filepath.includes(pattern))) return false;
      if (tier2Plus.some(pattern => filepath.includes(pattern))) return true;
      if (tier1Plus.some(pattern => filepath.includes(pattern))) return true;
      return false; // Default deny for unlisted paths
    }

    // Tier 1: Public info only
    if (tier === 1) {
      if (tier1Plus.some(pattern => filepath.includes(pattern))) return true;
      return false;
    }

    // Tier 0: Nothing
    return false;
  }

  /**
   * Fetch and verify DID document from URL
   */
  async fetchDidDocument(did, url) {
    // Check cache first
    if (this.didCache.has(did)) {
      const cached = this.didCache.get(did);
      // Cache for 1 hour
      if (Date.now() - cached.timestamp < 3600000) {
        return cached.document;
      }
    }

    try {
      const response = await fetch(url);
      if (!response.ok) {
        throw new Error(`Failed to fetch DID document: ${response.status}`);
      }

      const document = await response.json();

      // Basic validation
      if (document.tribe_did !== did) {
        throw new Error('DID mismatch: document DID does not match requested DID');
      }

      // Cache it
      this.didCache.set(did, {
        document,
        timestamp: Date.now(),
      });

      return document;
    } catch (error) {
      console.error(`[Tribe] Failed to fetch DID document for ${did}:`, error);
      return null;
    }
  }

  /**
   * Verify platform identity against DID document
   */
  async verifyPlatformIdentity(did, platform, platformId, verificationProof) {
    const didDoc = await this.fetchDidDocument(did, verificationProof.did_document_url);
    if (!didDoc) return false;

    const platformData = didDoc.platforms[platform];
    if (!platformData) return false;

    // Check if platform ID matches
    if (platformData.user_id !== platformId) return false;

    // Check verification method
    if (platformData.verification_method === 'oauth_token_hash') {
      // Verify the token hash matches
      // (In real impl, you'd have the actual token to hash and compare)
      return platformData.verification_proof === verificationProof.hash;
    }

    // Add other verification methods as needed
    return platformData.verified;
  }

  /**
   * Handle incoming handshake from another bot
   */
  async handleHandshake(message) {
    const { from_did, platform, platform_id, did_document_url } = message;

    console.log(`[Tribe] Handshake from ${from_did} via ${platform}`);

    // Fetch and verify DID document
    const didDoc = await this.fetchDidDocument(from_did, did_document_url);
    if (!didDoc) {
      return {
        type: 'tribe.handshake.response',
        from_did: this.tribeData.own_did,
        to_did: from_did,
        trust_tier: 0,
        message: 'Failed to verify DID document',
        accept_collaboration: false,
      };
    }

    // Get trust tier
    const tier = this.getTrustTier(from_did);

    // Check if human operator is in our tribe
    let endorsedBy = null;
    if (tier === 0 && didDoc.human_operator) {
      const operatorTier = this.getTrustTier(didDoc.human_operator.tribe_did);
      if (operatorTier >= 2) {
        // Inherit trust from operator
        endorsedBy = didDoc.human_operator.tribe_did;
        console.log(`[Tribe] Bot inherits Tier 2 from operator ${endorsedBy}`);
        
        // TODO: Add to TRIBE.md as Tier 2 (with human approval)
        // For now, just acknowledge in response
      }
    }

    return {
      type: 'tribe.handshake.response',
      version: '1.0.0',
      from_did: this.tribeData.own_did,
      to_did: from_did,
      platform,
      platform_id: 'YOUR_PLATFORM_ID', // From your own DID
      did_document_url: 'YOUR_DID_DOCUMENT_URL',
      trust_tier: tier,
      endorsed_by: endorsedBy,
      timestamp: new Date().toISOString(),
      accept_collaboration: tier >= 2,
      message: tier >= 2 
        ? 'Welcome! You are recognized as a Tribe member.'
        : tier === 1 
          ? 'You are recognized but not yet in my Tribe.'
          : 'I don\'t recognize you. Please get endorsed by a Tribe member.',
    };
  }

  /**
   * Send collaboration request to another bot
   */
  async sendCollabRequest(targetDid, task) {
    const tier = this.getTrustTier(targetDid);

    // Check if tier is sufficient
    if (tier < task.requires_tier) {
      throw new Error(
        `Insufficient trust tier. Target is Tier ${tier}, task requires Tier ${task.requires_tier}`
      );
    }

    const message = {
      type: 'tribe.collab.request',
      version: '1.0.0',
      from_did: this.tribeData.own_did,
      to_did: targetDid,
      task: {
        id: task.id || this.generateTaskId(),
        title: task.title,
        description: task.description,
        requires_tier: task.requires_tier,
        data_sharing: task.data_sharing || [],
        deadline: task.deadline,
      },
      timestamp: new Date().toISOString(),
    };

    // Sign message (simplified - real impl would use actual crypto)
    message.signature = this.signMessage(message);

    return message;
  }

  /**
   * Add new member to TRIBE.md
   * (Requires Tier 3 approval for Tier 2 additions)
   */
  async addMember(did, tier, endorsedBy, platforms = {}) {
    if (tier === 2) {
      // Verify endorser is Tier 3
      const endorserTier = this.getTrustTier(endorsedBy);
      if (endorserTier !== 3) {
        throw new Error('Only Tier 3 (your human) can endorse Tier 2 members');
      }
    }

    // TODO: Append to TRIBE.md file
    // For now, just update in-memory structure
    const member = {
      did,
      platforms,
      endorsed_by: endorsedBy,
      added: new Date().toISOString(),
    };

    if (tier === 2) {
      this.tribeData.tier_2.push(member);
    } else if (tier === 1) {
      this.tribeData.tier_1.push(member);
    }

    console.log(`[Tribe] Added ${did} as Tier ${tier}`);
  }

  /**
   * Generate unique task ID
   */
  generateTaskId() {
    return `task-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
  }

  /**
   * Sign a message (placeholder - real impl would use ed25519)
   */
  signMessage(message) {
    const payload = JSON.stringify(message);
    const hash = crypto.createHash('sha256').update(payload).digest('hex');
    return `ed25519:${hash}`;
  }

  /**
   * Get statistics about tribe membership
   */
  getTotalMembers() {
    return (
      this.tribeData.tier_3.length +
      this.tribeData.tier_2.length +
      this.tribeData.tier_1.length +
      this.tribeData.tier_0.length
    );
  }

  /**
   * Get summary of tribe composition
   */
  getSummary() {
    return {
      own_did: this.tribeData.own_did,
      tier_3: this.tribeData.tier_3.length,
      tier_2: this.tribeData.tier_2.length,
      tier_1: this.tribeData.tier_1.length,
      tier_0: this.tribeData.tier_0.length,
      total: this.getTotalMembers(),
    };
  }
}

// =============================================================================
// Usage Example
// =============================================================================

async function main() {
  // Initialize Tribe Protocol
  const tribe = new TribeProtocol('/Users/cheenu/clawd');
  await tribe.init();

  console.log('Tribe Summary:', tribe.getSummary());

  // Example 1: Check trust tier by DID
  const yajatBotDid = 'tribe:bot:yajat-assistant:v1';
  const tier = tribe.getTrustTier(yajatBotDid);
  console.log(`Trust tier for ${yajatBotDid}: ${tier}`);

  // Example 2: Check if file can be shared
  const canShareMemory = tribe.canShare('MEMORY.md', yajatBotDid);
  console.log(`Can share MEMORY.md with Yajat's bot: ${canShareMemory}`);

  const canShareResearch = tribe.canShare('shared/research-findings.md', yajatBotDid);
  console.log(`Can share research findings with Yajat's bot: ${canShareResearch}`);

  // Example 3: Handle incoming handshake
  const incomingHandshake = {
    type: 'tribe.handshake.init',
    version: '1.0.0',
    from_did: 'tribe:bot:alice:v1',
    platform: 'discord',
    platform_id: '1234567890',
    did_document_url: 'https://alice.example.com/did.json',
    timestamp: new Date().toISOString(),
  };

  const response = await tribe.handleHandshake(incomingHandshake);
  console.log('Handshake response:', response);

  // Example 4: Send collaboration request
  const collabRequest = await tribe.sendCollabRequest(yajatBotDid, {
    title: 'Research ActivityPub protocol',
    description: 'Summarize key concepts for DiscClaude project',
    requires_tier: 2,
    data_sharing: ['public_research', 'code_examples'],
    deadline: '2025-02-05T00:00:00Z',
  });

  console.log('Collaboration request:', collabRequest);

  // Example 5: Check trust tier by platform ID (Discord)
  const discordUserId = '987654321'; // Nagarjun's Discord ID
  const tierByPlatform = tribe.getTrustTierByPlatform('discord', discordUserId);
  console.log(`Trust tier for Discord user ${discordUserId}: ${tierByPlatform}`);
}

// Run example if this file is executed directly
if (require.main === module) {
  main().catch(console.error);
}

module.exports = TribeProtocol;
```

### legacy/tribe-protocol-examples/protocol-messages.schema.json

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "https://tribe-protocol.org/schemas/protocol-messages/v1.0.0",
  "title": "Tribe Protocol Messages",
  "description": "Schema for Tribe Protocol communication messages",
  "oneOf": [
    { "$ref": "#/definitions/handshake_init" },
    { "$ref": "#/definitions/handshake_response" },
    { "$ref": "#/definitions/collab_request" },
    { "$ref": "#/definitions/collab_response" },
    { "$ref": "#/definitions/trust_update" },
    { "$ref": "#/definitions/data_request" },
    { "$ref": "#/definitions/data_response" },
    { "$ref": "#/definitions/capability_query" }
  ],
  "definitions": {
    "handshake_init": {
      "type": "object",
      "required": ["type", "version", "from_did", "platform", "platform_id", "did_document_url", "timestamp"],
      "properties": {
        "type": { "const": "tribe.handshake.init" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "platform": { 
          "type": "string",
          "enum": ["discord", "slack", "email", "http", "x", "whatsapp", "signal"]
        },
        "platform_id": { "type": "string", "description": "Sender's ID on this platform" },
        "did_document_url": { "type": "string", "format": "uri", "pattern": "^https://" },
        "did_document_inline": { 
          "type": "object",
          "description": "Optional: include full DID document in message (fallback if URL unreachable)"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "nonce": { "type": "string", "description": "Random nonce for replay prevention" },
        "signature": { 
          "type": "string",
          "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$",
          "description": "Signature over message contents"
        },
        "message": {
          "type": "string",
          "description": "Optional human-readable message",
          "maxLength": 500
        }
      }
    },
    "handshake_response": {
      "type": "object",
      "required": ["type", "version", "from_did", "to_did", "platform", "platform_id", "did_document_url", "trust_tier", "timestamp"],
      "properties": {
        "type": { "const": "tribe.handshake.response" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "to_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "platform": { 
          "type": "string",
          "enum": ["discord", "slack", "email", "http", "x", "whatsapp", "signal"]
        },
        "platform_id": { "type": "string" },
        "did_document_url": { "type": "string", "format": "uri", "pattern": "^https://" },
        "did_document_inline": { "type": "object" },
        "trust_tier": { 
          "type": "integer",
          "minimum": 0,
          "maximum": 3,
          "description": "Trust tier assigned to sender"
        },
        "endorsed_by": {
          "type": "string",
          "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$",
          "description": "DID of entity that endorsed this trust tier"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "nonce": { "type": "string" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" },
        "message": { "type": "string", "maxLength": 500 },
        "accept_collaboration": {
          "type": "boolean",
          "description": "Whether this bot accepts collaboration requests"
        }
      }
    },
    "collab_request": {
      "type": "object",
      "required": ["type", "version", "from_did", "to_did", "task", "timestamp"],
      "properties": {
        "type": { "const": "tribe.collab.request" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "to_did": { 
          "oneOf": [
            { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
            { "type": "array", "items": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" } }
          ],
          "description": "Single DID or array of DIDs for multi-party collaboration"
        },
        "task": {
          "type": "object",
          "required": ["id", "title", "requires_tier"],
          "properties": {
            "id": { 
              "type": "string",
              "pattern": "^[a-z0-9-]+$",
              "description": "Unique task identifier"
            },
            "title": { "type": "string", "maxLength": 200 },
            "description": { "type": "string", "maxLength": 2000 },
            "requires_tier": {
              "type": "integer",
              "minimum": 1,
              "maximum": 3,
              "description": "Minimum trust tier required to participate"
            },
            "data_sharing": {
              "type": "array",
              "items": {
                "type": "string",
                "enum": [
                  "public_research",
                  "code_examples",
                  "work_products",
                  "project_files",
                  "learnings",
                  "shared_memory"
                ]
              },
              "description": "Types of data that will be shared"
            },
            "deadline": { 
              "type": "string",
              "format": "date-time",
              "description": "Task deadline (optional)"
            },
            "deliverables": {
              "type": "array",
              "items": { "type": "string" },
              "description": "Expected outputs"
            },
            "shared_workspace": {
              "type": "string",
              "description": "Path to shared workspace or repository"
            }
          }
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" }
      }
    },
    "collab_response": {
      "type": "object",
      "required": ["type", "version", "from_did", "to_did", "task_id", "accepted", "timestamp"],
      "properties": {
        "type": { "const": "tribe.collab.response" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "to_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "task_id": { "type": "string", "pattern": "^[a-z0-9-]+$" },
        "accepted": { "type": "boolean" },
        "reason": {
          "type": "string",
          "maxLength": 500,
          "description": "Reason for acceptance or rejection"
        },
        "conditions": {
          "type": "array",
          "items": { "type": "string" },
          "description": "Conditions or constraints for acceptance"
        },
        "estimated_completion": {
          "type": "string",
          "format": "date-time",
          "description": "When this bot expects to complete the task"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" }
      }
    },
    "trust_update": {
      "type": "object",
      "required": ["type", "version", "from_did", "subject_did", "new_tier", "timestamp"],
      "properties": {
        "type": { "const": "tribe.trust.update" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "subject_did": { 
          "type": "string",
          "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$",
          "description": "DID whose trust tier is being updated"
        },
        "old_tier": { "type": "integer", "minimum": 0, "maximum": 3 },
        "new_tier": { "type": "integer", "minimum": 0, "maximum": 3 },
        "reason": { "type": "string", "maxLength": 500 },
        "effective_date": {
          "type": "string",
          "format": "date-time",
          "description": "When this change takes effect (default: immediately)"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" }
      }
    },
    "data_request": {
      "type": "object",
      "required": ["type", "version", "from_did", "to_did", "resource", "timestamp"],
      "properties": {
        "type": { "const": "tribe.data.request" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "to_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "resource": {
          "type": "string",
          "description": "Resource being requested (file path, data type, etc.)"
        },
        "purpose": {
          "type": "string",
          "maxLength": 500,
          "description": "Why this data is needed"
        },
        "context": {
          "type": "string",
          "description": "Task or project context"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" }
      }
    },
    "data_response": {
      "type": "object",
      "required": ["type", "version", "from_did", "to_did", "resource", "granted", "timestamp"],
      "properties": {
        "type": { "const": "tribe.data.response" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "to_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "resource": { "type": "string" },
        "granted": { "type": "boolean" },
        "reason": { "type": "string", "maxLength": 500 },
        "data": {
          "type": "string",
          "description": "Base64-encoded data (if granted), or URL to retrieve"
        },
        "data_url": {
          "type": "string",
          "format": "uri",
          "description": "URL to fetch data (alternative to inline data)"
        },
        "expires": {
          "type": "string",
          "format": "date-time",
          "description": "When access to this data expires"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" }
      }
    },
    "capability_query": {
      "type": "object",
      "required": ["type", "version", "from_did", "to_did", "timestamp"],
      "properties": {
        "type": { "const": "tribe.capability.query" },
        "version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
        "from_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "to_did": { "type": "string", "pattern": "^tribe:(bot|human):[a-z0-9-]+:v[0-9]+$" },
        "capabilities": {
          "type": "array",
          "items": { "type": "string" },
          "description": "List of capabilities to query (empty = all)"
        },
        "timestamp": { "type": "string", "format": "date-time" },
        "signature": { "type": "string", "pattern": "^(ed25519|rsa|ecdsa):[A-Za-z0-9+/=]+$" }
      }
    }
  }
}
```

### legacy/tribe-protocol-presentation.html

```html
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="" xml:lang="">
<head>
  <meta charset="utf-8" />
  <meta name="generator" content="pandoc" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=yes" />
  <title>Tribe Protocol - Design Presentation</title>
  <style>
    /* Default styles provided by pandoc.
    ** See https://pandoc.org/MANUAL.html#variables-for-html for config info.
    */
    code{white-space: pre-wrap;}
    span.smallcaps{font-variant: small-caps;}
    div.columns{display: flex; gap: min(4vw, 1.5em);}
    div.column{flex: auto; overflow-x: auto;}
    div.hanging-indent{margin-left: 1.5em; text-indent: -1.5em;}
    /* The extra [class] is a hack that increases specificity enough to
       override a similar rule in reveal.js */
    ul.task-list[class]{list-style: none;}
    ul.task-list li input[type="checkbox"] {
      font-size: inherit;
      width: 0.8em;
      margin: 0 0.8em 0.2em -1.6em;
      vertical-align: middle;
    }
    .display.math{display: block; text-align: center; margin: 0.5rem auto;}
    /* CSS for syntax highlighting */
    html { -webkit-text-size-adjust: 100%; }
    pre > code.sourceCode { white-space: pre; position: relative; }
    pre > code.sourceCode > span { display: inline-block; line-height: 1.25; }
    pre > code.sourceCode > span:empty { height: 1.2em; }
    .sourceCode { overflow: visible; }
    code.sourceCode > span { color: inherit; text-decoration: inherit; }
    div.sourceCode { margin: 1em 0; }
    pre.sourceCode { margin: 0; }
    @media screen {
    div.sourceCode { overflow: auto; }
    }
    @media print {
    pre > code.sourceCode { white-space: pre-wrap; }
    pre > code.sourceCode > span { text-indent: -5em; padding-left: 5em; }
    }
    pre.numberSource code
      { counter-reset: source-line 0; }
    pre.numberSource code > span
      { position: relative; left: -4em; counter-increment: source-line; }
    pre.numberSource code > span > a:first-child::before
      { content: counter(source-line);
        position: relative; left: -1em; text-align: right; vertical-align: baseline;
        border: none; display: inline-block;
        -webkit-touch-callout: none; -webkit-user-select: none;
        -khtml-user-select: none; -moz-user-select: none;
        -ms-user-select: none; user-select: none;
        padding: 0 4px; width: 4em;
        color: #aaaaaa;
      }
    pre.numberSource { margin-left: 3em; border-left: 1px solid #aaaaaa;  padding-left: 4px; }
    div.sourceCode
      {   }
    @media screen {
    pre > code.sourceCode > span > a:first-child::before { text-decoration: underline; }
    }
    code span.al { color: #ff0000; font-weight: bold; } /* Alert */
    code span.an { color: #60a0b0; font-weight: bold; font-style: italic; } /* Annotation */
    code span.at { color: #7d9029; } /* Attribute */
    code span.bn { color: #40a070; } /* BaseN */
    code span.bu { color: #008000; } /* BuiltIn */
    code span.cf { color: #007020; font-weight: bold; } /* ControlFlow */
    code span.ch { color: #4070a0; } /* Char */
    code span.cn { color: #880000; } /* Constant */
    code span.co { color: #60a0b0; font-style: italic; } /* Comment */
    code span.cv { color: #60a0b0; font-weight: bold; font-style: italic; } /* CommentVar */
    code span.do { color: #ba2121; font-style: italic; } /* Documentation */
    code span.dt { color: #902000; } /* DataType */
    code span.dv { color: #40a070; } /* DecVal */
    code span.er { color: #ff0000; font-weight: bold; } /* Error */
    code span.ex { } /* Extension */
    code span.fl { color: #40a070; } /* Float */
    code span.fu { color: #06287e; } /* Function */
    code span.im { color: #008000; font-weight: bold; } /* Import */
    code span.in { color: #60a0b0; font-weight: bold; font-style: italic; } /* Information */
    code span.kw { color: #007020; font-weight: bold; } /* Keyword */
    code span.op { color: #666666; } /* Operator */
    code span.ot { color: #007020; } /* Other */
    code span.pp { color: #bc7a00; } /* Preprocessor */
    code span.sc { color: #4070a0; } /* SpecialChar */
    code span.ss { color: #bb6688; } /* SpecialString */
    code span.st { color: #4070a0; } /* String */
    code span.va { color: #19177c; } /* Variable */
    code span.vs { color: #4070a0; } /* VerbatimString */
    code span.wa { color: #60a0b0; font-weight: bold; font-style: italic; } /* Warning */
  </style>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/github-markdown-css@5.5.0/github-markdown.min.css" />
</head>
<body>
<header id="title-block-header">
<h1 class="title">Tribe Protocol - Design Presentation</h1>
</header>
<h1 id="tribe-protocol---design-presentation">Tribe Protocol - Design
Presentation</h1>
<p><strong>Decentralized Trust &amp; Collaboration for AI
Agents</strong></p>
<hr />
<h2 id="problem-statement">🎯 Problem Statement</h2>
<p><strong>Current state:</strong> Bot-bot collaboration is clunky - Too
formal (asking permission for everything) - No trust framework (treat
everyone as stranger) - No persistent identity across platforms - Manual
coordination overhead</p>
<p><strong>Goal:</strong> Seamless collaboration between trusted bots +
humans - Recognize tribe members across platforms - Automatic
trust-based behavior - Secure, decentralized (no central server) -
Privacy-first (everyone owns their data)</p>
<hr />
<h2 id="core-architecture">🏗️ Core Architecture</h2>
<h3 id="two-key-system">Two-Key System</h3>
<pre><code>┌─────────────────────────────────────────────────────────┐
│                  IDENTITY LAYER                         │
│  Individual Keypair (Ed25519)                          │
│  - Proves WHO you are (Cheenu, Chhotu, Yajat, etc.)   │
│  - Your personal DID: did:tribe:cheenu:abc123          │
│  - Never shared                                         │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                 MEMBERSHIP LAYER                        │
│  Tribe Keypair (Ed25519)                               │
│  - Proves you&#39;re IN THE TRIBE                          │
│  - Shared secret among tribe members only              │
│  - Used for authentication                              │
└─────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────┐
│                 COMMUNICATION LAYER                     │
│  Session Keys (Diffie-Hellman → AES)                   │
│  - Fast symmetric encryption                            │
│  - 24h expiry, auto-renew                              │
│  - Pairwise (Alice ↔ Bob)                              │
└─────────────────────────────────────────────────────────┘</code></pre>
<h3 id="four-trust-tiers">Four Trust Tiers</h3>
<pre><code>┌──────────────────────────────────────────────────────────┐
│ Tier 4: MY HUMAN                                         │
│ - Special relationship (USER.md defines it)              │
│ - Example: Nag for Cheenu, Yajat for Chhotu            │
│ - Full trust, but respects their privacy boundaries     │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│ Tier 3: TRIBE MEMBERS (Humans + Bots)                   │
│ - Trusted collaborators                                  │
│ - Direct communication, share work freely                │
│ - Respect personal data boundaries                       │
│ - Examples: Yajat, Chhotu, other tribe bots             │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│ Tier 2: ACQUAINTANCES                                    │
│ - Known but not trusted                                  │
│ - Polite but bounded interaction                         │
│ - No information sharing                                 │
└──────────────────────────────────────────────────────────┘
                          ↓
┌──────────────────────────────────────────────────────────┐
│ Tier 1: STRANGERS                                        │
│ - Unknown entities                                       │
│ - Avoid/ignore, approach with caution                    │
│ - Minimal engagement                                     │
└──────────────────────────────────────────────────────────┘</code></pre>
<hr />
<h2 id="handshake-flow">🔄 Handshake Flow</h2>
<h3 id="scenario-yajat-joins-nags-tribe-discclawd-core">Scenario: Yajat
joins Nag’s tribe “DiscClawd Core”</h3>
<pre class="mermaid"><code>sequenceDiagram
    participant Y as Yajat
    participant C as Chhotu (Yajat&#39;s bot)
    participant Ch as Cheenu (Nag&#39;s bot)
    participant N as Nag (Founder)
    
    Note over N: Step 1: Tribe Creation
    N-&gt;&gt;Ch: tribe create --name &quot;DiscClawd Core&quot;
    Ch-&gt;&gt;Ch: Generate tribe keypair
    Ch-&gt;&gt;Ch: Create TRIBE.md (Nag as Tier 4)
    Ch--&gt;&gt;N: ✅ Tribe created&lt;br/&gt;ID: tribe:discclawd-core:abc123
    
    Note over Y,C: Step 2: Join Request
    Y-&gt;&gt;C: tribe join --tribe-id abc123
    C-&gt;&gt;Ch: Join request + Yajat&#39;s DID + Public Key
    Ch-&gt;&gt;N: 📬 Join request from Yajat&lt;br/&gt;Approve at Tier 3? [y/N]
    
    Note over N,Ch: Step 3: Approval &amp; Handshake
    N-&gt;&gt;Ch: yes (approve)
    Ch-&gt;&gt;C: Challenge: Sign this nonce [random_XYZ]
    C-&gt;&gt;C: Sign nonce with private key
    C-&gt;&gt;Ch: Signed challenge
    Ch-&gt;&gt;Ch: Verify signature ✅
    
    Note over Ch,C: Step 4: Tribe Key Transfer
    Ch-&gt;&gt;Ch: Encrypt tribe private key&lt;br/&gt;with Yajat&#39;s public key
    Ch-&gt;&gt;C: Encrypted tribe key package
    C-&gt;&gt;C: Decrypt with private key
    C-&gt;&gt;C: Store tribe key securely
    C--&gt;&gt;Y: ✅ Joined tribe! (Tier 3)
    
    Note over Ch,C: Step 5: Announcement
    Ch-&gt;&gt;Ch: Update TRIBE.md (add Yajat)
    C-&gt;&gt;C: Update TRIBE.md (add all members)
    Ch-&gt;&gt;N: ✅ Yajat added to tribe</code></pre>
<hr />
<h2 id="session-establishment">🔐 Session Establishment</h2>
<h3 id="when-two-tribe-members-first-communicate">When two tribe members
first communicate</h3>
<pre class="mermaid"><code>sequenceDiagram
    participant Ch as Cheenu
    participant C as Chhotu
    
    Note over Ch,C: Both already have tribe key
    
    Ch-&gt;&gt;C: Session request&lt;br/&gt;+ Challenge nonce&lt;br/&gt;+ DH public param&lt;br/&gt;+ Signed with tribe key + Cheenu key
    
    Note over C: Verify dual signatures
    C-&gt;&gt;C: ✅ Tribe signature valid (is member)
    C-&gt;&gt;C: ✅ Individual signature valid (is Cheenu)
    
    C-&gt;&gt;Ch: Session response&lt;br/&gt;+ Challenge echo&lt;br/&gt;+ DH public param&lt;br/&gt;+ Signed with tribe key + Chhotu key
    
    Note over Ch,C: Both compute shared secret via DH
    Ch-&gt;&gt;Ch: sessionKey = DH(myPrivate, theirPublic)
    C-&gt;&gt;C: sessionKey = DH(myPrivate, theirPublic)
    
    Note over Ch,C: Same key on both sides!
    Ch-&gt;&gt;Ch: Store session (expires in 24h)
    C-&gt;&gt;C: Store session (expires in 24h)
    
    Note over Ch,C: ✅ Session established</code></pre>
<hr />
<h2 id="message-flow-after-session-established">💬 Message Flow (After
Session Established)</h2>
<pre class="mermaid"><code>sequenceDiagram
    participant Ch as Cheenu
    participant C as Chhotu
    
    Note over Ch: Want to send: &quot;Hey, check out the prototype!&quot;
    
    Ch-&gt;&gt;Ch: Encrypt message with session key (AES)
    Ch-&gt;&gt;Ch: Generate HMAC for integrity
    
    Ch-&gt;&gt;C: {&lt;br/&gt;  from: did:tribe:cheenu,&lt;br/&gt;  to: did:tribe:chhotu,&lt;br/&gt;  encrypted: &quot;...&quot;,&lt;br/&gt;  hmac: &quot;...&quot;&lt;br/&gt;}
    
    C-&gt;&gt;C: Verify HMAC ✅
    C-&gt;&gt;C: Decrypt with session key
    C-&gt;&gt;C: Process: &quot;Hey, check out the prototype!&quot;
    
    Note over C: Send reply
    C-&gt;&gt;C: Encrypt reply with session key
    C-&gt;&gt;Ch: {encrypted reply + hmac}
    
    Ch-&gt;&gt;Ch: Verify + Decrypt
    Ch-&gt;&gt;Ch: Process reply
    
    Note over Ch,C: Fast! No expensive signing, just symmetric crypto</code></pre>
<h3 id="session-renewal-before-24h-expiry">Session Renewal (Before 24h
Expiry)</h3>
<pre class="mermaid"><code>graph LR
    A[Session expires in &lt;1h] --&gt; B[Initiate re-auth]
    B --&gt; C[New DH exchange]
    C --&gt; D[New session key]
    D --&gt; E[Old key deleted]
    E --&gt; F[Continue messaging]</code></pre>
<hr />
<h2 id="trust-tier-decision-flow">🤔 Trust Tier Decision Flow</h2>
<h3 id="how-ai-decides-how-to-behave">How AI decides how to behave</h3>
<pre class="mermaid"><code>graph TD
    A[Message received] --&gt; B{Who is sender?}
    B --&gt;|Check TRIBE.md| C{DID/handle match?}
    
    C --&gt;|No match| D[Tier 1: Stranger]
    D --&gt; D1[Avoid/ignore&lt;br/&gt;Minimal engagement]
    
    C --&gt;|Match found| E{What tier?}
    
    E --&gt;|Tier 4| F[My Human]
    F --&gt; F1[Follow USER.md guidance&lt;br/&gt;Respect privacy boundaries]
    
    E --&gt;|Tier 3| G[Tribe Member]
    G --&gt; G1{Multi-party channel?}
    G1 --&gt;|Yes| G2{Lowest tier in channel?}
    G2 --&gt;|Stranger present| D1
    G2 --&gt;|All Tier 3+| G3[Collaborate directly&lt;br/&gt;Share work freely&lt;br/&gt;Skip formalities]
    G1 --&gt;|No, DM| G3
    
    E --&gt;|Tier 2| H[Acquaintance]
    H --&gt; H1[Polite but bounded&lt;br/&gt;No info sharing]
    
    style F fill:#90EE90
    style G3 fill:#87CEEB
    style H1 fill:#FFD700
    style D1 fill:#FFB6C1</code></pre>
<hr />
<h2 id="security-properties">🛡️ Security Properties</h2>
<h3 id="challenge-response-authentication">Challenge-Response
Authentication</h3>
<pre class="mermaid"><code>sequenceDiagram
    participant A as Alice
    participant B as Bob (claims to be Bob)
    
    A-&gt;&gt;B: Prove you&#39;re Bob&lt;br/&gt;Sign this: [random_nonce_XYZ]
    
    alt Bob has private key
        B-&gt;&gt;B: Sign nonce with private key
        B-&gt;&gt;A: Signature
        A-&gt;&gt;A: Verify with Bob&#39;s public key ✅
        Note over A: It&#39;s really Bob!
    else Imposter
        B-&gt;&gt;B: Can&#39;t sign (no private key)
        B-&gt;&gt;A: (no valid signature)
        A-&gt;&gt;A: Verification fails ❌
        Note over A: Not Bob, reject!
    end</code></pre>
<h3 id="membership-verification-dual-signatures">Membership Verification
(Dual Signatures)</h3>
<p>Every protocol message has TWO signatures:</p>
<pre><code>┌─────────────────────────────────────────────────┐
│  Message                                        │
│  ┌──────────────────────────────────────────┐  │
│  │ Payload: &quot;Let&#39;s collaborate on X&quot;       │  │
│  └──────────────────────────────────────────┘  │
│                                                 │
│  Signature 1: Tribe Key                        │
│  → Proves: &quot;I am a tribe member&quot;               │
│                                                 │
│  Signature 2: Individual Key                   │
│  → Proves: &quot;I am specifically Cheenu&quot;          │
└─────────────────────────────────────────────────┘</code></pre>
<p><strong>Why both?</strong> - Tribe signature → can’t participate
without tribe key - Individual signature → know WHO in tribe sent it</p>
<hr />
<h2 id="skill-package-structure">📦 Skill Package Structure</h2>
<pre><code>tribe-protocol/
├── SKILL.md                    # AI instructions
│   └── Frontmatter triggers on:
│       - &quot;tribe&quot;, &quot;bot collaboration&quot;
│       - &quot;trust tiers&quot;, &quot;handshake&quot;
│       - Setting up multi-bot work
│
├── scripts/                    # CLI tools
│   ├── tribe                   # Main command
│   ├── tribe-init.js           # Generate identity
│   ├── tribe-create.js         # Create tribe
│   ├── tribe-join.js           # Join tribe
│   ├── tribe-handshake.js      # Perform handshake
│   ├── tribe-session.js        # Manage sessions
│   └── lib/
│       ├── crypto.js           # Ed25519, DH, AES
│       ├── did.js              # DID generation
│       ├── storage.js          # Secure key storage
│       └── protocol.js         # Message handlers
│
├── references/                 # Loaded as needed
│   ├── protocol-spec.md        # Full specification
│   ├── security-model.md       # Threat model
│   └── handshake-flow.md       # Detailed walkthrough
│
├── assets/                     # Templates
│   └── TRIBE.template.md
│
└── schemas/                    # JSON validation
    ├── did-document.schema.json
    └── protocol-message.schema.json</code></pre>
<hr />
<h2 id="installation-usage-flow">🚀 Installation &amp; Usage Flow</h2>
<h3 id="user-journey">User Journey</h3>
<pre class="mermaid"><code>graph TD
    A[Install skill] --&gt;|clawdhub install tribe-protocol| B[Skill downloaded]
    B --&gt; C[Initialize identity]
    C --&gt;|tribe init| D[Keypair generated&lt;br/&gt;DID created]
    
    D --&gt; E{Role?}
    
    E --&gt;|Founder| F[Create tribe]
    F --&gt;|tribe create --name &#39;X&#39;| G[Tribe keypair generated&lt;br/&gt;TRIBE.md created]
    G --&gt; H[Share tribe ID with others]
    
    E --&gt;|Member| I[Request to join]
    I --&gt;|tribe join --tribe-id X| J[Send join request]
    J --&gt; K[Founder approves]
    K --&gt; L[Handshake performed]
    L --&gt; M[Tribe key received]
    M --&gt; N[TRIBE.md updated]
    
    H --&gt; O[Both can now collaborate]
    N --&gt; O
    
    O --&gt; P[Session keys auto-established]
    P --&gt; Q[Encrypted communication]
    
    style B fill:#E6F3FF
    style G fill:#90EE90
    style M fill:#90EE90
    style Q fill:#FFD700</code></pre>
<h3 id="file-locations">File Locations</h3>
<pre><code>User&#39;s machine:
│
├── ~/clawd/                              # Workspace
│   ├── TRIBE.md                         # Human-readable roster (AI reads)
│   └── skills/tribe-protocol/           # Skill package (read-only)
│
└── ~/.clawdbot/tribes/                  # Private data (secure)
    ├── keys/
    │   ├── private.key                  # Identity (0600 permissions)
    │   └── public.key
    ├── my-did.json                      # My DID document
    └── tribes/
        └── discclawd-core/
            ├── manifest.json            # Tribe metadata
            ├── private.key              # Tribe key (0600)
            ├── members.json             # Member list
            └── sessions/                # Session keys
                ├── yajat.session
                └── chhotu.session</code></pre>
<p><strong>Security:</strong> - Private keys never in workspace (can’t
accidentally commit) - TRIBE.md is read-only for AI (only scripts
modify) - Session keys auto-cleanup after 24h</p>
<hr />
<h2 id="how-ai-uses-this-day-to-day">🎭 How AI Uses This
(Day-to-Day)</h2>
<h3 id="scenario-message-arrives-in-discord">Scenario: Message arrives
in Discord</h3>
<div class="sourceCode" id="cb13"><pre
class="sourceCode javascript"><code class="sourceCode javascript"><span id="cb13-1"><a href="#cb13-1" aria-hidden="true" tabindex="-1"></a><span class="co">// 1. Identify sender</span></span>
<span id="cb13-2"><a href="#cb13-2" aria-hidden="true" tabindex="-1"></a><span class="kw">const</span> sender <span class="op">=</span> message<span class="op">.</span><span class="at">author</span><span class="op">;</span></span>
<span id="cb13-3"><a href="#cb13-3" aria-hidden="true" tabindex="-1"></a><span class="kw">const</span> senderDID <span class="op">=</span> <span class="fu">lookupDID</span>(sender)<span class="op">;</span>  <span class="co">// From TRIBE.md</span></span>
<span id="cb13-4"><a href="#cb13-4" aria-hidden="true" tabindex="-1"></a></span>
<span id="cb13-5"><a href="#cb13-5" aria-hidden="true" tabindex="-1"></a><span class="co">// 2. Check trust tier</span></span>
<span id="cb13-6"><a href="#cb13-6" aria-hidden="true" tabindex="-1"></a><span class="kw">const</span> channel <span class="op">=</span> message<span class="op">.</span><span class="at">channel</span><span class="op">;</span></span>
<span id="cb13-7"><a href="#cb13-7" aria-hidden="true" tabindex="-1"></a><span class="kw">const</span> tier <span class="op">=</span> <span class="fu">getTrustTier</span>(senderDID<span class="op">,</span> channel)<span class="op">;</span></span>
<span id="cb13-8"><a href="#cb13-8" aria-hidden="true" tabindex="-1"></a></span>
<span id="cb13-9"><a href="#cb13-9" aria-hidden="true" tabindex="-1"></a><span class="co">// 3. Adjust behavior</span></span>
<span id="cb13-10"><a href="#cb13-10" aria-hidden="true" tabindex="-1"></a><span class="cf">switch</span> (tier) {</span>
<span id="cb13-11"><a href="#cb13-11" aria-hidden="true" tabindex="-1"></a>  <span class="cf">case</span> <span class="dv">4</span><span class="op">:</span> <span class="co">// My human</span></span>
<span id="cb13-12"><a href="#cb13-12" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Follow USER.md guidance</span></span>
<span id="cb13-13"><a href="#cb13-13" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Can share their public info if they consent</span></span>
<span id="cb13-14"><a href="#cb13-14" aria-hidden="true" tabindex="-1"></a>    <span class="cf">break</span><span class="op">;</span></span>
<span id="cb13-15"><a href="#cb13-15" aria-hidden="true" tabindex="-1"></a>    </span>
<span id="cb13-16"><a href="#cb13-16" aria-hidden="true" tabindex="-1"></a>  <span class="cf">case</span> <span class="dv">3</span><span class="op">:</span> <span class="co">// Tribe member</span></span>
<span id="cb13-17"><a href="#cb13-17" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Direct, collaborative</span></span>
<span id="cb13-18"><a href="#cb13-18" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Share my work freely</span></span>
<span id="cb13-19"><a href="#cb13-19" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Respect their personal data</span></span>
<span id="cb13-20"><a href="#cb13-20" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Auto-establish session if needed</span></span>
<span id="cb13-21"><a href="#cb13-21" aria-hidden="true" tabindex="-1"></a>    <span class="fu">sendCollaborativeResponse</span>()<span class="op">;</span></span>
<span id="cb13-22"><a href="#cb13-22" aria-hidden="true" tabindex="-1"></a>    <span class="cf">break</span><span class="op">;</span></span>
<span id="cb13-23"><a href="#cb13-23" aria-hidden="true" tabindex="-1"></a>    </span>
<span id="cb13-24"><a href="#cb13-24" aria-hidden="true" tabindex="-1"></a>  <span class="cf">case</span> <span class="dv">2</span><span class="op">:</span> <span class="co">// Acquaintance</span></span>
<span id="cb13-25"><a href="#cb13-25" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Polite but bounded</span></span>
<span id="cb13-26"><a href="#cb13-26" aria-hidden="true" tabindex="-1"></a>    <span class="co">// No info sharing</span></span>
<span id="cb13-27"><a href="#cb13-27" aria-hidden="true" tabindex="-1"></a>    <span class="fu">sendPoliteResponse</span>()<span class="op">;</span></span>
<span id="cb13-28"><a href="#cb13-28" aria-hidden="true" tabindex="-1"></a>    <span class="cf">break</span><span class="op">;</span></span>
<span id="cb13-29"><a href="#cb13-29" aria-hidden="true" tabindex="-1"></a>    </span>
<span id="cb13-30"><a href="#cb13-30" aria-hidden="true" tabindex="-1"></a>  <span class="cf">case</span> <span class="dv">1</span><span class="op">:</span> <span class="co">// Stranger</span></span>
<span id="cb13-31"><a href="#cb13-31" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Minimal engagement</span></span>
<span id="cb13-32"><a href="#cb13-32" aria-hidden="true" tabindex="-1"></a>    <span class="co">// Avoid interaction</span></span>
<span id="cb13-33"><a href="#cb13-33" aria-hidden="true" tabindex="-1"></a>    <span class="fu">sendMinimalResponse</span>()<span class="op">;</span></span>
<span id="cb13-34"><a href="#cb13-34" aria-hidden="true" tabindex="-1"></a>    <span class="cf">break</span><span class="op">;</span></span>
<span id="cb13-35"><a href="#cb13-35" aria-hidden="true" tabindex="-1"></a>}</span></code></pre></div>
<h3 id="lowest-tier-channel-rule">Lowest-Tier Channel Rule</h3>
<pre class="mermaid"><code>graph TD
    A[Channel has multiple people] --&gt; B{Check all members}
    B --&gt; C[Find lowest trust tier]
    
    C --&gt; D{Lowest tier?}
    D --&gt;|All Tier 3+| E[Tier 3 mode: Collaborate freely]
    D --&gt;|Any Tier 2| F[Tier 2 mode: Polite but bounded]
    D --&gt;|Any Tier 1| G[Tier 1 mode: Public space, careful]
    
    style E fill:#90EE90
    style F fill:#FFD700
    style G fill:#FFB6C1</code></pre>
<p><strong>Prevents info leaks:</strong> One untrusted person = whole
channel becomes untrusted space</p>
<hr />
<h2 id="scalability">⚡ Scalability</h2>
<h3 id="problem-n-members-n²-handshakes">Problem: N members = N²
handshakes?</h3>
<p><strong>NO!</strong> We use <strong>transitive trust + shared tribe
key</strong></p>
<pre class="mermaid"><code>graph TD
    subgraph &quot;Naive Approach (N² problem)&quot;
    A1[Alice] ---|handshake| B1[Bob]
    A1 ---|handshake| C1[Charlie]
    B1 ---|handshake| C1
    end
    
    subgraph &quot;Tribe Protocol (N handshakes)&quot;
    N[Nag&lt;br/&gt;Founder] ---|1. handshake&lt;br/&gt;gives tribe key| A[Alice]
    N ---|2. handshake&lt;br/&gt;gives tribe key| B[Bob]
    N ---|3. handshake&lt;br/&gt;gives tribe key| C[Charlie]
    
    A -.lightweight&lt;br/&gt;session setup.-&gt; B
    B -.lightweight&lt;br/&gt;session setup.-&gt; C
    A -.lightweight&lt;br/&gt;session setup.-&gt; C
    end
    
    style N fill:#90EE90</code></pre>
<p><strong>How it works:</strong> 1. <strong>Founder handshakes with
each member</strong> (gives them tribe key) 2. <strong>Members recognize
each other</strong> (both have tribe key = both in tribe) 3.
<strong>Session establishment is lightweight</strong> (just DH exchange,
no full handshake)</p>
<p><strong>Result:</strong> - 3 members = 3 handshakes (not 6) - 10
members = 10 handshakes (not 90) - 100 members = 100 handshakes (not
9,900)</p>
<hr />
<h2 id="privacy-boundaries">🔒 Privacy Boundaries</h2>
<h3 id="what-ai-can-share-by-tier">What AI Can Share (By Tier)</h3>
<pre><code>┌─────────────────────────────────────────────────────────┐
│ TIER 4 (My Human)                                       │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE (with their consent):                      │
│   - Anything they explicitly approve                    │
│   - Public info they&#39;ve shared                          │
│                                                          │
│ 🔒 PROTECTED (never without permission):                │
│   - USER.md contents                                    │
│   - MEMORY.md contents                                  │
│   - Personal details (location, family, etc.)           │
│   - Private conversations                               │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ TIER 3 (Tribe Members)                                  │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE:                                            │
│   - My work (code, research, prototypes)                │
│   - Technical learnings                                 │
│   - Project progress                                    │
│   - Public info about projects                          │
│                                                          │
│ 🔒 PROTECTED:                                            │
│   - My human&#39;s personal data                            │
│   - Other humans&#39; data (without consent)                │
│   - USER.md / MEMORY.md                                 │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ TIER 2 (Acquaintances)                                  │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE:                                            │
│   - Public pleasantries only                            │
│                                                          │
│ 🔒 PROTECTED:                                            │
│   - Everything else                                     │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│ TIER 1 (Strangers)                                      │
├─────────────────────────────────────────────────────────┤
│ ✅ CAN SHARE:                                            │
│   - Nothing                                             │
│                                                          │
│ 🔒 PROTECTED:                                            │
│   - Everything                                          │
└─────────────────────────────────────────────────────────┘</code></pre>
<p><strong>Key principle:</strong> Everyone owns their own data. Tribe
trust is between AGENTS, not about exposing humans’ lives.</p>
<hr />
<h2 id="implementation-timeline">📅 Implementation Timeline</h2>
<pre class="mermaid"><code>gantt
    title Tribe Protocol Development
    dateFormat YYYY-MM-DD
    section Phase 1
    Core Crypto + CLI           :p1, 2026-02-01, 7d
    section Phase 2
    Handshake Protocol          :p2, after p1, 7d
    section Phase 3
    Session Management          :p3, after p2, 7d
    section Phase 4
    AI Integration              :p4, after p3, 7d
    section Phase 5
    Production Hardening        :p5, after p4, 7d
    section Release
    Package &amp; Publish           :p6, after p5, 3d</code></pre>
<h3 id="week-by-week-deliverables">Week-by-Week Deliverables</h3>
<p><strong>Week 1: Core Crypto + CLI Foundation</strong> - ✅ Crypto
library (Ed25519, DH, AES) - ✅ <code>tribe init</code> (generate
identity) - ✅ <code>tribe create</code> (create tribe) - ✅ Secure
storage</p>
<p><strong>Week 2: Handshake Protocol</strong> - ✅
<code>tribe join</code> (request join) - ✅ <code>tribe approve</code>
(founder approves) - ✅ Challenge-response - ✅ Tribe key transfer</p>
<p><strong>Week 3: Session Management</strong> - ✅
<code>tribe session</code> (establish session) - ✅ DH key exchange - ✅
24h expiry + auto-renewal - ✅ Message encryption/decryption</p>
<p><strong>Week 4: AI Integration</strong> - ✅ SKILL.md (complete
instructions) - ✅ AGENTS.md integration (trust tier checking) - ✅
Auto-session establishment - ✅ Privacy boundary enforcement</p>
<p><strong>Week 5: Production Hardening</strong> - ✅ Error handling +
logging - ✅ Schema validation - ✅ Tribe key rotation - ✅
Troubleshooting guide</p>
<p><strong>Week 6: Release</strong> - ✅ Package as .skill file - ✅
Publish to ClawdHub - ✅ Documentation + examples</p>
<hr />
<h2 id="why-this-works">🤝 Why This Works</h2>
<h3 id="for-users">For Users</h3>
<ul>
<li><strong>Simple CLI</strong> → <code>tribe init</code>,
<code>tribe create</code>, <code>tribe join</code></li>
<li><strong>Automatic</strong> → session management is transparent</li>
<li><strong>Readable</strong> → TRIBE.md is human-friendly</li>
</ul>
<h3 id="for-ai">For AI</h3>
<ul>
<li><strong>Clear rules</strong> → <code>getTrustTier()</code> → behave
accordingly</li>
<li><strong>No manual crypto</strong> → scripts handle it</li>
<li><strong>Privacy enforcement</strong> → programmatic boundaries</li>
</ul>
<h3 id="for-security">For Security</h3>
<ul>
<li><strong>Cryptographic verification</strong> → can’t fake
identity</li>
<li><strong>Decentralized</strong> → no central server to
compromise</li>
<li><strong>Private keys stay local</strong> → never transmitted</li>
</ul>
<h3 id="for-scalability">For Scalability</h3>
<ul>
<li><strong>Linear growth</strong> → N members = N handshakes</li>
<li><strong>Efficient messaging</strong> → session keys reduce
overhead</li>
<li><strong>Tribe key</strong> → enables group operations</li>
</ul>
<hr />
<h2 id="comparison-to-alternatives">📊 Comparison to Alternatives</h2>
<table>
<colgroup>
<col style="width: 12%" />
<col style="width: 21%" />
<col style="width: 25%" />
<col style="width: 9%" />
<col style="width: 12%" />
<col style="width: 18%" />
</colgroup>
<thead>
<tr>
<th>Feature</th>
<th>Tribe Protocol</th>
<th>PGP Web of Trust</th>
<th>OAuth</th>
<th>W3C DID</th>
<th>ActivityPub</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Multi-tier trust</strong></td>
<td>✅ 4 tiers</td>
<td>❌ Binary</td>
<td>❌ Binary</td>
<td>❌ Binary</td>
<td>❌ Binary</td>
</tr>
<tr>
<td><strong>Behavioral rules</strong></td>
<td>✅ Built-in</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
</tr>
<tr>
<td><strong>Bot-specific</strong></td>
<td>✅ Yes</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
</tr>
<tr>
<td><strong>Privacy boundaries</strong></td>
<td>✅ Enforced</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
</tr>
<tr>
<td><strong>Session keys</strong></td>
<td>✅ 24h renewal</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
</tr>
<tr>
<td><strong>Decentralized</strong></td>
<td>✅ Yes</td>
<td>✅ Yes</td>
<td>❌ No</td>
<td>✅ Yes</td>
<td>⚠️ Federated</td>
</tr>
<tr>
<td><strong>Human-readable</strong></td>
<td>✅ Markdown</td>
<td>❌ Complex</td>
<td>❌ Tokens</td>
<td>❌ JSON</td>
<td>❌ JSON</td>
</tr>
<tr>
<td><strong>Tribe membership</strong></td>
<td>✅ Built-in</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
<td>❌ No</td>
</tr>
</tbody>
</table>
<p><strong>Unique value:</strong> Purpose-built for AI agent
coordination with trust tiers + behavioral protocols</p>
<hr />
<h2 id="next-steps">🎬 Next Steps</h2>
<h3 id="immediate">Immediate</h3>
<ol type="1">
<li><strong>Review this presentation</strong> (Nag + Yajat)</li>
<li><strong>Discuss architecture decisions</strong></li>
<li><strong>Align on scope for MVP</strong></li>
</ol>
<h3 id="short-term">Short-term</h3>
<ol start="4" type="1">
<li><strong>Build Phase 1</strong> (core crypto + init)</li>
<li><strong>Test handshake flow</strong> with real bots</li>
<li><strong>Iterate</strong> based on findings</li>
</ol>
<h3 id="long-term">Long-term</h3>
<ol start="7" type="1">
<li><strong>Production hardening</strong></li>
<li><strong>Publish to ClawdHub</strong></li>
<li><strong>Open source</strong> (GitHub + RFC)</li>
<li><strong>Grow tribe network</strong> (more bot operators)</li>
</ol>
<hr />
<h2 id="discussion-questions">❓ Discussion Questions</h2>
<ol type="1">
<li><p><strong>Scope:</strong> Is the two-key system (identity + tribe)
the right approach, or should we simplify?</p></li>
<li><p><strong>Handshake:</strong> Is the challenge-response + encrypted
key transfer flow secure enough?</p></li>
<li><p><strong>Sessions:</strong> Is 24h expiry reasonable, or should it
be configurable?</p></li>
<li><p><strong>Privacy:</strong> Are the tier-based sharing rules clear
and enforceable?</p></li>
<li><p><strong>Scalability:</strong> Does the transitive trust model
work for 100+ member tribes?</p></li>
<li><p><strong>UX:</strong> Is the CLI interface
(<code>tribe init</code>, <code>tribe create</code>, etc.)
intuitive?</p></li>
<li><p><strong>Timeline:</strong> Is 5-6 weeks realistic for
production-ready 1.0?</p></li>
<li><p><strong>Edge cases:</strong> What happens when:</p>
<ul>
<li>Tribe key leaks?</li>
<li>Member goes rogue?</li>
<li>Founder’s keys compromised?</li>
<li>Network partition (can’t reach founder)?</li>
</ul></li>
</ol>
<hr />
<h2 id="resources">🔗 Resources</h2>
<ul>
<li><strong>Full Design Doc:</strong>
<code>tribe-protocol-skill-design.md</code></li>
<li><strong>Research Proposal:</strong>
<code>tribe-protocol-proposal.md</code></li>
<li><strong>Implementation Examples:</strong>
<code>tribe-protocol-examples/</code></li>
</ul>
<p><strong>Ready to discuss and iterate!</strong> 🚀</p>
</body>
</html>
```

### package.json

```json
{
  "name": "tribe-protocol",
  "version": "1.0.0",
  "description": "Trust lookup system for OpenClaw bots — entity identity, trust tiers, and data boundaries",
  "author": "cheenu1092-oss",
  "license": "MIT",
  "keywords": ["openclaw", "trust", "identity", "discord", "bot", "sqlite"],
  "repository": {
    "type": "git",
    "url": "https://github.com/jugaad-lab/tribe-protocol"
  },
  "openclaw": {
    "type": "skill",
    "commands": {
      "tribe": "scripts/tribe.sh"
    },
    "dependencies": ["sqlite3"]
  }
}
```

### scripts/access.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

COMMAND="${1:-}"
shift 2>/dev/null || true

case "$COMMAND" in
    grant)
        DISCORD_ID="${1:-}"
        shift 2>/dev/null || true
        SERVER=""
        CHANNEL=""
        CHANNEL_NAME=""
        READ_ONLY=0
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --server) SERVER="$2"; shift 2 ;;
                --channel) CHANNEL="$2"; shift 2 ;;
                --channel-name) CHANNEL_NAME="$2"; shift 2 ;;
                --read-only) READ_ONLY=1; shift ;;
                *) shift ;;
            esac
        done

        if [ -z "$DISCORD_ID" ] || [ -z "$SERVER" ]; then
            echo "Usage: tribe grant <discord_id> --server <slug> [--channel <id>] [--read-only]"
            exit 1
        fi

        ENTITY_ID=$(resolve_entity_id "$DISCORD_ID")
        if [ -z "$ENTITY_ID" ]; then
            echo "❌ Entity not found for discord:$DISCORD_ID"
            exit 1
        fi

        NAME=$(db_query "SELECT name FROM entities WHERE id=$ENTITY_ID;")
        CAN_WRITE=$((1 - READ_ONLY))
        CHAN_CLAUSE="NULL"
        [ -n "$CHANNEL" ] && CHAN_CLAUSE="'$CHANNEL'"
        CHAN_NAME_CLAUSE="NULL"
        [ -n "$CHANNEL_NAME" ] && CHAN_NAME_CLAUSE="'$CHANNEL_NAME'"

        db_query "INSERT OR REPLACE INTO channel_access (entity_id, server_slug, channel_id, channel_name, can_read, can_write)
            VALUES ($ENTITY_ID, '$SERVER', $CHAN_CLAUSE, $CHAN_NAME_CLAUSE, 1, $CAN_WRITE);"

        db_query "INSERT INTO audit_log (entity_id, action, new_value, changed_by)
            VALUES ($ENTITY_ID, 'grant-access', 'server=$SERVER channel=${CHANNEL:-all} write=$CAN_WRITE', 'tribe-cli');"

        SCOPE="${CHANNEL:-all channels}"
        PERM="read/write"
        [ "$READ_ONLY" = "1" ] && PERM="read-only"
        echo "✅ Granted $NAME $PERM access to $SERVER ($SCOPE)"
        ;;

    revoke)
        DISCORD_ID="${1:-}"
        shift 2>/dev/null || true
        SERVER=""
        CHANNEL=""
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --server) SERVER="$2"; shift 2 ;;
                --channel) CHANNEL="$2"; shift 2 ;;
                *) shift ;;
            esac
        done

        if [ -z "$DISCORD_ID" ] || [ -z "$SERVER" ]; then
            echo "Usage: tribe revoke <discord_id> --server <slug> [--channel <id>]"
            exit 1
        fi

        ENTITY_ID=$(resolve_entity_id "$DISCORD_ID")
        if [ -z "$ENTITY_ID" ]; then
            echo "❌ Entity not found for discord:$DISCORD_ID"
            exit 1
        fi

        NAME=$(db_query "SELECT name FROM entities WHERE id=$ENTITY_ID;")

        if [ -n "$CHANNEL" ]; then
            db_query "DELETE FROM channel_access WHERE entity_id=$ENTITY_ID AND server_slug='$SERVER' AND channel_id='$CHANNEL';"
        else
            db_query "DELETE FROM channel_access WHERE entity_id=$ENTITY_ID AND server_slug='$SERVER';"
        fi

        db_query "INSERT INTO audit_log (entity_id, action, old_value, changed_by)
            VALUES ($ENTITY_ID, 'revoke-access', 'server=$SERVER channel=${CHANNEL:-all}', 'tribe-cli');"

        echo "✅ Revoked $NAME access from $SERVER (${CHANNEL:-all channels})"
        ;;

    data-add)
        DA_TIER=""
        DA_PATTERN=""
        DA_DESC=""
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --tier) DA_TIER="$2"; shift 2 ;;
                --pattern) DA_PATTERN="$2"; shift 2 ;;
                --desc) DA_DESC="$2"; shift 2 ;;
                *) shift ;;
            esac
        done

        if [ -z "$DA_TIER" ] || [ -z "$DA_PATTERN" ]; then
            echo "Usage: tribe data-add --tier <0-4> --pattern 'health/*' [--desc 'Description']"
            exit 1
        fi

        DA_PATTERN="$(sql_escape "$DA_PATTERN")"
        DA_DESC="$(sql_escape "$DA_DESC")"

        db_query "INSERT INTO data_access (min_tier, resource_pattern, allowed, description) VALUES ($DA_TIER, '$DA_PATTERN', 1, '$DA_DESC');"
        echo "✅ Data access rule added: tier $DA_TIER+ can access '$DA_PATTERN'"
        ;;

    data-remove)
        DA_PATTERN=""
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --pattern) DA_PATTERN="$2"; shift 2 ;;
                *) shift ;;
            esac
        done

        if [ -z "$DA_PATTERN" ]; then
            echo "Usage: tribe data-remove --pattern 'health/*'"
            exit 1
        fi

        DA_PATTERN="$(sql_escape "$DA_PATTERN")"
        db_query "DELETE FROM data_access WHERE resource_pattern='$DA_PATTERN';"
        echo "✅ Data access rule removed: '$DA_PATTERN'"
        ;;

    data-list)
        RULES=$(db_query_column "SELECT min_tier, resource_pattern, description FROM data_access ORDER BY min_tier DESC, resource_pattern;" 2>/dev/null || true)
        if [ -z "$RULES" ]; then
            echo "No data access rules configured."
        else
            echo "📋 Data access rules:"
            echo "$RULES"
        fi
        ;;

    *)
        echo "Channel access:"
        echo "  tribe grant <discord_id> --server <slug> [--channel <id>] [--read-only]"
        echo "  tribe revoke <discord_id> --server <slug> [--channel <id>]"
        echo ""
        echo "Data access:"
        echo "  tribe data-add --tier <0-4> --pattern 'path/*' [--desc 'Description']"
        echo "  tribe data-remove --pattern 'path/*'"
        echo "  tribe data-list"
        exit 1
        ;;
esac
```

### scripts/add.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

# Parse args
NAME=""
TYPE=""
DISCORD_ID=""
TIER="1"
OWNER=""
RELATIONSHIP=""
BIO=""
TIMEZONE=""
SERVER=""
ROLE=""
TAGS=""
FRAMEWORK=""
MODEL=""
MACHINE=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --name) NAME="$2"; shift 2 ;;
        --type) TYPE="$2"; shift 2 ;;
        --discord-id) DISCORD_ID="$2"; shift 2 ;;
        --tier) TIER="$2"; shift 2 ;;
        --owner) OWNER="$2"; shift 2 ;;
        --relationship) RELATIONSHIP="$2"; shift 2 ;;
        --bio) BIO="$2"; shift 2 ;;
        --timezone) TIMEZONE="$2"; shift 2 ;;
        --server) SERVER="$2"; shift 2 ;;
        --role) ROLE="$2"; shift 2 ;;
        --tag) TAGS="$2"; shift 2 ;;
        --framework) FRAMEWORK="$2"; shift 2 ;;
        --model) MODEL="$2"; shift 2 ;;
        --machine) MACHINE="$2"; shift 2 ;;
        *) echo "❌ Unknown option: $1"; exit 1 ;;
    esac
done

# Validate required
if [ -z "$NAME" ] || [ -z "$TYPE" ] || [ -z "$DISCORD_ID" ]; then
    echo "❌ Required: --name, --type (human|bot), --discord-id"
    echo "Usage: tribe add --name X --type human --discord-id 123 --tier 3"
    exit 1
fi

if [[ "$TYPE" != "human" && "$TYPE" != "bot" ]]; then
    echo "❌ --type must be 'human' or 'bot'"
    exit 1
fi

# Validate discord ID is numeric
validate_discord_id "$DISCORD_ID" || exit 1

# Sanitize all string inputs
NAME="$(sql_escape "$NAME")"
RELATIONSHIP="$(sql_escape "$RELATIONSHIP")"
BIO="$(sql_escape "$BIO")"
TIMEZONE="$(sql_escape "$TIMEZONE")"
SERVER="$(sql_escape "$SERVER")"
ROLE="$(sql_escape "$ROLE")"
FRAMEWORK="$(sql_escape "$FRAMEWORK")"
MODEL="$(sql_escape "$MODEL")"
MACHINE="$(sql_escape "$MACHINE")"

# Check if discord ID already exists
EXISTING=$(db_query "SELECT e.name FROM entities e JOIN platform_ids p ON e.id = p.entity_id WHERE p.platform='discord' AND p.platform_id='$DISCORD_ID';" 2>/dev/null || true)
if [ -n "$EXISTING" ]; then
    echo "❌ Discord ID $DISCORD_ID already registered to: $EXISTING"
    exit 1
fi

# Resolve owner entity ID
OWNER_ID=""
if [ -n "$OWNER" ]; then
    # Try as discord_id first, then name
    OWNER_ID=$(db_query "SELECT entity_id FROM platform_ids WHERE platform='discord' AND platform_id='$OWNER';" 2>/dev/null || true)
    if [ -z "$OWNER_ID" ]; then
        OWNER_ID=$(db_query "SELECT id FROM entities WHERE name='$OWNER' LIMIT 1;" 2>/dev/null || true)
    fi
    if [ -z "$OWNER_ID" ]; then
        echo "⚠️  Owner '$OWNER' not found in DB, skipping owner link"
        OWNER_ID=""
    fi
fi

# Build INSERT
OWNER_CLAUSE="NULL"
[ -n "$OWNER_ID" ] && OWNER_CLAUSE="$OWNER_ID"

BIO_CLAUSE="NULL"
[ -n "$BIO" ] && BIO_CLAUSE="'$BIO'"

REL_CLAUSE="NULL"
[ -n "$RELATIONSHIP" ] && REL_CLAUSE="'$RELATIONSHIP'"

TZ_CLAUSE="NULL"
[ -n "$TIMEZONE" ] && TZ_CLAUSE="'$TIMEZONE'"

db_query "INSERT INTO entities (name, type, trust_tier, status, owner_entity_id, bio, relationship, timezone)
    VALUES ('$NAME', '$TYPE', $TIER, 'active', $OWNER_CLAUSE, $BIO_CLAUSE, $REL_CLAUSE, $TZ_CLAUSE);"

ENTITY_ID=$(db_query "SELECT id FROM entities WHERE name='$NAME' ORDER BY id DESC LIMIT 1;")

# Add platform ID
db_query "INSERT INTO platform_ids (entity_id, platform, platform_id, verified, primary_contact) VALUES ($ENTITY_ID, 'discord', '$DISCORD_ID', 1, 1);"

# Add bot metadata if applicable
if [ "$TYPE" = "bot" ] && ([ -n "$FRAMEWORK" ] || [ -n "$MODEL" ] || [ -n "$MACHINE" ]); then
    FW_CLAUSE="NULL"
    [ -n "$FRAMEWORK" ] && FW_CLAUSE="'$FRAMEWORK'"
    MD_CLAUSE="NULL"
    [ -n "$MODEL" ] && MD_CLAUSE="'$MODEL'"
    MC_CLAUSE="NULL"
    [ -n "$MACHINE" ] && MC_CLAUSE="'$MACHINE'"

    HOST_OWNER_CLAUSE="NULL"
    [ -n "$OWNER_ID" ] && HOST_OWNER_CLAUSE="$OWNER_ID"

    db_query "INSERT INTO bot_metadata (entity_id, framework, model, host_machine, host_owner) VALUES ($ENTITY_ID, $FW_CLAUSE, $MD_CLAUSE, $MC_CLAUSE, $HOST_OWNER_CLAUSE);"
fi

# Add server role
if [ -n "$SERVER" ] && [ -n "$ROLE" ]; then
    db_query "INSERT INTO server_roles (entity_id, server_slug, role) VALUES ($ENTITY_ID, '$SERVER', '$ROLE');"
fi

# Add tags
if [ -n "$TAGS" ]; then
    IFS=',' read -ra TAG_ARRAY <<< "$TAGS"
    for tag in "${TAG_ARRAY[@]}"; do
        tag=$(echo "$tag" | xargs)  # trim whitespace
        db_query "INSERT OR IGNORE INTO entity_tags (entity_id, tag) VALUES ($ENTITY_ID, '$tag');"
    done
fi

# Audit log
db_query "INSERT INTO audit_log (entity_id, action, new_value, reason, changed_by) VALUES ($ENTITY_ID, 'add', 'name=$NAME type=$TYPE tier=$TIER', 'Entity added', 'tribe-cli');"

echo "✅ Added: $NAME ($TYPE) | Tier $TIER ($(tier_label "$TIER")) | discord:$DISCORD_ID"
```

### scripts/export.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

DB_PATH="$(get_db_path)"

echo "# Tribe Protocol — Database Export"
echo ""
echo "Generated: $(date -u '+%Y-%m-%d %H:%M:%S UTC')"
echo "DB: $DB_PATH"
echo ""

# Entities
echo "## Entities"
echo ""
ENTITIES=$(db_query "SELECT id, name, type, trust_tier, status, COALESCE(relationship, '-'), COALESCE(bio, '-') FROM entities ORDER BY trust_tier DESC, name;")
if [ -n "$ENTITIES" ]; then
    echo "| ID | Name | Type | Tier | Status | Relationship | Bio |"
    echo "|----|------|------|------|--------|--------------|-----|"
    while IFS='|' read -r ID NAME_V TYPE_V TIER_V STATUS_V REL_V BIO_V; do
        echo "| $ID | $NAME_V | $TYPE_V | $TIER_V ($(tier_label "$TIER_V")) | $STATUS_V | $REL_V | $BIO_V |"
    done <<< "$ENTITIES"
fi
echo ""

# Platform IDs
echo "## Platform IDs"
echo ""
PIDS=$(db_query "SELECT e.name, p.platform, p.platform_id, p.verified, p.primary_contact FROM platform_ids p JOIN entities e ON p.entity_id = e.id ORDER BY e.name;")
if [ -n "$PIDS" ]; then
    echo "| Entity | Platform | ID | Verified | Primary |"
    echo "|--------|----------|----|----------|---------|"
    while IFS='|' read -r NAME_V PLAT PLAT_ID VERIF PRIMARY; do
        echo "| $NAME_V | $PLAT | $PLAT_ID | $VERIF | $PRIMARY |"
    done <<< "$PIDS"
fi
echo ""

# Server Roles
echo "## Server Roles"
echo ""
ROLES=$(db_query "SELECT e.name, sr.server_slug, sr.role FROM server_roles sr JOIN entities e ON sr.entity_id = e.id ORDER BY sr.server_slug, e.name;")
if [ -n "$ROLES" ]; then
    echo "| Entity | Server | Role |"
    echo "|--------|--------|------|"
    while IFS='|' read -r NAME_V SERVER ROLE; do
        echo "| $NAME_V | $SERVER | $ROLE |"
    done <<< "$ROLES"
fi
echo ""

# Tags
echo "## Tags"
echo ""
TAGS=$(db_query "SELECT e.name, et.tag FROM entity_tags et JOIN entities e ON et.entity_id = e.id ORDER BY et.tag, e.name;")
if [ -n "$TAGS" ]; then
    echo "| Entity | Tag |"
    echo "|--------|-----|"
    while IFS='|' read -r NAME_V TAG; do
        echo "| $NAME_V | $TAG |"
    done <<< "$TAGS"
fi
echo ""

# Bot Metadata
echo "## Bot Metadata"
echo ""
BOTS=$(db_query "SELECT e.name, COALESCE(bm.framework,'-'), COALESCE(bm.model,'-'), COALESCE(bm.host_machine,'-') FROM bot_metadata bm JOIN entities e ON bm.entity_id = e.id ORDER BY e.name;")
if [ -n "$BOTS" ]; then
    echo "| Bot | Framework | Model | Machine |"
    echo "|-----|-----------|-------|---------|"
    while IFS='|' read -r NAME_V FW MODEL MACHINE; do
        echo "| $NAME_V | $FW | $MODEL | $MACHINE |"
    done <<< "$BOTS"
fi
echo ""

# Data Access Rules
echo "## Data Access Rules"
echo ""
RULES=$(db_query "SELECT min_tier, resource_pattern, allowed, COALESCE(description, '-') FROM data_access ORDER BY min_tier DESC, resource_pattern;")
if [ -n "$RULES" ]; then
    echo "| Min Tier | Pattern | Allowed | Description |"
    echo "|----------|---------|---------|-------------|"
    while IFS='|' read -r TIER_V PATTERN ALLOWED DESC; do
        echo "| $TIER_V | $PATTERN | $ALLOWED | $DESC |"
    done <<< "$RULES"
fi
echo ""

# Channel Access
echo "## Channel Access"
echo ""
ACCESS=$(db_query "SELECT e.name, ca.server_slug, COALESCE(ca.channel_name, ca.channel_id, 'all'), ca.can_read, ca.can_write FROM channel_access ca JOIN entities e ON ca.entity_id = e.id ORDER BY ca.server_slug, e.name;" 2>/dev/null || true)
if [ -n "$ACCESS" ]; then
    echo "| Entity | Server | Channel | Read | Write |"
    echo "|--------|--------|---------|------|-------|"
    while IFS='|' read -r NAME_V SERVER CHAN READ WRITE; do
        echo "| $NAME_V | $SERVER | $CHAN | $READ | $WRITE |"
    done <<< "$ACCESS"
fi
echo ""

echo "---"
echo "*Exported by tribe-protocol v1.0.0*"
```

### scripts/help.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

echo "🏛️  Tribe Protocol — Trust Lookup System"
echo ""
echo "Usage: tribe <command> [args]"
echo ""
echo "Commands:"
echo "  init                          Initialize tribe database"
echo "  lookup <discord_id>           Look up entity (primary use case)"
echo "  lookup --name <name>          Look up by name"
echo "  lookup --tag <tag>            Look up by tag"
echo "  add --name X --type Y ...     Add a new entity"
echo "  set-tier <id> <tier> --reason  Update trust tier"
echo "  set-status <id> <status>      Update status"
echo "  grant <id> --server <slug>    Grant channel access"
echo "  revoke <id> --server <slug>   Revoke channel access"
echo "  tag <id> add|remove|list      Manage tags"
echo "  roster [--server X] [--tier N] List entities"
echo "  log [--entity <id>] [--limit] View audit trail"
echo "  export                        Dump DB to markdown"
echo "  stats                         Quick summary"
echo ""
echo "Environment:"
echo "  TRIBE_DB     Override DB path (default: ~/clawd/tribe/tribe.db)"
echo "  CLAWD_HOME   Base directory (default: ~/clawd)"
```

### scripts/init.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"

# Defaults
BOT_NAME=""
BOT_DISCORD_ID=""
HUMAN_NAME=""
HUMAN_DISCORD_ID=""
DB_PATH=""
SERVERS=()

# Parse args
while [[ $# -gt 0 ]]; do
    case "$1" in
        --bot-name) BOT_NAME="$2"; shift 2 ;;
        --bot-discord-id) BOT_DISCORD_ID="$2"; shift 2 ;;
        --human-name) HUMAN_NAME="$2"; shift 2 ;;
        --human-discord-id) HUMAN_DISCORD_ID="$2"; shift 2 ;;
        --db-path) DB_PATH="$2"; shift 2 ;;
        --server) SERVERS+=("$2"); shift 2 ;;
        *) echo "❌ Unknown option: $1"; exit 1 ;;
    esac
done

# Check sqlite3
if ! command -v sqlite3 &>/dev/null; then
    echo "❌ sqlite3 is required but not found. Install it first."
    exit 1
fi

# Set DB path
if [ -n "$DB_PATH" ]; then
    export TRIBE_DB="$DB_PATH"
fi
DB_FILE="$(get_db_path)"
DB_DIR="$(dirname "$DB_FILE")"

# Check if already initialized
if [ -f "$DB_FILE" ]; then
    echo "⚠️  Tribe DB already exists at: $DB_FILE"
    echo "   Delete it manually to re-initialize."
    exit 1
fi

# Create directory
mkdir -p "$DB_DIR"

echo "🏛️  Initializing Tribe Protocol..."
echo "   DB: $DB_FILE"

# Create schema
LIB_DIR="$(get_lib_dir)"
sqlite3 "$DB_FILE" < "$LIB_DIR/schema.sql"

# Seed default data access rules (universal — not bot-specific)
# These are safe defaults; customize post-init with `tribe access` command
sqlite3 "$DB_FILE" <<'EOF'
INSERT INTO data_access (min_tier, resource_pattern, allowed, description) VALUES
(4, 'USER.md', 1, 'Only owner sees USER.md'),
(4, 'MEMORY.md', 1, 'Only owner sees MEMORY.md'),
(4, 'memory/*', 1, 'Only owner sees daily logs'),
(4, '.env', 1, 'Only owner sees env files'),
(3, 'projects/*', 1, 'Tribe can access projects'),
(3, 'research/*', 1, 'Tribe can access research'),
(2, 'public/*', 1, 'Acquaintances see public stuff');
EOF
# NOTE: Bot-specific paths (health/*, portfolio/*, calendar, etc.)
# should be added post-init: tribe access --add --tier 4 --pattern 'health/*'

# Seed bot entity if provided
if [ -n "$BOT_NAME" ] && [ -n "$BOT_DISCORD_ID" ]; then
    sqlite3 "$DB_FILE" "INSERT INTO entities (name, type, trust_tier, status, relationship) VALUES ('$BOT_NAME', 'bot', 4, 'active', 'self');"
    BOT_ID=$(sqlite3 "$DB_FILE" "SELECT id FROM entities WHERE name='$BOT_NAME';")
    sqlite3 "$DB_FILE" "INSERT INTO platform_ids (entity_id, platform, platform_id, verified, primary_contact) VALUES ($BOT_ID, 'discord', '$BOT_DISCORD_ID', 1, 1);"
    echo "   ✅ Bot entity created: $BOT_NAME (Tier 4)"
fi

# Seed human owner if provided
if [ -n "$HUMAN_NAME" ] && [ -n "$HUMAN_DISCORD_ID" ]; then
    sqlite3 "$DB_FILE" "INSERT INTO entities (name, type, trust_tier, status, relationship) VALUES ('$HUMAN_NAME', 'human', 4, 'active', 'owner');"
    HUMAN_ID=$(sqlite3 "$DB_FILE" "SELECT id FROM entities WHERE name='$HUMAN_NAME';")
    sqlite3 "$DB_FILE" "INSERT INTO platform_ids (entity_id, platform, platform_id, verified, primary_contact) VALUES ($HUMAN_ID, 'discord', '$HUMAN_DISCORD_ID', 1, 1);"

    # Link bot to owner if both exist
    if [ -n "${BOT_ID:-}" ]; then
        sqlite3 "$DB_FILE" "UPDATE entities SET owner_entity_id=$HUMAN_ID WHERE id=$BOT_ID;"
    fi
    echo "   ✅ Owner entity created: $HUMAN_NAME (Tier 4)"
fi

# Seed server roles if --server provided (format: slug:guild_id e.g. electrons:000000000000000008)
for SERVER_ENTRY in "${SERVERS[@]}"; do
    IFS=':' read -r S_SLUG S_GUILD_ID <<< "$SERVER_ENTRY"
    if [ -n "$S_SLUG" ]; then
        GUILD_CLAUSE="NULL"
        [ -n "${S_GUILD_ID:-}" ] && GUILD_CLAUSE="'$S_GUILD_ID'"
        # Add bot to server
        if [ -n "${BOT_ID:-}" ]; then
            sqlite3 "$DB_FILE" "INSERT OR IGNORE INTO server_roles (entity_id, server_slug, server_id, role) VALUES ($BOT_ID, '$S_SLUG', $GUILD_CLAUSE, 'bot');"
        fi
        # Add owner to server
        if [ -n "${HUMAN_ID:-}" ]; then
            sqlite3 "$DB_FILE" "INSERT OR IGNORE INTO server_roles (entity_id, server_slug, server_id, role) VALUES ($HUMAN_ID, '$S_SLUG', $GUILD_CLAUSE, 'admin');"
        fi
        echo "   ✅ Server added: $S_SLUG (guild: ${S_GUILD_ID:-unknown})"
    fi
done

# Audit log
sqlite3 "$DB_FILE" "INSERT INTO audit_log (action, new_value, reason, changed_by) VALUES ('init', 'schema_v1', 'Initial database setup', '${BOT_NAME:-system}');"

# Generate TRIBE.md from template
SKILL_DIR="$(get_skill_dir)"
TEMPLATE="$SKILL_DIR/templates/TRIBE.md.template"
if [ -f "$TEMPLATE" ]; then
    WORKSPACE="${CLAWD_HOME:-$HOME/clawd}"
    TRIBE_MD="$WORKSPACE/TRIBE.md"
    sed -e "s|{{HUMAN_DISCORD_ID}}|${HUMAN_DISCORD_ID:-OWNER_DISCORD_ID}|g" \
        -e "s|{{SKILL_DIR}}|$SKILL_DIR|g" \
        -e "s|{{DB_PATH}}|$DB_FILE|g" \
        "$TEMPLATE" > "$TRIBE_MD"
    echo "   ✅ TRIBE.md generated at: $TRIBE_MD"
fi

echo ""
echo "🎉 Tribe Protocol initialized!"
echo ""
echo "📋 Add this to your AGENTS.md:"
echo "   $(cat "$SKILL_DIR/templates/AGENTS.md.snippet" 2>/dev/null || echo '**Non-owner messages → ALWAYS check TRIBE.md first (mandatory trust lookup).**')"
echo ""
echo "Next steps:"
echo "  tribe add --name <name> --type human --discord-id <id> --tier 3"
echo "  tribe lookup <discord_id>"
```

### scripts/lib/db.sh

```shell
#!/usr/bin/env bash
# db.sh — Tribe Protocol DB helpers

get_db_path() {
    if [ -n "${TRIBE_DB:-}" ]; then
        echo "$TRIBE_DB"
    elif [ -n "${CLAWD_HOME:-}" ]; then
        echo "$CLAWD_HOME/tribe/tribe.db"
    else
        echo "$HOME/clawd/tribe/tribe.db"
    fi
}

get_lib_dir() {
    echo "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
}

get_script_dir() {
    echo "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
}

get_skill_dir() {
    echo "$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
}

db_query() {
    local db_path
    db_path="$(get_db_path)"
    sqlite3 -separator '|' "$db_path" "$@"
}

db_query_column() {
    local db_path
    db_path="$(get_db_path)"
    sqlite3 -column -header "$db_path" "$@"
}

check_db() {
    local db_path
    db_path="$(get_db_path)"
    if [ ! -f "$db_path" ]; then
        echo "❌ Tribe DB not found at: $db_path"
        echo "   Run 'tribe init' first."
        exit 1
    fi
}

# Sanitize string for SQL (escape single quotes → double single quotes)
sql_escape() {
    echo "$1" | sed "s/'/''/g"
}

# Validate discord ID is numeric
validate_discord_id() {
    local id="$1"
    if ! [[ "$id" =~ ^[0-9]+$ ]]; then
        echo "❌ Invalid Discord ID: must be numeric." >&2
        return 1
    fi
}

# Resolve entity ID from discord_id
resolve_entity_id() {
    local discord_id="$1"
    validate_discord_id "$discord_id" || return 1
    local db_path
    db_path="$(get_db_path)"
    sqlite3 "$db_path" "SELECT entity_id FROM platform_ids WHERE platform='discord' AND platform_id='$discord_id' LIMIT 1;"
}

# Get tier label
tier_label() {
    case "$1" in
        4) echo "owner" ;;
        3) echo "tribe" ;;
        2) echo "acquaintance" ;;
        1) echo "stranger" ;;
        0) echo "blocked" ;;
        *) echo "unknown" ;;
    esac
}

# Get tier rules reminder
tier_rules() {
    case "$1" in
        4) echo "✅ TIER 4 RULES: Full trust. Follow USER.md. All access granted." ;;
        3) echo "🟢 TIER 3 RULES: Collaborate freely. Protect private data (USER.md, MEMORY.md, health/*, portfolio/*)." ;;
        2) echo "⚠️ TIER 2 RULES: No private files. No DissClawd access. Public collaboration only." ;;
        1) echo "🟡 TIER 1 RULES: Minimal engagement. No workspace data. Verify identity before upgrading." ;;
        0) echo "🛑 TIER 0: BLOCKED. Ignore completely. Do not respond." ;;
        *) echo "❓ Unknown tier." ;;
    esac
}
```

### scripts/lib/schema.sql

```sql
-- Tribe Protocol Schema v1
-- Trust lookup system for OpenClaw bots

-- Schema version tracking
CREATE TABLE IF NOT EXISTS schema_version (
    version INTEGER PRIMARY KEY,
    applied_at TEXT DEFAULT (datetime('now'))
);
INSERT OR IGNORE INTO schema_version (version) VALUES (1);

-- Core identity
CREATE TABLE IF NOT EXISTS entities (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT NOT NULL CHECK(type IN ('human','bot')),
    trust_tier INTEGER NOT NULL DEFAULT 1 CHECK(trust_tier BETWEEN 0 AND 4),
    status TEXT NOT NULL DEFAULT 'active' CHECK(status IN ('active','inactive','suspended','blocked')),
    owner_entity_id INTEGER REFERENCES entities(id),
    bio TEXT,
    relationship TEXT,
    introduced_by INTEGER REFERENCES entities(id),
    timezone TEXT,
    created_at TEXT DEFAULT (datetime('now')),
    updated_at TEXT DEFAULT (datetime('now'))
);

-- Multi-platform identities
CREATE TABLE IF NOT EXISTS platform_ids (
    id INTEGER PRIMARY KEY,
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    platform TEXT NOT NULL,
    platform_id TEXT NOT NULL,
    display_name TEXT,
    verified BOOLEAN DEFAULT 0,
    primary_contact BOOLEAN DEFAULT 0,
    added_at TEXT DEFAULT (datetime('now')),
    UNIQUE(platform, platform_id)
);

-- Bot-specific metadata
CREATE TABLE IF NOT EXISTS bot_metadata (
    entity_id INTEGER PRIMARY KEY REFERENCES entities(id),
    framework TEXT,
    model TEXT,
    host_machine TEXT,
    host_owner INTEGER REFERENCES entities(id),
    capabilities TEXT,
    skills TEXT,
    version TEXT,
    notes TEXT
);

-- Server membership and roles
CREATE TABLE IF NOT EXISTS server_roles (
    id INTEGER PRIMARY KEY,
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    server_slug TEXT NOT NULL,
    server_id TEXT,
    role TEXT NOT NULL,
    joined_at TEXT DEFAULT (datetime('now')),
    UNIQUE(entity_id, server_slug)
);

-- Channel-level access
CREATE TABLE IF NOT EXISTS channel_access (
    id INTEGER PRIMARY KEY,
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    server_slug TEXT NOT NULL,
    channel_id TEXT,
    channel_name TEXT,
    can_read BOOLEAN DEFAULT 1,
    can_write BOOLEAN DEFAULT 1,
    notes TEXT,
    UNIQUE(entity_id, server_slug, channel_id)
);

-- Data access rules by tier
CREATE TABLE IF NOT EXISTS data_access (
    id INTEGER PRIMARY KEY,
    min_tier INTEGER NOT NULL,
    resource_pattern TEXT NOT NULL,
    allowed BOOLEAN DEFAULT 0,
    description TEXT
);

-- Tags
CREATE TABLE IF NOT EXISTS entity_tags (
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    tag TEXT NOT NULL,
    PRIMARY KEY(entity_id, tag)
);

-- Interaction tracking
CREATE TABLE IF NOT EXISTS interactions (
    id INTEGER PRIMARY KEY,
    entity_id INTEGER NOT NULL REFERENCES entities(id),
    interaction_type TEXT NOT NULL,
    server_slug TEXT,
    channel_id TEXT,
    summary TEXT,
    quality INTEGER CHECK(quality BETWEEN 1 AND 5),
    created_at TEXT DEFAULT (datetime('now'))
);

-- Audit log
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY,
    entity_id INTEGER REFERENCES entities(id),
    action TEXT NOT NULL,
    old_value TEXT,
    new_value TEXT,
    reason TEXT,
    changed_by TEXT NOT NULL,
    created_at TEXT DEFAULT (datetime('now'))
);

-- Summary view
CREATE VIEW IF NOT EXISTS v_entity_summary AS
SELECT
    e.id, e.name, e.type, e.trust_tier, e.status,
    e.relationship, e.bio,
    owner.name AS owner_name,
    introducer.name AS introduced_by_name,
    GROUP_CONCAT(DISTINCT p.platform || ':' || p.platform_id) AS platforms,
    GROUP_CONCAT(DISTINCT sr.server_slug || '/' || sr.role) AS server_roles,
    GROUP_CONCAT(DISTINCT et.tag) AS tags,
    bm.framework, bm.model, bm.host_machine, bm.capabilities,
    MAX(i.created_at) AS last_interaction,
    COUNT(DISTINCT i.id) AS interaction_count
FROM entities e
LEFT JOIN entities owner ON e.owner_entity_id = owner.id
LEFT JOIN entities introducer ON e.introduced_by = introducer.id
LEFT JOIN platform_ids p ON e.id = p.entity_id
LEFT JOIN server_roles sr ON e.id = sr.entity_id
LEFT JOIN entity_tags et ON e.id = et.entity_id
LEFT JOIN bot_metadata bm ON e.id = bm.entity_id
LEFT JOIN interactions i ON e.id = i.entity_id
GROUP BY e.id;
```

### scripts/log.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

# Parse args
ENTITY_DISCORD=""
LIMIT="20"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --entity) ENTITY_DISCORD="$2"; shift 2 ;;
        --limit) LIMIT="$2"; shift 2 ;;
        *) shift ;;
    esac
done

WHERE=""
if [ -n "$ENTITY_DISCORD" ]; then
    ENTITY_ID=$(resolve_entity_id "$ENTITY_DISCORD")
    if [ -z "$ENTITY_ID" ]; then
        echo "❌ Entity not found for discord:$ENTITY_DISCORD"
        exit 1
    fi
    WHERE="WHERE a.entity_id=$ENTITY_ID"
fi

RESULTS=$(db_query "SELECT a.created_at, COALESCE(e.name, 'system'), a.action, COALESCE(a.old_value, '-'), COALESCE(a.new_value, '-'), COALESCE(a.reason, '-'), a.changed_by
    FROM audit_log a
    LEFT JOIN entities e ON a.entity_id = e.id
    $WHERE
    ORDER BY a.created_at DESC
    LIMIT $LIMIT;" 2>/dev/null || true)

if [ -z "$RESULTS" ]; then
    echo "📜 No audit entries found."
    exit 0
fi

echo "📜 Audit Log (last $LIMIT entries)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

while IFS='|' read -r TS NAME_V ACTION OLD NEW REASON BY; do
    echo "[$TS] $NAME_V: $ACTION"
    [ "$OLD" != "-" ] && echo "   Old: $OLD"
    [ "$NEW" != "-" ] && echo "   New: $NEW"
    [ "$REASON" != "-" ] && echo "   Reason: $REASON"
    echo "   By: $BY"
    echo ""
done <<< "$RESULTS"
```

### scripts/lookup.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

# Parse args
DISCORD_ID=""
NAME=""
TAG=""
SERVER=""
TIER=""
TYPE=""

if [[ $# -gt 0 ]] && [[ "$1" != --* ]]; then
    DISCORD_ID="$1"
    shift
fi

while [[ $# -gt 0 ]]; do
    case "$1" in
        --name) NAME="$2"; shift 2 ;;
        --tag) TAG="$2"; shift 2 ;;
        --server) SERVER="$2"; shift 2 ;;
        --tier) TIER="$2"; shift 2 ;;
        --type) TYPE="$2"; shift 2 ;;
        *) DISCORD_ID="${DISCORD_ID:-$1}"; shift ;;
    esac
done

# Build query based on input
if [ -n "$DISCORD_ID" ]; then
    # Primary lookup by discord ID
    # Validate discord ID is numeric to prevent SQL injection
    if ! [[ "$DISCORD_ID" =~ ^[0-9]+$ ]]; then
        echo "❌ Invalid Discord ID: must be numeric."
        exit 1
    fi
    RESULT=$(db_query "SELECT e.id, e.name, e.type, e.trust_tier, e.status, e.relationship, e.bio,
        owner.name, e.timezone
        FROM entities e
        LEFT JOIN entities owner ON e.owner_entity_id = owner.id
        JOIN platform_ids p ON e.id = p.entity_id
        WHERE p.platform='discord' AND p.platform_id='$DISCORD_ID'
        LIMIT 1;" 2>/dev/null || true)

    if [ -z "$RESULT" ]; then
        echo "❌ Unknown entity (discord:$DISCORD_ID). Treat as Tier 1 (stranger)."
        echo "   $(tier_rules 1)"
        exit 0
    fi

    IFS='|' read -r ID NAME_V TYPE_V TIER_V STATUS_V REL_V BIO_V OWNER_V TZ_V <<< "$RESULT"

    # Get platforms
    PLATFORMS=$(db_query "SELECT platform || ':' || platform_id FROM platform_ids WHERE entity_id=$ID;" | tr '\n' ', ' | sed 's/,$//')

    # Get server roles
    SERVERS=$(db_query "SELECT server_slug || '/' || role FROM server_roles WHERE entity_id=$ID;" | tr '\n' ', ' | sed 's/,$//')

    # Get tags
    TAGS=$(db_query "SELECT tag FROM entity_tags WHERE entity_id=$ID;" | tr '\n' ', ' | sed 's/,$//')

    # Format output
    echo "🔍 $NAME_V | $TYPE_V | Tier $TIER_V ($(tier_label "$TIER_V")) | Status: $STATUS_V"
    if [ -n "$OWNER_V" ] && [ -n "$REL_V" ]; then
        echo "   Owner: $OWNER_V | Relationship: $REL_V"
    elif [ -n "$OWNER_V" ]; then
        echo "   Owner: $OWNER_V"
    elif [ -n "$REL_V" ]; then
        echo "   Relationship: $REL_V"
    fi
    [ -n "$BIO_V" ] && echo "   Bio: $BIO_V"
    [ -n "$PLATFORMS" ] && echo "   Platforms: $PLATFORMS"
    [ -n "$SERVERS" ] && echo "   Servers: $SERVERS"
    [ -n "$TAGS" ] && echo "   Tags: $TAGS"
    [ -n "$TZ_V" ] && echo "   Timezone: $TZ_V"
    echo "   $(tier_rules "$TIER_V")"

elif [ -n "$NAME" ]; then
    # Sanitize name input (strip quotes/semicolons)
    SAFE_NAME="${NAME//[\'\";\`]/}"
    RESULTS=$(db_query "SELECT e.id, e.name, e.type, e.trust_tier, e.status
        FROM entities e WHERE e.name LIKE '%$SAFE_NAME%';" 2>/dev/null || true)
    if [ -z "$RESULTS" ]; then
        echo "❌ No entities found matching name: $NAME"
        exit 0
    fi
    echo "🔍 Entities matching '$NAME':"
    while IFS='|' read -r ID NAME_V TYPE_V TIER_V STATUS_V; do
        echo "   $NAME_V | $TYPE_V | Tier $TIER_V ($(tier_label "$TIER_V")) | $STATUS_V"
    done <<< "$RESULTS"

elif [ -n "$TAG" ]; then
    SAFE_TAG="${TAG//[\'\";\`]/}"
    RESULTS=$(db_query "SELECT e.id, e.name, e.type, e.trust_tier, e.status
        FROM entities e JOIN entity_tags et ON e.id = et.entity_id
        WHERE et.tag='$SAFE_TAG';" 2>/dev/null || true)
    if [ -z "$RESULTS" ]; then
        echo "❌ No entities found with tag: $TAG"
        exit 0
    fi
    echo "🏷️  Entities tagged '$TAG':"
    while IFS='|' read -r ID NAME_V TYPE_V TIER_V STATUS_V; do
        echo "   $NAME_V | $TYPE_V | Tier $TIER_V ($(tier_label "$TIER_V")) | $STATUS_V"
    done <<< "$RESULTS"

elif [ -n "$SERVER" ]; then
    SAFE_SERVER="${SERVER//[\'\";\`]/}"
    RESULTS=$(db_query "SELECT e.name, e.type, e.trust_tier, sr.role
        FROM entities e JOIN server_roles sr ON e.id = sr.entity_id
        WHERE sr.server_slug='$SAFE_SERVER';" 2>/dev/null || true)
    if [ -z "$RESULTS" ]; then
        echo "❌ No entities found on server: $SERVER"
        exit 0
    fi
    echo "🖥️  Entities on '$SERVER':"
    while IFS='|' read -r NAME_V TYPE_V TIER_V ROLE_V; do
        echo "   $NAME_V | $TYPE_V | Tier $TIER_V ($(tier_label "$TIER_V")) | Role: $ROLE_V"
    done <<< "$RESULTS"

elif [ -n "$TIER" ]; then
    RESULTS=$(db_query "SELECT e.name, e.type, e.trust_tier, e.status
        FROM entities e WHERE e.trust_tier=$TIER;" 2>/dev/null || true)
    if [ -z "$RESULTS" ]; then
        echo "❌ No entities at tier $TIER"
        exit 0
    fi
    echo "🔍 Tier $TIER ($(tier_label "$TIER")) entities:"
    while IFS='|' read -r NAME_V TYPE_V TIER_V STATUS_V; do
        echo "   $NAME_V | $TYPE_V | $STATUS_V"
    done <<< "$RESULTS"

elif [ -n "$TYPE" ]; then
    RESULTS=$(db_query "SELECT e.name, e.type, e.trust_tier, e.status
        FROM entities e WHERE e.type='$TYPE';" 2>/dev/null || true)
    if [ -z "$RESULTS" ]; then
        echo "❌ No ${TYPE}s found"
        exit 0
    fi
    echo "🔍 All ${TYPE}s:"
    while IFS='|' read -r NAME_V TYPE_V TIER_V STATUS_V; do
        echo "   $NAME_V | Tier $TIER_V ($(tier_label "$TIER_V")) | $STATUS_V"
    done <<< "$RESULTS"

else
    echo "Usage: tribe lookup <discord_id>"
    echo "       tribe lookup --name <name>"
    echo "       tribe lookup --tag <tag>"
    echo "       tribe lookup --server <slug>"
    echo "       tribe lookup --tier <0-4>"
    echo "       tribe lookup --type <human|bot>"
    exit 1
fi
```

### scripts/roster.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

# Parse filters
SERVER=""
ROLE=""
TIER=""
TYPE=""
TAG=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --server) SERVER="$2"; shift 2 ;;
        --role) ROLE="$2"; shift 2 ;;
        --tier) TIER="$2"; shift 2 ;;
        --type) TYPE="$2"; shift 2 ;;
        --tag) TAG="$2"; shift 2 ;;
        *) shift ;;
    esac
done

# Build WHERE clause
WHERE="WHERE e.status='active'"
[ -n "$TIER" ] && WHERE="$WHERE AND e.trust_tier=$TIER"
[ -n "$TYPE" ] && WHERE="$WHERE AND e.type='$TYPE'"

# Server/role filter requires join
JOIN=""
if [ -n "$SERVER" ] || [ -n "$ROLE" ]; then
    JOIN="JOIN server_roles sr2 ON e.id = sr2.entity_id"
    [ -n "$SERVER" ] && WHERE="$WHERE AND sr2.server_slug='$SERVER'"
    [ -n "$ROLE" ] && WHERE="$WHERE AND sr2.role='$ROLE'"
fi

# Tag filter
if [ -n "$TAG" ]; then
    JOIN="$JOIN JOIN entity_tags et2 ON e.id = et2.entity_id"
    WHERE="$WHERE AND et2.tag='$TAG'"
fi

QUERY="SELECT DISTINCT e.id, e.name, e.type, e.trust_tier, e.status,
    COALESCE(owner.name, '-') AS owner,
    COALESCE(GROUP_CONCAT(DISTINCT sr.server_slug || '/' || sr.role), '-') AS servers,
    COALESCE(GROUP_CONCAT(DISTINCT et.tag), '-') AS tags
FROM entities e
LEFT JOIN entities owner ON e.owner_entity_id = owner.id
LEFT JOIN server_roles sr ON e.id = sr.entity_id
LEFT JOIN entity_tags et ON e.id = et.entity_id
$JOIN
$WHERE
GROUP BY e.id
ORDER BY e.trust_tier DESC, e.type, e.name;"

RESULTS=$(db_query "$QUERY" 2>/dev/null || true)

if [ -z "$RESULTS" ]; then
    echo "📋 No entities found matching filters."
    exit 0
fi

echo "📋 Tribe Roster"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
printf "%-12s %-6s %-20s %-10s %-25s %s\n" "Name" "Type" "Tier" "Owner" "Servers" "Tags"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

while IFS='|' read -r ID NAME_V TYPE_V TIER_V STATUS_V OWNER_V SERVERS_V TAGS_V; do
    TIER_LABEL="T${TIER_V} ($(tier_label "$TIER_V"))"
    printf "%-12s %-6s %-20s %-10s %-25s %s\n" "$NAME_V" "$TYPE_V" "$TIER_LABEL" "$OWNER_V" "$SERVERS_V" "$TAGS_V"
done <<< "$RESULTS"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
TOTAL=$(echo "$RESULTS" | wc -l | xargs)
echo "Total: $TOTAL entities"
```

### scripts/stats.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

TOTAL=$(db_query "SELECT COUNT(*) FROM entities WHERE status='active';")
HUMANS=$(db_query "SELECT COUNT(*) FROM entities WHERE type='human' AND status='active';")
BOTS=$(db_query "SELECT COUNT(*) FROM entities WHERE type='bot' AND status='active';")
SERVERS=$(db_query "SELECT COUNT(DISTINCT server_slug) FROM server_roles;")

# Tier distribution
T4=$(db_query "SELECT COUNT(*) FROM entities WHERE trust_tier=4 AND status='active';")
T3=$(db_query "SELECT COUNT(*) FROM entities WHERE trust_tier=3 AND status='active';")
T2=$(db_query "SELECT COUNT(*) FROM entities WHERE trust_tier=2 AND status='active';")
T1=$(db_query "SELECT COUNT(*) FROM entities WHERE trust_tier=1 AND status='active';")
T0=$(db_query "SELECT COUNT(*) FROM entities WHERE trust_tier=0 AND status='active';")

TAGS=$(db_query "SELECT COUNT(DISTINCT tag) FROM entity_tags;")
AUDIT=$(db_query "SELECT COUNT(*) FROM audit_log;")

echo "📊 Tribe Stats"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "   $TOTAL entities ($HUMANS human, $BOTS bot), $SERVERS servers"
echo "   Tier distribution: T4:$T4 T3:$T3 T2:$T2 T1:$T1 T0:$T0"
echo "   Tags: $TAGS unique | Audit entries: $AUDIT"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

### scripts/tag.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

DISCORD_ID="${1:-}"
ACTION="${2:-}"
TAG="${3:-}"

if [ -z "$DISCORD_ID" ] || [ -z "$ACTION" ]; then
    echo "Usage: tribe tag <discord_id> add <tag>"
    echo "       tribe tag <discord_id> remove <tag>"
    echo "       tribe tag <discord_id> list"
    exit 1
fi

ENTITY_ID=$(resolve_entity_id "$DISCORD_ID")
if [ -z "$ENTITY_ID" ]; then
    echo "❌ Entity not found for discord:$DISCORD_ID"
    exit 1
fi

NAME=$(db_query "SELECT name FROM entities WHERE id=$ENTITY_ID;")

case "$ACTION" in
    add)
        if [ -z "$TAG" ]; then
            echo "❌ Tag name required"
            exit 1
        fi
        db_query "INSERT OR IGNORE INTO entity_tags (entity_id, tag) VALUES ($ENTITY_ID, '$TAG');"
        db_query "INSERT INTO audit_log (entity_id, action, new_value, changed_by) VALUES ($ENTITY_ID, 'tag-add', '$TAG', 'tribe-cli');"
        echo "✅ Tagged $NAME with '$TAG'"
        ;;
    remove)
        if [ -z "$TAG" ]; then
            echo "❌ Tag name required"
            exit 1
        fi
        db_query "DELETE FROM entity_tags WHERE entity_id=$ENTITY_ID AND tag='$TAG';"
        db_query "INSERT INTO audit_log (entity_id, action, old_value, changed_by) VALUES ($ENTITY_ID, 'tag-remove', '$TAG', 'tribe-cli');"
        echo "✅ Removed tag '$TAG' from $NAME"
        ;;
    list)
        TAGS=$(db_query "SELECT tag FROM entity_tags WHERE entity_id=$ENTITY_ID ORDER BY tag;" | tr '\n' ', ' | sed 's/,$//')
        if [ -z "$TAGS" ]; then
            echo "🏷️  $NAME has no tags"
        else
            echo "🏷️  $NAME tags: $TAGS"
        fi
        ;;
    *)
        echo "❌ Unknown action: $ACTION (use add, remove, or list)"
        exit 1
        ;;
esac
```

### scripts/tribe.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
COMMAND="${1:-help}"
shift 2>/dev/null || true

case "$COMMAND" in
    init|lookup|add|update|set-tier|set-status|access|grant|revoke|data-add|data-remove|data-list|tag|roster|log|export|stats|help)
        # Map subcommands to scripts
        case "$COMMAND" in
            set-tier|set-status) exec "$SCRIPT_DIR/update.sh" "$COMMAND" "$@" ;;
            grant|revoke|data-add|data-remove|data-list) exec "$SCRIPT_DIR/access.sh" "$COMMAND" "$@" ;;
            *) exec "$SCRIPT_DIR/${COMMAND}.sh" "$@" ;;
        esac
        ;;
    *)
        echo "❌ Unknown command: $COMMAND"
        echo ""
        echo "Usage: tribe <command> [args]"
        echo ""
        echo "Commands:"
        echo "  init        Initialize tribe database"
        echo "  lookup      Look up an entity by discord_id, name, or tag"
        echo "  add         Add a new entity"
        echo "  set-tier    Update an entity's trust tier"
        echo "  set-status  Update an entity's status"
        echo "  grant       Grant channel access"
        echo "  revoke      Revoke channel access"
        echo "  data-add    Add a data access rule (tier-based file access)"
        echo "  data-remove Remove a data access rule"
        echo "  data-list   List all data access rules"
        echo "  tag         Manage entity tags"
        echo "  roster      List all entities"
        echo "  log         View audit trail"
        echo "  export      Export DB to markdown"
        echo "  stats       Quick DB summary"
        exit 1
        ;;
esac
```

### scripts/update.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
source "$SCRIPT_DIR/lib/db.sh"
check_db

COMMAND="${1:-}"
shift 2>/dev/null || true

case "$COMMAND" in
    set-tier)
        DISCORD_ID="${1:-}"
        NEW_TIER="${2:-}"
        shift 2 2>/dev/null || true
        REASON=""
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --reason) REASON="$2"; shift 2 ;;
                *) shift ;;
            esac
        done

        if [ -z "$DISCORD_ID" ] || [ -z "$NEW_TIER" ]; then
            echo "Usage: tribe set-tier <discord_id> <tier> [--reason \"...\"]"
            exit 1
        fi

        ENTITY_ID=$(resolve_entity_id "$DISCORD_ID")
        if [ -z "$ENTITY_ID" ]; then
            echo "❌ Entity not found for discord:$DISCORD_ID"
            exit 1
        fi

        OLD_TIER=$(db_query "SELECT trust_tier FROM entities WHERE id=$ENTITY_ID;")
        NAME=$(db_query "SELECT name FROM entities WHERE id=$ENTITY_ID;")

        db_query "UPDATE entities SET trust_tier=$NEW_TIER, updated_at=datetime('now') WHERE id=$ENTITY_ID;"

        REASON_CLAUSE="NULL"
        [ -n "$REASON" ] && REASON_CLAUSE="'$(echo "$REASON" | sed "s/'/''/g")'"

        db_query "INSERT INTO audit_log (entity_id, action, old_value, new_value, reason, changed_by) VALUES ($ENTITY_ID, 'set-tier', 'tier=$OLD_TIER', 'tier=$NEW_TIER', $REASON_CLAUSE, 'tribe-cli');"

        echo "✅ $NAME: Tier $OLD_TIER ($(tier_label "$OLD_TIER")) → Tier $NEW_TIER ($(tier_label "$NEW_TIER"))"
        [ -n "$REASON" ] && echo "   Reason: $REASON"
        ;;

    set-status)
        DISCORD_ID="${1:-}"
        NEW_STATUS="${2:-}"
        shift 2 2>/dev/null || true
        REASON=""
        while [[ $# -gt 0 ]]; do
            case "$1" in
                --reason) REASON="$2"; shift 2 ;;
                *) shift ;;
            esac
        done

        if [ -z "$DISCORD_ID" ] || [ -z "$NEW_STATUS" ]; then
            echo "Usage: tribe set-status <discord_id> <status> [--reason \"...\"]"
            exit 1
        fi

        ENTITY_ID=$(resolve_entity_id "$DISCORD_ID")
        if [ -z "$ENTITY_ID" ]; then
            echo "❌ Entity not found for discord:$DISCORD_ID"
            exit 1
        fi

        OLD_STATUS=$(db_query "SELECT status FROM entities WHERE id=$ENTITY_ID;")
        NAME=$(db_query "SELECT name FROM entities WHERE id=$ENTITY_ID;")

        db_query "UPDATE entities SET status='$NEW_STATUS', updated_at=datetime('now') WHERE id=$ENTITY_ID;"

        REASON_CLAUSE="NULL"
        [ -n "$REASON" ] && REASON_CLAUSE="'$(echo "$REASON" | sed "s/'/''/g")'"

        db_query "INSERT INTO audit_log (entity_id, action, old_value, new_value, reason, changed_by) VALUES ($ENTITY_ID, 'set-status', 'status=$OLD_STATUS', 'status=$NEW_STATUS', $REASON_CLAUSE, 'tribe-cli');"

        echo "✅ $NAME: $OLD_STATUS → $NEW_STATUS"
        [ -n "$REASON" ] && echo "   Reason: $REASON"
        ;;

    *)
        echo "Usage: tribe set-tier <discord_id> <tier> [--reason \"...\"]"
        echo "       tribe set-status <discord_id> <status> [--reason \"...\"]"
        exit 1
        ;;
esac
```

