"""Map confirmed Chat Completions length stops to the Stage 2 truncation protocol.

Only process a terminal attempt with six output-limit responses in the same
iteration and invocation. Leave raw files intact. Run the existing checkpoint
validator and Stage 3 on a separate copy. No provider calls.
"""
from pathlib import Path
import json
import shutil
import sys
import tempfile
import os

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT/"src"))
from semia_audit.stage2_facts import checkpoint, prompts, synthesize
from semia_audit.stage3_detect import run_stage3

def read(path):
    return [json.loads(line) for line in path.read_text().splitlines()]

def normalize(root):
    os.environ.update(SEMIA_AUDIT_LLM_PROVIDER="openai",SEMIA_AUDIT_OPENAI_MODEL="deepseek-v4-pro",
                      SEMIA_AUDIT_OPENAI_ENDPOINT=os.environ.get("SEMIA_AUDIT_OPENAI_ENDPOINT","https://api.deepseek.com/v1"))
    budget=synthesize.DEFAULT_ITERATIONS
    limit=synthesize.DEFAULT_INCOMPLETE_RETRIES
    for sid in sorted({r["s"] for r in read(root/"finish.jsonl") if r["code"]==3}):
        raw=root/"stages"/sid.replace("/","__")
        derived=root/"normalized"/raw.name
        if derived.exists() or (raw/"stage3_metadata.json").exists() or not (raw/"stage2_metadata.json").exists():
            continue
        m=json.loads((raw/"stage2_metadata.json").read_text())
        last=read(raw/"stage2_measurements.jsonl")[-1]
        if m["completed"] or last.get("error")!="IncompleteResponse":
            continue
        i=last["calls"][-1]["iteration"]
        assert 0 <= i <= len(m["iterations"])
        if not any(it["valid"] for it in m["iterations"][:i]):
            continue
        errors=read(raw/"stage2_validation_errors.jsonl")
        truncated=[r for r in errors if r["run_id"]==last["run_id"] and r["iteration"]==i
                   and any(e["code"]=="INCOMPLETE" for e in r["errors"])]
        if len(truncated)!=limit+1 or not all(e["stop_reason"]=="length" for e in truncated):
            print("Unconfirmed interruption",sid)
            continue
        capped=[c for c in last["calls"] if c["iteration"]==i and c.get("stop_reason")=="length"]
        assert len(capped)==limit+1 and all(c["output_tokens"]==16384 for c in capped)
        doc=(raw/"stage1_SKILLS_INLINED.md").read_text()
        units=json.loads((raw/"stage1_semantic_units.json").read_text())["units"]
        signature=checkpoint.identity(sid,doc,units,prompts.build_system_prompt(),budget,
                                      synthesize.DEFAULT_REPAIRS,limit)
        assert m["fingerprint"]==signature["fingerprint"]==last["fingerprint"]
        for item in truncated:
            item["gateway_stop_reason"]=item["stop_reason"]
            item["stop_reason"]="max_tokens"
        with tempfile.TemporaryDirectory(dir=root) as temp:
            folder=Path(temp)/raw.name
            shutil.copytree(raw,folder)
            # A concurrent resumption could have started before the provider
            # stop was normalized. Reconstruct the prefix at the recorded stop
            # in the temporary copy and revalidate its full chain and scores.
            if len(m["iterations"])>i:
                for it in m["iterations"][i:]:
                    (folder/("stage2_skill_facts_%d.dl" % it["iteration"])).unlink(missing_ok=True)
                m["iterations"]=m["iterations"][:i]
                m["chain"]=[n for n in m["chain"] if n<i]
                m["selected_iteration"]=m["chain"][-1]
                m.pop("pending_candidate",None)
                m["stop_reason"]=None
                (folder/"stage2_metadata.json").write_text(json.dumps(m,indent=2)+"\n")
            (folder/"stage2_validation_errors.jsonl").write_text("".join(json.dumps(e)+"\n" for e in errors))
            assert checkpoint.finalize_truncated(folder,signature,doc,units,last["run_id"])
            assert checkpoint.load(folder,signature,doc,units,budget,None)[-1]
            run_stage3(sid,folder.parent)
            derived.parent.mkdir(exist_ok=True)
            folder.rename(derived)
            print("Confirmed length fallback",sid,m["selected_iteration"])

if __name__=="__main__":
    normalize(ROOT/"output/stages/backend_eval/dpsk")

