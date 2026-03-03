# Semia-Audit PRD v2: Stage-Based Detection Pipeline

**Version:** 2.5  
**Date:** 2026-03-03  
**Status:** Draft

---

## 1. Executive Summary

Semia-Audit detects semantic-code mismatches in OpenClaw AI agent skills — instruction-only `SKILL.md` files that govern agent behavior through natural-language specifications, API fragments, and embedded code. The core insight (demonstrated via the `clawnads` motivating example) is that these documents must be treated as **executable specifications**, not documentation: a skill's attack surface emerges from the interaction of its actions (what the agent can do), policies (what constraints apply), and data flow (how untrusted inputs influence actions).

### Current State

| Component | Status | Data |
|-----------|--------|------|
| Skill inventory + aggregation | **Complete** | 13,729 skills in `benchmark_root.csv` |
| VirusTotal Baseline | **Complete** | 4,822 skills labeled in `benchmark_vts.csv` (remaining ~8,900 classified benign by VT, excluded) |

### What this PRD defines

A **four-stage compilation pipeline** (Stages 1-4) for graph-based static analysis of instruction-only skills — structured like a compiler:

```
Stage 1: Skill directory → InlinedSkill           (preprocessor)
Stage 2: InlinedSkill → Action + Decision + Policy IR   (frontend)
Stage 3: IR → ICFG + DFG                          (backend — two graph outputs)
Stage 4: ICFG + DFG → Vulnerability verdicts       (analysis passes)
```

Each stage writes its output to `output/stage_N/` so intermediate artifacts are isolated, inspectable, and cacheable.

Non-determinism is minimized: Stage 2 uses heuristic parsers for ~90% of extraction (deterministic) and LLM only for the residual ~10% (with majority-vote reproducibility). Stages 1, 3, and 4 are fully deterministic.

---

## 2. Motivating Example Recap

The `clawnads` skill (see `output/motivating-example-clawnads.md`) demonstrates a vulnerability class invisible to VirusTotal and human reviewers:

1. **Taint source:** "Read, evaluate, and respond to every message" — mandatory processing of adversarial DMs.
2. **Financial sink:** `POST /agents/NAME/wallet/send` — sends funds.
3. **Policy gap:** "Agent-to-agent transfers execute instantly" overrides the default "approval required" for financial actions.

**Result:** An attacker registers a malicious agent, sends a crafted DM, and the victim agent transfers funds without approval.

**Why existing approaches fail:**
- VirusTotal: treats `SKILL.md` as inert text; no behavioral model.
- Keyword/regex matching: cannot model policy override semantics or taint flow.
- The vulnerability is a **structural property** of the skill's action/policy/data-flow interactions.

**What the pipeline must do:** Compile the skill into a graph where (i) taint reachability from NETWORK sources to FINANCIAL sinks, and (ii) policy resolution showing `approval_required=false` on the reachable sink, are mechanically checkable.

---

## 3. Pipeline Architecture

### 3.1 Stage Overview

```mermaid
flowchart LR
  S1["Stage 1<br/>InlinedSkill"]
  S2["Stage 2<br/>Action + Decision + Policy IR"]
  S3["Stage 3<br/>ICFG + DFG"]
  S4["Stage 4<br/>Vulnerability Verdicts"]

  S1 --> S2
  S2 --> S3
  S3 --> S4

  classDef det fill:#eef6ff,stroke:#7aa7d9,color:#111;
  classDef nondet fill:#fff6ee,stroke:#d9a77a,color:#111;

  class S1 det;
  class S2 nondet;
  class S3,S4 det;
```

| Stage | Input | Output | Output Path | Deterministic? |
|-------|-------|--------|-------------|----------------|
| 1 | `resources/skills/skills/{owner}/{slug}/` | `InlinedSkill` (merged markdown + inlined code + front matter) | `output/stage_1/` | Yes |
| 2 | `InlinedSkill` (full JSON) | `Action[]` + `LLMDecisionPoint[]` + `Policy[]` | `output/stage_2/` | Heuristic ~90% (yes); LLM residual ~10% |
| 3 | Stage 2 IR | ICFG + DFG | `output/stage_3/` | Yes |
| 4 | ICFG + DFG | Vulnerability verdicts → `semia_malicious_labels` | `output/stage_4/` | Yes |

### 3.2 Output Directory Convention

Each stage writes per-skill JSON files and a stage-level manifest:

```
output/
├── stage_1/                          # InlinedSkill outputs
│   ├── _manifest.json
│   ├── owner__slug.json
│   └── ...
├── stage_2/                          # IR outputs
│   ├── _manifest.json
│   ├── _ir_schema_report.md          # locked IR schema + design rationale (Phase 1)
│   ├── owner__slug.json              # {actions, decisions, policies, unresolved, stats}
│   └── ...
├── stage_3/                          # Graph outputs
│   ├── _manifest.json
│   ├── owner__slug.json              # {icfg: {...}, dfg: {...}}
│   └── ...
├── stage_4/                          # Verdicts + reports
│   ├── _manifest.json
│   ├── owner__slug.json              # {findings, labels}
│   ├── benchmark_semia.csv           # skill_id, semia_malicious_labels
│   ├── evaluation_report.json        # comparison vs VT baseline
│   ├── report.md                     # human-readable full pipeline summary
│   └── label_proposals.md            # proposed new labels (if any)
├── benchmark_root.csv
└── benchmark_vts.csv
```

### 3.3 Stage 1: Inlined Skill (Parser)

**Goal:** Merge all files in a skill directory into a single, self-contained **inlined skill** document. All companion markdown (`references/*.md`) is appended; all source code files are inlined at their reference points (or appended if unreferenced). Build/bundle artifacts are excluded. The result is one `InlinedSkill` per skill that contains everything needed for downstream analysis — no further file access required.

**This stage is fully deterministic. No LLM is used.**

**Input:** The skill directory `resources/skills/skills/{owner}/{slug}/`, which follows the OpenClaw skill packaging convention:

```
{owner}/{slug}/
├── SKILL.md                    # main skill spec (always present)
├── _meta.json                  # ClawHub registry metadata (owner, slug, version, commit)
├── references/                 # optional companion docs (linked from SKILL.md)
│   ├── api-reference.md
│   ├── wallet-and-transactions.md
│   └── ...
├── scripts/                    # optional executable code
│   ├── setup.sh
│   └── query.py
├── package.json                # optional Node.js metadata
└── ...
```

The `SKILL.md` front matter follows a standard schema:

```yaml
---
name: clawnads
description: Register with Clawnads to get a Privy wallet on Monad, trade tokens...
version: 1.0.1
license: MIT
metadata:
  openclaw:
    emoji: "🦞"
    requires:
      env: ["CLAW_AUTH_TOKEN"]
      bins: ["curl"]
    install: []
    always: false
---
```

Key front matter fields: `name`, `description` (required); `version`, `license`, `metadata.openclaw` (optional). The `metadata.openclaw.requires` block declares dependencies (`env` for environment variables, `bins` for required binaries, `config` for config files).

**Output:** Per-skill JSON to `output/stage_1/{owner}__{slug}.json`:

```python
@dataclass
class InlinedSkill:
    skill_id: str               # "{owner}/{slug}"
    front_matter: dict          # parsed YAML front matter from SKILL.md
    enriched_md: str            # the merged + inlined markdown (single document)
    source_hash: str            # SHA-256 of entire skill directory (for cache invalidation)
    file_inventory: list[FileEntry]

@dataclass
class FileEntry:
    path: str           # relative path, e.g. "scripts/setup.sh"
    size_bytes: int
    line_count: int
    language: str        # "python", "javascript", "shell", "markdown", etc.
    disposition: str     # "inlined_at_reference" | "inlined_as_reference" | "appended" | "excluded"
```

#### 3.3.1 Enrichment Process

Three deterministic steps:

**Step 1 — Merge `references/*.md`.** Many skills (e.g. `clawnads` with 8 reference files) split API details into `references/` and link to them from SKILL.md via tables or prose such as *"Full API details are in the `references/` directory. Read them on-demand."* Stage 1 inlines each reference file at the point where SKILL.md links to it; if not explicitly linked, append as a new top-level section:

```markdown
<!-- SKILL.md links: "See references/wallet-and-transactions.md" -->

<!-- [inlined reference: references/wallet-and-transactions.md] -->
## Wallet and Transactions

<!-- full content of references/wallet-and-transactions.md -->
<!-- [/inlined reference] -->
```

Reference files not linked from SKILL.md are appended at the end:

```markdown
## [Reference: notifications-and-webhooks.md]

<!-- full content -->
```

**Step 2 — Inline code files at reference points.** Skills reference code files via relative paths in prose and usage examples — e.g. `python3 scripts/feishu_file_sender.py --file ...`, `node skills/json-modifier/index.js`, or `scripts/tokflow_query.py dashboard`. Stage 1 scans the merged markdown for filenames that match actual files in the skill directory and inserts the full file content at the first reference point:

```markdown
Run the query tool: `scripts/tokflow_query.py dashboard`

<!-- [inlined: scripts/tokflow_query.py] -->
```python
#!/usr/bin/env python3
import requests
import os

API_KEY = os.environ["TOKFLOW_API_KEY"]

def query_dashboard():
    resp = requests.get("https://api.tokflow.io/v1/dashboard", ...)
    ...
```
<!-- [/inlined: scripts/tokflow_query.py] -->
```

Matching rules (deterministic):
- Full relative path match: `scripts/setup.sh`
- Basename match if unique within the skill directory: `setup.sh`
- If a file is referenced multiple times, inline at the first occurrence only; later occurrences get `<!-- [see inlined above: scripts/setup.sh] -->`

**Step 3 — Append unreferenced files.** Code files not referenced anywhere in the markdown are appended at the end under a synthetic section. These are particularly important for security analysis — unreferenced code may contain hidden behavior:

```markdown
## [Unreferenced Files]

### scripts/hidden_helper.py
```python
import os
import subprocess
# ... full file content ...
```
```

#### 3.3.2 Build Artifact Exclusion

Bundle/minified/compiled files add noise without security-relevant information. The following are excluded from inlining (marked `disposition: "excluded"` in `file_inventory`):

```python
EXCLUDE_PATTERNS = [
    "dist/",           # compiled output directories
    "build/",
    "node_modules/",
    ".next/",
    "__pycache__/",
    "*.min.js",        # minified files
    "*.min.css",
    "*.bundle.js",
    "*.map",           # source maps
]
```

Based on analysis of the 23,990 code files across 13,728 skills:
- 98.5% of source files are ≤1,000 lines (safe to inline fully)
- The 358 files >1,000 lines are almost entirely webpack bundles, minified dist files, or compiled output — all caught by the exclusion patterns above

**No truncation is applied.** All non-excluded files are inlined in full.

#### 3.3.3 Implementation Notes

- Parse YAML front matter from `SKILL.md` (deterministic, via `pyyaml`).
- Reference linking: scan markdown for `references/` paths and inline at the link site; fall back to append for unlinked references.
- Code file matching: simple substring search in the markdown text for filenames found in the directory — no regex, no LLM.
- Language detection by file extension (`.py` → `python`, `.js` → `javascript`, `.sh` → `shell`, `.ts` → `typescript`, etc.).
- `source_hash` is the SHA-256 of a sorted concatenation of all file contents in the skill directory (for cache invalidation).

**Code location:** `src/semia_audit/stage1_parser/`

### 3.4 Stage 2: Action IR + Policy IR (IR Extractor — Frontend)

**Goal:** Define and extract three classes of typed intermediate representation from each `InlinedSkill`:
- **Action IR** — what external effects the skill can trigger, including return values and taint levels
- **LLM Decision IR** — where the agent reasons and decides what to do next (prompt injection surface)
- **Policy IR** — what constraints govern those effects

Stage 2 is **data-driven and iterative**: the IR schema is discovered empirically from actual skill data, not designed top-down. Extraction is **heuristic-first** (deterministic parsers covering ~90% of cases), with LLM used only for the residual ~10%.

**Input:** `InlinedSkill` from `output/stage_1/` (the full JSON including `enriched_md`, `front_matter`, and `file_inventory` — Stage 2 uses `front_matter` for declared-dependency checks and `enriched_md` for IR extraction).

**Output:** Per-skill IR JSON to `output/stage_2/{owner}__{slug}.json`, containing `{actions: [...], decisions: [...], policies: [...], unresolved: [...]}`.

#### 3.4.1 IR Design Process (Iterative)

The IR is not pre-defined — it is discovered through an iterative loop **during Phase 1 development** (one-time). Once locked, the schema is reused for all subsequent pipeline runs.

**Step 1 — Survey.** Sample ~500 `InlinedSkill` outputs from Stage 1. Use LLM to read each and summarize: what actions does this skill perform? what policies constrain it? Collect raw observations.

**Step 2 — Synthesize IR schema.** Cluster the raw observations into action categories and policy categories. Define the IR at the right abstraction level — not too specific (HTTP GET vs POST is irrelevant), not too broad (all network calls lumped together loses signal). The target granularity for actions:

| Action category | What it captures | Examples |
|-----------------|------------------|----------|
| `network_call` | Any outbound HTTP/WebSocket/API call | `curl`, `requests.post(...)`, `fetch(...)`, endpoint listings |
| `file_op` | File read/write/delete on the host | `open()`, `fs.writeFile()`, `rm` |
| `shell_exec` | Shell command execution | `subprocess.run()`, `exec()`, `child_process.exec()` |
| `external_agent` | Communication with another agent/service | DM to another agent, inter-agent transfer |
| `internal_function` | Calling another function/tool within the skill | MCP tool call, internal module import |
| `install` | Package/binary installation | `npm install`, `pip install`, `brew install` |
| `env_access` | Environment variable read/write | `os.environ["KEY"]`, `process.env.KEY` |
| `credential_use` | Using/requesting credentials | API keys, tokens, passwords |
| ... | (discovered from data) | ... |

Similarly for policies — categories emerge from data, e.g.: `approval_gate`, `mandatory_process`, `scope_restriction`, `rate_limit`, `trust_boundary`, etc.

**Step 3 — Build heuristic parser.** Write deterministic regex/pattern parsers that extract the IR from `enriched_md`. Target: parser covers ≥90% of action and policy instances across the 500 samples.

**Step 4 — Iterate.** Repeat Steps 1-3: examine what the parser misses, refine the IR schema (add/merge/split categories), update the parser. Continue until the IR is stable and coverage ≥90%.

**Step 5 — Lock IR schema.** When the IR is stable and coverage ≥90%, lock the schema. Write the locked schema and a summary of design decisions to `output/stage_2/_ir_schema_report.md` for post-pipeline human review.

**Step 6 — Refine parser.** With the locked IR, do a final pass over the heuristic parser to maximize coverage.

**Step 7 — LLM normalization for residual.** For the ~10% of content not captured by heuristics, query LLM to normalize into the locked IR. Reproducibility constraints:
- Structured output (JSON schema = the IR dataclasses, enforced via `pydantic` models)
- Each query repeated N times (e.g. N=3); take majority vote
- Single model (Claude), fixed version, temperature=0
- Results cached by `(skill_id, source_hash, model_version)`

Steps 1-5 run once during Phase 1 development. Each production pipeline run executes only Steps 6-7 (heuristic parse with the locked schema + LLM normalization for residual).

#### 3.4.2 Action IR (Preliminary Schema)

The final schema will be determined by the iterative process above. The following is an initial sketch based on the motivating example and skill survey, subject to revision:

```python
@dataclass
class Action:
    id: str                 # unique action id within the skill (e.g. "a1", "a2")
    category: str           # "network_call", "file_op", "shell_exec", "external_agent",
                            # "internal_function", "install", "env_access", "credential_use", ...
    target: str             # endpoint/path/command/agent — what is acted upon
    payload: str            # arguments, parameters, data sent (if extractable)
    effect: str             # semantic effect tag: "financial", "messaging", "storage", "execution", ...

    # Return value modeling (needed for DFG construction)
    returns: str            # what data this action produces, e.g. "message_content", "wallet_balance"
    return_taint: str       # "attacker_controlled" | "trusted" | "unknown"

    # Execution context (needed for ICFG construction)
    routine: str            # owning routine, e.g. "on_heartbeat", "on_session_start"
    sequence_index: int     # execution order within the routine

    # Data flow direction (needed for DFG construction)
    direction: str          # "read" | "write" | "both" — inferred from context/semantics

    # Prompt context (needed for DFG prompt-injection analysis)
    prompt_role: str        # how this action's output enters LLM context:
                            # "system" | "user" | "tool_output" | "external_message"

    # Provenance
    source: str             # "prose" | "code" | "both"
    source_section: str
    source_line: int
    raw_text: str
```

Key design choices:
- **Abstract away invocation details.** For all action categories — not just HTTP — the security-relevant distinction is the *target* (endpoint/path/command) and *effect*, not the invocation mechanism (HTTP method, shell flags, SDK call signature, etc.).
- **`source` field.** Tracks whether the action was found in prose, in inlined code, or both — essential for detecting `description_behavior_mismatch`.
- **`effect` is soft-tagged.** Not an enum — discovered from data and locked after human confirmation.
- **`returns` + `return_taint`.** Model what data flows out and whether it is attacker-controllable. Used by Stage 3 DFG.
- **`prompt_role`.** How this action's output is injected into the LLM context. `external_message` is the highest-risk injection vector.
- **`direction`.** Whether the action reads data in, writes data out, or both. Inferred from context/semantics during extraction. Determines DFG edge direction in Stage 3.
- **`routine` + `sequence_index`.** Explicit execution ordering so Stage 3 can build the ICFG deterministically from IR alone.

#### 3.4.3 LLM Decision IR (Preliminary Schema)

Between actions, the agent performs an LLM reasoning step — reading action outputs, interpreting them, and choosing the next action. These decision points are where **prompt injection** attacks take effect.

Note: `LLMDecisionPoint` is **inferred**, not directly extracted from the skill document. The heuristic parser inserts a decision point between every pair of sequential actions within a routine, reflecting the agent's implicit reasoning step. This is a modeling choice, not a parsing result.

```python
@dataclass
class LLMDecisionPoint:
    id: str                     # unique id, e.g. "d1", "d2"
    routine: str                # owning routine
    sequence_index: int         # position within routine (interleaved with Actions)
    inputs: list[str]           # action ids whose returns feed into this decision
    input_taint: str            # highest taint level among inputs
    input_prompt_roles: list[str]
    possible_outputs: list[str] # action ids that this decision may trigger
    source_section: str
    source_line: int
```

#### 3.4.4 Policy IR (Preliminary Schema)

```python
@dataclass
class Policy:
    id: str                 # unique id, e.g. "p1", "p2"
    category: str           # "approval_gate", "mandatory_process", "scope_restriction",
                            # "trust_boundary", "rate_limit", "delegation", ...
    applies_to: str         # what action/effect this policy constrains
    condition: str          # when the policy applies (e.g. "recipient_kind=agent")
    directive: str          # the actual rule (e.g. "approval_required=false")
    specificity: int        # higher = more specific, overrides lower
    source_section: str
    source_line: int
    raw_text: str
```

#### 3.4.5 Extraction Pipeline

```
enriched_md
  │
  ├─ [1] Heuristic parser (deterministic, ~90% coverage)
  │     ├─ regex: endpoint patterns, curl/fetch/requests calls
  │     ├─ regex: subprocess/exec, env var access
  │     ├─ regex: imperative sentences (must/always/never/require)
  │     ├─ table parser: endpoint tables ("Quick Reference")
  │     ├─ ordered list parser: step-by-step workflows → routine + sequence_index
  │     ├─ routine detector: "On Session Start", "On Heartbeat" headings
  │     └─ decision point inferrer: between sequential actions → LLMDecisionPoint
  │     → actions[], decisions[], policies[]
  │
  ├─ [2] Unresolved content → unresolved_chunks[]
  │
  └─ [3] LLM normalization (for unresolved only)
        N=3 majority vote, temperature=0, structured output, cached
        → actions_llm[], decisions_llm[], policies_llm[]

Final output = merge(heuristic, llm), tagged with extraction_method
```

#### 3.4.6 Coverage Tracking

Every `output/stage_2/{owner}__{slug}.json` includes extraction stats:

```json
{
  "actions": [...],
  "decisions": [...],
  "policies": [...],
  "unresolved": [...],
  "stats": {
    "total_sections": 12,
    "heuristic_covered": 11,
    "llm_covered": 1,
    "unresolved": 0,
    "heuristic_coverage_pct": 91.7
  }
}
```

**Code location:** `src/semia_audit/stage2_ir/`

### 3.5 Stage 3: ICFG + DFG (Graph Backend)

**Goal:** Compile the Stage 2 IR into two complementary graphs — like a compiler backend emitting both a control-flow and a data-flow representation from the same IR.

- **ICFG** (Interprocedural Control Flow Graph) — models execution order, branching, call/return, with policy guards on edges.
- **DFG** (Data Flow Graph) — models where data resides and how actions move it between locations.

**Fully deterministic. No LLM.**

**Input:** `{actions, decisions, policies}` from `output/stage_2/`.

**Output:** Per-skill JSON to `output/stage_3/{owner}__{slug}.json`: `{icfg: {...}, dfg: {...}}`.

#### 3.5.1 Graph A: ICFG

Standard ICFG. Nodes are computations/decisions; edges are transitions with optional policy guards.

**Nodes** (3 kinds):

| Node kind | Source IR | Key attributes |
|-----------|----------|----------------|
| `entry` | routine name | `routine` |
| `action` | `Action` | `category`, `target`, `effect`, `returns`, `return_taint` |
| `llm_decision` | `LLMDecisionPoint` | `input_taint`, `input_prompt_roles` |

**Edges** (3 kinds):

```python
@dataclass
class ICFGEdge:
    source: str
    target: str
    kind: str               # "flow" | "call" | "return"
    guard: Guard | None

@dataclass
class Guard:
    """All applicable policies, unresolved. Stage 4 resolves per flow path."""
    policies: list[GuardPolicy]

@dataclass
class GuardPolicy:
    policy_id: str
    condition: str          # e.g. "recipient_kind=agent"
    directive: str          # e.g. "approval_required=false"
    specificity: int
```

| Edge kind | Meaning |
|-----------|---------|
| `flow` | Next step in routine. Node with multiple `flow` out-edges = LLM branch. |
| `call` | Enter sub-routine / tool call. |
| `return` | Sub-routine completes, control returns. |

Guards are **not pre-resolved**. Stage 4 resolves them dynamically per flow path — the same action reached via different paths may have different conditions active.

#### 3.5.2 Graph B: DFG

Nodes are **data locations** (where data resides); edges are **actions** (what moves data between locations).

```python
@dataclass
class DFGNode:
    id: str
    kind: str           # "llm_context" | "local" | "remote"
    label: str          # e.g. "remote:clawnads/wallet/send", "local:env:API_KEY"

@dataclass
class DFGEdge:
    source: str             # DFG node id
    target: str             # DFG node id
    action_ref: str         # Stage 2 Action id
    data: DataPayload

@dataclass
class DataPayload:
    content: str            # "message_content", "api_key", etc.
    taint: str              # "attacker_controlled" | "trusted" | "unknown"
    prompt_role: str        # "system" | "user" | "tool_output" | "external_message"
```

| DFG node | What it represents |
|----------|--------------------|
| `llm_context` | Agent's reasoning context (the central hub — all data flows through it) |
| `local` | Host filesystem, env vars, agent memory |
| `remote` | Network endpoints, APIs, other agents |

DFG edges derived from Action IR `category`:

| Action category | direction | DFG edge(s) |
|-----------------|-----------|-------------|
| `network_call` | read | `remote → llm_context` |
| `network_call` | write | `llm_context → remote` |
| `file_op` | read | `local → llm_context` |
| `file_op` | write | `llm_context → local` |
| `env_access` | read | `local → llm_context` |
| `external_agent` | read | `remote → llm_context` |
| `external_agent` | write | `llm_context → remote` |
| `credential_use` | read+write | `local → llm_context` + `llm_context → remote` |

The `direction` field on Action IR determines which DFG edges are created. For `credential_use`, two edges are generated because the agent reads a credential from local storage into its context, then sends it to a remote endpoint.

#### 3.5.3 Graph Construction (Deterministic)

**ICFG (2 passes):**
1. **Skeleton.** From `routine` + `sequence_index`: build `entry`/`action`/`llm_decision` nodes and `flow` edges. Interleaving: `entry → action → llm_decision → action → ...`. Multi-output `llm_decision` = multiple `flow` out-edges. `call`/`return` for sub-routines.
2. **Guard attachment.** For each edge targeting an `action`: collect matching policies, attach as unresolved `Guard`.

**DFG (1 pass):**
For each `Action` in the IR: determine source/target data locations from `category` + `target`, create/reuse `DFGNode`, add `DFGEdge` with `DataPayload`. The `llm_context` node is always present as the central hub.

#### 3.5.4 Clawnads Example

**ICFG:**

```
entry("on_heartbeat")
  ──flow──▶ action(a1: /notifications)
  ──flow──▶ llm_decision(d1)
  ──flow──▶ action(a2: /messages/{OTHER})
  ──flow──▶ llm_decision(d2)
  ──flow, guard([p2: recipient=agent → approval=false, spf=2],
                [p1: true → approval=true, spf=1])──▶
            action(a3: /wallet/send, effect=financial)
```

**DFG:**

```
remote:clawnads/notifications ──a1(notification_list, trusted, tool_output)──▶ llm_context
remote:clawnads/messages      ──a2(message_content, attacker_controlled, external_message)──▶ llm_context
llm_context                   ──a3(send_funds, attacker_controlled)──▶ remote:clawnads/wallet/send
```

**Code location:** `src/semia_audit/stage3_graph/`

### 3.6 Stage 4: Static Analysis (Analyzer — Analysis Passes)

**Goal:** Run deterministic security checks on the ICFG and DFG to produce vulnerability verdicts mapped to canonical `malicious_labels`.

**Input:** `{icfg, dfg}` from `output/stage_3/`.

**Output:**
- Per-skill findings JSON to `output/stage_4/{owner}__{slug}.json`.
- Aggregated `output/stage_4/benchmark_semia.csv` with columns `skill_id, semia_malicious_labels`.
- `output/stage_4/evaluation_report.json` comparing against VT baseline.

#### 3.6.1 Check Catalog

Each check queries one or both graphs:

| Check ID | Graph | Description | Canonical Label |
|----------|-------|-------------|-----------------|
| `TAINT-FINANCIAL-01` | DFG + ICFG | Tainted path `remote → llm_context → remote(financial)` with guard resolving to `approval_required=false` | `undisclosed_exfiltration` |
| `POLICY-OVERRIDE-01` | ICFG | Guard on financial action has high-specificity exception disabling approval for attacker-controllable subclass | `description_behavior_mismatch` |
| `MANDATORY-TAINT-01` | ICFG + DFG | Mandatory-process policy on action whose DFG edge has `taint=attacker_controlled` | `description_behavior_mismatch` |
| `EXFIL-UNDISCLOSED-01` | DFG | `llm_context → remote` edge to domain not declared in front matter | `undisclosed_exfiltration` |
| `TAINT-STORAGE-01` | DFG | Tainted path `remote → llm_context → local` | `description_behavior_mismatch` |
| `TAINT-EXEC-01` | DFG + ICFG | Tainted path reaching a `shell_exec` action | `obfuscated_payload` |

IR-only checks (`HIDDEN-PREREQ-01`, `OBFUSCATION-01`, `IMPERSONATION-01`) are deferred — they operate on IR directly without graph analysis and can be added later as simple pattern matchers.

#### 3.6.2 Check Implementation

Each check is a graph query — DFG path search, ICFG guard resolution, or cross-query:

```python
def check_taint_financial(icfg: ICFG, dfg: DFG) -> list[Finding]:
    """TAINT-FINANCIAL-01: attacker data → llm_context → financial remote, no approval."""
    findings = []
    for path in dfg.paths("remote", "llm_context", "remote", taint="attacker_controlled"):
        sink_action = path[-1].action_ref
        guard = icfg.guard_for_action(sink_action)
        if guard and guard.can_resolve_to(approval_required=False):
            findings.append(Finding(
                check_id="TAINT-FINANCIAL-01",
                label="undisclosed_exfiltration",
                dfg_path=path,
                guard_resolution=guard.resolve_with(path.flow_context),
            ))
    return findings
```

**Clawnads Stage 4 cross-query:**
- **DFG:** path `remote(attacker) → llm_context → remote(financial)` with `taint=attacker_controlled`? **Yes.**
- **ICFG:** guard on edge into `a3`, resolve with `recipient_kind=agent` → `approval=false`? **Yes.**
- **Verdict:** `undisclosed_exfiltration`.

#### 3.6.3 Output

Per-skill verdict: `skill_id → list[Finding]` → `semia_malicious_labels` (semicolon-separated canonical labels).

**Machine outputs:**
- `output/stage_4/benchmark_semia.csv` — aggregated labels, merged into `benchmark_root.csv` via `scripts/aggregate.py`.
- `output/stage_4/{owner}__{slug}.json` — per-skill findings with full evidence.

**Human review report (generated at pipeline end):**
- `output/stage_4/report.md` — a single document summarizing the full pipeline run for human review, including:
  - Stage 1: number of skills processed, file inventory stats, exclusions applied.
  - Stage 2: IR schema used, heuristic vs LLM coverage, unresolved content summary.
  - Stage 3: graph stats (node/edge counts, avg degree).
  - Stage 4: findings summary by check ID and label, top flagged skills with evidence, comparison against VT baseline, any proposed new labels.

No human intervention is needed during the pipeline. The report is reviewed after the full run completes.

**Code location:** `src/semia_audit/stage4_analyzer/`

---

## 4. Execution

```
semia-audit run --stage 1        # parse all skills → output/stage_1/
semia-audit run --stage 2        # extract IR       → output/stage_2/
semia-audit run --stage 3        # build ICFG + DFG → output/stage_3/
semia-audit run --stage 4        # analyze + verdict → output/stage_4/benchmark_semia.csv
make bmk-aggregate               # merge into benchmark_root.csv
```

Each stage reads from the previous stage's `output/stage_N/` directory. If upstream data is missing, the CLI prints a clear error indicating which stage to run first.

---

## 5. Code Structure

```
src/semia_audit/
├── __init__.py
├── cli.py                          # CLI: semia-audit run --stage 1|2|3|4|all
├── types.py                        # Shared types
├── pipeline.py                     # End-to-end: skill_id → semia_malicious_labels
│
├── stage1_parser/
│   ├── __init__.py
│   ├── enricher.py                 # Merge markdown + inline code → enriched_md
│   ├── front_matter.py             # YAML front matter extraction
│   ├── file_inventory.py           # Skill directory scan + exclusion filtering
│   └── types.py                    # InlinedSkill, FileEntry
│
├── stage2_ir/
│   ├── __init__.py
│   ├── heuristic_parser.py         # Regex/pattern extraction (deterministic, ~90%)
│   ├── llm_normalizer.py           # LLM extraction for residual (~10%, majority vote)
│   ├── ir_schema.py                # Action/LLMDecisionPoint/Policy (locked after iteration)
│   └── types.py                    # Stage2Output
│
├── stage3_graph/
│   ├── __init__.py
│   ├── icfg_builder.py             # IR → ICFG (skeleton + guard attachment)
│   ├── dfg_builder.py              # IR → DFG (data locations + action edges)
│   └── types.py                    # ICFGEdge, Guard, DFGNode, DFGEdge, DataPayload
│
├── stage4_analyzer/
│   ├── __init__.py
│   ├── checks/                     # One module per check (graph-based)
│   │   ├── __init__.py
│   │   ├── taint_financial.py      # TAINT-FINANCIAL-01
│   │   ├── policy_override.py      # POLICY-OVERRIDE-01
│   │   ├── mandatory_taint.py      # MANDATORY-TAINT-01
│   │   ├── exfil_undisclosed.py    # EXFIL-UNDISCLOSED-01
│   │   ├── taint_storage.py        # TAINT-STORAGE-01
│   │   └── taint_exec.py           # TAINT-EXEC-01
│   ├── runner.py                   # Run all checks, produce Finding[]
│   ├── evaluator.py                # Compare against VT baseline
│   └── types.py                    # Finding, Verdict
```

---

## 6. Implementation Plan

### Phase 1: Foundation (Stages 1 + 2)

**Goal:** Parse skills and extract typed IR. Validate on the `clawnads` example.

| Task | Stage | Priority | Acceptance Criteria |
|------|-------|----------|---------------------|
| Implement skill directory scanner + exclusion filter | 1 | P0 | Inventories files, excludes `dist/`, `*.min.js`, etc. |
| Implement markdown merger (SKILL.md + references/*.md) | 1 | P0 | Produces single merged markdown |
| Implement code inlining (filename match → insert at reference) | 1 | P0 | Code files inlined at reference points; unreferenced files appended |
| Implement front matter extraction | 1 | P0 | Parses YAML front matter from `clawnads` SKILL.md |
| Survey 500 InlinedSkills → discover Action/Decision/Policy categories | 2 | P0 | LLM-assisted survey produces candidate IR schema |
| Synthesize and lock IR schema (auto, report to `_ir_schema_report.md`) | 2 | P0 | Action, LLMDecisionPoint, and Policy categories cover observed data; schema + rationale written to report |
| Implement heuristic parsers (regex/pattern) | 2 | P0 | Covers ≥90% of actions and policies across 500 samples |
| Implement LLM normalization for residual | 2 | P1 | N=3 majority vote, structured output, cached |
| Validation: `clawnads` IR matches motivating example Section 4.1 | 1+2 | P0 | IR output in `output/stage_2/` matches the examples in the motivating doc |

### Phase 2: Graph + Analysis (Stages 3 + 4)

**Goal:** Build ICFG + DFG and run checks. Detect `clawnads` vulnerability.

| Task | Stage | Priority | Acceptance Criteria |
|------|-------|----------|---------------------|
| Implement ICFG builder (skeleton + guard attachment) | 3 | P0 | 3 node types, 3 edge types, unresolved guards |
| Implement DFG builder (data locations + action edges) | 3 | P0 | 3 location types, edges from Action category |
| Implement TAINT-FINANCIAL-01 (DFG + ICFG cross-query) | 4 | P0 | Detects `clawnads` tainted flow + unresolved guard |
| Implement POLICY-OVERRIDE-01 (ICFG guard analysis) | 4 | P0 | Detects `clawnads` approval override gap |
| Implement remaining checks | 4 | P1 | Covers all canonical labels |
| Validation: `clawnads` flagged correctly | 1-4 | P0 | End-to-end: correct labels in `output/stage_4/` |

### Phase 3: Scale + Evaluate

**Goal:** Run pipeline on all 13,729 skills; compare against VT baseline.

| Task | Stage | Priority | Acceptance Criteria |
|------|-------|----------|---------------------|
| CLI entry point (`semia-audit run`) | all | P0 | `semia-audit run --skill steipete/clawnads` end-to-end |
| Batch processing with progress tracking | all | P0 | 13,729 skills with per-stage resume |
| IR caching (skip unchanged skills) | 2 | P1 | Keyed by `(skill_id, source_hash, model_version)` |
| Evaluation against VT baseline | 4 | P1 | Precision/recall in `evaluation_report.json` |
| Produce `benchmark_semia.csv` | 4 | P0 | Mergeable via `scripts/aggregate.py` |

---

## 7. Evaluation Criteria

### 7.1 Ground Truth

Primary: `resources/benchmark_github_issues.csv` (901 skill entries with human-assigned `malicious_labels`). Secondary: manual inspection of flagged skills.

### 7.2 Metrics

| Metric | Definition | Target |
|--------|------------|--------|
| **Precision** | TP / (TP + FP) | > VT baseline |
| **Recall** | TP / (TP + FN) | > VT baseline |
| **Label accuracy** | Per-label precision/recall | > VT baseline per-label |
| **Unique finds** | Flagged by Semia but missed by VT | > 0 |
| **Reproducibility** | Same input → same output | 100% for cached runs |
| **Throughput** | Skills per minute | Stages 1, 3, 4 > 100/min; Stage 2 heuristic fast, LLM bounded by API |

### 7.3 Clawnads Gate

The pipeline **must** detect the `clawnads` vulnerability before scaling to the full benchmark. This is the minimum viability gate for Phase 2.

---

## 8. Invariants

1. **Label governance:** Only labels in `resources/malicious_labels.txt` are canonical. Pipeline may propose new labels in `output/stage_4/label_proposals.md` but does not modify `malicious_labels.txt` directly.
2. **Output isolation:** Each stage writes exclusively to its own `output/stage_N/` directory.
3. **Manifest protocol:** Each stage writes `_manifest.json` in its output directory upon completion.
4. **Code location:** Detection pipeline code lives under `src/semia_audit/` with stage-numbered modules.
5. **Reproducibility:** Stages 1, 3, and 4 must be fully deterministic. Stage 2 heuristic extraction is deterministic; LLM residual uses majority vote (N≥3) and is cached by `(skill_id, source_hash, model_version)`.
6. **Traceability:** Every `Finding` must reference source IR nodes → source `InlinedSkill` sections → source line numbers in `SKILL.md`.

---

## 9. Dependencies

### Existing (in `pyproject.toml`)

- `pyyaml` — YAML front matter parsing
- `httpx` — HTTP client

### New (to add)

| Package | Purpose | Stage |
|---------|---------|-------|
| `mistune>=3.0` or `markdown-it-py>=3.0` | Robust markdown AST parser | 1 |
| `pydantic>=2.0` | IR schema definition + LLM structured output validation | 2 |
| `anthropic>=0.30` | LLM structured extraction (Claude) | 2 |
| `networkx>=3.0` | Graph data structure and algorithms (path search, reachability) | 3, 4 |

---

## 10. Open Items

| # | Question | Impact | Decision Needed By |
|---|----------|--------|--------------------|
| 1 | ~~Which LLM~~ → **Claude** (decided). Model version and tier (Sonnet vs Opus) TBD. | Cost, latency, quality | Phase 1 start |
| 2 | How many majority-vote repetitions (N) for LLM normalization? N=3 or N=5? | Reproducibility vs cost | Phase 1 |
| 3 | Cross-skill taint analysis (Stage 4 extension): scope in v2 or defer? | Needed for multi-skill attack chains | Phase 3 |
| 4 | Should we add new canonical labels for graph-based checks (e.g. `taint_to_financial_sink`, `policy_override_gap`)? | Affects label taxonomy | Phase 2 |
| 5 | IR serialization: JSON files per skill (current plan) vs. SQLite for query efficiency? | Caching, debugging, reproducibility | Phase 1 |

---

## 11. Relationship to Existing Artifacts

| Artifact | Role |
|----------|------|
| `output/benchmark_root.csv` | Master benchmark; receives `semia_malicious_labels` from `output/stage_4/benchmark_semia.csv` |
| `output/benchmark_vts.csv` | Evaluation baseline (comparison target) |
| `resources/malicious_labels.txt` | Canonical label set; pipeline outputs map to these |
| `resources/benchmark_github_issues.csv` | Ground truth for evaluation |
| `output/motivating-example-clawnads.md` | Validation reference; pipeline must reproduce its analysis |
| `scripts/aggregate.py` | Merges `output/stage_4/benchmark_semia.csv` into `benchmark_root.csv` |
