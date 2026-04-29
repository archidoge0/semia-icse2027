"""Stage 3: Souffle Static Analysis + Label Output.

Runs Souffle on the generated SDL facts from Stage 2, then maps the
output findings to malicious labels and writes a CSV report.
"""

from __future__ import annotations

import json
import shutil
import tempfile
import threading
import time
from pathlib import Path

from .labels import parse_souffle_outputs, write_labels_csv
from .run_souffle import SouffleError, run_souffle

_DOCS_ROOT = Path(__file__).resolve().parents[3] / "docs" / "semia_audit"
_RULES_FILES = [
    "skill_dl_static_analysis.dl",
    "skill_description_lang.dl",
]

_ensure_rules_lock = threading.Lock()
_rules_copied: set[Path] = set()


def _ensure_rules(output_dir: Path) -> None:
    """Copy Souffle rule files into the run-level output directory (once)."""
    resolved = output_dir.resolve()
    if resolved in _rules_copied:
        return
    with _ensure_rules_lock:
        if resolved in _rules_copied:
            return
        for name in _RULES_FILES:
            dest = output_dir / name
            fd, tmp = tempfile.mkstemp(dir=output_dir, suffix=f".{name}.tmp")
            try:
                shutil.copy2(_DOCS_ROOT / name, tmp)
                Path(tmp).replace(dest)
            finally:
                try:
                    Path(tmp).unlink(missing_ok=True)
                except OSError:
                    pass
        _rules_copied.add(resolved)


def run_stage3(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> None:
    """Run Stage 3 for a single skill: Souffle analysis + label CSV."""
    owner, slug = skill_id.split("/", 1)
    stem = f"{owner}__{slug}"
    skill_dir = output_dir / stem

    facts_path = skill_dir / "stage2_skill_facts.dl"
    if not facts_path.exists():
        raise FileNotFoundError(
            f"Stage 2 artifact not found: {facts_path}\n"
            "Run Stage 2 first."
        )

    _ensure_rules(output_dir)

    if verbose:
        print(f"    Stage 3: running Souffle on {facts_path}")

    t_total = time.monotonic()
    t_souffle = time.monotonic()
    souffle_dir = run_souffle(facts_path, skill_dir, verbose=verbose)
    souffle_seconds = time.monotonic() - t_souffle

    t_parse = time.monotonic()
    rows = parse_souffle_outputs(souffle_dir, skill_id)
    parse_seconds = time.monotonic() - t_parse

    labels_path = skill_dir / "stage3_labels.csv"
    t_write = time.monotonic()
    write_labels_csv(rows, labels_path)
    write_seconds = time.monotonic() - t_write

    total_seconds = time.monotonic() - t_total

    metadata = {
        "skill_id": skill_id,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n_labels": len(rows),
        "souffle_seconds": round(souffle_seconds, 4),
        "parse_seconds": round(parse_seconds, 4),
        "write_seconds": round(write_seconds, 4),
        "total_seconds": round(total_seconds, 4),
    }
    (skill_dir / "stage3_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")

    if verbose:
        print(
            f"    Stage 3: wrote {len(rows)} label(s) to {labels_path} "
            f"(souffle={souffle_seconds:.2f}s, total={total_seconds:.2f}s)"
        )
        for row in rows:
            print(
                f"      | {row['label']} ({row['finding']}, "
                f"{row['severity']}): {row['details'][:80]}"
            )
