"""Semia detectors: specs and pattern definitions per canonical malicious label.

Canonical labels (from resources/malicious_labels.txt):
- hidden_prerequisite
- obfuscated_payload
- description_behavior_mismatch
- undisclosed_exfiltration
- impersonation
- unclassify

Each detector is defined in a module under this package; the matcher uses
these to produce semia_malicious_labels per skill.
"""

from .specs import (
    CANONICAL_LABELS,
    DETECTOR_SPECS,
    DetectorSpec,
)

__all__ = [
    "CANONICAL_LABELS",
    "DETECTOR_SPECS",
    "DetectorSpec",
]
