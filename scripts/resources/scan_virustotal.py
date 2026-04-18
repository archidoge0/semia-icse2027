#!/usr/bin/env python3
"""Scan skills via VirusTotal API.

Creates deterministic ZIP archives of skill directories, computes SHA256,
checks VT for existing results, uploads if needed, and saves results.

SAFETY: This script NEVER executes any skill code. It only reads files
from disk, packages them into ZIPs, and submits to VT for analysis.

Usage:
    uv run python scripts/resources/scan_virustotal.py \
        --scope scope/dev_dataset.scope \
        --output output/vt_scan_results.csv

    # Dry run (show what would be scanned):
    uv run python scripts/resources/scan_virustotal.py \
        --scope scope/dev_dataset.scope --dry-run

    # Limit to N skills:
    uv run python scripts/resources/scan_virustotal.py \
        --scope scope/dev_dataset.scope --limit 2
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import time
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
DEFAULT_EXISTING_VT = REPO_ROOT / "output" / "benchmark_vts.csv"
DEFAULT_OUTPUT = REPO_ROOT / "resources" / "vt_scan_results.csv"
DEFAULT_PROGRESS = REPO_ROOT / "resources" / "vt_scan_progress.json"

VT_API_BASE = "https://www.virustotal.com/api/v3"
VT_GUI_BASE = "https://www.virustotal.com/gui/file"

RATE_LIMIT_SLEEP = 15
POLL_INTERVAL = 30
MAX_POLL_ATTEMPTS = 40

OUTPUT_COLUMNS = [
    "skill_id",
    "is_suspicious",
    "sha256",
    "vt_url",
    "vt_info",
]

# Fixed timestamp for deterministic ZIPs (2026-01-01 00:00:00 UTC)
FIXED_MTIME = (2026, 1, 1, 0, 0, 0)


def load_api_key() -> str:
    from dotenv import load_dotenv

    load_dotenv(REPO_ROOT / ".env")
    key = os.environ.get("SEMIA_AUDIT_VT_API_KEY", "").strip()
    if not key:
        raise SystemExit(
            "SEMIA_AUDIT_VT_API_KEY not set. Add it to .env or export it."
        )
    return key


def load_scope(scope_file: Path) -> list[str]:
    return [ln.strip() for ln in scope_file.read_text().splitlines() if ln.strip()]


def load_existing_vt(path: Path) -> set[str]:
    if not path.exists():
        return set()
    skills: set[str] = set()
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            sid = row.get("skill_id", "").strip()
            if sid:
                skills.add(sid)
    return skills


def load_progress(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_progress(path: Path, progress: dict[str, dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(progress, indent=2, ensure_ascii=False), encoding="utf-8")


def build_deterministic_zip(skill_dir: Path) -> bytes:
    """Create a deterministic ZIP of a skill directory.

    - Entries sorted alphabetically by path
    - Fixed mtime for reproducible hashes
    - Deflate compression
    - No OS-specific metadata
    """
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        all_files: list[Path] = []
        for root, dirs, files in os.walk(skill_dir):
            dirs.sort()
            for fname in files:
                all_files.append(Path(root) / fname)

        all_files.sort(key=lambda p: str(p.relative_to(skill_dir)))

        for fpath in all_files:
            rel = str(fpath.relative_to(skill_dir))
            info = zipfile.ZipInfo(filename=rel, date_time=FIXED_MTIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            data = fpath.read_bytes()
            zf.writestr(info, data)

    return buf.getvalue()


def compute_sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def vt_get_file_report(sha256: str, api_key: str) -> dict | None:
    """GET /files/{sha256} — returns file report or None if not found."""
    import requests

    url = f"{VT_API_BASE}/files/{sha256}"
    headers = {"x-apikey": api_key}
    resp = requests.get(url, headers=headers, timeout=60)
    if resp.status_code == 200:
        return resp.json()
    if resp.status_code == 404:
        return None
    resp.raise_for_status()
    return None


def vt_upload_file(zip_data: bytes, filename: str, api_key: str) -> str:
    """POST /files — upload ZIP, return analysis ID."""
    import requests

    url = f"{VT_API_BASE}/files"
    headers = {"x-apikey": api_key}
    files = {"file": (filename, zip_data, "application/zip")}
    resp = requests.post(url, headers=headers, files=files, timeout=120)
    resp.raise_for_status()
    data = resp.json()
    return data["data"]["id"]


def vt_get_analysis(analysis_id: str, api_key: str) -> dict:
    """GET /analyses/{id} — poll until analysis completes."""
    import requests

    url = f"{VT_API_BASE}/analyses/{analysis_id}"
    headers = {"x-apikey": api_key}
    resp = requests.get(url, headers=headers, timeout=60)
    resp.raise_for_status()
    return resp.json()


def extract_vt_info(report: dict) -> tuple[bool, str]:
    """Extract is_suspicious and vt_info from a VT file report."""
    attrs = report.get("data", {}).get("attributes", {})

    ai_results = attrs.get("crowdsourced_ai_results", [])
    vt_info = ""
    if ai_results:
        for result in ai_results:
            analysis_text = result.get("analysis", "")
            if analysis_text:
                vt_info = analysis_text
                break

    stats = attrs.get("last_analysis_stats", {})
    malicious_count = stats.get("malicious", 0)
    suspicious_count = stats.get("suspicious", 0)

    is_suspicious = (malicious_count + suspicious_count) > 0

    if not is_suspicious and vt_info:
        lower_info = vt_info.lower()
        suspicious_keywords = [
            "malicious", "suspicious", "backdoor", "trojan",
            "c2", "exfiltrat", "obfuscat", "hardcoded ip",
        ]
        if any(kw in lower_info for kw in suspicious_keywords):
            is_suspicious = True

    return is_suspicious, vt_info


def scan_skill(
    skill_id: str,
    skill_dir: Path,
    api_key: str,
    progress: dict[str, dict],
    progress_path: Path,
) -> dict[str, str] | None:
    """Scan a single skill. Returns a result row dict or None on failure."""
    owner, slug = skill_id.split("/", 1)
    zip_filename = f"{owner}__{slug}.zip"

    print(f"  Packaging {skill_id} ...", flush=True)
    zip_data = build_deterministic_zip(skill_dir)
    sha256 = compute_sha256(zip_data)
    print(f"  SHA256: {sha256}")

    if skill_id in progress and progress[skill_id].get("sha256") == sha256:
        prev = progress[skill_id]
        if prev.get("status") == "done":
            print(f"  Already scanned (from progress). Skipping.")
            return prev.get("result")

    vt_url = f"{VT_GUI_BASE}/{sha256}"

    print(f"  Checking VT for existing report ...", flush=True)
    time.sleep(RATE_LIMIT_SLEEP)
    report = vt_get_file_report(sha256, api_key)

    if report is None:
        print(f"  Not found in VT. Uploading ...", flush=True)
        time.sleep(RATE_LIMIT_SLEEP)
        analysis_id = vt_upload_file(zip_data, zip_filename, api_key)
        print(f"  Uploaded. Analysis ID: {analysis_id}")

        for attempt in range(1, MAX_POLL_ATTEMPTS + 1):
            time.sleep(POLL_INTERVAL)
            print(f"  Polling analysis ({attempt}/{MAX_POLL_ATTEMPTS}) ...", flush=True)
            analysis = vt_get_analysis(analysis_id, api_key)
            status = analysis.get("data", {}).get("attributes", {}).get("status", "")
            if status == "completed":
                print(f"  Analysis completed.")
                break
            print(f"  Status: {status}")
        else:
            print(f"  WARNING: Analysis timed out for {skill_id}")
            progress[skill_id] = {"sha256": sha256, "status": "timeout"}
            save_progress(progress_path, progress)
            return None

        time.sleep(RATE_LIMIT_SLEEP)
        report = vt_get_file_report(sha256, api_key)
        if report is None:
            print(f"  WARNING: Could not retrieve report after upload for {skill_id}")
            progress[skill_id] = {"sha256": sha256, "status": "no_report"}
            save_progress(progress_path, progress)
            return None

    is_suspicious, vt_info = extract_vt_info(report)
    print(f"  is_suspicious: {is_suspicious}")
    if vt_info:
        print(f"  vt_info: {vt_info[:120]}...")

    result = {
        "skill_id": skill_id,
        "is_suspicious": str(is_suspicious).lower(),
        "sha256": sha256,
        "vt_url": vt_url,
        "vt_info": vt_info,
    }

    progress[skill_id] = {"sha256": sha256, "status": "done", "result": result}
    save_progress(progress_path, progress)
    return result



def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scan skills via VirusTotal API"
    )
    parser.add_argument(
        "--scope", required=True, type=Path,
        help="Scope file listing skill IDs",
    )
    parser.add_argument(
        "--skills-dir", type=Path, default=DEFAULT_SKILLS_DIR,
        help="Root directory of skill sources",
    )
    parser.add_argument(
        "--existing-vt", type=Path, default=DEFAULT_EXISTING_VT,
        help="Existing benchmark_vts.csv to skip already-scanned skills",
    )
    parser.add_argument(
        "--output", type=Path, default=DEFAULT_OUTPUT,
        help="Output CSV path",
    )
    parser.add_argument(
        "--progress", type=Path, default=DEFAULT_PROGRESS,
        help="Progress JSON for resumability",
    )
    parser.add_argument(
        "--limit", type=int, default=0,
        help="Limit number of skills to scan (0 = all)",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Show what would be scanned without calling VT API",
    )
    args = parser.parse_args()

    scope_skills = load_scope(args.scope)
    existing = load_existing_vt(args.existing_vt)

    to_scan: list[tuple[str, Path]] = []
    for sid in scope_skills:
        if sid in existing:
            continue
        owner, slug = sid.split("/", 1)
        skill_dir = args.skills_dir / owner / slug
        if not skill_dir.is_dir():
            print(f"SKIP {sid}: directory not found at {skill_dir}")
            continue
        to_scan.append((sid, skill_dir))

    if args.limit > 0:
        to_scan = to_scan[: args.limit]

    print(f"Scope: {len(scope_skills)} skills")
    print(f"Already in VT benchmark: {len(existing & set(scope_skills))}")
    print(f"To scan: {len(to_scan)}")

    if args.dry_run:
        print("\nDry run — skills that would be scanned:")
        for sid, skill_dir in to_scan:
            zip_data = build_deterministic_zip(skill_dir)
            sha256 = compute_sha256(zip_data)
            print(f"  {sid}  sha256={sha256}")
        return

    api_key = load_api_key()
    progress = load_progress(args.progress)

    results: list[dict[str, str]] = []
    for i, (sid, skill_dir) in enumerate(to_scan, 1):
        print(f"\n[{i}/{len(to_scan)}] {sid}")
        try:
            result = scan_skill(sid, skill_dir, api_key, progress, args.progress)
            if result:
                results.append(result)
        except Exception as exc:
            print(f"  ERROR: {exc}")
            progress[sid] = {"status": "error", "error": str(exc)}
            save_progress(args.progress, progress)

    args.output.parent.mkdir(parents=True, exist_ok=True)

    existing_results: list[dict[str, str]] = []
    if args.output.exists():
        with open(args.output, encoding="utf-8", newline="") as fh:
            existing_results = list(csv.DictReader(fh))
    existing_sids = {r["skill_id"] for r in existing_results}
    for r in results:
        if r["skill_id"] not in existing_sids:
            existing_results.append(r)
    all_results = sorted(existing_results, key=lambda r: r["skill_id"])

    with open(args.output, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(all_results)

    print(f"\nWrote {len(all_results)} rows -> {args.output}")
    print(f"  New scans this run: {len(results)}")


if __name__ == "__main__":
    main()
