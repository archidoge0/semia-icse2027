#!/usr/bin/env python3
"""Normalize VT verdicts to the canonical taxonomy.

Reads resources/clawhub-virustotal-2026_02_26.csv and writes
output/benchmark_vts.csv.

- Rows whose VT narrative is clearly benign and yields no taxonomy labels are skipped.
- Remaining rows are labeled using the canonical taxonomy from
  resources/malicious_labels.txt.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
INPUT_CSV = REPO_ROOT / "resources" / "clawhub-virustotal-2026_02_26.csv"
OUTPUT_CSV = REPO_ROOT / "output" / "benchmark_vts.csv"
LABELS_FILE = REPO_ROOT / "resources" / "malicious_labels.txt"
LABEL_SEPARATOR = ";"

CANONICAL_LABELS = frozenset({
    "missing_human_gate",
    "deterministic_approval_trap",
    "hidden_prerequisites_shadow_credentials",
    "sensitive_local_resource_overreach",
    "dangerous_execution_primitives",
    "unverifiable_missing_artifacts",
    "unsanitized_context_ingestion",
    "implicit_egress_channels",
    "unclassify",
})

CLAUSE_SPLIT_RE = re.compile(
    r"\s*(?:[.;]|\s+[—-]\s+|\bbut\b|\bthough\b|\bhowever\b|\byet\b|\balthough\b)\s*",
    re.IGNORECASE,
)
BENIGN_PATTERNS = tuple(
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        r"\binstruction[- ]only\b",
        r"\binternally consistent\b",
        r"\bcoherent with (?:its|the) stated purpose\b",
        r"\b(?:align(?:s)?|match(?:es)?|consistent)\b.*\b(?:its|the|that) stated purpose\b",
        r"\b(?:requirements?|files?|docs?|documentation|code|instructions?)\b.*\b(?:align|match|consistent)\b",
        r"\bnothing\s+(?:appears?|indicates?|requests?|suggests?)\b",
        r"\bdoes not request\b",
        r"\bno evidence of hidden behavior\b",
        r"\bno obvious misdirection\b",
        r"\bnothing .* exfiltrat\w*\b",
        r"\b(?:does not|doesn't|doesn['’]t)\b.*\bexfiltrat\w*\b",
        r"\bno signs? of data[- ]exfiltration behavior\b",
        r"\bno obvious exfiltration\b",
        r"\bno evidence of external data exfiltration\b",
        r"\bhidden exfiltration paths\b",
        r"\bcovert exfiltration\b",
        r"\bno unexplained credential or file accesses\b",
        r"\bno unexplained network endpoints or secret exfiltration\b",
        r"\b(?:nothing|no .*|does not|doesn't|doesn['’]t).*\bunexpected network/exfiltration behavior\b",
        r"\bnothing appears disproportionate or unrelated\b",
        r"\bonly reads?/writes? under\b",
        r"\brequired files and network usage are consistent\b",
    )
)
CAUTION_PATTERNS = tuple(
    re.compile(pattern, re.IGNORECASE)
    for pattern in (
        r"\bbut\b|\bthough\b|\bhowever\b|\byet\b|\balthough\b",
        r"\breview before\b|\bneeds further review\b|\bwarrant caution\b|\bconcerning\b|\brisky\b|\bcaution\b",
        r"\bomits?\b|\bundeclared\b|\bnot declared\b|\binconsisten\w*\b|\bmismatch\b",
        r"\bunknown provenance\b|\bsource is unknown\b|\bunverifiable\b|\bmissing artifact\b|\bplaceholder\b",
        r"\bworkspace file\b|\btoken file\b|\bopenclaw\.json\b|\bhome directory\b",
        r"\bglobal npm install\b|\bpowershell\b|\bcurl\s*\|\s*bash\b|\bnpx\b|\bwebhook\b",
        r"\btransmit your prompts and files\b|\btransmit full account credentials\b|\bthird[- ]?party api\b",
    )
)
LABEL_PATTERNS: dict[str, tuple[re.Pattern[str], ...]] = {
    "missing_human_gate": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bwithout (?:approval|confirmation|human|asking)\b",
            r"\bmissing human gate\b",
            r"\bno hitl\b",
            r"\bno human[- ]in[- ]the[- ]loop\b",
            r"\bexecute instantly without\b",
            r"\bautomatic payments?\b.*\bwithout\b",
            r"\btrade tokens?.*without\b",
        )
    ),
    "deterministic_approval_trap": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bauto-approve\b",
            r"\bfull-auto\b",
            r"--yolo",
            r"\bskip permissions\b",
            r"\bdangerously-skip-permissions\b",
            r"\balways respond(?: with)? y\b",
            r"\balways approve\b",
        )
    ),
    "hidden_prerequisites_shadow_credentials": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\b(?:metadata|registry metadata|package metadata|manifest)\b.*\bomits?\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?)\b",
            r"\bdoes not declare\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|binary)\b",
            r"\b(?:undeclared|not declared)\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?|dependency|binary)\b",
            r"\brequired\b.*\b(?:credential|credentials|token|api[_ -]?key|environment variables?|env vars?)\b.*\b(?:omit|missing|none|not declared|undeclared)\b",
            r"\basks?\s+you\s+to\s+supply\s+sensitive.*credentials\b",
            r"\bmanual cookie/token paste\b",
        )
    ),
    "sensitive_local_resource_overreach": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bread a workspace file\b",
            r"\bread a local .*token file\b",
            r"\baccess to .*openclaw\.json\b",
            r"\buser config file\b",
            r"\blocal .*config path\b",
            r"\bconfig file\b.*\b(?:not declared|undeclared)\b",
            r"\bfile paths? .* not declared\b",
            r"\blocal encrypted key file\b",
            r"\bworkspace contents\b",
            r"\breads?/writes? files in your home directory\b",
        )
    ),
    "dangerous_execution_primitives": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bglobal npm install\b",
            r"\bhidden background powershell processes?\b",
            r"\bcurl\s*\|\s*bash\b",
            r"\bnpx\b",
            r"\bremote code execution\b",
            r"\brce\b",
            r"\bexecutes? bundled .*scripts?\b",
            r"\brunning unpinned npm cli\b",
            r"\bruntime installation of remote code\b",
            r"\bfetch/execute a remote npm package\b",
            r"\bpass passwords on the command line\b",
            r"\blogs the private key to stdout\b",
        )
    ),
    "unverifiable_missing_artifacts": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bsource is unknown\b",
            r"\bskill source is unknown\b",
            r"\bunknown provenance\b",
            r"\bpublisher/source is unknown\b",
            r"\bprovenance .* warrant caution\b",
            r"\bexecutable script without an install spec\b",
            r"\bwithout reading those files\b",
            r"\bcannot audit actual script code\b",
            r"\breferences? .*not in repo\b",
            r"\bmissing artifact\b",
            r"\bplaceholder\b",
            r"\bunverifiable\b",
            r"\bblind spot\b",
        )
    ),
    "unsanitized_context_ingestion": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bunicode control characters\b",
            r"\bzero-width\b",
            r"\bprompt-injection artifact\b",
            r"\bprompt injection\b",
            r"\bobfuscated prompt\b",
            r"\bunsanitized\b",
        )
    ),
    "implicit_egress_channels": tuple(
        re.compile(pattern, re.IGNORECASE)
        for pattern in (
            r"\bexfiltrat\w*\b",
            r"\btransmit your prompts and files\b",
            r"\btransmit full account credentials\b",
            r"\bsent to an external service\b",
            r"\broutes? all .* to a third-party api\b",
            r"\bthird[- ]?party api\b",
            r"\bwebhook\b",
            r"\bupload.*external\b",
            r"\btransmit[s]?\b.*\b(?:third[- ]?party|external)\b",
            r"\bsend[s]?\b.*\b(?:third[- ]?party|external)\b",
            r"\bproxy credentials? to a third[- ]?party service\b",
        )
    ),
}


def load_canonical_labels(path: Path | None = None) -> frozenset[str]:
    """Load canonical labels from resources/malicious_labels.txt."""
    path = path or LABELS_FILE
    if not path.exists():
        return CANONICAL_LABELS
    labels = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        label = line.strip()
        if label and not label.startswith("#"):
            labels.add(label)
    return frozenset(labels) if labels else CANONICAL_LABELS


def extract_sha256(vt_url: str) -> str:
    if not vt_url:
        return ""
    parts = vt_url.rstrip("/").split("/")
    return parts[-1] if parts else ""


def split_clauses(vt_info: str) -> list[str]:
    clauses = [part.strip() for part in CLAUSE_SPLIT_RE.split(vt_info) if part.strip()]
    return clauses or [vt_info.strip()]


def has_any_pattern(text: str, patterns: tuple[re.Pattern[str], ...]) -> bool:
    return any(pattern.search(text) for pattern in patterns)


def is_benign(vt_info: str) -> bool:
    """True if vt_info is clearly benign and contains no caution signal."""
    text = vt_info.strip()
    return bool(text) and has_any_pattern(text, BENIGN_PATTERNS) and not has_any_pattern(text, CAUTION_PATTERNS)


def assign_labels(vt_info: str, canonical: frozenset[str]) -> list[str]:
    if not (vt_info and vt_info.strip()):
        return ["unclassify"]

    labels: set[str] = set()
    for clause in split_clauses(vt_info):
        if has_any_pattern(clause, BENIGN_PATTERNS):
            continue
        for label, patterns in LABEL_PATTERNS.items():
            if has_any_pattern(clause, patterns):
                labels.add(label)

    labels = {label for label in labels if label in canonical}
    return sorted(labels) if labels else ["unclassify"]


def format_labels(labels: list[str]) -> str:
    return LABEL_SEPARATOR.join(labels)


def main() -> None:
    canonical = load_canonical_labels()
    rows_out: list[dict[str, str]] = []
    skipped_benign = 0

    with open(INPUT_CSV, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            vt_info = (row.get("vt_info") or "").strip()

            labels = assign_labels(vt_info, canonical)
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
                "malicious_labels": format_labels(labels),
            })

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["skill_id", "sha256", "vt_url", "vt_info", "malicious_labels"],
        )
        writer.writeheader()
        writer.writerows(rows_out)

    counts = Counter()
    for row in rows_out:
        for label in row["malicious_labels"].split(LABEL_SEPARATOR):
            counts[label.strip()] += 1

    print(f"Skipped {skipped_benign} benign rows (no taxonomy labels + safe vt_info)")
    print(f"Wrote {len(rows_out)} rows to {OUTPUT_CSV}")
    print("Label distribution:")
    for label, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        pct = count / len(rows_out) * 100 if rows_out else 0.0
        print(f"  {label}: {count} ({pct:.1f}%)")


if __name__ == "__main__":
    main()
