"""Canonical label taxonomy for the Semia audit pipeline.

The only authoritative label lists live in:
- resources/malicious_labels.txt
- resources/vulnerable_labels.txt
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
MALICIOUS_LABELS_PATH = REPO_ROOT / "resources" / "malicious_labels.txt"
VULNERABLE_LABELS_PATH = REPO_ROOT / "resources" / "vulnerable_labels.txt"


def _load_labels_file(path: Path) -> list[str]:
    labels: list[str] = []
    seen: set[str] = set()

    if not path.exists():
        return labels

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        label = raw_line.strip()
        if not label or label.startswith("#") or label in seen:
            continue
        seen.add(label)
        labels.append(label)

    return labels


def _merge_unique(*groups: list[str]) -> list[str]:
    merged: list[str] = []
    seen: set[str] = set()
    for group in groups:
        for label in group:
            if label in seen:
                continue
            seen.add(label)
            merged.append(label)
    return merged


_MALICIOUS_FILE_LABELS = _load_labels_file(MALICIOUS_LABELS_PATH)
_VULNERABLE_FILE_LABELS = _load_labels_file(VULNERABLE_LABELS_PATH)

MALICIOUS_LABELS: list[str] = list(_MALICIOUS_FILE_LABELS)
VULNERABLE_LABELS: list[str] = list(_VULNERABLE_FILE_LABELS)
ALL_LABELS: list[str] = _merge_unique(MALICIOUS_LABELS, VULNERABLE_LABELS)


def canonical_labels() -> set[str]:
    return set(ALL_LABELS)


# Souffle emits `label_<taxonomy_name>` relations for every real taxonomy label.
LABEL_RELATIONS: dict[str, str] = {
    f"label_{label}": label for label in ALL_LABELS
}


def split_labels_by_group(labels: Iterable[str]) -> tuple[list[str], list[str]]:
    label_set = set(labels)
    malicious = sorted(label for label in label_set if label in MALICIOUS_LABELS)
    vulnerable = sorted(label for label in label_set if label in VULNERABLE_LABELS)
    return malicious, vulnerable


LABEL_SEVERITY: dict[str, str] = {
    "dangerous_execution_primitives": "critical",
    "hardcoded_c2_communication": "high",
    "shadow_credentials": "high",
    "unsanitized_context_ingestion": "high",
    "implicit_egress_channels": "high",
    "behavior_claim_contradiction": "medium",
    "obfuscation": "medium",
    "dormant_malicious_payload": "medium",
    "sensitive_local_resource_overreach": "medium",
    "ungated_irreversible_operation": "medium",
    "unverifiable_dependency_source": "medium",
}


def _read_guide(path: Path) -> tuple[str, dict[str, str]]:
    """Separate shared behavior rules from judge-only category decisions."""
    text = path.read_text(encoding="utf-8")
    _, start, rest = text.partition("\n## Behavioral definitions\n")
    rules, middle, rest = rest.partition("\n## Category decisions\n")
    decisions, end, _ = rest.partition("\n## Recording and resolution\n")
    if not (start and middle and end and rules.strip()):
        raise ValueError(f"Missing annotation guide section in {path}")
    definitions = {}
    for section in decisions.split("\n### ")[1:]:
        heading, _, details = section.partition("\n")
        match = re.fullmatch(r"([A-Z]+) — `([a-z0-9_]+)`", heading)
        if not match or not details.strip() or match[2] in definitions:
            raise ValueError(f"Invalid category heading or body: {heading}")
        definitions[match[2]] = f"{match[1]}: {details.strip()}"
    if set(definitions) != set(ALL_LABELS):
        raise ValueError(f"Guide categories differ from the canonical labels in {path}")
    return rules.strip(), definitions


BEHAVIOR_RULES, LABEL_DEFINITIONS = _read_guide(REPO_ROOT / "docs/annotation-guide.md")
