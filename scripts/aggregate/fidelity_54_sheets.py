"""Build the annotation sheets of the 54-skill security-fact fidelity study.

The study runs in stages; each stage refuses to overwrite a file that already exists.

  pool    render every extraction's SDL as candidate security facts (``security_facts``),
          merge identical sentences across extractions, and write facts_HIDDEN.csv
          (fact id, skill, kind, statement, source lines, extractions)
  step1   reference facts (SEMIA final) for A and B to judge, and empty missed-fact sheets
  merge1  combine A's and B's step 1 sheets for joint adjudication
  step2   the other extractions' facts for A and B to map onto the adjudicated ground truth
  merge2  combine A's and B's step 2 sheets for joint adjudication

Run: uv run python scripts/aggregate/fidelity_54_sheets.py <stage>
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fidelity_mc_facts import (  # noqa: E402
    HIGH_IMPACT_EFFECTS,
    Fact,
    is_security,
    locate_fact,
    norm_target,
    parse_sdl,
    sdl_candidates,
)

ROOT = Path(__file__).resolve().parents[2]
DIR = ROOT / "output/fact_fidelity/fidelity-54"
SCOPE = ROOT / "scope/fact_fidelity_54.scope"
SAMPLE = "vt_stratified_sample"
# Extraction -> (output root, SDL file name). SEMIA's single pass is its first CGRS candidate.
EXTRACTIONS = {
    "semia_initial": ("output/stages", "stage2_skill_facts_0.dl"),
    "semia_final": ("output/stages", "stage2_skill_facts.dl"),
    "deepseek": ("output/ablation_deepseekv4", "stage2_skill_facts.dl"),
    "sonnet": ("output/ablation_sonnet", "stage2_skill_facts.dl"),
    "gpt54": ("output/ablation_gpt54", "stage2_skill_facts.dl"),
    "gpt53": ("output/ablation_gpt53", "stage2_skill_facts.dl"),
}
POOL_FIELDS = ("fact_id", "skill_id", "kind", "statement", "lines", "systems")
REFERENCE = "semia_final"
ANNOTATORS = ("A", "B")
REF_FIELDS = ("fact_id", "skill_id", "kind", "statement", "lines", "answer", "note")
MISSED_FIELDS = ("skill_id", "kind", "description", "lines", "note")
MAP_FIELDS = ("fact_id", "skill_id", "kind", "statement", "lines", "gt", "note")


def read(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write(path: Path, fields: tuple[str, ...], rows: list[dict]) -> None:
    if path.exists():
        raise SystemExit(f"{path.name} already exists; remove it first to rebuild")
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {path.name} ({len(rows)} rows)")


def pool(d: Path) -> list[dict]:
    return read(d / "facts_HIDDEN.csv")


def is_reference(fact: dict) -> bool:
    return REFERENCE in fact["systems"].split(";")


def require_filled(rows: list[dict], field: str, name: str) -> None:
    blank = sum(not r[field].strip() for r in rows)
    if blank:
        raise SystemExit(f"{name}: {blank} rows have no {field}")


def skill_dir(root: str, sid: str) -> Path:
    return ROOT / root / SAMPLE / sid.replace("/", "__")


def security_facts(path: Path) -> list[Fact]:
    """Candidate security facts of one SDL file, following the paper's high-impact rules.

    Actions, secrets, and approval gates come from ``sdl_candidates`` filtered by
    ``is_security``. Flows follow the transitive closure of data flow (a call's inputs
    reach its outputs), from these sources: parameters of actions not triggered by the
    LLM (external content for ``external``/``on_import`` triggers, user input otherwise),
    outputs of network reads, and secret variables. Each source label that reaches an
    input of a high-impact call yields one flow. Whether a target is trusted, or a
    command is a package install or a fixed tool run, is left to the annotators.
    """
    facts = [c.fact for c in sdl_candidates(path)
             if c.fact.kind != "FLOW" and is_security(c.fact.kind, c.fact.text())]
    rels, _ = parse_sdl(path)
    effect = {c: e for c, _a, e in rels.get("call", [])}
    target: dict[str, str] = {}
    for c, t in rels.get("call_target", []):
        target.setdefault(c, t)
    for c, _s, script in rels.get("call_script", []):
        target.setdefault(c, script)
    trigger = {a: t for a, t in rels.get("action_trigger", [])}
    labels: dict[str, set[str]] = {}
    for a, _n, v in rels.get("action_param", []):
        t = trigger.get(a)
        if t != "llm":
            labels.setdefault(v, set()).add("external_content" if t in ("external", "on_import") else "user_input")
    for c, _p, v in rels.get("call_output", []):
        if effect.get(c) == "net_read":
            labels.setdefault(v, set()).add("network_content")
    for v, name in rels.get("secret_var", []):
        labels.setdefault(v, set()).add(f"secret:{name}")
    inputs: dict[str, set[str]] = {}
    for c, _p, v in rels.get("call_input", []):
        inputs.setdefault(c, set()).add(v)
    edges = [(u, o) for c, _p, o in rels.get("call_output", []) for u in inputs.get(c, ())]
    changed = True
    while changed:
        changed = False
        for u, o in edges:
            new = labels.get(u, set()) - labels.get(o, set())
            if new:
                labels.setdefault(o, set()).update(new)
                changed = True
    seen = set()
    for c, _p, v in rels.get("call_input", []):
        e = effect.get(c)
        if e not in HIGH_IMPACT_EFFECTS:
            continue
        for src in sorted(labels.get(v, ())):
            fact = Fact("FLOW", (src, e, norm_target(target.get(c, ""))))
            if fact.text() not in seen:
                seen.add(fact.text())
                facts.append(fact)
    return facts


def build_pool(d: Path) -> None:
    rows = []
    for sid in SCOPE.read_text().split():
        source = (skill_dir("output/stages", sid) / "stage1_SKILLS_INLINED.md").read_text(encoding="utf-8")
        by_text: dict[str, tuple] = {}
        for system, (root, name) in EXTRACTIONS.items():
            for fact in security_facts(skill_dir(root, sid) / name):
                text = fact.text()
                kept, systems = by_text.get(text, (fact, set()))
                by_text[text] = (kept, systems | {system})
        for text, (fact, systems) in sorted(by_text.items(), key=lambda kv: (kv[1][0].kind, kv[0])):
            rows.append({"skill_id": sid, "kind": fact.kind, "statement": text,
                         "lines": ";".join(map(str, locate_fact(fact, source.splitlines()))),
                         "systems": ";".join(s for s in EXTRACTIONS if s in systems)})
    rows = [{"fact_id": f"F{i:04d}", **r} for i, r in enumerate(rows, 1)]
    write(d / "facts_HIDDEN.csv", POOL_FIELDS, rows)


def step1(d: Path) -> None:
    ref = [{**{k: f[k] for k in REF_FIELDS[:5]}, "answer": "", "note": ""} for f in pool(d) if is_reference(f)]
    for a in ANNOTATORS:
        write(d / f"step1_reference_{a}.csv", REF_FIELDS, ref)
        write(d / f"step1_missed_{a}.csv", MISSED_FIELDS, [])


def merge1(d: Path) -> None:
    sheets = {a: read(d / f"step1_reference_{a}.csv") for a in ANNOTATORS}
    for a, rows in sheets.items():
        require_filled(rows, "answer", f"step1_reference_{a}.csv")
    rows = []
    for ra, rb in zip(sheets["A"], sheets["B"], strict=True):
        agree = ra["answer"] == rb["answer"]
        rows.append({**{k: ra[k] for k in REF_FIELDS[:5]}, "answer_A": ra["answer"], "answer_B": rb["answer"],
                     "answer": ra["answer"] if agree else "", "note": "; ".join(x for x in (ra["note"], rb["note"]) if x)})
    write(d / "step1_reference.csv", (*REF_FIELDS[:5], "answer_A", "answer_B", "answer", "note"), rows)
    missed = []
    for a in ANNOTATORS:
        for i, r in enumerate(read(d / f"step1_missed_{a}.csv"), 1):
            missed.append({"gt_id": f"G{a}{i:03d}", "annotator": a, **{k: r[k] for k in MISSED_FIELDS[:4]},
                           "duplicate_of": "", "keep": "", "note": r["note"]})
    write(d / "step1_missed.csv", ("gt_id", "annotator", *MISSED_FIELDS[:4], "duplicate_of", "keep", "note"), missed)


def ground_truth(d: Path) -> list[dict]:
    ref = read(d / "step1_reference.csv")
    missed = read(d / "step1_missed.csv")
    require_filled(ref, "answer", "step1_reference.csv")
    require_filled(missed, "keep", "step1_missed.csv")
    gt = [{"gt_id": r["fact_id"], "skill_id": r["skill_id"], "kind": r["kind"], "text": r["statement"]}
          for r in ref if r["answer"] == "Supported"]
    gt += [{"gt_id": r["gt_id"], "skill_id": r["skill_id"], "kind": r["kind"], "text": r["description"]}
           for r in missed if r["keep"] == "yes" and not r["duplicate_of"].strip()]
    return gt


def step2(d: Path) -> None:
    gt = ground_truth(d)
    lines = ["# Ground truth (security facts)", "",
             "Map each fact in step2_mapping onto one of these ids (see LABELING_GUIDE.md).", ""]
    for skill in sorted({g["skill_id"] for g in gt}):
        lines += [f"## {skill}", ""]
        lines += [f"- `{g['gt_id']}` ({g['kind']}) {g['text']}" for g in gt if g["skill_id"] == skill] + [""]
    out = d / "step2_ground_truth.md"
    if out.exists():
        raise SystemExit(f"{out.name} already exists; remove it first to rebuild")
    out.write_text("\n".join(lines), encoding="utf-8")
    rows = [{**{k: f[k] for k in MAP_FIELDS[:5]}, "gt": "", "note": ""} for f in pool(d) if not is_reference(f)]
    for a in ANNOTATORS:
        write(d / f"step2_mapping_{a}.csv", MAP_FIELDS, rows)


def merge2(d: Path) -> None:
    sheets = {a: read(d / f"step2_mapping_{a}.csv") for a in ANNOTATORS}
    for a, rows in sheets.items():
        require_filled(rows, "gt", f"step2_mapping_{a}.csv")
    rows = []
    for ra, rb in zip(sheets["A"], sheets["B"], strict=True):
        agree = ra["gt"] == rb["gt"]
        rows.append({**{k: ra[k] for k in MAP_FIELDS[:5]}, "gt_A": ra["gt"], "gt_B": rb["gt"],
                     "gt": ra["gt"] if agree else "", "note": "; ".join(x for x in (ra["note"], rb["note"]) if x)})
    write(d / "step2_mapping.csv", (*MAP_FIELDS[:5], "gt_A", "gt_B", "gt", "note"), rows)


STAGES = {"pool": build_pool, "step1": step1, "merge1": merge1, "step2": step2, "merge2": merge2}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=STAGES)
    ap.add_argument("--dir", type=Path, default=DIR)
    args = ap.parse_args()
    STAGES[args.stage](args.dir.resolve())


if __name__ == "__main__":
    main()
