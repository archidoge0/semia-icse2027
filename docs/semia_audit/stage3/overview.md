# Stage 3: Canonical Contract Synthesis

## Purpose

`Stage 3` uses an LLM to synthesize a Python-hosted canonical DSL program from
the Stage 2 rough contract.

The canonical contract is the final static-analysis boundary. It normalizes the
rough contract into a stable Python vocabulary for effects, data properties, and
skill-derived policy barriers while preserving unresolved semantics explicitly
when they cannot be soundly lowered.

## Input

- `output/stages/{run_id}/{owner}__{slug}/stage2_rough_contract.py`
- `docs/semia_audit/stage3/canonical_contract_template.py`

## Output

- `output/stages/{run_id}/{owner}__{slug}/stage3_canonical_contract_N.py` —
  candidate from iteration N (0-indexed); every valid candidate (accepted or
  rejected) is persisted immediately
- `output/stages/{run_id}/{owner}__{slug}/stage3_canonical_contract.py` — copy
  of the final accepted candidate
- `output/stages/{run_id}/{owner}__{slug}/stage3_metadata.json` — per-iteration
  scoring, accept/reject status, and accepted chain

## Input Contract

- The stage consumes exactly one skill-level semantic source:
  `stage2_rough_contract.py`.
- The canonical DSL template or schema is static validation and prompt context,
  not a per-skill artifact emitted by an earlier stage.
- Stage 3 does not re-read the original skill directory, copied source files,
  `stage1_SKILLS_INLINED.md`, or `stage1_metadata.json`.

## Output Contract

- The stage emits exactly one final skill-level semantic output:
  `stage3_canonical_contract.py`.
- `stage3_canonical_contract.py` is the terminal architecture artifact in this
  three-stage design.
- The emitted file is the final accepted candidate from the reviewer chain.

## Processing

Stage 3 uses a reviewer-chain synthesis loop. Iteration 0 is a cold-start
synthesis. Each subsequent iteration reviews and refines the current-best
contract. If a reviewed candidate scores lower than the current best, the
iteration is rejected (rollback) and the next iteration branches from the
current best again (Markov property).

1. Build the synthesis prompt from `stage2_rough_contract.py` and the canonical
   DSL template.
2. **Iteration 0 (seed)**: call the LLM with the standard synthesis prompt to
   produce a cold-start candidate. Validate and score it. If valid, accept it
   as the current best.
3. **Iteration 1+ (review)**: call the LLM with the review prompt containing
   both the rough contract and the current-best canonical contract. The review
   prompt instructs the LLM to improve data flow, fix missing variable
   capture, and refine `SideEffectSummary` annotations.
4. For each iteration:
   a. Validate the candidate: compile as Python, then run the DSL checker on
      the AST.
   b. If validation fails, pass the exact error back and retry within the same
      iteration (up to `max_retries` per iteration).
   c. If a valid candidate is produced, compute its quality score (see Scoring
      below).
   d. **Accept/reject**: if the new score >= current-best score, accept the
      candidate (it becomes the new current best). Otherwise reject it
      (rollback); the next iteration branches from the current best.
   e. Save the candidate immediately as `stage3_canonical_contract_{i}.py`
      regardless of accept/reject.
5. **Plateau early stop**: after each accepted iteration, track whether the
   score improvement over the previous accepted score is below
   `plateau_min_improvement`. If `plateau_patience` consecutive accepted
   iterations fall below this threshold, stop early.
6. Copy the final accepted candidate as `stage3_canonical_contract.py`.
7. Write `stage3_metadata.json` with the full iteration history.
8. If no valid candidate was produced across all iterations, mark the skill as
   uncovered.

## Canonical Contract Boundary

`Stage 3` is responsible for producing `CanonicalSkillContract`. The contract
schema is defined in `canonical_contract_template.py` and may be extended
without reintroducing later stages.

The canonical contract normalizes rough semantics into:

- typed message shapes (helper schemas for action inputs)
- canonical intrinsic call statements with `SideEffectSummary` (behaviors +
  facets) for every external side effect
- canonical predicate calls inside action bodies for authorization gates,
  sanitization guards, redaction guards, and unresolvable conditions
- concrete Python action bodies where the rough contract supports stable
  lowering
- `-> Any` return types for intrinsics that produce data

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
- Use canonical predicate calls for authorization, sanitization, and redaction
  gates inside action bodies rather than decorator conditions.
- If only part of an action is unresolved, keep the resolved parts as concrete
  Python and isolate only the unresolved step behind
  `canonical_intrinsic_llm_infer` + `canonical_predicate_llm_infer_approval`.
- Treat `canonical_intrinsic_llm_infer` as a context-building sink when its
  prompt contains tainted or externally influenced data.

### Policy-to-predicate translation

The canonical contract template defines the authoritative policy-to-predicate
translation table.  See the "Policy-to-predicate translation" section in
`docs/semia_audit/stage3/canonical_contract_template.py`.

## Scoring

Each valid candidate is scored by the Stage 3 scorer. See
`docs/semia_audit/stage3/scorer.md` for metric definitions, weights, and
composite score formula.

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
  all iterations
- uncovered: no valid canonical DSL file is produced before the iteration
  budget is exhausted

## Concurrency

`Stage 3` may process multiple skills in the selected scope concurrently. Each
skill runs its own independent reviewer-chain synthesis loop.

## Maintenance Rules

- The canonical DSL template or schema is a shared boundary between Stage 3 and
  any consumer of `CanonicalSkillContract`.
- N (iterations), max_retries (per iteration), plateau_min_improvement,
  plateau_patience, timeout, and concurrency level are stage configuration.
- Concurrency is per skill, not per iteration within one skill.
- `Stage 3` reads only `stage2_rough_contract.py`; it does not re-read raw
  markdown.
- The DSL checker operates on Python AST rather than executing the emitted file.
