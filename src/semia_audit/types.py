"""Shared types and constants for the Semia-Audit pipeline."""

from __future__ import annotations

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

SKILLS_DIR = REPO_ROOT / "resources" / "skills" / "skills"
OUTPUT_DIR = REPO_ROOT / "output"
STAGE1_DIR = OUTPUT_DIR / "stage_1"
STAGE2_DIR = OUTPUT_DIR / "stage_2"
STAGE3_DIR = OUTPUT_DIR / "stage_3"
STAGE4_DIR = OUTPUT_DIR / "stage_4"

MALICIOUS_LABELS_PATH = REPO_ROOT / "resources" / "malicious_labels.txt"
BENCHMARK_VTS_PATH = OUTPUT_DIR / "benchmark_vts.csv"
BENCHMARK_ROOT_PATH = OUTPUT_DIR / "benchmark_root.csv"


def load_canonical_labels() -> set[str]:
    return {
        line.strip()
        for line in MALICIOUS_LABELS_PATH.read_text().splitlines()
        if line.strip()
    }


def skill_id_to_filename(skill_id: str) -> str:
    """Convert 'owner/slug' to 'owner__slug'."""
    return skill_id.replace("/", "__")


def filename_to_skill_id(filename: str) -> str:
    """Convert 'owner__slug' back to 'owner/slug'."""
    return filename.replace("__", "/", 1)
