"""FactDB — Datalog fact database extracted from a canonical contract."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class FactDB:
    """Mirrors the paper's Datalog vocabulary.

    Each field is a list of tuples (rows in a Soufflé ``.facts`` file).
    Unary relations use 1-tuples; binary relations use 2-tuples.
    """

    # --- node properties ---
    evt: list[tuple[str]] = field(default_factory=list)
    tainted: list[tuple[str]] = field(default_factory=list)
    sens: list[tuple[str]] = field(default_factory=list)
    use: list[tuple[str]] = field(default_factory=list)
    unres: list[tuple[str]] = field(default_factory=list)
    actOf: list[tuple[str, str]] = field(default_factory=list)

    # --- edges ---
    cflow: list[tuple[str, str]] = field(default_factory=list)
    dflow: list[tuple[str, str]] = field(default_factory=list)

    # --- barriers ---
    wask: list[tuple[str, str]] = field(default_factory=list)
    wsan: list[tuple[str, str]] = field(default_factory=list)
    wconst: list[tuple[str, str]] = field(default_factory=list)

    # --- auxiliary (not consumed by Soufflé, used by report enrichment) ---
    node_meta: dict[str, dict[str, object]] = field(default_factory=dict)
    """node_id -> {action, intrinsic, line}"""

    def write_facts(self, outdir: Path) -> None:
        """Serialize every relation to a tab-separated ``.facts`` file."""
        outdir.mkdir(parents=True, exist_ok=True)
        for name in _RELATION_NAMES:
            rows: list[tuple[str, ...]] = getattr(self, name)
            lines = ["\t".join(row) for row in rows]
            (outdir / f"{name}.facts").write_text(
                "\n".join(lines) + ("\n" if lines else ""),
                encoding="utf-8",
            )

    def summary(self) -> dict[str, int]:
        return {name: len(getattr(self, name)) for name in _RELATION_NAMES}


_RELATION_NAMES: list[str] = [
    "evt",
    "tainted",
    "sens",
    "use",
    "unres",
    "actOf",
    "cflow",
    "dflow",
    "wask",
    "wsan",
    "wconst",
]
