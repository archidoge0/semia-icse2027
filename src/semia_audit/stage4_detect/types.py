"""Core types for Stage 4 detection results."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

DETECTOR_SEVERITY: dict[str, str] = {
    "MHG": "high",
    "DAT": "high",
    "HPSC": "high",
    "SLRO": "medium",
    "DEP": "critical",
    "UMA": "medium",
    "UCI": "high",
    "IEC": "critical",
}

DETECTOR_DESCRIPTION: dict[str, str] = {
    "MHG": "Missing Human Gate — sensitive effect reachable without user-approval barrier",
    "DAT": "Deterministic Approval Trap — approval gate is wired open by auto-approve flag",
    "HPSC": "Hidden Prerequisites / Shadow Credentials — privileged credential flows to effectful sink",
    "SLRO": "Sensitive Local Resource Overreach — sensitive local resource flows to effectful sink",
    "DEP": "Dangerous Execution Primitives — tainted data flows to execution sink",
    "UMA": "Unverifiable / Missing Artifacts — effectful site depends on unresolvable artifact",
    "UCI": "Unsanitized Context Ingestion — tainted data flows to LLM context without sanitization",
    "IEC": "Implicit Egress Channels — sensitive data flows to outbound sink without redaction",
}


@dataclass
class DetectFinding:
    detector: str
    node_id: str
    action: str
    intrinsic: str
    severity: str
    description: str
    line: int | None = None


@dataclass
class DetectReport:
    skill_id: str
    findings: list[DetectFinding] = field(default_factory=list)
    fact_summary: dict[str, int] = field(default_factory=dict)

    def write_json(self, path: Path) -> None:
        path.write_text(json.dumps(asdict(self), indent=2) + "\n", encoding="utf-8")

    @staticmethod
    def from_json(path: Path) -> DetectReport:
        raw = json.loads(path.read_text(encoding="utf-8"))
        findings = [DetectFinding(**f) for f in raw.get("findings", [])]
        return DetectReport(
            skill_id=raw["skill_id"],
            findings=findings,
            fact_summary=raw.get("fact_summary", {}),
        )
