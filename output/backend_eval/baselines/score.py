"""Score the bundled matrix offline using only the Python standard library."""

import csv
import hashlib
import io
from pathlib import Path

HERE = Path(__file__).resolve().parent
MATRIX_SHA256 = "f3f6b34489c04ef68547bde8f7bda3012f681ff3ba951e62d1d78e6d7da7c6c6"
REFERENCES = ("final",)
ACADEMIC = ("skillscan", "skillsieve_l1", "skillsieve_final")
COHORTS = {"full": (541, ("opus46", "vt", "clawscan", *ACADEMIC))}


def load():
    content = (HERE / "predictions.csv").read_bytes()
    if hashlib.sha256(content).hexdigest() != MATRIX_SHA256:
        raise ValueError("Binary matrix differs from the archived extraction")
    rows = list(csv.DictReader(io.StringIO(content.decode())))
    if len(rows) != 541 or len({r["skill_id"] for r in rows}) != 541:
        raise ValueError("Expected 541 unique skill IDs")
    methods = {"opus46", "vt", "clawscan", *ACADEMIC, "historical_direct"}
    for row in rows:
        for k in (*REFERENCES, *methods):
            row[k] = {"1": 1, "0": 0, "NA": None}[row[k]]
    if [sum(r[k] for r in rows) for k in REFERENCES] != [233]:
        raise ValueError("Unexpected binary reference counts")
    return rows


def score(rows):
    metrics, misses = [], []
    for ref in REFERENCES:
        for cohort, (size, methods) in COHORTS.items():
            paired = [r for r in rows if all(r[m] is not None for m in methods)]
            if len(paired) != size:
                raise ValueError(f"Unexpected size for {cohort}")
            positive = sum(r[ref] for r in paired)
            for method in methods:
                predicted = sum(r[method] for r in paired)
                tp = sum(r[ref] * r[method] for r in paired)
                fp, fn = predicted - tp, positive - tp
                metrics.append(dict(
                    reference=ref, cohort=cohort, method=method, n=size, positive=positive,
                    predicted=predicted, tp=tp, fp=fp, fn=fn, tn=size-tp-fp-fn,
                    precision_pct=f"{100*tp/predicted:.4f}", recall_pct=f"{100*tp/positive:.4f}",
                    f1_pct=f"{200*tp/(predicted+positive):.4f}",
                ))
            if "skillscan" in methods:
                for sieve in ("skillsieve_l1", "skillsieve_final"):
                    both = [r for r in paired if r[ref] and not r["skillscan"] and not r[sieve]]
                    hits = sum(r["opus46"] for r in both)
                    misses.append(dict(
                        reference=ref, cohort=cohort, skillsieve_rule=sieve, n=size,
                        positive=positive, missed_by_both=len(both), found_by_opus46=hits,
                        missed_by_opus46=len(both)-hits,
                    ))
    return metrics, misses


def check_or_write(name, rows, write):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    content = stream.getvalue().encode()
    path = HERE / name
    if write:
        path.write_bytes(content)
    elif path.read_bytes() != content:
        raise SystemExit(f"Scores differ from {name}")
    print(f"{name} ({len(rows)} rows)")
