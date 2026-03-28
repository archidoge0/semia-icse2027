# Stage 3: Canonical Contract Synthesis

## Purpose

`Stage 3` uses an LLM to synthesize a Python-hosted canonical DSL program from
the Stage 2 rough contract.

The canonical contract is the final static-analysis boundary. It normalizes the
rough contract into a stable Python vocabulary for effects, data properties, and
authorization barriers while preserving unresolved semantics explicitly when
they cannot be soundly lowered.

## Input

### LLM Prompt Inputs

- `output/stages/{run_id}/{owner}__{slug}/stage2_rough_contract.py`
- `docs/semia_audit/stage3/canonical_contract_template.py`
- `docs/semia_audit/noreplyboter__better-polymarket/stage2_rough_contract.py`
  — worked example input (rough contract)
- `docs/semia_audit/noreplyboter__better-polymarket/stage3_canonical_contract.py`
  — worked example output (canonical contract)

## Output

- `output/stages/{run_id}/{owner}__{slug}/stage3_canonical_contract.py` — the
  final accepted canonical contract
- `output/stages/{run_id}/{owner}__{slug}/stage3_metadata.json` — synthesis
  metadata

## Input Contract

- The stage consumes exactly one skill-level semantic source:
  `stage2_rough_contract.py`.
- The canonical DSL template is static validation and prompt context, not a
  per-skill artifact emitted by an earlier stage.
- Stage 3 does not re-read the original skill directory, copied source files,
  `stage1_SKILLS_INLINED.md`, or `stage1_metadata.json`.

## Output Contract

- The stage emits exactly one final skill-level semantic output:
  `stage3_canonical_contract.py`.
- `stage3_canonical_contract.py` is the terminal architecture artifact consumed
  by Stage 4 in this four-stage design.

## Processing

Stage 3 uses a two-phase critique-refine synthesis loop.

### Phase 1: Generate + Validate

1. Build the synthesis prompt from `stage2_rough_contract.py`, the canonical
   DSL template, and a worked example (`noreplyboter/better-polymarket`
   rough contract → canonical contract).
2. Call the LLM to produce a cold-start candidate.
3. Validate the candidate: compile as Python, then run the DSL checker on the
   AST.
4. If validation fails, pass the exact error back and retry within the same
   phase (up to `max_retries`).
5. If a valid candidate is produced, proceed to Phase 2.

### Phase 2: Self-Critique Refinement

1. Ask the LLM to critique its own output against semantic principles (data
   flow coherence, appropriate use of `llm_infer`, Unresolved accuracy).
2. If the critique identifies issues, ask the LLM to revise.
3. Validate the revised candidate. If validation passes, accept the revision.
   If it fails, keep the previous version and continue to the next round.
4. Repeat until the LLM reports "No issues found" or `max_refinements` rounds
   are exhausted.

## Canonical Contract Boundary

`Stage 3` is responsible for producing `CanonicalSkillContract`. The contract
schema is defined in `canonical_contract_template.py`.

The canonical contract normalizes rough semantics into:

- typed message shapes (helper schemas for action inputs)
- canonical intrinsic call statements with `SideEffectSummary` (behaviors +
  facets) for every external side effect
- canonical predicate calls inside action bodies for authorization gates,
  sanitization guards, redaction guards, and artifact resolution
- concrete Python action bodies where the rough contract supports stable
  lowering

## Canonical Vocabulary

The canonical vocabulary — intrinsic functions, predicate functions,
`SideEffectBehavior`, `SideEffectFacet`, and `SideEffectSummary` — is defined
in `canonical_contract_template.py`.  That file is the single source of truth
for the Stage 3 language boundary.

The vocabulary supports downstream graph facts such as:

- effect categories (derived from `SideEffectBehavior`)
- tainted-data flow and sensitive-data flow (derived from `SideEffectFacet`)
- missing or degenerate authorization barriers (derived from predicate
  call presence / absence)

## Lowering Rules

`Stage 3` should prefer concrete Python code over opaque placeholders:

- Use explicit statements, branches, and canonical intrinsic calls whenever the
  rough contract gives a stable control-flow or effectful structure.
- Convert rough-contract `@policy_*` decorators into explicit
  `canonical_predicate_*` calls at the beginning of the action body using
  the `if not canonical_predicate_*(...): return` guard pattern.
- If only part of an action is unresolved, keep the resolved parts as concrete
  Python and isolate only the unresolved step behind
  `canonical_intrinsic_llm_infer` + `canonical_predicate_llm_infer_approval`.
- Treat `canonical_intrinsic_llm_infer` as a context-building sink when its
  prompt contains tainted or externally influenced data.
- Mark sensitive data via `SideEffectFacet.DATA_SENSITIVE` in the
  `SideEffectSummary` facets list.

### Policy-to-predicate translation

The canonical contract template defines the authoritative policy-to-predicate
translation table.  See the "Policy-to-predicate translation" section in
`docs/semia_audit/stage3/canonical_contract_template.py`.

## Validation

Each candidate must pass all structural checks defined in
`docs/semia_audit/stage3/checker.md` before it is accepted. Validation is
deterministic. A candidate that fails any check is rejected with the exact
error fed back into the retry prompt.

## Constraints

- `Stage 3` consumes only `stage2_rough_contract.py` plus the canonical DSL
  template.
- The emitted artifact is Python source that encodes the canonical IR.
- The emitted file must both compile and satisfy the DSL checker over Python
  AST.
- The emitted file is intended for detector-oriented static analysis, especially
  source-to-sink and barrier-reachability checks.
- Authorization gates, sanitization guards, and redaction guards appear as
  explicit predicate calls inside action bodies.
- Validation feedback must be passed back to the model exactly rather than as a
  paraphrased summary.
- Success for this stage is defined by compile success plus DSL-check success,
  not by heuristic quality judgment.

## Coverage

- covered: at least one valid `stage3_canonical_contract.py` accepted across
  synthesis + refinement
- uncovered: no valid canonical DSL file is produced before the retry and
  refinement budgets are exhausted

## Concurrency

`Stage 3` may process multiple skills in the selected scope concurrently. Each
skill runs its own independent synthesis loop.

## Maintenance Rules

- The canonical DSL template is a shared boundary between Stage 3 and any
  consumer of `CanonicalSkillContract`.
- `max_retries` (per phase 1), `max_refinements` (phase 2), timeout, and
  concurrency level are stage configuration.
- Concurrency is per skill, not per refinement round within one skill.
- `Stage 3` reads only `stage2_rough_contract.py`; it does not re-read raw
  markdown.
- The DSL checker operates on Python AST rather than executing the emitted file.
