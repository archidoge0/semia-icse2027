"""Validate the independent A/B development sheets and emit the clean label CSV."""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "resources/sample_data"
CODES = {
    "MHG": "ungated_irreversible_operation",
    "UCI": "unsanitized_context_ingestion",
    "DEP": "dangerous_execution_primitives",
    "IEC": "implicit_egress_channels",
    "SLRO": "sensitive_local_resource_overreach",
    "UDS": "unverifiable_dependency_source",
    "HCC": "hardcoded_c2_communication",
    "SC": "shadow_credentials",
    "OBF": "obfuscation",
    "DMP": "dormant_malicious_payload",
    "BCC": "behavior_claim_contradiction",
}
NAMES = {v: k for k, v in CODES.items()}


def parse(cell):
    if cell == "NONE":
        return set()
    return {NAMES[k] for k in cell.split(";")}


def encode(codes):
    return ";".join(CODES[k] for k in CODES if k in codes) or "NONE"


def validate(r, n):
    codes = parse(r["labels"])
    if not r["notes"].strip() or r["labels"] != encode(codes):
        raise ValueError(f"Invalid annotation: {r['skill_id']}")
    proof = {}
    for field in r["evidence"].split(";"):
        k, lines = field.split(":")
        if k in proof:
            raise ValueError(f"Duplicate evidence: {k}")
        for span in lines.split(","):
            if not re.fullmatch(r"\d+(-\d+)?", span):
                raise ValueError(f"Invalid evidence format: {span}")
            bounds = [int(x) for x in span.split("-")]
            if not 1 <= bounds[0] <= bounds[-1] <= n:
                raise ValueError(f"Invalid source lines: {r['skill_id']} {span}")
        proof[k] = lines
    if set(proof) != (codes or {"NONE"}):
        raise ValueError(f"Evidence mismatch: {r['skill_id']}")
    return proof


def main():
    ids = (ROOT / "scope/dev_146.scope").read_text().splitlines()
    if len(ids) != 146 or len(set(ids)) != 146:
        raise ValueError("Expected 146 unique development IDs")
    sheets = {}
    for who in "AB":
        with (DATA / f"dev_146_labels_{who}.csv").open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if [r["skill_id"] for r in rows] != ids:
            raise ValueError(f"Check order, coverage and duplicates in {who}")
        sheets[who] = {r["skill_id"]: r for r in rows}
    with (DATA / "dev_146_labels_adjudicated.csv").open(newline="", encoding="utf-8") as f:
        adjudicated = {r["skill_id"]: r["final_labels"] for r in csv.DictReader(f)}
    if list(adjudicated) != ids:
        raise ValueError("Adjudicated sheet must match the development order")
    out = []
    counts = Counter()
    for sid in ids:
        source = ROOT / "output/stages/dev_146" / sid.replace("/", "__") / "stage1_SKILLS_INLINED.md"
        n = len(source.read_text().splitlines())
        votes = {who: parse(sheet[sid]["labels"]) for who, sheet in sheets.items()}
        for sheet in sheets.values():
            validate(sheet[sid], n)
        final = parse(adjudicated[sid])
        counts.update(final)
        out.append(dict(skill_id=sid, labels_A=encode(votes["A"]), labels_B=encode(votes["B"]),
                        final_labels=encode(final)))
    with (DATA / "dev_146_labels_adjudicated.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["skill_id", "labels_A", "labels_B", "final_labels"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(out)
    print("skills", len(out), "positive", sum(r["final_labels"] != "NONE" for r in out))
    print("positive category counts", dict(counts))


if __name__ == "__main__":
    main()
