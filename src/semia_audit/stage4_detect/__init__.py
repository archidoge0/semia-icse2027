"""Stage 4: Detector Engine.

Reads a Stage 3 canonical contract, lowers it to a Datalog fact database,
runs the 8 detectors (MHG, DAT, HPSC, SLRO, DEP, UMA, UCI, IEC), and
writes a structured JSON report.

Backend selection:
  - Soufflé (primary) if the ``souffle`` binary is on ``$PATH``.
  - Pure-Python / networkx (fallback) otherwise.
"""

from __future__ import annotations

from pathlib import Path

from .detect_py import run_python_detectors
from .lower import lower
from .report import build_report
from .run_souffle import SouffleNotAvailable, run_souffle, souffle_available


def run_stage4(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
    backend: str = "auto",
) -> None:
    """Run Stage 4 for a single skill: lower + detect + report.

    *backend* is ``"auto"`` (try Soufflé, fall back to Python),
    ``"souffle"``, or ``"python"``.
    """
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"
    skill_dir = output_dir / stem

    contract_path = skill_dir / "stage3_canonical_contract.py"
    if not contract_path.exists():
        raise FileNotFoundError(
            f"Stage 3 artifact not found: {contract_path}\n"
            "Run Stage 3 first."
        )

    source = contract_path.read_text(encoding="utf-8")

    # --- Lowering ---
    db = lower(source)
    if verbose:
        summary = db.summary()
        total = sum(summary.values())
        print(f"    Lowered {total} facts ({summary})")

    # --- Detection ---
    use_souffle = (
        backend == "souffle"
        or (backend == "auto" and souffle_available())
    )

    if use_souffle:
        try:
            if verbose:
                print("    Backend: Soufflé")
            hits = run_souffle(db)
        except SouffleNotAvailable:
            if backend == "souffle":
                raise
            if verbose:
                print("    Soufflé not available, falling back to Python")
            hits = run_python_detectors(db)
    else:
        if verbose:
            print("    Backend: Python/networkx")
        hits = run_python_detectors(db)

    # --- Report ---
    report = build_report(skill_id, hits, db)
    out_path = skill_dir / "stage4_detect_report.json"
    report.write_json(out_path)

    finding_count = len(report.findings)
    if verbose:
        print(f"    {finding_count} finding(s) written to {out_path}")
        for f in report.findings:
            print(f"      [{f.detector}] {f.action} -> {f.intrinsic} (line {f.line})")
