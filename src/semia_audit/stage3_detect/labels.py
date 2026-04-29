"""Map Souffle output relations to labels and produce CSV."""

from __future__ import annotations

import csv
import io
from pathlib import Path

from semia_audit.labels import LABEL_RELATIONS, LABEL_SEVERITY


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
