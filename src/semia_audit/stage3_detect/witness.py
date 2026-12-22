"""Explain existing Stage 3 findings without modifying the detector or calling a model."""
from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from ..checkpoint import ResultConflict, atomic_write, digest, skill_lock
from ..labels import LABEL_RELATIONS
from ..stage2_facts.checker import ARITY, check
from . import _DOCS_ROOT, _RULES_FILES, _inputs, _verified_metadata
from .citations import SourceLocator, code_mask, fact_key, source_index
from .run_souffle import SouffleError


def _query(row):
    name = row["finding"]
    args = row["details"].split("\t")
    if (name not in LABEL_RELATIONS or LABEL_RELATIONS[name] != row["label"]
            or len(args) != 2 or any(not a or not a.isprintable() for a in args)):
        raise ValueError("Invalid Stage 3 finding")
    return name + "(" + ", ".join(json.dumps(a, ensure_ascii=False) for a in args) + ")"


def _tree(node, rules):
    if "axiom" in node:
        return {"atom": node["axiom"]}
    if "premises" not in node or "children" not in node:
        raise SouffleError("Incomplete derivation returned by Soufflé")
    atom = node["premises"]
    relation = atom.split("(", 1)[0]
    number = node["rule-number"]
    rule = rules.get((relation, number))
    if not rule:
        raise SouffleError(f"Missing provenance rule for {relation} {number}")
    children = [_tree(item, rules) for item in node["children"]]
    # Soufflé may print arbitrary symbol IDs for wildcard arguments in negations.
    # Recover those positions from its own numbered rule, including uppercase heads.
    for child in children:
        text = child["atom"]
        if not text.startswith("!"):
            continue
        name, _, args = text.partition("(")
        pattern = re.search(re.escape(name) + r"\(([^)]*)\)", rule)
        if pattern:
            parts = [t.strip() for t in pattern[1].split(",")]
            wildcards = [t == "_" or t.startswith("+underscore_") for t in parts]
            if not any(wildcards):
                continue
            values = re.findall(r'"(?:\\.|[^"\\])*"|[^,\s]+', args[:-1])
            if len(values) != len(parts):
                raise SouffleError(f"Malformed negative premise for {name}")
            terms = ["_" if wild else v for wild, v in zip(wildcards, values)]
            child["atom"] = name + "(" + ", ".join(terms) + ")"
    return {"atom": atom, "rule_number": number, "rule": rule, "children": children}


def explain_findings(directory: Path, rows: list[dict]):
    """Return one ordered proof per finding, using one isolated engine invocation."""
    if not rows:
        return []
    source = (directory / "stage2_skill_facts.dl").read_text()
    errors = check(source)
    if errors:
        raise ValueError(f"Invalid SDL: {errors[0]}")
    queries = [_query(row) for row in rows]
    commands = ["setdepth 256", "format json", *("explain " + q for q in queries), "exit"]
    with tempfile.TemporaryDirectory(prefix="semia-proof-") as tmp:
        root = Path(tmp)
        work = root / "skill"
        work.mkdir()
        for name in _RULES_FILES:
            shutil.copyfile(_DOCS_ROOT / name, root / name)
        # Mark SDL relations as inputs, including empty ones. Otherwise Soufflé
        # simplifies away e.g. !gate(a,"human_approval") when there are no gates.
        lines = ["" if line.lstrip().startswith("//") else line for line in source.splitlines()]
        for relation in ARITY:
            (work / f"{relation}.facts").touch()
            lines.append(".input " + relation)
        (work / "program.dl").write_text("\n".join(lines) + "\n")
        result = subprocess.run(
            ["souffle", "-t", "explain", "-F", ".", "-D", ".", "program.dl"],
            cwd=work, input="\n".join(commands) + "\n", capture_output=True,
            text=True, timeout=300,
        )
    if result.returncode:
        raise SouffleError(f"Soufflé provenance failed: {result.stderr[:500]}")
    decoder = json.JSONDecoder()
    text = result.stdout
    offset = 0
    proofs = []
    for row, query in zip(rows, queries):
        while offset < len(text) and text[offset].isspace():
            offset += 1
        try:
            record, offset = decoder.raw_decode(text, offset)
            rules = {(r["rule"].split("(", 1)[0], r["rule-number"]): r["rule"]
                     for r in record["rules"]}
            proof = _tree(record["proof"], rules)
        except (KeyError, TypeError, json.JSONDecodeError) as exc:
            raise SouffleError(f"Invalid provenance for {row['finding']}") from exc
        if fact_key(proof["atom"]) != fact_key(query):
            raise SouffleError(f"Unexpected proof root for {row['finding']}")
        proofs.append((row, proof))
    if text[offset:].strip():
        raise SouffleError("Unexpected trailing provenance output")
    return proofs


def _link(node, index, locator):
    key = fact_key(node["atom"])
    if key in index and "children" not in node:
        node["citations"] = [
            {"line": line, "partial": partial}
            for line, partial in sorted(locator.locate(index[key]).items())
        ]
    for child in node.get("children", []):
        _link(child, index, locator)


def export_witnesses(skill_id: str, run_dir: Path) -> Path:
    """Verify the cached SDL/label pair and atomically publish the proof bundle."""
    if not re.fullmatch(r"[^/\\]+/[^/\\]+", skill_id):
        raise ValueError("Expected a skill ID of the form owner/slug")
    directory = run_dir / skill_id.replace("/", "__")
    if not directory.is_dir():
        raise FileNotFoundError(f"No stage directory for {skill_id}: {directory}")
    with skill_lock(directory):
        for name in ("stage3_metadata.json", "stage3_labels.csv", "stage2_skill_facts.dl"):
            if not (directory / name).is_file():
                raise FileNotFoundError(f"Missing {name} for {skill_id}. Run Stage 3 first.")
        _, _, signature = _inputs(skill_id, directory)
        meta = _verified_metadata(directory, signature)
        with (directory / "stage3_labels.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        if len(rows) != meta["n_labels"] or any(r["skill_id"] != skill_id for r in rows):
            raise ResultConflict(f"Inconsistent label rows for {skill_id}")
        document = directory / "stage1_SKILLS_INLINED.md"
        content = document.read_text() if document.is_file() else None
        stage2 = directory / "stage2_metadata.json"
        if content is not None and stage2.exists():
            expected = json.loads(stage2.read_text()).get("components", {}).get("document")
            if expected and digest(content) != expected:
                raise ResultConflict(f"Stage 1 document changed for {skill_id}")
        lines = content.splitlines() if content is not None else []
        locator = SourceLocator(lines, code_mask(lines))
        index = source_index(directory)
        witnesses = []
        for row, proof in explain_findings(directory, rows):
            _link(proof, index, locator)
            witnesses.append({"label": row["label"], "details": row["details"], "proof": proof})
        bundle = {"skill_id": skill_id, "fingerprint": meta["fingerprint"],
                  "document_sha256": digest(content) if content is not None else None,
                  "witnesses": witnesses}
        path = directory / "stage3_witnesses.json"
        atomic_write(path, json.dumps(bundle, ensure_ascii=False, indent=2) + "\n")
        return path
