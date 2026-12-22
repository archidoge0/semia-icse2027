"""Summarize witness ratings (output/witness_eval/ratings_{A,B}.csv)."""
import csv
import statistics
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "output/witness_eval"


def load(who):
    p = OUT / f"ratings_{who}.csv"
    rows = [r for r in csv.DictReader(open(p)) if r["explains_risk"].strip()]
    for r in rows:
        r["explains_risk"] = r["explains_risk"].strip().lower()
        r["localizes_source"] = r["localizes_source"].strip().lower()
        r["actionable_1to5"] = int(r["actionable_1to5"])
    return {r["case_id"]: r for r in rows}


def summary(name, rows):
    n = len(rows)
    e = Counter(r["explains_risk"] for r in rows.values())
    loc = sum(r["localizes_source"] == "yes" for r in rows.values())
    act = [r["actionable_1to5"] for r in rows.values()]
    print(f"{name}: n={n}  explains yes/partial/no = {e['yes']}/{e['partial']}/{e['no']}  "
          f"localizes = {loc}/{n} ({loc/n*100:.1f}%)  actionable mean = {statistics.mean(act):.2f}, "
          f">=4: {sum(a >= 4 for a in act)}/{n}")


def main():
    A = load("A")
    summary("A", A)
    if (OUT / "ratings_B.csv").exists():
        B = load("B")
        if B:
            summary("B", B)
            both = sorted(set(A) & set(B))
            for col in ("explains_risk", "localizes_source"):
                agree = sum(A[c][col] == B[c][col] for c in both)
                print(f"agreement {col}: {agree}/{len(both)} ({agree/len(both)*100:.1f}%)")
            close = sum(abs(A[c]["actionable_1to5"] - B[c]["actionable_1to5"]) <= 1 for c in both)
            print(f"actionable within 1 point: {close}/{len(both)}")


if __name__ == "__main__":
    main()
