"""Score archived predictions on both references, on the full reviewed benchmark."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
import argparse
import csv
import json
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE/"opus46"
sys.path.insert(0, str(HERE))
from score import metrics, categories, CATEGORIES
from unpack import verify

# Official provider standard list prices (USD per 1M tokens).
PRICES = {
    "opus46": dict(uncached=5.00, write=6.25, cached=0.50, out=25.00, anthropic=True),
    "sonnet": dict(uncached=3.00, write=3.75, cached=0.30, out=15.00, anthropic=True),
    "gpt53": dict(uncached=1.75, cached=0.175, out=14.00, anthropic=False),
    "gpt54": dict(uncached=2.50, cached=0.25, out=15.00, anthropic=False),
    "dpsk": dict(uncached=1.32, cached=0.044, out=3.96, anthropic=False),
}

def read(f):
    with f.open() as data:
        return list(csv.DictReader(data))

def lines(f):
    with f.open() as data:
        for line in data:
            yield json.loads(line)

def write(f, rows):
    with f.open("w", newline="") as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def get_runs(root, name):
    folder = root/name
    data = folder/"frozen"
    selected,_ = verify(data)
    rows = read(folder/"selection.csv")
    assert len(selected)==len(rows)==len(set(x["skill_id"] for x in rows))
    assert all(selected[r["skill_id"]]==(r["sha256"] or None) for r in rows)
    runs = list(lines(data/"runs.jsonl"))
    calls = list(lines(data/"usage.jsonl"))
    retry = folder/"retry_usage.jsonl"
    if retry.exists():
        previous = {r["run_id"] for r in calls}
        for r in lines(retry):
            assert r["status"]=="failed" and r["run_id"] not in previous
            calls.append(r)
            previous.add(r["run_id"])
    ids=set(selected)
    # Only documented unavailable runs may be scored as no alert.
    unavailable = {r["skill_id"]:int(r["logged_invocations"])
                   for r in read(root/"unavailable.csv") if r["backend"]==name}
    absent = Counter(r["skill_id"] for r in calls if r["skill_id"] not in ids)
    if absent != unavailable or ids.intersection(unavailable) or len(ids) + len(unavailable) != 541:
        raise ValueError(f"{name}: only documented unavailable attempts may receive no alerts")
    logs=[r for r in calls if r["skill_id"] in ids]
    times=defaultdict(float)
    for r in logs:
        times[r["skill_id"]]+=r["seconds"]
    if (data/"pacing.json").exists():
        for sid,wait in json.loads((data/"pacing.json").read_text()).items():
            if sid in times:
                times[sid]-=wait
                assert times[sid]>0
    assert set(times)==ids
    pacing = json.loads((data/"pacing.json").read_text()) if (data/"pacing.json").exists() else {}
    full_seconds = (sum(r["seconds"] for r in calls)-sum(pacing.values()))/541
    outcome=Counter(m["stop_reason"] for m in runs)
    dist=[1-m["iterations"][m["selected_iteration"]]["score"] for m in runs if m["completed"]]
    stats=dict(backend=name,skills=len(ids),valid=len(dist),threshold=outcome["threshold"],
               exhausted=outcome["exhausted"],truncated=outcome["truncated"],
               failed=outcome["no_valid_candidate"],distance=round(mean(dist),6),
               rounds=round(mean(len(m["iterations"]) for m in runs),4),
               seconds=round(mean(times.values()),3),full_seconds=round(full_seconds,3))
    assert len(dist)==sum(stats[k] for k in ("threshold","exhausted","truncated"))
    assert stats["valid"]+stats["failed"]==stats["skills"]
    all_calls=[c for r in logs for c in r["calls"]]
    billed=[c for c in all_calls if c.get("input_tokens") is not None and c.get("output_tokens") is not None]
    for cohort,use in [("all",billed),("followup",[c for c in billed if c["mode"]!="seed"])]:
        complete=[c for c in use if c.get("cache_read_input_tokens",c.get("input_cached_tokens")) is not None]
        hits=[c.get("cache_read_input_tokens",c.get("input_cached_tokens")) for c in complete]
        total=sum(c["input_tokens"]+(c.get("cache_creation_input_tokens") or 0)+(c.get("cache_read_input_tokens") or 0) for c in complete)
        assert sum(hits)<=total
        stats.update({cohort+"_"+k:v for k,v in dict(measured=len(use),with_cache_field=len(complete),
             hit_requests=sum(x>0 for x in hits),cached=sum(hits),input=total,
             cached_pct=round(100*sum(hits)/total,3) if total else None).items()})
    rate = PRICES[name]
    if rate["anthropic"]:
        uncached = sum(c["input_tokens"] for c in billed)
        writes = sum(c.get("cache_creation_input_tokens") or 0 for c in billed)
        reads = sum(c.get("cache_read_input_tokens") or 0 for c in billed)
        total_usd = (uncached * rate["uncached"] + writes * rate["write"]
                     + reads * rate["cached"] + sum(c["output_tokens"] for c in billed) * rate["out"]) / 1e6
    else:
        total_in = sum(c["input_tokens"] for c in billed)
        reads = sum(c.get("input_cached_tokens") or 0 for c in billed)
        total_usd = ((total_in - reads) * rate["uncached"] + reads * rate["cached"]
                     + sum(c["output_tokens"] for c in billed) * rate["out"]) / 1e6
    stats.update(requests=len(all_calls),output=sum(c["output_tokens"] for c in billed),
                 cost_usd=round(total_usd / 541, 2),
                 unavailable_skills=541-len(ids),unavailable_attempts=len(calls)-len(logs))
    return {r["skill_id"]:r["prediction"] for r in rows},stats

def collect(root, names):
    references={"final": {r["skill_id"]: r["gold"] for r in read(BASE/"selection.csv")}}
    scope=(HERE.parents[1]/"scope/vt_stratified_sample.scope").read_text().splitlines()
    if len(scope) != 541 or len(set(scope)) != 541 or list(references["final"]) != scope:
        raise ValueError("Expected one adjudicated reference for each of the 541 skills")
    if "opus46" not in names or len(set(names)) != len(names):
        raise ValueError("Expected distinct backends including opus46")
    pred={}
    perf=[]
    for name in names:
        pred[name],stats=get_runs(root,name)
        unavailable = {r["skill_id"] for r in read(root/"unavailable.csv") if r["backend"]==name}
        if set(pred[name]) != set(scope) - unavailable:
            raise ValueError(f"{name}: unexpected missing predictions")
        perf.append(stats)
    summary=[]
    for ref,labels in references.items():
        for name,p in pred.items():
            rows = [dict(skill_id=s, gold=labels[s], prediction=p.get(s, "NONE")) for s in scope]
            for item in metrics(rows):
                summary.append(dict(reference=ref, cohort="full", backend=name, **item))
    breakdown=[]
    for key,labels in references.items():
        for variant,remove_gold,remove_pred in [("MHG_only",set(),set(CATEGORIES)-{"MHG"}),
                                            ("ten_all_labels",set(),{"MHG"}),("ten_only",{"MHG"},{"MHG"})]:
            def drop(cell,types):
                return ";".join(sorted(categories(cell)-types)) or "NONE"
            rows=[dict(skill_id=s,gold=drop(labels[s],remove_gold),
                       prediction=drop(pred["opus46"][s],remove_pred)) for s in scope]
            breakdown.append(dict(reference=key,variant=variant,**next(metrics(rows))))
    figure = []
    for stats in perf:
        row, = [r for r in summary if r["reference"]=="final" and r["cohort"]=="full"
                and r["category"]=="overall" and r["backend"]==stats["backend"]]
        figure.append(dict(row, valid=stats["valid"], unavailable=stats["unavailable_skills"],
                           distance=stats["distance"], cost_usd=stats["cost_usd"],
                           seconds=stats["full_seconds"]))
    return {"figure10.csv": figure, "detector_groups.csv": breakdown,
            "backend_metrics.csv": summary, "synthesis.csv": perf}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate the four final CSVs")
    args = parser.parse_args()
    tables = collect(HERE, ["opus46", "sonnet", "gpt54", "gpt53", "dpsk"])
    for name, records in tables.items():
        path = HERE / name
        if args.write:
            write(path, records)
        elif read(path) != [{k: str(v) if v is not None else "" for k, v in r.items()} for r in records]:
            raise SystemExit(f"Score mismatch in {path}")
    for r in tables["figure10.csv"]:
        print(f"{r['backend']:<8}  n={r['skills']}  precision {r['P']:.2f}  recall {r['R']:.2f}  F1 {r['F1']:.2f}")
