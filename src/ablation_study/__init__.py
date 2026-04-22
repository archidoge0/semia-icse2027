"""
Ablation Study: LLM-as-a-Judge for Skill Vulnerability Detection

This module implements the Semia-noSA variant that bypasses SDL transformation
and Souffle static analysis, instead using LLM directly to judge violations.

This serves as a baseline to demonstrate that:
1. LLM-as-a-judge introduces inherent stochasticity
2. LLMs lack capacity for rigorous multi-step reachability analysis
3. The SDL transformation + static analysis is essential for reliable detection
"""

# Load .env file before any other imports
from pathlib import Path as _Path
_env_file = _Path(__file__).resolve().parents[2] / ".env"
if _env_file.exists():
    from dotenv import load_dotenv as _load_dotenv
    _load_dotenv(_env_file, override=True)

from .judge import LLMJudge, JudgmentResult
from semia_audit.labels import LABEL_DEFINITIONS, MALICIOUS_LABELS

__all__ = ["LLMJudge", "JudgmentResult", "MALICIOUS_LABELS", "LABEL_DEFINITIONS"]
