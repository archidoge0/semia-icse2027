"""Inline prompt constants for Stage 3 canonical contract synthesis."""

from __future__ import annotations

from pathlib import Path

_TEMPLATE_PATH = (
    Path(__file__).resolve().parents[3]
    / "docs"
    / "semia_audit"
    / "stage3"
    / "canonical_contract_template.py"
)


def _load_template() -> str:
    return _TEMPLATE_PATH.read_text(encoding="utf-8")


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

The following template defines the canonical vocabulary — intrinsics, data \
types, policy decorators, and contract structure — your output must follow:

--- BEGIN TEMPLATE ---
{canonical_contract_template}
--- END TEMPLATE ---

## Synthesis Rules

1. Normalize each rough-contract action into concrete Python code. Use explicit \
statements, branches, and canonical intrinsic calls whenever the rough \
contract supports a stable control-flow or effectful structure.

2. Choose the most specific canonical intrinsic for each effect:
   - `canonical_intrinsic_send` for direct token or value transfers.
   - `canonical_intrinsic_known_contract_call` when the target contract has a \
stable canonical name (e.g. `uniswap`).
   - `canonical_intrinsic_arbitrary_contract_call` otherwise.
   - `canonical_intrinsic_known_http_request` when the remote service has a \
stable canonical name.
   - `canonical_intrinsic_arbitrary_http_request` otherwise.
   - `canonical_intrinsic_high_privilege_exec` or \
`canonical_intrinsic_low_privilege_exec` for command execution.
   - Use `canonical_intrinsic_sensitive_env_read`, `canonical_intrinsic_sensitive_env_write`, `canonical_intrinsic_sensitive_storage_read`, \
`canonical_intrinsic_sensitive_storage_write` for credentials, keys, and secrets; use the \
ordinary variants for non-sensitive data.

3. Use `canonical_intrinsic_llm_infer` only when a sub-step cannot be \
statically lowered. If only part of an action is unresolved, keep the \
resolved parts as concrete Python and isolate only the unresolved step \
behind `canonical_intrinsic_llm_infer`.

4. Wrap returned data in `FunctionReturn(data=CanonicalData(...))`:
   - Set `is_sensitive=True` for credentials, keys, tokens, or PII.
   - Set `is_tainted=True` for data originating from external or \
attacker-controlled sources.
   - Set `applied_to=[...]` to name the actions that are expected to consume \
this data. Keep the list narrow.

5. Convert rough-contract policies into the closest canonical policy decorator. \
When the rough contract describes a policy that applies only under certain \
conditions, capture the condition as a `lambda message: ...` expression in the \
`condition` parameter rather than applying the policy unconditionally. The \
lambda takes the action's message parameter and returns a bool. Read the \
rough-contract policy name, Related text, and Unresolved notes carefully to \
identify conditional triggers. Example: \
`@canonical_policy_human_approval(condition=lambda message: message.to_external)`

6. `canonical_policy_human_ask` must always be called with an explicit \
`question` keyword argument:
       @canonical_policy_human_ask(question="Confirm transfer destination?")

7. When using `canonical_policy_other`, always include a `reason` string \
explaining what policy boundary the document implies:
       @canonical_policy_other(reason="document says requires admin role")

8. Policies must be inferable from the skill markdown or closely related skill \
documentation. Do not encode framework defaults as skill-derived policies.

9. Treat `canonical_intrinsic_llm_infer` as a context-building sink when its \
`prompt` contains tainted input.

10. Do not introduce helper functions, hidden control flow, or side effects not \
grounded in the rough contract.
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

1. Are policy `condition` lambdas faithful to the rough contract's Related text \
and Unresolved notes? Each condition must be `lambda message: <bool expr>` that \
can be evaluated against the action's message. The lambda should express what \
the document actually says, not hallucinate checks the document never describes.

2. Are sensitive values (auth tokens, API keys) read via \
`canonical_intrinsic_sensitive_env_read` and then passed as variables to \
subsequent calls — or are they left as placeholder strings like \
"Bearer <env:...>"? Every sensitive value must flow through a real intrinsic \
read, not a hardcoded placeholder.

3. Are repeated constructions (same KnownHttpTarget, same header dict) factored \
into class-level constants or local variables, or are they duplicated inline \
in every action?

4. Is `canonical_intrinsic_llm_infer` used only when the step genuinely cannot \
be lowered, or is it used as a lazy fallback for steps that could be expressed \
as concrete Python with canonical intrinsics?

5. Does `canonical_policy_other` always carry a `reason` that reflects the \
document's actual text?

6. Are the Unresolved notes in action docstrings faithful to what the document \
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
    return SYSTEM_PROMPT_TEMPLATE.format(canonical_contract_template=template)
