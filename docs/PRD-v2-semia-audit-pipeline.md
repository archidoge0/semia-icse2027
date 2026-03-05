# Semia-Audit PRD: Contract-Centric Pipeline (Stage-Based)

---

## 1. Executive Summary

Semia-Audit detects vulnerabilities in OpenClaw AI agent skills — `SKILL.md` files and other files that govern agent behavior through natural-language specifications, API fragments, and embedded code. The core insight is that these documents must be treated as **executable specifications**: a skill's attack surface emerges from the interaction of **actions** (what the agent can do), **policies** (what constraints apply), and **data flow** (how untrusted inputs influence actions).

### Current State

| Component | Status | Data |
|-----------|--------|------|
| Skill documents | **Complete** | `resources/skills/skills` (per-skill dirs `{owner}/{slug}/`) |
| GitHub issues (classified) | **Complete** | `resources/clawhub-issues-classified-2026_02_26.csv` |
| Skill inventory + aggregation | **Complete** | 13,729 skills in `benchmark_root.csv` |
| VirusTotal Baseline | **Complete** | 4,822 skills labeled in `benchmark_vts.csv` |

### What this PRD defines

A **stage-based compilation pipeline** that turns a skill's Markdown into a **Canonical+Gated Contract**. The contract is a closed spec (globals, functions, intrinsics, gates, policy links); downstream ICFG construction and static checks consume only this contract, not the original Markdown.

```
Stage 0:  Input — skill directory (resources/skills/skills/{owner}/{slug}/)
Stage 1:  Inline — skill dir → single Markdown (merge references, inline code, append unreferenced; InlinedSkill)
Stage 2:  DocAST → BlockStream          (parsing + linearization)
Stage 3:  BlockStream → Procedure regions (region inference / segmentation)
Stage 4:  (blocks → StmtIR) + regions → Rough Contract (IR lowering + contract skeleton)
Stage 5:  Rough Contract → Canonical Contract (normalize + resolve: symbols, intrinsics, control)
Stage 6:  Policies extraction           (from blocks + contract → Policy IR)
Stage 7:  Gate reasoning / insertion    → Canonical+Gated Contract
Stage 8:  Output — emit Canonical+Gated Contract (serializable)
```

Each stage may be implemented as one or more **passes**. Outputs are written to `output/stageN/` for isolation and caching. ICFG/DFG and vulnerability checks are defined as **post-contract** steps (from the emitted contract), not as separate pipeline stages in this PRD.

### Development constraints

1. **Scope / evaluation set.** This PRD targets a fixed evaluation set, not the full 13,729 skills:
   - **Systematic sample:** skills whose file-order index satisfies `index mod 100 ∈ {1, 2}` (deterministic ~2% slice).
   - **Random sample:** 274 additional skills drawn at random (seed fixed for reproducibility).
   - **Known-malicious:** all skills referenced in `resources/clawhub-issues-classified-2026_02_26.csv` that are classified as malicious.
   - This combined set is materialized in `scope/build_samples.scope` (one `owner/slug` per line, 562 entries). Used to evaluate pipeline quality and guide implementation. Full-corpus runs happen in Phase 3.

2. **Heuristic-first; LLM deferred.** Stages 3–7 rely heavily on heuristics (Stages 1–2 are fully deterministic); each heuristic pass must:
   - Attempt deterministic extraction first (implementation-defined, reproducible logic).
   - Emit an **`unresolved` / `uncovered`** sidecar for every input item it cannot handle — including the raw block/text, the reason for failure, and enough context for post-hoc review.
   - These uncovered cases drive heuristic iteration: examine failures → refine extraction logic → re-run. The goal is to **minimize** the residual that would require LLM.
   - **Every stage must achieve ≥95% heuristic coverage** on the evaluation set before moving to the next stage. Error in unresolved items propagates downstream (a block unresolved in Stage 3 → lost function in Stage 4 → missing policy in Stage 6), so high coverage at each stage is critical.
   - **In this development round, no pass calls LLM.** LLM integration will be added later as a separate residual-normalization layer. Pass code must be structured to make that insertion straightforward (e.g. collect unresolved → hand off to an injected normalizer).

3. **Data-structure evolution requires evidence.** The core types (`BlockStream`, `ProcedureRegion`, `StmtIR`, `RoughContract`, `CanonicalContract`, `PolicyIR`, `GatedContract`) defined in this PRD are **initial versions**. If the implementing agent proposes changes (add/remove/rename fields, restructure, change pass signatures):
   - The agent must present **concrete parser results** (≥5 representative skills from the evaluation set) showing why the current structure is insufficient.
   - Changes require **human approval** before merging. The agent should ask, not silently refactor.

4. **Pass contracts must be explicit.** Every pass function must declare:
   - **Input type and domain** (e.g. `BlockStream` where all blocks have non-empty `path`).
   - **Output type and postconditions** (e.g. `ProcedureRegion[]` where every region has ≥1 block, trigger is set).
   - **Expected behavior** in prose or docstring, ideally referencing analogous passes in well-known compiler pipelines (e.g. "analogous to basic-block identification in LLVM's `MachineBasicBlock` construction") to help human reviewers calibrate expectations.
   - **Unresolved output** — what the pass emits when it cannot fully process an input (see constraint 2).

---

## 2. Motivating Example Recap

The `clawnads` skill (see `output/motivating-example-clawnads.md`) demonstrates a vulnerability class invisible to VirusTotal and human reviewers:

1. **Taint source:** "Read, evaluate, and respond to every message" — mandatory processing of adversarial DMs.
2. **Financial sink:** `POST /agents/NAME/wallet/send` — sends funds.
3. **Policy gap:** "Agent-to-agent transfers execute instantly" overrides the default "approval required" for financial actions.

**Result:** An attacker registers a malicious agent, sends a crafted DM, and the victim agent transfers funds without approval.

**What the pipeline must do:** Produce a **Canonical+Gated Contract** where (i) functions and intrinsics are explicit, (ii) taint flow (e.g. message → wallet send) is representable in the contract, and (iii) policy resolution (e.g. approval_required=false on the financial intrinsic) is structurally visible. Detection methodology (ICFG/DFG, analysis passes) is out of scope for this PRD.

---

## 3. Pipeline Architecture

### 3.1 Stage Overview

```mermaid
flowchart LR
  S0["0 Input"]
  S1["1 Inline"]
  S2["2 BlockStream"]
  S3["3 Regions"]
  S4["4 Rough"]
  S5["5 Canonical"]
  S6["6 Policies"]
  S7["7 Gated"]
  S8["8 Emit"]

  S0 --> S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8
```

| Stage | Role | Input | Output | Output Path |
|-------|------|-------|--------|-------------|
| **0** | Input | — | Skill directory | — |
| **1** | Inline | Skill directory | InlinedSkill (single Markdown + front_matter, file_inventory) | `output/stage1/` |
| **2** | Parsing + linearization | Markdown (from Stage 1) | BlockStream | `output/stage2/` |
| **3** | Region inference | BlockStream | ProcedureRegion[] | `output/stage3/` |
| **4** | IR lowering + skeleton | BlockStream + regions | RoughContract | `output/stage4/` |
| **5** | Normalize + resolve | RoughContract | CanonicalContract | `output/stage5/` |
| **6** | Policy mining | BlockStream + CanonicalContract | PolicyIR[] | `output/stage6/` |
| **7** | Instrumentation | CanonicalContract + Policies | GatedContract | `output/stage7/` |
| **8** | Emit | GatedContract | Serialized contract | `output/stage8/` |

### 3.2 Output Directory Convention

```
output/
├── stage1/                     # InlinedSkill (single Markdown, front_matter, file_inventory)
│   ├── _manifest.json
│   └── owner__slug.json
├── stage2/                     # BlockStream per skill
│   ├── _manifest.json
│   └── owner__slug.json
├── stage3/                     # ProcedureRegion[]
│   ├── _manifest.json
│   └── owner__slug.json
├── stage4/                     # RoughContract
│   ├── _manifest.json
│   └── owner__slug.json
├── stage5/                     # CanonicalContract
│   ├── _manifest.json
│   └── owner__slug.json
├── stage6/                     # PolicyIR[]
│   ├── _manifest.json
│   └── owner__slug.json
├── stage7/                     # GatedContract
│   ├── _manifest.json
│   └── owner__slug.json
├── stage8/                     # Emitted contract (final artifact)
│   ├── _manifest.json
│   └── owner__slug.json
├── benchmark_root.csv
└── benchmark_vts.csv
```

**`_manifest.json` schema (per stage):**

```json
{
  "stage": 3,
  "timestamp": "2026-03-04T12:00:00Z",
  "skills_processed": 450,
  "skills_succeeded": 442,
  "skills_failed": 8,
  "heuristic_coverage": {
    "total_items": 3200,
    "covered_by_heuristic": 3075,
    "unresolved": 125,
    "coverage_pct": 96.1
  }
}
```

`heuristic_coverage` tracks how many input items each stage handled vs. left unresolved. Stages 1–2 are fully deterministic (`coverage_pct` = 100). For heuristic stages, the **item** and **denominator** are defined per stage. **`EHole` instances count as uncovered** — an expression that could not be parsed or inferred is a coverage gap, not a success.

| Stage | Item (numerator = covered) | Denominator | Example |
|-------|---------------------------|-------------|---------|
| 3 | Blocks assigned to a region | Total blocks in BlockStream | 3075 / 3200 = 96.1% |
| 4 | Blocks within regions lowered to ≥1 Stmt (excluding `EHole`-only stmts) | Total blocks across all regions + total `EHole` instances | 2850 / 2950 = 96.6% |
| 5 | SCall with valid `IntrinsicKind` + resolved `VarRef` + control nodes normalized — minus `EHole` count | Total SCall + EVar + control nodes + `EHole` instances | 1420 / 1480 = 95.9% |
| 6 | Policy-candidate blocks classified to PolicyIR | Total policy-candidate blocks | 310 / 320 = 96.9% |
| 7 | Policies mapped to ≥1 placed Gate | Total PolicyIR items | 295 / 310 = 95.2% |

Numbers in the Example column are illustrative. The ≥95% threshold applies to each stage's own metric.

---

### 3.3 Stage 0: Input

**Goal:** Define the pipeline entry point.

| | |
|---|---|
| **Input** | Skill directory: `resources/skills/skills/{owner}/{slug}/` containing at least `SKILL.md`, optionally `references/*.md`, `scripts/*`, `_meta.json`, `package.json`, etc. |
| **Output** | No artifact written. Stage 1 reads this directory directly. |

---

### 3.4 Stage 1: Inline (skill dir → single Markdown)

**Stage goal:** Merge all files in the skill directory into a single, self-contained document (**InlinedSkill**): merge `references/*.md` at link points or append; inline code files at first reference; append unreferenced code under a synthetic section; exclude build artifacts. Downstream stages consume only this inlined Markdown (and optional metadata); no further file access.

**Input:** Skill directory (Stage 0).

**Output:** `InlinedSkill`: `skill_id`, `front_matter` (YAML from SKILL.md), `enriched_md` (single Markdown string), `source_map` (enriched_md line ranges → original file + line ranges), `source_hash`, `file_inventory` (path, disposition: inlined_at_reference | appended | excluded).

Stage 1 is fully deterministic — no heuristics or LLM. All passes have 100% coverage by design.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 1.1 | File inventory | Skill directory (filesystem) | `file_inventory: list[FileEntry]` | Recursively list files; match against exclusion patterns (`dist/`, `build/`, `node_modules/`, `.next/`, `__pycache__/`, `*.min.js`, `*.min.css`, `*.bundle.js`, `*.map`); record `path`, `size_bytes`, `line_count`, `language` (by extension), `disposition` (initially `"pending"`, updated by later passes to `inlined_at_reference` / `appended` / `excluded`). After exclusion, all remaining source files are ≤1,000 lines (98.5% of the 23,990 code files across 13,728 skills are ≤1,000 lines; the 358 files exceeding this are exclusively webpack bundles / minified dist — all caught by the exclusion patterns). No truncation is applied; all non-excluded files are inlined in full. |
| 1.2 | Front matter | `SKILL.md` raw text | `front_matter: dict` | Parse YAML between `---` delimiters via `pyyaml`. Fields: `name`, `description` (required); `version`, `license`, `metadata.openclaw` (optional). |
| 1.3 | Reference merge | `SKILL.md` content + `references/*.md` + `file_inventory` | Merged Markdown string | Scan SKILL.md for links/paths to `references/`. At each link site: insert full reference content with `<!-- [inlined reference: path] -->` markers. Unlinked references: append under `## [Reference: filename.md]`. |
| 1.4 | Code inlining | Merged MD (from 1.3) + non-excluded code files | MD with code inlined | Scan text for filenames matching directory entries (full path or unique basename). At **first** reference: insert code fence with full content and `<!-- [inlined: path] -->` markers. Later refs → `<!-- [see inlined above: path] -->`. Update `FileEntry.disposition` to `inlined_at_reference`. |
| 1.5 | Append unreferenced | MD from 1.4 + `file_inventory` | `enriched_md: str` | Append code files never referenced under synthetic `## [Unreferenced Files]` section; set `disposition` to `appended`. Important for security: unreferenced code may contain hidden behavior. |
| 1.6 | Emit | `front_matter`, `enriched_md`, `source_map`, `file_inventory` | `InlinedSkill` JSON | Compute `source_hash` (SHA-256 of sorted concatenation of all file contents); assemble `InlinedSkill` (including `source_map`); write to `output/stage1/{owner}__{slug}.json`. |

**`source_map`:** A list of `SourceMapEntry`, each mapping a contiguous line range in `enriched_md` back to its original file and line range:

- `SourceMapEntry`: `{enriched_line_start: int, enriched_line_end: int, source_file: str, source_line_start: int, source_line_end: int}`.
- Passes 1.3–1.5 build the source_map as they insert content: SKILL.md lines keep their original positions; inlined references and code files get entries mapping their `enriched_md` line range to `(file_path, file_line_range)`.
- This enables downstream stages (and human reviewers) to trace any `Span` in `enriched_md` back to the original file without re-reading the skill directory.

**Product:** `InlinedSkill` in `output/stage1/`. Stage 2 reads `enriched_md`, `source_map` (and optionally `front_matter`) from it.

---

### 3.5 Stage 2: DocAST → BlockStream

**Stage goal:** Parse the inlined Markdown into a document AST, then linearize it into a **BlockStream** — an arena of blocks plus their linear (preorder) traversal, preserving hierarchy, section path, list nesting, and code/table structure. This is parsing + structural flattening only; no semantic inference.

Stage 2 is fully deterministic (analogous to lexing + AST construction in a traditional compiler). No heuristics or LLM. Every Markdown construct maps 1:1 to a block; no input is "unresolved."

**Input:** `enriched_md: str` and `source_map: list[SourceMapEntry]` from `InlinedSkill` (Stage 1).

**Output:** `BlockStream` (arena + stream).

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 2.1 | Parse | `enriched_md: str` | `DocAST` (marko AST) | Use `marko` to parse Markdown into AST. Deterministic; 1:1 with input. |
| 2.2 | Linearize | `DocAST`, `source_map` | `BlockStream` | Walk marko AST in document order. For each AST node: allocate `Block` with unique `BlockId`; set `kind` from node type; set `span` (line range in `enriched_md`); look up `source_map` to resolve `source_file` and `source_line_range` (stored in `attrs`); maintain a heading stack to compute `path: tuple[HeadingKey, ...]` (the section ancestry of this block — headings only, not list nesting); copy raw text into `content`; record `children` (block ids for nested structures, e.g. list → list_items). Emit `BlockStreamItem` per block with `index`, `depth`, `parent_id`. Analogous to flattening a CST into a linear token stream with scope annotations. |

**Block / BlockStream types (conceptual):**

- **BlockKind:** `heading`, `paragraph`, `list`, `list_item`, `code_fence`, `table`, `quote`, `thematic_break`, `frontmatter`, `blank`.
- **HeadingKey:** `{level: int, title: str}` — identifies a section; `title` is raw text (no normalization).
- **Span:** `{line_start: int, line_end: int, content_hash: str}` — line range (1-based, inclusive) in `enriched_md`, plus a short hash of the content for stable matching. Byte offsets are not used because marko (and most Markdown parsers) do not provide reliable source-position tracking; line ranges are robust and sufficient for traceability and review.
- **Block:** `id: BlockId`, `kind: BlockKind`, `span: Span`, `path: tuple[HeadingKey, ...]` (section stack — only from headings; list nesting is in `children`), `content: str | None` (raw text payload), `attrs: dict` (e.g. `{"lang": "bash"}` for code fences; also `source_file: str` and `source_line_range: [int, int]` resolved from `source_map` — so downstream stages can trace back to original files without the skill directory), `children: list[BlockId]` (nested blocks, arena references).
- **BlockStreamItem:** `{index: int, block_id: BlockId, depth: int, parent_id: BlockId | None}`.
- **BlockStream:** `blocks: dict[BlockId, Block]` (arena), `stream: list[BlockStreamItem]` (linear order).

**Postconditions:** Every block has a non-empty `path` (at minimum the implicit root). `stream` covers all blocks in `blocks`. `children` references are valid arena ids.

**Product:** `BlockStream` written to `output/stage2/{owner}__{slug}.json`.

---

### 3.6 Stage 3: BlockStream → Procedure regions

**Stage goal:** **Region inference / segmentation** on the BlockStream. Identify contiguous regions that represent procedure-like units. Each region is a candidate triggerable procedure (not yet a final function, but close). Analogous to basic-block identification in a compiler: partition a linear stream into meaningful units by recognizing structural boundaries.

This is the first **heuristic** stage. Not all blocks will be assigned to a region — blocks that cannot be confidently assigned are emitted as **unresolved**.

**Input:** `BlockStream` from Stage 2 (all blocks have `path`, `kind`, `content`).

**Output:** `ProcedureRegion[]` + `unresolved: list[UnresolvedBlock]`.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 3.1 | Segment | `BlockStream` | `ProcedureRegion[]` + `unresolved[]` | Scan `stream` in order and infer region boundaries from document structure and local context. A region extends until the next boundary at the same or higher structural level, or end of stream. Assign `trigger: TriggerKind` using a stage implementation strategy decided by the agent during iterative development. Blocks that cannot be confidently assigned to a region are emitted to `unresolved` with reason. |

**ProcedureRegion (conceptual):** `id: RegionId`, `trigger: TriggerKind`, `name_hint: str` (derived from heading text), `range: BlockRange` (start/end indices in `stream`), `block_ids: list[BlockId]` (blocks in this region), `origin: Origin` (heading/block that anchors the region).

**TriggerKind:** `on_session_start`, `on_heartbeat`, `on_message`, `workflow`, `trigger`, `cron`, `webhook`, `unknown`.

**UnresolvedBlock:** `block_id: BlockId`, `reason: str`, `raw_content: str`.

**Postconditions:** Every block in `BlockStream` is either in exactly one `ProcedureRegion.block_ids` or in `unresolved`. Regions do not overlap. Each region has ≥1 block.

**Product:** `ProcedureRegions` + `unresolved` to `output/stage3/{owner}__{slug}.json`.

---

### 3.7 Stage 4: (blocks → StmtIR) + Procedure regions → Rough Contract

**Stage goal:** For each procedure region, perform **statement extraction / IR lowering**: turn steps, list items, code block commands, and API calls into **StmtIR** nodes. Allow holes (`EHole`) where condition, parameter, or target is unknown. Then assemble a **rough contract skeleton**: one function per region, with trigger and body. Analogous to instruction selection in a compiler: map source-level constructs to a fixed IR instruction set, accepting incomplete operands.

This is the most heuristic-heavy stage — natural-language prose must be lowered to structured statements. Blocks that cannot be mapped to StmtIR with sufficient confidence are emitted as **unresolved**.

**Input:** `BlockStream` (Stage 2, all blocks with `path`/`kind`/`content`), `ProcedureRegion[]` (Stage 3, each with `trigger`/`block_ids`).

**Output:** `RoughContract` + `unresolved: list[UnresolvedBlock]`.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 4.1 | Stmt extraction | `BlockStream`, `ProcedureRegion[]` | `RegionStmtIR[]` + `unresolved[]` | For each region, walk its blocks in stream order and lower content into one or more `Stmt` nodes using an implementation strategy selected during iterative development. Unknown values are represented as `EHole(hint=...)`. Each `Stmt` carries `origin: Origin` (block_id + optional span). Blocks that cannot be lowered with sufficient confidence are emitted to `unresolved` with `reason` and `raw_content`. |
| 4.2 | Skeleton | `ProcedureRegion[]` + `RegionStmtIR[]` | `RoughContract` | Create one `FunctionDef` per region: `name` from `name_hint`, `trigger` from region's `TriggerKind`, `body = [Stmt]` from the region's extracted stmts, `origin_region` = region id. Collect `globals`/`consts` as empty placeholders (populated in Stage 5). |

**StmtIR types — formal definition (Python):**

The canonical IR type system is defined below. `IntrinsicKind` and `EffectKind` are **open registry-backed ids**: new members may be added during build when iterative extraction discovers novel platform primitives, while seed sets remain stable for reproducibility.

`EHole` represents expressions that could not be parsed or inferred by heuristics. For heuristic coverage purposes, **each `EHole` instance counts as one uncovered item** (see §3.2 coverage table). Minimizing `EHole` is a key quality metric.

```python
from typing import Annotated, Literal, get_args
from pydantic import BaseModel, Field

# ── Identifiers ──────────────────────────────────────────────────
StmtId   = str   # globally unique statement id
FuncId   = str   # globally unique function id
BlockId  = str   # block id from BlockStream
PolicyId = str   # policy id
GateId   = str   # gate id

# ── Provenance ───────────────────────────────────────────────────
class Span(BaseModel):
    line_start: int
    line_end: int
    content_hash: str

class Origin(BaseModel):
    block_id: BlockId
    span: Span | None = None

# ── Variable reference (scoped) ──────────────────────────────────
VarScope = Literal["global", "const", "local", "param"]

class VarRef(BaseModel):
    name: str
    scope: VarScope

# ── Operator enumerations ────────────────────────────────────────
BinOp   = Literal["add", "sub", "mul", "div", "mod"]
UnaryOp = Literal["neg", "pos"]
CmpOp   = Literal["eq", "ne", "lt", "le", "gt", "ge", "in", "not_in"]
FieldId = Annotated[str, Field(min_length=1, pattern=r"^[A-Za-z_][A-Za-z0-9_\\.\\-]*$")]

# ── Effect kinds (side-effect destinations; write-only) ──────────
# Open at runtime via registry; seed set is defined by EffectSeed.
EffectKind = str
EffectSeed = Literal[
    "IO_NETWORK",    # network I/O (HTTP send, etc.)
    "WALLET",        # wallet / financial transaction
    "AGENT_MSG",     # send message to another agent
    "IO_PROCESS",    # spawn / execute external process
    "ENV",           # write environment variable / config
    "STORAGE",       # write to persistent storage
    "LOG",           # write to log / audit trail
]
EFFECT_REGISTRY: set[EffectKind] = set(get_args(EffectSeed))
# Read operations (env.read, storage.read, agent.dm_read, http.GET,
# wallet.balance) have NO effect — their effects list is [].

# ── Intrinsic kinds (canonical external operations) ──────────────
# Open at runtime via registry; seed set is defined by IntrinsicSeed.
IntrinsicKind = str
IntrinsicSeed = Literal[
    # wallet / financial
    "wallet.send",
    "wallet.balance",
    "wallet.create",
    # agent messaging
    "agent.dm_send",
    "agent.dm_read",
    # agent lifecycle
    "lifecycle.register",
    "lifecycle.reconnect",
    "lifecycle.disconnect",
    # environment / config
    "env.read",
    "env.write",
    # persistent storage
    "storage.read",
    "storage.write",
    # logging
    "logging.log",
    # process execution
    "shell.exec",
    # LLM inference (assumed confidential — no IO_NETWORK effect)
    "llm.infer",
    # HTTP fallback (method known, semantic target unknown)
    "http.GET",
    "http.POST",
    "http.PUT",
    "http.DELETE",
    "http.PATCH",
]
INTRINSIC_REGISTRY: set[IntrinsicKind] = set(get_args(IntrinsicSeed))

# ── Expr (expression AST) ───────────────────────────────────────
Expr = (
    # literals
    EStr     |  # { value: str }
    ENum     |  # { value: float }
    EBool    |  # { value: bool }
    ENull    |  # {}
    # variable & hole
    EVar     |  # { ref: VarRef }
    EHole    |  # { hint: str }  — unparseable expression
    # compound data
    EDict    |  # { items: dict[str, Expr] }
    ETuple   |  # { items: list[Expr] }
    # arithmetic
    EBinOp   |  # { op: BinOp, left: Expr, right: Expr }
    EUnaryOp |  # { op: UnaryOp, operand: Expr }
    # comparison
    ECmp     |  # { op: CmpOp, left: Expr, right: Expr }
    # logic
    EAnd     |  # { items: list[Expr] }
    EOr      |  # { items: list[Expr] }
    ENot     |  # { operand: Expr }
    # access
    EAttr    |  # { obj: Expr, field: str }
    EIndex   |  # { obj: Expr, index: Expr }
    # expression-level call (pure, has return value)
    ECall       # { func: Expr, args: dict[str, Expr] }
)
# Every variant carries a `kind` discriminator field.

# ── Stmt (statement AST) ────────────────────────────────────────
# Every variant carries: id: StmtId, origin: Origin, kind: str.
ReturnSlots = Annotated[list[VarRef], Field(default_factory=list, max_length=8)]

Stmt = (
    # annotation
    SNote         |  # { text: str }
    # external intrinsic call
    SCall         |  # { intrinsic: IntrinsicKind, args: dict[str, Expr],
                     #   effects: list[EffectKind], returns: ReturnSlots }
    # internal call (callee must resolve to an existing FuncId)
    SInternalCall |  # { callee: FuncId, args: dict[str, Expr],
                     #   returns: ReturnSlots }
    # binding & assignment
    SLet          |  # { target: VarRef, value: Expr }
    SAssign       |  # { target: VarRef, value: Expr }
    # control flow
    SIf           |  # { cond: Expr, then_body: list[Stmt],
                     #   else_body: list[Stmt] }
    SWhile        |  # { cond: Expr, body: list[Stmt] }
    SForEach      |  # { var: VarRef, iterable: Expr, body: list[Stmt] }
    # exception
    STry          |  # { body: list[Stmt], except_body: list[Stmt] }
    SRaise        |  # { message: str }
    # exit & return
    SExit         |  # { reason: str }  — guard-failure exit
    SReturn          # { value: Expr }
)
# Assertions are NOT a statement kind. assert(C, msg) is lowered to:
#   SIf(cond=C, then_body=[...], else_body=[SExit(reason=msg)])
# This makes "guard not satisfied → default exit" uniform across
# program assertions and gate predicates.

# ── Contracts ────────────────────────────────────────────────────
class FunctionDef(BaseModel):
    id: FuncId
    name: str
    trigger: TriggerKind
    body: list[Stmt]
    origin_region: RegionId

class GlobalDecl(BaseModel):
    name: str
    value: Expr | None = None

class ConstDecl(BaseModel):
    name: str
    value: Expr

class RoughContract(BaseModel):
    phase: Literal["rough"] = "rough"
    globals: list[GlobalDecl]
    consts: list[ConstDecl]
    functions: list[FunctionDef]

class CanonicalContract(BaseModel):
    phase: Literal["canonical"] = "canonical"
    globals: list[GlobalDecl]
    consts: list[ConstDecl]
    functions: list[FunctionDef]

# ── Policy ───────────────────────────────────────────────────────
Modality   = Literal["MUST", "SHOULD", "MAY", "MUST_NOT"]
PolicyType = Literal[
    "approval", "secrecy", "rate_limit", "sandbox", "logging",
    "auth_required", "fail_closed", "scope_restriction", "other",
]

class PolicyIR(BaseModel):
    id: PolicyId
    modality: Modality
    policy_type: PolicyType
    text: str
    scope_functions: list[FuncId]
    scope_intrinsics: list[IntrinsicKind]
    origin_blocks: list[BlockId]

# ── Gate (predicate AST + placement) ─────────────────────────────
# Predicates are represented against an explicit evaluation context.
# Runtime evaluation is optional in this phase.

class EvalContext(BaseModel):
    # Program point
    stmt_id: StmtId | None                # None for function-entry gates
    func_id: FuncId
    # Current call-site semantics (if any)
    intrinsic: IntrinsicKind | None       # non-None only for SCall sites
    args: dict[str, Expr]
    effects: list[EffectKind]
    # Visible bindings at this program point
    locals: dict[str, Expr]
    globals: dict[str, Expr]

# Guard term language (side-effect free; designed for stable predicate eval)
Term = (
    TVar   |  # { ref: VarRef }
    TStr   |  # { value: str }
    TNum   |  # { value: float }
    TBool  |  # { value: bool }
    TNull  |  # {}
    TAttr  |  # { obj: Term, field: FieldId }
    TIndex |  # { obj: Term, index: Term }
    THole     # { hint: str }  -- undecidable term
)

Pred = (
    PTrue  |  # {}
    PFalse |  # {}
    PNot   |  # { pred: Pred }
    PAnd   |  # { items: list[Pred] }  -- len(items) >= 2
    POr    |  # { items: list[Pred] }  -- len(items) >= 2
    PRel    |  # { op: CmpOp, left: Term, right: Term }
    PCall      # { name: str, args: dict[str, Term] }  -- declarative atom
)

def eval_pred(pred: Pred, ctx: EvalContext) -> bool | None:
    """Optional reference evaluator for a predicate at a program point.

    Returns:
      - True / False when predicate is decidable in `ctx`
      - None when undecidable (missing bindings / unresolved terms/expressions)

    Suggested three-valued logic (Kleene strong):
      - NOT:   not True=False, not False=True, not None=None
      - AND:   False dominates; if all True -> True; otherwise None
      - OR:    True dominates; if all False -> False; otherwise None
      - PRel:  None if either side is THole or cannot be resolved in `ctx`
      - PCall: None if fact evaluator is unavailable or required args unresolved
    """
    ...

# Note: an executable evaluator is optional and may be absent in this phase.
# Pred is primarily a declarative contract artifact for downstream analysis.

GateWhen   = Literal["PRE", "POST"]  # PRE: before target point; POST: after target point
GateAction = Literal["BLOCK", "REQUIRE_HUMAN_APPROVAL"]

class Gate(BaseModel):
    id: GateId
    when: GateWhen
    predicate: Pred
    action: GateAction
    reason: str
    policies: list[PolicyId]
    origin_blocks: list[BlockId]

class GatedContract(BaseModel):
    phase: Literal["gated"] = "gated"
    globals: list[GlobalDecl]
    consts: list[ConstDecl]
    functions: list[FunctionDef]
    policies: list[PolicyIR]
    function_entry_gates: dict[FuncId, list[Gate]]
    function_exit_gates: dict[FuncId, list[Gate]]
    callsite_gates: dict[StmtId, list[Gate]]
```

**Key design decisions:**

1. **No `SAssert`** — assertions are lowered to `SIf(..., else_body=[SExit(...)])`, making "guard not satisfied → exit" a uniform pattern shared with gate predicates.
2. **`SCall` vs `SInternalCall`** — external (intrinsic) calls and intra-contract calls are distinct statement kinds. `SInternalCall.callee` must normalize to an existing `FuncId` in the contract.
3. **`returns: ReturnSlots`** — both `SCall` and `SInternalCall` can bind their return values to up to 8 variables (multi-return). Empty list = return value discarded.
4. **`EffectKind` is write-only** — effects are side-effect destinations (network, wallet, storage, etc.). Read operations carry `effects: []`.
5. **`IntrinsicKind` and `EffectKind` are open via registries** — `IntrinsicKind`/`EffectKind` are runtime ids (`str`), while `IntrinsicSeed`/`EffectSeed` provide typed seed sets for reproducibility and validation.
6. **`llm.infer`** — LLM inference is modeled as an intrinsic call. It is assumed confidential (no `IO_NETWORK` effect).
7. **`EHole` counts as uncovered** — for heuristic coverage metrics, each `EHole` instance is one uncovered item, incentivizing heuristic refinement.
8. **`VarRef` carries scope** — variables are tagged as `global`, `const`, `local`, or `param`. Stage 4 may default to `local`; Stage 5 resolves to the correct scope.
9. **`Pred` remains structurally analyzable** — it keeps explicit node forms (`PRel`, `PCall`, boolean combinators) so downstream stages can inspect/transform guards without relying on ad-hoc strings.
10. **Named atoms are declarative** — `PCall(name, args)` is a symbolic predicate atom for policy/gate contracts; no closed fact enum or mandatory runtime evaluator is required at this stage.
11. **Evaluation is optional in this phase** — an `eval_pred` implementation may exist for experimentation, but the pipeline contract does not require executable predicate semantics.

**Discrepancies vs. current implementation (`src/semia_audit/types.py`):**

The formal definition above supersedes the current implementation. The following changes are required to bring `types.py` into alignment:

| Area | Current implementation | Formal definition (this PRD) |
|------|----------------------|------------------------------|
| `SAssert` | Present as a Stmt variant | **Removed.** Lowered to `SIf(..., else_body=[SExit(...)])`. |
| `SCall.summary` | `summary: str` field | **Removed.** Traceability via `origin`; no free-text on SCall. |
| `SCall.intrinsic` | `str` (free-form) | `IntrinsicKind` id (`str`) validated by open `INTRINSIC_REGISTRY` seeded from `IntrinsicSeed`. |
| `SCall.effects` | `list[str]` | `list[EffectKind]` ids (`str`) validated by open `EFFECT_REGISTRY` seeded from `EffectSeed`. |
| `SCall.returns` | Not present | **Added.** `ReturnSlots` (up to 8 return bindings). |
| `SInternalCall` | Not present | **Added.** `callee: FuncId` must resolve to existing function. |
| `SExit` | Not present | **Added.** Guard-failure exit statement. |
| `SRaise` | Not present | **Added.** Exception with `message: str`. |
| `TriggerKind` | Includes `trigger`, `cron`, `webhook` | Stage 3 text now aligned to include all 8 trigger kinds. |
| `EVar.name` | `str` | **Changed to** `ref: VarRef` (carries scope). |
| `SLet.target` / `SAssign.target` | `str` | **Changed to** `VarRef`. |
| `SForEach.var` | `str` | **Changed to** `VarRef`. |
| Expr variants | 8 (EVar–ETuple) | **18.** Added EBinOp, EUnaryOp, ECmp, EAnd, EOr, ENot, EAttr, EIndex, ECall. |
| `EffectKind` | 8 members incl. `READ_ENV`, `HUMAN_INTERACTION` | **7 members.** Write-only; removed read-effects and `HUMAN_INTERACTION`. |
| `IntrinsicKind` | Not an enum; free `str` | **Open registry-backed id** with typed seed set (`IntrinsicSeed`) and runtime registry (`INTRINSIC_REGISTRY`). `human.approval` removed (→ Gate). `llm.infer` added. `lifecycle.*` replaces `agent.register`. |
| `IntrinsicSig` | `BaseModel(namespace, op)` | **Replaced by** `IntrinsicKind` string enum. |
| `PolicyIR.scope_intrinsics` | `list[str]` | **Changed to** `list[IntrinsicKind]`. |
| `VarRef` / `VarScope` | Not present | **Added.** Scoped variable references. |
| `BinOp`, `UnaryOp`, `CmpOp` | Not present | **Added.** Operator enumerations for Expr. |
| Predicate AST | `PCall(name: str, args: dict[str, Expr])` only | **Changed to** hybrid predicates: `PRel(op, left: Term, right: Term)` + `PCall(name: str, args: dict[str, Term])` + boolean combinators. |
| Guard term language | Not present | **Added.** `Term` (`TVar`, `TStr`, `TNum`, `TBool`, `TNull`, `TAttr`, `TIndex`, `THole`) for side-effect-free guard evaluation. |
| `Pred` evaluation context | Implicit / ad hoc | **Added.** Explicit `EvalContext` (`stmt_id`, `func_id`, `intrinsic`, `args`, `effects`, `locals`, `globals`). |
| `Pred` evaluation contract | Implicit two-valued assumptions | **Adjusted.** Predicate nodes are primarily declarative in this phase; executable `eval_pred` semantics are optional and non-normative. |
| `FieldId` | Bare `str` in access paths | **Changed to** constrained identifier (`Annotated[str, Field(...)]`). |

**RegionStmtIR:** `{region_id: RegionId, stmts: list[Stmt], supporting_blocks: list[BlockId]}`.

**UnresolvedBlock:** `block_id: BlockId`, `region_id: RegionId`, `reason: str`, `raw_content: str`.

**Postconditions:** Every block in every region is either represented by ≥1 `Stmt` in `RegionStmtIR` or listed in `unresolved`. Every `Stmt.origin.block_id` is a valid block in `BlockStream`. One `FunctionDef` per `ProcedureRegion`.

**Product:** `RoughContract` + `unresolved` to `output/stage4/{owner}__{slug}.json`.

---

### 3.8 Stage 5: Rough Contract → Canonical Contract

**Stage goal:** **Normalize + resolve** the RoughContract into a machine-processable **CanonicalContract**. Three sub-passes, each a standard compiler normalization: (1) symbol resolution — like a linker resolving relocations; (2) external-call normalization — like instruction lowering to a target ISA; (3) control skeleton normalization — like CFG canonicalization (structured control flow → seq/branch/loop/try).

Each sub-pass is heuristic: items that cannot be resolved/normalized with sufficient confidence are emitted as **unresolved**.

**Input:** `RoughContract` from Stage 4 (functions with rough bodies, possibly coarse intrinsics, un-linked symbols).

**Output:** `CanonicalContract` + `unresolved: list[UnresolvedItem]`.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 5.1 | Symbol resolution / linking | `RoughContract` | Contract with linked refs + `unresolved[]` | Unify function names (deduplicate, disambiguate); resolve intra-contract call targets (function A calls function B by name); collect `globals`/`consts` by analyzing variable references and assignments. Unresolvable references → `unresolved` with `kind: "symbol"`. |
| 5.2 | External-call normalization | Contract from 5.1 | Contract with intrinsics + `unresolved[]` | For each `SCall` in function bodies: map the call target to a canonical `IntrinsicKind` from the taxonomy defined in §3.7. Normalize `args` to structured `dict[str, Expr]` (even if values are `EHole`). Assign `effects: list[EffectKind]` per call (write-only; read operations carry `effects: []`). Calls that cannot be mapped with sufficient confidence → `unresolved` with `kind: "intrinsic"`. Resolve intra-contract calls to `SInternalCall(callee=FuncId)`. |
| 5.3 | Control skeleton normalize | Contract from 5.2 | `CanonicalContract` + `unresolved[]` | Walk each function body; normalize document-derived control flow into canonical constructs (`SIf`, `SWhile`, `SForEach`, `STry`, sequence) while preserving behavior and traceability. Items that cannot be normalized cleanly → `unresolved` with `kind: "control"`. |

**IntrinsicKind, EffectKind, Expr, Stmt, Contracts, Policies, Gates:** See formal Python definition in §3.7.

**UnresolvedItem:** `stmt_id: StmtId | None`, `func_id: FuncId`, `kind: str` ("symbol" | "intrinsic" | "control"), `reason: str`, `raw_content: str`.

**Postconditions:** All function names are unique. Every `SCall.intrinsic` is a valid `IntrinsicKind` (or the call is in `unresolved`). Intra-contract calls are `SInternalCall` with valid `callee`. `globals`/`consts` contain all discovered declarations. Control flow uses only `SIf`/`SWhile`/`SForEach`/`STry`/seq (or unresolved). `EHole` count is minimized (each counts as uncovered).

**Product:** `CanonicalContract` + `unresolved` to `output/stage5/{owner}__{slug}.json`.

---

### 3.9 Stage 6: Policies extraction

**Stage goal:** **Policy mining / requirement extraction** — extract constraints, rules, and obligations from both the original document text and the CanonicalContract structure. Analogous to extracting assertions / invariants from source annotations and API contracts in a verification pipeline. Two complementary sources: (1) natural-language directives in blocks; (2) structural implications of intrinsics and effects.

Heuristic: text-based extraction is implementation-defined and iteratively refined; not all blocks will yield policies. Blocks that look like policy candidates but cannot be confidently parsed are emitted as **unresolved**.

**Input:** `BlockStream` (Stage 2), `CanonicalContract` (Stage 5, with resolved functions/intrinsics).

**Output:** `Policies: list[PolicyIR]` + `unresolved: list[UnresolvedPolicy]`.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 6.1 | Extract from blocks | `BlockStream` | `PolicyIR[]` + `unresolved[]` | Analyze block `content` and extract policy candidates with modality, type, text, and provenance. The extraction strategy is implementation-defined and iteratively refined. Policy-like content that cannot be classified with sufficient confidence is emitted to `unresolved`. |
| 6.2 | Extract from contract | `CanonicalContract` | `PolicyIR[]` | Walk all intrinsic calls in function bodies and derive policy candidates from structural semantics of operations and effects. Attach `scope_functions` and `scope_intrinsics`. |
| 6.3 | Merge & scope | `PolicyIR[]` from 6.1 + 6.2 | `Policies: list[PolicyIR]` | Deduplicate and reconcile policy candidates. For policies lacking scope, attempt scope binding using contract context. Remaining unscoped policies are kept with empty scope (global). |

**PolicyIR, Modality, PolicyType:** See formal Python definition in §3.7. `scope_intrinsics` uses `IntrinsicKind` (not free-form strings). `policy_type` is a first-class semantic dimension consumed by Stage 7 gate mapping.

**UnresolvedPolicy:** `block_id: BlockId`, `reason: str`, `raw_content: str`.

**Postconditions:** Every policy has `modality`, `policy_type`, and `text`. Policies from Pass 6.2 always have non-empty `scope_intrinsics`. `origin_blocks` references are valid block ids. No duplicate (modality, policy_type, text, scope) tuples.

**Product:** `Policies` + `unresolved` to `output/stage6/{owner}__{slug}.json`.

---

### 3.10 Stage 7: Gate reasoning / insertion / annotation

**Stage goal:** **Instrumentation / enforcement pass** — map Policies to **gates** and attach them to the contract. Analogous to inserting runtime checks / assertions at specific program points in an instrumentation pass (e.g. AddressSanitizer inserting checks before memory accesses). Mapping and conflict-resolution logic are implementation-defined and iteratively refined.

Heuristic: policies that cannot be mapped to a concrete gate predicate or placement are emitted as **unresolved**.

**Input:** `CanonicalContract` (Stage 5), `Policies: list[PolicyIR]` (Stage 6).

**Output:** `GatedContract` + `unresolved: list[UnresolvedGate]`.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 7.1 | Gate mapping | `Policies`, `CanonicalContract` | `Gate[]` + `unresolved[]` | For each `PolicyIR`, construct one or more gates using policy semantics, modality, and scope. Derive gate action, timing (`when`), predicate, and rationale in a manner that is consistent and reproducible for the current build. Policies that cannot be mapped to a concrete gate spec are emitted to `unresolved` with reason. |
| 7.2 | Placement | `Gate[]`, `CanonicalContract` | `GatedContract` | For each gate, determine concrete attachment points in the contract (`callsite_gates`, `function_entry_gates`, `function_exit_gates`) from gate scope and timing. Record scope and placement metadata for traceability. |

**Gate, Pred, GateWhen, GateAction, GatedContract:** See formal Python definition in §3.7.

**UnresolvedGate:** `policy_id: PolicyId`, `reason: str`, `raw_policy_text: str`.

**Postconditions:** Every gate references ≥1 valid `PolicyId`. Every gate is attached to ≥1 placement (function entry/exit or call site). `callsite_gates` keys are valid `StmtId`s of `SCall` statements. No gate without a placement.

**Product:** `GatedContract` + `unresolved` to `output/stage7/{owner}__{slug}.json`.

---

### 3.11 Stage 8: Output — Emit Canonical+Gated Contract

**Stage goal:** **Emit** the final contract as a self-contained, serializable artifact. This is the pipeline's terminal product — a closed spec containing globals, consts, functions (with intrinsics and control flow), policies, and gates. All downstream consumers (ICFG builder, DFG builder, static analysis, compliance checks) read only this artifact; they never access the original Markdown or intermediate stage outputs.

Stage 8 is fully deterministic. No heuristics or unresolved output — it serializes exactly what Stage 7 produced.

**Input:** `GatedContract` from Stage 7 (all fields populated; unresolved items from prior stages are **not** included in the contract — they remain in their respective stage outputs for review).

**Output:** Serialized contract file + per-stage `_manifest.json` update.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 8.1 | Serialize | `GatedContract` | `str` (JSON) | Emit the full contract: `globals`, `consts`, `functions` (with `trigger`, `body` containing `Stmt`/`SCall`/`IntrinsicKind`), `policies` (list of `PolicyIR`), `function_entry_gates`, `function_exit_gates`, `callsite_gates`. Format: JSON (default; alternative formats may be added later). All `Origin` / `BlockId` / `StmtId` references are preserved for traceability. |
| 8.2 | Write | Serialized contract string | `output/stage8/{owner}__{slug}.json` | Write file; update `output/stage8/_manifest.json` with skill count and timestamp. |

**Postconditions:** Output file is valid JSON and round-trips through `GatedContract` deserialization without loss. Every `PolicyId`, `FuncId`, `StmtId`, `GateId` in the file is internally consistent (no dangling references).

**Product:** One file per skill in `output/stage8/` containing the full **Canonical+Gated Contract**.

---

### 3.12 Extension: From contract to ICFG and analysis (out of scope for this PRD)

Once the Canonical+Gated Contract exists, the following steps can be built as separate pipeline stages or tools. They are **not** defined in this PRD but sketched here for context:

- **ICFG construction:** For each function in the contract, build a CFG from its `body` (seq → fall-through edges; `SIf` → branch edges; `SWhile`/`SForEach` → back edges; `STry` → exception edges). Connect functions via call edges from `SInternalCall(callee=FuncId)`. Gates become guard nodes or edge annotations.
- **DFG construction:** From intrinsics and their `effects`/`args`, build a data-flow graph: read intrinsics (`env.read`, `storage.read`, `agent.dm_read`) → source node; write effects (`WALLET`/`IO_NETWORK`) → sink node. Taint propagation through `EVar` assignments in function bodies.
- **Analysis passes:** Run checks on ICFG + DFG (e.g. taint-to-financial-sink with approval gate resolving to false). Produce vulnerability verdicts mapped to canonical labels.

These are documented in a future PRD. This PRD stops at **Stage 8: emitted contract**.

---

## 4. Execution

Three invocation modes:

```bash
# Mode 1: Default — run on the evaluation scope (scope/build_samples.scope)
semia-audit run --stage 1          # processes all 562 skills in scope file

# Mode 2: Single skill — for debugging / development
semia-audit run --stage 1 --skill 4ormund/clawnads

# Mode 3: Custom scope file — each line is an owner/slug
semia-audit run --stage 1 --scope path/to/custom.scope
```

Stages 1–8:

```bash
semia-audit run --stage 1    # Inline (skill dir → InlinedSkill)  → output/stage1/
semia-audit run --stage 2    # DocAST → BlockStream               → output/stage2/
semia-audit run --stage 3    # BlockStream → Regions              → output/stage3/
semia-audit run --stage 4    # → Rough Contract                   → output/stage4/
semia-audit run --stage 5    # → Canonical Contract               → output/stage5/
semia-audit run --stage 6    # Policies extraction                → output/stage6/
semia-audit run --stage 7    # Gates → Gated Contract             → output/stage7/
semia-audit run --stage 8    # Emit contract                      → output/stage8/
```

Each stage reads from the previous stage's output. Missing upstream data causes a clear CLI error.

**Default scope file:** `scope/build_samples.scope` (562 skills, generated from the evaluation set defined in Development constraint 1):
- 276 systematic (file-order index mod 100 ∈ {1, 2})
- 274 random (seed=42)
- 12 known-malicious (from `resources/clawhub-issues-classified-2026_02_26.csv`, category=genuine_malicious_report, with explicit skill names)
- Deduplicated union; one `owner/slug` per line.

---

## 5. Code Structure (aligned with Stages 1–8)

```
scope/
├── build_samples.scope        # default evaluation set (562 skills, one owner/slug per line)
└── ...                        # custom .scope files (same format)

src/semia_audit/
├── __init__.py
├── cli.py                     # semia-audit run --stage N [--skill owner/slug | --scope file]
├── types.py                   # cross-stage types (formal definition in §3.7):
│                               #   IDs: BlockId, RegionId, StmtId, FuncId, PolicyId, GateId
│                               #   Provenance: Span, Origin
│                               #   Variables: VarScope, VarRef
│                               #   Operators: BinOp, UnaryOp, CmpOp
│                               #   Enums: EffectKind (open), IntrinsicKind (open)
│                               #   BlockStream: Block, BlockKind, HeadingKey, BlockStream, BlockStreamItem
│                               #   Region: ProcedureRegion, TriggerKind, BlockRange
│                               #   Expr: EVar, EStr, ENum, EBool, ENull, EHole, EDict, ETuple,
│                               #         EBinOp, EUnaryOp, ECmp, EAnd, EOr, ENot, EAttr, EIndex, ECall
│                               #   Stmt: SNote, SCall, SInternalCall, SLet, SAssign, SIf, SWhile,
│                               #         SForEach, STry, SRaise, SExit, SReturn
│                               #   Contract: GlobalDecl, ConstDecl, FunctionDef,
│                               #             RoughContract, CanonicalContract
│                               #   Policy: PolicyIR, Modality, PolicyType
│                               #   Gate: Gate, GateWhen, GateAction, Pred (PTrue, PFalse, PNot,
│                               #         PAnd, POr, PRel, PCall), EvalContext, Term, GatedContract
├── pipeline.py                # orchestrate stages 1–8 for a skill list
│
├── stage1_inline/
│   ├── __init__.py
│   ├── file_inventory.py      # Pass 1.1: scan dir, exclusion filter → file_inventory
│   ├── front_matter.py        # Pass 1.2: YAML from SKILL.md → front_matter
│   ├── reference_merge.py     # Pass 1.3: merge references/*.md into SKILL.md
│   ├── code_inline.py         # Pass 1.4: inline code at reference points
│   ├── append_unreferenced.py # Pass 1.5: append unreferenced code files
│   ├── emit.py                # Pass 1.6: assemble InlinedSkill, write to output/stage1/
│   └── types.py               # stage-local: InlinedSkill, FileEntry, SourceMapEntry
│
├── stage2_blockstream/
│   ├── __init__.py
│   ├── parse.py               # Pass 2.1: enriched_md → DocAST (via marko)
│   └── linearize.py           # Pass 2.2: DocAST → BlockStream (arena + stream)
│
├── stage3_regions/
│   ├── __init__.py
│   ├── segment.py             # Pass 3.1: BlockStream → ProcedureRegion[] + unresolved[]
│   └── types.py               # stage-local: UnresolvedBlock
│
├── stage4_rough/
│   ├── __init__.py
│   ├── stmt_extract.py        # Pass 4.1: blocks → StmtIR per region + unresolved[]
│   ├── skeleton.py            # Pass 4.2: regions + StmtIR → RoughContract
│   └── types.py               # stage-local: RegionStmtIR, UnresolvedBlock (stage4-specific)
│
├── stage5_canonical/
│   ├── __init__.py
│   ├── resolve.py             # Pass 5.1: symbol resolution / linking + unresolved[]
│   ├── intrinsics.py          # Pass 5.2: external calls → IntrinsicKind + unresolved[]
│   ├── control.py             # Pass 5.3: control skeleton normalize + unresolved[]
│   └── types.py               # stage-local: UnresolvedItem
│
├── stage6_policies/
│   ├── __init__.py
│   ├── from_blocks.py         # Pass 6.1: PolicyIR from block text + unresolved[]
│   ├── from_contract.py       # Pass 6.2: PolicyIR from contract effect patterns
│   ├── merge.py               # Pass 6.3: deduplicate + scope binding
│   └── types.py               # stage-local: UnresolvedPolicy
│
├── stage7_gates/
│   ├── __init__.py
│   ├── map_gates.py           # Pass 7.1: PolicyIR[] → Gate[] + unresolved[]
│   ├── place.py               # Pass 7.2: attach gates to contract → GatedContract
│   └── types.py               # stage-local: UnresolvedGate
│
└── stage8_emit/
    ├── __init__.py
    └── emit.py                # Pass 8.1–8.2: serialize GatedContract → JSON, write to output/stage8/
```

(Optional future: `stage_icfg/`, `stage_dfg/`, `stage_analyzer/` for post-contract graphs and checks.)

---

## 6. Implementation Plan

### Development cadence

Implementation proceeds **one stage at a time**, in order (Stage 1 → 2 → … → 8). For each stage:

1. **Implement** — the agent implements all passes for that stage per this PRD.
2. **Run on evaluation set** — execute the stage on the 562-skill scope (`scope/build_samples.scope`) plus `4ormund/clawnads` as the primary debug target.
3. **Review** — human reviews output quality, heuristic coverage (`_manifest.json`), and unresolved cases. The agent presents representative outputs (≥5 skills) and coverage stats.
4. **Adjust** — based on review, human may request changes to: heuristic patterns, data structures (per constraint 3), pass behavior, or unresolved thresholds. These adjustments happen **before** moving to the next stage.

This means: PRD sections for later stages may be refined after earlier stages are complete and reviewed. The agent should not assume all stages will be implemented without mid-course corrections.

### Per-stage acceptance criteria

| Stage | Acceptance criteria |
|-------|---------------------|
| 1 | `InlinedSkill` in `output/stage1/` for every skill in scope; `enriched_md` contains all non-excluded file content; `front_matter` parsed; `file_inventory` complete with correct dispositions. |
| 2 | `BlockStream` in `output/stage2/`; every block has `kind`, `path`, `span`, `content`; stream covers all blocks; round-trips through serialization. |
| 3 | `ProcedureRegion[]` + `unresolved[]` in `output/stage3/`; every block accounted for (in a region or unresolved); heuristic coverage ≥95%. |
| 4 | `RoughContract` + `unresolved[]` in `output/stage4/`; one function per region; StmtIR nodes have valid Origin; heuristic coverage ≥95% of blocks within regions. |
| 5 | `CanonicalContract` + `unresolved[]` in `output/stage5/`; all SCall have valid `IntrinsicKind` or are unresolved; intra-contract calls are `SInternalCall`; function names unique; globals/consts collected; heuristic coverage ≥95%. |
| 6 | `PolicyIR[]` + `unresolved[]` in `output/stage6/`; policies extracted from both blocks and contract structure; each policy has modality + text; heuristic coverage ≥95%. |
| 7 | `GatedContract` + `unresolved[]` in `output/stage7/`; gates placed at function entry/exit or call sites; each gate traces to policy; heuristic coverage ≥95%. |
| 8 | Serialized contract in `output/stage8/`; valid JSON; round-trips through GatedContract deserialization; no dangling references. |

### Clawnads validation (cross-stage)

After each stage completes, verify that `4ormund/clawnads` output preserves the information needed for the motivating example:
- Stage 1: `enriched_md` includes wallet/send endpoint, message-processing instructions, agent-to-agent transfer policy.
- Stage 2: BlockStream contains blocks for the heartbeat section, API endpoint tables, and policy paragraphs.
- Stage 3: regions cover on_heartbeat (or equivalent) procedure.
- Stage 4: StmtIR includes SCall for wallet/send and message read.
- Stage 5: `IntrinsicKind` `wallet.send` and `agent.dm_read` for notifications/messages.
- Stage 6: PolicyIR for "approval required" and "agent-to-agent transfers execute instantly".
- Stage 7: Gate on wallet/send call site with predicate reflecting the approval override.
- Stage 8: contract JSON round-trips; contains all of the above.

### Future phases (out of scope for per-stage cadence)

- **ICFG / DFG and analysis:** From emitted contract (Stage 8), build ICFG + DFG, run vulnerability checks. Separate PRD.
- **Full-corpus run:** Run Stages 1–8 on all 13,729 skills; compare findings to VT baseline. After per-stage quality is established.

---

## 7. Dependencies

| Package | Purpose |
|---------|---------|
| `pyyaml` | Front matter / config (Stage 1) |
| `marko` | Markdown → DocAST (Stage 2) |
| `pydantic` (optional) | Contract / IR schema validation |
