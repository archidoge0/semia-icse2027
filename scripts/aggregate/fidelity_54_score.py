"""Score the 54-skill security-fact fidelity study.

Reads the adjudicated sheets in output/fact_fidelity/fidelity-54 (see LABELING_GUIDE.md):
  step1_reference.csv  reference (SEMIA final) facts: Supported, Unsupported, or not_security
  step1_missed.csv     security facts the reference missed (keep = yes, no duplicate_of)
  step2_mapping.csv    the other extractions' facts mapped to a ground-truth id, wrong, or not_security
                       (rows labeled new must be added to step1_missed.csv and remapped first)
  facts_HIDDEN.csv     which extractions produced each fact
Ground truth = Supported reference facts + kept missed facts. Per extraction:
  precision = correct security facts / its security facts (not_security excluded)
  recall    = ground-truth facts it expresses / ground-truth facts
A fact that is literally a reference fact takes the reference fact's answer.
Agreement (Cohen's kappa) is reported from the A and B sheets of each step.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fidelity_54_sheets import ANNOTATORS, DIR, ground_truth, read  # noqa: E402

SYSTEMS = ("semia_initial", "semia_final", "deepseek", "sonnet", "gpt54", "gpt53")
REFERENCE = "semia_final"
SYSTEM_NAME = {"semia_initial": "SEMIA single-pass", "semia_final": "SEMIA final",
               "deepseek": "DeepSeek-v4-pro", "sonnet": "Sonnet 4.6",
               "gpt54": "GPT-5.4", "gpt53": "GPT-5.3"}
KINDS = ("ACTION", "SECRET", "GATE", "FLOW")
KIND_NAME = {"ACTION": "Action", "SECRET": "Secret", "GATE": "Gate", "FLOW": "Flow"}
METRIC_FIELDS = ("system", "kind", "n_facts", "correct", "wrong", "precision",
                 "n_ground_truth", "expressed", "missed", "recall", "f1")


def kappa(a: list[str], b: list[str]) -> tuple[float, float]:
    """Cohen's kappa and raw agreement."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in ca) / (n * n)
    return ((po - pe) / (1 - pe) if pe < 1 else 1.0), po


def mapping_category(gt: str) -> str:
    return gt if gt in ("wrong", "not_security", "new") else "mapped"


def outcomes(d: Path) -> tuple[dict[str, str], dict[str, tuple[str, str | None]]]:
    """Return ground truth (id -> kind) and fact id -> (kind, gt id | 'wrong' | None)."""
    gt = {g["gt_id"]: g["kind"] for g in ground_truth(d)}
    ref = read(d / "step1_reference.csv")
    answers = {"Supported", "Unsupported", "not_security"}
    bad = [r["fact_id"] for r in ref if r["answer"] not in answers]
    if bad:
        raise SystemExit(f"step1_reference.csv: answer must be one of {sorted(answers)}: {bad[:5]}")
    outcome = {"Supported": lambda f: f, "Unsupported": lambda f: "wrong", "not_security": lambda f: None}
    target = {r["fact_id"]: (r["kind"], outcome[r["answer"]](r["fact_id"])) for r in ref}
    for m in read(d / "step2_mapping.csv"):
        g = m["gt"].strip()
        if not g:
            raise SystemExit(f"step2_mapping.csv: {m['fact_id']} has no gt")
        if g == "new":
            raise SystemExit(f"step2_mapping.csv: {m['fact_id']} is still 'new'; add it to step1_missed.csv "
                             "and map it to that gt_id")
        if g == "not_security":
            target[m["fact_id"]] = (m["kind"], None)
        elif g == "wrong" or g in gt:
            target[m["fact_id"]] = (m["kind"], g)
        else:
            raise SystemExit(f"step2_mapping.csv: {m['fact_id']}: gt {g!r} is not wrong, not_security, "
                             "or a ground-truth id")
    return gt, target


def agreement(d: Path) -> list[str]:
    lines = []
    for name, field, cat in (("step1_reference", "answer", str), ("step2_mapping", "gt", mapping_category)):
        paths = [d / f"{name}_{a}.csv" for a in ANNOTATORS]
        if not all(p.exists() for p in paths):
            continue
        a, b = ([r[field].strip() for r in read(p)] for p in paths)
        k, po = kappa(a, b)
        lines.append(f"- {name}: Cohen's kappa {k:.3f}, raw agreement {po:.3f} (n={len(a)})")
        if cat is mapping_category:
            k, po = kappa([cat(x) for x in a], [cat(x) for x in b])
            lines.append(f"- {name}, wrong / not_security / new / mapped only: kappa {k:.3f}, raw agreement {po:.3f}")
    return lines


def score(d: Path) -> None:
    gt, target = outcomes(d)
    systems = {f["fact_id"]: set(f["systems"].split(";")) for f in read(d / "facts_HIDDEN.csv")}
    counts = {s: {"correct": Counter(), "wrong": Counter()} for s in SYSTEMS}
    expressed: dict[str, set[str]] = {s: set() for s in SYSTEMS}
    for f, (kind, t) in target.items():
        if t is None:
            continue
        for s in systems[f] & set(SYSTEMS):
            counts[s]["wrong" if t == "wrong" else "correct"][kind] += 1
            if t != "wrong":
                expressed[s].add(t)
    rows, table = [], {}
    for s in SYSTEMS:
        for kind in (*KINDS, "ALL"):
            ok = sum(n for k, n in counts[s]["correct"].items() if kind in ("ALL", k))
            bad = sum(n for k, n in counts[s]["wrong"].items() if kind in ("ALL", k))
            entries = {g for g, k in gt.items() if kind in ("ALL", k)}
            hit = len(entries & expressed[s])
            p = ok / (ok + bad) if ok + bad else float("nan")
            r = hit / len(entries) if entries else float("nan")
            row = {"system": s, "kind": kind, "n_facts": ok + bad, "correct": ok, "wrong": bad,
                   "precision": p, "n_ground_truth": len(entries), "expressed": hit,
                   "missed": len(entries) - hit, "recall": r,
                   "f1": 2 * p * r / (p + r) if p + r > 0 else float("nan")}
            rows.append(row)
            table[(s, kind)] = row
    with (d / "metrics.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=METRIC_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows({k: (f"{v:.4f}" if isinstance(v, float) else v) for k, v in r.items()} for r in rows)
    (d / "table.md").write_text(render(table, agreement(d)), encoding="utf-8")
    print((d / "table.md").read_text())


def render(table: dict, agree: list[str]) -> str:
    def pct(x: float) -> str:
        return "n/a" if x != x else f"{100 * x:.1f}%"  # noqa: PLR0124

    ref = table[(REFERENCE, "ALL")]
    lines = [f"Security facts only. Ground truth: {ref['n_ground_truth']} facts "
             f"({ref['expressed']} from the reference, {ref['missed']} missed by it).", "",
             "| System | Wrong | Precision | Missed | Recall | F1 |", "|---|---|---|---|---|---|"]
    for s in SYSTEMS:
        r = table[(s, "ALL")]
        lines.append(f"| {SYSTEM_NAME[s]} | {r['wrong']}/{r['n_facts']} | {pct(r['precision'])} "
                     f"| {r['missed']}/{r['n_ground_truth']} | {pct(r['recall'])} | {pct(r['f1'])} |")
    for title, field, num, den in (("Precision", "precision", "correct", "n_facts"),
                                   ("Recall", "recall", "expressed", "n_ground_truth")):
        lines += ["", f"**{title} by fact kind**", "",
                  "| System | " + " | ".join(KIND_NAME[k] for k in KINDS) + " |",
                  "|---|" + "---|" * len(KINDS)]
        for s in SYSTEMS:
            cells = [f"{pct(table[(s, k)][field])} ({table[(s, k)][num]}/{table[(s, k)][den]})"
                     if table[(s, k)][den] else "n/a" for k in KINDS]
            lines.append(f"| {SYSTEM_NAME[s]} | " + " | ".join(cells) + " |")
    if agree:
        lines += ["", "**Agreement between A and B (before adjudication)**", "", *agree]
    return "\n".join(lines) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", type=Path, default=DIR)
    args = ap.parse_args()
    score(args.dir.resolve())


if __name__ == "__main__":
    main()
