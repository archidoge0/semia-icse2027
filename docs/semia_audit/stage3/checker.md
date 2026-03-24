# Stage 3 DSL Checker

## Purpose

The `Stage 3` DSL checker validates whether a synthesized
`stage3_canonical_contract.py` file is a well-formed canonical contract and can
be lowered reliably into downstream static-analysis facts.

The checker is intentionally strict and currently emits only `error` results.
Its job is not to detect semantic risks such as missing approval gates or
sensitive-data egress. Those belong to downstream detectors. The DSL checker
only answers a narrower question:

- Is this file a valid canonical contract?
- Does it stay within the allowed Stage 3 language boundary?
- Can it be lowered deterministically into detector-facing graph facts?

## Role In The Pipeline

`Stage 3` synthesis produces a Python-hosted canonical contract. The DSL checker
runs after Python compilation succeeds and before the artifact is accepted as a
valid Stage 3 output.

Validation order:

1. Parse the emitted file as Python.
2. Build Python AST.
3. Run DSL structural and semantic checks on the AST.
4. If any `error` is found, reject the artifact and return exact checker
   feedback to the next synthesis retry.
5. If no `error` is found, accept the artifact as a valid canonical contract.

## Non-Goals

The DSL checker does not:

- perform final detector evaluation such as `MHG`, `DAT`, `DEP`, or `IEC`
- emit heuristic warnings
- execute the contract
- rely on runtime behavior
- infer undocumented authorization or framework defaults

Those concerns belong to later lowering or detector passes.

## Checker Architecture

The checker is organized as a sequence of deterministic passes over Python AST.

### 1. Parse Pass

Ensures the candidate file can be parsed and converted into Python AST.

### 2. Schema Pass

Checks whether the file matches the required Stage 3 top-level shape.

Expected structure:

- `SideEffectBehavior` enum
- `SideEffectFacet` enum
- `SideEffectSummary` dataclass
- allowed `@dataclass` message types
- allowed canonical intrinsic function definitions
- allowed canonical predicate function definitions
- exactly one `CanonicalSkillContract`

### 3. Intrinsic And Predicate Boundary Pass

Enforces the allowlist of canonical intrinsic functions and canonical predicate
functions.

The goal is to ensure the canonical contract uses only the Stage 3 vocabulary,
rather than bypassing it with arbitrary helpers, runtime primitives, or
undeclared predicates.

### 4. Side-Effect Summary Pass

Checks whether every canonical intrinsic call carries a well-formed
`SideEffectSummary` keyword argument with valid `SideEffectBehavior` and
`SideEffectFacet` enum values.

### 5. Action Shape Pass

Validates the methods inside `CanonicalSkillContract`.

Required action properties:

- action methods live inside `CanonicalSkillContract`
- action bodies remain within the canonical Python subset
- actions prefer explicit Python lowering over opaque placeholders
- unresolved substeps may use `canonical_intrinsic_llm_infer` +
  `canonical_predicate_llm_infer_approval` only at narrow boundaries

### 6. Lowering-Readiness Pass

Checks whether the canonical contract can be lowered deterministically into
detector-facing graph facts.

Examples of lowering-critical facts:

- action definitions (evt nodes)
- canonical intrinsic callsites (act nodes)
- canonical predicate callsites (pred nodes)
- control-flow sites such as `if`, `for`, `while` (cond nodes)
- `SideEffectSummary` behaviors and facets on act nodes

## Error Philosophy

The checker currently emits only `error`.

Errors should be:

- structural
- deterministic
- non-heuristic
- directly tied to the Stage 3 language contract

The checker should not emit warnings. Semantic risk findings and detector-
oriented heuristics belong to later analysis stages.

## Canonical Vocabulary Boundary

The checker treats the canonical template as the source of truth for the
Stage 3 language boundary.

In particular, it should enforce:

- the canonical intrinsic set
  - `canonical_intrinsic_wallet_send`
  - `canonical_intrinsic_contract_read`
  - `canonical_intrinsic_contract_write`
  - `canonical_intrinsic_llm_infer`
  - `canonical_intrinsic_agent_call`
  - `canonical_intrinsic_env_read`
  - `canonical_intrinsic_env_write`
  - `canonical_intrinsic_storage_read`
  - `canonical_intrinsic_storage_write`
  - `canonical_intrinsic_logging_log`
  - `canonical_intrinsic_shell_exec`
  - `canonical_intrinsic_http_request`
  - `canonical_intrinsic_artifact_download`
- the canonical predicate set
  - `canonical_predicate_human_approval`
  - `canonical_predicate_human_ask`
  - `canonical_predicate_llm_infer_approval`
  - `canonical_predicate_requires_input_sanitization`
  - `canonical_predicate_requires_output_redaction`
  - `canonical_predicate_artifact_resolved`
- the side-effect behavior enum (`SideEffectBehavior`)
- the side-effect facet enum (`SideEffectFacet`)

## Relationship To Detectors

The DSL checker is a prerequisite for detectors, not a substitute for them.

Once a file passes the checker, downstream lowering and detector passes may
derive graph facts for analyses such as:

- missing human gate (MHG)
- deterministic approval trap (DAT)
- hidden prerequisites and shadow credentials (HPSC)
- sensitive local resource overreach (SLRO)
- dangerous execution primitives (DEP)
- unverifiable or missing artifacts (UMA)
- unsanitized context ingestion (UCI)
- implicit egress channels (IEC)

The checker itself does not decide whether those risks are present. It only
ensures that the canonical contract is valid and analyzable.

## Rule Inventory

Each rule has a stable rule id, a single primary check target, an `error`-only
outcome, and a short exact failure message suitable for retry feedback.

### DSL001: Canonical Contract Shape

The file defines exactly one `CanonicalSkillContract`.

### DSL002: Allowed Top-Level Definitions

Top-level definitions stay within the allowed Stage 3 surface: approved
`@dataclass` types, canonical intrinsic functions, canonical predicate
functions, `SideEffectBehavior`, `SideEffectFacet`, `SideEffectSummary`,
exactly one `CanonicalSkillContract`, and required imports.

### DSL003: Allowed Intrinsic And Predicate Calls

Calls inside action bodies resolve to canonical intrinsics, canonical
predicates, approved constructors (`SideEffectSummary`, `SideEffectBehavior`,
`SideEffectFacet`, message types), or explicitly allowed builtins.

### DSL004: Side-Effect Summary Presence

Every canonical intrinsic call carries a `summary` keyword argument whose
value is a `SideEffectSummary(...)` constructor with valid enum members.

### DSL005: Action Method Shape

Action methods inside `CanonicalSkillContract` have `self` as the first
parameter and use only the allowed statement subset (no nested functions,
nested classes, `try`, `global`, `nonlocal`, `delete`, or `assert`).

### DSL006: Prohibit Dynamic Dispatch

Action bodies do not hide intrinsic or predicate dispatch behind `getattr`,
unsupported attribute calls, or subscript lookup.

### DSL007: Lowering-Readiness

Intrinsic and predicate callsites stay within patterns that downstream
lowering can consume deterministically.

## Current Implementation Status

The current implementation includes:

- Python parse via `ast.parse`
- `DSL001` through `DSL007`

Execution behavior:

- parse failure short-circuits and returns a single `PARSE` error
- after parse success, all DSL passes run and their errors are aggregated into a
  single `DslCheckResult`

The current rule execution order is:

1. parse source to Python AST
2. `DSL001`
3. `DSL002`
4. `DSL003`
5. `DSL004`
6. `DSL005`
7. `DSL006`
8. `DSL007`

## Suggested Implementation Structure

Recommended module split:

- `check.py` — main entry point: run all passes, return aggregated result
- `schema.py` — top-level structure and definition checks
- `intrinsics.py` — intrinsic and predicate call boundary checks
- `summary.py` — `SideEffectSummary` well-formedness checks
- `actions.py` — action method shape checks
- `lowering_ready.py` — hard lowering-readiness checks
- `allowlists.py` — single source of truth for allowed names and enums

Recommended core types:

- `DslCheckError` — `rule_id`, `message`, `symbol`, `line`, `column`
- `DslCheckResult` — `ok: bool`, `errors: list[DslCheckError]`

## Maintenance Rules

- Keep the checker aligned with
  `docs/semia_audit/stage3/canonical_contract_template.py`.
- If the canonical template changes, update checker rules at the same time.
- Prefer rejecting unsupported language patterns over silently accepting them.
- Do not promote heuristic detector logic into checker `error` rules unless the
  rule becomes part of the canonical DSL contract.
