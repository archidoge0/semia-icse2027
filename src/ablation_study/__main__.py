"""
Entry point for running ablation study as a module.

Usage:
    python -m ablation_study --skill-file /path/to/SKILL.md
    python -m ablation_study --benchmark-dir /path/to/skills --output-dir ./results
"""

from .run import main

if __name__ == "__main__":
    main()
