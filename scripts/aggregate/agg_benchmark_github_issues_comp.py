#!/usr/bin/env python3
"""Build comparison CSV from scope: for each skill, ask LLM whether VT and Sandbox hit the GitHub-issue malice.

- If output CSV already exists: skip LLM, load that CSV and print total samples and for VT and Sandbox:
  FN, FP, recall, F1 (every skill is treated as positive).
- Otherwise: load scope, run LLM per skill, write output CSV.
"""

from __future__ import annotations

import csv
import json
import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_SCOPE = REPO_ROOT / "scope" / "github_issues.scope"
ISSUES_CSV = REPO_ROOT / "output" / "benchmark_github_issues.csv"
VTS_CSV = REPO_ROOT / "resources" / "clawhub-virustotal-2026_02_26.csv"
SANDBOX_CSV = REPO_ROOT / "output" / "record_sandbox.csv"
GITHUB_ISSUES_DIR = REPO_ROOT / "resources" / "github_issues"
OUT_CSV = REPO_ROOT / "output" / "benchmark_github_issues_comp.csv"


def parse_issue_number(url: str) -> int | None:
    """Extract issue number from GitHub issue URL, or None."""
    if not url or not url.strip():
        return None
    m = re.match(
        r"https?://(?:www\.)?github\.com/[^/]+/[^/]+/issues/(\d+)/?",
        url.strip(),
        re.IGNORECASE,
    )
    return int(m.group(1)) if m else None


def load_scope(path: Path) -> list[str]:
    """Return list of skill_ids (one per line, stripped, non-empty)."""
    if not path.exists():
        return []
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_issues_by_skill(path: Path) -> dict[str, dict]:
    """By skill_id: { github_issue_url } (first row per skill)."""
    by_skill: dict[str, dict] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if not sid:
                continue
            if sid not in by_skill:
                url = (row.get("github_issue_url") or "").strip()
                by_skill[sid] = {"github_issue_url": url}
    return by_skill


def _parse_bool(s: str) -> bool:
    return (s or "").strip().lower() in ("true", "1", "yes")


def compute_metrics_and_print(comparison_path: Path) -> None:
    """Load comparison CSV; assume every skill is positive. Print FN, FP, recall, F1 and total N for VT and Sandbox."""
    rows: list[dict] = []
    with open(comparison_path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if not sid:
                continue
            rows.append({
                "vt_hit": _parse_bool(row.get("vt_hit") or ""),
                "sandbox_hit": _parse_bool(row.get("sandbox_hit") or ""),
            })

    n = len(rows)
    print(f"Total samples: {n}")

    def metrics(name: str, pred_positive: list[bool]) -> None:
        tp = sum(1 for pred in pred_positive if pred)
        fn = n - tp
        fp = 0
        recall = tp / n if n > 0 else 0.0
        f1 = 2 * recall / (1 + recall) if recall > 0 else 0.0
        print(f"{name}: FN={fn}, FP={fp}, recall={recall:.4f}, F1={f1:.4f}  (TP={tp})")

    metrics("VT", [r["vt_hit"] for r in rows])
    metrics("Sandbox", [r["sandbox_hit"] for r in rows])


def load_vt_by_skill(path: Path) -> dict[str, list[dict]]:
    """By skill_id: list of raw VT rows (is_suspicious, vt_url, vt_confidence, vt_info)."""
    by_skill: dict[str, list[dict]] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if not sid:
                continue
            by_skill.setdefault(sid, []).append(dict(row))
    return by_skill


def load_sandbox_by_skill(path: Path) -> dict[str, dict]:
    """By skill_id: single row (skill_id, duration_ms, risk_level, raw_risks, malicious_labels, label_evidence, ...)."""
    by_skill: dict[str, dict] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if sid:
                by_skill[sid] = dict(row)
    return by_skill


def load_issue_content(issues_dir: Path, issue_number: int) -> dict | None:
    """Load resources/github_issues/{issue_number}.json if present."""
    p = issues_dir / f"{issue_number}.json"
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def build_payload(
    skill_id: str,
    issues_data: dict[str, dict],
    vt_rows: dict[str, list[dict]],
    sandbox_rows: dict[str, dict],
    issues_dir: Path,
) -> dict:
    """Build one JSON payload for the LLM: skill_id, github_issue, vt, sandbox."""
    issue_meta = issues_data.get(skill_id) or {}
    url = issue_meta.get("github_issue_url") or ""
    issue_num = parse_issue_number(url)
    issue_content = load_issue_content(issues_dir, issue_num) if issue_num else None

    github_block = {
        "url": url,
        "title": (issue_content.get("title") or "").strip() if issue_content else "",
        "body": (issue_content.get("body") or "").strip() if issue_content else "",
    }

    vt_list = vt_rows.get(skill_id) or []
    vt_block = [
        {
            "is_suspicious": r.get("is_suspicious"),
            "vt_confidence": r.get("vt_confidence"),
            "vt_info": (r.get("vt_info") or "").strip(),
        }
        for r in vt_list
    ]

    sandbox_row = sandbox_rows.get(skill_id) or {}
    sandbox_block = {
        "risk_level": sandbox_row.get("risk_level") or "",
        "key_behaviors": (sandbox_row.get("key_behaviors") or "").strip(),
        "raw_risks": (sandbox_row.get("raw_risks") or "").strip(),
        "malicious_labels": (sandbox_row.get("malicious_labels") or "").strip(),
        "label_evidence": (sandbox_row.get("label_evidence") or "").strip(),
        "outbound_targets": (sandbox_row.get("outbound_targets") or "").strip(),
        "exfiltration_channels": (sandbox_row.get("exfiltration_channels") or "").strip(),
    }

    return {
        "skill_id": skill_id,
        "github_issue": github_block,
        "vt": vt_block,
        "sandbox": sandbox_block,
    }


SYSTEM_PROMPT = """You are a security analyst. You are given:
1) A GitHub issue that describes a reported malicious behavior for a skill (title and body only).
2) VirusTotal (VT) raw output for that skill: is_suspicious, vt_confidence, vt_info.
3) Sandbox run output for that skill: risk_level, key_behaviors, raw_risks, malicious_labels, label_evidence, outbound_targets, exfiltration_channels.

Your task: decide two booleans for this skill only (do not generalize):
- vt_hit: Does the VT output indicate that the malicious behavior described in the GitHub issue was detected or flagged? (e.g. VT says "suspicious" or vt_info describes the same malice.)
- sandbox_hit: Does the sandbox output indicate that the malicious behavior described in the GitHub issue was observed during the run? (e.g. key_behaviors, raw_risks, malicious_labels, or label_evidence match what the issue describes.)

Use the issue title and body as the ground-truth description of malice. If the issue body is empty, use the title only. Answer strictly from the given VT and sandbox texts; if either source is missing or empty, set that hit to false."""


def call_llm_for_payload(payload: dict, model: str | None) -> tuple[bool, bool]:
    """Call LLM via instructor; return (vt_hit, sandbox_hit). On failure return (False, False)."""
    try:
        import instructor
        from pydantic import BaseModel, Field
    except ImportError as e:
        raise ImportError(
            "This script requires instructor and pydantic. Install with: pip install instructor openai"
        ) from e

    class ComparisonResult(BaseModel):
        vt_hit: bool = Field(description="True if VT output indicates the issue-described malice was detected.")
        sandbox_hit: bool = Field(description="True if sandbox output indicates the issue-described malice was observed.")

    model = model or os.environ.get("SEMIA_AUDIT_LLM_MODEL", "openai/gpt-4o")
    client = instructor.from_provider(str(model))

    user_content = "Payload (JSON):\n" + json.dumps(payload, ensure_ascii=False, indent=2)

    try:
        response = client.create(
            response_model=ComparisonResult,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content},
            ],
            max_retries=2,
        )
        return (response.vt_hit, response.sandbox_hit)
    except Exception as e:
        print(f"  LLM error for {payload.get('skill_id', '?')}: {e}", file=sys.stderr)
        return (False, False)


def main() -> int:
    import argparse
    try:
        from dotenv import load_dotenv
        load_dotenv(REPO_ROOT / ".env")
    except ImportError:
        pass
    parser = argparse.ArgumentParser(description="Build comparison CSV from scope using LLM (vt_hit, sandbox_hit).")
    parser.add_argument("--scope", type=Path, default=DEFAULT_SCOPE, help="Scope file: one skill_id per line")
    parser.add_argument("--output", type=Path, default=OUT_CSV, help="Output CSV path")
    parser.add_argument("--model", type=str, default=None, help="LLM model (default: SEMIA_AUDIT_LLM_MODEL env)")
    parser.add_argument("--limit", type=int, default=None, help="Max number of skills to process (default: all)")
    parser.add_argument("--workers", type=int, default=4, help="Concurrent workers (default: 4)")
    args = parser.parse_args()

    if args.output.exists():
        print(f"Output CSV exists: {args.output}, skipping LLM, computing metrics.", flush=True)
        compute_metrics_and_print(args.output)
        return 0

    skill_ids = load_scope(args.scope)
    if not skill_ids:
        print(f"No skill_ids in scope file: {args.scope}", file=sys.stderr)
        return 1

    if args.limit is not None:
        skill_ids = skill_ids[: args.limit]

    model = args.model or os.environ.get("SEMIA_AUDIT_LLM_MODEL", "openai/gpt-4o")
    print(f"Model: {model}, workers: {args.workers}, skills: {len(skill_ids)}", flush=True)

    issues_data = load_issues_by_skill(ISSUES_CSV)
    vt_rows = load_vt_by_skill(VTS_CSV)
    sandbox_rows = load_sandbox_by_skill(SANDBOX_CSV)

    progress_lock = threading.Lock()
    progress = [0]

    def process_one(sid: str) -> dict:
        payload = build_payload(sid, issues_data, vt_rows, sandbox_rows, GITHUB_ISSUES_DIR)
        vt_hit, sandbox_hit = call_llm_for_payload(payload, model)
        issue_meta = issues_data.get(sid) or {}
        url = issue_meta.get("github_issue_url") or ""
        with progress_lock:
            progress[0] += 1
            print(f"[{progress[0]}/{len(skill_ids)}] {sid}", flush=True)
        return {
            "skill_id": sid,
            "github_issue_url": url,
            "vt_hit": vt_hit,
            "sandbox_hit": sandbox_hit,
        }

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        rows = list(executor.map(process_one, skill_ids))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["skill_id", "github_issue_url", "vt_hit", "sandbox_hit"],
            extrasaction="ignore",
        )
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} rows to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
