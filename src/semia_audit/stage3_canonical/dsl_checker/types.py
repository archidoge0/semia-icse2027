"""Core types for the Stage 3 DSL checker."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class DslCheckError:
    rule_id: str
    message: str
    symbol: str | None = None
    line: int | None = None
    column: int | None = None

    def __str__(self) -> str:
        parts = [f"{self.rule_id}: {self.message}"]
        if self.symbol:
            parts.append(f"  symbol: {self.symbol}")
        if self.line is not None:
            parts.append(f"  line: {self.line}")
        return "\n".join(parts)


@dataclass
class DslCheckResult:
    ok: bool
    errors: list[DslCheckError] = field(default_factory=list)

    def format_errors(self) -> str:
        return "\n".join(str(e) for e in self.errors)
