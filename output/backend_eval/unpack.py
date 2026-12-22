"""Verify saved Opus candidates and optionally materialize the selected SDL files."""
from pathlib import Path
import argparse
import csv
import hashlib
import json


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def lines(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            yield json.loads(line)


def verify(folder):
    manifest = json.loads((folder / "manifest.json").read_text())
    blobs = {}
    for record in lines(folder / "candidates.jsonl"):
        original = record["sha256"]
        if sha(record["sdl"]) != record.get("stored_sha256", original):
            raise ValueError(f"Invalid candidate in {folder}: {original}")
        blobs[original] = record["sdl"]
    runs = {}
    for row in lines(folder / "runs.jsonl"):
        sid = row["skill_id"]
        for it in row["iterations"]:
            if it["valid"] and it["source_sha256"] not in blobs:
                raise ValueError(f"Missing candidate for {sid}")
        choice = row["selected_iteration"]
        runs[sid] = None if choice is None else row["iterations"][choice]["source_sha256"]
    if len(runs) != manifest["skills"] or len(blobs) != manifest["unique_candidates"]:
        raise ValueError(f"Inconsistent archive size in {folder}")
    return runs, blobs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--out", type=Path, help="New directory to populate for offline Stage 3")
    args = parser.parse_args()
    with (args.archive / "selection.csv").open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if len({r["skill_id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate selection")
    groups = {}
    for tag in {r["run"] for r in rows}:
        if not tag.isidentifier():
            raise ValueError("Invalid run name")
        groups[tag] = verify(args.archive / tag)
    selected = {}
    for row in rows:
        sid = row["skill_id"]
        runs, blobs = groups[row["run"]]
        name = sid.replace("/", "__")
        if name in ("", ".", "..") or name in selected or "\\" in name:
            raise ValueError(f"Invalid output name for {sid}")
        if (runs[sid] or "") != row["sha256"]:
            raise ValueError(f"Invalid selection for {sid}")
        selected[name] = blobs.get(runs[sid])
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        for name, text in selected.items():
            if text is not None:
                folder = args.out / name
                folder.mkdir()
                (folder / "stage2_skill_facts.dl").write_text(text, encoding="utf-8")
    print(f"Verified {len(rows)} selections with {sum(bool(t) for t in selected.values())} SDL programs")


if __name__ == "__main__":
    main()
