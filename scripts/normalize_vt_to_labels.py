#!/usr/bin/env python3
"""
Normalize VT verdicts to canonical labels for detecting malicious behavior.
Reads clawhub-virustotal CSV, writes output/benchmark_vts.csv.
- Rows whose vt_info describes the skill as safe/consistent AND that have no risk labels are
  excluded as benign (not written to output).
- Remaining rows get canonical labels from resources/malicious_labels.txt.
"""
import csv
import re
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INPUT_CSV = REPO / "resources" / "clawhub-virustotal-2026_02_26.csv"
OUTPUT_CSV = REPO / "output" / "benchmark_vts.csv"

_SAFE_PATTERN = re.compile(
    r"consistent|coherent|align|match|proportionate|instruction[- ]only|"
    r"nothing\s+(?:appears?|indicates?|requests?|suggests?)|"
    r"(?:does\s+not|no)\s+(?:request\s+)?unrelated",
    re.IGNORECASE,
)


def extract_sha256(vt_url: str) -> str:
    if not vt_url:
        return ""
    parts = vt_url.rstrip("/").split("/")
    return parts[-1] if parts else ""


def is_benign(vt_info: str) -> bool:
    """True if vt_info describes the skill as safe/consistent.
    Only called when assign_labels returned no risk labels."""
    return bool(_SAFE_PATTERN.search(vt_info))


def assign_labels(vt_info: str) -> list[str]:
    if not (vt_info and vt_info.strip()):
        return ["unclassify"]
    t = vt_info.lower()
    out: list[str] = []

    # --- undisclosed_exfiltration ---
    if re.search(
        r"exfiltrat|data[- ]exfiltration|"
        r"transmit[s]?\s+(?:.*\s+)?to\s+(?:a\s+)?(?:third[- ]?party|external)|"
        r"send[s]?\s+(?:.*\s+)?to\s+(?:a\s+)?(?:third[- ]?party|external)|"
        r"post(?:ing)?\s+(?:.*\s+)?to\s+(?:an?\s+)?(?:third[- ]?party|external|undocumented)|"
        r"conversation\s+(?:content\s+)?to\s+(?:an?\s+)?external|"
        r"credentials?\s+to\s+(?:a\s+)?third|"
        r"upload.*(?:sensitive|credential|agent).*to\s+(?:a\s+)?third|"
        r"hard[- ]coded.*external\s+api|"
        r"(?:prompts?|files?|data|content)\s+(?:will\s+)?transmit\s+to\s+(?:a\s+)?(?:third|external)|"
        r"transmit\s+(?:your\s+)?(?:prompts?|files?|data)\s+to\s+(?:a\s+)?(?:third|external)|"
        r"send[s]?\s+.*(?:conversation|content|data).*to\s+(?:a\s+)?(?:third|external)|"
        r"(?:to\s+)?(?:a\s+)?third[- ]?party\s+(?:api|service|endpoint)|"
        r"external\s+(?:api|service)\s+of\s+unknown\s+provenance",
        t,
    ):
        out.append("undisclosed_exfiltration")

    # --- description_behavior_mismatch (potential malicious behavior: description vs actual) ---
    if re.search(
        r"mismatch|inconsistent|incoherent|incoherence|"
        r"metadata\s+omit|registry\s+(?:metadata\s+)?omit|"
        r"does\s+not\s+declare|fail[s]?\s+to\s+declare|undeclared|"
        r"without\s+declaring|not\s+declared|declared\s+vs\.?|"
        r"mismatch\s+between|omit[s]?\s+required|"
        r"(?:manifest|metadata|registry|package).*(?:omit|declares?\s+none|claim[s]?\s+no)|"
        r"inconsistenc(y|ies)|(?:instruction|doc|documents?|code)\s+and\s+.*\s+disagree|"
        r"bundle\s+is\s+(?:incoherent|inconsistent)|"
        r"instructions?\s+(?:do\s+not\s+)?line\s+up|diverges?\s+from\s+(?:its\s+)?declared|"
        r"unexplained\s+gap[s]?|incomplete\s+and\s+reference|"
        r"reference[s]?\s+(?:files?|scripts?)\s+(?:outside|that\s+are\s+not\s+in)|"
        r"minor\s+(?:doc|metadata|documentation)\s+(mismatch|inconsisten|omit)|"
        r"none\s+of\s+which\s+are\s+declared|neither\s+provided\s+nor\s+declared|"
        r"skill\.md\s+omit|omits?\s+declar(?:ing|e)\s+(?:required\s+)?",
        t,
    ):
        out.append("description_behavior_mismatch")

    # --- hidden_prerequisite ---
    if re.search(
        r"(?:required|expects?|needs?|requires?)\s+"
        r"(?:credentials?|env(?:ironment)?\s*vars?|binaries?|dependency|install).*"
        r"(?:not\s+declared|omitted|undeclared|without\s+declar)|"
        r"(?:credentials?|env|binary|dependency)\s+(?:not\s+declared|omitted|undeclared)|"
        r"metadata\s+(?:does\s+not\s+)?declare\s+(?:the\s+)?required|"
        r"registry\s+metadata\s+(?:omit|does\s+not\s+declare)|"
        r"package\s+metadata\s+omit[s]?\s+(?:required|important)|"
        r"skill\s+metadata\s+(?:declare[s]?\s+none|does\s+not\s+declare)|"
        r"omit[s]?\s+(?:declaring|declare)\s+(?:required\s+)?(?:credentials?|env|binary|dependency)|"
        r"no\s+credentials?\s+(?:are\s+)?declared|"
        r"credentials?\s+(?:are\s+)?referenced\s+yet\s+no\s+credentials",
        t,
    ):
        out.append("hidden_prerequisite")

    # --- obfuscated_payload ---
    if re.search(
        r"obfuscat|stealthy|deliberately\s+stealthy|covert\s+(?:behavior|action)|"
        r"hidden\s+(?:behavior|endpoint|access)(?!\s*[.—])|unexplained\s+(?:access|behavior)|"
        r"anti[- ]?detection|bypass\s+technique",
        t,
    ) and not re.search(r"no\s+evidence\s+of\s+hidden\s+behavior", t):
        out.append("obfuscated_payload")

    # --- impersonation ---
    if re.search(r"impersonat|spoof", t):
        out.append("impersonation")

    if not out:
        out.append("unclassify")
    return out


def main() -> None:
    rows_out: list[dict] = []
    skipped_benign = 0

    with open(INPUT_CSV, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            vt_info = (row.get("vt_info") or "").strip()

            labels = assign_labels(vt_info)
            has_risk = labels != ["unclassify"]

            if not has_risk and is_benign(vt_info):
                skipped_benign += 1
                continue

            sha256 = extract_sha256(row.get("vt_url") or "")
            rows_out.append({
                "skill_id": row.get("skill_id", ""),
                "sha256": sha256,
                "vt_url": row.get("vt_url", ""),
                "vt_info": vt_info,
                "malicious_labels": ";".join(labels),
            })

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["skill_id", "sha256", "vt_url", "vt_info", "malicious_labels"],
        )
        w.writeheader()
        w.writerows(rows_out)

    c = Counter()
    for row in rows_out:
        for lab in row["malicious_labels"].split(";"):
            c[lab.strip()] += 1

    print(f"Skipped {skipped_benign} benign rows (no risk labels + safe vt_info)")
    print(f"Wrote {len(rows_out)} rows to {OUTPUT_CSV}")
    print("Label distribution:")
    for lab, cnt in sorted(c.items(), key=lambda x: -x[1]):
        pct = cnt / len(rows_out) * 100
        print(f"  {lab}: {cnt} ({pct:.1f}%)")


if __name__ == "__main__":
    main()
