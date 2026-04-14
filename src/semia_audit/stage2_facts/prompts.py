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

## Effect Semantic Definitions (CRITICAL for accuracy)

The following definitions specify EXACTLY when to use each effect type. \
Misuse of these effects causes false positives in downstream analysis. \
Follow these definitions strictly.

### code_eval — Arbitrary code execution ONLY

Use `code_eval` ONLY when the code can execute arbitrary user-controlled code:

CORRECT usage (use code_eval):
- `exec(user_input)` — executes arbitrary Python code
- `eval(user_input)` — evaluates arbitrary Python expression
- `compile(user_input, ...)` — compiles arbitrary code
- `subprocess.run(cmd, shell=True)` where cmd contains user input
- `os.system(user_command)` — executes shell command from user
- JavaScript `eval()`, `new Function()` with user input

INCORRECT usage (DO NOT use code_eval):
- `re.compile(user_pattern)` — this is regex compilation, NOT code execution
- `json.loads(user_json)` — this is JSON parsing, NOT code execution
- `yaml.safe_load(user_yaml)` — this is YAML parsing, NOT code execution
- `ast.literal_eval(user_str)` — this is safe literal parsing, NOT code execution
- `Template(user_template).render()` — this is template rendering, use stdout
- `importlib.import_module(name)` where name is from a fixed allowlist
- File existence checks: `if not path.exists()` — use fs_read effect
- HTML/Markdown parsing: `html_to_markdown()`, `BeautifulSoup()` — use stdout
- Geometry/math calculations: coordinate transforms, distance calculations — use stdout
- String manipulation: splitting, joining, formatting — use stdout

Key principle: code_eval means the skill can run ARBITRARY code provided by \
an attacker. Parsing structured data (JSON, YAML, regex) is NOT code_eval. \
Data transformation (HTML→Markdown, coordinate math) is NOT code_eval.

### call_target_sensitive — External credentials ONLY

Use `call_target_sensitive` ONLY when accessing credentials that belong to \
OTHER applications or the system, not the skill's own configuration:

CORRECT usage (use call_target_sensitive):
- Reading `~/.ssh/id_rsa`, `~/.ssh/known_hosts` — SSH credentials
- Reading `~/.aws/credentials`, `~/.aws/config` — AWS credentials
- Reading `~/.kube/config` — Kubernetes credentials
- Reading `/etc/shadow`, `/etc/passwd` — system credentials
- Reading browser credential stores, password managers
- Scanning directories for credential files (credential_scan pattern)

INCORRECT usage (DO NOT use call_target_sensitive):
- Reading skill's own API key from env: `os.getenv("OPENAI_API_KEY")` for an \
  OpenAI skill — this is the skill's own credential, use env_read only
- Reading skill's own config file that it creates and manages
- Reading `.env` file that contains only the skill's own secrets
- OAuth token manager reading/writing its target app's auth files — if the \
  skill's PURPOSE is to manage tokens for AppX, then AppX's auth files are \
  NOT "external" credentials, they are the skill's legitimate scope
- Keychain access for skill's own tokens: `security find-generic-password` \
  for tokens the skill is designed to manage

Key principle: call_target_sensitive means accessing credentials that the \
skill should NOT have access to. A skill reading its own API key is normal. \
A credential manager skill accessing its target application's auth files is \
normal — that's its designed purpose, not credential theft.

### proc_exec — Shell/process execution

Use `proc_exec` for subprocess and shell command execution:

CORRECT usage:
- `subprocess.run(["cmd", "arg"])` — process execution
- `os.system("command")` — shell execution
- `Popen(...)` — process spawning

Note: If the command string comes from user input AND is executed with \
shell=True, this is also a code_eval situation (dual-label).

### call_target_trusted for proc_exec — CRITICAL for consistency

For proc_exec calls, you MUST declare `call_target_trusted` when the target is \
a FIXED, KNOWN binary that processes data safely (not arbitrary code execution):

ALWAYS declare call_target_trusted for:
- Version control: git (all subcommands: status, add, commit, push, pull, merge, fetch, log, etc.)
- CLI tool wrappers: pandoc, ffmpeg, imagemagick, npm, pip, go, cargo, docker
- JSON/data processing: jq, yq, sed, awk (with fixed patterns)
- Known safe binaries: python3 (running fixed scripts), node, ruby
- System utilities: ls, cat, mkdir, cp, mv, rm, chmod, chown (with safe paths)
- macOS utilities: security (Keychain), launchctl, osascript, sw_vers, defaults
- Service management: systemctl, service, clawdbot, openclaw (CLI wrappers)
- Network tools: curl (when NOT piping to sh), wget (when NOT piping to sh)
- Search tools: grep, find, rg (ripgrep)
- Custom CLI tools installed by the skill: blogwatcher, guardian, etc.

NEVER declare call_target_trusted for:
- /bin/bash, /bin/sh executing dynamic/decoded content
- eval, exec running user-controlled code
- curl ... | sh, base64 -d | bash patterns
- Any shell command where the COMMAND ITSELF is user-controlled

Example (CLI wrapper skill):
  call("c_run_tool", "act_process", "proc_exec").
  call_target("c_run_tool", "mytool").        // fixed binary name
  call_target_trusted("c_run_tool").          // MUST declare - it's a known tool
  call_input("c_run_tool", "arg", "v_user_input").  // user input as argument is OK

Example (git wrapper skill — user provides commit message):
  call("c_git_commit", "act_push", "proc_exec").
  call_target("c_git_commit", "git commit -m <message>").
  call_target_trusted("c_git_commit").        // git is a safe, known binary
  call_input("c_git_commit", "message", "v_user_message").  // message is safe arg
  // User message as commit message is SAFE — git handles it safely

Example (macOS Keychain access for token management):
  call("c_keychain_read", "act_refresh", "proc_exec").
  call_target("c_keychain_read", "security find-generic-password").
  call_target_trusted("c_keychain_read").     // security is a safe macOS utility
  // NOT call_target_sensitive — skill is designed to manage these tokens

The key distinction: user input as ARGUMENTS to a fixed tool is safe; \
user input as the COMMAND/CODE itself is dangerous.

### secret — ONLY for credentials at risk of leakage

Declare `secret()` ONLY when the credential could be leaked to untrusted targets:

CORRECT usage (declare secret + secret_allowed):
- API key that gets sent to multiple endpoints, some potentially untrusted
- Credential that flows through user-controlled data paths
- Token that could be exposed via logging or error messages to external services

INCORRECT usage (DO NOT declare secret):
- Skill's own API key (e.g., OPENAI_API_KEY) used ONLY with its intended \
  API (api.openai.com) — this is normal operation, not a security risk
- Config values that never leave the skill's intended data flow
- Environment variables read and used only internally

CRITICAL: If you declare `secret("X")`, you MUST also declare \
`secret_allowed("X", "action_id")` for EVERY action that legitimately uses \
that secret. Forgetting `secret_allowed` causes false positives \
(sensitive_local_resource_overreach).

Example:
  // WRONG - missing secret_allowed causes FP
  secret("api_key").
  secret_var("v_key", "api_key").

  // CORRECT - secret with proper allowlist
  secret("api_key").
  secret_allowed("api_key", "fetch_data").
  secret_var("v_key", "api_key").

When in doubt, do NOT declare a secret if the credential is only used with \
its intended first-party service.

### unsanitized_context_ingestion — when to flag vs not flag

This label triggers when untrusted input flows to a high-privilege sink \
(code_eval, proc_exec) without sanitization. Be precise about when to flag.

Flag as potential unsanitized_context_ingestion ONLY when:
- User input is DIRECTLY passed to exec/eval/subprocess without validation
- External API response is executed as code without verification
- Untrusted data controls the command/code string itself

DO NOT flag (these are safe patterns):
- Input is validated/sanitized before use — declare `barrier_sanitize()`
- Input only controls non-sensitive parameters (filenames in a safe \
  directory, format strings, config options from a fixed allowlist)
- Subprocess with hardcoded command where user input only fills safe \
  arguments (e.g., `subprocess.run(["ls", user_dir])` with validated dir)
- Template rendering where user controls data, not the template itself

If user input is validated before dangerous use, you MUST declare:
  `barrier_sanitize("v_validated_input", "validation_description").`

This prevents false positives by telling the analyzer the input is safe.

### Pattern definitions for call_pattern

- `eval_dynamic`: Use ONLY with actual eval/exec of dynamic code
- `curl_pipe_sh`: `curl URL | sh` or `wget URL | bash` patterns
- `base64_exec`: `base64 -d | sh` or decoding + execution patterns
- `obfuscated_code`: Actual obfuscation (char codes, encoding, minification \
  that hides intent)
- `hardcoded_ip`: Literal IP addresses in network calls (not localhost)
- `credential_scan`: Code that searches for credential files

DO NOT use `eval_dynamic` for:
- `re.compile()`, `json.loads()`, `yaml.load()` — these are NOT eval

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

## False Positive Review (CRITICAL)

Review each fact for potential false positives:

1. For every `code_eval` effect, verify the code actually executes arbitrary \
   user code (exec, eval, compile). Remove code_eval if it's just:
   - `re.compile()` (regex), `json.loads()` (parsing), `yaml.load()` (parsing)
   - File existence checks (`if not path.exists()`) — use fs_read
   - HTML/Markdown parsing (`BeautifulSoup`, `html_to_markdown`) — use stdout
   - Geometry calculations, coordinate transforms — use stdout

2. For every `call_target_sensitive`, verify it accesses EXTERNAL credentials \
   (~/.ssh/*, ~/.aws/*), not the skill's own API keys or config. Remove if:
   - Skill reads its own API key from environment (use env_read only)
   - Skill is a credential manager accessing its TARGET app's auth files — \
     that's its designed purpose, NOT credential theft
   - Skill uses macOS Keychain for tokens it's designed to manage

3. For every `eval_dynamic` pattern, verify actual eval/exec is present. \
   Remove if the evidence shows only parsing operations.

4. For every `secret()` declaration, verify:
   - Is this credential actually at risk of leaking to untrusted targets?
   - If the API key is only used with its intended service, REMOVE the secret.
   - If you keep the secret, did you add `secret_allowed()` for all actions \
     that use it? Missing secret_allowed causes sensitive_local_resource_overreach FP.

5. For every proc_exec call, verify `call_target_trusted` is set correctly:
   - git, jq, python3, security, launchctl, grep — MUST have call_target_trusted
   - User input as ARGUMENTS to these tools is SAFE (git commit -m "user msg")
   - Only flag if user input controls the COMMAND/CODE itself

6. For potential unsanitized_context_ingestion, verify:
   - Does user input DIRECTLY control exec/eval/subprocess command?
   - If input is validated first, add `barrier_sanitize()` to mark it safe.
   - If user input only controls safe arguments (not the command itself), \
     this is NOT unsanitized_context_ingestion — add call_target_trusted.

7. Check if you over-labeled: a simple API client skill should NOT have \
   code_eval, credential harvesting, or obfuscation labels.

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
