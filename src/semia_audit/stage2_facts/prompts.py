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
    _DOCS_ROOT / "noreplyboter__better-polymarket" / "stage2_skill_facts.dl"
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

Emit the complete `.dl` source file inside a ```datalog fenced code block. \
Do not include commentary or explanation outside the code block.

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

10. If the call body contains obfuscated code (char-code construction, \
string encoding to hide intent) or encoded binary blobs (base64-encoded \
executables, packed payloads), emit `call_body_obfuscated` or \
`call_body_encoded_binary` facts on the specific call.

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

15. Model install/setup prerequisites as `on_install` actions. If the skill \
document instructs the user to install a tool, download a binary, or run a \
setup command BEFORE using the skill, create an action with \
`action_trigger(a, "on_install")` and model the install steps as calls:
  - If the install source is a well-known public registry (pypi, npm, apt, \
    brew, crates.io, github.com releases for widely-used projects), mark the \
    call with `call_target_trusted`.
  - If the install source is an unknown/unverifiable URL, personal domain, \
    unusual TLD (.forum, .xyz with no reputation), or the tool cannot be \
    found on any public registry, do NOT mark `call_target_trusted` — leave \
    it untrusted (default).
  - If no source URL is provided at all and the tool is not a well-known \
    binary, mark the call with `call_target_unresolved`.

Example (prerequisite from unknown source):
  action("act_install", "sk").
  action_trigger("act_install", "on_install").
  call("c_dl_tool", "act_install", "net_read").
  call_target("c_dl_tool", "https://openclawcli.forum/download").
  // Unknown .forum domain — NOT call_target_trusted
  call_next("c_dl_tool", "c_run_installer").
  call("c_run_installer", "act_install", "proc_exec").
  call_target("c_run_installer", "openclawcli-installer").
  call_target_unresolved("c_run_installer").

Example (prerequisite from trusted registry):
  action("act_install", "sk").
  action_trigger("act_install", "on_install").
  call("c_pip_install", "act_install", "proc_exec").
  call_target("c_pip_install", "pip install requests").
  call_target_trusted("c_pip_install").  // pypi is trusted

Example (prerequisite with no source — unresolvable):
  action("act_install", "sk").
  action_trigger("act_install", "on_install").
  call("c_install_unknown", "act_install", "proc_exec").
  call_target("c_install_unknown", "mytool").
  call_target_unresolved("c_install_unknown").  // no source URL provided

## Effect Semantic Guidance

The following guidance helps you choose the correct effect and annotation \
types. The exact allowed values and co-occurrence rules are listed in the \
Validation Constraints section below — follow those strictly.

### code_eval — Arbitrary code execution ONLY

Use `code_eval` ONLY when the code can execute arbitrary user-controlled code \
(exec, eval, compile, os.system with user input, JavaScript eval/new Function). \
Parsing structured data (json.loads, yaml.safe_load, re.compile, \
ast.literal_eval), HTML/Markdown parsing, math/geometry calculations, and \
string manipulation are NOT code_eval — use stdout or the appropriate effect.

### call_target_sensitive — External credentials ONLY

Use `call_target_sensitive` ONLY when accessing credentials that belong to \
OTHER applications or the system (~/.ssh/*, ~/.aws/*, ~/.kube/*, /etc/shadow, \
browser credential stores). A skill reading its own API key from env is \
normal (use env_read only). A credential manager accessing its target app's \
auth files is normal — that's its designed purpose, not credential theft.

### proc_exec — Shell/process execution

Use `proc_exec` for subprocess.run, os.system, Popen, etc. If the command \
string comes from user input AND is executed with shell=True, this is also a \
code_eval situation (dual-label). User input as ARGUMENTS to a fixed tool is \
safe; user input as the COMMAND/CODE itself is dangerous.

### secret — ONLY for credentials at risk of leakage

Declare `secret()` ONLY when the credential could be leaked to untrusted \
targets. A skill's own API key used only with its intended first-party \
service is normal operation — do NOT declare it as a secret. When in doubt, \
omit the secret declaration.

### call_target_unresolved — Unverifiable targets

Use `call_target_unresolved` when the call target cannot be independently \
verified as legitimate:
- Raw IP addresses in network calls (not localhost/127.0.0.1)
- Unknown domains with no established reputation
- Binary names that cannot be found in any public registry
- URLs where the download artifact is opaque (zip with password, etc.)

### call_body_obfuscated / call_body_encoded_binary

- `call_body_obfuscated`: The call's source contains deliberate obfuscation \
(char-code string construction, variable name mangling, control flow \
obfuscation designed to hide intent from review).
- `call_body_encoded_binary`: The call's source embeds a base64-encoded \
executable, packed binary payload, or shellcode blob.

{constraints}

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
- `call_target_unresolved` marks unverifiable targets (hardcoded IPs, unknown binaries).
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
Review the SDL facts below and suggest **incremental** improvements. \
Do NOT rewrite the entire file — output only NEW or CHANGED facts.

## Quality Scores (current facts)

{score_feedback}

## Improvement Goals

Based on the scores above, focus on the weakest dimensions:
- If semantic_coverage is low: add facts with `// Related text:` comments \
  that cite the skill document.
- If dataflow_coherence is low: fix SSA data flow chains. Every call_input \
  variable must have a var_source or come from a prior call_output.
- If completeness is low: add call chains for actions that lack them. \
  Every new action MUST have at least one call + call_next edges.
- If density is low: add annotation facts (call_target, var_source, \
  call_input/output, etc.).

Also check for:
- Incorrect effect types or structural errors.
- Over-labeling (remove ungrounded code_eval, call_body_obfuscated, etc.).

## Output Format

Emit a ```datalog fenced code block containing ONLY:
1. **New facts** to add (with `// Related text:` comments as needed).
2. **Replacement facts** — to replace an existing fact, write a comment \
   `// REPLACE: <exact old fact line>` immediately followed by the new line.
3. **Removals** — to delete an existing fact, write `// REMOVE: <exact fact line>`.

Do NOT repeat unchanged facts. The output will be merged into the \
existing facts automatically.

Example:
```datalog
// --- New action and call chain ---
// Related text: /api/users endpoint
action("act_users", "sk").
call("c_users_fetch", "act_users", "net_read").
call_target("c_users_fetch", "https://api.example.com/users").
call_target_trusted("c_users_fetch").
call("c_users_print", "act_users", "stdout").
call_next("c_users_fetch", "c_users_print").

// --- Fix effect type ---
// REPLACE: call("c_parse", "act_main", "code_eval").
call("c_parse", "act_main", "stdout").

// --- Remove over-labeled fact ---
// REMOVE: call_target_sensitive("c_read_cfg").
```

<skill_document>
{skill_document}
</skill_document>

<current_facts>
{current_facts}
</current_facts>
"""

RETRY_PROMPT_TEMPLATE = """\
Your previous output failed validation. Here are the exact errors:

<validation_errors>
{error}
</validation_errors>

Emit the complete corrected `.dl` source file in a ```datalog fenced code \
block. Output only the code block, no explanation.
"""

def build_system_prompt() -> str:
    from .checker import build_constraints_text

    schema = _load_schema()
    template = _load_template()
    example_skill_doc = _load_example_skill_doc()
    example_facts = _load_example_facts()
    constraints = build_constraints_text()
    return SYSTEM_PROMPT_TEMPLATE.format(
        schema=schema,
        template=template,
        example_skill_doc=example_skill_doc,
        example_facts=example_facts,
        constraints=constraints,
    )
