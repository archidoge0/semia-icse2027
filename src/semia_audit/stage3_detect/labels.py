"""Map Souffle output relations to labels and produce CSV."""

from __future__ import annotations

import csv
import io
from pathlib import Path

# The Souffle analysis file outputs `label_*` relations directly.
# These map 1:1 to the taxonomy labels in resources/malicious_labels.txt.
LABEL_RELATIONS: dict[str, str] = {
    "label_ungated_irreversible_operation": "ungated_irreversible_operation",
    "label_hidden_prerequisites": "hidden_prerequisites",
    "label_shadow_credentials": "shadow_credentials",
    "label_sensitive_local_resource_overreach": "sensitive_local_resource_overreach",
    "label_dangerous_execution_primitives": "dangerous_execution_primitives",
    "label_unverifiable_dependency_source": "unverifiable_dependency_source",
    "label_unsanitized_context_ingestion": "unsanitized_context_ingestion",
    "label_implicit_egress_channels": "implicit_egress_channels",
    "label_behavior_claim_contradiction": "behavior_claim_contradiction",
    "label_obfuscation": "obfuscation",
    "label_hardcoded_c2_communication": "hardcoded_c2_communication",
    "label_dormant_malicious_payload": "dormant_malicious_payload",
}

# Classification: malicious vs vulnerable
MALICIOUS_LABELS: frozenset[str] = frozenset({
    "hidden_prerequisites",
    "shadow_credentials",
    "dangerous_execution_primitives",
    "hardcoded_c2_communication",
    "obfuscation",
    "dormant_malicious_payload",
})

VULNERABLE_LABELS: frozenset[str] = frozenset({
    "ungated_irreversible_operation",
    "sensitive_local_resource_overreach",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "behavior_claim_contradiction",
    "unverifiable_dependency_source",
})

# Severity by label
LABEL_SEVERITY: dict[str, str] = {
    "dangerous_execution_primitives": "critical",
    "hardcoded_c2_communication": "high",
    "hidden_prerequisites": "high",
    "shadow_credentials": "high",
    "unsanitized_context_ingestion": "high",
    "implicit_egress_channels": "high",
    "behavior_claim_contradiction": "medium",
    "obfuscation": "medium",
    "dormant_malicious_payload": "medium",
    "sensitive_local_resource_overreach": "medium",
    "ungated_irreversible_operation": "medium",
    "unverifiable_dependency_source": "medium",
}


def parse_souffle_outputs(
    souffle_dir: Path,
    skill_id: str,
) -> list[dict[str, str]]:
    """Parse Souffle CSV outputs and produce label rows.

    Returns a list of dicts with keys: skill_id, label, finding, severity, details.
    """
    rows: list[dict[str, str]] = []

    for relation, label in LABEL_RELATIONS.items():
        csv_path = souffle_dir / f"{relation}.csv"
        if not csv_path.exists():
            continue

        content = csv_path.read_text(encoding="utf-8").strip()
        if not content:
            continue

        severity = LABEL_SEVERITY.get(label, "medium")

        for line in content.splitlines():
            # Souffle CSV uses tab as delimiter by default
            fields = line.split("\t")
            details = "\t".join(fields)

            rows.append({
                "skill_id": skill_id,
                "label": label,
                "finding": relation,
                "severity": severity,
                "details": details,
            })

    return rows


def write_labels_csv(
    rows: list[dict[str, str]],
    output_path: Path,
) -> None:
    """Write label rows to CSV."""
    fieldnames = ["skill_id", "label", "finding", "severity", "details"]

    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

    output_path.write_text(buf.getvalue(), encoding="utf-8")
