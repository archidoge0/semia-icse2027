"""Score the 541 skills, counting only verified failed lookups as no alert."""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import score

VERDICTS_SHA256 = "1cb48eb8541af21cff8df9879e163d770fd26ff2b3636f307a633b0203f0d0aa"
CLAWSCAN_404_SHA256 = "070006a450e9869006c69179f27350e869ea87a5b5ff1345b07ed2ac1c56c57e"
MAP = {
    "skillscan": {"vulnerable": 1, "vulnerable_static_preserved": 1, "benign": 0, "uncertain": 0},
    "skillsieve_l1": {"suspicious": 1, "safe": 0},
    "skillsieve_final": {"malicious": 1, "safe": 0},
}


def merge(rows):
    path = HERE / "verdicts.csv"
    if hashlib.sha256(path.read_bytes()).hexdigest() != VERDICTS_SHA256:
        raise ValueError("Supplement differs from the verified scanner outputs")
    with path.open() as f:
        data = list(csv.DictReader(f))
    extra = {r["skill_id"]: r for r in data}
    if len(data) != 13 or any({r["skill_id"] for r in rows if r[k] is None} != extra.keys() for k in MAP):
        raise ValueError("The thirteen IDs must match the missing cells for all academic methods")
    normalized = set()
    for r in rows:
        if (v := extra.get(r["skill_id"])) is None:
            continue
        if r["document_sha256"] != v["document_sha256"]:
            raise ValueError("Source document mismatch")
        if v["entry"] != "SKILL.md":
            normalized.add(r["skill_id"])
        for k, mapping in MAP.items():
            r[k] = mapping[v[k]]
    if len(normalized) != 2:
        raise ValueError("Expected two normalized entry names")
    return normalized


def count_clawscan_alerts(rows):
    path = HERE / "clawscan_404.csv"
    if hashlib.sha256(path.read_bytes()).hexdigest() != CLAWSCAN_404_SHA256:
        raise ValueError("Unexpected ClawScan response records")
    with path.open() as f:
        records = list(csv.DictReader(f))
    missing = {r["skill_id"] for r in rows if r["clawscan"] is None}
    http404 = {r["skill_id"] for r in records if r["status_code"] == "404"}
    if len(records) != 15 or len(http404) != 15 or missing != http404:
        raise ValueError("Only the 15 verified HTTP 404 responses can be scored as no alert")
    for row in rows:
        row["clawscan_http404"] = int(row["skill_id"] in http404)
        if row["clawscan_http404"]:
            row["clawscan"] = 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate only supplement tables")
    write = parser.parse_args().write
    rows = score.load()
    merge(rows)
    count_clawscan_alerts(rows)
    metrics, misses = score.score(rows)
    matrix = [{k: "NA" if x is None else x for k, x in r.items()} for r in rows]
    for name, records in (("predictions.csv", matrix), ("metrics.csv", metrics),
                          ("joint_misses.csv", misses)):
        score.check_or_write(HERE / name, records, write)
