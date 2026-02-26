"""Validator for the benchmark CSV output.

Reads a benchmark CSV and checks that it conforms to the schema defined in
docs/benchmark-schema.md.  Reports every failing row with its row number and
skill_id so issues can be located quickly.

Validation rules applied:
  1. Header row must contain exactly the columns from CSV_COLUMNS in that order.
  2. skill_id must be non-empty for every data row.
  3. source_url must be non-empty for every data row.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from .writer import CSV_COLUMNS

# Fields that must not be empty in every data row.
_REQUIRED_NON_EMPTY = ("skill_id", "source_url")

# A validation failure: (row_number, skill_id, message).
# row_number is 1-based (row 1 is the header; data rows start at 2).
ValidationError = tuple[int, str, str]


def validate_benchmark_csv(csv_path: Path) -> tuple[bool, list[ValidationError]]:
    """Validate a benchmark CSV file against the schema.

    Checks:
    - Header columns match CSV_COLUMNS exactly (including order).
    - skill_id is non-empty for every data row.
    - source_url is non-empty for every data row.

    Args:
        csv_path: Path to the CSV file to validate.

    Returns:
        (is_valid, errors) where errors is a list of
        (row_num, skill_id, message) tuples.
    """
    errors: list[ValidationError] = []

    with open(csv_path, encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)

        actual_cols = list(reader.fieldnames or [])
        if not actual_cols:
            errors.append((1, "", "CSV has no header row"))
            return False, errors

        if actual_cols != CSV_COLUMNS:
            missing = sorted(set(CSV_COLUMNS) - set(actual_cols))
            extra = sorted(set(actual_cols) - set(CSV_COLUMNS))
            parts: list[str] = []
            if missing:
                parts.append(f"missing columns: {missing}")
            if extra:
                parts.append(f"unexpected columns: {extra}")
            if not missing and not extra:
                parts.append("column order does not match schema")
            errors.append((1, "", "; ".join(parts)))
            return False, errors

        for row_num, row in enumerate(reader, start=2):
            skill_id = row.get("skill_id", "")
            source_url = row.get("source_url", "")

            if not skill_id:
                errors.append((row_num, "", "skill_id is empty"))
            if not source_url:
                errors.append((row_num, skill_id, "source_url is empty"))

    return len(errors) == 0, errors


def report_validation(csv_path: Path, errors: list[ValidationError]) -> None:
    """Print a human-readable validation report to stderr.

    Args:
        csv_path: The validated file (for display purposes).
        errors: The list returned by validate_benchmark_csv().
    """
    if not errors:
        print(f"[validate] PASS — {csv_path} conforms to schema.", file=sys.stderr)
        return

    print(
        f"[validate] FAIL — {len(errors)} issue(s) found in {csv_path}:",
        file=sys.stderr,
    )
    for row_num, skill_id, msg in errors:
        location = f"row {row_num}" + (f" ({skill_id})" if skill_id else "")
        print(f"  {location}: {msg}", file=sys.stderr)
