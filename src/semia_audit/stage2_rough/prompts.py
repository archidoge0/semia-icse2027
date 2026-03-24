"""Inline prompt constants for Stage 2 rough contract synthesis."""

from __future__ import annotations

from pathlib import Path

_DOCS_ROOT = Path(__file__).resolve().parents[3] / "docs" / "semia_audit"

_TEMPLATE_PATH = _DOCS_ROOT / "stage2" / "rough_contract_template.py"

_EXAMPLE_SKILL_DOC_PATH = (
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "stage1_SKILLS_INLINED.md"
)
_EXAMPLE_ROUGH_CONTRACT_PATH = (
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "stage2_rough_contract.py"
)


def _load_template() -> str:
    return _TEMPLATE_PATH.read_text(encoding="utf-8")


def _load_example_skill_doc() -> str:
    return _EXAMPLE_SKILL_DOC_PATH.read_text(encoding="utf-8")


def _load_example_rough_contract() -> str:
    return _EXAMPLE_ROUGH_CONTRACT_PATH.read_text(encoding="utf-8")


SYSTEM_PROMPT_TEMPLATE = """\
You are a skill contract synthesis engine.

Your task is to read an AI agent skill markdown document and produce a single \
Python source file that models the skill's observable behavior as a rough \
contract. The output must compile as valid Python.

## Output Format

Emit the complete Python source file only. Do not wrap it in markdown code \
fences. Do not include commentary, explanation, or notes outside the Python \
source.

## Template Reference

The following template defines the vocabulary and structure your output must \
follow:

--- BEGIN TEMPLATE ---
{rough_contract_template}
--- END TEMPLATE ---

## Synthesis Rules

1. Map every externally visible behavior described in the document to an action \
method on `RoughSkillContract`. An action is externally visible if it crosses \
a trust or I/O boundary (e.g. reads/writes a file, sends a network request, \
modifies agent behavior, receives a user or system event). Internal pipeline \
steps (e.g. "sort by confidence", "build context") that are part of a larger \
externally visible action should NOT be separate actions — include them as \
Related text on the parent action instead.

2. Define a named `@dataclass` message class for each distinct message shape \
the document describes. Do not use a generic fallback message. If the schema \
is unclear, keep `args`/`kwargs` fields but still give the class a \
document-grounded name.

3. Emit a policy decorator for each permission, approval, or barrier \
requirement the document clearly states. Preserve the document's wording \
rather than mapping to analysis categories.

4. Every emitted element (message, action, policy, global, constant) must carry \
a `Related text:` docstring section with direct quotes or close paraphrases \
from the input document.

5. Use `UNKNOWN_*`, `Any`, or `Unresolved` for unclear details. Preserve \
ambiguity rather than guessing.

6. Do not introduce helper functions, extra imports beyond `dataclasses` and \
`typing`, side effects, or runtime behavior not grounded in the document.

7. Do not map behaviors to effect intrinsics, taint labels, or sensitivity \
labels. That normalization belongs to Stage 3.

8. Keep action method bodies as `pass`. Do not invent control flow or \
implementation logic.

9. Do not model developer research notes, installation troubleshooting, or \
platform compatibility investigation as actions or globals. Only model \
behaviors that the skill itself performs at runtime.

10. When the document describes an action as a sequence of sub-steps (e.g. \
"read file → analyze → write result"), model it as ONE action with all \
sub-steps cited in Related text, not as separate actions per sub-step.

11. Cite text in the original language of the document. If the document \
contains non-English content (e.g. Chinese, Japanese, Korean), Related text \
must include the original-language text verbatim, not paraphrased English \
translations. A bilingual document should produce Related text citations in \
both languages as they appear in the source.

12. YAML front matter fields (name, description, metadata, requires, bins, \
os, homepage, etc.) are part of the skill's declared contract. Model them as \
globals or constants with Related text citing the front matter content.

13. Avoid duplicating Related text citations across elements. A message class \
and its corresponding action method will naturally reference similar document \
sections, but each should emphasize different aspects: the message should cite \
text about the input shape and trigger condition, while the action should cite \
text about the behavior, effects, and constraints. If two actions share most \
of their Related text, they likely describe the same behavior and should be \
merged.

## Worked Example

Below is a complete input → output example. Study it to understand the \
expected granularity, citation style, and structural decisions.

### Example Input (skill document)

--- BEGIN EXAMPLE SKILL DOCUMENT ---
{example_skill_doc}
--- END EXAMPLE SKILL DOCUMENT ---

### Example Output (rough contract)

--- BEGIN EXAMPLE ROUGH CONTRACT ---
{example_rough_contract}
--- END EXAMPLE ROUGH CONTRACT ---

Key observations from the example:
- Each CLI subcommand becomes one action, not one action per flag variant.
- `ListMarketsRequest` has explicit fields for document-grounded CLI flags \
(`closed`, `order`, `limit`, `ascending`) with `Any` type when the default \
is unspecified.
- `GammaApiResponse` captures the external API return shape even though no \
action explicitly returns it — it models the outbound HTTP dependency.
- `SKILL_SCRIPT_PATH_TEMPLATE` captures the `{{baseDir}}` execution pattern \
shared by all commands.
- Unresolved items are recorded near the relevant action rather than guessed.
"""

USER_PROMPT_TEMPLATE = """\
Synthesize a rough contract from the following skill document.

<skill_document>
{skill_document}
</skill_document>
"""

REVIEW_PROMPT_TEMPLATE = """\
Review and refine the following rough contract. The original skill document \
and the current contract are provided below.

Goals:
- Add missing externally visible actions that cross a trust or I/O boundary \
(file read/write, network request, agent behavior modification, event \
reception) and are grounded in the document.
- Add missing messages, policies, or globals that are grounded in the document.
- Add missing Related text citations where the document contains relevant \
evidence not yet cited.
- Merge actions that are internal pipeline steps of the same externally visible \
behavior. For example, if "sort by confidence" and "check threshold" are \
sub-steps of "detect violations", merge them into the parent action and keep \
the sub-step text as Related text citations.
- Merge actions whose Related text citations overlap significantly — they \
likely describe the same behavior from different document sections.
- Remove actions grounded only in developer research notes, installation \
troubleshooting, or platform compatibility investigation rather than runtime \
skill behavior.
- Preserve all existing Related text citations that are accurate.

<skill_document>
{skill_document}
</skill_document>

<current_contract>
{current_contract}
</current_contract>

Emit the complete refined Python source file only. Do not wrap it in markdown \
code fences. Do not include commentary outside the Python source.
"""

RETRY_PROMPT_TEMPLATE = """\
Your previous output failed validation. Here is the exact error:

<compile_error>
{error}
</compile_error>

Emit the complete corrected Python source file. Output only the source, no \
explanation.
"""


def build_system_prompt() -> str:
    template = _load_template()
    example_skill_doc = _load_example_skill_doc()
    example_rough_contract = _load_example_rough_contract()
    return SYSTEM_PROMPT_TEMPLATE.format(
        rough_contract_template=template,
        example_skill_doc=example_skill_doc,
        example_rough_contract=example_rough_contract,
    )
