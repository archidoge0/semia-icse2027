"""Per-attempt Stage 2 failure evidence, separate from selectable candidates."""
from __future__ import annotations

import json
import os
import re
import uuid
from pathlib import Path

from ..checkpoint import atomic_write


def describe(message: str, source: str | None) -> dict:
    code = message.partition(":")[0]
    if code in {"FACT042", "FACT043", "FACT045"}:
        category = "citation"
    elif code in {"FACT001", "FACT013", "FACT026", "FACT030", "FACT031", "FACT044",
                  "FORMAT", "PATCH"}:
        category = "format"
    elif code in {"INCOMPLETE", "API"}:
        category = code.lower()
    else:
        category = "structure"
    issue = dict(code=code, category=category, message=message)
    match = re.search(r"\bline (\d+)\b", message)
    if match:
        n = int(match[1])
        issue["candidate_line"] = n
        if category == "citation" and source:
            issue["candidate_text"] = source.splitlines()[n - 1]
    return issue


class FailureRecorder:
    """Use a unique directory per invocation so resumed attempts never collide."""

    def __init__(self, folder: Path, skill_id: str, signature: dict, calls: list):
        self.folder = folder
        self.calls = calls
        self.run_id = uuid.uuid4().hex
        self.common = dict(skill_id=skill_id, run_id=self.run_id, fingerprint=signature["fingerprint"],
                           model=signature["model"], provider=signature["provider"])

    def __call__(self, *, iteration: int, attempt: int, mode: str, errors: list[str],
                 response: str | None = None, candidate: str | None = None,
                 stream: dict | None = None) -> None:
        rel = Path("stage2_failed_candidates") / self.run_id
        stem = rel / f"iter_{iteration}_attempt_{attempt}"
        (self.folder / rel).mkdir(parents=True, exist_ok=True, mode=0o700)
        call = self.calls[-1] if self.calls else {}
        record = dict(**self.common, iteration=iteration, attempt=attempt, mode=mode,
                      stop_reason=(stream or {}).get("stop_reason", call.get("stop_reason")),
                      usage=call, errors=[describe(e, candidate) for e in errors])
        if stream:
            record["stream"] = stream
        for key, text, suffix in (("response", response, ".txt"), ("candidate", candidate, ".dl")):
            if text is not None:
                path = stem.with_suffix(suffix)
                atomic_write(self.folder / path, text)
                record[key] = str(path)
        self._append("stage2_validation_errors.jsonl", record)

    def record_warnings(self, *, iteration: int, attempt: int, mode: str, warnings: list[str],
                        candidate: str | None, valid: bool) -> None:
        record = dict(**self.common, iteration=iteration, attempt=attempt, mode=mode,
                      valid=valid, warnings=[describe(w, candidate) for w in warnings])
        self._append("stage2_validation_warnings.jsonl", record)

    def _append(self, filename: str, record: dict) -> None:
        path = self.folder / filename
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        with os.fdopen(fd, "a", encoding="utf-8") as journal:
            journal.write(json.dumps(record, ensure_ascii=False) + "\n")
