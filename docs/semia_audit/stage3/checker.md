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

- perform final detector evaluation such as `MHG`, `DEP`, or `IEC`
- emit heuristic warnings
- execute the contract
- rely on runtime behavior
- infer undocumented authorization or framework defaults

Those concerns belong to later lowering or detector passes.

## Canonical Vocabulary Boundary

The checker treats `canonical_contract_template.py` as the single source of
truth for the Stage 3 language boundary.  The allowed intrinsic set, predicate
set, `SideEffectBehavior` enum, and `SideEffectFacet` enum are all defined
there.  The checker's allowlists must stay synchronized with that file.

## Checker Architecture

The checker is organized as a sequence of deterministic passes over Python AST.

### 1. Parse Pass

Ensures the candidate file can be parsed and converted into Python AST.

### 2. Contract Shape Pass

Checks that the file defines exactly one `CanonicalSkillContract` class.

### 3. Allowed Call Targets Pass

Enforces the allowlist of canonical intrinsic functions, canonical predicate
functions, and approved constructors inside action bodies.

Allowed call targets inside action bodies:

- canonical intrinsic functions (defined in `canonical_contract_template.py`)
- canonical predicate functions (defined in `canonical_contract_template.py`)
- approved constructors: `SideEffectSummary`, `SideEffectBehavior`,
  `SideEffectFacet`, message dataclass types
- explicitly allowed builtins

### 4. Action Shape Pass

Validates the methods inside `CanonicalSkillContract`.

Required action properties:

- action methods live inside `CanonicalSkillContract`
- action methods have `self` as the first parameter
- action bodies remain within the canonical Python subset (no nested
  functions, nested classes, `try`, `global`, `nonlocal`, `delete`, or
  `assert`)
- predicates appear as inline calls in the action body using the
  `if not canonical_predicate_*(...): return` guard pattern
- unresolved substeps may use `canonical_intrinsic_llm_infer` +
  `canonical_predicate_llm_infer_approval` only at narrow boundaries

### 5. Dynamic Dispatch Pass

Action bodies do not hide intrinsic or predicate dispatch behind `getattr`,
unsupported attribute calls, or subscript lookup.

### 6. Static Extractability Pass

Checks whether the canonical contract can be lowered deterministically into
detector-facing graph facts.

- Action methods must not have decorators (policy decorators belong to
  Stage 2; Stage 3 uses inline predicate calls).
- Intrinsic callsites stay within patterns that downstream lowering can
  consume deterministically.

## Error Philosophy

The checker currently emits only `error`.

Errors should be:

- structural
- deterministic
- non-heuristic
- directly tied to the Stage 3 language contract

The checker should not emit warnings. Semantic risk findings and detector-
oriented heuristics belong to later analysis stages.

## Relationship To Detectors

The DSL checker is a prerequisite for detectors, not a substitute for them.

Once a file passes the checker, downstream lowering and detector passes may
derive graph facts for analyses such as:

- missing human gate (MHG)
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

### DSL002: Allowed Call Targets

Calls inside action bodies resolve to canonical intrinsics, canonical
predicates, approved constructors (`SideEffectSummary`, `SideEffectBehavior`,
`SideEffectFacet`, message types), or explicitly allowed builtins.

### DSL003: Action Method Shape

Action methods inside `CanonicalSkillContract` have `self` as the first
parameter and use only the allowed statement subset (no nested functions,
nested classes, `try`, `global`, `nonlocal`, `delete`, or `assert`).

### DSL004: Prohibit Dynamic Dispatch

Action bodies do not hide intrinsic or predicate dispatch behind `getattr`,
unsupported attribute calls, or subscript lookup.

### DSL005: Static Extractability

Action methods must not have decorators.  Intrinsic callsites stay within
patterns that downstream lowering can consume deterministically.

## Current Implementation Status

The current implementation includes:

- Python parse via `ast.parse`
- `DSL001` through `DSL005`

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

## Implementation Structure

- `check.py` — main entry point: run all passes, return aggregated result
- `schema.py` — contract shape check (DSL001)
- `intrinsics.py` — allowed call target checks (DSL002)
- `actions.py` — action method shape checks (DSL003)
- `lowering_ready.py` — dynamic dispatch and static extractability (DSL004,
  DSL005)
- `allowlists.py` — single source of truth for allowed names; must stay
  synchronized with `canonical_contract_template.py`

Core types:

- `DslCheckError` — `rule_id`, `message`, `symbol`, `line`, `column`
- `DslCheckResult` — `ok: bool`, `errors: list[DslCheckError]`

## Maintenance Rules

- Keep the checker aligned with
  `docs/semia_audit/stage3/canonical_contract_template.py`.
- If the canonical template changes, update checker allowlists and rules at
  the same time.
- Prefer rejecting unsupported language patterns over silently accepting them.
- Do not promote heuristic detector logic into checker `error` rules unless the
  rule becomes part of the canonical DSL contract.
