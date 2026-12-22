from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def _make_dry_run(*args: str) -> str:
    result = subprocess.run(
        ["make", "-n", *args],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


class MakefileLlmConfigTests(unittest.TestCase):
    def test_audit_stage2_injects_default_llm_selection(self) -> None:
        output = _make_dry_run("audit-stage2", "SKILL=alice/demo")
        self.assertIn("SEMIA_AUDIT_LLM_PROVIDER=anthropic", output)
        self.assertIn("SEMIA_AUDIT_ANTHROPIC_MODEL=claude-opus-4-6", output)

    def test_audit_stage2_allows_openai_override(self) -> None:
        output = _make_dry_run(
            "audit-stage2",
            "SKILL=alice/demo",
            "AUDIT_LLM_PROVIDER=openai-responses",
            "AUDIT_LLM_MODEL=gpt-5.3-codex",
        )
        self.assertIn("SEMIA_AUDIT_LLM_PROVIDER=openai-responses", output)
        self.assertIn("SEMIA_AUDIT_OPENAI_MODEL=gpt-5.3-codex", output)

    def test_audit_all_skills_uses_all_skills_scope_and_gpt53(self) -> None:
        output = _make_dry_run("audit-all-skills")
        self.assertIn("SEMIA_AUDIT_LLM_PROVIDER=openai-responses", output)
        self.assertIn("SEMIA_AUDIT_OPENAI_MODEL=gpt-5.3-codex", output)
        self.assertIn("--stage all", output)
        self.assertIn("--scope scope/all_skills.scope", output)
        self.assertIn("--workers 10", output)
        self.assertIn("--retry-rounds 1", output)

    def test_audit_all_skills_allows_worker_and_retry_override(self) -> None:
        output = _make_dry_run("audit-all-skills", "WORKERS=2", "RETRY_ROUNDS=3")
        self.assertIn("--workers 2", output)
        self.assertIn("--retry-rounds 3", output)

    def test_ablation_pipeline_run_passes_provider_and_model(self) -> None:
        output = _make_dry_run("ablation-pipeline-run", "SKILL=alice/demo")
        self.assertIn("--provider anthropic", output)
        self.assertIn("--model claude-opus-4-6", output)
        self.assertIn("--max-workers 10", output)

    def test_ablation_pipeline_run_allows_worker_override(self) -> None:
        output = _make_dry_run(
            "ablation-pipeline-run",
            "SKILL=alice/demo",
            "ABLATION_PIPELINE_MAX_WORKERS=3",
        )
        self.assertIn("--max-workers 3", output)

    def test_ablation_iteration_stage2_copies_from_main_stage2_output(self) -> None:
        output = _make_dry_run("ablation-iteration-stage2", "SKILL=alice/demo")
        self.assertIn("scripts/ablation/copy_stage2.py", output)
        self.assertIn("--src-root output/stages", output)
        self.assertIn("--dst-root output/ablation_iteration", output)
        self.assertNotIn("semia-audit run --stage 2", output)

    def test_ablation_gpt53_comparison_uses_gpt53_stage3_output(self) -> None:
        output = _make_dry_run("ablation-gpt53-comparison", "SCOPE=scope/dev_dataset.scope")
        self.assertIn("--gpt53-dir output/ablation_gpt53/dev_dataset", output)
        self.assertIn("--semia-dir output/stages/dev_dataset", output)

    def test_ablation_pipeline_dev_comparison_ignores_legacy_llm_dir_override(self) -> None:
        output = _make_dry_run(
            "ablation-pipeline-dev-comparison",
            "SCOPE=scope/dev_dataset.scope",
            "LLM_DIR=output/legacy_llm",
        )
        self.assertNotIn("--gpt53-dir output/legacy_llm", output)
        self.assertNotIn("output/legacy_llm", output)

    def test_ablation_gpt54_stage2_defaults_to_responses_api(self) -> None:
        output = _make_dry_run("ablation-gpt54-stage2", "SKILL=alice/demo")
        self.assertIn("SEMIA_AUDIT_LLM_PROVIDER=openai-responses", output)
        self.assertIn("SEMIA_AUDIT_OPENAI_MODEL=gpt-5.4", output)

    def test_ablation_deepseekv4_stage2_defaults_to_anthropic_provider(self) -> None:
        output = _make_dry_run("ablation-deepseekv4-stage2", "SKILL=alice/demo")
        self.assertIn("SEMIA_AUDIT_LLM_PROVIDER=anthropic", output)
        self.assertIn("SEMIA_AUDIT_ANTHROPIC_MODEL=deepseek-v4-pro", output)
        self.assertNotIn("SEMIA_AUDIT_DEEPSEEKV4_ENABLED=1", output)

    def test_ablation_deepseekv4_stage2_allows_model_override(self) -> None:
        output = _make_dry_run(
            "ablation-deepseekv4-stage2",
            "SKILL=alice/demo",
            "ABLATION_DEEPSEEKV4_MODEL=deepseek-v4-pro-preview",
        )
        self.assertIn("SEMIA_AUDIT_ANTHROPIC_MODEL=deepseek-v4-pro-preview", output)

    def test_ablation_deepseekv4_comparison_uses_deepseekv4_stage3_output(self) -> None:
        output = _make_dry_run("ablation-deepseekv4-comparison", "SCOPE=scope/vt_stratified_sample.scope")
        self.assertIn("--deepseekv4-dir output/ablation_deepseekv4/vt_stratified_sample", output)
        self.assertIn("--semia-dir output/stages/vt_stratified_sample", output)

    def test_fetch_clawhub_scan_results_defaults_to_resume_all_skills_scope(self) -> None:
        output = _make_dry_run("fetch-clawhub-scan-results")
        self.assertIn("scripts/resources/fetch_clawhub_scan_results.py", output)
        self.assertIn("--scope scope/all_skills.scope", output)
        self.assertIn("--workers 16", output)
        self.assertIn("--skip-existing", output)

    def test_fetch_clawhub_scan_results_allows_disabling_resume(self) -> None:
        output = _make_dry_run("fetch-clawhub-scan-results", "SKIP_EXISTING=0", "WORKERS=4")
        self.assertIn("--no-skip-existing", output)
        self.assertIn("--workers 4", output)

    def test_agg_vt_stratified_comparison_uses_clawhub_scan_dir(self) -> None:
        output = _make_dry_run("agg-vt-stratified-comparison")
        self.assertIn("--scope scope/vt_stratified_sample.scope", output)
        self.assertIn("--clawhub-scan-dir resources/clawhub_scan_results", output)

    def test_ablation_full_comparison_uses_vt_stratified_adjudicated_ground_truth_and_outputs(self) -> None:
        output = _make_dry_run("ablation-full-comparison")
        self.assertIn("--scope scope/vt_stratified_sample.scope", output)
        self.assertIn("--ground-truth-csv resources/sample_data/vt_stratified_sample_labels_adjudicated.csv", output)
        self.assertIn("--ground-truth-column final_labels", output)
        self.assertNotIn("--resolved", output)
        self.assertIn("--metric-level skill", output)
        self.assertIn("--pipeline-dir output/ablation_pipeline/vt_stratified_sample", output)
        self.assertIn("--iteration-dir output/ablation_iteration/vt_stratified_sample", output)
        self.assertIn("--semia-dir output/stages/vt_stratified_sample", output)
        self.assertIn("--gpt53-dir output/ablation_gpt53/vt_stratified_sample", output)
        self.assertIn("--deepseekv4-dir output/ablation_deepseekv4/vt_stratified_sample", output)
        self.assertIn(
            "--output output/vt_stratified_sample_ablation_full_comparison_summary.csv",
            output,
        )
        self.assertIn(
            "--matrix-output output/vt_stratified_sample_ablation_full_comparison.csv",
            output,
        )
        self.assertNotIn("--vt-csv", output)

    def test_ablation_full_comparison_allows_output_override(self) -> None:
        output = _make_dry_run("ablation-full-comparison", "OUTPUT=tmp/report.csv")
        self.assertIn("--output tmp/report.csv", output)
        self.assertIn(
            "--matrix-output output/vt_stratified_sample_ablation_full_comparison.csv",
            output,
        )


if __name__ == "__main__":
    unittest.main()
