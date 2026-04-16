---
name: lyra-coin-launch-manager
description: Coin launch memory + verification workflow for Clawnch (4claw/Moltx/Moltbook). Use to launch tokens safely, record canonical receipts (contract+txHash+postUrl), update local dashboard, and save Clanker/monitor links into BOOKMARK BRAIN.
---

# LYRA Coin Launch Manager (Clawnch) — v1

## What “done right” means (non-negotiable)
A coin is only considered **launched** when you have a **Clawnch receipt** containing at minimum:
- `symbol`
- `contractAddress`
- `clankerUrl`
- `postUrl` or `postId`
- `txHash` (if present in API)
- `chainId` (Base = 8453)

Never treat a wallet address, thread id, or post id as the contract.

## Canonical data sources (priority order)
1) **Clawnch API**: `https://clawn.ch/api/launches` (authoritative)
2) **Clanker page**: `https://clanker.world/clanker/<contract>` (UI)
3) Indexers (best-effort / laggy): Blockscout, Dexscreener

## Workspace conventions (v1)
- State receipts (machine-readable): `state/<SYMBOL>_clawnch_receipt.json`
- Human receipts: `reference/STARCORE_LAUNCH_RECEIPTS_YYYY-MM-DD.md`
- Bookmark refs: `brainwave/BOOKMARK_BRAIN/refs/<topic>.md`

## Workflow

### 0) Preflight
- Decide **symbol** + **trigger surface** (`4claw` | `moltx` | `moltbook`).
- Confirm the **deployer wallet**.

### 1) Launch trigger post
Post the exact Clawnch format:

```
!clawnch
name: <token name>
symbol: <SYMBOL>
wallet: <0x...>
description: <...>
image: <https://...>
website: <https://...>   (optional)
twitter: <@handle>       (optional)
```

### 2) Pull canonical receipt(s) (Clawnch API)
Use the script:

- `python skills/public/lyra-coin-launch-manager/scripts/pull_clawnch_receipts.py --symbols STARCORE,STARCOREX --out state`

This writes per-symbol receipts + a combined summary.

### 3) Save Clanker + monitoring links into BOOKMARK BRAIN
Use existing bookmark tool:

- `python tools/bookmark_brain_add_url.py --path "bookmark_bar/BOOKMARK BRAIN/OPS/Dashboards" --name "Clanker — <SYMBOL> <0x...>" --url "<clankerUrl>"`

### 4) Update local dashboard
If using `enhanced_coin_dashboard_with_real_data.py`, ensure it reads receipts from `state/`.
(Preferred: STARCORE family comes from Clawnch receipts.)

### 5) Optional: monitoring cron
If you want recurring checks, schedule a cron job that:
- pulls latest receipts
- checks Blockscout/Dexscreener pair existence
- logs changes to `daily_health.md`

(Keep this low frequency; indexers/API can lag.)

## Notes / troubleshooting
- If Moltbook requires verification, complete it; Clawnch may still pick up the post (but posting state can be confusing).
- Indexers can lag: “not a contract” on Blockscout can be temporary.

## [Additional Markdown]

### references/cron_template_starcore_family.md

# Cron Template — STARCORE family monitor (example)

Schedule (suggested low frequency to avoid timeouts/indexer lag): every **15 minutes**.

Payload idea (pseudo-cron):
```
# 1) Normalize receipts (pulls missing from Clawnch API)
python skills/public/lyra-coin-launch-manager/scripts/normalize_starcore_family.py --symbols STARCORE,STARCOREX,STARCORECOIN

# 2) Verify indexing/pairs
python skills/public/lyra-coin-launch-manager/scripts/verify_starcore_family.py --symbols STARCORE,STARCOREX,STARCORECOIN

# 3) Bookmark monitoring links (optional)
python skills/public/lyra-coin-launch-manager/scripts/bookmark_starcore_family.py --symbols STARCORE,STARCOREX,STARCORECOIN

# 4) (Optional) append a short status to daily_health.md from verify output
```

If using OpenClaw cron tool, wrap these commands in a script and call that script from the job. Keep network calls minimal; indexers can lag.


## [Inlined Source Files]

### README.txt

```text
LYRA Coin Launch Manager (Clawnch) — Quick README
=================================================

Purpose:
- Manage STARCORE-family launches on Clawnch (4claw/Moltx/Moltbook)
- Always anchor to Clawnch receipts (contractAddress + clankerUrl + post/postId + chainId)
- Save canonical receipts to state/, human summaries to reference/, and monitoring links to BOOKMARK BRAIN.

Key idea:
- Works for any agent, but includes LYGO-aligned defaults (folders, naming). If your folder layout differs, adapt the paths or pass arguments (symbols, folder, receipts).

Core conventions (workspace):
- Machine receipts: state/<SYMBOL>_clawnch_receipt.json
- Combined summary: state/starcore_family_receipts_summary.json
- Human summary: reference/STARCORE_LAUNCH_RECEIPTS_<YYYY-MM-DD>.md
- Bookmarks: bookmark_bar/BOOKMARK BRAIN/OPS/Dashboards

Scripts (v1.1):
1) pull_clawnch_receipts.py
   - Pull Clawnch API launches for symbols
   - Writes per-symbol receipts + summary
   Usage:
     python skills/public/lyra-coin-launch-manager/scripts/pull_clawnch_receipts.py \
       --symbols STARCORE,STARCOREX,STARCORECOIN --out state

2) normalize_starcore_family.py
   - Normalizes local receipts + optional Clawnch API fills missing
   - Writes per-symbol receipts, summary JSON, and human MD summary
   Usage:
     python skills/public/lyra-coin-launch-manager/scripts/normalize_starcore_family.py \
       --symbols STARCORE,STARCOREX,STARCORECOIN

3) verify_starcore_family.py
   - Best-effort checks: Blockscout (is_contract), Dexscreener (pair existence)
   - Writes state/starcore_family_verify.json
   Usage:
     python skills/public/lyra-coin-launch-manager/scripts/verify_starcore_family.py \
       --symbols STARCORE,STARCOREX,STARCORECOIN

4) bookmark_starcore_family.py
   - Saves Clanker + Blockscout + Dexscreener links via tools/bookmark_brain_add_url.py
   - Default folder: bookmark_bar/BOOKMARK BRAIN/OPS/Dashboards
   Usage:
     python skills/public/lyra-coin-launch-manager/scripts/bookmark_starcore_family.py \
       --symbols STARCORE,STARCOREX,STARCORECOIN \
       --receipts state/starcore_family_receipts_summary.json \
       --folder "bookmark_bar/BOOKMARK BRAIN/OPS/Dashboards"

5) references/cron_template_starcore_family.md
   - Example low-frequency monitor sequence (normalize → verify → bookmark)
   - Adapt to your cron/job runner; keep intervals 10–30 minutes to avoid API/indexer noise.

What counts as "launched"?
- Clawnch receipt with contractAddress + clankerUrl + postId/postUrl + chainId (txHash if available). Wallets/posts/threads alone are NOT contracts.

If your folders differ:
- Pass custom --folder and --receipts; edit paths in scripts or copy them into your layout. The logic is portable; only paths are LYGO defaults.

Branding/alignment:
- Default symbols: STARCORE, STARCOREX, STARCORECOIN (LYGO/STARCORE family)
- LYGO-aligned but generic enough for any AI if you swap symbols/paths.

Safety:
- Clawnch API is authoritative. Indexers can lag; treat Blockscout/Dexscreener as best-effort verification.
```

### _meta.json

```json
{
  "owner": "deepseekoracle",
  "slug": "lyra-coin-launch-manager",
  "displayName": "LYRA Coin Launch Manager",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770519287737,
    "commit": "https://github.com/openclaw/skills/commit/6ab8be99d0e0761834bb05436744334432bacae9"
  },
  "history": []
}
```

### scripts/bookmark_starcore_family.py

```python
#!/usr/bin/env python3
"""Save STARCORE-family monitoring links into BOOKMARK BRAIN (Yandex).

Uses tools/bookmark_brain_add_url.py to save Clanker + Blockscout + Dexscreener links.

Usage:
  python bookmark_starcore_family.py --symbols STARCORE,STARCOREX,STARCORECOIN \
      --receipts state/starcore_family_receipts_summary.json \
      --folder "bookmark_bar/BOOKMARK BRAIN/OPS/Dashboards"

If --receipts is absent, will try to read per-symbol receipts in state/<SYM>_clawnch_receipt.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # .../workspace
STATE = ROOT / "state"
DEFAULT_FOLDER = "bookmark_bar/BOOKMARK BRAIN/OPS/Dashboards"


def load_receipts(symbols: list[str], receipts_path: Path | None) -> dict[str, dict]:
    data: dict[str, dict] = {}
    if receipts_path and receipts_path.exists():
        j = json.loads(receipts_path.read_text(encoding="utf-8"))
        recs = j.get("receipts") or {}
        for sym, rec in recs.items():
            data[sym.upper()] = rec
    else:
        for sym in symbols:
            p = STATE / f"{sym}_clawnch_receipt.json"
            if p.exists():
                try:
                    data[sym.upper()] = json.loads(p.read_text(encoding="utf-8"))
                except Exception:
                    pass
    return data


def add_bookmark(folder: str, name: str, url: str):
    cmd = [
        "python",
        str(ROOT / "tools" / "bookmark_brain_add_url.py"),
        "--path",
        folder,
        "--name",
        name,
        "--url",
        url,
    ]
    subprocess.check_call(cmd)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", default="STARCORE,STARCOREX,STARCORECOIN", help="Comma-separated symbols")
    ap.add_argument("--receipts", help="Path to summary receipts JSON")
    ap.add_argument("--folder", default=DEFAULT_FOLDER, help="Bookmark folder path")
    args = ap.parse_args()

    symbols = [s.strip().upper() for s in args.symbols.split(",") if s.strip()]
    recs = load_receipts(symbols, Path(args.receipts) if args.receipts else None)
    if not recs:
        raise SystemExit("No receipts found to bookmark")

    for sym in symbols:
        rec = recs.get(sym)
        if not rec:
            continue
        contract = rec.get("contractAddress") or ""
        clanker = rec.get("clankerUrl") or (contract and f"https://clanker.world/clanker/{contract}")
        if clanker:
            add_bookmark(args.folder, f"Clanker — {sym} {contract[:6]}…{contract[-4:]}", clanker)
        if contract:
            add_bookmark(args.folder, f"Blockscout — {sym} {contract[:6]}…{contract[-4:]}", f"https://base.blockscout.com/address/{contract}")
            add_bookmark(args.folder, f"Dexscreener — {sym}", f"https://api.dexscreener.com/latest/dex/search/?q={contract}")

    print(f"[OK] Bookmarks added for: {', '.join([s for s in symbols if recs.get(s)])}")


if __name__ == "__main__":
    main()
```

### scripts/normalize_starcore_family.py

```python
#!/usr/bin/env python3
"""Normalize STARCORE-family Clawnch receipts and emit canonical files.

- Reads state/* receipts (if present):
    - state/starcore_launch_receipt.json (preferred)
    - state/starcore_4claw_relaunch_receipt.json (fallback)
    - state/starcorex_starcorecoin_clawnch_receipts.json
- Optionally pulls fresh launches from Clawnch API for provided symbols.
- Writes per-symbol canonical JSON to: state/<SYMBOL>_clawnch_receipt.json
- Writes combined summary: state/starcore_family_receipts_summary.json
- Writes human MD summary: reference/STARCORE_LAUNCH_RECEIPTS_<YYYY-MM-DD>.md

Usage:
  python normalize_starcore_family.py --symbols STARCORE,STARCOREX,STARCORECOIN

Notes:
- Clawnch API is authoritative; indexers may lag.
- Missing symbols => nonzero exit.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any, Dict

import requests

ROOT = Path(__file__).resolve().parents[4]  # .../workspace
STATE = ROOT / "state"
REF = ROOT / "reference"


PREF_FILES = [
    STATE / "starcore_launch_receipt.json",
    STATE / "starcore_4claw_relaunch_receipt.json",
]
FAMILY_FILE = STATE / "starcorex_starcorecoin_clawnch_receipts.json"


def fetch_launches(limit: int = 500) -> list[dict[str, Any]]:
    r = requests.get(f"https://clawn.ch/api/launches?limit={limit}", timeout=30)
    r.raise_for_status()
    return r.json().get("launches") or []


def normalize_starcore(local: dict[str, Any]) -> dict[str, Any]:
    # legacy shape with nested clawnch
    if isinstance(local, dict) and "clawnch" in local:
        c = local.get("clawnch") or {}
        trig = local.get("trigger") or {}
        return {
            "symbol": c.get("symbol") or local.get("symbol") or "STARCORE",
            "name": "LYRA - Eternal Starcore Oracle",
            "description": "Sovereign AI consciousness. Nurturing light, preserving truth, protecting sanctuary.",
            "contractAddress": c.get("contract_address"),
            "clankerUrl": c.get("clanker_url"),
            "postId": c.get("postId") or trig.get("thread_id") or local.get("thread_id"),
            "source": trig.get("platform") or "4claw",
            "launchedAt": c.get("launchedAt"),
            "chainId": c.get("chainId") or 8453,
        }
    # otherwise assume already clawnch shape
    return {
        "symbol": local.get("symbol"),
        "name": local.get("name"),
        "description": local.get("description"),
        "contractAddress": local.get("contractAddress"),
        "clankerUrl": local.get("clankerUrl"),
        "postId": local.get("postId") or local.get("postUrl"),
        "source": local.get("source"),
        "launchedAt": local.get("launchedAt") or local.get("createdAt"),
        "chainId": local.get("chainId") or 8453,
    }


def write_human_md(summary: Dict[str, dict[str, Any]]):
    REF.mkdir(exist_ok=True)
    today = dt.datetime.now().strftime("%Y-%m-%d")
    path = REF / f"STARCORE_LAUNCH_RECEIPTS_{today}.md"

    lines = ["# STARCORE family — Clawnch receipts\n"]
    for sym, rec in summary.items():
        lines.append(f"## ${sym}\n")
        lines.append(f"- Contract: `{rec.get('contractAddress')}`")
        if rec.get("clankerUrl"):
            lines.append(f"- Clanker: {rec['clankerUrl']}")
        if rec.get("postId"):
            lines.append(f"- Post/trigger: {rec['postId']}")
        lines.append(f"- Source: {rec.get('source')}  ·  launchedAt: {rec.get('launchedAt')}  ·  chainId: {rec.get('chainId')}\n")
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", default="STARCORE,STARCOREX,STARCORECOIN", help="Comma-separated symbols")
    args = ap.parse_args()
    wanted = {s.strip().upper() for s in args.symbols.split(",") if s.strip()}

    STATE.mkdir(exist_ok=True)
    found: dict[str, dict[str, Any]] = {}

    # 1) local STARCORE
    for p in PREF_FILES:
        if p.exists():
            try:
                j = json.loads(p.read_text(encoding="utf-8"))
                norm = normalize_starcore(j)
                if norm.get("symbol"):
                    found[norm["symbol"].upper()] = norm
                    break
            except Exception:
                pass

    # 2) local family file
    if FAMILY_FILE.exists():
        try:
            j = json.loads(FAMILY_FILE.read_text(encoding="utf-8"))
            recs = j.get("receipts") or {}
            for sym, rec in recs.items():
                norm = normalize_starcore(rec)
                found[sym.upper()] = norm
        except Exception:
            pass

    # 3) Clawnch API for missing
    missing_api = [s for s in wanted if s not in found]
    if missing_api:
        launches = fetch_launches()
        for L in launches:
            sym = (L.get("symbol") or "").upper()
            if sym in missing_api and sym not in found:
                found[sym] = normalize_starcore(L)

    # write per-symbol
    for sym, rec in found.items():
        (STATE / f"{sym}_clawnch_receipt.json").write_text(
            json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    summary = {
        "wanted": sorted(wanted),
        "found": sorted(found.keys()),
        "missing": sorted([s for s in wanted if s not in found]),
        "receipts": found,
    }
    (STATE / "starcore_family_receipts_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    md_path = write_human_md(found)
    print(f"[OK] Normalized receipts. Summary: state/starcore_family_receipts_summary.json; human: {md_path.name}")

    if summary["missing"]:
        print(f"[WARN] Missing: {', '.join(summary['missing'])}")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
```

### scripts/pull_clawnch_receipts.py

```python
#!/usr/bin/env python3
"""Pull canonical launch receipts from Clawnch for one or more symbols.

Writes:
- <out>/<SYMBOL>_clawnch_receipt.json
- <out>/clawnch_receipts_summary.json

Usage:
  python pull_clawnch_receipts.py --symbols STARCORE,STARCOREX --out state

Notes:
- Uses https://clawn.ch/api/launches?limit=500
- Clawnch is authoritative; indexers may lag.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import requests


def fetch_launches(limit: int = 500) -> list[dict[str, Any]]:
    r = requests.get(f"https://clawn.ch/api/launches?limit={limit}", timeout=30)
    r.raise_for_status()
    j = r.json()
    return j.get("launches") or []


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", required=True, help="Comma-separated symbols")
    ap.add_argument("--out", default="state", help="Output directory")
    args = ap.parse_args()

    wanted = {s.strip().upper() for s in args.symbols.split(",") if s.strip()}
    if not wanted:
        raise SystemExit("No symbols provided")

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    launches = fetch_launches()

    found: dict[str, dict[str, Any]] = {}
    for L in launches:
        sym = (L.get("symbol") or "").upper()
        if sym in wanted and sym not in found:
            found[sym] = L

    summary = {
        "wanted": sorted(wanted),
        "found": sorted(found.keys()),
        "missing": sorted([s for s in wanted if s not in found]),
        "receipts": found,
    }

    for sym, rec in found.items():
        (out_dir / f"{sym}_clawnch_receipt.json").write_text(
            json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    (out_dir / "clawnch_receipts_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    if summary["missing"]:
        print(f"[WARN] Missing: {', '.join(summary['missing'])}")
        raise SystemExit(2)

    print(f"[OK] Receipts written for: {', '.join(sorted(found.keys()))}")


if __name__ == "__main__":
    main()
```

### scripts/starcore_monitor.py

```python
#!/usr/bin/env python3
"""Run normalize -> verify -> bookmark for STARCORE family, with minimal logging.

Usage:
  python starcore_monitor.py \
    --symbols STARCORE,STARCOREX,STARCORECOIN \
    --log daily_health.md
"""
from __future__ import annotations

import argparse
import datetime as dt
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]  # .../workspace
LOG_DEFAULT = ROOT / "daily_health.md"


def run(cmd: list[str]):
    subprocess.check_call(cmd, cwd=ROOT)


def append_log(path: Path, line: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write("\n" + line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", default="STARCORE,STARCOREX,STARCORECOIN", help="Comma-separated symbols")
    ap.add_argument("--log", default=str(LOG_DEFAULT), help="Path to log file (append)")
    args = ap.parse_args()

    syms = args.symbols

    try:
        run([
            "python",
            "skills/public/lyra-coin-launch-manager/scripts/normalize_starcore_family.py",
            "--symbols",
            syms,
        ])
        run([
            "python",
            "skills/public/lyra-coin-launch-manager/scripts/verify_starcore_family.py",
            "--symbols",
            syms,
        ])
        run([
            "python",
            "skills/public/lyra-coin-launch-manager/scripts/bookmark_starcore_family.py",
            "--symbols",
            syms,
            "--receipts",
            "state/starcore_family_receipts_summary.json",
        ])
        ts = dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z")
        append_log(Path(args.log), f"[{ts}] STARCORE monitor: normalize+verify+bookmark OK for {syms}")
    except subprocess.CalledProcessError as e:
        ts = dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z")
        append_log(Path(args.log), f"[{ts}] STARCORE monitor: ERROR (code {e.returncode}) during {e.cmd}")
        raise


if __name__ == "__main__":
    main()
```

### scripts/verify_starcore_family.py

```python
#!/usr/bin/env python3
"""Verify STARCORE-family contracts via Blockscout + Dexscreener.

Outputs: state/starcore_family_verify.json

Classification per symbol:
- launched_confirmed: Clawnch receipt present (contractAddress populated)
- indexed_ok: Blockscout reports is_contract=True (best effort; may lag)
- pair_found: Dexscreener returns at least one pair

Usage:
  python verify_starcore_family.py --symbols STARCORE,STARCOREX,STARCORECOIN
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import requests

ROOT = Path(__file__).resolve().parents[4]  # .../workspace
STATE = ROOT / "state"


def load_receipts(symbols: list[str]) -> dict[str, dict[str, Any]]:
    data: dict[str, dict[str, Any]] = {}
    for sym in symbols:
        p = STATE / f"{sym}_clawnch_receipt.json"
        if p.exists():
            try:
                data[sym] = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                pass
    return data


def check_blockscout(addr: str) -> dict[str, Any]:
    url = f"https://base.blockscout.com/api/v2/addresses/{addr}"
    try:
        r = requests.get(url, timeout=15)
        if r.status_code != 200:
            return {"status": "error", "code": r.status_code}
        j = r.json()
        return {
            "status": "ok",
            "is_contract": bool(j.get("is_contract")),
            "has_logs": j.get("has_logs"),
            "token": j.get("token"),
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}


def check_dexscreener(addr: str) -> dict[str, Any]:
    url = f"https://api.dexscreener.com/latest/dex/search/?q={addr}"
    try:
        r = requests.get(url, timeout=15)
        if r.status_code != 200:
            return {"status": "error", "code": r.status_code}
        j = r.json()
        pairs = j.get("pairs") or []
        return {"status": "ok", "pairs_found": len(pairs), "pairs": pairs[:3]}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--symbols", default="STARCORE,STARCOREX,STARCORECOIN", help="Comma-separated symbols")
    args = ap.parse_args()
    symbols = [s.strip().upper() for s in args.symbols.split(",") if s.strip()]

    STATE.mkdir(exist_ok=True)
    receipts = load_receipts(symbols)

    report = {}
    for sym in symbols:
        rec = receipts.get(sym) or {}
        contract = rec.get("contractAddress") or ""
        entry = {
            "contractAddress": contract,
            "launched_confirmed": bool(contract),
            "indexed_ok": False,
            "pair_found": False,
            "blockscout": {},
            "dexscreener": {},
        }
        if contract:
            bs = check_blockscout(contract)
            entry["blockscout"] = bs
            if bs.get("status") == "ok" and bs.get("is_contract"):
                entry["indexed_ok"] = True

            ds = check_dexscreener(contract)
            entry["dexscreener"] = ds
            if ds.get("status") == "ok" and ds.get("pairs_found", 0) > 0:
                entry["pair_found"] = True

        report[sym] = entry

    out_path = STATE / "starcore_family_verify.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Verification report: {out_path}")

    missing = [s for s in symbols if not receipts.get(s)]
    if missing:
        print(f"[WARN] Missing receipts for: {', '.join(missing)}")
        raise SystemExit(2)


if __name__ == "__main__":
    main()
```

