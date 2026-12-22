"""Small helpers for protecting per-skill results across CLI invocations."""
from __future__ import annotations

import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path


class ResultConflict(RuntimeError):
    """An existing result cannot safely be reused."""


def conflict(directory: Path, reason: str) -> ResultConflict:
    return ResultConflict(
        f"{directory}: {reason}. Existing results preserved. "
        "Use a different --output-root or explicitly pass --force."
    )


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def fingerprint(value: object) -> str:
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def atomic_write(path: Path, text: str) -> None:
    with tempfile.NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8",
                                     delete=False, prefix=f".{path.name}.") as f:
        tmp = Path(f.name)
        try:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            tmp.unlink(missing_ok=True)
            raise
    try:
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


@contextmanager
def skill_lock(directory: Path):
    """Serialize writers on the skill directory without leaving stale lock files."""
    import fcntl

    directory.mkdir(parents=True, exist_ok=True)
    fd = os.open(directory, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)

def archive_results(directory: Path, first_stage: int) -> None:
    """Archive a forced replacement under the skill lock, including dependent stages."""
    history = directory / ".history"
    moves = []
    for stage in range(first_stage, 4):
        paths = sorted(directory.glob(f"stage{stage}_*"))
        if not paths:
            continue
        meta = directory / f"stage{stage}_metadata.json"
        key = "source_hash" if stage == 1 else "fingerprint"
        try:
            identifier = json.loads(meta.read_text(encoding="utf-8"))[key]
        except (FileNotFoundError, ValueError, KeyError, TypeError):
            identifier = None
        if not (isinstance(identifier, str) and len(identifier) == 64
                and all(c in "0123456789abcdef" for c in identifier)):
            # Legacy or incomplete outputs may not have a usable manifest.
            identifier = fingerprint([(p.name, hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None)
                                      for p in paths])
        suffix = identifier
        version = 1
        while any(history.glob(f"stage{stage}_*.{suffix}")):
            version += 1
            suffix = f"{identifier}.{version}"
        moves.extend((p, history / f"{p.name}.{suffix}") for p in paths)
    if not moves:
        return
    history.mkdir(exist_ok=True)
    moved = []
    try:
        for src, dst in moves:
            src.rename(dst)
            moved.append((src, dst))
    except OSError:
        for src, dst in reversed(moved):
            dst.rename(src)
        raise
