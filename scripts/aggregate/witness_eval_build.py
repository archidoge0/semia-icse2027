"""Build the witness-interpretability rating packet for the 54 fidelity skills.

For each (skill, detector) pair reported by SEMIA, take its first finding, ask
Souffle's provenance mode for the derivation tree, and attach the source lines
that each positive leaf cites ("Related text" comments in the SDL file, located
in the inlined skill). Gold labels are not shown.

Output: output/current_witnesses/{cases.md, ratings_A.csv, ratings_B.csv, cases.csv}
Usage:  python3 scripts/aggregate/witness_eval_build.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
from semia_audit.stage3_detect.citations import SourceLocator, code_mask, fact_key, source_index
from semia_audit.stage3_detect.witness import explain_findings

STAGES = ROOT / "output/stages/vt_stratified_sample"
OUT = ROOT / "output/current_witnesses"
SCOPE = (ROOT / "scope/fact_fidelity_54.scope").read_text().split()
ABBR = {
    "ungated_irreversible_operation": "MHG", "unsanitized_context_ingestion": "UCI",
    "sensitive_local_resource_overreach": "SLRO", "implicit_egress_channels": "IEC",
    "unverifiable_dependency_source": "UDS", "dangerous_execution_primitives": "DEP",
    "shadow_credentials": "SC", "behavior_claim_contradiction": "BCC",
    "obfuscation": "OBF", "hardcoded_c2_communication": "HCC", "dormant_malicious_payload": "DMP",
}


def flatten(node, depth=0):
    """Keep the rating packet's existing text format."""
    kind = "premises" if "children" in node else "axiom"
    yield depth, kind, node["atom"]
    for child in node.get("children", []):
        yield from flatten(child, depth + 1)


def render_tree(nodes, index, locator):
    tree, cited = [], {}
    for depth, kind, text in nodes:
        line = "  " * depth + ("" if kind == "premises" else "- ") + text
        key = fact_key(text)
        if kind == "axiom" and key in index:
            hits = locator.locate(index[key])
            refs = []
            for number, partial in hits.items():
                cited[number] = locator.lines[number - 1].strip()
                refs.append(f"L{number}" + (" (partial)" if partial else ""))
            line += "  [" + (", ".join(refs) or "source not located") + "]"
        tree.append(line)
    return tree, cited


def main():
    OUT.mkdir(exist_ok=True)
    cases, md = [], ["# Witness rating packet", "",
                     "Read each witness and the cited source lines, then fill your ratings sheet.", ""]
    for s in SCOPE:
        d = STAGES / s.replace("/", "__")
        rows = list(csv.DictReader(open(d / "stage3_labels.csv")))
        # The audit uses the first finding per detector. The CLI exports every row.
        first = {}
        for row in rows:
            first.setdefault(row["label"], row)
        src_lines = (d / "stage1_SKILLS_INLINED.md").read_text().splitlines()
        idx = source_index(d)
        locator = SourceLocator(src_lines, code_mask(src_lines))
        for r, proof in explain_findings(d, list(first.values())):
            cid = f"W{len(cases)+1:02d}"
            nodes = list(flatten(proof))
            tree, cites = render_tree(nodes, idx, locator)
            cases.append(dict(case_id=cid, skill_id=s, detector=ABBR[r["label"]], finding=r["finding"],
                              args=r["details"].replace("\t", ","), n_nodes=len(nodes), n_cited_lines=len(cites)))
            md += [f"## {cid} — {s} — {ABBR[r['label']]}", "",
                   f"Source: `{(d / 'stage1_SKILLS_INLINED.md').relative_to(ROOT)}`", "",
                   "Witness (derivation tree; `- ` marks leaves, `!` marks absence conditions):", "", "```",
                   *(tree or ["(no derivation returned)"]), "```", "", "Cited source lines:", ""]
            md += [f"- L{ln}: {ex}" for ln, ex in sorted(cites.items())] or ["- (none recorded)"]
            md += [""]
    (OUT / "cases.md").write_text("\n".join(md), encoding="utf-8")
    with open(OUT / "cases.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cases[0]), lineterminator="\n")
        w.writeheader(); w.writerows(cases)
    for who in ("A", "B"):
        p = OUT / f"ratings_{who}.csv"
        if p.exists():
            continue
        with open(p, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["case_id", "explains_risk", "localizes_source", "actionable_1to5", "note"])
            for c in cases:
                w.writerow([c["case_id"], "", "", "", ""])
    print(len(cases), "cases;", sum(c["n_nodes"] == 0 for c in cases), "without derivation;",
          sum(c["n_cited_lines"] == 0 for c in cases), "without cited lines")


if __name__ == "__main__":
    main()
