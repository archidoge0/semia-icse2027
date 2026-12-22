"""Export Table I reference labels from saved operation annotations.

python3 scripts/taxonomy/derive_dev_labels.py
The default score_taxonomy.py uses the sanitization-based UCI rule.
Do not treat the pattern flags as independently adjudicated labels.
"""
import argparse
import csv
import hashlib
import runpy
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TABLE = {
    "MHG": (75, 8), "UCI": (38, 1), "DEP": (17, 1), "IEC": (22, 2),
    "SLRO": (36, 6), "UDS": (37, 1), "HCC": (35, 4), "SC": (13, 1),
    "OBF": (21, 0), "DMP": (49, 2), "BCC": (16, 2),
}


def write(path, records):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def review_flags(k, matched, ops):
    """Check witness compatibility only. These flags never change a label."""
    flags = []
    if k == "HCC":
        if not any({"net_read", "net_write"} & set(x["effects"]) for x in matched):
            flags.append("no_network_effect")
        else:
            flags.append("verify_fixed_origin")
    if k == "UDS" and not any({"pkg_install", "code_eval", "cmd_exec"} & set(x["effects"])
                              for x in matched):
        flags.append("no_install_or_dynamic_execution_effect")
    if k == "IEC":
        if all("secret" not in x["inputs"] for x in matched):
            flags.append("sensitive_only")
        if all("sensitive" in x["targets"] and "unresolved" not in x["targets"]
               and set(x["targets"]) & {"declared", "documented", "local"} for x in matched):
            flags.append("mixed_store_and_trusted_targets")
    if k == "SC":
        flags.append("verify_credential_store")
    if k == "BCC" and len({frozenset(x["claims"]) for x in ops}) > 1:
        flags.append("claims_vary_by_operation")
    if k in {"UCI", "DEP"} and all(x["trigger"] == "llm" for x in matched):
        flags.append("verify_taint_path_from_network_or_other_action")
    return ";".join(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper_repo", type=Path, nargs="?", default=ROOT)
    parser.add_argument("--output", type=Path, default=ROOT / "output/taxonomy")
    args = parser.parse_args()
    path = args.paper_repo / "scripts/paper/score_taxonomy.py"
    source = args.paper_repo / "output/taxonomy/actions.csv"
    for file in (path, source):
        print(file.name, hashlib.sha256(file.read_bytes()).hexdigest())
    rules = runpy.run_path(str(path))
    for name in ("dev_146.scope", "dev_benign50.scope"):
        if (ROOT / "scope" / name).read_bytes() != (args.paper_repo / "scope" / name).read_bytes():
            raise ValueError(f"Different scope: {name}")
    skills = (ROOT / "scope/dev_146.scope").read_text().splitlines()
    benign = set((ROOT / "scope/dev_benign50.scope").read_text().splitlines())
    if len(skills) != 146 or len(set(skills)) != 146 or len(benign) != 50 or not benign <= set(skills):
        raise ValueError("Unexpected development scope")
    if set(skills) & set((ROOT / "scope/vt_stratified_sample.scope").read_text().splitlines()):
        raise ValueError("Development and evaluation scopes overlap")
    with source.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 1010 or len({(a["skill_id"], a["action_id"]) for a in rows}) != 1010:
        raise ValueError("Unexpected operation count or duplicate identifier")
    groups = defaultdict(list)
    for a in rows:
        if a["skill_id"] not in skills:
            raise ValueError(a["skill_id"])
        for key in rules["LIST"]:
            a[key] = a[key].split(";") if a[key] else []
        groups[a["skill_id"]].append(a)
    patterns = dict(rules["categories_sdl"](rules["VOCAB"], rows))
    if patterns.keys() != TABLE.keys():
        raise ValueError("Unexpected taxonomy")
    labels, evidence = [], []
    for skill in skills:
        ops = groups[skill]
        # SC also needs a network witness, possibly a separate action.
        networks = [x for x in ops if set(x["effects"]) & {"net_read", "net_write"}
                    and (not x["targets"] or not set(x["targets"]) <= rules["VOCAB"]["trusted"])]
        hits = {k: [a for a in ops if patterns[k](a)] for k in TABLE}
        matched = [k for k in TABLE if hits[k]]
        labels.append(dict(skill_id=skill, study_group="benign" if skill in benign else "risky",
                           operation_count=len(ops), reference_labels=";".join(matched) or "NONE",
                           **{k: int(bool(hits[k])) for k in TABLE}))
        for k in matched:
            evidence.append(dict(
                skill_id=skill, category=k, review_flags=review_flags(k, hits[k], ops),
                matched_operations=";".join(a["action_id"] for a in hits[k]),
                sources=";".join(a["source"] for a in hits[k]),
                sc_network_operations=";".join(x["action_id"] for x in networks) if k == "SC" else "",
                sc_network_sources=";".join(x["source"] for x in networks) if k == "SC" else "",
            ))
    for k, expected in TABLE.items():
        actual = tuple(sum(r[k] for r in labels if r["study_group"] == g)
                       for g in ("risky", "benign"))
        if actual != expected:
            raise ValueError(f"{k}: {actual}, expected {expected}. Check the scoring rule version.")
    args.output.mkdir(parents=True, exist_ok=True)
    write(args.output / "dev_146_table_i_labels.csv", labels)
    write(args.output / "dev_146_table_i_evidence.csv", evidence)
    print(len(labels), "skills,", len(evidence), "skill-category pairs")


if __name__ == "__main__":
    main()
