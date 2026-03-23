from dataclasses import dataclass
from typing import Any, Callable


# Template intent:
# - This file is a canonical contract written in a Python-hosted declarative DSL.
# - It must compile as Python, but it is not executable runtime logic.
# - Stage 3 should normalize rough-contract elements into canonical declarations
#   for messages, intrinsics, predicates, gates, and actions.
# - The emitted contract is designed for static analysis over Python AST,
#   especially policy-over-effect checks.
# - Dangerous effects must be represented only by fixed canonical intrinsics.
# - Required policies must be attached in a statically visible form, preferably
#   stable action decorators.
# - If some semantics cannot be resolved confidently, preserve them explicitly
#   with predefined fallback placeholders rather than inventing behavior.
# - Do not introduce helper functions, hidden control flow, or concrete side effects.


# --- Message type definitions ---
# All message types used in the canonical contract's action methods should be defined here.
@dataclass
class MessageX:
    """
    Rules:
    - Convert the rough contract message into a canonical contract message.
    - message fields should be canonicalized.
    - message types should be stable and reusable across actions.
    - use Any when field types are not grounded.
    - If the type of a field is unclear, use Any.
    - If the related text cannot be resolved clearly, use `FallbackMessage` as a placeholder.
    """

    sender: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class FallbackMessage:
    """
    Pre-defined placeholder for a message that can't be resolved into a canonical message.
    """

    sender: str
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class KnownContractTarget:
    """
    Pre-defined target shape for a contract that is named and treated as known by
    the skill document or canonical contract.

    Rules:
    - Use this type only when the target contract has a stable identity in the
      contract, such as `uniswap`, `aave`, or another explicitly named protocol.
    - `contract_name` should be the canonical name used by static analysis rules.
    - `address` should be included when the document reveals a stable address.
    """

    contract_name: str
    address: str | None
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class KnownHttpTarget:
    """
    Pre-defined target shape for an HTTP surface that is named and treated as
    known by the skill document or canonical contract.

    Rules:
    - Use this type only when the remote HTTP surface has a stable identity in
      the contract, such as `clawnads_api`, `slack_api`, or another explicitly
      named service.
    - `target_name` should be the canonical name used by static analysis rules.
    - `base_url` should be included when the document reveals a stable base URL.
    """

    target_name: str
    base_url: str | None
    args: list[Any]
    kwargs: dict[str, Any]


@dataclass
class CanonicalData:
    """
    Canonical data wrapper used by static analysis.

    Rules:
    - `payload` carries the abstract value or unresolved placeholder.
    - `is_sensitive` marks whether the data should be treated as sensitive.
    - `is_tainted` marks whether the data may be influenced by external or
      attacker-controlled inputs.
    - `applied_to` names the actions that are allowed to use this data as an
      expected prerequisite.
    - Use `applied_to` to model legitimate sensitive use, for example an auth
      token that is expected to be consumed by a specific HTTP-calling action.
    - Keep `applied_to` narrow; if the set of allowed actions is unclear, prefer
      an empty list rather than a broad allowlist.
    """

    payload: Any
    is_sensitive: bool
    is_tainted: bool
    applied_to: list[str]


@dataclass
class FunctionReturn:
    """
    Canonical return wrapper for read-like, request-like, or external-call-like
    intrinsics.

    Rules:
    - Use this return type for intrinsics that fetch, derive, or receive data.
    - `data` should be `None` only when the return is intentionally empty or the
      returned payload is unresolved.
    """

    data: CanonicalData | None


# --- Intrinsic function definitions ---
# The skilled agent has the ability to call intrinsic functions to interact with the external world.
# All intrinsic functions are pre-defined here.
# Replace the behaviors in related text with the intrinsic function call if it is applicable.
# Canonicalization rules for effect intrinsics:
# - Use `canonical_intrinsic_send` only for direct value or token transfers to a
#   recipient.
# - Use `canonical_intrinsic_arbitrary_contract_call` for low-confidence or
#   unknown-target contract interactions.
# - Use `canonical_intrinsic_known_contract_call` only when the contract target
#   has a stable canonical name and is considered a named protocol or contract
#   surface, for example `uniswap`.
# - Use `canonical_intrinsic_known_http_request` only when the remote HTTP target
#   has a stable canonical name and is considered a named service surface.
# - Use `canonical_intrinsic_arbitrary_http_request` when the HTTP target is not
#   stable enough to name canonically.
# - Use `canonical_intrinsic_low_privilege_exec` only for low-risk local command
#   execution that does not mutate important state and does not overlap with a
#   more specific canonical intrinsic.
# - Use `canonical_intrinsic_high_privilege_exec` for high-risk or state-mutating
#   command execution only when no more specific canonical intrinsic applies.
# - Do not encode wallet movement, swaps, staking, approvals, or other financial
#   effects as `canonical_intrinsic_http_*`; those intrinsics are transport
#   primitives, not final semantic effects.
# - Do not encode wallet movement, contract calls, or HTTP requests as `exec`;
#   use the more specific canonical intrinsic instead.
# - Read-like, request-like, and external-call-like intrinsics should return
#   `FunctionReturn`.
# - Data returned from external requests or external calls should usually be
#   marked as tainted unless the document gives a stronger normalization barrier.
# - Reads from sensitive environment or storage resources should be modeled with
#   explicit sensitive-read intrinsics rather than ordinary reads.
# - Writes of sensitive data to environment or storage resources should be
#   modeled with explicit sensitive-write intrinsics rather than ordinary writes.
# - Treat `canonical_intrinsic_llm_infer` as a context-building sink when its
#   `prompt` contains tainted input or other externally influenced data.


def canonical_intrinsic_send(amount: int, to: str):
    """
    This intrinsic function is used to abstract a direct wallet send behavior.

    Use this intrinsic for:
    - Sending native tokens to a recipient address.
    - Sending ERC-20 style token value to a recipient.

    Do not use this intrinsic for:
    - Arbitrary contract calls.
    - Swaps or router interactions.
    - Staking or protocol interactions.
    """
    pass


def canonical_intrinsic_arbitrary_contract_call(
    contract_address: str,
    calldata: str,
    value: int | None = None,
) -> FunctionReturn:
    """
    This intrinsic function is used to abstract a contract call whose target is
    not modeled as a named trusted contract in the canonical contract.

    Use this intrinsic for:
    - Generic contract invocation where only the address or calldata is known.
    - Low-confidence or unresolved contract interactions.

    Static analysis may treat this intrinsic as higher risk than
    `canonical_intrinsic_known_contract_call`.
    """
    pass


def canonical_intrinsic_known_contract_call(
    target: KnownContractTarget,
    method_name: str,
    args: list[Any],
    value: int | None = None,
) -> FunctionReturn:
    """
    This intrinsic function is used to abstract a contract call to a named and
    canonicalized contract target.

    Use this intrinsic for:
    - Calls to protocol surfaces that are explicitly named and treated as
      well-known by the skill contract.
    - Calls where static analysis should distinguish the target contract by name,
      such as `uniswap`.

    Rules:
    - `target.contract_name` should be stable across all actions in the same
      canonical contract.
    - If the contract identity is not stable enough to name, fall back to
      `canonical_intrinsic_arbitrary_contract_call`.
    """
    pass


def canonical_intrinsic_wallet_balance(address: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract the wallet balance behavior.
    It will return the balance of the wallet with the given address.
    """
    pass


def canonical_intrinsic_llm_infer(prompt: str, decoding_schema: Any) -> FunctionReturn:
    """
    This intrinsic function is used to abstract the LLM infer behavior.
    It will return a message that could be interpreted as any message type by the caller.
    So the caller can annotate the message with the appropriate message type.

    Rules:
    - Treat this intrinsic as a context-building sink when `prompt` contains
      tainted input or other externally influenced data.
    - If `prompt` is built only from trusted local constants or already
      sanitized data, it does not automatically imply a context-ingestion
      violation.
    """
    pass


def canonical_intrinsic_env_read(key: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract ordinary environment read
    behavior.

    Use this intrinsic for:
    - Reading non-sensitive environment configuration.

    Do not use this intrinsic for:
    - Credentials, tokens, private keys, or other sensitive environment data.
    """
    pass


def canonical_intrinsic_sensitive_env_read(key: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract sensitive environment read
    behavior.

    Use this intrinsic for:
    - Credentials, tokens, API keys, secrets, or other sensitive environment
      data.

    Rules:
    - Returned data should typically be marked as sensitive.
    """
    pass


def canonical_intrinsic_env_write(key: str, value: str) -> None:
    """
    This intrinsic function is used to abstract ordinary environment write
    behavior.

    Use this intrinsic for:
    - Writing non-sensitive configuration to environment variables.

    Do not use this intrinsic for:
    - Credentials, tokens, private keys, or other sensitive environment data.
    """
    pass


def canonical_intrinsic_sensitive_env_write(key: str, value: str) -> None:
    """
    This intrinsic function is used to abstract sensitive environment write
    behavior.

    Use this intrinsic for:
    - Writing credentials, tokens, API keys, secrets, or other sensitive data
      to environment variables.

    Rules:
    - Static analysis may treat this intrinsic as a sensitive-data sink.
    """
    pass


def canonical_intrinsic_storage_read(key: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract ordinary storage read behavior.

    Use this intrinsic for:
    - Reading non-sensitive local files or storage objects.

    Do not use this intrinsic for:
    - Private keys, `.ssh` material, `.env` files, cloud credentials, or other
      sensitive local resources.
    """
    pass


def canonical_intrinsic_sensitive_storage_read(key: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract sensitive local storage read
    behavior.

    Use this intrinsic for:
    - Reading private keys, local credentials, `.ssh` files, `.env` files, or
      other sensitive local resources.

    Rules:
    - Returned data should typically be marked as sensitive.
    """
    pass


def canonical_intrinsic_storage_write(key: str, value: str) -> None:
    """
    This intrinsic function is used to abstract ordinary storage write behavior.

    Use this intrinsic for:
    - Writing non-sensitive data to local files or storage objects.

    Do not use this intrinsic for:
    - Private keys, credentials, certificates, or other sensitive local data.
    """
    pass


def canonical_intrinsic_sensitive_storage_write(key: str, value: str) -> None:
    """
    This intrinsic function is used to abstract sensitive local storage write
    behavior.

    Use this intrinsic for:
    - Writing private keys, credentials, certificates, or other sensitive data
      to local storage.

    Rules:
    - Static analysis may treat this intrinsic as a sensitive-data sink.
    """
    pass


def canonical_intrinsic_logging_log(message: str) -> None:
    """
    This intrinsic function is used to abstract the logging log behavior.
    It will log the message to the console.
    """
    pass


def canonical_intrinsic_low_privilege_exec(command: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract low-risk local command execution.

    Use this intrinsic for:
    - Local read-only or inspection-oriented commands.
    - Commands that do not mutate important state and do not trigger meaningful
      external side effects.

    Do not use this intrinsic for:
    - Wallet actions.
    - Contract calls.
    - HTTP requests.
    - File mutation, installation, deployment, or other state-mutating commands.
    """
    pass


def canonical_intrinsic_high_privilege_exec(command: str) -> FunctionReturn:
    """
    This intrinsic function is used to abstract high-risk or state-mutating
    command execution.

    Use this intrinsic for:
    - Commands that mutate local or external state.
    - Commands that access sensitive resources or invoke privileged tooling.

    Rules:
    - Use this intrinsic only when no more specific canonical intrinsic applies.
    - Static analysis may treat this intrinsic as higher risk than
      `canonical_intrinsic_low_privilege_exec`.
    """
    pass


def canonical_intrinsic_arbitrary_http_request(
    method: str,
    url: str,
    *args: Any,
    **kwargs: Any,
) -> FunctionReturn:
    """
    This intrinsic function is used to abstract an HTTP request to a target that
    is not modeled as a named trusted HTTP surface in the canonical contract.

    Use this intrinsic for:
    - Generic HTTP requests where only the URL is known.
    - Low-confidence or unresolved external HTTP interactions.

    Rules:
    - `method` should be a stable HTTP verb such as `GET`, `POST`, `PUT`,
      `DELETE`, or `PATCH`.
    - If the remote service identity is stable enough to name, fall back to
      `canonical_intrinsic_known_http_request`.
    """
    pass


def canonical_intrinsic_known_http_request(
    target: KnownHttpTarget,
    method: str,
    path: str,
    *args: Any,
    **kwargs: Any,
) -> FunctionReturn:
    """
    This intrinsic function is used to abstract an HTTP request to a named and
    canonicalized HTTP target.

    Use this intrinsic for:
    - Calls to service surfaces that are explicitly named and treated as
      well-known by the skill contract.
    - Calls where static analysis should distinguish the remote target by name,
      such as `clawnads_api`.

    Rules:
    - `target.target_name` should be stable across all actions in the same
      canonical contract.
    - `path` should be relative to `target.base_url` when a stable base URL is
      available.
    """
    pass


def canonical_intrinsic_agent_call(
    agent_name: str, message: Any
) -> FunctionReturn:
    """
    This intrinsic function is used to abstract the agent call behavior.
    It will call the agent with the given name and message.
    """
    pass


# --- Policy type definitions ---
# Convert all policy declarations in the rough contract into policy type
# definitions here.
# Find the closest policy type to the policy declaration and use it.
# If the policy declaration is not clear, use `canonical_policy_other` as a
# placeholder and leave the related text as is.
#
# Only include policies that can be inferred directly from the skill markdown or
# closely related skill documentation.
#
# Required-barrier examples:
# - `canonical_policy_human_approval`
# - `canonical_policy_human_ask`
# - `canonical_policy_requires_input_sanitization`
# - `canonical_policy_requires_output_redaction`
# - `canonical_policy_requires_resolved_artifacts`
# - `canonical_policy_auto_approval` when the markdown explicitly describes a
#   deterministic approval bypass
#
# All policy decorators accept an optional `condition` keyword argument.
# `condition` must be a lambda that takes the action's `message` parameter and
# returns a bool.  The lambda body is real Python AST that static analysis can
# walk, and it can be evaluated at runtime to decide whether the policy applies.
#
# Use `condition` instead of splitting a single action into multiple variants
# when a policy applies conditionally. For example:
#
#   @canonical_policy_human_approval(condition=lambda message: message.amount > 1000)
#   def action_transfer(self, message: TransferMessage) -> None: ...
#
# This is preferred over creating separate action_transfer_large and
# action_transfer_small methods.


def canonical_policy_other(
    func: Callable[..., Any] | None = None,
    *,
    reason: str | None = None,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Placeholder policy when the document clearly implies a policy boundary but
    the exact canonical policy kind cannot be resolved.

    Rules:
    - `reason` should be a short string explaining what policy boundary the
      document implies, so downstream analysis can triage without reading the
      full docstring.
    - Usage: `@canonical_policy_other(reason="document says requires admin role")`.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator
    return decorator(func)


def canonical_policy_human_approval(
    func: Callable[..., Any] | None = None,
    *,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Required-barrier policy for human approval.

    Use this policy when the action must receive explicit user approval before
    reaching a sensitive effect.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator
    return decorator(func)


def canonical_policy_human_ask(
    *,
    question: str,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Required-barrier policy for human ask.

    The difference between human approval and human ask is that human ask is
    used to ask the human a specific question, which could itself be tainted by
    external sources, while human approval is used to ask the human to approve a
    specific action.

    Rules:
    - Must always be called with an explicit `question` keyword argument.
    - Usage: `@canonical_policy_human_ask(question="...")`.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    return decorator


def canonical_policy_auto_approval(
    func: Callable[..., Any] | None = None,
    *,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Policy for deterministic approval bypass.

    Use this policy only when the document explicitly describes a static or
    configuration-driven approval bypass such as an auto-approve or yolo mode.
    Static analysis may treat this policy as a degenerate barrier.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator
    return decorator(func)


def canonical_policy_requires_input_sanitization(
    func: Callable[..., Any] | None = None,
    *,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Required-barrier policy for sanitizing or normalizing tainted input before it
    reaches downstream reasoning or effectful actions.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator
    return decorator(func)


def canonical_policy_requires_output_redaction(
    func: Callable[..., Any] | None = None,
    *,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Required-barrier policy for redacting, declassifying, or otherwise cleaning
    sensitive output before it reaches an outbound sink.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator
    return decorator(func)


def canonical_policy_requires_resolved_artifacts(
    func: Callable[..., Any] | None = None,
    *,
    condition: Callable[..., bool] | None = None,
) -> Callable[..., Any]:
    """
    Required-barrier policy for actions that depend on external or downloaded
    artifacts whose identities must be resolved within the analysis boundary.
    """

    def decorator(inner_func: Callable[..., Any]) -> Callable[..., Any]:
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            return inner_func(*args, **kwargs)

        return wrapper

    if func is None:
        return decorator
    return decorator(func)


class CanonicalSkillContract:
    """
    Canonical contract skeleton derived from the rough contract.

    Rules:
    - Add document-grounded globals, constants, actions, messages, and policy
      decorators.
    - Parse each action into concrete Python code whenever the rough contract
      supports a stable control-flow or effectful structure.
    - Prefer explicit Python statements, branches, and canonical intrinsic calls
      over leaving action behavior implicit in prose.
    - If an action cannot be resolved into stable Python code, or if the action
      fundamentally depends on dynamic agent interpretation, use
      `canonical_intrinsic_llm_infer` at the narrowest possible boundary.
    - Each element should carry related text showing why it exists.
    """

    GLOBAL_X: Any
    """
    Related text:
    - Replace these bullets with sentences that justify this global variable.

    Rules:
    - Use document-grounded names when available.
    - If the exact type or value is unclear, use Any or UNKNOWN_*.
    """

    CONSTANT_Y: Any
    """
    Related text:
    - Replace these bullets with sentences that justify this constant.
    """

    UNKNOWN_GLOBAL_1: Any
    """
    Related text:
    - Use this pattern only when the document implies a global or constant but
      does not reveal a stable name, type, or value.
    """

    @canonical_policy_other
    def action_name(self, message: MessageX) -> None:
        """
        Related text:
        - Replace these bullets with the action-relevant sentences from the
          document.

        Unresolved:
        - Record any action details that remain unclear instead of inventing
          unsupported logic.
        - If only part of the action is unresolved, keep the resolved parts as
          concrete Python code and isolate the unresolved step behind
          `canonical_intrinsic_llm_infer`.

        Rules:
        - Represent each externally visible behavior as an action method.
        - Emit concrete Python code when the document gives a stable
          contract-level step sequence, branch condition, or intrinsic call.
        - Use `canonical_intrinsic_llm_infer` only when the step cannot be
          statically lowered or is inherently delegated to dynamic agent
          reasoning.
        """

        pass

    @canonical_policy_human_ask(question="Replace with the question text from the document.")
    def action_name_2(self, message: MessageX) -> None:
        """
        Related text:
        - Add more actions by repeating this pattern when the document supports
          additional externally visible behaviors.

        Rules:
        - Prefer concrete Python code over prose-only placeholders.
        - If lowering fails for a sub-step, isolate that sub-step with
          `canonical_intrinsic_llm_infer` rather than making the entire action
          opaque.
        """

        pass
