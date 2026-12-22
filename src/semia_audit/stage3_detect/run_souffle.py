"""Run Souffle on generated SDL facts."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path


class SouffleError(Exception):
    """Raised when Souffle execution fails."""


def run_souffle(
    facts_path: Path,
    output_dir: Path,
    *,
    verbose: bool = False,
) -> Path:
    """Run Souffle on a .dl facts file and write CSV outputs.

    The facts file must ``#include`` the analysis rules, so Souffle resolves
    all relations and rules transitively.

    Returns the directory containing Souffle CSV output files.
    """
    souffle_bin = shutil.which("souffle")
    if souffle_bin is None:
        raise SouffleError(
            "Souffle binary not found. Install Souffle: "
            "https://souffle-lang.github.io/install"
        )

    souffle_output_dir = output_dir / "stage3_souffle_output"
    if souffle_output_dir.exists():
        shutil.rmtree(souffle_output_dir)
    souffle_output_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        souffle_bin,
        str(facts_path),
        "-D", str(souffle_output_dir),
    ]

    if verbose:
        print(f"    Stage 3: running {' '.join(cmd)}")

    # The C preprocessor splices backslash-newline before stripping comments.
    # Keep citation lines inert and preserve line numbers and relative includes.
    source = facts_path.read_text()
    with tempfile.NamedTemporaryFile(mode="w", suffix=".dl", dir=facts_path.parent) as program:
        program.writelines(
            "\n" if line.lstrip().startswith("//") else line
            for line in source.splitlines(keepends=True)
        )
        program.flush()
        cmd[1] = program.name
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)

    if result.returncode != 0:
        stderr = result.stderr.strip()
        raise SouffleError(
            f"Souffle failed (exit {result.returncode}):\n{stderr}"
        )

    if verbose:
        stdout = result.stdout.strip()
        if stdout:
            print(f"    Stage 3: souffle stdout: {stdout}")
        csv_files = list(souffle_output_dir.glob("*.csv"))
        print(f"    Stage 3: produced {len(csv_files)} output file(s)")

    return souffle_output_dir
