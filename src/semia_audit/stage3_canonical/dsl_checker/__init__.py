"""Stage 3 DSL checker — validates canonical contracts against the DSL boundary."""

from .check import check
from .types import DslCheckError, DslCheckResult

__all__ = ["check", "DslCheckError", "DslCheckResult"]
