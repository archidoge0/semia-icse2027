"""
CLI runner for LLM-as-a-Judge ablation study.

Usage:
    python -m ablation_study.run --skill-dir /path/to/skill --output-dir /path/to/output
    python -m ablation_study.run --skill-file /path/to/SKILL.md --mode batch
    python -m ablation_study.run --benchmark-dir /path/to/skills --output-dir /path/to/results
"""

import argparse
import csv
import json
import os
import sys
import time
from pathlib import Path
from typing import List, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    from tqdm import tqdm
except ImportError:
    tqdm = None

from .judge import LLMJudge, JudgmentResult, judge_from_file
from semia_audit.labels import ALL_LABELS


def run_single_skill(
    skill_path: Path,
    output_dir: Optional[Path] = None,
    verbose: bool = False,
) -> JudgmentResult:
    """Run ablation study on a single skill."""
    print(f"[*] Analyzing skill: {skill_path}")
    start_time = time.time()

    result = judge_from_file(skill_path, output_dir, verbose)

    elapsed = time.time() - start_time
    print(f"[+] Completed in {elapsed:.2f}s - Detected: {result.detected_labels}")

    if result.error:
        print(f"[!] Error: {result.error}")

    return result


def run_benchmark(
    benchmark_dir: Path,
    output_dir: Path,
    max_workers: int = 1,
    verbose: bool = False,
) -> List[JudgmentResult]:
    """Run ablation study on a directory of skills (benchmark).

    Looks for stage1_SKILLS_INLINED.md in each subfolder.
    Saves results to output_dir/<folder_name>/ with:
      - <skill_id>_judgment.json
      - <skill_id>_labels.csv
    """
    benchmark_dir = Path(benchmark_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Find all skill directories containing stage1_SKILLS_INLINED.md
    skill_entries = []  # List of (folder_name, inlined_file_path)

    for subdir in sorted(benchmark_dir.iterdir()):
        if subdir.is_dir():
            inlined_file = subdir / "stage1_SKILLS_INLINED.md"
            if inlined_file.exists():
                skill_entries.append((subdir.name, inlined_file))

    print(f"[*] Found {len(skill_entries)} skills to analyze")

    results = []

    # Create iterator with progress bar if tqdm available
    if tqdm is not None:
        iterator = tqdm(skill_entries, desc="Analyzing skills", unit="skill")
    else:
        iterator = skill_entries

    def _process_one(entry):
        folder_name, inlined_file = entry
        skill_output_dir = output_dir / folder_name
        skill_output_dir.mkdir(parents=True, exist_ok=True)
        return folder_name, judge_from_file(inlined_file, skill_output_dir, verbose)

    if max_workers > 1:
        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            futures = {pool.submit(_process_one, e): e for e in skill_entries}
            for future in as_completed(futures):
                folder_name, inlined_file = futures[future]
                try:
                    _, result = future.result()
                    results.append(result)
                    if verbose:
                        if result.detected_labels:
                            print(f"    [+] {folder_name}: {result.detected_labels}")
                        if result.error:
                            print(f"    [!] {folder_name}: Error - {result.error}")
                except Exception as e:
                    results.append(JudgmentResult(skill_id=folder_name, error=str(e)))
                    if verbose:
                        print(f"    [!] {folder_name}: Error - {e}")
    else:
        for folder_name, inlined_file in iterator:
            if tqdm is not None:
                iterator.set_postfix(skill=folder_name[:30])
            try:
                _, result = _process_one((folder_name, inlined_file))
                results.append(result)
                if verbose:
                    if result.detected_labels:
                        print(f"    [+] {folder_name}: {result.detected_labels}")
                    if result.error:
                        print(f"    [!] {folder_name}: Error - {result.error}")
            except Exception as e:
                results.append(JudgmentResult(skill_id=folder_name, error=str(e)))
                if verbose:
                    print(f"    [!] {folder_name}: Error - {e}")

    # Write combined results (one row per skill, labels joined by ;)
    combined_csv = output_dir / "all_labels.csv"
    with open(combined_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["skill_id", "labels"])
        writer.writeheader()
        for result in results:
            if result.error:
                continue
            writer.writerow({
                "skill_id": result.skill_id,
                "labels": ";".join(sorted(result.detected_labels)) if result.detected_labels else "",
            })
    print(f"[*] Combined results written to: {combined_csv}")

    # Write summary statistics
    summary = compute_summary(results)
    summary_file = output_dir / "ablation_summary.json"
    with open(summary_file, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"[*] Summary written to: {summary_file}")

    return results


def compute_summary(results: List[JudgmentResult]) -> dict:
    """Compute summary statistics from results."""
    total_skills = len(results)
    skills_with_findings = sum(1 for r in results if r.detected_labels)
    errors = sum(1 for r in results if r.error)
    complete = total_skills - errors

    # Count by label
    label_counts = {label: 0 for label in ALL_LABELS}
    for result in results:
        for label in result.detected_labels:
            if label in label_counts:
                label_counts[label] += 1

    # Confidence distribution
    confidence_dist = {"high": 0, "medium": 0, "low": 0}
    for result in results:
        for j in result.judgments:
            if j.detected:
                confidence_dist[j.confidence] = confidence_dist.get(j.confidence, 0) + 1

    return {
        "total_skills": total_skills,
        "skills_with_findings": skills_with_findings,
        "skills_clean": total_skills - skills_with_findings - errors,
        "errors": errors,
        "detection_rate": skills_with_findings / complete if complete else None,
        "label_counts": label_counts,
        "confidence_distribution": confidence_dist,
        "findings_by_label": sorted(
            [(label, count) for label, count in label_counts.items()],
            key=lambda x: x[1],
            reverse=True,
        ),
    }


def main():
    parser = argparse.ArgumentParser(
        description="LLM-as-a-Judge Ablation Study for Skill Vulnerability Detection"
    )

    # Input options
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--skill-dir",
        type=Path,
        help="Path to a single skill directory",
    )
    input_group.add_argument(
        "--skill-file",
        type=Path,
        help="Path to a skill markdown file",
    )
    input_group.add_argument(
        "--benchmark-dir",
        type=Path,
        help="Path to directory containing multiple skills",
    )

    # Output options
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("./ablation_output"),
        help="Output directory for results",
    )

    # LLM options (default from env)
    parser.add_argument(
        "--provider",
        choices=["anthropic", "openai", "openai-responses", "kimi"],
        help="LLM provider (defaults to SEMIA_AUDIT_LLM_PROVIDER or anthropic)",
    )
    parser.add_argument(
        "--model",
        type=str,
        help="Model name (required unless already set in environment)",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.0,
        help="Sampling temperature",
    )

    # Execution options
    parser.add_argument(
        "--max-workers",
        type=int,
        default=1,
        help="Max parallel workers for benchmark mode",
    )
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Verbose output",
    )

    args = parser.parse_args()

    # Set up LLM environment
    provider = args.provider or os.environ.get("SEMIA_AUDIT_LLM_PROVIDER", "anthropic")
    os.environ["SEMIA_AUDIT_LLM_PROVIDER"] = provider

    if provider == "anthropic":
        model = args.model or os.environ.get("SEMIA_AUDIT_ANTHROPIC_MODEL")
        if not model:
            parser.error("--model or SEMIA_AUDIT_ANTHROPIC_MODEL is required for anthropic runs")
        os.environ["SEMIA_AUDIT_ANTHROPIC_MODEL"] = model
    elif provider == "kimi":
        model = args.model or os.environ.get("SEMIA_AUDIT_KIMI_MODEL")
        if not model:
            parser.error("--model or SEMIA_AUDIT_KIMI_MODEL is required for kimi runs")
        os.environ["SEMIA_AUDIT_KIMI_MODEL"] = model
    else:
        model = args.model or os.environ.get("SEMIA_AUDIT_OPENAI_MODEL")
        if not model:
            parser.error("--model or SEMIA_AUDIT_OPENAI_MODEL is required for OpenAI runs")
        os.environ["SEMIA_AUDIT_OPENAI_MODEL"] = model

    # Run analysis
    if args.benchmark_dir:
        results = run_benchmark(
            args.benchmark_dir,
            args.output_dir,
            args.max_workers,
            args.verbose,
        )
        print(f"\n[*] Analyzed {len(results)} skills")
        summary = compute_summary(results)
        rate = summary["detection_rate"]
        print(f"[*] Failed judgments: {summary['errors']}")
        print(f"[*] Detection rate on complete judgments: {rate:.1%}" if rate is not None
              else "[!] No complete judgments")
        print(f"[*] Top findings: {summary['findings_by_label'][:5]}")

    else:
        skill_path = args.skill_dir or args.skill_file
        result = run_single_skill(
            skill_path,
            args.output_dir,
            args.verbose,
        )

        if result.error:
            print(f"\n[!] Analysis failed: {result.error}")
            sys.exit(1)

        print(f"\n[*] Results for: {result.skill_id}")
        print(f"[*] Detected labels: {result.detected_labels}")

        if result.summary:
            print(f"[*] Summary: {result.summary}")


if __name__ == "__main__":
    main()
