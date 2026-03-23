"""Build a DetectReport from raw detector output (Soufflé TSV or Python sets)."""

from __future__ import annotations

from .fact_db import FactDB
from .types import (
    DETECTOR_DESCRIPTION,
    DETECTOR_SEVERITY,
    DetectFinding,
    DetectReport,
)

ALL_DETECTORS = ("MHG", "DAT", "HPSC", "SLRO", "DEP", "UMA", "UCI", "IEC")


def build_report(
    skill_id: str,
    hits: dict[str, set[str]],
    db: FactDB,
) -> DetectReport:
    """Convert raw detector hits into a structured report.

    *hits* maps detector name → set of node_ids that triggered.
    """
    findings: list[DetectFinding] = []
    for detector in ALL_DETECTORS:
        for node_id in sorted(hits.get(detector, ())):
            meta = db.node_meta.get(node_id, {})
            findings.append(DetectFinding(
                detector=detector,
                node_id=node_id,
                action=str(meta.get("action", "")),
                intrinsic=str(meta.get("intrinsic", "")),
                severity=DETECTOR_SEVERITY.get(detector, "unknown"),
                description=DETECTOR_DESCRIPTION.get(detector, ""),
                line=meta.get("line"),  # type: ignore[arg-type]
            ))

    return DetectReport(
        skill_id=skill_id,
        findings=findings,
        fact_summary=db.summary(),
    )
