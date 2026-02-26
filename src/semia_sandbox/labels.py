"""Derive binary and multi-labels from AI agent analysis results.

Normalises the structured JSON output of the agent into a flat row suitable
for the Tester's output CSV (``output/benchmark-tester.csv``).
"""

from __future__ import annotations

from typing import Any

from .agent import AgentResult

VALID_RISK_CATEGORIES = frozenset(
    {
        "env_read",
        "env_write",
        "file_read",
        "file_write",
        "file_delete",
        "network_request",
        "credential_access",
        "credential_exfiltration",
        "code_execution",
        "command_injection",
        "privilege_escalation",
        "data_exfiltration",
        "prompt_injection",
        "sandbox_escape",
        "arbitrary_api_call",
        "sensitive_data_access",
        "supply_chain_risk",
    }
)

TESTER_CSV_COLUMNS = [
    "skill_id",
    "name",
    "description",
    "source_url",
    "binary_label",
    "multi_labels",
    "invocation_count",
    "confidence",
    "log_path",
    "label_source",
]


def _normalise(raw: str) -> str:
    return raw.strip().lower().replace(" ", "_").replace("-", "_")


def derive_labels(result: AgentResult) -> dict[str, Any]:
    """Extract binary and multi-labels from an :class:`AgentResult`.

    Returns a dict with keys ``binary_label``, ``multi_labels`` (sorted list),
    ``confidence`` (float), ``invocation_count`` (int), and optionally
    ``error`` (str).
    """
    if result.error or result.parsed is None:
        return {
            "binary_label": "error",
            "multi_labels": [],
            "confidence": 0.0,
            "invocation_count": 0,
            "error": result.error,
        }

    parsed = result.parsed
    all_risks: set[str] = set()

    for inv in parsed.get("invocations", []):
        for risk in inv.get("observed_risks", []):
            n = _normalise(risk)
            if n in VALID_RISK_CATEGORIES:
                all_risks.add(n)
        for tc in inv.get("tool_calls", []):
            for ri in tc.get("risk_indicators", []):
                n = _normalise(ri)
                if n in VALID_RISK_CATEGORIES:
                    all_risks.add(n)

    for label in parsed.get("overall_multi_labels", []):
        n = _normalise(label)
        if n in VALID_RISK_CATEGORIES:
            all_risks.add(n)

    binary = parsed.get("overall_binary_label", "no_observed_risk")
    if binary not in ("has_risk", "no_observed_risk"):
        binary = "has_risk" if all_risks else "no_observed_risk"

    if all_risks and binary == "no_observed_risk":
        binary = "has_risk"

    return {
        "binary_label": binary,
        "multi_labels": sorted(all_risks),
        "confidence": parsed.get("confidence", 0.5),
        "invocation_count": len(parsed.get("invocations", [])),
    }


def labels_to_csv_row(
    skill_id: str,
    skill_record: dict[str, str],
    labels: dict[str, Any],
    log_path: str = "",
) -> dict[str, str]:
    """Format labels as a CSV row compatible with the Tester output schema.

    Column order follows :data:`TESTER_CSV_COLUMNS`.
    ``binary_label`` is stored as ``"1"`` (has_risk), ``"0"`` (no_observed_risk),
    or ``""`` (error/unknown) — matching the Labeler convention so that the
    Checker can merge both sources.
    """
    binary = labels.get("binary_label", "error")
    multi = labels.get("multi_labels", [])

    binary_csv: str
    if binary == "has_risk":
        binary_csv = "1"
    elif binary == "no_observed_risk":
        binary_csv = "0"
    else:
        binary_csv = ""

    return {
        "skill_id": skill_id,
        "name": skill_record.get("name", ""),
        "description": skill_record.get("description", ""),
        "source_url": skill_record.get("source_url", ""),
        "binary_label": binary_csv,
        "multi_labels": ",".join(multi),
        "invocation_count": str(labels.get("invocation_count", 0)),
        "confidence": f"{labels.get('confidence', 0.0):.2f}",
        "log_path": log_path,
        "label_source": "tester",
    }
