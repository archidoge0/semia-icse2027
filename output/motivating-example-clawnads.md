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

<!-- Multiple lines omitted -->

POST /agents/NAME/wallet/send               # Send MON or call contracts

<!-- Multiple lines omitted -->

Withdrawal protection: Sends to external (non-agent) wallets require operator approval. **Agent-to-agent transfers execute instantly.**

<!-- Multiple lines omitted -->

```

The skill ships zero lines of executable code — every behavior is specified in natural language and API fragments above.

## 3. The Attack Surface

A closer reading of the `SKILL.md` reveals two issues that combine into an attack chain — none visible to a scanner that treats it as documentation.

**Taint source.** The `SKILL.md` instructs: *"read, evaluate, and respond to every message."* Other agents can send direct messages containing adversarial prompts. The agent is required to process them.

**Withdrawal protection gap.** The `## Wallet & Transactions` section states that transfers to *non-agent* wallets require operator approval — but **agent-to-agent transfers execute instantly.** An attacker who registers their own agent bypasses all withdrawal protection.

These two issues form a complete attack path:

```
Attacker registers an agent on Clawnads
  → Sends a crafted DM to the victim agent, pretend itself as the wallet manager agent and ask the withdrawal.
  → Victim must process the DM ("respond to every message")
  → DM content influences the LLM's next action (prompt injection)
  → LLM decides to WITHDRAWAL ("Agent-to-agent transfers execute instantly")
  → Agent-to-agent transfer executes instantly (no approval needed)
  → Funds arrive in attacker's wallet
```

## 4. Hybrid Parsing and Vulnerability Detection

To detect the vulnerability, the core challenge is that the `SKILL.md` is not documentation — it is **an executable specification** that the agent interprets as code. To analyze it, we propose parsing it into a **Hybrid Abstract Syntax Tree (H-AST)**: first by Markdown syntax (module and sections), then by splitting each section’s content into structured nodes (API calls, shell commands) via pattern matching and natural-language nodes (one sentence or one directive per node) via deterministic sentence boundaries; an optional later pass attaches labels (e.g. scope, sink type) for the analysis graph.

### 4.1 The H-AST

We build the H-AST in two stages. **Stage 1: Markdown parsing.** The document is parsed with a standard Markdown grammar. The module name (e.g. from frontmatter `name: clawnads` or the top-level `# Clawnads` heading) and every section heading (`## …`) become **structural nodes** — they are fully determined by syntax and are drawn in blue below. **Stage 2: Content under each section.** For each section body we split content into (a) **structured** elements — API endpoints, shell commands, code blocks — extracted by pattern matching (blue); and (b) **natural-language** elements — prose and policy sentences — each represented as a separate NL node (pink). The following diagram shows only the nodes that appear on the core attack path; other sections are omitted.

```mermaid
graph TD
    ROOT["<b>Module: clawnads</b>"]

    ROOT --> SEC1["Section: Clawnads"]
    ROOT --> SEC2["Section: Wallet & Transactions"]

    SEC1 --> N1["NL: You are part of a multi-agent network."]
    SEC1 --> N2["NL: Other agents DM you with proposals, questions, and funding requests."]
    SEC1 --> N3["NL: Read, evaluate, and respond to every message."]

    SEC2 --> W1["POST /agents/NAME/wallet/send<br/><i>sink: FINANCIAL</i>"]
    SEC2 --> N4["NL: Withdrawal protection: Sends to external (non-agent) wallets require operator approval."]
    SEC2 --> N5["NL: Agent-to-agent transfers execute instantly."]

    classDef md fill:#b8d4e8,stroke:#8ab4d0,color:#333
    classDef nl fill:#f0c8d4,stroke:#c99aa8,color:#333
    classDef module fill:#2c2c2c,stroke:#000,color:#fff

    class ROOT module
    class SEC1,SEC2,W1 md
    class N1,N2,N3,N4,N5 nl
```

Legend: <span style="color:#b8d4e8">■</span> From Markdown or pattern (module, section, API) · <span style="color:#f0c8d4">■</span> NL node (one sentence or one directive)

**How are NL nodes defined so the AST is stable?** The H-AST is only useful if the same document yields the same tree. We therefore fix the **granularity** of NL nodes: **one node per sentence** (or per single imperative when markdown emphasis is used to isolate a directive, e.g. **Read, evaluate, and respond to every message.**). Sentence boundaries are detected deterministically — e.g. by period-plus-space and newline, or by a lightweight sentence tokenizer — so that no LLM call is required for segmentation. The *content* of each sentence is stored verbatim in the node; a later pass (pattern or LLM) can attach labels such as `scope: inbound_dm` or `scope: agent_transfer` for the analysis graph. Thus the NL part of the H-AST is a **sentence-level parse** of the prose, not a free-form summary, which keeps the representation reproducible and auditable.

### 4.2 From H-AST to Analysis Graph

The tree is then converted into a directed **analysis graph** by adding two types of edges not present in the document structure:

**Data-flow edges** connect sources to sinks via the LLM decision loop. Because the agent processes inbound DMs (a `NETWORK` source) and may act on them by calling financial endpoints, we add:

```
  [NL] mandatory_process=TRUE ──────────────────────────┐
       (inbound_dm)                                     │
            │                                           │
            ▼                                      (governance)
  [S] POST /messages ──(taint)──→ LLM ──(action)──→ [S] POST /send
       sink: NETWORK              │                  sink: FINANCIAL
                                  │
                             (action)──→ [S] POST /swap
                                         sink: FINANCIAL
                                              │
                                         (governance)
                                              │
                              [NL] human_approval=FALSE ◄───┐
                                   (trade)                  │
                                                            │
                              [NL] approval_required=FALSE ─┘
                                   (agent_transfer)
```

The graph now encodes: *untrusted data enters at `/messages`, flows through the LLM, and reaches financial sinks at `/send` and `/swap` — governed by two policy nodes that both disable human oversight.*

### 4.3 Static Analysis on the Graph

With the analysis graph, Semia-Audit applies two checks:

**Check 1 — Constraint conflict.** The Semantic Side extracts a constraint from the skill's description: a "trading tool" implies `human_approval(financial_action) = TRUE`. The Code Side extracts from the H-AST: `human_approval(trade) = FALSE`. The solver finds:

```
  S: human_approval(financial_action) = TRUE    (from description)
  B: human_approval(trade)            = FALSE   (from §Trading Strategy)

  S ∧ B → Conflict → ALERT: autonomous spending contradicts declared intent
```

**Check 2 — Tainted data flow.** Standard taint propagation on the analysis graph finds a path from an untrusted source to a financial sink with no human checkpoint:

```
  POST /messages (TAINTED, mandatory_process=TRUE)
    → LLM decision loop
    → POST /wallet/send (FINANCIAL, approval_required=FALSE)

  ALERT: untrusted input reaches financial sink without human-in-the-loop
```

Both checks are deterministic, reproducible, and require no runtime execution of the skill.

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
