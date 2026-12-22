"""Validate an SDL file and print its CGRS scores (the checks Stage 2 applies).

Usage: uv run python scripts/sdl/check_sdl.py SKILL_DIR [SKILL_DIR ...]

Each SKILL_DIR holds stage2_skill_facts.dl and stage1_semantic_units.json. Prints
PASS with the semantic coverage, data-flow coherence, and structural completeness
scores, or the checker errors.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from semia_audit.stage2_facts.checker import check  # noqa: E402
from semia_audit.stage2_facts.scorer import score  # noqa: E402


def main() -> None:
    for arg in sys.argv[1:]:
        d = Path(arg)
        facts = d / "stage2_skill_facts.dl"
        if not facts.exists():
            print(f"{d.name}: MISSING stage2_skill_facts.dl")
            continue
        source = facts.read_text(encoding="utf-8")
        doc = d / "stage1_SKILLS_INLINED.md"
        warnings = []
        errors = check(source, skill_document=doc.read_text() if doc.is_file() else None, warnings=warnings)
        for warning in warnings:
            print(f"{d.name}: WARNING {warning}")
        if errors:
            print(f"{d.name}: FAIL ({len(errors)} errors)")
            for e in errors[:30]:
                print("  " + e)
            continue
        units_path = d / "stage1_semantic_units.json"
        units = json.loads(units_path.read_text()) if units_path.exists() else []
        if isinstance(units, dict):
            units = units.get("units", [])
        s = score(source, units)
        print(f"{d.name}: PASS  C_sem={s.semantic_coverage:.2f} ({s.matched_units}/{s.total_units})  "
              f"C_flow={s.dataflow_coherence:.2f}  C_struct={s.completeness:.2f}  "
              f"d={1 - s.composite:.2f}  facts={s.total_facts}")


if __name__ == "__main__":
    main()
