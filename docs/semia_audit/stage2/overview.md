# Stage 2: Rough Contract Synthesis

## Purpose

`Stage 2` uses an LLM to synthesize a Python rough contract from the Stage 1
inlined markdown artifact.

The rough contract is the document-faithful intermediate boundary between raw
skill markdown and the canonical analysis contract. Its role is to preserve
skill-facing structure, evidence, and unresolved semantics without yet
committing to the final analysis vocabulary used by `Stage 3`.

## Input

### LLM Prompt Inputs

- `output/stages/{run_id}/{owner}__{slug}/stage1_SKILLS_INLINED.md`
- `docs/semia_audit/stage2/rough_contract_template.py`

### Scoring and Validation Inputs

- `output/stages/{run_id}/{owner}__{slug}/stage1_semantic_units.json` — used
  by the scorer to compute semantic coverage after each candidate is produced
- `output/stages/{run_id}/{owner}__{slug}/stage1_metadata.json` — used by the
  checker to determine permitted imports from co-located skill files

## Output

- `output/stages/{run_id}/{owner}__{slug}/stage2_rough_contract_N.py` — candidate
  from iteration N (0-indexed iteration index, e.g. `stage2_rough_contract_0.py`);
  every valid candidate (accepted or rejected) is persisted immediately
- `output/stages/{run_id}/{owner}__{slug}/stage2_rough_contract.py` — copy of
  the final accepted candidate, consumed by Stage 3
- `output/stages/{run_id}/{owner}__{slug}/stage2_metadata.json` — per-iteration
  scoring, structural diff, accept/reject status, and accepted chain

## Input Contract

- The stage consumes exactly one skill-level semantic source:
  `stage1_SKILLS_INLINED.md`.
- The rough-contract template is static prompt context, not a per-skill
  artifact.
- `stage1_semantic_units.json` is used after each candidate is produced to
  compute quality scores. It is not part of the LLM prompt.
- `stage1_metadata.json` is used by the checker to determine permitted imports.
  It is not part of the LLM prompt.
- Copied source files are not inputs to Stage 2.

## Output Contract

- The stage emits exactly one skill-level semantic output:
  `stage2_rough_contract.py`.
- `stage2_rough_contract.py` is the only Stage 2 artifact consumed by `Stage 3`.
- The emitted file is the final accepted candidate from the reviewer chain.

## Processing

Stage 2 uses a reviewer-chain synthesis loop. Iteration 0 is a cold-start
synthesis. Each subsequent iteration reviews and refines the current-best
contract. If a reviewed candidate scores lower than the current best, the
iteration is rejected (rollback) and the next iteration branches from the
current best again (Markov property).

1. Build the synthesis prompt from the Stage 1 inlined markdown and the rough
   contract template.
2. **Iteration 0 (seed)**: call the LLM with the standard synthesis prompt to
   produce a cold-start candidate. Validate and score it. If valid, accept it
   as the current best.
3. **Iteration 1+ (review)**: call the LLM with the review prompt containing
   both the original skill document and the current-best contract. The review
   prompt instructs the LLM to split coarse elements, add missing elements,
   and preserve existing grounded citations.
4. For each iteration:
   a. Run validation checks on the candidate (see Validation below).
   b. If validation fails, pass the exact error back and retry within the same
      iteration (up to `max_retries` per iteration).
   c. If a valid candidate is produced, compute its quality score and structural
      diff against the current best (see Scoring and Structural Diff below).
   d. **Accept/reject**: if the new score >= current-best score, accept the
      candidate (it becomes the new current best). Otherwise reject it
      (rollback); the next iteration branches from the current best.
   e. Save the candidate immediately as `stage2_rough_contract_{i}.py`
      regardless of accept/reject.
5. **Plateau early stop**: after each accepted iteration, track whether the
   score improvement over the previous accepted score is below
   `plateau_min_improvement` (default 0.01). If `plateau_patience` (default 3)
   consecutive accepted iterations fall below this threshold, stop early.
6. Copy the final accepted candidate as `stage2_rough_contract.py`.
7. Write `stage2_metadata.json` with the full iteration history.

## Resume

Stage 2 supports two resume modes:

### Explicit resume

Set the environment variable `SEMIA_AUDIT_STAGE2_RESUME_FROM=N` to load
`stage2_rough_contract_N.py` as the starting contract and continue from
iteration N+1.

### Auto-resume

When no explicit resume variable is set, Stage 2 automatically detects
existing results from `stage2_metadata.json`:

- **Previous run plateau-stopped**: the skill is skipped entirely. The
  existing result is kept as-is.
- **Previous run did not plateau-stop** (e.g. ran out of iterations or
  retries): resume from the latest accepted iteration and continue with
  fresh iterations up to `n_iterations`.

This allows re-running the pipeline with increased `n_iterations` without
re-doing work for skills that already converged.

When resuming (either mode), prior iteration records from
`stage2_metadata.json` are preserved and new records are appended.

## Validation

A candidate must pass all structural checks defined in
`docs/semia_audit/stage2/checker.md` before it is scored. Validation is
deterministic. A candidate that fails any check is rejected with the exact
error fed back into the retry prompt.

## Scoring

Each valid candidate is scored by the Stage 2 scorer. See
`docs/semia_audit/stage2/scorer.md` for metric definitions, composite score
formula, and structural diff specification.

## Prompt Construction

### Seed prompt (iteration 0)

The synthesis prompt is a two-message chat:

1. **System message**: defines the role ("skill contract synthesis engine"),
   embeds the full rough-contract template
   (`docs/semia_audit/stage2/rough_contract_template.py`) between
   `--- BEGIN TEMPLATE ---` / `--- END TEMPLATE ---` delimiters as reference
   vocabulary, lists the synthesis rules (map behaviors to
   `RoughSkillContract` actions, `@dataclass` message classes, rough policy
   annotations that Stage 3 converts to canonical predicates,
   `Related text:` docstrings, `UNKNOWN_*` / `Any` / `Unresolved`
   placeholders, import restrictions, `pass`-only action bodies, original-
   language citations, YAML front matter modeling, and Related text
   differentiation between messages and actions), and includes a complete
   worked example showing an input skill document
   (`noreplyboter/better-polymarket`) and its expected rough contract output.
2. **User message**: a short synthesis instruction ("Synthesize a rough contract
   from the following skill document.") followed by the full
   `stage1_SKILLS_INLINED.md` content wrapped in `<skill_document>` XML-like
   tags.

### Review prompt (iteration 1+)

The system message is unchanged. The user message is replaced with a review
instruction containing:

1. The full `stage1_SKILLS_INLINED.md` in `<skill_document>` tags.
2. The current-best contract source in `<current_contract>` tags.
3. Review goals: split coarse elements, add missing document-grounded elements,
   add missing citations, do not remove well-grounded elements.

### Retry (within any iteration)

On retry, the conversation is extended:

3. The previous assistant response is appended as an assistant message.
4. A new user message is appended containing the exact validation error wrapped
   in `<compile_error>` XML-like tags, requesting the corrected complete Python
   source with no explanation.

Validation feedback is passed to the model exactly rather than as a paraphrased
summary.

## Sampling

The LLM is called with `temperature=0.0`. Diversity across iterations relies
on the evolving contract context (each review sees a different current-best)
rather than sampling variance.

## Output Structure

`stage2_rough_contract.py` defines:

1. zero or more `@dataclass` message types
2. zero or more module-level rough policy annotations (Stage 3 converts these
   into canonical predicates inside action bodies)
3. exactly one `RoughSkillContract`
4. globals, constants, and actions inside `RoughSkillContract`
5. evidence text or explicit unresolved items near each emitted element

Typical rough-contract content includes:

- message shapes grounded in the source markdown, each with a named class
- document-grounded globals and constants
- rough policy annotations that preserve the document's stated barrier or
  permission text (Stage 3 converts these into canonical predicate calls)
- action methods whose docstrings keep related text and unresolved notes close
  to the action boundary

## Metadata Schema

`stage2_metadata.json` contains:

| Field | Type | Description |
|-------|------|-------------|
| `skill_id` | str | `"owner/slug"` identifier |
| `mode` | str | `"reviewer"` |
| `n_iterations` | int | Configured maximum iterations (default 10) |
| `max_retries` | int | Max retries per iteration (default 5) |
| `plateau_min_improvement` | float | Minimum score improvement to reset plateau counter (default 0.01) |
| `plateau_patience` | int | Consecutive low-improvement accepted iterations before early stop (default 3) |
| `selected_iteration` | int | Iteration index of the final accepted candidate |
| `chain` | list[int] | Ordered list of accepted iteration indices |
| `iterations` | list | Per-iteration records (see below) |

Each iteration record contains:

| Field | Type | Description |
|-------|------|-------------|
| `iteration` | int | Iteration index |
| `valid` | bool | Whether validation passed |
| `accepted` | bool | Whether the candidate was accepted (score >= current best) |
| `parent` | int or null | Iteration index of the parent (current best at entry) |
| `score` | float | Composite score |
| `semantic_coverage` | float | Coverage metric |
| `non_redundancy` | float | Non-redundancy metric (reported, not in composite) |
| `element_utilization` | float | Element utilization metric |
| `structural_diff` | object or null | Structural diff against parent (see scorer.md) |

## Constraints

- The output is a declarative skeleton, not executable implementation.
- Document facts must be attached near the declarations they support.
- Unknown details remain explicit as `UNKNOWN_*`, `Any`, or `Unresolved`.
- The file does not introduce helpers, side effects, or runtime behavior not
  grounded in the document.
- The file should not assume framework defaults, detector semantics, or a final
  effect taxonomy that is not yet explicit in the source document.
- The file should preserve ambiguity rather than collapsing it into a premature
  canonical interpretation.
- Every message type must be a named, document-grounded dataclass.

## Rough vs Canonical

`Stage 2` should stop at the rough surface and leave final normalization to
`Stage 3`.

Examples of what belongs in the rough contract:

- document-grounded action and message shapes
- policy text such as "requires approval" or "may ask the human"
- unresolved conflicts or ambiguous modalities preserved near the action

Examples of what belongs in the canonical contract instead:

- canonical intrinsic calls such as `canonical_intrinsic_http_request`,
  `canonical_intrinsic_shell_exec`, or `canonical_intrinsic_contract_write`
- `SideEffectSummary` with `SideEffectBehavior` and `SideEffectFacet` labels
- canonical predicate calls such as `canonical_predicate_human_approval` or
  `canonical_predicate_requires_input_sanitization` inside action bodies
- analysis-oriented conventions such as treating tainted `llm_infer` prompts as
  context-building sinks

## Concurrency

`Stage 2` may process multiple skills in the selected scope concurrently. Each
skill runs its own independent reviewer-chain synthesis loop.

## Maintenance Rules

- The rough-contract template is a shared boundary between Stage 2 and Stage 3.
- If the allowed template syntax changes, Stage 3 rules must change with it.
- N (iterations), max_retries (per iteration), plateau_min_improvement,
  plateau_patience, timeout, and concurrency level are stage configuration.
- Concurrency is per skill, not per iteration within one skill.
