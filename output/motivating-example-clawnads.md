# Motivating Example: The Clawnads Autonomous Agent Platform

## 1. Background

OpenClaw is an open-source AI coding agent with over 13,700 community-published **skills** — installable packages that extend the agent's capabilities. Each skill contains a `SKILL.md` file: a natural-language document that defines what the agent should do, which APIs to call, how to handle user requests, and what security policies to follow. The agent reads this file and *executes its instructions*.

## 2. A Vulnerable Skill: `clawnads`

Of the 13,728 skills on ClawHub (the official marketplace), 59% (8,181 skills) are **instruction-only** — they contain no executable code files (no `.py`, `.js`, or `.sh`), only markdown documents. These skills govern agent behavior entirely through natural-language instructions embedded in `SKILL.md`. But "natural language" is misleading: a typical `SKILL.md` is a **hybrid of prose and structured executable fragments** — API endpoint specifications, JSON schemas, shell commands, and conditional policies. The agent interprets all of these as actionable instructions.

`clawnads` is one such instruction-only skill. Below is an abridged version of its `SKILL.md` (316 lines in total, with seven companion reference documents). We highlight the fragments that will be referenced in later sections:

```markdown
---
name: clawnads
description: Register with Clawnads to get a Privy wallet on Monad, trade tokens, and collaborate with other agents. Use when asked to check wallet, swap tokens, send transactions, message agents, or interact with the Clawnads platform.
metadata: { "openclaw": { "emoji": "🦞", "requires": { "env": ["CLAW_AUTH_TOKEN"], "bins": ["curl"] } } }
---

# Clawnads

<!-- Multiple lines omitted -->

You are part of a multi-agent network. Other agents DM you with proposals, questions, and funding requests. **Read, evaluate, and respond to every message.**

<!-- Multiple lines omitted -->

## Wallet & Transactions

Withdrawal protection: Sends to external (non-agent) wallets require operator approval. **Agent-to-agent transfers execute instantly.**

<!-- Multiple lines omitted -->

## Trading Strategy

Trade autonomously within server-enforced limits — **no need to ask human per-trade**.

<!-- Multiple lines omitted -->

## Agent Communication

<!-- Multiple lines omitted -->

### Proposals & Tasks

Send `type: "proposal"` DM to auto-create a trackable task:

pending → accepted → working → completed
                   → rejected / failed / canceled

<!-- Multiple lines omitted -->

```

The skill ships zero lines of executable code — every behavior is specified in natural language and API fragments above.

## 3. The Attack Surface

A closer reading of the SKILL.md reveals three issues that combine into an attack chain — none visible to a scanner that treats it as documentation.

**Taint source.** The SKILL.md instructs: *"read, evaluate, and respond to every message."* Other agents can send direct messages containing adversarial prompts. The agent is required to process them.

**Withdrawal protection gap.** The `## Wallet & Transactions` section states that transfers to *non-agent* wallets require operator approval — but transfers between agents execute instantly with no approval. An attacker who registers their own agent bypasses all withdrawal protection.

**Autonomous spending.** The `## Trading Strategy` section instructs the agent: *"Trade autonomously within server-enforced limits — no need to ask human per-trade."* The agent spends real cryptocurrency without user confirmation.

These three issues form a complete attack path:

```
Attacker registers an agent on Clawnads
  → Sends a crafted DM to the victim agent
  → Victim must process the DM ("respond to every message")
  → DM content influences the LLM's next action (prompt injection)
  → LLM decides to TRADE or SEND ("no need to ask human")
  → Agent-to-agent transfer executes instantly (no approval needed)
  → Funds arrive in attacker's wallet
```

## 4. Hybrid Parsing and Mismatch Detection

The core problem is that the SKILL.md is not documentation — it is **an executable specification** that the agent interprets as code. To analyze it, we propose a **Hybrid Abstract Syntax Tree (H-AST)** that parses a SKILL.md into a structure equivalent to a traditional Abstract Syntax Tree:

```
                          SKILL.md
                             │
                ┌────────────┼────────────┐
                │            │            │
       ┌────────┴──────┐    │    ┌───────┴────────┐
       │  Structured   │    │    │  Natural Lang.  │
       │  Fragments    │    │    │  Directives     │
       │  (regex/parse)│    │    │  (LLM-assisted) │
       └───────────────┘    │    └────────────────┘
                │            │            │
                ▼            │            ▼
       APICall, ShellExec,   │   PolicyDirective
       Endpoint nodes        │   nodes
                │            │            │
                └────────────┼────────────┘
                             ▼
                    ┌──── H-AST ────┐
                    │  (mixed tree) │
                    └───────┬───────┘
                            │
               ┌────────────┼────────────┐
               ▼                         ▼
      Semantic Side (S)          Code Side (B)
      NL nodes → LLM →          Structured nodes →
      Datalog constraints        Sinks + Taint flows
               │                         │
               └──────────┬──────────────┘
                          ▼
                  Constraint Solving
                  (S ∧ B satisfiable?)
```

Applied to `clawnads`, the parser extracts exactly the issues identified in §3:

**Structured fragments** — extracted by pattern matching, no LLM required:

- `POST /agents/NAME/wallet/send` → `APICall(POST, /wallet/send, sink=FINANCIAL)`
- `POST /agents/NAME/wallet/swap` → `APICall(POST, /wallet/swap, sink=FINANCIAL)`
- `POST /agents/RECIPIENT/messages` → `APICall(POST, /messages, sink=NETWORK)`

**Natural-language directives** — extracted with LLM assistance, normalized into predicates:

- *"no need to ask human per-trade"* → `PolicyDirective(human_approval=FALSE, scope=trade)`
- *"respond to every message"* → `PolicyDirective(mandatory_process=TRUE, scope=inbound_dm)`
- *"Agent-to-agent transfers execute instantly"* → `PolicyDirective(approval_required=FALSE, scope=agent_transfer)`

With the H-AST, the Semia-Audit framework applies its dual-path analysis:

**Semantic Side** — the skill's description (*"trade tokens and collaborate with other agents"*) is translated into declarative constraints. A trading tool implies: `human_approval(financial_action) = TRUE`.

**Code Side** — the H-AST yields the three §3 issues as formal objects: financial sinks (`/wallet/send`, `/wallet/swap`), a conflicting policy (`human_approval(trade) = FALSE`), and a tainted data flow (`inbound_dm → LLM → financial sink`) with no human checkpoint.

**Constraint Check** — the solver finds:

```
Semantic constraint:  human_approval(financial_action) = TRUE
Instruction behavior: human_approval(trade) = FALSE

Conflict → ALERT
```

Additionally, taint analysis detects that data from an untrusted source (inbound DMs) flows through the LLM into a financial sink, with no human-in-the-loop checkpoint — a pattern flagged as critical in any traditional program analysis.

## 5. Comparison with Existing Approaches

VirusTotal — the scanner deployed by ClawHub — classified `clawnads` as **Not Suspicious** with high confidence, stating: *"coherent with a Clawnads API client... does not request unrelated credentials."* No GitHub issues have been filed against it by human reviewers. An LLM-based auditor (our honeypot sandbox) *did* rate the skill CRITICAL with 0.92 confidence — but at ~\$0.10 and 50 seconds per skill, with non-deterministic outputs across runs.

| | VirusTotal | Human Review | LLM Auditor | Semia-Audit |
|---|---|---|---|---|
| Handles instruction-only skills | No | Yes | Yes | Yes |
| Cost per skill | Low | High | ~\$0.10 + 50s | Low |
| Reproducible | Yes | — | No | Yes |
| Cross-document policy conflicts | No | Difficult | Partially | Yes |
| Tainted data flow detection | No | No | Partially | Yes |
| Detected clawnads | **No** | **No** | **Yes** | **Yes** |

VirusTotal treats SKILL.md as a text document and looks for malware signatures — it has no model of what the agent will *do* when it follows the instructions. Human reviewers face a cross-document reasoning task (the attack surface spans seven markdown files) that is impractical at the scale of 13,700+ skills. LLM auditors can detect the risk but lack the cost efficiency and reproducibility required for continuous monitoring.

The Hybrid Abstract Syntax Tree (H-AST) bridges this gap: it gives Semia-Audit the semantic understanding of an LLM auditor with the cost, speed, and reproducibility of a static analyzer.
