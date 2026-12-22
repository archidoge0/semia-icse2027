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

from ..checkpoint import archive_results, ResultConflict, atomic_write, conflict, digest, fingerprint, skill_lock
from ..stage2_facts.checker import SDL_VERSION, check
from .labels import parse_souffle_outputs, write_labels_csv
from .run_souffle import SouffleError, run_souffle

_DOCS_ROOT = Path(__file__).resolve().parents[3] / "docs" / "semia_audit"
_RULES_FILES = [
    "skill_dl_static_analysis.dl",
    "skill_description_lang.dl",
]

_ensure_rules_lock = threading.Lock()
_rules_copied: dict[Path, str] = {}


def _ensure_rules(output_dir: Path, version: str) -> None:
    """Copy Souffle rule files into the run-level output directory (once)."""
    resolved = output_dir.resolve()
    if _rules_copied.get(resolved) == version:
        return
    with _ensure_rules_lock:
        if _rules_copied.get(resolved) == version:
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
        _rules_copied[resolved] = version


def run_stage3(
    skill_id: str,
    output_dir: Path,
    *,
    verbose: bool = False,
    force: bool = False,
) -> None:
    """Run Souffle only when no verified output is available."""
    skill_dir = output_dir / skill_id.replace("/", "__", 1)
    with skill_lock(skill_dir):
        _detect(skill_id, output_dir, skill_dir, verbose, force)


def _inputs(skill_id: str, skill_dir: Path) -> tuple[str, str, str]:
    facts_path = skill_dir / "stage2_skill_facts.dl"
    if not facts_path.exists():
        raise FileNotFoundError(
            f"Stage 2 artifact not found: {facts_path}\n"
            "Run Stage 2 first."
        )

    # A previous generation encoded destinations as ordinary input edges.
    # Even a forced detection cannot recover those roles from data alone.
    for origin in ("stage2_metadata.json", "migration.json"):
        manifest = skill_dir / origin
        if not manifest.exists():
            continue
        meta = json.loads(manifest.read_text())
        if meta.get("components", {}).get("sdl_version") != SDL_VERSION:
            raise ResultConflict(
                f"{facts_path}: Stage 2 predates explicit targets or uses a different SDL version. "
                "Regenerate Stage 2 in a separate output root before running Stage 3."
            )
        break

    version = fingerprint({name: digest((_DOCS_ROOT / name).read_text()) for name in _RULES_FILES})
    source = facts_path.read_text()
    signature = fingerprint([skill_id, digest(source), version,
                             digest(Path(__file__).with_name("run_souffle.py").read_text()),
                             digest(Path(__file__).with_name("labels.py").read_text())])
    return source, version, signature


def _verified_metadata(skill_dir: Path, signature: str) -> dict:
    labels_path = skill_dir / "stage3_labels.csv"
    meta_path = skill_dir / "stage3_metadata.json"
    try:
        meta = json.loads(meta_path.read_text())
        if meta["fingerprint"] != signature or digest(labels_path.read_text()) != meta["labels_sha256"]:
            raise ValueError("fingerprint or label checksum mismatch")
    except (ValueError, OSError, KeyError, TypeError) as exc:
        raise conflict(skill_dir, f"cannot reuse Stage 3: {exc}") from exc
    return meta


def _detect(skill_id: str, output_dir: Path, skill_dir: Path, verbose: bool, force: bool) -> None:
    facts_path = skill_dir / "stage2_skill_facts.dl"
    source, version, signature = _inputs(skill_id, skill_dir)
    labels_path = skill_dir / "stage3_labels.csv"
    meta_path = skill_dir / "stage3_metadata.json"
    if not force and (meta_path.exists() or labels_path.exists()):
        _verified_metadata(skill_dir, signature)
        if verbose:
            print(f"    Stage 3: verified completed result for {skill_id}, skipping")
        return

    # Souffle symbols are untyped strings. Reject obsolete vocabulary before
    # a missing match can silently turn into a negative prediction.
    errors = check(source)
    if errors:
        raise ResultConflict(
            f"{facts_path}: Stage 2 facts do not match the current SDL: {errors[0]}. "
            "Regenerate Stage 2 under the current schema before detection."
        )
    _ensure_rules(output_dir, version)
    if force:
        archive_results(skill_dir, 3)

    if verbose:
        print(f"    Stage 3: running Souffle on {facts_path}")

    t_total = time.monotonic()
    t_souffle = time.monotonic()
    souffle_dir = run_souffle(facts_path, skill_dir, verbose=verbose)
    souffle_seconds = time.monotonic() - t_souffle

    t_parse = time.monotonic()
    rows = parse_souffle_outputs(souffle_dir, skill_id)
    parse_seconds = time.monotonic() - t_parse

    t_write = time.monotonic()
    write_labels_csv(rows, labels_path)
    write_seconds = time.monotonic() - t_write

    total_seconds = time.monotonic() - t_total

    metadata = {
        "skill_id": skill_id,
        "fingerprint": signature,
        "labels_sha256": digest(labels_path.read_text()),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n_labels": len(rows),
        "souffle_seconds": round(souffle_seconds, 4),
        "parse_seconds": round(parse_seconds, 4),
        "write_seconds": round(write_seconds, 4),
        "total_seconds": round(total_seconds, 4),
    }
    atomic_write(meta_path, json.dumps(metadata, indent=2) + "\n")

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
