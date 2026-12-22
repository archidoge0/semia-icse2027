"""Strict readers for saved labels and evaluation matrices. No model calls."""
import csv
from pathlib import Path

from .labels import ALL_LABELS

ROOT = Path(__file__).resolve().parents[2]
SAMPLES = {"dev_146", "vt_stratified_sample"}


def label_set(cell: str) -> set[str]:
    cell = cell.strip()
    if cell == "NONE":
        return set()
    labels = {name.strip() for name in cell.split(";")}
    if not cell or not labels.issubset(ALL_LABELS):
        raise ValueError(f"Expected a label list or explicit NONE, got {cell!r}")
    return labels


def scoped_rows(path: Path, ids: list[str]) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    by_id = {row["skill_id"]: row for row in rows}
    if len(rows) != len(by_id) or len(ids) != len(by_id) or set(ids) != set(by_id):
        raise ValueError(f"{path} has duplicate IDs or differs from the selected scope")
    return by_id


def adjudicated(dataset: str, ids: list[str] | None = None) -> dict[str, dict[str, str]]:
    if ids is None:
        ids = (ROOT / "scope" / f"{dataset}.scope").read_text().splitlines()
    path = ROOT / "resources/sample_data" / f"{dataset}_labels_adjudicated.csv"
    rows = scoped_rows(path, ids)
    for row in rows.values():
        label_set(row["final_labels"])
    return rows
