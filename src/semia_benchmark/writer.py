"""CSV writer for benchmark output.

Writes enriched skill records to a UTF-8, comma-delimited CSV using the
canonical column order defined in docs/benchmark-schema.md.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

# Canonical CSV column order — must match docs/benchmark-schema.md.
CSV_COLUMNS = [
    "skill_id",
    "name",
    "description",
    "source_url",
    "source_type",
    "collected_at",
    "collector_version",
    "snapshot_tag",
    "raw_metadata_url",
    "binary_label",
    "multi_label",
    "label_source_url",
]


def write_benchmark_csv(records: list[dict[str, Any]], output_path: Path) -> int:
    """Write enriched skill records to a UTF-8 CSV at output_path.

    Creates parent directories as needed. Uses csv.DictWriter with the
    canonical CSV_COLUMNS fieldnames; extra keys in records are ignored.

    Performs a full rewrite each time it is called so that the file on disk
    is always in a valid, self-consistent state (header + all rows).

    Args:
        records: List of dicts with keys matching CSV_COLUMNS (as returned
            by enrich_skills()).
        output_path: Destination file path.

    Returns:
        Number of data rows written (excludes header).
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(records)
    return len(records)


def read_benchmark_csv(csv_path: Path) -> list[dict[str, str]]:
    """Read an existing benchmark CSV and return its rows as dicts.

    Used by the collector to recover accumulated records on resume.
    Returns an empty list if the file does not exist or is empty.

    Args:
        csv_path: Path to the CSV file to read.

    Returns:
        List of row dicts keyed by column name.
    """
    if not csv_path.exists():
        return []
    with open(csv_path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        return list(reader)
