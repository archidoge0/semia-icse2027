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

- `output/stages/{run_id}/{owner}__{slug}/stage3_canonical_contract.py`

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

## Processing

Stage 3 uses a unified best-of-N synthesis loop. Each iteration produces a
candidate canonical contract, validates it, scores it, and keeps it if valid.
After all iterations complete, the highest-scoring valid candidate is selected
as the final output.

1. Build the synthesis prompt from `stage2_rough_contract.py` and the canonical
   DSL template or schema.
2. For each iteration `i` in `1..N`:
   a. If `i` is odd or no valid candidate exists yet: call the LLM to generate
      a fresh candidate from the system prompt and rough contract.
   b. If `i` is even and a valid candidate exists: ask the LLM to self-critique
      the current best candidate, then revise it.
   c. Validate the candidate: compile as Python, then run the DSL checker on
      the AST.
   d. If validation fails, pass the exact error back and retry within the same
      iteration (up to `max_retries` per iteration).
   e. If a valid candidate is produced, compute its quality score (see Scoring
      below) and save it.
3. After all N iterations, select the candidate with the highest quality score.
4. Write the selected candidate as `stage3_canonical_contract.py`.
5. If no valid candidate was produced across all iterations, mark the skill as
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

### Intrinsic actions (map to act nodes)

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

### Predicates (map to pred nodes)

- `canonical_predicate_human_approval`
- `canonical_predicate_human_ask`
- `canonical_predicate_llm_infer_approval`
- `canonical_predicate_requires_input_sanitization`
- `canonical_predicate_requires_output_redaction`
- `canonical_predicate_artifact_resolved`

### Side-effect descriptors

Each intrinsic call carries a `SideEffectSummary` with:

- `behaviors: list[SideEffectBehavior]` — what the call does (e.g.
  `NETWORK_READ`, `ONCHAIN_WRITE`, `ARTIFACT_EXEC`)
- `facets: list[SideEffectFacet]` — cross-cutting security properties that
  cannot be inferred from the behavior alone (e.g. `TARGET_UNTRUSTED`,
  `DATA_SENSITIVE`, `EXECUTION_DANGEROUS`, `ASSET_TRANSFERRED`)

This vocabulary supports downstream graph facts such as:

- effect categories
- tainted-data flow
- sensitive-data flow
- missing or degenerate authorization barriers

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

`Stage 3` uses best-of-N synthesis: each valid candidate is scored by data
flow quality (variable flow rate and message utilization).
The highest-scoring valid candidate is selected.

- covered: at least one valid `stage3_canonical_contract.py` produced and
  scored across all iterations
- uncovered: no valid canonical DSL file is produced before iteration budget
  is exhausted

## Concurrency

`Stage 3` may process multiple skills in the selected scope concurrently. Each
skill runs its own independent best-of-N synthesis loop.

## Maintenance Rules

- The canonical DSL template or schema is a shared boundary between Stage 3 and
  any consumer of `CanonicalSkillContract`.
- Retry budget, timeout, and concurrency level are stage configuration.
- Concurrency is per skill, not per retry attempt within one skill.
- `Stage 3` reads only `stage2_rough_contract.py`; it does not re-read raw
  markdown.
- The DSL checker operates on Python AST rather than executing the emitted file.
