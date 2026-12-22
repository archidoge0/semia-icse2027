"""Re-collect the 100 external-market skills listed in output/ext_markets/manifest.csv.

Each manifest row pins a GitHub tree URL (repo, commit, path). The script fetches
that commit, copies the skill directory's text files (skipping binaries and files
over 1 MB) to resources/skills/skills/<skill_id>/, and never executes anything.
`--check` verifies the local copies against output/ext_markets/skill_hashes.csv;
`--write-hashes` records the current local copies.

Run: uv run python scripts/ext_markets/collect.py [--check | --write-hashes]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "output/ext_markets/manifest.csv"
HASHES = ROOT / "output/ext_markets/skill_hashes.csv"
DEST = ROOT / "resources/skills/skills"
MAX_BYTES = 1_000_000
TREE = re.compile(r"https://github\.com/([^/]+/[^/]+)/tree/([0-9a-f]{40})/(.+)")


def is_text(path: Path) -> bool:
    if path.stat().st_size > MAX_BYTES:
        return False
    try:
        path.read_bytes().decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def skill_hash(skill_dir: Path) -> str:
    h = hashlib.sha256()
    for f in sorted(p for p in skill_dir.rglob("*") if p.is_file() and "__pycache__" not in p.parts):
        h.update(str(f.relative_to(skill_dir)).encode())
        h.update(f.read_bytes())
    return h.hexdigest()


def fetch(repo: str, commit: str, cache: Path) -> Path:
    work = cache / repo.replace("/", "__") / commit
    if not work.exists():
        work.mkdir(parents=True)
        run = lambda *a: subprocess.run(["git", "-C", str(work), *a], check=True, capture_output=True)
        run("init", "-q")
        run("remote", "add", "origin", f"https://github.com/{repo}.git")
        run("fetch", "-q", "--depth", "1", "origin", commit)
        run("checkout", "-q", "FETCH_HEAD")
    return work


def collect() -> None:
    rows = list(csv.DictReader(MANIFEST.open()))
    with tempfile.TemporaryDirectory() as tmp:
        for r in rows:
            m = TREE.match(r["source_url"])
            if not m:
                raise SystemExit(f"unsupported source_url: {r['source_url']}")
            repo, commit, sub = m.groups()
            src = fetch(repo, commit, Path(tmp)) / sub
            dst = DEST / r["skill_id"]
            if dst.exists():
                shutil.rmtree(dst)
            for f in src.rglob("*"):
                if f.is_file() and ".git" not in f.parts and is_text(f):
                    out = dst / f.relative_to(src)
                    out.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, out)
            print(f"collected {r['skill_id']}")


def write_hashes() -> None:
    rows = list(csv.DictReader(MANIFEST.open()))
    with HASHES.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["skill_id", "sha256"])
        for r in rows:
            w.writerow([r["skill_id"], skill_hash(DEST / r["skill_id"])])
    print(f"wrote {HASHES.relative_to(ROOT)}")


def check() -> None:
    expected = {r["skill_id"]: r["sha256"] for r in csv.DictReader(HASHES.open())}
    bad = [s for s, h in expected.items() if not (DEST / s).exists() or skill_hash(DEST / s) != h]
    print(f"{len(expected) - len(bad)}/{len(expected)} skills match recorded hashes")
    if bad:
        raise SystemExit("mismatch: " + ", ".join(bad))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write-hashes", action="store_true")
    args = ap.parse_args()
    if args.write_hashes:
        write_hashes()
    elif args.check:
        check()
    else:
        collect()


if __name__ == "__main__":
    main()
