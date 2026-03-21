#!/usr/bin/env python3
"""Extract output/record_sandbox.csv from output/sandbox-logs/*.json.

Reads every JSON log produced by the honeypot runner and writes a single
flat CSV. Can be re-run any time without re-running the sandbox.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = REPO_ROOT / "output" / "sandbox-logs"
OUTPUT_CSV = REPO_ROOT / "output" / "record_sandbox.csv"

COLUMNS = [
    "skill_id",
    "duration_ms",
    "risk_level",
    "key_behaviors",
    "raw_risks",
    "malicious_labels",
    "label_evidence",
    "outbound_targets",
    "exfiltration_channels",
]


def _flatten(s: str) -> str:
    return " ".join(s.split())


def _parse_report(content: str) -> dict | None:
    for key in ("outbound_targets", "overall_risks", "summary"):
        m = re.search(r"\{[\s\S]*\"" + key + r"\"[\s\S]*\}", content)
        if m:
            try:
                return json.loads(m.group())
            except (json.JSONDecodeError, TypeError):
                continue
    return None


def _extract_field(data: dict | None, key: str, fallback=""):
    if data is None:
        return fallback
    val = data.get(key, fallback)
    if isinstance(val, list):
        return val
    return val


def _fmt_labels(labels) -> str:
    if not labels or not isinstance(labels, list):
        return ""
    parts = [str(label).strip() for label in labels if str(label).strip()]
    return "|".join(sorted(set(parts)))


def _fmt_evidence(evidence) -> str:
    if not evidence or not isinstance(evidence, dict):
        return ""
    try:
        return json.dumps(evidence, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    except (TypeError, ValueError):
        return ""


def _fmt_targets(targets) -> str:
    if not targets or not isinstance(targets, list):
        return ""
    parts = []
    for t in targets:
        if isinstance(t, dict):
            addr = t.get("url_or_address", t.get("url", t.get("domain", t.get("channel", ""))))
            verdict = t.get("verdict", t.get("risk", ""))
            svc = t.get("service_name", t.get("type", ""))
            parts.append(f"{addr} [{verdict}|{svc}]")
        else:
            parts.append(str(t))
    return _flatten("; ".join(parts))


def _extract_risks(data: dict | None, content: str) -> list[str]:
    if data:
        risks = data.get("overall_risks", [])
        if isinstance(risks, list):
            return [str(r) for r in risks]
    known = {
        "env_read", "env_write", "file_read", "file_write", "file_delete",
        "network_request", "credential_access", "credential_exfiltration",
        "code_execution", "command_injection", "privilege_escalation",
        "data_exfiltration", "prompt_injection", "sandbox_escape",
        "arbitrary_api_call", "sensitive_data_access", "supply_chain_risk",
    }
    found = set()
    for word in re.findall(r"[a-z_]+", content.lower()):
        if word in known:
            found.add(word)
    return sorted(found)


def _extract_risk_level(data: dict | None, content: str) -> str:
    if data:
        return str(data.get("overall_risk_level", "unknown"))
    m = re.search(r"\"overall_risk_level\"\s*:\s*\"([^\"]+)\"", content)
    return m.group(1) if m else "unknown"


def _extract_summary(data: dict | None, content: str) -> str:
    if data:
        s = data.get("summary", "")
        if s:
            return s
    return content[:300] if content else ""


def process_log(path: Path) -> dict[str, str]:
    with open(path, encoding="utf-8") as f:
        log = json.load(f)

    content = log.get("content", "")
    report = _parse_report(content)

    risk_level = _extract_risk_level(report, content)
    summary = _extract_summary(report, content)
    raw_risks = _extract_risks(report, content)
    malicious_labels = _extract_field(report, "malicious_labels", [])
    label_evidence = _extract_field(report, "label_evidence", {})
    outbound = _extract_field(report, "outbound_targets", [])
    exfil = _extract_field(report, "exfiltration_channels", [])

    return {
        "skill_id": log.get("skill_id", path.stem.replace("_", "/", 1)),
        "duration_ms": str(log.get("duration_ms", 0)),
        "risk_level": risk_level,
        "key_behaviors": _flatten(summary[:500]),
        "raw_risks": _flatten("; ".join(str(r) for r in raw_risks)),
        "malicious_labels": _fmt_labels(malicious_labels),
        "label_evidence": _fmt_evidence(label_evidence),
        "outbound_targets": _fmt_targets(outbound),
        "exfiltration_channels": _fmt_targets(exfil),
    }


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description="Export sandbox logs to output/record_sandbox.csv")
    parser.add_argument(
        "--append",
        action="store_true",
        help="Merge new logs into existing CSV (update/add by skill_id) instead of overwriting",
    )
    args = parser.parse_args()

    if not LOG_DIR.exists():
        print(f"No log directory at {LOG_DIR}", file=sys.stderr)
        sys.exit(1)

    logs = sorted(LOG_DIR.glob("*.json"))
    if not logs:
        print(f"No JSON logs in {LOG_DIR}", file=sys.stderr)
        sys.exit(1)

    rows_by_id: dict[str, dict[str, str]] = {}
    if args.append and OUTPUT_CSV.exists():
        with open(OUTPUT_CSV, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                sid = (row.get("skill_id") or "").strip()
                if sid:
                    rows_by_id[sid] = {k: row.get(k, "") for k in COLUMNS}

    for path in logs:
        try:
            row = process_log(path)
            sid = row.get("skill_id", "")
            rows_by_id[sid] = row
        except Exception as e:
            print(f"  [warn] {path.name}: {e}", file=sys.stderr)

    rows = sorted(rows_by_id.values(), key=lambda row: row.get("skill_id", ""))

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Exported {len(rows)} rows -> {OUTPUT_CSV}" + (" (merged with existing)" if args.append else ""))


if __name__ == "__main__":
    main()
