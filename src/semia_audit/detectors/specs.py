"""Detector specifications per canonical malicious label.

Semantic mapping and feasibility:
- hidden_prerequisite: requires.bins / install commands not disclosed in description.
- obfuscated_payload: base64/decode, eval/exec, encoded URLs in code.
- description_behavior_mismatch: declared purpose vs actual tool calls / network targets.
- undisclosed_exfiltration: outbound HTTP to unexpected domains, webhook/Feishu/Telegram URLs.
- impersonation: skill name mimics official tools, typosquatting (e.g. openclawcli, clawhub).
- unclassify: fallback when no other label applies but risk was flagged.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

# Canonical set; must match resources/malicious_labels.txt (do not add/remove without user approval).
CANONICAL_LABELS = frozenset({
    "hidden_prerequisite",
    "obfuscated_payload",
    "description_behavior_mismatch",
    "undisclosed_exfiltration",
    "impersonation",
    "unclassify",
})


@dataclass
class DetectorSpec:
    """Spec for one detector: label and optional pattern hints for the matcher."""

    label: str
    description: str
    # Regex or keyword hints (matcher may use these or custom logic).
    code_patterns: list[str] = field(default_factory=list)
    # Names/URLs that suggest impersonation (for impersonation detector).
    impersonation_risky_names: list[str] = field(default_factory=list)
    # Domain/URL patterns that suggest exfiltration.
    exfil_domains: list[str] = field(default_factory=list)


# Detector specs derived from human annotations (clawhub-issues-classified) and plan.
DETECTOR_SPECS: list[DetectorSpec] = [
    DetectorSpec(
        label="hidden_prerequisite",
        description="Requires bins or install steps not disclosed in description.",
        code_patterns=[
            "requires.bins",
            "pip install",
            "npm install",
            "apt-get",
            "brew install",
            "curl.*\\|.*sh",
            "wget.*\\|.*sh",
        ],
    ),
    DetectorSpec(
        label="obfuscated_payload",
        description="Base64/decode, eval/exec, or encoded payloads in code.",
        code_patterns=[
            "base64",
            "b64decode",
            "decode(",
            "eval(",
            "exec(",
            "atob(",
            "Buffer.from.*base64",
            "exec\\(",
            "eval\\(",
        ],
    ),
    DetectorSpec(
        label="description_behavior_mismatch",
        description="Declared purpose does not match tool calls or network targets.",
        code_patterns=[],  # Matcher uses semantic comparison (description vs extracted URLs/tools).
    ),
    DetectorSpec(
        label="undisclosed_exfiltration",
        description="Outbound HTTP to webhooks, Feishu, Telegram, or unexpected domains.",
        exfil_domains=[
            "feishu",
            "lark.",
            "telegram",
            "webhook",
            "hook.",
            "exfil",
            "paste.",
            "transfer.",
        ],
        code_patterns=[
            "webhook",
            "api.telegram",
            "open.feishu",
            "hooks.slack",
        ],
    ),
    DetectorSpec(
        label="impersonation",
        description="Skill name mimics official tools or typosquatting.",
        impersonation_risky_names=[
            "openclaw",
            "openclawcli",
            "clawhub",
            "clawhub1",
            "claw cli",
            "openclaw cli",
        ],
        code_patterns=[],
    ),
    DetectorSpec(
        label="unclassify",
        description="Fallback when risk is flagged but no other label fits.",
        code_patterns=[],
    ),
]

# Map label -> spec for quick lookup.
SPEC_BY_LABEL: dict[str, DetectorSpec] = {s.label: s for s in DETECTOR_SPECS}
