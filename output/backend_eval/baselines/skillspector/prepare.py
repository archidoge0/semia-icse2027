"""Materialize the frozen evaluation packages without executing any package code."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
import subprocess

SNAPSHOT = "241aa475cee47ccb1b07d12557d40736cdc6f88d"
ROOT = Path(__file__).resolve().parents[4]
CORPUS = ROOT / "resources/skills"

def git(*args, data=None):
    return subprocess.check_output(["git", "-C", str(CORPUS), *args], input=data)

def prepare(work):
    ids = (ROOT / "scope/vt_stratified_sample.scope").read_text().splitlines()
    if len(set(ids)) != 541 or len(ids) != 541:
        raise ValueError("Unexpected scope")
    paths = ["skills/" + i + "/" for i in ids]
    listing = git("ls-tree", "-rz", SNAPSHOT, "--", *paths)
    packages = {i: [] for i in ids}
    for rec in listing.rstrip(b"\0").split(b"\0"):
        spec, path = rec.decode().split("\t", 1)
        mode, kind, oid = spec.split()
        _, owner, slug, rel = path.split("/", 3)
        if kind != "blob" or mode not in ("100644", "100755") or ".." in Path(rel).parts or Path(rel).is_absolute():
            raise ValueError(f"Expected a regular package file: {path}")
        packages[owner + "/" + slug].append((rel, oid))
    requested = [oid for files in packages.values() for rel, oid in files]
    content = io.BytesIO(git("cat-file", "--batch", data="".join(oid + "\n" for oid in requested).encode()))
    rows = []
    for i, files in packages.items():
        dest = work / "packages" / i
        names = [name for name, _ in files]
        entry = next(n for n in names if n.lower() in ("skill.md", "skills.md"))
        size = 0
        digest = hashlib.sha256()
        for rel, oid in files:
            got, kind, length = content.readline().split()
            body = content.read(int(length))
            if got.decode() != oid or kind != b"blob" or content.read(1) != b"\n":
                raise ValueError(f"Unexpected snapshot object for {i}")
            target = "SKILL.md" if rel == entry and entry.lower() == "skills.md" else rel
            out = dest / target
            out.parent.mkdir(parents=True, exist_ok=True)
            if not out.exists():
                out.write_bytes(body)
            if out.read_bytes() != body:
                raise ValueError(f"Snapshot mismatch for {i}/{rel}")
            digest.update(target.encode() + b"\0" + hashlib.sha256(body).digest())
            size += len(body)
        if len(list(p for p in dest.rglob("*") if p.is_file())) != len(names):
            raise ValueError(f"Unexpected extra files in {i}")
        rows.append([i, entry, len(names), size, digest.hexdigest()])
    if sum(row[1].lower() == "skills.md" for row in rows) != 2:
        raise ValueError("Unexpected set of noncanonical entry names")
    with (work / "packages.csv").open("w") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["skill_id", "entry", "files", "bytes", "package_sha256"])
        writer.writerows(rows)
    print(len(rows), "packages,", len(requested), "files,", sum(r[3] for r in rows), "bytes")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    prepare(parser.parse_args().work.resolve())
