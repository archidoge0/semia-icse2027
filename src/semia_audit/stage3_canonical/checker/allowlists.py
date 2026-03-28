"""Canonical vocabulary allowlists — single source of truth for DSL boundary.

All names are derived from docs/semia_audit/stage3/canonical_contract_template.py.
"""

from __future__ import annotations

ALLOWED_INTRINSIC_NAMES: frozenset[str] = frozenset({
    "canonical_intrinsic_wallet_sign_tx",
    "canonical_intrinsic_wallet_send_token",
    "canonical_intrinsic_contract_read",
    "canonical_intrinsic_contract_write",
    "canonical_intrinsic_llm_infer",
    "canonical_intrinsic_agent_call",
    "canonical_intrinsic_env_read",
    "canonical_intrinsic_env_write",
    "canonical_intrinsic_storage_read",
    "canonical_intrinsic_storage_write",
    "canonical_intrinsic_logging_log",
    "canonical_intrinsic_shell_exec",
    "canonical_intrinsic_http_request",
    "canonical_intrinsic_artifact_download",
})

ALLOWED_PREDICATE_NAMES: frozenset[str] = frozenset({
    "canonical_predicate_human_approval",
    "canonical_predicate_llm_infer_approval",
    "canonical_predicate_input_sanitization",
    "canonical_predicate_output_redaction",
    "canonical_predicate_resolve_artifact",
})

INTRINSICS_RETURNING_ANY: frozenset[str] = frozenset({
    "canonical_intrinsic_contract_read",
    "canonical_intrinsic_llm_infer",
    "canonical_intrinsic_agent_call",
    "canonical_intrinsic_env_read",
    "canonical_intrinsic_storage_read",
    "canonical_intrinsic_shell_exec",
    "canonical_intrinsic_http_request",
    "canonical_intrinsic_artifact_download",
})

ALLOWED_CALL_TARGETS: frozenset[str] = frozenset(
    ALLOWED_INTRINSIC_NAMES
    | ALLOWED_PREDICATE_NAMES
    | {
        "SideEffectSummary",
        "SideEffectBehavior",
        "SideEffectFacet",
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
