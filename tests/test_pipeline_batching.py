from __future__ import annotations

import io
import os
import sys
import tempfile
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"

if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from semia_audit import pipeline


class PipelineBatchingTests(unittest.TestCase):
    def test_execute_stage_limits_active_parallel_window(self) -> None:
        active = 0
        max_active = 0
        lock = threading.Lock()

        def fake_run(stage: int, skill_id: str, output_dir: Path, verbose: bool, *, force=False) -> None:
            nonlocal active, max_active
            with lock:
                active += 1
                max_active = max(max_active, active)
            time.sleep(0.02)
            with lock:
                active -= 1

        with tempfile.TemporaryDirectory() as tmpdir:
            with mock.patch.object(pipeline, "_run_single", side_effect=fake_run):
                pipeline._execute_stage(
                    2,
                    ["alice/demo", "bob/sample", "carol/test", "dave/skill"],
                    Path(tmpdir),
                    False,
                    max_concurrency=2,
                    retry_rounds=0,
                )

        self.assertLessEqual(max_active, 2)

    def test_execute_stage_retries_failed_skills_in_later_rounds(self) -> None:
        attempts: dict[str, int] = {}

        def fake_run(stage: int, skill_id: str, output_dir: Path, verbose: bool, *, force=False) -> None:
            attempts[skill_id] = attempts.get(skill_id, 0) + 1
            if skill_id == "bob/sample" and attempts[skill_id] == 1:
                raise RuntimeError("transient failure")

        with tempfile.TemporaryDirectory() as tmpdir:
            with mock.patch.object(pipeline, "_run_single", side_effect=fake_run):
                with mock.patch.object(
                    pipeline,
                    "_make_executor",
                    side_effect=lambda stage, w: ThreadPoolExecutor(max_workers=w),
                ):
                    buf = io.StringIO()
                    with redirect_stdout(buf):
                        result = pipeline._execute_stage(
                            2,
                            ["alice/demo", "bob/sample", "carol/test"],
                            Path(tmpdir),
                            False,
                            max_concurrency=2,
                            retry_rounds=1,
                        )

        self.assertEqual(attempts["alice/demo"], 1)
        self.assertEqual(attempts["carol/test"], 1)
        self.assertEqual(attempts["bob/sample"], 2)
        self.assertEqual(result.succeeded, 3)
        self.assertEqual(result.failed, 0)

    def test_execute_stage_marks_failure_after_retry_budget_exhausted(self) -> None:
        def fake_run(stage: int, skill_id: str, output_dir: Path, verbose: bool, *, force=False) -> None:
            raise RuntimeError("persistent failure")

        with tempfile.TemporaryDirectory() as tmpdir:
            with mock.patch.object(pipeline, "_run_single", side_effect=fake_run):
                result = pipeline._execute_stage(
                    2,
                    ["alice/demo", "bob/sample"],
                    Path(tmpdir),
                    False,
                    max_concurrency=2,
                    retry_rounds=1,
                )

        self.assertEqual(result.succeeded, 0)
        self.assertEqual(result.failed, 2)

    def test_run_stages_batches_full_pipeline_in_worker_sized_chunks(self) -> None:
        calls: list[tuple[int, tuple[str, ...]]] = []

        def fake_execute(
            stage: int,
            skill_ids: list[str],
            output_dir: Path,
            verbose: bool,
            *,
            max_concurrency: int | None,
            retry_rounds: int | None,
            force: bool = False,
        ) -> pipeline.StageDispatchResult:
            calls.append((stage, tuple(skill_ids)))
            return pipeline.StageDispatchResult(succeeded_skills=list(skill_ids))

        with tempfile.TemporaryDirectory() as tmpdir:
            with mock.patch.object(pipeline, "_resolve_skills", return_value=[
                "alice/demo",
                "bob/sample",
                "carol/test",
                "dave/skill",
            ]):
                with mock.patch.object(pipeline, "_derive_run_id", return_value="all_skills"):
                    with mock.patch.object(pipeline, "_execute_stage", side_effect=fake_execute):
                        with mock.patch.object(pipeline, "_report_stage_result"):
                            pipeline.run_stages(
                                stage_spec="all",
                                skill=None,
                                scope_path="scope/all_skills.scope",
                                verbose=False,
                                max_concurrency=2,
                                retry_rounds=1,
                                output_root=tmpdir,
                            )

        self.assertEqual(
            calls,
            [
                (1, ("alice/demo", "bob/sample")),
                (2, ("alice/demo", "bob/sample")),
                (3, ("alice/demo", "bob/sample")),
                (1, ("carol/test", "dave/skill")),
                (2, ("carol/test", "dave/skill")),
                (3, ("carol/test", "dave/skill")),
            ],
        )

    def test_stage_concurrency_override_clamps_to_skill_count(self) -> None:
        self.assertEqual(
            pipeline._resolve_stage_max_concurrency(2, 3, override=10),
            3,
        )

    def test_stage_retry_rounds_uses_env_when_override_missing(self) -> None:
        with mock.patch.dict(os.environ, {"SEMIA_AUDIT_STAGE2_RETRY_ROUNDS": "2"}, clear=False):
            self.assertEqual(
                pipeline._resolve_stage_retry_rounds(2, override=None),
                2,
            )


if __name__ == "__main__":
    unittest.main()
