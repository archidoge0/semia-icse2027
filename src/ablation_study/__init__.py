"""
Ablation Study: LLM-as-a-Judge for Skill Vulnerability Detection

This module implements the Semia-noSA variant that bypasses SDL transformation
and Souffle static analysis, instead using LLM directly to judge violations.

This serves as a baseline to demonstrate that:
1. LLM-as-a-judge introduces inherent stochasticity
2. LLMs lack capacity for rigorous multi-step reachability analysis
3. The SDL transformation + static analysis is essential for reliable detection
"""

from .judge import LLMJudge, JudgmentResult
from .labels import MALICIOUS_LABELS, LABEL_DEFINITIONS

__all__ = ["LLMJudge", "JudgmentResult", "MALICIOUS_LABELS", "LABEL_DEFINITIONS"]
