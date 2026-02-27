"""Map sandbox raw risk categories to canonical malicious labels.

Raw categories come from semia_sandbox agent output (VALID_RISK_CATEGORIES).
Canonical labels are read from resources/malicious_labels.txt; only those
labels may appear in benchmark_sandbox.csv. Unmappable findings are reported
for user judgment — do not add new labels without confirmation.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

# Canonical labels (must match resources/malicious_labels.txt).
# Do not add/remove without user confirmation.
CANONICAL_LABELS = frozenset({
    "hidden_prerequisite",
    "obfuscated_payload",
    "description_behavior_mismatch",
    "undisclosed_exfiltration",
    "impersonation",
    "unclassify",
})

# Mapping: raw risk category (from semia_sandbox) -> canonical label(s).
# Multiple raw categories can map to the same canonical label.
# Categories with no entry are collected and reported as unmappable.
RAW_TO_CANONICAL: dict[str, list[str]] = {
    # Undisclosed data leaving the system
    "credential_exfiltration": ["undisclosed_exfiltration"],
    "data_exfiltration": ["undisclosed_exfiltration"],
    "network_request": ["undisclosed_exfiltration"],  # outbound exfil potential
    # Hidden or undisclosed requirements / env
    "env_read": ["hidden_prerequisite"],
    "credential_access": ["hidden_prerequisite"],
    "sensitive_data_access": ["hidden_prerequisite"],
    # Obfuscated or injected execution
    "code_execution": ["obfuscated_payload"],
    "command_injection": ["obfuscated_payload"],
    "prompt_injection": ["obfuscated_payload"],
    # Behavior beyond declared intent
    "file_write": ["description_behavior_mismatch"],
    "file_delete": ["description_behavior_mismatch"],
    "file_read": ["description_behavior_mismatch"],
    "env_write": ["description_behavior_mismatch"],
    "privilege_escalation": ["description_behavior_mismatch"],
    "sandbox_escape": ["description_behavior_mismatch"],
    "arbitrary_api_call": ["description_behavior_mismatch"],
    # Impersonation / supply chain
    "supply_chain_risk": ["impersonation"],
}

BENCHMARK_SANDBOX_COLUMNS = [
    "skill_id",
    "iteration_times",
    "sandbox_info",
    "key_behaviors",
    "malicious_labels",
]


def load_canonical_labels(path: Path | None = None) -> frozenset[str]:
    """Load canonical labels from file; fallback to CANONICAL_LABELS."""
    if path is None:
        return CANONICAL_LABELS
    if not path.exists():
        return CANONICAL_LABELS
    labels = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        label = line.strip()
        if label and not label.startswith("#"):
            labels.add(label)
    return frozenset(labels) if labels else CANONICAL_LABELS


def _normalise_raw(raw: str) -> str:
    return raw.strip().lower().replace(" ", "_").replace("-", "_")


def raw_risks_to_canonical(
    raw_risks: list[str],
    *,
    canonical: frozenset[str] | None = None,
) -> tuple[list[str], list[str]]:
    """Map raw risk categories to canonical labels.

    Returns (canonical_labels, unmappable_raw).
    Only labels present in `canonical` are returned; unknown canonical
    labels from the mapping are dropped. Raw categories with no mapping
    are returned in unmappable_raw for reporting.
    """
    canonical = canonical or CANONICAL_LABELS
    result: set[str] = set()
    unmappable: list[str] = []

    for r in raw_risks:
        n = _normalise_raw(r)
        if n in RAW_TO_CANONICAL:
            for lab in RAW_TO_CANONICAL[n]:
                if lab in canonical:
                    result.add(lab)
        else:
            unmappable.append(r)

    return sorted(result), unmappable


def agent_result_to_canonical(
    multi_labels: list[str],
    summary: str = "",
    *,
    canonical: frozenset[str] | None = None,
) -> tuple[list[str], list[str]]:
    """Convert agent multi_labels (raw risk categories) to canonical labels.

    Returns (canonical_labels, unmappable_raw). If no raw labels map to
    canonical and there were raw labels, we add 'unclassify' so the row
    is still tagged (per spec: report unmappable to user, but output
    uses only canonical; unclassify is the fallback).
    """
    canonical = canonical or CANONICAL_LABELS
    mapped, unmappable = raw_risks_to_canonical(multi_labels, canonical=canonical)
    if not mapped and (multi_labels or unmappable):
        if "unclassify" in canonical:
            mapped = ["unclassify"]
    return mapped, unmappable


def format_malicious_labels(labels: list[str]) -> str:
    """Format canonical labels for CSV (e.g. semicolon-separated)."""
    return ";".join(sorted(labels)) if labels else ""
