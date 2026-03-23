# Stage 3: Canonical Contract Synthesis

## Purpose

`Stage 3` uses an LLM to synthesize a Python-hosted canonical DSL program from
the Stage 2 rough contract.

The canonical contract is the final static-analysis boundary. It normalizes the
rough contract into a stable Python vocabulary for effects, data properties, and
skill-derived policy barriers while preserving unresolved semantics explicitly
when they cannot be soundly lowered.

## Input

- `output/{owner}__{slug}/stage2_rough_contract.py`
- `docs/semia_audit/stage3/canonical_contract_template.py`

## Output

- `output/{owner}__{slug}/stage3_canonical_contract.py`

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

1. Build the synthesis prompt from `stage2_rough_contract.py` and the canonical
   DSL template or schema.
2. Ask the LLM to emit a single `stage3_canonical_contract.py` candidate.
3. Validate the candidate by compiling it as Python.
4. Parse the compiled file into Python AST and run the DSL checker on the AST.
5. If compilation or DSL checking fails, pass the exact validation feedback back
   into the next retry.
6. Repeat the synthesize -> validate -> feedback loop until validation
   succeeds, the retry budget is exhausted, or the stage timeout is reached.
7. Write the last successful valid artifact to the output bundle.

## Canonical Contract Boundary

`Stage 3` is responsible for producing `CanonicalContract`. The detailed action
and policy schema inside `CanonicalContract` is defined separately and may be
extended without reintroducing later stages.

The canonical contract should normalize rough semantics into:

- typed message and target shapes
- typed data wrappers such as `CanonicalData` and `FunctionReturn`
- stable intrinsic categories for effects and reads
- skill-derived policy decorators
- concrete Python action bodies where the rough contract supports stable lowering

The canonical contract should not encode framework-default permissions as
skill-derived policies. Policies in this stage should be inferable from the
skill markdown or closely related skill documentation.

## Canonical Vocabulary

The current canonical template supports:

- direct sends
- known and arbitrary contract calls
- known and arbitrary HTTP requests
- low- and high-privilege exec
- ordinary and sensitive environment reads
- ordinary and sensitive storage reads
- agent calls
- `canonical_intrinsic_llm_infer` as a narrow fallback when lowering cannot be
  made explicit

Returned data is normalized through `FunctionReturn`, whose payload may carry:

- `is_sensitive`
- `is_tainted`
- `applied_to`

This vocabulary is intended to support downstream graph facts such as:

- effect categories
- tainted-data flow
- sensitive-data flow
- action-scoped expected data use
- missing or degenerate barriers

## Lowering Rules

`Stage 3` should prefer concrete Python code over opaque placeholders:

- Use explicit statements, branches, and canonical intrinsic calls whenever the
  rough contract gives a stable control-flow or effectful structure.
- If only part of an action is unresolved, keep the resolved parts as concrete
  Python and isolate only the unresolved step behind
  `canonical_intrinsic_llm_infer`.
- Treat `canonical_intrinsic_llm_infer` as a context-building sink when its
  prompt contains tainted or externally influenced data.

## Constraints

- `Stage 3` consumes only `stage2_rough_contract.py` plus the canonical DSL
  template or schema.
- The emitted artifact is Python source that encodes the canonical DSL.
- The emitted file must both compile and satisfy the DSL checker over Python
  AST.
- The emitted file is intended for detector-oriented static analysis, especially
  policy-over-effect and source-to-sink checks.
- Skill-derived policies should be attached in a statically visible form,
  preferably action decorators.
- Validation feedback must be passed back to the model exactly rather than as a
  paraphrased summary.
- Success for this stage is defined by compile success plus DSL-check success,
  not by heuristic quality judgment.

## Coverage

`Stage 3` coverage is binary per skill:

- covered: `stage3_canonical_contract.py` compiles and passes the DSL checker
- uncovered: no valid canonical DSL file is produced before retry or timeout
  limits are reached

## Concurrency

`Stage 3` may process multiple skills in the selected scope concurrently. Each
skill runs its own independent synthesize -> validate -> feedback loop.

## Maintenance Rules

- The canonical DSL template or schema is a shared boundary between Stage 3 and
  any consumer of `CanonicalContract`.
- Retry budget, timeout, and concurrency level are stage configuration.
- Concurrency is per skill, not per retry attempt within one skill.
- `Stage 3` reads only `stage2_rough_contract.py`; it does not re-read raw
  markdown.
- The DSL checker operates on Python AST rather than executing the emitted file.
