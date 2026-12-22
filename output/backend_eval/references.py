"""Validate the adjudicated labels against the annotator sheets and saved predictions."""
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OPUS = HERE / "opus46"
sys.path[:0] = [str(ROOT), str(HERE)]
from score import categories, CATEGORIES, metrics
from scripts.labeling.resolve_dev import parse


def indexed(path, ids):
    with path.open() as f:
        rows = list(csv.DictReader(f))
    result = {r["skill_id"]: r for r in rows}
    if len(rows) != len(result) or set(result) != ids:
        raise ValueError(f"Unexpected or duplicate skill IDs in {path}")
    return result


def check():
    ids = set((ROOT/"scope/vt_stratified_sample.scope").read_text().splitlines())
    data = ROOT / "resources/sample_data"
    sheets = [indexed(data/f"vt_stratified_sample_labels_{tag}.csv", ids) for tag in "AB"]
    final = indexed(data/"vt_stratified_sample_labels_adjudicated.csv", ids)
    selected = indexed(OPUS/"selection.csv", ids)
    matrix = indexed(HERE/"baselines/supplement13/predictions.csv", ids)
    components = indexed(HERE/"opus_components.csv", ids)
    with (OPUS/"frozen/runs.jsonl").open() as f:
        runs = {r["skill_id"]:r for r in map(json.loads, f)}
    for sid in ids:
        row, comp, ref, run = final[sid], components[sid], matrix[sid], runs[sid]
        if [parse(sheet[sid]["labels"]) for sheet in sheets] != [parse(row["labels_A"]), parse(row["labels_B"])]:
            raise ValueError(f"Annotator labels changed for {sid}")
        gold = parse(row["final_labels"])
        if not (gold == categories(selected[sid]["gold"]) == categories(comp["final"])
                and bool(gold) == bool(int(ref["final"]))):
            raise ValueError(f"Adjudicated reference mismatch for {sid}")
        first = run["iterations"][0]
        valid = run["first_attempt_valid"]
        if not (ref["document_sha256"] == run["components"]["document"]
                and comp["full"] == selected[sid]["prediction"]
                and int(comp["full"] != "NONE") == int(ref["opus46"])
                and int(comp["initial_valid"]) == valid
                and comp["initial_sha256"] == (first["source_sha256"] if valid else "")
                and (valid or comp["single_pass"] == "NONE")):
            raise ValueError(f"Prediction or input mismatch for {sid}")
    actual = list(metrics(list(selected.values())))
    with (OPUS/"metrics.csv").open() as f:
        if list(csv.DictReader(f)) != [{k:str(v) for k,v in r.items()} for r in actual]:
            raise ValueError("Opus scores disagree with the saved results")
    if (OPUS/"frozen/rules.dl").read_bytes() != (ROOT/"docs/semia_audit/skill_dl_static_analysis.dl").read_bytes():
        raise ValueError("Detector snapshot mismatch")
    from collections import Counter
    outcomes = Counter(r["stop_reason"] for r in runs.values())
    if outcomes != {"threshold":27, "exhausted":514}:
        raise ValueError(f"Unexpected Opus outcomes {outcomes}")
    print(f"{actual[0]['positive']} risky skills; Opus 4.6 F1 {actual[0]['F1']:.2f}% on {len(ids)} skills.")


if __name__ == "__main__":
    check()
