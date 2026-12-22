"""Replay archived SDL with the frozen Souffle policies. No model calls."""
import argparse
import csv
import json
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = HERE/"opus46"
sys.path[:0] = [str(ROOT/"src"),str(ROOT),str(HERE)]
from unpack import verify
from scripts.labeling.resolve_dev import NAMES
from semia_audit.stage3_detect import run_stage3
from score import categories


def read_csv(f):
    with f.open() as stream:
        return list(csv.DictReader(stream))


def replay(tag):
    src=HERE/tag
    rules=ROOT/"docs/semia_audit/skill_dl_static_analysis.dl"
    assert rules.read_bytes()==(BASE/"frozen/rules.dl").read_bytes()
    selected,blobs=verify(src/"frozen")
    expected={row["skill_id"]:row["prediction"] for row in read_csv(src/"selection.csv")}
    unavailable=set(json.loads((src/"frozen/manifest.json").read_text()).get("unavailable", []))
    ids=set((ROOT/"scope/vt_stratified_sample.scope").read_text().splitlines())
    assert set(selected)==set(expected) and not set(expected)&unavailable and set(selected)|unavailable==ids
    witnesses=defaultdict(list)
    for line in (src/"witnesses.jsonl").read_text().splitlines():
        r=json.loads(line)
        witnesses[r["skill_id"]].append((r["label"],r["details"]))
    assert set(witnesses)<=set(selected)

    with tempfile.TemporaryDirectory() as tmp:
        def match(sid):
            key=selected[sid]
            if key is None:
                assert expected[sid]=="NONE" and not witnesses[sid]
                return
            folder=Path(tmp)/sid.replace("/","__")
            folder.mkdir()
            (folder/"stage2_skill_facts.dl").write_text(blobs[key])
            run_stage3(sid,Path(tmp))
            labels=read_csv(folder/"stage3_labels.csv")
            assert categories(expected[sid])=={NAMES[r["label"]] for r in labels},sid
            assert sorted(witnesses[sid])==sorted((r["label"],r["details"]) for r in labels),sid

        with ThreadPoolExecutor(6) as pool:
            list(pool.map(match,selected))
    print(tag,len(selected),"verified,",len(unavailable),"unavailable")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("models",nargs="*",default=["opus46","sonnet","gpt54","gpt53","dpsk"])
    for name in parser.parse_args().models:
        replay(name)

