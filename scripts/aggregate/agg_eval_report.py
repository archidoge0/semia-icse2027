"""Summarize a fresh evaluation without embedding historical paper numbers."""
import csv
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "output"


def table(path, columns):
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        if not set(columns) <= set(reader.fieldnames or []):
            raise ValueError(f"Unexpected columns in {path}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"No results in {path}")
    return ["| " + " | ".join(columns) + " |", "|" + "---|" * len(columns)] + [
        "| " + " | ".join(row[k] for k in columns) + " |" for row in rows
    ]


def main():
    stats = json.loads((OUT / "corpus_stats.json").read_text())
    agreement = json.loads((OUT / "iaa_stats.json").read_text())
    lines = [
        "# Fresh evaluation", "",
        f"{stats['stratified_sample_size']} skills, {stats['gt_positive_skills']} risky "
        f"and {stats['gt_clean_skills']} clean.", "",
        f"A/B category agreement: {agreement['agreed_pairs']} "
        f"of {agreement['category_pairs']}.", "",
    ]
    scores = ["system", "tp", "fp", "fn", "tn", "precision", "recall", "f1"]
    for title, name, cols in [
        ("Skill-level detection", "vt_stratified_sample_comparison_summary.csv", scores),
        ("Per-category recall", "per_category_recall.csv",
         ["category", "gt_instances", "detected", "recall"]),
        ("Ablations", "vt_stratified_sample_ablation_full_comparison_summary.csv", scores),
    ]:
        lines.extend(["## " + title, "", *table(OUT / name, cols), ""])
    target = OUT / "eval_report.md"
    target.write_text("\n".join(lines))
    print(f"Report written to {target}")


if __name__ == "__main__":
    main()
