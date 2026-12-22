"""Pack a completed Stage 3 run from ignored local logs. No provider calls."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE / "opus46"
sys.path[:0] = [str(HERE), str(ROOT), str(ROOT/"src")]
from score import CATEGORIES
from scripts.labeling.resolve_dev import NAMES
from semia_audit.stage3_detect.labels import parse_souffle_outputs

MODELS = {"sonnet":"claude-sonnet-4-6", "gpt54":"gpt-5.4", "gpt53":"gpt-5.3-codex", "dpsk":"deepseek-v4-pro"}
PROVIDERS = {"sonnet":"anthropic","gpt54":"openai-responses","gpt53":"openai-responses","dpsk":"openai"}
MASK = re.compile(r'(?i)\b(?:api[_-]?key|token|secret|auth(?:orization)?|bearer|password|private[_-]?key|access[_-]?key|passphrase|credentials?)\b[\s:\x22\x27=]{1,12}([a-zA-Z0-9+/.=_-]{15,})|\b[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{25,}\.[A-Za-z0-9_-]{20,}|\b0x[a-f0-9]{64}\b|\b(?:xox[bpra]-|sk_|sk-|ghp_|gitea_|AIza|github_pat_|AKIA)[0-9a-z_-]{16,}')

def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()

def lines(p):
    if p.exists():
        with p.open() as f:
            for line in f:
                yield json.loads(line)

def write_jsonl(path, rows):
    with path.open("w") as f:
        for item in rows:
            f.write(json.dumps(item, ensure_ascii=False, separators=(",",":"))+"\n")

def clean(h, text):
    assert sha(text) == h
    # Only redact quotation comments. A changed fact would change the experiment.
    cleaned = "".join(MASK.sub("[redacted]",line) if line.lstrip().startswith("//") else line
                      for line in text.splitlines(keepends=True))
    record = dict(sha256=h, sdl=cleaned)
    if text != cleaned:
        record["stored_sha256"] = sha(cleaned)
    return record

def pack(tag, source, dest, partial=False):
    root = source/tag/"stages"
    out = dest/tag
    refs = {r["skill_id"]:r for r in lines(BASE/"frozen/runs.jsonl")}
    ids = (ROOT/"scope/vt_stratified_sample.scope").read_text().splitlines()
    assert set(ids) == set(refs) and len(ids)==541
    assert (root/"skill_dl_static_analysis.dl").read_bytes() == (BASE/"frozen/rules.dl").read_bytes()
    assert (root/"skill_description_lang.dl").read_bytes() == (ROOT/"docs/semia_audit/skill_description_lang.dl").read_bytes()
    rows, metadata, calls, diagnostics, witnesses = [], [], [], [], []
    candidates = {}
    pacing = {}
    missing = []
    for sid in ids:
        d = root/sid.replace("/","__")
        normalized = source/tag/"normalized"/d.name
        if normalized.exists():
            assert not (d/"stage3_metadata.json").exists()
            assert (normalized/"stage2_measurements.jsonl").read_bytes()==(d/"stage2_measurements.jsonl").read_bytes()
            d=normalized
        state = d/"stage2_metadata.json"
        m = json.loads(state.read_text()) if state.exists() else {}
        ref = refs[sid]["components"]
        assert sha((d/"stage1_SKILLS_INLINED.md").read_text())==ref["document"]
        completed = (d/"stage3_metadata.json").exists()
        failed = m.get("stop_reason")=="no_valid_candidate"
        usage = list(lines(d/"stage2_measurements.jsonl"))
        pacing_time = sum(t["delay"] for t in lines(d/"pacing.jsonl"))
        if pacing_time:
            assert pacing_time <= sum(u["seconds"] for u in usage)
            pacing[sid] = pacing_time
        for u in usage:
            assert u["model"]==MODELS[tag] and u["provider"]==PROVIDERS[tag] and u["skill_id"]==sid
            if m:
                assert m["fingerprint"]==u["fingerprint"]
            assert all(c.get("response_model") in (None,MODELS[tag]) for c in u["calls"])
            calls.append(u)
        for e in lines(d/"stage2_validation_errors.jsonl"):
            diagnostics.append({**{k:e.get(k) for k in ("skill_id","iteration","attempt","mode","run_id","stop_reason")},
                                "errors":[i["code"] for i in e["errors"]]})
        if not completed and not failed:
            missing.append(sid)
            continue
        assert m["model"]==MODELS[tag] and m["provider"]==PROVIDERS[tag]
        assert m["skill_id"]==sid and not m.get("pending_candidate")
        assert m["completed"] == completed and completed != failed
        assert all(m["components"][k]==v for k,v in ref.items() if k!="backend")
        assert usage and len(m["iterations"])<=5
        for it in m["iterations"]:
            if it["valid"]:
                text = (d/("stage2_skill_facts_%d.dl" % it["iteration"])).read_text()
                h = it["source_sha256"]
                candidates[h] = clean(h,text)
        labels, h = [], ""
        if completed:
            h = m["iterations"][m["selected_iteration"]]["source_sha256"]
            assert h==sha((d/"stage2_skill_facts.dl").read_text())
            s3 = json.loads((d/"stage3_metadata.json").read_text())
            assert sha((d/"stage3_labels.csv").read_text())==s3["labels_sha256"]
            with (d/"stage3_labels.csv").open() as f:
                labels = list(csv.DictReader(f))
            assert labels==parse_souffle_outputs(d/"stage3_souffle_output",sid)
            witnesses.extend(labels)
        else:
            assert len(m["iterations"])==5 and not any(i["valid"] for i in m["iterations"])
        pred={NAMES[l["label"]] for l in labels}
        rows.append(dict(skill_id=sid,run="frozen",sha256=h,
                         prediction=";".join(k for k in CATEGORIES if k in pred) or "NONE",
                         outcome=m["stop_reason"],iterations=len(m["iterations"]),selected=m["selected_iteration"]))
        metadata.append(m)
    if missing and not partial:
        raise ValueError(f"{tag}: {len(missing)} unfinished requests")
    assert rows and len(rows)+len(missing)==541
    frozen = out/"frozen"
    frozen.mkdir(parents=True,exist_ok=True)
    write_jsonl(frozen/"usage.jsonl",calls)
    if pacing:
        (frozen/"pacing.json").write_text(json.dumps(pacing,indent=2)+"\n")
    write_jsonl(frozen/"runs.jsonl",metadata)
    write_jsonl(frozen/"diagnostics.jsonl",diagnostics)
    write_jsonl(frozen/"candidates.jsonl",(candidates[h] for h in sorted(candidates)))
    write_jsonl(out/"witnesses.jsonl",witnesses)
    with (out/"selection.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    manifest=dict(model=MODELS[tag],provider=PROVIDERS[tag],gateway="openai-compatible" if tag=="dpsk" else "api-gateway",
                  skills=len(rows),unavailable=missing,unique_candidates=len(candidates),
                  masked_candidates=sum("stored_sha256" in v for v in candidates.values()),
                  logged_calls=sum(len(r["calls"]) for r in calls),
                  outcomes=Counter(m["stop_reason"] for m in metadata),
                  rules_sha256=sha((BASE/"frozen/rules.dl").read_text()))
    (frozen/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    print(tag,len(rows),manifest["outcomes"],manifest["logged_calls"],"pending",len(missing))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("tag",choices=MODELS)
    p.add_argument("--source",type=Path,default=ROOT/"output/stages/backend_eval")
    p.add_argument("--dest",type=Path,default=HERE)
    p.add_argument("--partial",action="store_true",help="explicitly record missing runs as unavailable")
    args=p.parse_args()
    pack(args.tag,args.source,args.dest,args.partial)

