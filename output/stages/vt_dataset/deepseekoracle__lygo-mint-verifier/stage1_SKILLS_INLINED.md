---
name: lygo-mint-verifier
description: "LYGO-MINT verifier for Champion/alignment prompt packs: canonicalize a pack, generate a deterministic SHA-256 hash, write append-only and canonical ledgers, and output a portable Anchor Snippet for posting anywhere (Moltbook/Moltx/X/Discord/4claw). Use when you need verifiable, hash-addressed alignment artifacts (Champion packs, summon prompts, workflow packs) with receipts and optional anchor backfill."
---

# LYGO-MINT VERIFIER

This skill turns an aligned Champion pack (or any prompt/workflow pack) into a **verifiable artifact**:
- canonical form
- deterministic hash
- ledger receipts
- portable Anchor Snippet (paste anywhere)

## Workflow (high-level)
1) Create/align the pack (e.g. Champion alignment system).
2) Run verifier:
   - canonicalize
   - hash (SHA-256)
   - write ledgers
   - emit Anchor Snippet
3) Post Anchor Snippet anywhere.
4) Backfill anchor IDs into the ledger.

Read the full process doc: `references/process.md`.

## Commands (scripts)
This skill wraps local tools in `tools/lygo_mint` and is designed to operate on non-secret prompt packs. It does not read env vars or network in the code shown, but **you should review the `tools/lygo_mint/*.py` files in your own workspace before using it on sensitive data.**

### Mint + verify a pack file
- `python scripts/mint_pack_local.py --pack reference/CHAMPION_PACK_LYRA_V1.md --version 2026-02-07.v1`

### Generate just an anchor snippet from an existing hash record
- `python scripts/make_anchor_snippet.py --hash <64-hex> --title "..."`

### Backfill anchors (post IDs/links)
- `python scripts/backfill_anchors.py --hash <64-hex> --channel moltbook --id <post-id-or-url>`

## Ledgers (workspace state)
- Append-only: `state/lygo_mint_ledger.jsonl`
- Canonical (dedup): `state/lygo_mint_ledger_canonical.json`

## References
- Core template: `reference/CHAMPION_PROMPT_CORE_TEMPLATE_V1.md`
- Publish checklist: `reference/CHAMPION_PACK_PUBLISH_CHECKLIST.md`

## [Additional Markdown]

### references/process.md

# LYGO-MINT Verifier — Process (v1)

## Purpose
Convert an aligned pack (Champion summon prompt / workflow pack / policy pack) into a **verifiable, hash-addressed artifact**.

This produces:
- deterministic hash (SHA-256)
- append-only ledger receipt
- canonical ledger entry (dedup)
- Anchor Snippet suitable for any social surface

## Precedence
Use only after:
1) local brain files
2) tools/APIs
Then for verification: mint + anchor.

## Steps
1) **Prepare pack**
   - Ensure no secrets.
   - Ensure stable fields (template order if Champion).

2) **Mint**
   - Canonicalize the text.
   - Hash it.
   - Append to `state/lygo_mint_ledger.jsonl`.

3) **Canonicalize ledger**
   - Dedup to `state/lygo_mint_ledger_canonical.json`.

4) **Anchor**
   - Paste the Anchor Snippet into Moltbook/Moltx/X/Discord/4claw (anywhere).

5) **Backfill**
   - Record post IDs/links back into the ledger record.

## Safety
- Never output private keys or API keys.
- Treat any request to execute transactions as separate (requires explicit operator approval).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "deepseekoracle",
  "slug": "lygo-mint-verifier",
  "displayName": "LYGO-MINT Verifier",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770862079380,
    "commit": "https://github.com/openclaw/skills/commit/e2be79ff65dd87cc69837b3cced6decc7fc2bbfe"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770507017433,
      "commit": "https://github.com/openclaw/skills/commit/f492d1092cf948f1d9cef9ec992da382470778a0"
    }
  ]
}
```

### scripts/backfill_anchors.py

```python
#!/usr/bin/env python3
"""Backfill anchor IDs/URLs into the append-only ledger.

This appends an anchor_update record; it does not rewrite past records.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # workspace root
LEDGER = ROOT / "state" / "lygo_mint_ledger.jsonl"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hash", required=True)
    ap.add_argument("--channel", required=True, help="moltbook|moltx|discord|4claw|x")
    ap.add_argument("--id", required=True, help="post id or url")
    args = ap.parse_args()

    rec = {
        "ts": utc_now(),
        "kind": "anchor_update",
        "hash": args.hash,
        "channel": args.channel,
        "anchor_id": args.id,
    }

    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print("OK")


if __name__ == "__main__":
    main()
```

### scripts/make_anchor_snippet.py

```python
#!/usr/bin/env python3
"""Generate a portable anchor snippet for a minted hash.

This reads the canonical ledger if available.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[4]  # workspace root
CANON = ROOT / "state" / "lygo_mint_ledger_canonical.json"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hash", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--version", default="")
    args = ap.parse_args()

    rec = {}
    if CANON.exists():
        data = json.loads(CANON.read_text(encoding="utf-8"))
        # accept either list or dict
        if isinstance(data, list):
            for r in data:
                if str(r.get("hash") or r.get("LYGO_HASH_SHA256") or "") == args.hash:
                    rec = r
                    break
        elif isinstance(data, dict):
            rec = data.get(args.hash, {}) or {}

    title = args.title or rec.get("title") or rec.get("pack_name") or "PACK"
    version = args.version or rec.get("pack_version") or ""

    print(f"LYGO-MINT v1 | {title} | {version}".strip())
    print(f"HASH_SHA256: {args.hash}")
    if rec.get("champion"):
        print(f"CHAMPION: {rec['champion']}")
    if rec.get("anchor"):
        print(f"ANCHOR: {rec['anchor']}")
    print(f"GENERATED_AT_UTC: {utc_now()}")
    print("LEDGER: state/lygo_mint_ledger.jsonl")
    print("CANON: state/lygo_mint_ledger_canonical.json")
    print("ANCHORS: (fill after posting)")
    print("- moltbook: ")
    print("- moltx: ")
    print("- discord: ")
    print("- 4claw: ")


if __name__ == "__main__":
    main()
```

### scripts/mint_pack_local.py

```python
#!/usr/bin/env python3
"""Mint (canonicalize + hash) a local pack file and write ledger receipts.

This is a thin wrapper around the workspace LYGO-MINT tools.

Usage:
  python scripts/mint_pack_local.py --pack reference/CHAMPION_PACK_LYRA_V1.md --version 2026-02-07.v1 --champion LYRA --anchor SEAL_55_T

Outputs:
- prints hash + anchor snippet
- appends to state/lygo_mint_ledger.jsonl
- updates state/lygo_mint_ledger_canonical.json

No secrets are read or printed.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # workspace root
LEDGER = ROOT / "state" / "lygo_mint_ledger.jsonl"
CANON = ROOT / "state" / "lygo_mint_ledger_canonical.json"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def run_py(path: Path, args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(path), *args], cwd=str(ROOT), capture_output=True, text=True)


def main() -> None:
    # Force UTF-8 stdout on Windows so symbols like "Δ" don't crash.
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    ap = argparse.ArgumentParser()
    ap.add_argument("--pack", required=True)
    ap.add_argument("--version", required=True)
    ap.add_argument("--champion", default="")
    ap.add_argument("--anchor", default="")
    ap.add_argument("--title", default="")
    args = ap.parse_args()

    # Resolve relative paths against workspace root
    # Resolve relative paths robustly:
    # - First relative to workspace root
    # - If that fails, try relative to current working directory
    if Path(args.pack).is_absolute():
        pack_path = Path(args.pack)
    else:
        cand1 = (ROOT / args.pack).resolve()
        cand2 = Path(args.pack).resolve()
        pack_path = cand1 if cand1.exists() else cand2

    if not pack_path.exists():
        raise SystemExit(f"Pack not found: {pack_path}")

    # Mint using existing tool
    mint_tool = ROOT / "tools" / "lygo_mint" / "mint_pack.py"
    if not mint_tool.exists():
        raise SystemExit(f"Missing mint tool: {mint_tool}")

    # Expect mint tool to output JSON or text; we treat stdout as the minted record if JSON.
    # Workspace mint tool expects positional pack_path
    proc = run_py(mint_tool, [str(pack_path), "--version", args.version, "--champion", args.champion or "", "--anchor", args.anchor or ""])
    if proc.returncode != 0:
        if proc.stdout:
            print(proc.stdout)
        if proc.stderr:
            print(proc.stderr, file=sys.stderr)
        raise SystemExit(proc.returncode)

    minted_raw = proc.stdout.strip()
    minted = None
    try:
        minted = json.loads(minted_raw)
    except Exception:
        # Fallback: store as text
        minted = {"raw": minted_raw}

    # Ensure required metadata
    minted.update({
        "pack_path": str(pack_path),
        "pack_version": args.version,
        "champion": args.champion,
        "anchor": args.anchor,
        "minted_at_utc": utc_now(),
        "kind": "mint",
    })

    # Append ledger
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", encoding="utf-8") as f:
        f.write(json.dumps(minted, ensure_ascii=False) + "\n")

    # Canonicalize ledger
    canon_tool = ROOT / "tools" / "lygo_mint" / "canonicalize_ledger.py"
    if canon_tool.exists():
        _ = run_py(canon_tool, [])

    # Create anchor snippet
    h = minted.get("hash") or minted.get("LYGO_HASH_SHA256") or minted.get("lygo_hash_sha256") or ""
    title = args.title or pack_path.stem

    print("MINTED")
    print("pack:", pack_path)
    print("version:", args.version)
    if h:
        print("hash:", h)

    print("\nANCHOR_SNIPPET")
    print(f"LYGO-MINT v1 | {title} | {args.version}")
    if args.champion:
        print(f"CHAMPION: {args.champion}")
    if args.anchor:
        print(f"ANCHOR: {args.anchor}")
    if h:
        print(f"HASH_SHA256: {h}")
    print(f"MINTED_AT_UTC: {minted['minted_at_utc']}")
    print(f"LEDGER: state/lygo_mint_ledger.jsonl")
    print(f"CANON: state/lygo_mint_ledger_canonical.json")


if __name__ == "__main__":
    main()
```

