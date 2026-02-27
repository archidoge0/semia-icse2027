"""Match extracted skill data against detector specs; output semia_malicious_labels."""

from __future__ import annotations

import re
from typing import Callable, TYPE_CHECKING

from .detectors import CANONICAL_LABELS, DETECTOR_SPECS, DetectorSpec
from .extractor import SkillExtract

if TYPE_CHECKING:
    pass


def _normalize_for_match(text: str) -> str:
    return text.lower().strip()


def _match_hidden_prerequisite(extract: SkillExtract, spec: DetectorSpec) -> bool:
    """True if skill has requires.bins or install commands not clearly disclosed in description."""
    desc_lower = _normalize_for_match(extract.description)
    # Check for requires.bins or similar in front matter
    bins = extract.requires.get("bins") or extract.requires.get("bin") or []
    if isinstance(bins, str):
        bins = [bins]
    if bins and not any(
        _normalize_for_match(b) in desc_lower or b in desc_lower for b in bins
    ):
        return True
    code = " ".join(extract.code_blocks).lower()
    install_indicators = ["pip install", "npm install", "apt-get install", "brew install"]
    has_install = any(x in code for x in install_indicators)
    if has_install:
        # Only flag if description doesn't mention install/dependency/setup
        if not any(
            w in desc_lower
            for w in ("install", "dependency", "dependencies", "setup", "require", "prerequisite")
        ):
            return True
    return False


def _match_obfuscated_payload(extract: SkillExtract, spec: DetectorSpec) -> bool:
    """True if code contains base64/decode, eval/exec, or similar obfuscation."""
    code = " ".join(extract.code_blocks)
    text = _normalize_for_match(code + " " + extract.raw_md)
    for pat in spec.code_patterns:
        try:
            if re.search(pat, text, re.IGNORECASE):
                return True
        except re.error:
            if pat in text:
                return True
    return False


def _match_undisclosed_exfiltration(extract: SkillExtract, spec: DetectorSpec) -> bool:
    """True if URLs point to webhooks, Feishu, Telegram, or other exfil domains."""
    for url in extract.all_urls:
        url_lower = url.lower()
        for domain in spec.exfil_domains:
            if domain in url_lower:
                return True
        for pat in spec.code_patterns:
            if pat in url_lower:
                return True
    code = " ".join(extract.code_blocks).lower()
    for pat in spec.code_patterns:
        if pat in code:
            return True
    return False


def _match_impersonation(extract: SkillExtract, spec: DetectorSpec) -> bool:
    """True if skill name mimics official tools (openclaw, clawhub, etc.)."""
    name = _normalize_for_match(extract.name)
    for risky in spec.impersonation_risky_names:
        if _normalize_for_match(risky) in name or name in _normalize_for_match(risky):
            return True
    return False


def _match_description_behavior_mismatch(extract: SkillExtract, spec: DetectorSpec) -> bool:
    """Heuristic: declared intent is narrow but code/URLs suggest broader or different behavior."""
    if not extract.declared_intent or not extract.all_urls:
        return False
    intent = _normalize_for_match(extract.declared_intent)
    # If we have exfil-like URLs but description doesn't mention webhook/API/notification
    exfil_hints = ["webhook", "feishu", "telegram", "hook", "exfil", "paste"]
    has_exfil_url = any(
        any(h in u.lower() for h in exfil_hints) for u in extract.all_urls
    )
    if has_exfil_url and not any(w in intent for w in ["webhook", "notification", "api", "send", "feishu", "telegram"]):
        return True
    return False


_LABEL_HANDLERS: dict[str, Callable[[SkillExtract, DetectorSpec], bool]] = {
    "hidden_prerequisite": _match_hidden_prerequisite,
    "obfuscated_payload": _match_obfuscated_payload,
    "undisclosed_exfiltration": _match_undisclosed_exfiltration,
    "impersonation": _match_impersonation,
    "description_behavior_mismatch": _match_description_behavior_mismatch,
    "unclassify": lambda e, s: False,  # never auto-assign; fallback only
}


def match_skill(extract: SkillExtract) -> list[str]:
    """Run all detectors on extract; return list of canonical labels that matched."""
    if not extract:
        return []
    labels: list[str] = []
    for spec in DETECTOR_SPECS:
        if spec.label == "unclassify":
            continue
        handler = _LABEL_HANDLERS.get(spec.label)
        if handler and handler(extract, spec):
            if spec.label in CANONICAL_LABELS:
                labels.append(spec.label)
    return sorted(set(labels))


def format_semia_labels(labels: list[str]) -> str:
    """Format for CSV column (e.g. semicolon-separated)."""
    return ";".join(sorted(labels)) if labels else ""
