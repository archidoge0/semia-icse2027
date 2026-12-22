"""Check saved study inputs and scores offline without updating tracked files."""
import csv
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output"


def run(script, *args):
    subprocess.run([sys.executable, "-B", ROOT / "scripts" / script, *args], check=True, cwd=ROOT)


def scope(name, count):
    ids = (ROOT / "scope" / f"{name}.scope").read_text().splitlines()
    if len(ids) != count or len(set(ids)) != count:
        raise ValueError(f"Expected {count} distinct IDs in {name}")
    return set(ids)


def csv_ids(path, key="skill_id"):
    with path.open(newline="", encoding="utf-8") as f:
        return [r[key] for r in csv.DictReader(f)]


def check_scopes():
    dev = scope("dev_146", 146)
    evaluation = scope("vt_stratified_sample", 541)
    audit = scope("fact_fidelity_54", 54)
    if dev & evaluation or not audit <= evaluation:
        raise ValueError("Unexpected scope overlap or sample membership")
    for sample, expected in (("dev_146", dev), ("vt_stratified_sample", evaluation)):
        ids = csv_ids(ROOT / f"resources/sample_data/{sample}_labels_adjudicated.csv")
        if len(ids) != len(expected) or set(ids) != expected:
            raise ValueError(f"Adjudicated labels do not match {sample}")
    cases = OUT / "witness_eval/cases.csv"
    ids = csv_ids(cases, "case_id")
    if len(ids) != 92 or len(set(ids)) != 92 or set(csv_ids(cases)) != audit:
        raise ValueError("Expected 92 witness cases covering the 54 audited skills")
    for who in "AB":
        if sorted(csv_ids(cases.with_name(f"ratings_{who}.csv"), "case_id")) != sorted(ids):
            raise ValueError(f"Witness rater {who} has different case IDs")
    print("Scopes verified: 146 dev, 541 evaluation, zero overlap, 54 audit", flush=True)


def main():
    check_scopes()
    results = OUT / "backend_eval"
    for entry in ("references.py", "baselines/supplement13/rescore.py",
                  "baselines/skillspector/compare.py", "direct_judge/compare.py", "summarize.py"):
        run(results / entry)
    run("paper/score_taxonomy.py")
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp)
        run("taxonomy/derive_dev_labels.py", "--output", dest)
        for name in ("dev_146_table_i_labels.csv", "dev_146_table_i_evidence.csv"):
            if (dest / name).read_bytes() != (OUT / "taxonomy" / name).read_bytes():
                raise ValueError(f"Table I mismatch in {name}")
        audit = OUT / "fact_fidelity/fidelity-54"
        shutil.copytree(audit, dest / "audit")
        run("aggregate/fidelity_54_score.py", "--dir", dest / "audit")
        for name in ("metrics.csv", "table.md"):
            if (dest / "audit" / name).read_bytes() != (audit / name).read_bytes():
                raise ValueError(f"Fact audit mismatch in {name}")
    run("aggregate/witness_eval_score.py")
    run("paper/score_external.py")


if __name__ == "__main__":
    main()
