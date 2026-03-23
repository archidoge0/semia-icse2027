# Stage 2: Rough Contract Synthesis

## Purpose

`Stage 2` uses an LLM to synthesize a Python rough contract from the Stage 1
inlined markdown artifact.

The rough contract is the document-faithful intermediate boundary between raw
skill markdown and the canonical analysis contract. Its role is to preserve
skill-facing structure, evidence, and unresolved semantics without yet
committing to the final analysis vocabulary used by `Stage 3`.

## Input

- `output/{owner}__{slug}/stage1_SKILLS_INLINED.md`
- `docs/semia_audit/stage2/rough_contract_template.py`

## Output

- `output/{owner}__{slug}/stage2_rough_contract.py`

## Input Contract

- The stage consumes exactly one skill-level semantic source:
  `stage1_SKILLS_INLINED.md`.
- The rough-contract template is static prompt context, not a per-skill
  artifact.
- Copied source files and `stage1_metadata.json` are not semantic inputs to
  Stage 2.

## Output Contract

- The stage emits exactly one skill-level semantic output:
  `stage2_rough_contract.py`.
- `stage2_rough_contract.py` is the only Stage 2 artifact consumed by `Stage 3`.

## Processing

1. Build the synthesis prompt from the Stage 1 inlined markdown and the rough
   contract template.
2. Ask the LLM to emit a single `stage2_rough_contract.py` candidate.
3. Validate the candidate by compiling it as Python.
4. If compilation fails, pass the exact compiler error back into the next retry.
5. Repeat the synthesize -> compile -> feedback loop until compilation succeeds,
   the retry budget is exhausted, or the stage timeout is reached.
6. Write the last successful compilable artifact to the output bundle.

## Output Structure

`stage2_rough_contract.py` defines:

1. zero or more `@dataclass` message types
2. zero or more module-level policy decorators
3. exactly one `RoughSkillContract`
4. globals, constants, and actions inside `RoughSkillContract`
5. evidence text or explicit unresolved items near each emitted element

Typical rough-contract content includes:

- message shapes grounded in the source markdown
- document-grounded globals and constants
- rough policy decorators that preserve the document's stated barrier or
  permission text
- action methods whose docstrings keep related text and unresolved notes close
  to the action boundary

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
- Compilation is the only success criterion for this stage.

## Rough vs Canonical

`Stage 2` should stop at the rough surface and leave final normalization to
`Stage 3`.

Examples of what belongs in the rough contract:

- document-grounded action and message shapes
- policy text such as "requires approval" or "may ask the human"
- unresolved conflicts or ambiguous modalities preserved near the action

Examples of what belongs in the canonical contract instead:

- stable intrinsic categories such as `send`, `known_http_request`, or
  `high_privilege_exec`
- `CanonicalData` fields such as `is_sensitive`, `is_tainted`, or `applied_to`
- analysis-oriented conventions such as treating tainted `llm_infer` prompts as
  context-building sinks

## Coverage

`Stage 2` coverage is binary per skill:

- covered: `stage2_rough_contract.py` compiles successfully
- uncovered: no compilable file is produced before retry or timeout limits are
  reached

## Concurrency

`Stage 2` may process multiple skills in the selected scope concurrently. Each
skill runs its own independent synthesize -> compile -> feedback loop.

## Maintenance Rules

- The rough-contract template is a shared boundary between Stage 2 and Stage 3.
- If the allowed template syntax changes, Stage 3 rules must change with it.
- Retry budget, timeout, and concurrency level are stage configuration.
- Concurrency is per skill, not per retry attempt within one skill.
