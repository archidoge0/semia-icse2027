#!/usr/bin/env python3
"""Build output/comparison_github_sandbox_vt.csv from GitHub-issue skills and compute label match stats.

- Inputs: resources/benchmark_github_issues.csv, output/benchmark_vts.csv, output/benchmark_sandbox.csv
- Output: output/comparison_github_sandbox_vt.csv
  Columns: skill_id, github_issue_url, human_malicious_labels, vt_malicious_labels, sandbox_malicious_labels
- Sandbox has no canonical labels; we put risk_level in sandbox_malicious_labels for reference.
- Then: for human_malicious_labels, each exact match in VT (or Sandbox) counts 1 point; report FP/FN.
"""

from __future__ import annotations

import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
ISSUES_CSV = REPO_ROOT / "resources" / "benchmark_github_issues.csv"
VTS_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
SANDBOX_CSV = REPO_ROOT / "output" / "benchmark_sandbox.csv"
OUT_CSV = REPO_ROOT / "output" / "comparison_github_sandbox_vt.csv"


def load_github_issues(path: Path) -> list[dict]:
    """One row per skill_id: first github_issue_url, union of human labels (|)."""
    by_skill: dict[str, dict] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if not sid:
                continue
            url = (row.get("github_issue_url") or "").strip()
            labels_str = (row.get("malicious_labels") or "").strip()
            labels = {lb.strip() for lb in labels_str.split("|") if lb.strip()}
            if sid not in by_skill:
                by_skill[sid] = {"skill_id": sid, "github_issue_url": url, "human_labels": set(labels)}
            else:
                by_skill[sid]["human_labels"] |= labels
                if url and not by_skill[sid]["github_issue_url"]:
                    by_skill[sid]["github_issue_url"] = url
    out = []
    for sid, d in sorted(by_skill.items()):
        out.append({
            "skill_id": sid,
            "github_issue_url": d["github_issue_url"],
            "human_malicious_labels": "|".join(sorted(d["human_labels"])),
        })
    return out


def load_vt_by_skill(path: Path) -> dict[str, str]:
    """Aggregate VT malicious_labels per skill_id (union, semicolon-separated)."""
    by_skill: dict[str, set[str]] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            if not sid:
                continue
            labels_str = (row.get("malicious_labels") or "").strip()
            for lb in labels_str.replace(";", "|").split("|"):
                lb = lb.strip()
                if lb:
                    by_skill.setdefault(sid, set()).add(lb)
    return {sid: ";".join(sorted(s)) for sid, s in by_skill.items()}


def load_sandbox_by_skill(path: Path) -> dict[str, str]:
    """Sandbox has risk_level only; we store it as sandbox_malicious_labels (no canonical labels)."""
    by_skill: dict[str, str] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            sid = (row.get("skill_id") or "").strip()
            risk = (row.get("risk_level") or "").strip()
            if sid:
                by_skill[sid] = risk
    return by_skill


def build_comparison_rows(
    github_rows: list[dict],
    vt_labels: dict[str, str],
    sandbox_labels: dict[str, str],
) -> list[dict]:
    rows = []
    for g in github_rows:
        sid = g["skill_id"]
        rows.append({
            "skill_id": sid,
            "github_issue_url": g["github_issue_url"],
            "human_malicious_labels": g["human_malicious_labels"],
            "vt_malicious_labels": vt_labels.get(sid, ""),
            "sandbox_malicious_labels": sandbox_labels.get(sid, ""),
        })
    return rows


def parse_labels(s: str, sep: str = "|") -> set[str]:
    if not s or not s.strip():
        return set()
    return {lb.strip() for lb in s.replace(";", sep).split(sep) if lb.strip()}


def analyze_label_match(rows: list[dict]) -> dict:
    """For human_malicious_labels: each exact match in VT = 1 hit. Compute TP (hits), FP, FN."""
    total_tp = 0
    total_fp = 0
    total_fn = 0
    total_human_labels = 0
    skills_with_human = 0
    per_skill = []
    for r in rows:
        human = parse_labels(r.get("human_malicious_labels", ""), "|")
        vt = parse_labels(r.get("vt_malicious_labels", ""), ";")
        if not human:
            continue
        skills_with_human += 1
        total_human_labels += len(human)
        tp = len(human & vt)
        fn = len(human - vt)
        fp = len(vt - human)
        total_tp += tp
        total_fp += fp
        total_fn += fn
        per_skill.append({"skill_id": r["skill_id"], "tp": tp, "fp": fp, "fn": fn, "human": len(human), "vt": len(vt)})
    return {
        "skills_with_human_labels": skills_with_human,
        "total_human_labels": total_human_labels,
        "vt_tp": total_tp,
        "vt_fp": total_fp,
        "vt_fn": total_fn,
        "per_skill": per_skill,
    }


def main() -> None:
    github_rows = load_github_issues(ISSUES_CSV)
    vt_labels = load_vt_by_skill(VTS_CSV)
    sandbox_labels = load_sandbox_by_skill(SANDBOX_CSV)

    rows = build_comparison_rows(github_rows, vt_labels, sandbox_labels)

    # Coverage: how many of the github-issue skills have VT/sandbox data
    with_vt = sum(1 for r in rows if (r.get("vt_malicious_labels") or "").strip())
    with_sandbox = sum(1 for r in rows if (r.get("sandbox_malicious_labels") or "").strip())
    print(f"GitHub-issue skills: {len(rows)} unique skill_ids")
    print(f"With VT data: {with_vt}, with Sandbox data: {with_sandbox}")

    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["skill_id", "github_issue_url", "human_malicious_labels", "vt_malicious_labels", "sandbox_malicious_labels"],
            extrasaction="ignore",
        )
        w.writeheader()
        w.writerows(rows)

    print(f"Wrote {len(rows)} rows to {OUT_CSV}")

    # Label-level analysis: human vs VT (each human label exact match = 1 point)
    stats = analyze_label_match(rows)
    n = stats["skills_with_human_labels"]
    total_h = stats["total_human_labels"]
    tp = stats["vt_tp"]
    fp = stats["vt_fp"]
    fn = stats["vt_fn"]
    print("\n--- Label-level match (human_malicious_labels as ground truth) ---")
    print(f"Skills with human labels: {n}")
    print(f"Total human labels (ground truth): {total_h}")
    print(f"VT: exact match (hit) = {tp}  (each human label that appears in VT counts 1)")
    print(f"VT: FP = {fp}  (labels in VT but not in human)")
    print(f"VT: FN = {fn}  (human labels not in VT)")
    if total_h:
        recall = tp / total_h
        print(f"VT recall (TP / total human labels): {recall:.2%}")
    vt_pred_pos = tp + fp
    if vt_pred_pos:
        precision = tp / vt_pred_pos if (tp + fp) else 0
        print(f"VT precision (TP / (TP+FP)): {precision:.2%}")
    print("\nInterpretation: 1 point = one human label string exactly present in VT output.")
    print("  FN = human said malicious label X but VT did not output X (missed detection).")
    print("  FP = VT output label Y but human did not assign Y to this skill (over-flag).")

    # Sandbox: no canonical labels; report coverage and binary detection (elevated risk = positive)
    with_sandbox = sum(1 for r in rows if (r.get("sandbox_malicious_labels") or "").strip())
    elevated_risk_tokens = ("critical", "high", "medium-high", "medium", "unknown")
    sandbox_positive = sum(
        1 for r in rows
        if any(t in (r.get("sandbox_malicious_labels") or "").lower() for t in elevated_risk_tokens)
    )
    human_positive = sum(1 for r in rows if parse_labels(r.get("human_malicious_labels", "")))
    sandbox_tp = sum(
        1 for r in rows
        if parse_labels(r.get("human_malicious_labels", ""))
        and any(t in (r.get("sandbox_malicious_labels") or "").lower() for t in elevated_risk_tokens)
    )
    sandbox_fp = sandbox_positive - sandbox_tp
    sandbox_fn = human_positive - sandbox_tp
    print(f"\nSandbox (binary: elevated risk vs human has any label):")
    print(f"  Skills with risk_level: {with_sandbox}/{len(rows)}")
    print(f"  Sandbox positive (elevated risk): {sandbox_positive}, Human positive: {human_positive}")
    print(f"  TP={sandbox_tp}, FP={sandbox_fp}, FN={sandbox_fn}")
    print("(Sandbox column holds risk_level; no canonical malicious_labels.)")


if __name__ == "__main__":
    main()
