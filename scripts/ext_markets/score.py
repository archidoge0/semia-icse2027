"""Scoring helpers and CLI for the 100-skill cross-ecosystem validation study."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output/ext_markets"
SOURCES = ("openai", "composio", "skillssh", "anthropic", "huggingface")


def labels(cell: str) -> frozenset[str]:
    cell = cell.strip()
    return frozenset() if cell in ("", "NONE") else frozenset(x for x in cell.split(";") if x)


def prf(ids: list[str], gold: dict, pred: dict) -> dict:
    tp = sum(1 for s in ids if gold[s] and pred[s])
    fp = sum(1 for s in ids if not gold[s] and pred[s])
    fn = sum(1 for s in ids if gold[s] and not pred[s])
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "precision": round(p, 4), "recall": round(r, 4), "f1": round(f, 4)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--labels-dir", type=Path, default=OUT / "labels")
    ap.add_argument("--runs-dir", type=Path, default=OUT / "ext_markets")
    args = ap.parse_args()
    with (args.labels_dir / "adjudication.csv").open(newline="", encoding="utf-8") as fh:
        adj = list(csv.DictReader(fh))
    gold = {r["skill_id"]: labels(r["final_labels"]) for r in adj if r["final_labels"]}
    pred = {
        s: frozenset(
            r["label"]
            for r in csv.DictReader((args.runs_dir / s.replace("/", "__") / "stage3_labels.csv").open(encoding="utf-8"))
        )
        for s in gold
    }
    for src in ("overall", *SOURCES):
        ids = [s for s in gold if src == "overall" or s.startswith(f"ext-{src}/")]
        r = prf(ids, gold, pred)
        print(f"{src:12} n={len(ids)}  P {r['precision']:.1%}  R {r['recall']:.1%}  F1 {r['f1']:.1%}")


if __name__ == "__main__":
    main()
