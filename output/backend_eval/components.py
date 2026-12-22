"""Rebuild the initial Opus candidates and score both ablations without LLM calls."""
from __future__ import annotations
import csv, json, sys, tempfile
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE / "opus46"
sys.path[:0] = [str(HERE), str(ROOT / "src"), str(ROOT)]
from unpack import verify
from score import CATEGORIES, metrics
from scripts.labeling.resolve_dev import NAMES
from semia_audit.stage3_detect import run_stage3

def read(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))

def write(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def score_initial():
    archive = BASE / "frozen"
    base = BASE
    rules = ROOT / "docs/semia_audit/skill_dl_static_analysis.dl"
    assert rules.read_bytes() == (base / "frozen/rules.dl").read_bytes()
    valid, blobs = verify(archive)
    runs = {r["skill_id"]: r for r in map(json.loads,(archive/"runs.jsonl").read_text().splitlines())}
    reviewed = read(base / "selection.csv")
    ids = (ROOT/"scope/vt_stratified_sample.scope").read_text().splitlines()
    assert [r["skill_id"] for r in reviewed] == ids
    assert len(ids) == len(valid) == 541

    with tempfile.TemporaryDirectory() as tmp:
        def initial(sid):
            r = runs[sid]
            first = r["iterations"][0]
            assert first["iteration"] == 0 and first["valid"]
            key = first["source_sha256"]
            if not r["first_attempt_valid"]:
                return "", "NONE"
            d = Path(tmp) / sid.replace("/", "__")
            d.mkdir()
            (d/"stage2_skill_facts.dl").write_text(blobs[key])
            run_stage3(sid, Path(tmp))
            codes = {NAMES[p["label"]] for p in read(d/"stage3_labels.csv")}
            return key, ";".join(c for c in CATEGORIES if c in codes) or "NONE"
        with ThreadPoolExecutor(6) as ex:
            seeds = list(ex.map(initial,ids))
    rows = []
    summary = []
    for x,(key,p) in zip(reviewed,seeds,strict=True):
        sid = x["skill_id"]
        assert valid[sid] == x["sha256"]
        one = runs[sid]["first_attempt_valid"]
        assert one == (runs[sid]["iterations"][0]["attempts"] == 1)
        rows.append(dict(skill_id=sid,final=x["gold"],initial_valid=int(one),
                         initial_sha256=key,single_pass=p if one else "NONE",
                         full=x["prediction"]))
    for key in ["final"]:
        for version in ["single_pass","full"]:
            records = [dict(skill_id=r["skill_id"],gold=r[key],prediction=r[version]) for r in rows]
            for item in metrics(records):
                summary.append(dict(reference=key,version=version,**item))
                if item["category"] == "overall":
                    print(summary[-1])
    print("Valid on first response",sum(r["initial_valid"] for r in rows))
    write(HERE / "opus_components.csv",rows)
    write(HERE / "component_metrics.csv",summary)

if __name__ == "__main__":
    score_initial()

