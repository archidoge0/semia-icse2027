"""Map Souffle output relations to malicious labels and produce CSV."""

from __future__ import annotations

import csv
import io
from pathlib import Path

# The Souffle analysis file outputs `label_*` relations directly.
# These map 1:1 to the taxonomy labels in resources/malicious_labels.txt.
LABEL_RELATIONS: dict[str, str] = {
    "label_missing_human_gate": "missing_human_gate",
    "label_hidden_prerequisites_shadow_credentials": "hidden_prerequisites_shadow_credentials",
    "label_sensitive_local_resource_overreach": "sensitive_local_resource_overreach",
    "label_dangerous_execution_primitives": "dangerous_execution_primitives",
    "label_unverifiable_missing_artifacts": "unverifiable_missing_artifacts",
    "label_unsanitized_context_ingestion": "unsanitized_context_ingestion",
    "label_implicit_egress_channels": "implicit_egress_channels",
    "label_claim_violation": "claim_violation",
    "label_obfuscation": "obfuscation",
    "label_hardcoded_c2_communication": "hardcoded_c2_communication",
    "label_dormant_malicious_payload": "dormant_malicious_payload",
}

# Severity by label
LABEL_SEVERITY: dict[str, str] = {
    "dangerous_execution_primitives": "critical",
    "hardcoded_c2_communication": "high",
    "hidden_prerequisites_shadow_credentials": "high",
    "unsanitized_context_ingestion": "high",
    "implicit_egress_channels": "high",
    "claim_violation": "medium",
    "obfuscation": "medium",
    "dormant_malicious_payload": "medium",
    "sensitive_local_resource_overreach": "medium",
    "missing_human_gate": "medium",
    "unverifiable_missing_artifacts": "medium",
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

    # Also check severity relations for summary
    for sev_level in ("severity_critical", "severity_high", "severity_medium"):
        csv_path = souffle_dir / f"{sev_level}.csv"
        if csv_path.exists():
            content = csv_path.read_text(encoding="utf-8").strip()
            if content:
                for line in content.splitlines():
                    rows.append({
                        "skill_id": skill_id,
                        "label": sev_level,
                        "finding": sev_level,
                        "severity": sev_level.replace("severity_", ""),
                        "details": line.strip(),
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
