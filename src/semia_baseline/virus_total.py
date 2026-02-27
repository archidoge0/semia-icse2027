"""
VirusTotal Baseline Agent: deterministic ZIP bundling, VT API lookup/upload,
and verdict normalization to canonical labels (resources/malicious_labels.txt).

Output: output/benchmark_vts.csv (skill_id, sha256, vt_url, vt_info, malicious_labels).

Packaging: We build a deterministic ZIP (sorted paths, fixed mtime, deflate level 6).
Hash may differ from ClawHub's published hash if their packaging spec (file set,
order, or compression) differs; our hash is stable and used for VT lookup/upload.
"""

from __future__ import annotations

import csv
import hashlib
import io
import os
import zipfile
from pathlib import Path
from typing import Any

import httpx
from dotenv import load_dotenv

# Default paths (relative to project root)
PROJECT_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = PROJECT_ROOT / "resources" / "skills" / "skills"
MALICIOUS_LABELS_PATH = PROJECT_ROOT / "resources" / "malicious_labels.txt"
BENCHMARK_ROOT_CSV = PROJECT_ROOT / "output" / "benchmark_root.csv"
BENCHMARK_VTS_CSV = PROJECT_ROOT / "output" / "benchmark_vts.csv"

# Deterministic ZIP: fixed timestamp and compression for reproducible hashes
ZIP_EPOCH = (1980, 1, 1, 0, 0, 0)
ZIP_COMPRESSION = zipfile.ZIP_DEFLATED
ZIP_COMPRESSION_LEVEL = 6  # default for zlib

# VT API v3
VT_BASE = "https://www.virustotal.com/api/v3"
# Free tier: 4 requests/min; use 16s between requests to stay safe
VT_RATE_LIMIT_SEC = 16

# Canonical labels we are allowed to output (from malicious_labels.txt)
CANONICAL_LABELS = frozenset(
    {
        "hidden_prerequisite",
        "obfuscated_payload",
        "description_behavior_mismatch",
        "undisclosed_exfiltration",
        "impersonation",
        "unclassify",
    }
)

# Mapping from VT verdict categories / engine results to canonical labels.
# Keys are lowercased substrings; value is the canonical label.
# Order matters: first match wins; "unclassify" used when no match or clean.
VT_TO_CANONICAL: list[tuple[list[str], str]] = [
    # obfuscation / packed / encoded payloads
    (["obfuscat", "packed", "packer", "crypt", "encoded", "base64", "eval"], "obfuscated_payload"),
    # exfiltration / trojan / backdoor / C2
    (
        [
            "trojan",
            "backdoor",
            "exfiltrat",
            "stealer",
            "keylog",
            "c2",
            "command and control",
            "malware",
            "virus",
            "worm",
            "ransom",
            "dropper",
            "spyware",
        ],
        "undisclosed_exfiltration",
    ),
    # phishing / impersonation / PUA / fake
    (
        [
            "phish",
            "impersonat",
            "pua",
            "potentially unwanted",
            "pup",
            "adware",
            "fake",
            "typosquat",
        ],
        "impersonation",
    ),
    # generic "suspicious" or "risk" without clearer category
    (["suspicious", "risk", "generic"], "unclassify"),
]


def _load_canonical_labels(path: Path | None = None) -> frozenset[str]:
    """Load canonical labels from resources/malicious_labels.txt."""
    path = path or MALICIOUS_LABELS_PATH
    if not path.exists():
        return CANONICAL_LABELS  # fallback to default
    labels = set()
    with path.open() as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                labels.add(line)
    return frozenset(labels)


def build_deterministic_zip(skill_dir: Path) -> bytes:
    """
    Build a deterministic ZIP of the skill directory (same as ClawHub packaging).
    Includes all files under skill_dir, sorted by path, with fixed mtime and compression.
    """
    buffer = io.BytesIO()
    skill_dir = Path(skill_dir).resolve()
    if not skill_dir.is_dir():
        raise NotADirectoryError(str(skill_dir))

    # Collect all files with relative paths, sorted for reproducibility
    entries: list[tuple[Path, Path]] = []
    for root, _, files in os.walk(skill_dir, topdown=True):
        root_path = Path(root)
        for name in sorted(files):
            full = root_path / name
            try:
                rel = full.relative_to(skill_dir)
            except ValueError:
                continue
            entries.append((full, rel))

    entries.sort(key=lambda e: str(e[1]))

    with zipfile.ZipFile(
        buffer,
        "w",
        ZIP_COMPRESSION,
        compresslevel=ZIP_COMPRESSION_LEVEL,
        strict_timestamps=False,
    ) as zf:
        for full_path, rel_path in entries:
            if not full_path.is_file():
                continue
            zinfo = zipfile.ZipInfo(str(rel_path), date_time=ZIP_EPOCH)
            zinfo.compress_type = ZIP_COMPRESSION
            with full_path.open("rb") as f:
                zf.writestr(zinfo, f.read(), compress_type=ZIP_COMPRESSION)

    return buffer.getvalue()


def sha256_zip(skill_dir: Path) -> str:
    """Compute SHA-256 of the deterministic ZIP for the skill at skill_dir."""
    zip_bytes = build_deterministic_zip(skill_dir)
    return hashlib.sha256(zip_bytes).hexdigest()


def get_skill_list_from_root_csv(csv_path: Path | None = None) -> list[str]:
    """Read skill_id column from benchmark_root.csv. Returns empty list if file missing."""
    path = csv_path or BENCHMARK_ROOT_CSV
    if not path.exists():
        return []
    skill_ids = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sid = (row.get("skill_id") or "").strip()
            if sid:
                skill_ids.append(sid)
    return skill_ids


def get_skill_list_from_fs(skills_dir: Path | None = None) -> list[str]:
    """Scan resources/skills/skills/{owner}/{slug} and return skill_ids (owner/slug)."""
    root = Path(skills_dir or SKILLS_DIR)
    if not root.is_dir():
        return []
    skill_ids = []
    for owner_dir in sorted(root.iterdir()):
        if not owner_dir.is_dir():
            continue
        for slug_dir in sorted(owner_dir.iterdir()):
            if not slug_dir.is_dir():
                continue
            meta = slug_dir / "_meta.json"
            if meta.exists():
                skill_ids.append(f"{owner_dir.name}/{slug_dir.name}")
    return skill_ids


def skill_id_to_path(skill_id: str, skills_dir: Path | None = None) -> Path | None:
    """Convert skill_id (owner/slug) to absolute path. Returns None if not found."""
    root = Path(skills_dir or SKILLS_DIR)
    if "/" not in skill_id:
        return None
    owner, slug = skill_id.split("/", 1)
    path = root / owner / slug
    return path if path.is_dir() else None


def vt_get_file_report(sha256_hash: str, api_key: str, client: httpx.Client) -> dict[str, Any] | None:
    """GET /files/{id} with id = SHA-256. Returns parsed JSON data or None on 404/error."""
    resp = client.get(
        f"{VT_BASE}/files/{sha256_hash}",
        headers={"x-apikey": api_key},
        timeout=30.0,
    )
    if resp.status_code == 404:
        return None
    resp.raise_for_status()
    return resp.json()


def vt_upload_file(
    file_bytes: bytes, filename: str, api_key: str, client: httpx.Client
) -> dict[str, Any]:
    """POST /files: upload file for scanning. Returns parsed JSON."""
    resp = client.post(
        f"{VT_BASE}/files",
        headers={"x-apikey": api_key},
        files={"file": (filename, file_bytes)},
        timeout=60.0,
    )
    resp.raise_for_status()
    return resp.json()


def normalize_vt_verdict_to_labels(vt_data: dict[str, Any], canonical: frozenset[str]) -> str:
    """
    Map VT file report to canonical malicious labels (pipe-separated).
    Uses last_analysis_stats, threat_verdict, last_analysis_results, sandbox_verdicts.
    """
    if not vt_data or "data" not in vt_data:
        return "unclassify"
    attrs = vt_data.get("data", {}).get("attributes", {}) or {}
    stats = attrs.get("last_analysis_stats") or {}
    malicious_count = stats.get("malicious", 0) or 0
    suspicious_count = stats.get("suspicious", 0) or 0

    labels: set[str] = set()
    threat_verdict = (attrs.get("threat_verdict") or "").strip().upper()
    if malicious_count == 0 and suspicious_count == 0 and threat_verdict not in (
        "VERDICT_MALICIOUS",
        "VERDICT_SUSPICIOUS",
    ):
        return "unclassify"

    # Collect all verdict strings to match against
    texts: list[str] = []
    if threat_verdict:
        texts.append(threat_verdict.replace("_", " ").lower())
    if attrs.get("popular_threat_category"):
        texts.append(str(attrs["popular_threat_category"]).lower())
    for engine, result in (attrs.get("last_analysis_results") or {}).items():
        if isinstance(result, dict) and result.get("result"):
            texts.append(str(result["result"]).lower())
        elif isinstance(result, str):
            texts.append(result.lower())
    for sandbox_name, verdict in (attrs.get("sandbox_verdicts") or {}).items():
        if isinstance(verdict, dict):
            for cls in verdict.get("malware_classification") or []:
                texts.append(str(cls).lower())
            for name in verdict.get("malware_names") or []:
                texts.append(str(name).lower())

    combined = " ".join(texts)
    for keywords, label in VT_TO_CANONICAL:
        if label not in canonical:
            continue
        for kw in keywords:
            if kw in combined:
                labels.add(label)
                break

    if not labels:
        labels.add("unclassify")
    return "|".join(sorted(labels))


def get_existing_skill_ids_in_vts_csv(csv_path: Path) -> set[str]:
    """Return set of skill_ids that already have a row in benchmark_vts.csv."""
    if not csv_path.exists():
        return set()
    existing = set()
    with open(csv_path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if sid:
                existing.add(sid)
    return existing


def run_vt_baseline(
    skill_ids: list[str] | None = None,
    *,
    api_key: str | None = None,
    skills_dir: Path | None = None,
    output_path: Path | None = None,
    rate_limit_sec: float = VT_RATE_LIMIT_SEC,
    dry_run: bool = False,
    skip_existing: bool = True,
    limit: int = 0,
) -> None:
    """
    For each skill: build deterministic ZIP, compute SHA-256, lookup VT (or upload),
    normalize verdict to canonical labels, append to benchmark_vts.csv.
    If skip_existing is True, skills already present in the CSV are skipped (resume).
    If limit > 0, at most that many skills are processed in this run.
    """
    import time

    load_dotenv()
    key = api_key or os.environ.get("VT_API_KEY")
    if not key and not dry_run:
        raise ValueError("VT_API_KEY not set; set in .env or pass api_key")

    skills_dir = Path(skills_dir or SKILLS_DIR)
    out_path = Path(output_path or BENCHMARK_VTS_CSV)
    canonical = _load_canonical_labels()

    if skill_ids is None:
        skill_ids = get_skill_list_from_root_csv()
        if not skill_ids:
            skill_ids = get_skill_list_from_fs(skills_dir)

    existing = get_existing_skill_ids_in_vts_csv(out_path) if skip_existing else set()
    to_process = [s for s in skill_ids if s not in existing]
    if limit > 0:
        to_process = to_process[:limit]
    if not to_process and existing:
        return  # All done

    out_path.parent.mkdir(parents=True, exist_ok=True)
    write_header = not out_path.exists() or out_path.stat().st_size == 0
    fieldnames = ["skill_id", "sha256", "vt_url", "vt_info", "malicious_labels"]

    with open(out_path, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        if write_header:
            writer.writeheader()

        with httpx.Client() as client:
            for i, skill_id in enumerate(to_process):
                skill_path = skill_id_to_path(skill_id, skills_dir)
                if not skill_path:
                    row = {
                        "skill_id": skill_id,
                        "sha256": "",
                        "vt_url": "",
                        "vt_info": "skill_dir_not_found",
                        "malicious_labels": "unclassify",
                    }
                    writer.writerow(row)
                    continue

                try:
                    zip_bytes = build_deterministic_zip(skill_path)
                    sha = hashlib.sha256(zip_bytes).hexdigest()
                except Exception as e:
                    row = {
                        "skill_id": skill_id,
                        "sha256": "",
                        "vt_url": "",
                        "vt_info": f"zip_error:{e!s}",
                        "malicious_labels": "unclassify",
                    }
                    writer.writerow(row)
                    continue

                vt_url = f"https://www.virustotal.com/gui/file/{sha}"
                vt_info = ""
                malicious_labels = "unclassify"

                if not dry_run and key:
                    if i > 0:
                        time.sleep(rate_limit_sec)
                    data = vt_get_file_report(sha, key, client)
                    if data is None:
                        # Upload and optionally wait for report (or leave for next run)
                        time.sleep(rate_limit_sec)
                        try:
                            upload_resp = vt_upload_file(
                                zip_bytes, f"{skill_id.replace('/', '_')}.zip", key, client
                            )
                            # Upload returns analysis id; file is now in VT
                            vt_info = "uploaded"
                            # Re-fetch report after upload (may need polling in practice)
                            time.sleep(rate_limit_sec)
                            data = vt_get_file_report(sha, key, client)
                        except httpx.HTTPStatusError as e:
                            vt_info = f"upload_error:{e.response.status_code}"
                    if data:
                        attrs = data.get("data", {}).get("attributes", {}) or {}
                        stats = attrs.get("last_analysis_stats") or {}
                        vt_info = f"malicious={stats.get('malicious', 0)} suspicious={stats.get('suspicious', 0)}"
                        malicious_labels = normalize_vt_verdict_to_labels(data, canonical)

                row = {
                    "skill_id": skill_id,
                    "sha256": sha,
                    "vt_url": vt_url,
                    "vt_info": vt_info or "",
                    "malicious_labels": malicious_labels,
                }
                writer.writerow(row)
