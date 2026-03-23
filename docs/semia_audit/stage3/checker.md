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
- infer undocumented policies or framework defaults

Those concerns belong to later lowering or detector passes.

## Checker Architecture

The checker is organized as a sequence of deterministic passes over Python AST.

### 1. Parse Pass

This pass ensures the candidate file can be parsed and converted into Python AST.

Failure examples:

- invalid Python syntax
- unsupported AST constructs that prevent further checking

### 2. Schema Pass

This pass checks whether the file matches the required Stage 3 top-level shape.

Expected structure includes:

- allowed dataclass definitions such as message or target shapes
- `CanonicalData`
- `FunctionReturn`
- allowed canonical intrinsic definitions
- allowed canonical policy definitions
- exactly one `CanonicalSkillContract`

Failure examples:

- missing `CanonicalSkillContract`
- multiple canonical contract classes
- missing required support definitions
- unsupported top-level class or function definitions

### 3. Policy And Intrinsic Boundary Pass

This pass enforces the allowlist of canonical policy decorators and canonical
intrinsic functions.

The goal is to ensure the canonical contract uses only the Stage 3 vocabulary,
rather than bypassing it with arbitrary helpers or runtime primitives.

Failure examples:

- unknown policy decorator on an action
- direct use of non-canonical effectful calls in action bodies
- use of framework-default policy concepts that are not skill-derived

### 4. Data Model Pass

This pass checks whether canonical data-bearing definitions follow the required
shape.

Important data model constraints:

- `CanonicalData` must expose:
  - `payload`
  - `is_sensitive`
  - `is_tainted`
  - `applied_to`
- `FunctionReturn` must expose `data`
- read-like, request-like, and external-call-like intrinsics must return
  `FunctionReturn`

Failure examples:

- malformed `CanonicalData`
- malformed `FunctionReturn`
- wrong return surface for canonical read or request intrinsics

### 5. Action Shape Pass

This pass validates the methods inside `CanonicalSkillContract`.

Required action properties:

- action methods live inside `CanonicalSkillContract`
- actions use statically visible policy decorators
- action bodies remain within the canonical Python subset
- actions prefer explicit Python lowering over opaque placeholders
- unresolved substeps may use `canonical_intrinsic_llm_infer` only at narrow
  boundaries

Failure examples:

- unsupported dynamic dispatch
- dynamically constructed decorators
- unsupported helper indirection that blocks stable lowering
- action bodies that escape the canonical subset

### 6. Lowering-Readiness Pass

This pass checks whether the canonical contract can be lowered deterministically
into detector-facing graph facts.

This is still a hard-validation pass, not a heuristic warning pass. If the
artifact cannot be lowered reliably, the checker rejects it.

Examples of lowering-critical facts include:

- action definitions
- policy decorators attached to actions
- canonical intrinsic callsites
- data-bearing return sites
- taint- and sensitivity-carrying data objects
- context-building sinks such as tainted `canonical_intrinsic_llm_infer`

Failure examples:

- dynamic intrinsic lookup
- effectful calls hidden behind unsupported indirection
- AST patterns that prevent stable action-to-sink extraction

## Error Philosophy

The checker currently emits only `error`.

This is intentional.

Errors should be:

- structural
- deterministic
- non-heuristic
- directly tied to the Stage 3 language contract

Examples of valid `error` categories:

- file structure errors
- unknown policy or intrinsic names
- malformed canonical data definitions
- unsupported dynamic patterns
- constructs that break stable lowering

The checker should not emit warnings in its current form. Semantic risk findings
and detector-oriented heuristics belong to later analysis stages.

## Canonical Vocabulary Boundary

The checker treats the canonical template as the source of truth for the Stage 3
language boundary.

In particular, it should enforce:

- the canonical effect taxonomy
  - direct send
  - known and arbitrary contract call
  - known and arbitrary HTTP request
  - low- and high-privilege exec
  - ordinary and sensitive reads
  - ordinary and sensitive writes
  - agent call
  - narrow fallback via `canonical_intrinsic_llm_infer`
- the canonical data surface
  - `CanonicalData`
  - `FunctionReturn`
- the skill-derived policy surface
  - `canonical_policy_human_approval`
  - `canonical_policy_human_ask`
  - `canonical_policy_auto_approval`
  - `canonical_policy_requires_input_sanitization`
  - `canonical_policy_requires_output_redaction`
  - `canonical_policy_requires_resolved_artifacts`
  - `canonical_policy_other`

## Relationship To Detectors

The DSL checker is a prerequisite for detectors, not a substitute for them.

Once a file passes the checker, downstream lowering and detector passes may
derive graph facts for analyses such as:

- missing human gate
- deterministic approval trap
- hidden prerequisites and shadow credentials
- sensitive local resource overreach
- dangerous execution primitives
- unverifiable or missing artifacts
- unsanitized context ingestion
- implicit egress channels

The checker itself does not decide whether those risks are present. It only
ensures that the canonical contract is valid and analyzable.

## Rule Inventory

The first implementation should keep the rule set small and fully deterministic.
Each rule should have:

- a stable rule id
- a single primary check target
- an `error`-only outcome
- a short, exact failure message suitable for retry feedback

### DSL001: Canonical Contract Shape

Check:

- the file defines exactly one `CanonicalSkillContract`

Reject when:

- `CanonicalSkillContract` is missing
- more than one `CanonicalSkillContract` is defined
- `CanonicalSkillContract` is not a class definition

Typical feedback:

- `DSL001: expected exactly one CanonicalSkillContract class`

### DSL002: Allowed Top-Level Definitions

Check:

- top-level definitions stay within the allowed Stage 3 surface

Allow:

- approved dataclasses
- approved intrinsic functions
- approved policy decorators
- exactly one `CanonicalSkillContract`
- imports required by the canonical template

Reject when:

- an unknown top-level function or class is introduced
- helper functions outside the canonical surface are added
- unsupported executable top-level statements appear

Typical feedback:

- `DSL002: unsupported top-level helper definition 'foo'`

### DSL003: Allowed Policy Decorators

Check:

- action decorators belong to the skill-derived policy allowlist

Allow:

- `canonical_policy_other`
- `canonical_policy_human_approval`
- `canonical_policy_human_ask`
- `canonical_policy_auto_approval`
- `canonical_policy_requires_input_sanitization`
- `canonical_policy_requires_output_redaction`
- `canonical_policy_requires_resolved_artifacts`

Reject when:

- an unknown decorator is attached to an action
- a framework-default or non-canonical policy appears
- decorator construction is dynamic rather than statically visible

Typical feedback:

- `DSL003: unknown policy decorator 'foo_policy' on action 'send_funds'`

### Candidate Next Rules

The next batch of rules can extend the checker without introducing heuristics:

- `DSL004`: allowed intrinsic call boundary
- `DSL005`: canonical data model shape
- `DSL006`: `FunctionReturn` return discipline
- `DSL007`: action method shape inside `CanonicalSkillContract`
- `DSL008`: prohibit dynamic intrinsic dispatch
- `DSL009`: lowering-readiness for detector-facing callsites

## Implementation Plan

The checker can be implemented incrementally.

### Phase 1: Minimal Validator

Implement:

- Python parse
- AST construction
- `DSL001`
- `DSL002`
- `DSL003`

Goal:

- reject obviously invalid canonical contracts
- provide clean retry feedback to Stage 3 synthesis

### Phase 2: Canonical Surface Validation

Implement:

- `DSL004`
- `DSL005`
- `DSL006`
- `DSL007`

Goal:

- guarantee that emitted contracts respect the canonical vocabulary and data
  surface

### Phase 3: Lowering-Readiness Validation

Implement:

- `DSL008`
- `DSL009`

Goal:

- ensure downstream detector lowering can extract stable graph facts without
  runtime execution or heuristic recovery

## Suggested Implementation Structure

Recommended module split:

- `parse.py`
  - parse source into Python AST
- `schema.py`
  - top-level structure and definition checks
- `policies.py`
  - decorator allowlist checks
- `intrinsics.py`
  - intrinsic boundary checks
- `data_model.py`
  - `CanonicalData` / `FunctionReturn` checks
- `actions.py`
  - action-shape checks
- `lowering_ready.py`
  - hard lowering-readiness checks

Recommended core types:

- `DslCheckError`
  - `rule_id`
  - `message`
  - `symbol`
  - `line`
  - `column`
- `DslCheckResult`
  - `ok: bool`
  - `errors: list[DslCheckError]`

## Maintenance Rules

- Keep the checker aligned with
  `docs/semia_audit/stage3/canonical_contract_template.py`.
- If the canonical template changes, update checker rules at the same time.
- Prefer rejecting unsupported language patterns over silently accepting them.
- Do not promote heuristic detector logic into checker `error` rules unless the
  rule becomes part of the canonical DSL contract.
