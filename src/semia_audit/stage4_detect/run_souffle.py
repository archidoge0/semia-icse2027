"""Soufflé backend: write .facts, invoke ``souffle``, read result TSVs."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

from .fact_db import FactDB
from .report import ALL_DETECTORS


class SouffleNotAvailable(RuntimeError):
    """Raised when the ``souffle`` binary is not on ``$PATH``."""


_DL_PATH = Path(__file__).with_name("detectors.dl")


def souffle_available() -> bool:
    return shutil.which("souffle") is not None


def run_souffle(db: FactDB) -> dict[str, set[str]]:
    """Run Soufflé on *db* and return ``{detector_name: {node_ids}}``."""
    if not souffle_available():
        raise SouffleNotAvailable("souffle binary not found on $PATH")

    with tempfile.TemporaryDirectory(prefix="semia_souffle_") as tmpdir:
        tmp = Path(tmpdir)
        facts_dir = tmp / "facts"
        out_dir = tmp / "output"
        facts_dir.mkdir()
        out_dir.mkdir()

        db.write_facts(facts_dir)

        proc = subprocess.run(
            [
                "souffle",
                "-F", str(facts_dir),
                "-D", str(out_dir),
                str(_DL_PATH),
            ],
            capture_output=True,
            text=True,
            timeout=60,
        )

        if proc.returncode != 0:
            raise RuntimeError(
                f"souffle exited with code {proc.returncode}\n"
                f"stderr: {proc.stderr[:2000]}"
            )

        return _parse_outputs(out_dir)


def _parse_outputs(out_dir: Path) -> dict[str, set[str]]:
    hits: dict[str, set[str]] = {}
    for detector in ALL_DETECTORS:
        csv_path = out_dir / f"{detector}.csv"
        nodes: set[str] = set()
        if csv_path.exists():
            for line in csv_path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line:
                    nodes.add(line.split("\t")[0])
        hits[detector] = nodes
    return hits
