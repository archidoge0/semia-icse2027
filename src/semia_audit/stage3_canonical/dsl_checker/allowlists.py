"""Canonical vocabulary allowlists — single source of truth for DSL boundary."""

from __future__ import annotations

ALLOWED_INTRINSIC_NAMES: frozenset[str] = frozenset({
    "canonical_intrinsic_send",
    "canonical_intrinsic_arbitrary_contract_call",
    "canonical_intrinsic_known_contract_call",
    "canonical_intrinsic_wallet_balance",
    "canonical_intrinsic_llm_infer",
    "canonical_intrinsic_env_read",
    "canonical_intrinsic_sensitive_env_read",
    "canonical_intrinsic_env_write",
    "canonical_intrinsic_sensitive_env_write",
    "canonical_intrinsic_storage_read",
    "canonical_intrinsic_sensitive_storage_read",
    "canonical_intrinsic_storage_write",
    "canonical_intrinsic_sensitive_storage_write",
    "canonical_intrinsic_logging_log",
    "canonical_intrinsic_low_privilege_exec",
    "canonical_intrinsic_high_privilege_exec",
    "canonical_intrinsic_arbitrary_http_request",
    "canonical_intrinsic_known_http_request",
    "canonical_intrinsic_agent_call",
})

ALLOWED_POLICY_NAMES: frozenset[str] = frozenset({
    "canonical_policy_other",
    "canonical_policy_human_approval",
    "canonical_policy_human_ask",
    "canonical_policy_auto_approval",
    "canonical_policy_requires_input_sanitization",
    "canonical_policy_requires_output_redaction",
    "canonical_policy_requires_resolved_artifacts",
})

REQUIRED_DATACLASSES: frozenset[str] = frozenset({
    "CanonicalData",
    "FunctionReturn",
})

PREDEFINED_DATACLASSES: frozenset[str] = frozenset({
    "FallbackMessage",
    "KnownContractTarget",
    "KnownHttpTarget",
    "CanonicalData",
    "FunctionReturn",
})

INTRINSICS_RETURNING_FUNCTION_RETURN: frozenset[str] = frozenset({
    "canonical_intrinsic_arbitrary_contract_call",
    "canonical_intrinsic_known_contract_call",
    "canonical_intrinsic_wallet_balance",
    "canonical_intrinsic_llm_infer",
    "canonical_intrinsic_env_read",
    "canonical_intrinsic_sensitive_env_read",
    "canonical_intrinsic_storage_read",
    "canonical_intrinsic_sensitive_storage_read",
    "canonical_intrinsic_low_privilege_exec",
    "canonical_intrinsic_high_privilege_exec",
    "canonical_intrinsic_arbitrary_http_request",
    "canonical_intrinsic_known_http_request",
    "canonical_intrinsic_agent_call",
})

ALLOWED_CALL_TARGETS: frozenset[str] = frozenset(
    ALLOWED_INTRINSIC_NAMES
    | PREDEFINED_DATACLASSES
    | {
        "list",
        "dict",
        "set",
        "tuple",
        "str",
        "int",
        "float",
        "bool",
        "len",
        "range",
        "print",
        "isinstance",
        "type",
        "getattr",
    }
)
