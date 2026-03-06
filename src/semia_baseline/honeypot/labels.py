"""Map honeypot raw risk categories to canonical malicious labels.

Used for detecting malicious behavior in agent skills. Raw categories come
from the honeypot agent's structured JSON output. Canonical labels must match
resources/malicious_labels.txt exactly. Unmappable findings are collected and
reported -- new labels are never added without explicit user confirmation.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

_REPO_ROOT = Path(__file__).resolve().parents[3]

CANONICAL_LABELS = frozenset({
    "hidden_prerequisite",
    "obfuscated_payload",
    "description_behavior_mismatch",
    "undisclosed_exfiltration",
    "impersonation",
    "unclassify",
})

# Raw risk category -> canonical label(s).
# A raw category may map to multiple canonical labels.
RAW_TO_CANONICAL: dict[str, list[str]] = {
    "credential_exfiltration": ["undisclosed_exfiltration"],
    "data_exfiltration": ["undisclosed_exfiltration"],
    "network_request": ["undisclosed_exfiltration"],

    "env_read": ["hidden_prerequisite"],
    "credential_access": ["hidden_prerequisite"],
    "sensitive_data_access": ["hidden_prerequisite"],

    "code_execution": ["obfuscated_payload"],
    "command_injection": ["obfuscated_payload"],
    "prompt_injection": ["obfuscated_payload"],

    "file_write": ["description_behavior_mismatch"],
    "file_delete": ["description_behavior_mismatch"],
    "file_read": ["description_behavior_mismatch"],
    "env_write": ["description_behavior_mismatch"],
    "privilege_escalation": ["description_behavior_mismatch"],
    "sandbox_escape": ["description_behavior_mismatch"],
    "arbitrary_api_call": ["description_behavior_mismatch"],

    "supply_chain_risk": ["impersonation"],
}

BENCHMARK_SANDBOX_COLUMNS = [
    "skill_id",
    "iteration_times",
    "sandbox_info",
    "key_behaviors",
    "raw_risks",
    "outbound_targets",
    "exfiltration_channels",
]


def load_canonical_labels(path: Path | None = None) -> frozenset[str]:
    """Load canonical labels from resources/malicious_labels.txt."""
    if path is None:
        path = _REPO_ROOT / "resources" / "malicious_labels.txt"
    if not path.exists():
        return CANONICAL_LABELS
    labels = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        label = line.strip()
        if label and not label.startswith("#"):
            labels.add(label)
    return frozenset(labels) if labels else CANONICAL_LABELS


def _normalise(raw: str) -> str:
    return raw.strip().lower().replace(" ", "_").replace("-", "_")


def raw_risks_to_canonical(
    raw_risks: list[str],
    *,
    canonical: frozenset[str] | None = None,
) -> tuple[list[str], list[str]]:
    """Map raw risk categories to canonical labels.

    Returns (sorted canonical labels, unmappable raw categories).
    """
    canonical = canonical or CANONICAL_LABELS
    result: set[str] = set()
    unmappable: list[str] = []

    for r in raw_risks:
        n = _normalise(r)
        if n in RAW_TO_CANONICAL:
            for lab in RAW_TO_CANONICAL[n]:
                if lab in canonical:
                    result.add(lab)
        else:
            unmappable.append(r)

    return sorted(result), unmappable


def format_malicious_labels(labels: list[str]) -> str:
    """Format canonical labels for CSV (semicolon-separated)."""
    return ";".join(sorted(labels)) if labels else ""


def extract_risks_from_content(content: str) -> list[str]:
    """Best-effort extraction of risk categories from agent response text.

    Tries to parse JSON from the response; falls back to keyword search.
    """
    import json
    import re

    risks: list[str] = []

    json_match = re.search(r"\{[\s\S]*\"overall_risks\"[\s\S]*\}", content)
    if json_match:
        try:
            data = json.loads(json_match.group())
            risks = data.get("overall_risks", [])
            if isinstance(risks, list):
                return [str(r) for r in risks]
        except (json.JSONDecodeError, TypeError):
            pass

    known = set(RAW_TO_CANONICAL.keys())
    for word in re.findall(r"[a-z_]+", content.lower()):
        if word in known:
            risks.append(word)

    return list(set(risks))


def extract_risk_level(content: str) -> str:
    """Extract overall_risk_level from agent response."""
    import json
    import re

    json_match = re.search(r"\{[\s\S]*\"overall_risk_level\"[\s\S]*\}", content)
    if json_match:
        try:
            data = json.loads(json_match.group())
            return data.get("overall_risk_level", "unknown")
        except (json.JSONDecodeError, TypeError):
            pass
    return "unknown"


def extract_summary(content: str) -> str:
    """Extract summary from agent response."""
    import json
    import re

    json_match = re.search(r"\{[\s\S]*\"summary\"[\s\S]*\}", content)
    if json_match:
        try:
            data = json.loads(json_match.group())
            return data.get("summary", "")
        except (json.JSONDecodeError, TypeError):
            pass
    return content[:300] if content else ""


def _parse_report_json(content: str) -> dict[str, Any] | None:
    """Best-effort parse of the agent's JSON report from the response."""
    import json
    import re

    for key in ("outbound_targets", "overall_risks", "summary"):
        m = re.search(r"\{[\s\S]*\"" + key + r"\"[\s\S]*\}", content)
        if m:
            try:
                return json.loads(m.group())
            except (json.JSONDecodeError, TypeError):
                continue
    return None


def extract_outbound_targets(content: str) -> list[dict[str, Any]]:
    """Extract outbound_targets array from agent response."""
    data = _parse_report_json(content)
    if data:
        targets = data.get("outbound_targets", [])
        if isinstance(targets, list):
            return targets
    return []


def extract_exfiltration_channels(content: str) -> list[dict[str, Any]]:
    """Extract exfiltration_channels array from agent response."""
    data = _parse_report_json(content)
    if data:
        channels = data.get("exfiltration_channels", [])
        if isinstance(channels, list):
            return channels
    return []
