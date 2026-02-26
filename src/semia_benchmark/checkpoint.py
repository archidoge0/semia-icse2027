"""Checkpoint persistence for the benchmark collector.

Stores pagination state after each successfully processed batch so that
the collector can resume from where it left off if interrupted.

Default checkpoint path: output/.collector-checkpoint.json
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def load_checkpoint(path: Path) -> dict[str, Any] | None:
    """Load checkpoint data from disk.

    Returns None if the file does not exist or cannot be parsed.
    """
    if not path.exists():
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (json.JSONDecodeError, OSError):
        return None


def save_checkpoint(
    path: Path,
    *,
    next_cursor: str | None,
    batch_index: int,
    total_collected: int,
) -> None:
    """Persist checkpoint to disk after a successfully processed batch.

    Uses atomic write (write to temp file, then rename) to avoid
    corrupting the checkpoint if the process is killed mid-write.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "next_cursor": next_cursor,
        "batch_index": batch_index,
        "total_collected": total_collected,
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)
    tmp.rename(path)


def remove_checkpoint(path: Path) -> None:
    """Remove the checkpoint file after a successful full run."""
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass
