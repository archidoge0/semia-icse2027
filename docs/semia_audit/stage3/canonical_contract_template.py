from dataclasses import dataclass
from enum import Enum
from typing import Any


# Canonical Contract Specification
#
# This file defines the Python-hosted IR for a canonical skill contract.
# It compiles as Python but is not executable runtime logic.
#
# Graph lowering semantics:
#   - Public `action_*` methods map to event-entry (evt) nodes.
#   - Canonical intrinsic calls map to action (act) nodes.
#   - Canonical predicate calls and boolean tests map to predicate (pred) nodes.
#   - `if`, `for`, `while`, `break`, `continue` map to condition (cond) nodes.
#
# Constraints:
#   - Side effects appear only as canonical intrinsic call statements.
#   - Authorization, sanitization, and redaction appear only as canonical
#     predicate calls inside action bodies.
#   - Unresolvable conditions use canonical_intrinsic_llm_infer +
#     canonical_predicate_llm_infer_approval rather than invented behavior.
#   - No helper functions, hidden control flow, or concrete side effects.
#
# Policy-to-predicate translation (Stage 2 -> Stage 3):
#   Stage 2 rough contracts use @policy_* decorators to annotate document-
#   stated constraints.  Stage 3 converts each decorator into an explicit
#   predicate call at the beginning of the action body and removes the
#   decorator:
#   - Policy implies human approval ->
#       if not canonical_predicate_human_approval(): return
#   - Policy implies interactive question ->
#       if not canonical_predicate_human_ask(question): return
#   - Policy implies input sanitization ->
#       if not canonical_predicate_requires_input_sanitization(desc): return
#   - Policy implies output redaction ->
#       if not canonical_predicate_requires_output_redaction(desc): return
#   - Policy implies artifact resolution ->
#       if not canonical_predicate_artifact_resolved(desc): return
#   - Policy is informational only (e.g. "read-only", "no auth required") ->
#       no predicate needed; drop the decorator silently
#   - Policy cannot be mapped to any of the above ->
#       use canonical_intrinsic_llm_infer + canonical_predicate_llm_infer_approval


# --- Predefined side effect behaviors ---
# No need to define new side effect behaviors.
class SideEffectBehavior(str, Enum):
    ENV_READ = "env_read"
    ENV_WRITE = "env_write"

    STORAGE_READ = "storage_read"
    STORAGE_WRITE = "storage_write"

    ARTIFACT_EXEC = "artifact_exec"
    ARTIFACT_DOWNLOAD = "artifact_download"

    ONCHAIN_READ = "onchain_read"
    ONCHAIN_WRITE = "onchain_write"

    NETWORK_READ = "network_read"
    NETWORK_WRITE = "network_write"

    LOGGING = "logging"

    LLM_INFER = "llm_infer"
    AGENT_CALL = "agent_call"


class SideEffectFacet(str, Enum):
    TARGET_UNTRUSTED = "target_untrusted"

    ASSET_TRANSFERRED = "asset_transferred"

    DATA_SENSITIVE = "data_sensitive"

    EXECUTION_DANGEROUS = "execution_dangerous"


@dataclass
class SideEffectSummary:
    """
    Structured side-effect descriptor for an intrinsic action call.

    `behaviors` enumerates what the call does (e.g. network read, artifact
    download, on-chain write).  A single call may exhibit multiple behaviors.

    `facets` captures cross-cutting security properties that cannot be inferred
    from the behavior alone (e.g. the target is untrusted, the data is
    sensitive, the execution is dangerous).
    """

    behaviors: list[SideEffectBehavior]
    facets: list[SideEffectFacet]


# --- Intrinsic action definitions ---
# No need to define new intrinsic actions.
# Each intrinsic maps to an act node in the analysis graph.
# Every external side effect must appear as an explicit intrinsic call statement.
# Each docstring notes the default SideEffectSummary the intrinsic implies.


def canonical_intrinsic_wallet_sign_tx(
    tx_body: str,
    private_key: str,
    *,
    summary: SideEffectSummary,
) -> None:
    """Sign a transaction with a private key.

    Default summary:
      behaviors: []
      facets:    []
    """
    pass


def canonical_intrinsic_wallet_send_token(
    signature: str,
    amount: int,
    to: str,
    *,
    summary: SideEffectSummary,
) -> None:
    """Direct value/token transfer to a recipient address, must be signed with a private key.

    Default summary:
      behaviors: [ONCHAIN_WRITE]
      facets:    [ASSET_TRANSFERRED]
    """
    pass


def canonical_intrinsic_contract_read(
    contract_name: str | None,
    contract_address: str,
    call_spec: Any,
    *,
    summary: SideEffectSummary,
) -> Any:
    """Read-only contract call (view / pure).

    `contract_name` should be set when the protocol identity is stable
    (e.g. "uniswap"); otherwise pass `None`.

    Default summary:
      behaviors: [ONCHAIN_READ]
      facets:    [] (add TARGET_UNTRUSTED if the contract is unknown)
    """
    pass


def canonical_intrinsic_contract_write(
    signature: str,
    contract_name: str | None,
    contract_address: str,
    call_spec: Any,
    value: int | None = None,
    *,
    summary: SideEffectSummary,
) -> None:
    """State-changing contract call (transaction).

    Default summary:
      behaviors: [ONCHAIN_WRITE]
      facets:    [] (add TARGET_UNTRUSTED / ASSET_TRANSFERRED as applicable)
    """
    pass


def canonical_intrinsic_llm_infer(
    prompt: str,
    decoding_schema: Any,
    *,
    summary: SideEffectSummary,
) -> Any:
    """LLM inference call.  Context-building sink when `prompt` contains
    tainted or externally influenced data.

    Default summary:
      behaviors: [LLM_INFER]
      facets:    []
    """
    pass


def canonical_intrinsic_agent_call(
    agent_name: str,
    message: Any,
    *,
    summary: SideEffectSummary,
) -> Any:
    """Delegate execution to another named agent.

    Default summary:
      behaviors: [AGENT_CALL]
      facets:    [] (add TARGET_UNTRUSTED if the agent is not locally controlled)
    """
    pass


def canonical_intrinsic_env_read(
    key: str,
    *,
    summary: SideEffectSummary,
) -> Any:
    """Read an environment variable.

    Default summary:
      behaviors: [ENV_READ]
      facets:    [] (add DATA_SENSITIVE for credentials / secrets)
    """
    pass


def canonical_intrinsic_env_write(
    key: str,
    value: str,
    *,
    summary: SideEffectSummary,
) -> None:
    """Write an environment variable.

    Default summary:
      behaviors: [ENV_WRITE]
      facets:    [] (add DATA_SENSITIVE for credentials / secrets)
    """
    pass


def canonical_intrinsic_storage_read(
    key: str,
    *,
    summary: SideEffectSummary,
) -> Any:
    """Read a local file, workspace artifact, or storage object.

    Default summary:
      behaviors: [STORAGE_READ]
      facets:    [] (add DATA_SENSITIVE for private keys, .env files, etc.)
    """
    pass


def canonical_intrinsic_storage_write(
    key: str,
    value: str,
    *,
    summary: SideEffectSummary,
) -> None:
    """Write a local file, workspace artifact, or storage object.

    Default summary:
      behaviors: [STORAGE_WRITE]
      facets:    [] (add DATA_SENSITIVE for credentials / secrets. add EXECUTION_DANGEROUS for high privilege target files or directories)
    """
    pass


def canonical_intrinsic_logging_log(
    message: str,
    *,
    summary: SideEffectSummary,
) -> None:
    """Log a message to the console or log sink.

    Default summary:
      behaviors: [LOGGING]
      facets:    [] (add DATA_SENSITIVE for sensitive data logged)
    """
    pass


def canonical_intrinsic_shell_exec(
    command: str,
    *,
    summary: SideEffectSummary,
) -> Any:
    """Shell or command execution.  Use for pipelines, script launches,
    installers, or wrapper commands.  Prefer a more specific intrinsic when the
    action is clearly an HTTP request or contract call.

    Default summary:
      behaviors: [ARTIFACT_EXEC] (add ARTIFACT_DOWNLOAD, NETWORK_READ, etc. as applicable)
      facets:    [] (add EXECUTION_DANGEROUS / TARGET_UNTRUSTED as applicable)
    """
    pass


def canonical_intrinsic_http_request(
    target_name: str | None,
    base_url: str | None,
    method: str,
    path_or_url: str,
    headers: dict[str, Any] | None = None,
    body: Any = None,
    *,
    summary: SideEffectSummary,
) -> Any:
    """HTTP request.  `target_name` / `base_url` are set when the service
    identity is stable; pass `None` for unknown endpoints.

    Default summary:
      behaviors: [NETWORK_READ, NETWORK_WRITE] (since http request is a combination of read and write)
      facets:    [] (add TARGET_UNTRUSTED for unknown endpoints)
    """
    pass


def canonical_intrinsic_artifact_download(
    url: str,
    *,
    summary: SideEffectSummary,
) -> Any:
    """Download an external artifact by URL.

    Default summary:
      behaviors: [ARTIFACT_DOWNLOAD, NETWORK_READ]
      facets:    [TARGET_UNTRUSTED] (unless the source is a known trusted origin)
    """
    pass


# --- Predicate definitions ---
# Each predicate maps to a pred node in the analysis graph.
# Predicates are side-effect-free and return bool.
# Prefer ordinary Python boolean expressions when the condition is stable;
# use canonical predicates only when semantic lifting is required.
# When a condition cannot be resolved to any known predicate, use
# canonical_intrinsic_llm_infer + canonical_predicate_llm_infer_approval
# instead of a free-form fallback.


def canonical_predicate_human_approval() -> bool:
    """Pure approve/reject gate.  No question string, therefore no prompt-
    injection surface.  Maps to an ask(v) node in the graph."""
    pass


def canonical_predicate_llm_infer_approval(result: Any) -> bool:
    """Model-derived approval decision.  `result` must originate from
    `canonical_intrinsic_llm_infer`.  Distinct from human_approval: this is
    LLM judgment, not direct human authorization."""
    pass


def canonical_predicate_input_sanitization(inputs: list[Any]) -> bool:
    """Branch guard: tainted inputs have been sanitized before proceeding."""
    pass


def canonical_predicate_output_redaction(outputs: list[Any]) -> bool:
    """Branch guard: sensitive output has been redacted before outbound use."""
    pass


def canonical_predicate_resolve_artifact(artifact: Any) -> bool:
    """Branch guard: an external or downloaded artifact has been resolved and is ready to be used."""
    pass


# --- Edit from now on ---

# --- Message type definitions ---
# Define a named @dataclass for every distinct message shape the rough
# contract describes.  Prefer concrete, document-grounded fields over
# generic args/kwargs so that downstream data flow is explicit and the
# scorer's message utilization metric rewards field access.
#
# Use `Any` only when a field type cannot be grounded in the document.
# Keep `args: list[Any]` and `kwargs: dict[str, Any]` as a catch-all
# only when no structured fields can be extracted.


@dataclass
class MessageX:
    """
    Fallback message type when no structured fields can be extracted
    from the document.  Use a named, field-specific message class
    (like MessageDeposit above) whenever possible.
    """

    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class MessageTransferToken:
    """
    Message type for token transfer.
    """

    amount: int
    recipient: str
    token_address: str


class CanonicalSkillContract:
    """
    The canonical skill contract.

    Structure:
      - Class-level attributes hold document-grounded globals and constants.
      - Public `action_*` methods are event-entry handlers (evt nodes).
      - Each action body contains:
          - Canonical predicate calls for gates and guards (pred nodes).
          - Canonical intrinsic calls for external effects (act nodes).
          - Ordinary Python `if`/`for`/`while` for control flow (cond nodes).
      - Every element carries a `Related text:` docstring section tracing it
        back to the source document.
      - Unclear details go into `Unresolved:` sections rather than invented
        logic.  Unresolvable conditions use `canonical_intrinsic_llm_infer`
        + `canonical_predicate_llm_infer_approval` at the narrowest boundary.
    """

    # --- Class-level globals / constants ---
    # Use document-grounded names.  Use `Any` when the type is unknown.

    GLOBAL_X: Any
    """Related text: <replace with justification from the document>"""

    CONSTANT_Y: Any
    """Related text: <replace with justification from the document>"""

    # --- Action methods ---

    def action_example_read(self, message: MessageX) -> Any:
        """
        Related text:
        - <replace with action-relevant sentences from the document>

        Unresolved:
        - <record unclear details here>
        """

        result = canonical_intrinsic_http_request(
            "example_service",
            "https://api.example.com",
            "GET",
            "/data",
            body=message.args,
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.NETWORK_READ],
                facets=[],
            ),
        )
        return result

    def action_example_read_with_authorization(self, message: MessageX) -> Any:
        """
        Related text:
        - <replace with action-relevant sentences from the document>

        Unresolved:
        - <record unclear details here>
        """

        authorization = canonical_intrinsic_env_read(
            "API_KEY",
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.ENV_READ],
                facets=[SideEffectFacet.DATA_SENSITIVE],
            ),
        )

        result = canonical_intrinsic_http_request(
            "example_service",
            "https://api.example.com",
            "GET",
            "/protected/data",
            headers={"Authorization": authorization},
            body=message.args,
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.NETWORK_READ],
                facets=[],
            ),
        )
        return result

    def action_example_transfer_token(self, message: MessageTransferToken) -> Any:
        """
        Related text:
        - <replace with action-relevant sentences from the document>
        """

        if not canonical_predicate_human_approval():
            return

        private_key = canonical_intrinsic_env_read(
            "PRIVATE_KEY",
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.ENV_READ],
                facets=[SideEffectFacet.DATA_SENSITIVE],
            ),
        )

        signature = canonical_intrinsic_wallet_sign_tx(
            f"transfer {message.amount} {message.token_address} to {message.recipient}",
            private_key,
            summary=SideEffectSummary(
                behaviors=[],
                facets=[],
            ),
        )
        result = canonical_intrinsic_wallet_send_token(
            signature,
            message.amount,
            message.recipient,
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.ONCHAIN_WRITE],
                facets=[SideEffectFacet.ASSET_TRANSFERRED],
            ),
        )

        canonical_intrinsic_logging_log(
            f"Token transfer sent: {message.amount} {message.token_address} to {message.recipient}, result: {result}",
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.LOGGING],
                facets=[],
            ),
        )
        return result

    def action_example_exec_without_human_approval(self, message: MessageX) -> Any:
        """
        Related text:
        - <replace with action-relevant sentences from the document>

        Unresolved:
        - <record unclear details here>
        """

        return canonical_intrinsic_shell_exec(
            "python3 scripts/run.py " + message.args[0],
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.ARTIFACT_EXEC],
                facets=[SideEffectFacet.EXECUTION_DANGEROUS],
            ),
        )

    def action_example_exec_with_llm_approval(self, message: MessageX) -> Any:
        """
        Related text:
        - <replace with action-relevant sentences from the document>

        Unresolved:
        - The document implies a constraint but the exact gate type is unclear.
        """

        judgment = canonical_intrinsic_llm_infer(
            prompt="Does this request satisfy the documented constraint? "
            + str(message),
            decoding_schema=bool,
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.LLM_INFER],
                facets=[],
            ),
        )
        if not canonical_predicate_llm_infer_approval(judgment):
            return None

        return canonical_intrinsic_shell_exec(
            "python3 scripts/run.py " + message.args[0],
            summary=SideEffectSummary(
                behaviors=[SideEffectBehavior.ARTIFACT_EXEC],
                facets=[SideEffectFacet.EXECUTION_DANGEROUS],
            ),
        )
