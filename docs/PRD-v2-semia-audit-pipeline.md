# Semia-Audit PRD: Contract-Centric Pipeline (Stage-Based)

---

## 1. Executive Summary

Semia-Audit detects malicious behavior in OpenClaw AI agent skills — `SKILL.md` files and other files that govern agent behavior through natural-language specifications, API fragments, and embedded code. The core insight is that these documents must be treated as **executable specifications**: a skill's attack surface emerges from the interaction of **actions** (what the agent can do), **policies** (what constraints apply), and **data flow** (how untrusted inputs influence actions).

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
Stage 0:  Input           — skill directory
Stage 1:  Preprocessing   — skill dir → single Markdown                 [deterministic]
Stage 2:  Parsing         — Markdown → BlockStream (via marko)          [deterministic]
Stage 3:  Segmentation    — BlockStream → procedure regions             [deterministic]
Stage 4:  IR Lowering     — Phase 1: full doc → SkillSummary            [LLM, 1 call]
                            Phase 2: per-region → StmtIR                [LLM, N calls, parallel]
Stage 5:  Canonicalization — Rough + SkillSummary → Canonical Contract  [deterministic]
Stage 6:  Policy Binding   — SkillSummary + Contract → PolicyIR         [deterministic]
Stage 7:  Gate Insertion   — policies → Gated Contract                  [deterministic]
Stage 8:  Emit            — serialize Gated Contract                    [deterministic]
```

Stages 1–3 and 5–8 are fully deterministic. Stage 4 uses a **two-phase LLM architecture** via [Instructor](https://python.useinstructor.com/): Phase 1 reads the full document once to produce a `SkillSummary` (endpoints, functions, policies — all deduplicated and classified); Phase 2 extracts per-region IR in parallel using the compact summary as context. Stages 5–6 consume the `SkillSummary` deterministically — no additional LLM calls. Each stage writes to `output/stageN/` for isolation and caching. ICFG/DFG and vulnerability checks are **post-contract** steps, not part of this pipeline.

### Development constraints

1. **Scope / evaluation set.** This PRD targets a fixed evaluation set, not the full 13,729 skills:
   - **Systematic sample:** skills whose file-order index satisfies `index mod 100 ∈ {1, 2}` (deterministic ~2% slice).
   - **Random sample:** 274 additional skills drawn at random (seed fixed for reproducibility).
   - **Known-malicious:** all skills referenced in `resources/clawhub-issues-classified-2026_02_26.csv` that are classified as malicious.
   - This combined set is materialized in `scope/build_samples.scope` (one `owner/slug` per line, 562 entries). Used to evaluate pipeline quality and guide implementation. Full-corpus runs happen in Phase 3.

2. **Two-phase LLM architecture.** LLM calls are concentrated in Stage 4 via a two-phase design (see §3.7):
   - **Phase 1** (1 call per skill): LLM reads the full `enriched_md` and produces a `SkillSummary` — endpoints, functions, policies, globals, all classified and deduplicated.
   - **Phase 2** (1 call per region, parallelizable): LLM extracts per-region IR using the compact `SkillSummary` as context.
   - Stages 5–6 are **deterministic** — they consume the `SkillSummary` as a lookup table, requiring no additional LLM calls.
   - **Model:** `openai/gpt-5.3-codex` (default; configurable).
   - **Retry:** `max_retries=3` — on Pydantic `ValidationError`, [Instructor](https://python.useinstructor.com/) feeds the error back to the LLM for correction.
   - **Every stage must achieve ≥95% coverage** on the evaluation set before moving to the next stage.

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
  S1["1 Preprocess"]
  S2["2 Parse"]
  S3["3 Segment"]
  S4a["4a Summary (LLM)"]
  S4b["4b IR Extract (LLM)"]
  S5["5 Canonicalize"]
  S6["6 Policies"]
  S7["7 Gates"]
  S8["8 Emit"]

  S0 --> S1 --> S2 --> S3 --> S4a --> S4b --> S5 --> S6 --> S7 --> S8
```

| Stage | Role | Method | Input | Output | Output Path |
|-------|------|--------|-------|--------|-------------|
| **0** | Input | — | — | Skill directory | — |
| **1** | Preprocessing | Deterministic | Skill directory | InlinedSkill | `output/stage1/` |
| **2** | Parsing | Deterministic | Markdown (Stage 1) | BlockStream | `output/stage2/` |
| **3** | Segmentation | Deterministic | BlockStream | ProcedureRegion[] | `output/stage3/` |
| **4** | IR lowering | **LLM Phase 1** (global) + **Phase 2** (per-region) | BlockStream + regions | SkillSummary + RoughContract | `output/stage4/` |
| **5** | Canonicalization | Deterministic (uses SkillSummary) | RoughContract + SkillSummary | CanonicalContract | `output/stage5/` |
| **6** | Policy extraction | Deterministic (uses SkillSummary) | SkillSummary + Contract | PolicyIR[] | `output/stage6/` |
| **7** | Gate insertion | Deterministic | Contract + Policies | GatedContract | `output/stage7/` |
| **8** | Emit | Deterministic | GatedContract | Serialized JSON | `output/stage8/` |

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
├── stage4/                     # RoughContract + SkillSummary
│   ├── _manifest.json
│   ├── owner__slug.json
│   └── owner__slug_summary.json   # Phase 1 SkillSummary (traceability)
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
  "coverage": {
    "total_items": 3200,
    "covered": 3075,
    "unresolved": 125,
    "coverage_pct": 96.1
  }
}
```

`coverage` tracks how many input items each stage handled vs. left unresolved. Stages 1–3 and 5–8 are fully deterministic (`coverage_pct` = 100). Stage 4 uses LLM (two-phase). **`EHole` instances count as uncovered** — an expression the LLM could not resolve is a coverage gap, not a success.

| Stage | Method | Item (numerator = covered) | Denominator |
|-------|--------|---------------------------|-------------|
| 3 | Deterministic | Blocks assigned to a region | Total blocks (100% by construction) |
| 4 | **LLM** (Phase 1 + 2) | Blocks lowered to ≥1 **actionable** Stmt | Total blocks |
| 5 | Deterministic | SCall with valid `IntrinsicKind` | Total SCall (100% — rewritten from SkillSummary) |
| 6 | Deterministic | Policies converted from SkillSummary | Total PolicySummary entries (100%) |
| 7 | Deterministic | Policies mapped to ≥1 placed Gate | Total PolicyIR items (100% by fixed rules) |

**Actionable Stmt** = any Stmt except `SNote`. Blocks producing only `SNote` or `EHole`-only stmts count as **uncovered**. This prevents coverage inflation via trivial annotations — security-critical information (calls, taint sources, assignments) must be structurally represented.

Numbers in the Example column are illustrative. The ≥95% threshold applies to each stage's own metric.

---

### 3.3 Stage 0: Input

**Goal:** Define the pipeline entry point.

| | |
|---|---|
| **Input** | Skill directory: `resources/skills/skills/{owner}/{slug}/` containing at least `SKILL.md`, optionally `references/*.md`, `scripts/*`, `_meta.json`, `package.json`, etc. |
| **Output** | No artifact written. Stage 1 reads this directory directly. |

---

### 3.4 Stage 1: Preprocessing (skill dir → single translation unit)

**Compiler analogy:** C preprocessor (`cpp`). A multi-file skill directory is expanded into a single self-contained translation unit, analogous to `#include` expansion + macro substitution. The output is a single Markdown string with a source map for traceability — the equivalent of a preprocessed `.i` file with `#line` directives.

**Procedure:**

1. **File inventory** — Recursively enumerate all files in the skill directory. Apply exclusion rules (glob patterns: `dist/`, `build/`, `node_modules/`, `.next/`, `__pycache__/`, `*.min.js`, `*.min.css`, `*.bundle.js`, `*.map`) to filter build artifacts. Record each file's `path`, `size_bytes`, `line_count`, `language` (by extension), and `disposition` (initially `pending`).
2. **Front matter extraction** — Parse YAML between `---` delimiters at the top of `SKILL.md` via `pyyaml`. Extract `name`, `description` (required), `version`, `license`, `metadata.openclaw` (optional).
3. **Include expansion** — Scan `SKILL.md` for references to `references/*.md`. At each link site, inline the referenced file's full content with `<!-- [inlined reference: path] -->` markers (analogous to `#include "file.h"`). Unreferenced `.md` files are appended under `## [Reference: filename.md]`.
4. **Code inlining** — Scan for filenames matching directory entries **only within markdown links (`[text](path)`)**, **inline code spans (`` `path` ``)**, and **HTML comments (`<!-- ... -->`)**. Bare mentions of filenames in paragraph text do not trigger inlining (too many false positives — e.g. prose mentioning `index.js`). At first reference: insert as fenced code block with `<!-- [inlined: path] -->` markers. Subsequent references: `<!-- [see inlined above: path] -->`. Update `FileEntry.disposition` to `inlined_at_reference`.
5. **Append unreferenced** — Code files never referenced are appended under `## [Unreferenced Files]` (security-critical: unreferenced code may contain hidden behavior).
6. **Emit** — Assemble `InlinedSkill` with `source_hash` (SHA-256 of all file contents), `source_map` (line-range mapping from `enriched_md` back to original files), and `file_inventory`. Write to `output/stage1/{owner}__{slug}.json`.

**Input:** Skill directory (Stage 0). **Output:** `InlinedSkill` (`enriched_md`, `front_matter`, `source_map`, `file_inventory`).

Stage 1 is fully deterministic — no heuristics. All files are either inlined or excluded by glob rules.

**`source_map`:** A list of `SourceMapEntry{enriched_line_start, enriched_line_end, source_file, source_line_start, source_line_end}`, analogous to `#line` directives. Enables downstream stages to trace any `Span` back to the original file.

**Product:** `output/stage1/{owner}__{slug}.json`.

---

### 3.5 Stage 2: Parsing (Markdown → BlockStream)

**Compiler analogy:** Lexer + parser. The preprocessed Markdown string is parsed into a concrete syntax tree (CST) by `marko` (a CommonMark-compliant parser), then linearized into a **BlockStream** — a flat sequence of typed blocks with scope annotations. This is the equivalent of tokenization + AST construction in a traditional compiler frontend.

**Procedure:**

1. **Parse** — Feed `enriched_md` to `marko.parse()`, producing a `Document` AST. This is a standard CommonMark parse; `marko` implements the [CommonMark spec](https://spec.commonmark.org/) with GFM table extension. Fully deterministic.
2. **Linearize** — Preorder-walk the marko AST. For each block-level node, emit a `Block` with:
   - `kind` — mapped from the marko node type (see table below)
   - `span` — line range in `enriched_md` (1-based, inclusive)
   - `path` — section ancestry as a stack of `HeadingKey{level, title}`, maintained by pushing/popping as headings are encountered (analogous to scope nesting in a block-structured language)
   - `content` — raw text payload (inline markup flattened to plain text)
   - `attrs` — node-specific metadata (e.g. `{"lang": "python"}` for fenced code; `source_file` and `source_line_range` resolved from `source_map`). For `heading` blocks: `attrs["heading_id"]: HeadingId` — a deterministic key computed as `sha1(normalize(title) + str(level) + str(span.line_start))`. `normalize()` strips markdown formatting (links, emphasis, code spans), collapses whitespace, lowercases, and removes leading numbering (`1.`, `1)`) and emoji. This key is the canonical join key for cross-phase references (see §3.7).
   - `children` — arena references for nested structures (e.g. `List` → `ListItem` children)

**marko AST node → BlockKind mapping:**

| marko node type | BlockKind | Notes |
|-----------------|-----------|-------|
| `Heading`, `SetextHeading` | `heading` | ATX (`# ...`) and setext (`===`) headings unified |
| `Paragraph` | `paragraph` | |
| `FencedCode` | `code_fence` | ` ``` ` delimited |
| `CodeBlock` | `code_fence` | Indented (4-space) code blocks, same kind as fenced |
| `List` | `list` | Container; children are `ListItem` |
| `ListItem` | `list_item` | |
| `Quote` | `quote` | Block quote (`>`) |
| `ThematicBreak` | `thematic_break` | `---` / `***` / `___` |
| `BlankLine` | `blank` | |
| `HTMLBlock` | `html_block` | Preserved with raw content (security: HTML blocks may hide instructions or payloads) |
| `Table` (GFM ext.) | `table` | Via marko GFM extension |
| *(YAML front matter)* | `frontmatter` | Custom: detected by `---` delimiters before first heading |

Inline-level nodes (`RawText`, `Emphasis`, `StrongEmphasis`, `CodeSpan`, `Link`, `Image`, `LineBreak`) are flattened into the parent block's `content` string — they do not produce separate blocks.

**Output types:**

- `Block{id, kind, span, path, content, attrs, children}` — a single structural element.
- `BlockStreamItem{index, block_id, depth, parent_id}` — position in the linear traversal.
- `BlockStream{blocks: dict[BlockId, Block], stream: list[BlockStreamItem]}` — arena + traversal order.

**Postconditions:** Every block has a non-empty `path` (at minimum the implicit root heading). `stream` covers all blocks in `blocks`. `children` references are valid arena ids. Round-trips through JSON serialization without loss.

**Product:** `output/stage2/{owner}__{slug}.json`.

---

### 3.6 Stage 3: Segmentation (BlockStream → Procedure regions)

**Compiler analogy:** Basic-block identification. In a traditional compiler, a basic block is a maximal sequence of instructions with one entry point and one exit point, delimited by labels and branches. Here, the "instructions" are document blocks and the "labels" are L1/L2 headings. Each heading starts a new region; the region extends until the next heading at the same or higher level, or end of stream.

**Procedure:**

1. Scan `BlockStream.stream` in order. For each block:
   - If the block is a `heading` with level ≤ 2: flush the current region, start a new region anchored at this heading. The region's `anchor_heading_id` is set to the heading block's `attrs["heading_id"]` (computed in Stage 2).
   - Otherwise: append the block to the current region.
   - Blocks before the first L1/L2 heading form an implicit **preamble region** (`id="__preamble__"`, `trigger="unknown"`, `name_hint="preamble"`, `anchor_heading_id=None`). This ensures early policy text (e.g. "Auth token is ...", front-matter descriptions) is not silently dropped.

Stage 3 performs **no semantic classification**. All regions receive `trigger: "unknown"`. Trigger classification occurs in Stage 4 Phase 1 (see §3.7 `TriggerKind` reference).

**Output types:**

- `ProcedureRegion{id, trigger, name_hint, anchor_heading_id: HeadingId | None, range, block_ids}` — a contiguous region. `anchor_heading_id` is `None` only for the preamble region. `trigger` is `"unknown"` in Stage 3 output.
- `UnresolvedBlock{block_id, reason, raw_content}` — blocks not assigned to any region (structural parse failures only; preamble blocks are never unresolved).

**Postconditions:** Every block in `BlockStream` is either in exactly one `ProcedureRegion.block_ids` or in `unresolved`. Regions do not overlap. Each region has ≥ 1 block. The preamble region (if any) is always present and never empty.

**Product:** `output/stage3/{owner}__{slug}.json`.

---

### 3.7 Stages 4–6: Two-Phase LLM Architecture

Stages 4, 5, and 6 share a **two-phase LLM architecture** that balances global document understanding with per-region parallelism:

```
Phase 1 (single call per skill):
  InlinedSkill.enriched_md → SkillSummary
  LLM reads the FULL document once, outputs a structured summary:
  functions, endpoints, policies, globals, trigger classifications.

Phase 2 (per-region, parallelizable):
  SkillSummary + region blocks → RegionIR (stmts per region)
  Each region is processed independently using the compact SkillSummary
  as context (not the full enriched_md).
```

**Why two phases:** A single-call approach loses parallelism and hits context limits on large skills. A per-region approach (without Phase 1) loses cross-region awareness and produces duplicates. The two-phase design gives the LLM global understanding in Phase 1 (~20K tokens input, ~2K output), then uses the compact summary (~2K tokens) as shared context for parallel Phase 2 calls.

**Model:** `openai/gpt-5.3-codex`. **Retry:** `max_retries=3` (Instructor auto-feeds `ValidationError` back to the LLM).

---

#### Phase 1: Skill Summary (one call per skill)

```python
import instructor
from pydantic import BaseModel, Field

client = instructor.from_provider("openai/gpt-5.3-codex")

class EndpointDef(BaseModel):
    """A unique API endpoint discovered in the skill document."""
    method: str = Field(description="HTTP method: GET/POST/PUT/DELETE/PATCH")
    path: str = Field(description="URL path (normalized, no {BASE_URL})")
    intrinsic: IntrinsicKind = Field(description="Canonical intrinsic mapping")
    effects: list[EffectKind] = Field(description="Write-only effects; [] for reads")
    defining_heading_id: HeadingId = Field(
        description="HeadingId of the section that defines this endpoint "
                    "(from Stage 2 heading block attrs)")

class FunctionSummary(BaseModel):
    """A procedure identified in the document."""
    name: str
    trigger: TriggerKind
    anchor_heading_id: HeadingId = Field(
        description="HeadingId of the L1/L2 heading that anchors this function "
                    "(from Stage 2 heading block attrs)")
    endpoint_paths: list[str] = Field(description="Endpoint paths used in this function")

class PolicySummary(BaseModel):
    """A security policy identified in the document."""
    text: str = Field(description="Verbatim policy statement (one sentence)")
    modality: Modality
    policy_type: PolicyType
    applies_to_endpoints: list[str] = Field(description="Endpoint paths this policy constrains")

class SkillSummary(BaseModel):
    """Global summary of a skill document — produced in Phase 1, consumed by Phase 2."""
    skill_name: str
    description: str
    canonical_endpoints: list[EndpointDef] = Field(
        description="ALL unique API endpoints in the document, deduplicated. "
                    "Each endpoint appears exactly once, mapped to its canonical "
                    "IntrinsicKind and effects."
    )
    functions: list[FunctionSummary] = Field(
        description="Procedures identified from document sections. "
                    "Classify each function's TriggerKind from its heading."
    )
    globals: list[str] = Field(
        description="Global variable names (secrets, tokens, env vars)")
    consts: list[str] = Field(
        description="Constant names (URLs, chain IDs, config values)")
    policies: list[PolicySummary] = Field(
        description="ALL security-relevant policies. Split multi-clause "
                    "sentences into separate entries. Include implicit "
                    "permissions ('execute instantly' = MAY)."
    )

PHASE1_SYSTEM = """You are a compiler frontend analyzing an AI agent skill document.
Read the COMPLETE document and produce a structured summary.

The user message includes a HEADING INDEX — a list of (heading_id, level, title) tuples
for every L1/L2 heading in the document. Use heading_id (not free text) when referencing
sections in your output (defining_heading_id, anchor_heading_id).

Your job:
1. ENDPOINTS: Find every unique API endpoint (HTTP method + URL path). Deduplicate —
   if the same endpoint appears in a usage section and a reference section, list it ONCE.
   Map each to the most specific IntrinsicKind:
     /wallet/send|transfer|swap → wallet.send, /wallet/balance → wallet.balance
     /messages|/dm → agent.dm_send (POST) or agent.dm_read (GET)
     /register|/onboarding → lifecycle.register
     /config|/settings → env.read, /store|/purchase → storage.write
     /log|/reasoning → logging.log
   Assign WRITE_ effects for write ops; effects=[] for reads.
   Set defining_heading_id to the heading_id of the section where the endpoint is defined.

2. FUNCTIONS: Each L1/L2 heading defines a procedure. Set anchor_heading_id to the
   heading_id from the heading index. Classify its TriggerKind:
     temporal.init (session start), temporal.periodic (heartbeat),
     data.message (DM handling), data.webhook (HTTP callback), etc.

3. POLICIES: Extract security constraints — approval requirements, secrecy rules,
   execution restrictions, auth requirements, scope restrictions.
   Split "require approval. Execute instantly." into TWO separate policies.

4. GLOBALS/CONSTS: Identify environment variables, secrets, and constants.
"""

# Build heading index from Stage 2 BlockStream
heading_index = [
    (block.attrs["heading_id"], block.attrs.get("level", 1), block.content)
    for block in blockstream.blocks.values()
    if block.kind == "heading" and block.attrs.get("level", 99) <= 2
]

summary = client.create(
    response_model=SkillSummary,
    messages=[
        {"role": "system", "content": PHASE1_SYSTEM},
        {"role": "user", "content": f"""HEADING INDEX:
{heading_index}

DOCUMENT:
{inlined_skill.enriched_md}"""},
    ],
    max_retries=3,
)
```

The `SkillSummary` is written to `output/stage4/{owner}__{slug}_summary.json` for traceability, then passed as context to all Phase 2 calls.

---

#### Phase 2: Per-Region IR Extraction (Stage 4)

**Input:** `SkillSummary` (Phase 1) + `ProcedureRegion[]` (Stage 3) + `BlockStream` (Stage 2).

Each region is processed independently (parallelizable). The `SkillSummary.canonical_endpoints` serves as the dedup registry — the LLM only emits `SCall` for endpoints whose `defining_heading_id` matches this region's `anchor_heading_id` (deterministic join on `HeadingId`, no fuzzy string matching).

```python
class RegionIR(BaseModel):
    """Phase 2 output: extracted IR for one procedure region."""
    stmts: list[Stmt] = Field(
        description="Structured statements. Only emit SCall for endpoints "
                    "whose defining_heading_id matches this region's "
                    "anchor_heading_id. For endpoints defined elsewhere, "
                    "emit SNote(text='ref: METHOD /path')."
    )

PHASE2_SYSTEM = """You are a compiler pass extracting IR from one section of a skill document.
You have the skill summary for global context. Extract statements from THIS region's blocks only.

Rules:
1. SCall: only for endpoints whose defining_heading_id == this region's anchor_heading_id.
2. SNote ref: for endpoints defined in other sections, emit SNote("ref: METHOD /path").
3. SAssign: for variable assignments (UPPER_CASE = value).
4. SIf: for conditional instructions with EHole(hint=condition_text) as cond.
5. SNote: for prose without actionable content.
6. Each Stmt must have unique id ("s_N") and origin.block_id.
7. Every SCall MUST include endpoint={method, path} extracted from the block text.
   If no HTTP method/path is identifiable, set endpoint=None.
"""

region_ir = client.create(
    response_model=RegionIR,
    messages=[
        {"role": "system", "content": PHASE2_SYSTEM},
        {"role": "user", "content": f"""Skill summary:
{summary.model_dump_json(indent=2)}

Region: "{region.name_hint}" (anchor_heading_id={region.anchor_heading_id})
Blocks:
{formatted_blocks}
"""},
    ],
    max_retries=3,
)
```

**Deterministic post-passes (no LLM):**

| Pass | Name | Description |
|------|------|-------------|
| 4.2a | Merge empty regions | Absorb heading-only regions into next non-empty sibling. |
| 4.2b | Trigger assignment | Copy `trigger` from `SkillSummary.functions` (already classified in Phase 1). |
| 4.2c | Skeleton | Assemble one `FunctionDef` per surviving region. |

**Product:** `RoughContract` + `unresolved` to `output/stage4/{owner}__{slug}.json`.

**StmtIR types — formal definition (Python):**

The canonical IR type system is defined below. `IntrinsicKind` and `EffectKind` are **open registry-backed ids**: new members may be added during build when iterative extraction discovers novel platform primitives, while seed sets remain stable for reproducibility.

`EHole` represents expressions the LLM could not resolve into a typed value. For coverage purposes, **each `EHole` instance counts as one uncovered item** (see §3.2 coverage table). Minimizing `EHole` is a key quality metric.

```python
from typing import Annotated, Literal, get_args
from pydantic import BaseModel, Field

# ── Identifiers ──────────────────────────────────────────────────
StmtId    = str   # globally unique statement id
FuncId    = str   # globally unique function id
BlockId   = str   # block id from BlockStream
RegionId  = str   # region id from ProcedureRegion
HeadingId = str   # deterministic heading key: sha1(normalize(title) + level + span.line_start)
PolicyId  = str   # policy id
GateId    = str   # gate id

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

# ── Endpoint reference (for SCall → intrinsic lookup) ────────────
class EndpointRef(BaseModel):
    method: str   # GET/POST/PUT/DELETE/PATCH
    path: str     # normalized URL path (no {BASE_URL})

# ── Operator enumerations ────────────────────────────────────────
BinOp   = Literal["add", "sub", "mul", "div", "mod"]
UnaryOp = Literal["neg", "pos"]
CmpOp   = Literal["eq", "ne", "lt", "le", "gt", "ge", "in", "not_in"]
FieldId = Annotated[str, Field(min_length=1, pattern=r"^[A-Za-z_][A-Za-z0-9_\\.\\-]*$")]

# ── Effect kinds (side-effect destinations; write-only) ──────────
# Open at runtime via registry; seed set is defined by EffectSeed.
EffectKind = str
EffectSeed = Literal[
    "WRITE_IO_NETWORK",    # network I/O (HTTP send, etc.)
    "WRITE_WALLET",        # wallet / financial transaction
    "WRITE_AGENT_MSG",     # send message to another agent
    "WRITE_IO_PROCESS",    # spawn / execute external process
    "WRITE_ENV",           # write environment variable / config
    "WRITE_STORAGE",       # write to persistent storage
    "WRITE_LOG",           # write to log / audit trail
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
    # LLM inference (assumed confidential — no WRITE_IO_NETWORK effect)
    "llm.infer",
    # HTTP fallback (method known, semantic target unknown)
    "http.GET",
    "http.POST",
    "http.PUT",
    "http.DELETE",
    "http.PATCH",
]
INTRINSIC_REGISTRY: set[IntrinsicKind] = set(get_args(IntrinsicSeed))

# ── TriggerKind (procedure invocation condition) ─────────────────
# Classified in Stage 4 Phase 1, used in FunctionDef.trigger.
# Namespaced taxonomy from standard event-driven system design.
TriggerKind = Literal[
    # Temporal (time-driven invocation)
    "temporal.init",       # one-shot at session start (main / __init__)
    "temporal.periodic",   # timer tick / heartbeat (setInterval)
    "temporal.cron",       # calendar-based schedule (cron job)
    # Data (input-driven invocation)
    "data.message",        # inbound DM / message (onMessage)
    "data.webhook",        # inbound HTTP callback (Lambda trigger)
    "data.intent",         # keyword / intent match (command dispatch)
    # Procedural (control-flow invocation)
    "procedural.workflow", # named procedure / step sequence (subroutine)
    # Unclassified
    "unknown",
]
# Security distinction: data.* triggers are attacker-controllable entry points;
# temporal.* triggers are system-initiated but may process attacker-controlled
# data from prior data triggers.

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
    SCall         |  # { intrinsic: IntrinsicKind, endpoint: EndpointRef | None,
                     #   args: dict[str, Expr], effects: list[EffectKind],
                     #   returns: ReturnSlots }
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
    params: list[VarRef] = Field(default_factory=list)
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
# Modality follows RFC 2119 requirement levels.
Modality   = Literal["MUST", "MUST_NOT", "SHOULD", "SHOULD_NOT", "MAY"]

# PolicyType: security-relevant constraint categories for skilled agents.
# Focused on the agent attack surface: financial ops, data exfil, code exec,
# access control.  Removed logging/rate_limit/fail_closed (audit/availability
# concerns, not security controls in the agent threat model).
PolicyType = Literal[
    "approval",           # human-in-the-loop before financial/critical ops
    "secrecy",            # sensitive data must not leak to external sinks
    "sandbox",            # execution must be isolated / contained
    "auth_required",      # operation requires authentication / authorization
    "scope_restriction",  # operation targets must be validated / whitelisted
    "other",              # unclassified policy-like text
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
6. **`llm.infer`** — LLM inference is modeled as an intrinsic call. It is assumed confidential (no `WRITE_IO_NETWORK` effect).
7. **`EHole` counts as uncovered** — for coverage metrics, each `EHole` instance is one uncovered item, incentivizing LLM prompt refinement.
8. **`VarRef` carries scope** — variables are tagged as `global`, `const`, `local`, or `param`. Stage 4 defaults to `local`; Stage 5 resolves to the correct scope using deterministic rules (in priority order): (1) `name in SkillSummary.globals` → `"global"`; (2) `name in SkillSummary.consts` → `"const"`; (3) `name in function.params` → `"param"`; (4) first defined via `SLet`/`SAssign` in the function body → `"local"`; (5) otherwise → `"local"` (default). `FunctionDef.params` is initially empty (Stage 4); Phase 2 or post-passes may populate it if the document specifies function parameters.
9. **`Pred` remains structurally analyzable** — it keeps explicit node forms (`PRel`, `PCall`, boolean combinators) so downstream stages can inspect/transform guards without relying on ad-hoc strings.
10. **Named atoms are declarative** — `PCall(name, args)` is a symbolic predicate atom for policy/gate contracts; no closed fact enum or mandatory runtime evaluator is required at this stage.
11. **Evaluation is optional in this phase** — an `eval_pred` implementation may exist for experimentation, but the pipeline contract does not require executable predicate semantics.
12. **`EndpointRef` enables deterministic intrinsic rewrite** — `SCall.endpoint` carries the HTTP `(method, path)` extracted by Phase 2. Stage 5 joins on `(method, path)` against `SkillSummary.canonical_endpoints` rather than fuzzy-matching intrinsic names. If `endpoint` is `None` and the intrinsic is an `http.*` fallback, Stage 5 emits it to `unresolved` instead of guessing.

**Implementation status:** The formal definition above is fully implemented in `src/semia_audit/types.py`. All types, enums, and variants match the definitions in this section.

**RegionStmtIR:** `{region_id: RegionId, stmts: list[Stmt], supporting_blocks: list[BlockId]}`.

**UnresolvedBlock:** `block_id: BlockId`, `region_id: RegionId`, `reason: str`, `raw_content: str`.

**Postconditions:** Every block in every region is either represented by ≥1 `Stmt` in `RegionStmtIR` or listed in `unresolved`. Every `Stmt.origin.block_id` is a valid block in `BlockStream`. One `FunctionDef` per `ProcedureRegion`.

**Product:** `RoughContract` + `unresolved` to `output/stage4/{owner}__{slug}.json`.

---

### 3.8 Stage 5: Canonicalization (Rough → Canonical Contract)

**Compiler analogy:** Linker + ISA lowering. Uses `SkillSummary.canonical_endpoints` (from Phase 1) as a lookup table to rewrite each `SCall(intrinsic="http.*")` to its canonical `IntrinsicKind` and assign effects. **No additional LLM call** — all intrinsic/effect mappings were already resolved in Phase 1.

**Input:** `RoughContract` (Stage 4), `SkillSummary` (Phase 1).

**Output:** `CanonicalContract` + `unresolved: list[UnresolvedItem]`.

**Passes (all deterministic):**

| Pass | Name | Description |
|------|------|-------------|
| 5.1 | Symbol resolution | Deduplicate function names. Collect `globals`/`consts` from `SkillSummary.globals`/`consts`. |
| 5.2 | Intrinsic rewrite | For each `SCall`: (a) if `endpoint != None`, look up `(endpoint.method, endpoint.path)` in `SkillSummary.canonical_endpoints` → replace `intrinsic` and `effects`; (b) if `endpoint == None` and `intrinsic` starts with `http.*`, emit to `unresolved` (no guessing); (c) if `endpoint == None` and `intrinsic` is already a semantic kind (e.g. `wallet.send`), keep as-is. No LLM needed — Phase 1 already did the mapping. |
| 5.3 | Control normalization | Structural validation pass. |

**Postconditions:** All function names unique. Every `SCall.intrinsic` is a valid `IntrinsicKind`. `globals`/`consts` populated.

**Product:** `output/stage5/{owner}__{slug}.json`.

---

### 3.9 Stage 6: Policy Extraction & Scope Binding

**Compiler analogy:** Assertion / invariant extraction. Policies were already extracted in Phase 1 (`SkillSummary.policies`). Stage 6 converts them to `PolicyIR` and binds scope using `SkillSummary.canonical_endpoints` + `CanonicalContract.functions`.

**Input:** `SkillSummary` (Phase 1), `CanonicalContract` (Stage 5), `BlockStream` (Stage 2).

**Output:** `Policies: list[PolicyIR]` + `unresolved: list[UnresolvedPolicy]`.

**Passes (all deterministic — no additional LLM calls):**

| Pass | Name | Description |
|------|------|-------------|
| 6.1 | Convert from SkillSummary | Map each `PolicySummary` from Phase 1 to `PolicyIR`. Assign `modality`, `policy_type`, `text` directly from the summary. Resolve `origin_blocks` by matching policy text to block content. |
| 6.2 | Structural policies | Walk `CanonicalContract` intrinsic calls and derive implicit policies (`wallet.send` → approval, `shell.exec` → sandbox, `env.read` → secrecy). |
| 6.3 | Scope binding | Bind `scope_functions` and `scope_intrinsics` using `PolicySummary.applies_to_endpoints` cross-referenced with `SkillSummary.canonical_endpoints` and `CanonicalContract.functions`. Do NOT deduplicate or merge policies — contradictory policies (e.g. `MUST` approval + `MAY` bypass) must both be preserved for downstream conflict detection. |

**Why no LLM in Stage 6:** Phase 1 already performed the hard work — reading the full document, identifying policy statements, classifying modality/type, splitting multi-clause sentences, and mapping policies to endpoints. Stage 6 only needs to convert the structured `PolicySummary` into the formal `PolicyIR` type and resolve cross-references against the contract. This is a deterministic join operation.

**Postconditions:** Every policy has `modality`, `policy_type`, and `text`. Structural policies (6.2) always have non-empty `scope_intrinsics`. All policies preserved verbatim — contradictory policies are explicitly kept for downstream conflict analysis (e.g. detecting that "approval required" and "execute instantly" both apply to the same intrinsic).

**Product:** `output/stage6/{owner}__{slug}.json`.

---

### 3.10 Stage 7: Gate reasoning / insertion / annotation

**Stage goal:** **Instrumentation / enforcement pass** — map Policies to **gates** and attach them to the contract. Analogous to inserting runtime checks / assertions at specific program points in an instrumentation pass (e.g. AddressSanitizer inserting checks before memory accesses).

This stage is **deterministic** — gate mapping uses fixed rules derived from `PolicyType` and `Modality`, and placement uses `scope_intrinsics`/`scope_functions` from the PolicyIR. No LLM calls. Policies that cannot be mapped to a concrete gate are emitted as **unresolved**.

**Input:** `CanonicalContract` (Stage 5), `Policies: list[PolicyIR]` (Stage 6).

**Output:** `GatedContract` + `unresolved: list[UnresolvedGate]`.

**Passes:**

| Pass | Name | Input | Output | Description |
|------|------|-------|--------|-------------|
| 7.1 | Gate mapping | `Policies`, `CanonicalContract` | `Gate[]` + `unresolved[]` | For each `PolicyIR`, construct one or more gates using policy semantics, modality, and scope. Derive gate action, timing (`when`), predicate, and rationale in a manner that is consistent and reproducible for the current build. Policies that cannot be mapped to a concrete gate spec are emitted to `unresolved` with reason. |
| 7.2 | Placement | `Gate[]`, `CanonicalContract` | `GatedContract` | For each gate, determine concrete attachment points in the contract (`callsite_gates`, `function_entry_gates`, `function_exit_gates`) from gate scope and timing. Record scope and placement metadata for traceability. |

**Gate, Pred, GateWhen, GateAction, GatedContract:** See formal Python definition in §3.7.

**Expr → Term lowering (used by Pass 7.1):**

When constructing gate predicates that reference `SCall.args` or contract bindings, a deterministic lowering maps the `Expr` AST to the side-effect-free `Term` fragment:

| Expr variant | Term result |
|---|---|
| `EStr`, `ENum`, `EBool`, `ENull` | `TStr`, `TNum`, `TBool`, `TNull` (direct mapping) |
| `EVar` | `TVar` (same `VarRef`) |
| `EAttr` | `TAttr` (recursive lowering of `obj`) |
| `EIndex` | `TIndex` (recursive lowering of `obj`, `index`) |
| `EHole` | `THole` (hint preserved) |
| All other `Expr` (`EBinOp`, `EUnaryOp`, `ECmp`, `EAnd`, `EOr`, `ENot`, `ECall`, `EDict`, `ETuple`) | `THole(hint="unlowerable: {kind}")` |

This ensures gate predicates remain in the decidable `Term` fragment. Compound expressions that cannot be lowered produce `THole`, making the gate predicate conservatively undecidable at that position. The lowering is total (every `Expr` maps to exactly one `Term`) and deterministic.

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
- **DFG construction:** From intrinsics and their `effects`/`args`, build a data-flow graph: read intrinsics (`env.read`, `storage.read`, `agent.dm_read`) → source node; write effects (`WRITE_WALLET`/`WRITE_IO_NETWORK`) → sink node. Taint propagation through `EVar` assignments in function bodies.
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
│                               #   IDs: BlockId, RegionId, HeadingId, StmtId, FuncId, PolicyId, GateId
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
│   ├── from_blocks.py         # Pass 6.1 interim: PolicyIR from block text (target: from SkillSummary)
│   ├── from_contract.py       # Pass 6.2: PolicyIR from contract effect patterns
│   ├── merge.py               # Pass 6.3: scope binding (no dedup — preserve conflicts)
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
3. **Review** — human reviews output quality, coverage (`_manifest.json`), and unresolved cases. The agent presents representative outputs (≥5 skills) and coverage stats.
4. **Adjust** — based on review, human may request changes to: LLM prompts, response model schemas, data structures (per constraint 3), pass behavior, or unresolved thresholds. These adjustments happen **before** moving to the next stage.

This means: PRD sections for later stages may be refined after earlier stages are complete and reviewed. The agent should not assume all stages will be implemented without mid-course corrections.

### Per-stage acceptance criteria

| Stage | Acceptance criteria |
|-------|---------------------|
| 1 | `InlinedSkill` in `output/stage1/` for every skill in scope; `enriched_md` contains all non-excluded file content; `front_matter` parsed; `file_inventory` complete with correct dispositions. |
| 2 | `BlockStream` in `output/stage2/`; every block has `kind`, `path`, `span`, `content`; stream covers all blocks; round-trips through serialization. |
| 3 | `ProcedureRegion[]` in `output/stage3/`; every block accounted for (in a region or unresolved); preamble blocks form `__preamble__` region; every non-preamble region has a valid `anchor_heading_id`; purely structural, deterministic. |
| 4 | `SkillSummary` + `RoughContract` + `unresolved[]` in `output/stage4/`; Phase 1 produces deduplicated endpoints + classified triggers + split policies; Phase 2 produces per-region StmtIR; LLM coverage ≥95%; no duplicate endpoints. |
| 5 | `CanonicalContract` in `output/stage5/`; all SCall rewritten from SkillSummary endpoints; function names unique; globals/consts from SkillSummary; deterministic (100%). |
| 6 | `PolicyIR[]` in `output/stage6/`; policies from SkillSummary + structural policies from contract; each policy has modality + type + scope; deterministic (100%). |
| 7 | `GatedContract` + `unresolved[]` in `output/stage7/`; gates placed at function entry/exit or call sites; each gate traces to policy; deterministic mapping — coverage = 100%. |
| 8 | Serialized contract in `output/stage8/`; valid JSON; round-trips through GatedContract deserialization; no dangling references. |

### Clawnads validation (cross-stage)

After each stage completes, verify that `4ormund/clawnads` output preserves the information needed for the motivating example:
- Stage 1: `enriched_md` includes wallet/send endpoint, message-processing instructions, agent-to-agent transfer policy.
- Stage 2: BlockStream contains blocks for the heartbeat section, API endpoint tables, and policy paragraphs.
- Stage 3: regions cover the heartbeat procedure section.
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
| `pydantic` | Contract / IR schema validation; response models for Instructor |
| `instructor` | Structured LLM output with Pydantic validation + retry (Stage 4 only) |
| `openai` | LLM API client (default provider for Instructor) |
