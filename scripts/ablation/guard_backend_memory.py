#!/usr/bin/env python3
"""Record per-process RSS for one backend and stop it above a hard limit."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime
import os
from pathlib import Path
import subprocess
import time


def process_rows(pattern: str) -> list[tuple[int, int, int, str]]:
    output = subprocess.check_output(
        ["ps", "-axo", "pid=,ppid=,rss=,command="], text=True
    )
    rows: list[tuple[int, int, int, str]] = []
    for line in output.splitlines():
        fields = line.strip().split(None, 3)
        if len(fields) != 4:
            continue
        pid, ppid, rss, command = fields
        if pattern in command or "multiprocessing.spawn" in command:
            rows.append((int(pid), int(ppid), int(rss), command))
    return rows


def job_exists(label: str) -> bool:
    output = subprocess.check_output(["launchctl", "list"], text=True)
    return any(line.endswith("\t" + label) for line in output.splitlines())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--label", required=True)
    parser.add_argument("--pattern", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--limit-mb", type=int, default=2048)
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["observed_at", "pid", "ppid", "rss_mb", "command"])
        while job_exists(args.label):
            now = datetime.now().astimezone().isoformat()
            rows = process_rows(args.pattern)
            total_mb = sum(rss for _, _, rss, _ in rows) / 1024
            for pid, ppid, rss, command in rows:
                writer.writerow([now, pid, ppid, round(rss / 1024, 1), command])
            writer.writerow([now, "TOTAL", "", round(total_mb, 1), ""])
            handle.flush()
            if total_mb > args.limit_mb:
                domain = f"gui/{os.getuid()}"
                subprocess.run(
                    ["launchctl", "bootout", f"{domain}/{args.label}"],
                    check=False,
                )
                writer.writerow([now, "FUSE", "", round(total_mb, 1), args.label])
                handle.flush()
                return 2
            time.sleep(1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
