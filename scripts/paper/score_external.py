"""Verify the 100-skill cross-ecosystem validation metrics offline."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.ext_markets.score import SOURCES, labels, prf  # noqa: E402

OUT = ROOT / "output/ext_markets"


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    sheets = OUT / "labels"
    rows = read(sheets / "adjudication.csv")
    gold = {r["skill_id"]: labels(r["final_labels"]) for r in rows if r["final_labels"]}
    if len(rows) != 100 or len(gold) != 100:
        raise ValueError("Expected 100 distinct adjudicated skills")
    raters = []
    for who in ("A", "B"):
        raw = [r for src in SOURCES for r in read(sheets / f"labels_{who}_{src}.csv")]
        votes = {r["skill_id"]: labels(r["labels"]) for r in raw}
        if len(raw) != 100 or votes.keys() != gold.keys() or any(
            labels(r[f"labels_{who}"]) != votes[r["skill_id"]] for r in rows
        ):
            raise ValueError(f"Rater {who} does not match the adjudication sheet")
        raters.append({k for k, v in votes.items() if v})
    a, b = raters
    observed = 1 - len(a ^ b) / len(gold)
    chance = (len(a)*len(b) + (100-len(a))*(100-len(b))) / 100**2
    print(f"gold={sum(map(bool, gold.values()))}, kappa={(observed-chance)/(1-chance):.3f}")
    pred = {s: {r["label"] for r in read(OUT / "ext_markets" / s.replace("/", "__")
                                         / "stage3_labels.csv")} for s in gold}
    archive = {r["source"]: r for r in read(OUT / "external_metrics.csv")}
    for src in ("overall", *SOURCES):
        ids = [s for s in gold if src == "overall" or s.startswith(f"ext-{src}/")]
        score = prf(ids, gold, pred)
        if len(ids) != (100 if src == "overall" else 20) or any(
            float(archive[src][k]) != v for k, v in score.items()
        ):
            raise ValueError(f"{src}: mismatch with recorded external metrics")
        print(f"{src:12} n={len(ids)}  P={score['precision']:.1%}  R={score['recall']:.1%}  F1={score['f1']:.1%}")


if __name__ == "__main__":
    main()
