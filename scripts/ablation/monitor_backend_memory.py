"""Record memory use while the Makefile backend experiments are active."""

from __future__ import annotations

import csv
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def experiment_processes() -> list[tuple[int, int, str]]:
    output = subprocess.check_output(
        ["ps", "-axo", "pid=,ppid=,rss=,args="], text=True
    )
    rows = []
    for line in output.splitlines():
        fields = line.strip().split(None, 3)
        if len(fields) != 4:
            continue
        pid, ppid, rss, command = fields
        rows.append((int(pid), int(ppid), int(rss), command))

    roots = {
        pid
        for pid, _, _, command in rows
        if (
            "semia-audit run --stage" in command
            or "run_deepseek.sh" in command
            or "run_other_models.sh" in command
        )
    }
    descendants = set(roots)
    changed = True
    while changed:
        before = len(descendants)
        descendants.update(pid for pid, ppid, _, _ in rows if ppid in descendants)
        changed = len(descendants) != before
    return [(pid, rss, command) for pid, _, rss, command in rows if pid in descendants]


def free_memory_mb() -> int:
    output = subprocess.check_output(["vm_stat"], text=True)
    page_size = 16384
    values: dict[str, int] = {}
    for line in output.splitlines()[1:]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key] = int(value.strip().rstrip("."))
    pages = values.get("Pages free", 0) + values.get("Pages speculative", 0)
    return round(pages * page_size / 1024 / 1024)


def main() -> None:
    output = Path(sys.argv[1])
    output.parent.mkdir(parents=True, exist_ok=True)
    idle_polls = 0
    with output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(
            ["observed_at_utc", "processes", "experiment_rss_mb", "free_mb"]
        )
        while idle_polls < 4:
            processes = experiment_processes()
            rss_mb = round(sum(rss for _, rss, _ in processes) / 1024)
            writer.writerow(
                [
                    datetime.now(timezone.utc).isoformat(),
                    len(processes),
                    rss_mb,
                    free_memory_mb(),
                ]
            )
            handle.flush()
            idle_polls = 0 if processes else idle_polls + 1
            time.sleep(15)


if __name__ == "__main__":
    main()
