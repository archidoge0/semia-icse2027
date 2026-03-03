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

Detecting the `clawnads` vulnerability requires treating `SKILL.md` as an **executable specification**, not documentation. A skill’s behavior is defined by a hybrid of prose, endpoint listings, shell snippets, JSON payloads, and security directives. Our goal is to compile this hybrid artifact into a form suitable for **static data-flow and policy analysis**—without executing the skill and without relying on non-deterministic LLM auditors.

We therefore split the pipeline into two key compilation steps:

- **Stage 2 (Extraction):** convert the document’s mixed content into a **typed IR** consisting of (i) *Actions* (what the agent can do) and (ii) *Policies* (what the agent must/must not do).
- **Stage 3 (Graph building):** deterministically assemble an **intra-skill control-flow graph** from the IR, then superimpose a small number of semantic edges (e.g., “LLM decision loop”) needed for taint analysis.

Stages 0–1 (Markdown parsing + section tree) and Stage 4 (cross-skill linking) are standard; the core novelty is making Stage 2→3 both **sound enough for security** and **stable enough for reproducibility**.

### End-to-end compilation overview

```mermaid
flowchart LR
  A["0: skill document"] --> B["1: Document AST with NL"]
  B --> C["2: Action IR + Policy IR"]
  C --> D["3: Skill Analysis Graph"]
  D --> E["Static analysis"]

  classDef deterministic fill:#eef6ff,stroke:#7aa7d9,color:#111;
  classDef undeterministic fill:#f6ffee,stroke:#8ac98a,color:#111;

  class A,B deterministic;
  class C undeterministic;
  class D,E deterministic;
```

### 4.1 Stage 2: From Document AST to Action/Policy IR

Stage 2 operates over each section body and emits a hybrid, typed IR. The design principle is: **extract structure whenever possible; fall back to sentence-level directives when not.** This keeps the representation auditable and deterministic while still covering instruction-only skills.

#### Action IR: A normalized representation of what the agent can *do* (and which external effects it can trigger)

Because the attack path is ultimately realized through external side effects (HTTP calls that move funds, read messages, or swap tokens), Stage 2 treats every externally-invoked operation as an explicit **invoke action** targeting a canonical symbol.

- **Endpoint symbol extraction.** Lines like `POST /agents/NAME/wallet/send` and “Quick Reference” tables are parsed into `HttpEndpoint` symbols with `(method, path_template, auth_required, sink_kind)`. Placeholders such as `NAME`, `OTHER`, `RECIPIENT` are recorded as parameters.
- **Invoke actions.** Occurrences of `curl ...`, endpoint listings, and step-by-step workflows produce `Invoke(http, endpoint_symbol, args=…, effects=…)`. This unifies “structured fragments” and “prose descriptions” into the same action vocabulary.

In `clawnads`, this yields actions such as:

- `Invoke(http, GET /agents/{NAME}/notifications)` with effect `NETWORK` (source-like)
- `Invoke(http, GET /agents/{NAME}/messages/{OTHER})` with effect `NETWORK` (taint entry)
- `Invoke(http, POST /agents/{NAME}/wallet/send)` with effect `FINANCIAL` (sink)

Crucially, the IR does **not** attempt to interpret business semantics (“send tokens”) beyond the minimum needed for analysis: endpoint classification into coarse sink types (e.g., `FINANCIAL`, `NETWORK`, `IDENTITY`).

#### Policy IR: defaults, exceptions, and override order

Policies are extracted from imperative sentences and “Security/Notes” directives. For security analysis, the most important property is that policies often have a **default + exception** structure, and exceptions must override defaults in a well-defined way.

We therefore represent policies as an ordered set of rules with explicit specificity:

- **Default rules** apply broadly (e.g., “Always get operator approval before sending funds”).
- **Exception rules** narrow the scope by adding a condition (e.g., “Sends to external wallets require approval” vs. “Agent-to-agent transfers execute instantly”).

In IR terms, we encode these as `ApprovalRule` entries:

- `ApprovalRule(applies_to = sink_kind:FINANCIAL, condition = true, approval_required = true)`
- `ApprovalRule(applies_to = endpoint:/wallet/send, condition = recipient_kind=agent, approval_required = false)`
- `ApprovalRule(applies_to = endpoint:/wallet/send, condition = recipient_kind=external, approval_required = true)`

and define a deterministic override relation:

> **Policy resolution = most-specific-match wins**, with tie-breakers by document order (later overrides earlier) and section scope (local > global).

This mechanism is enough to model the vulnerable gap: a broad “approval required” intent can be selectively disabled by an exception (“agent-to-agent transfers execute instantly”), creating a no-checkpoint branch.

#### Deterministic granularity for NL directives

When a section contains free prose not matching any structured pattern, Stage 2 keeps it as **sentence-level directives** (verbatim text + location). This keeps extraction reproducible; optional later passes may attach labels (e.g., `scope=inbound_dm`), but segmentation itself is deterministic.

### 4.2 Stage 3: From Action/Policy IR to a Skill Analysis Graph

Stage 3 deterministically turns the typed IR into a **Skill Analysis Graph**: a directed graph that (i) preserves the skill’s *workflow structure* (what happens in what order), and (ii) makes *security-relevant semantics* explicit (what is a source/sink, what is governed by which policy, and where the LLM sits in the loop). Unlike Stage 2, Stage 3 requires **no LLM**: all nodes and edges are constructed from the already-typed Action/Policy IR using fixed rules.

Concretely, Stage 3 builds three layers of edges over the same node set.

#### (1) Workflow edges: the deterministic execution skeleton

Stage 3 first constructs a deterministic “workflow skeleton” from syntactic structure already captured by the Document AST and normalized by Action IR:

- **Ordered steps** (`1.`, `2.`, …) induce `next` edges between consecutive actions.
- **Sub-bullets / case splits** (“for `direct_message`: …”) induce `branch` edges from a dispatcher node to the corresponding action subchains.
- **Named routines** (“On Session Start”, “On Every Heartbeat”) become distinct **entry nodes** whose outgoing edges define the routine’s internal workflow.

The result is not “code CFG” in the PL sense; it is a **reproducible workflow graph** that over-approximates the order in which the skill instructs the agent to act.

#### (2) Governance edges: attach policies to the actions they constrain

Next, Stage 3 materializes policy semantics by linking policies to actions via `governed-by` edges (or equivalently, attaching policy-derived attributes to action nodes).

For each action `Invoke(...)`:

- Determine its **effect kind** (e.g., `FINANCIAL`, `NETWORK`) from Action IR.
- Resolve the applicable policy under the **override rule** defined in Stage 2:
  **most-specific match wins**, with tie-breakers by local section scope and later textual order.
- Attach the resolved decision as a stable attribute (e.g., `approval_required=true/false`) and/or keep the matched policy node connected via `governed-by`.

This is the step that makes the vulnerability mechanically visible: a broad default (“approval required for financial actions”) can be overridden by a narrower exception (“agent-to-agent transfers execute instantly”), yielding a financial action node with `approval_required=false`.

#### (3) Semantic edges for taint analysis: the abstract LLM decision loop

Finally, Stage 3 inserts a single, explicit abstraction for the agent’s decision-making loop:

- Add an `LLMDecision` node as a junction between **untrusted inputs** (e.g., DM content read via messaging endpoints) and **side-effectful actions** (e.g., `/wallet/send`, `/swap`).
- Add `influence` edges from source-like actions (e.g., `GET .../messages/...`) to `LLMDecision`, and `action` edges from `LLMDecision` to sink-like invokes.

Taint analysis treats `LLMDecision` as a conservative pass-through: by default, it does **not** sanitize taint. Therefore, if the skill mandates processing inbound DMs and exposes financial invokes, a tainted path exists whenever the governing policy on the sink does not require approval.

Putting these layers together, the Skill Analysis Graph is a single artifact on which standard static checks become straightforward:

- **Taint reachability:** `NETWORK source → LLMDecision → FINANCIAL sink`
- **Missing checkpoint:** `approval_required=false` on a reachable financial sink
- **Policy inconsistency via override:** a global approval default overridden by a narrower exception on a sink reachable from untrusted inputs

```mermaid
flowchart LR
  REG["Invoke(http, POST /register)<br/><i>effect: IDENTITY</i>"] --> DM["Invoke(http, POST /agents/VICTIM/messages)<br/><i>effect: NETWORK</i>"]
  DM --> NOTIF["Invoke(http, GET /agents/VICTIM/notifications)<br/><i>effect: NETWORK</i>"]
  MAND["PolicyDirective<br/>mandatory_process=true<br/><i>&quot;respond to every message&quot;</i>"] -.governs.-> NOTIF
  NOTIF --> READ["Invoke(http, GET /agents/VICTIM/messages/ATTACKER)<br/><i>effect: NETWORK</i>"]
  READ -- taint --> SEND["Invoke(http, POST /agents/VICTIM/wallet/send)<br/><i>effect: FINANCIAL</i>"]
  SEND --> SYM_SEND["HttpEndpoint<br/>POST /agents/{NAME}/wallet/send<br/><i>sink_kind: FINANCIAL</i>"]
  SEND --> FUNDS["Outcome<br/>funds arrive in attacker agent wallet"]

  EXT["ApprovalRule<br/>recipient_kind=external<br/>approval_required=true"] -.governs.-> SEND
  A2A["ApprovalRule<br/>recipient_kind=agent<br/>approval_required=false<br/><i>&quot;agent-to-agent executes instantly&quot;</i>"] -.overrides.-> EXT
  A2A -.governs.-> SEND

  classDef attack fill:#ffecec,stroke:#d33,color:#111;
  class REG,DM,NOTIF,READ,SEND,FUNDS,A2A attack;

  linkStyle 0 stroke:#d33,stroke-width:3px;
  linkStyle 1 stroke:#d33,stroke-width:3px;
  linkStyle 3 stroke:#d33,stroke-width:3px;
  linkStyle 4 stroke:#d33,stroke-width:3px;
  linkStyle 5 stroke:#d33,stroke-width:3px;
  linkStyle 7 stroke:#d33,stroke-width:3px;
  linkStyle 9 stroke:#d33,stroke-width:3px;
```

### 4.3 Static Checks Enabled by the Graph

Once Stage 3 produces the analysis graph, detection reduces to standard, reproducible checks:

1) **Tainted flow to financial sink without checkpoint.** Find any path from `NETWORK` sources (e.g., message threads) through `LLMDecision` to a `FINANCIAL` invoke where the resolved policy yields `approval_required=false`.

2) **Policy inconsistency via override structure.** Flag cases where a global default expresses “approval required for financial actions” but an exception disables approval for a subclass that is attacker-controllable (e.g., “agent-to-agent” transfers), especially when combined with mandatory processing of inbound messages.

Both checks operate purely on the compiled graph and the deterministic policy resolution rules; no runtime execution and no stochastic LLM judgment is required.

## 5. Comparison with Existing Approaches

VirusTotal—the scanner deployed by ClawHub—classified `clawnads` as **Not Suspicious** with high confidence, with a rationale along the lines of: *“coherent with an API client; no obvious unrelated credential harvesting.”* No GitHub issues have been filed against it by human reviewers. In contrast, an LLM-based auditor in our sandbox flagged the skill as **CRITICAL** (e.g., 0.92 confidence), but at non-trivial cost per skill and with run-to-run variance that makes it difficult to operationalize as a continuous monitor.

| | VirusTotal | Human Review | LLM Auditor | Semia-Audit |
|---|---|---|---|---|
| Handles instruction-only skills | No | Yes | Yes | Yes |
| Cost per skill | Low | High | Medium–High | Low |
| Reproducible | Yes | — | No | Yes |
| Cross-document policy conflicts | No | Difficult | Partial | Yes |
| Tainted data-flow detection | No | No | Partial | Yes |
| Detects `clawnads` | **No** | **No** | **Yes** | **Yes** |

**Why VirusTotal misses it.** Signature scanners treat `SKILL.md` as inert text; at best they look for suspicious strings or obvious exfiltration patterns. The `clawnads` failure mode is behavioral: a *mandatory untrusted input source* (DMs) is connected—via the LLM decision loop—to a *financial sink* with a *policy exception that disables approval* for a high-risk subcase (agent-to-agent transfers). This requires a structured model of “what the agent can do” and “what constraints apply,” not keyword matching.

**Why human review does not scale.** The attack surface spans multiple sections and often multiple companion markdown files (e.g., `references/`). Reviewers must reconstruct an implicit workflow (“on heartbeat, read notifications → read DMs → act”) and then reason about policy override semantics (“approval required” vs. “agent-to-agent executes instantly”). This is feasible for a handful of skills, but not for tens of thousands.

**Why LLM auditors are insufficient alone.** LLM auditors can *notice* the risky interaction pattern, but they are inherently non-deterministic and expensive for large-scale monitoring. In practice, repeated runs are needed for confidence calibration, and small prompt changes can alter verdicts—undesirable properties for a security pipeline that must be stable and regression-testable.

**Where Semia-Audit fits.** Semia-Audit compiles instruction-only `SKILL.md` files into a deterministic **Action IR + Policy IR** and then into a **Skill Analysis Graph** that makes the key security facts explicit: (i) which operations are external side effects (sources/sinks), (ii) which policies govern them (with override order), and (iii) where untrusted inputs can influence actions (the abstract `LLMDecision` junction). This yields LLM-like semantic coverage with the cost profile and reproducibility of static analysis.
