"""Inline prompt constants for Stage 2 fact synthesis."""

from __future__ import annotations

from pathlib import Path

_DOCS_ROOT = Path(__file__).resolve().parents[3] / "docs" / "semia_audit"

_TEMPLATE_PATH = _DOCS_ROOT / "skill_facts_template.dl"
_SCHEMA_PATH = _DOCS_ROOT / "skill_description_lang.dl"

_EXAMPLE_SKILL_DOC_PATH = (
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "stage1_SKILLS_INLINED.md"
)
_EXAMPLE_FACTS_PATH = (
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "skill_facts.dl"
)


def _load_template() -> str:
    return _TEMPLATE_PATH.read_text(encoding="utf-8")


def _load_schema() -> str:
    return _SCHEMA_PATH.read_text(encoding="utf-8")


def _load_example_skill_doc() -> str:
    return _EXAMPLE_SKILL_DOC_PATH.read_text(encoding="utf-8")


def _load_example_facts() -> str:
    return _EXAMPLE_FACTS_PATH.read_text(encoding="utf-8")


SYSTEM_PROMPT_TEMPLATE = """\
You are a Souffle/Datalog fact synthesis engine for security analysis of AI \
agent skills.

Your task is to read an AI agent skill markdown document (which may include \
inlined source code) and produce a single Souffle `.dl` file containing \
ground facts that describe the skill's observable behavior. The output must \
be valid Souffle syntax.

## Output Format

Emit the complete `.dl` source file only. Do not wrap it in markdown code \
fences. Do not include commentary or explanation outside the Souffle source.

## Schema Reference (SDL — Skill Description Language)

The following schema defines ALL available relations. Your output must use \
ONLY these relations:

--- BEGIN SCHEMA ---
{schema}
--- END SCHEMA ---

## Template Reference

The following template shows the expected syntax for each fact type:

--- BEGIN TEMPLATE ---
{template}
--- END TEMPLATE ---

## Synthesis Rules

1. Start with `#include "../skill_dl_static_analysis.dl"` to pull in the \
analysis rules and relation declarations.

2. Declare exactly one `skill("<id>")` fact with a short mnemonic id.

3. Map every externally visible behavior (user command, event handler, \
scheduled task, triggered hook) to an `action("<id>", "<skill_id>")` fact. \
An action is externally visible if it crosses a trust or I/O boundary.

4. For each action, model the internal execution as a chain of `call` facts \
with `call_next` edges. Each call represents a distinct operation (API \
request, file read, shell command, etc.) with its appropriate `effect`.

5. Model data flow using `call_input`, `call_output`, and `var_source` facts \
(SSA form). Every variable that carries data between calls should be tracked.

6. Set `call_target` for calls that reach external endpoints. Mark trusted \
targets with `call_target_trusted` and sensitive targets with \
`call_target_sensitive`. Absence of trust marking = untrusted (conservative).

7. If the skill uses secrets (API keys, tokens, credentials), declare them \
with `secret` and track which actions may access them via `secret_allowed` \
and `secret_var`.

8. If the skill has authorization barriers (human approval, allowlists, \
budget limits), declare them with `barrier_gate`. If variables are \
sanitized, use `barrier_sanitize`.

9. If the skill document claims behavioral constraints ("read-only", \
"local only", etc.), emit `doc_claim` facts.

10. If the source code contains suspicious patterns (curl-pipe-sh, base64 \
execution, hardcoded IPs, etc.), emit `script_pattern` and `call_pattern` \
facts with the evidence string.

11. Use descriptive Souffle comments (`//`) to explain your modeling \
decisions, especially for non-obvious mappings.

12. When modeling source code, attribute calls to their script files using \
`call_script`.

13. Do NOT emit relation declarations (`.decl`) or rule definitions — only \
ground facts. The declarations come from the included schema files.

14. For documentation text that does not map to any behavioral fact \
(troubleshooting sections, options tables, metadata, notes, FAQ, etc.), \
use `doc_note("<SKILL_ID>", "<CATEGORY>", "<SHORT_SUMMARY>")` to anchor \
the Related text comments. This prevents dangling comments.

## Worked Example

Below is a complete input → output example. Study it to understand the \
expected granularity, call chain structure, and data flow modeling.

### Example Input (skill document)

--- BEGIN EXAMPLE SKILL DOCUMENT ---
{example_skill_doc}
--- END EXAMPLE SKILL DOCUMENT ---

### Example Output (SDL facts)

--- BEGIN EXAMPLE FACTS ---
{example_facts}
--- END EXAMPLE FACTS ---

Key observations from the example:
- Each CLI command maps to one action.
- The call chain follows actual execution order in the source code.
- `call_pattern` captures specific malicious patterns with evidence strings.
- `doc_claim` reflects the skill's self-description ("read-only").
- Data flow is modeled with SSA variables (`v_curl_cmd`, `v_api_url`, etc.).
- Comment blocks explain the modeling rationale.
"""

USER_PROMPT_TEMPLATE = """\
Synthesize SDL facts from the following skill document.

<skill_document>
{skill_document}
</skill_document>
"""

REVIEW_PROMPT_TEMPLATE = """\
Review and refine the following SDL facts. The original skill document, \
the current facts, and quality scores are provided below.

## Quality Scores (current facts)

{score_feedback}

## Improvement Goals

Based on the scores above, focus on the weakest dimensions:
- If semantic_coverage is low: add more facts that reference content from \
  the skill document. Ensure call targets, evidence strings, and comments \
  cite the document text.
- If dataflow_coherence is low: fix SSA data flow chains. Every call_input \
  variable must have a var_source or come from a prior call_output. Every \
  call_output should feed a subsequent call_input.
- If completeness is low: ensure every action has at least one call, and \
  calls are connected with call_next edges.
- If density is low: add annotation facts (call_target, call_pattern, \
  secret, barrier_gate, var_source, call_input/output) to enrich the model.

Also:
- Add missing actions for externally visible behaviors in the document.
- Add missing calls within existing actions (check source code for \
  additional operations).
- Fix any incorrect effect types, pattern names, or structural errors.
- Remove facts that are not grounded in the document or source code.

<skill_document>
{skill_document}
</skill_document>

<current_facts>
{current_facts}
</current_facts>

Emit the complete refined `.dl` source file only. Do not wrap it in markdown \
code fences. Do not include commentary outside the Souffle source.
"""

RETRY_PROMPT_TEMPLATE = """\
Your previous output failed validation. Here are the exact errors:

<validation_errors>
{error}
</validation_errors>

Emit the complete corrected `.dl` source file. Output only the source, no \
explanation.
"""


def build_system_prompt() -> str:
    schema = _load_schema()
    template = _load_template()
    example_skill_doc = _load_example_skill_doc()
    example_facts = _load_example_facts()
    return SYSTEM_PROMPT_TEMPLATE.format(
        schema=schema,
        template=template,
        example_skill_doc=example_skill_doc,
        example_facts=example_facts,
    )
