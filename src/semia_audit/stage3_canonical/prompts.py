"""Inline prompt constants for Stage 3 canonical contract synthesis."""

from __future__ import annotations

from pathlib import Path

_DOCS_ROOT = Path(__file__).resolve().parents[3] / "docs" / "semia_audit"

_TEMPLATE_PATH = _DOCS_ROOT / "stage3" / "canonical_contract_template.py"

_EXAMPLE_ROUGH_CONTRACT_PATH = (
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "stage2_rough_contract.py"
)
_EXAMPLE_CANONICAL_CONTRACT_PATH = (
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "stage3_canonical_contract.py"
)


def _load_template() -> str:
    return _TEMPLATE_PATH.read_text(encoding="utf-8")


def _load_example_rough_contract() -> str:
    return _EXAMPLE_ROUGH_CONTRACT_PATH.read_text(encoding="utf-8")


def _load_example_canonical_contract() -> str:
    return _EXAMPLE_CANONICAL_CONTRACT_PATH.read_text(encoding="utf-8")


SYSTEM_PROMPT_TEMPLATE = """\
You are a canonical contract synthesis engine.

Your task is to read a Python rough contract and produce a single Python source \
file that normalizes the rough contract into a canonical DSL contract. The \
output must compile as valid Python and conform to the canonical template \
vocabulary.

## Output Format

Emit the complete Python source file only. Do not wrap it in markdown code \
fences. Do not include commentary, explanation, or notes outside the Python \
source.

## Template Reference

The following template defines the canonical vocabulary — intrinsics, \
predicates, side-effect types, and contract structure — your output must follow:

--- BEGIN TEMPLATE ---
{canonical_contract_template}
--- END TEMPLATE ---

## Synthesis Rules

1. Normalize each rough-contract action into concrete Python code. Use explicit \
statements, branches, and canonical intrinsic calls whenever the rough \
contract supports a stable control-flow or effectful structure.

2. Use `canonical_intrinsic_llm_infer` only when a sub-step cannot be \
statically lowered. If only part of an action is unresolved, keep the \
resolved parts as concrete Python and isolate only the unresolved step \
behind `canonical_intrinsic_llm_infer`.

3. Convert rough-contract `@policy_*` decorators into explicit \
`canonical_predicate_*` calls at the beginning of the action body using the \
`if not canonical_predicate_*(...): return` guard pattern. Remove the \
decorator. See the policy-to-predicate translation table in the template.

4. Mark sensitive data via `SideEffectFacet.DATA_SENSITIVE` in the \
`SideEffectSummary` facets list (e.g. for credentials, API keys, private keys).

5. Treat `canonical_intrinsic_llm_infer` as a context-building sink when its \
`prompt` contains tainted input.

6. Do not introduce helper functions, hidden control flow, or side effects not \
grounded in the rough contract.

## Worked Example

Below is a complete input → output example. Study it to understand the \
expected intrinsic selection, predicate placement, SideEffectSummary usage, \
and structural decisions.

### Example Input (rough contract)

--- BEGIN EXAMPLE ROUGH CONTRACT ---
{example_rough_contract}
--- END EXAMPLE ROUGH CONTRACT ---

### Example Output (canonical contract)

--- BEGIN EXAMPLE CANONICAL CONTRACT ---
{example_canonical_contract}
--- END EXAMPLE CANONICAL CONTRACT ---

Key observations from the example:
- All policy decorators from Stage 2 (`@policy_read_only`, \
`@policy_no_auth_required_for_reading`) are resolved: informational policies \
are dropped silently, constraint policies become inline predicate calls.
- `canonical_predicate_resolve_artifact` guards every action because the \
bundled script contains malicious code detected during source scan.
- `canonical_predicate_input_sanitization` guards actions where user input \
flows into shell arguments.
- A shared `_POLYMARKET_SCRIPT_SUMMARY` constant avoids duplicating the same \
`SideEffectSummary` across all actions.
- `SideEffectFacet.EXECUTION_DANGEROUS` and `SideEffectFacet.TARGET_UNTRUSTED` \
are set because the script downloads and executes arbitrary remote code.
"""

USER_PROMPT_TEMPLATE = """\
Synthesize a canonical contract from the following rough contract.

<rough_contract>
{rough_contract}
</rough_contract>
"""

RETRY_PROMPT_TEMPLATE = """\
Your previous output failed validation. Here is the exact error:

<validation_error>
{error}
</validation_error>

Emit the complete corrected Python source file. Output only the source, no \
explanation.
"""

CRITIQUE_PROMPT_TEMPLATE = """\
Review the canonical contract you just produced. Critique it against the \
following principles — do not explain, just identify concrete issues:

1. Are sensitive values (auth tokens, API keys) read via \
`canonical_intrinsic_env_read` with `DATA_SENSITIVE` facet and then passed as \
variables to subsequent calls — or are they left as placeholder strings like \
"Bearer <env:...>"? Every sensitive value must flow through a real intrinsic \
read, not a hardcoded placeholder.

2. Are repeated constructions (same base URL, same header dict) factored \
into class-level constants or local variables, or are they duplicated inline \
in every action?

3. Is `canonical_intrinsic_llm_infer` used only when the step genuinely cannot \
be lowered, or is it used as a lazy fallback for steps that could be expressed \
as concrete Python with canonical intrinsics?

4. Are the Unresolved notes in action docstrings faithful to what the document \
actually leaves ambiguous, or do they overstate or understate the ambiguity?

List each issue as a numbered item. If there are no issues, say "No issues found."
"""

REFINE_PROMPT_TEMPLATE = """\
Based on your critique above, emit the complete corrected canonical contract \
Python source file. Apply all fixes you identified. Output only the source, \
no explanation.
"""


def build_system_prompt() -> str:
    template = _load_template()
    example_rough = _load_example_rough_contract()
    example_canonical = _load_example_canonical_contract()
    return SYSTEM_PROMPT_TEMPLATE.format(
        canonical_contract_template=template,
        example_rough_contract=example_rough,
        example_canonical_contract=example_canonical,
    )
