"""
LLM-as-a-Judge implementation for ablation study.

This module directly uses LLM to judge violations without SDL transformation
or Souffle static analysis, serving as a baseline comparison.
"""

import json
import re
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from .labels import MALICIOUS_LABELS
from .prompts import (
    build_system_prompt,
    build_user_prompt,
    build_batch_system_prompt,
    build_single_label_prompt,
)


@dataclass
class LabelJudgment:
    """Judgment for a single label."""
    label: str
    detected: bool
    confidence: str  # "high", "medium", "low"
    evidence: str
    reasoning: str = ""


@dataclass
class JudgmentResult:
    """Complete judgment result for a skill."""
    skill_id: str
    judgments: List[LabelJudgment] = field(default_factory=list)
    raw_response: str = ""
    summary: str = ""
    error: Optional[str] = None

    @property
    def detected_labels(self) -> List[str]:
        """Return list of detected label names."""
        return [j.label for j in self.judgments if j.detected]

    def to_csv_rows(self) -> List[Dict[str, str]]:
        """Convert to CSV row format compatible with stage3 output."""
        rows = []
        for j in self.judgments:
            if j.detected:
                rows.append({
                    "skill_id": self.skill_id,
                    "label": j.label,
                    "finding": j.evidence[:200] if j.evidence else "",
                    "confidence": j.confidence,
                    "details": j.reasoning[:500] if j.reasoning else "",
                })
        return rows


class LLMJudge:
    """LLM-based judge for skill vulnerability detection."""

    def __init__(
        self,
        llm_provider: str = "anthropic",
        model: Optional[str] = None,
        temperature: float = 0.0,
        verbose: bool = False,
    ):
        """
        Initialize the LLM judge.

        Args:
            llm_provider: "anthropic" or "openai"
            model: Model name (default: claude-sonnet-4-20250514 for anthropic)
            temperature: Sampling temperature (0.0 for deterministic)
            verbose: Print debug info
        """
        self.llm_provider = llm_provider
        self.model = model
        self.temperature = temperature
        self.verbose = verbose

        # Set up environment for LLM client
        os.environ.setdefault("SEMIA_AUDIT_LLM_PROVIDER", llm_provider)
        if model:
            if llm_provider == "anthropic":
                os.environ["SEMIA_AUDIT_ANTHROPIC_MODEL"] = model
            else:
                os.environ["SEMIA_AUDIT_OPENAI_MODEL"] = model

    def _call_llm(self, messages: List[Dict[str, Any]]) -> str:
        """Call LLM and return response text."""
        # Use semia_audit.llm which handles all the API configuration
        from semia_audit.llm import chat_completion
        return chat_completion(
            messages,
            temperature=self.temperature,
            verbose=self.verbose,
        )

    def _parse_json_response(self, response: str) -> Dict[str, Any]:
        """Extract JSON from LLM response."""
        # Try to find JSON block in markdown code fence
        json_match = re.search(r"```(?:json)?\s*\n?([\s\S]*?)\n?```", response)
        if json_match:
            json_str = json_match.group(1)
        else:
            # Try to find raw JSON
            json_match = re.search(r"\{[\s\S]*\}", response)
            if json_match:
                json_str = json_match.group(0)
            else:
                raise ValueError(f"No JSON found in response: {response[:200]}")

        return json.loads(json_str)

    def judge_skill(
        self,
        skill_id: str,
        inlined_markdown: str,
        mode: str = "full",  # "full", "batch", "single"
    ) -> JudgmentResult:
        """
        Judge a skill for all vulnerability labels.

        Args:
            skill_id: Identifier for the skill
            inlined_markdown: The inlined skill document (markdown)
            mode: Judgment mode
                - "full": Detailed analysis with reasoning
                - "batch": Quick batch detection
                - "single": One LLM call per label (most thorough but expensive)

        Returns:
            JudgmentResult with all label judgments
        """
        if mode == "full":
            return self._judge_full(skill_id, inlined_markdown)
        elif mode == "batch":
            return self._judge_batch(skill_id, inlined_markdown)
        elif mode == "single":
            return self._judge_single_labels(skill_id, inlined_markdown)
        else:
            raise ValueError(f"Unknown mode: {mode}")

    def _judge_full(self, skill_id: str, inlined_markdown: str) -> JudgmentResult:
        """Full analysis with detailed reasoning for each label."""
        messages = [
            {"role": "system", "content": build_system_prompt()},
            {"role": "user", "content": build_user_prompt(skill_id, inlined_markdown)},
        ]

        try:
            response = self._call_llm(messages)
            data = self._parse_json_response(response)

            judgments = []
            for label in MALICIOUS_LABELS:
                label_data = data.get("judgments", {}).get(label, {})
                judgments.append(LabelJudgment(
                    label=label,
                    detected=label_data.get("detected", False),
                    confidence=label_data.get("confidence", "low"),
                    evidence=label_data.get("evidence", ""),
                    reasoning=label_data.get("reasoning", ""),
                ))

            return JudgmentResult(
                skill_id=skill_id,
                judgments=judgments,
                raw_response=response,
                summary=data.get("summary", ""),
            )

        except Exception as e:
            return JudgmentResult(
                skill_id=skill_id,
                error=str(e),
                raw_response=response if 'response' in locals() else "",
            )

    def _judge_batch(self, skill_id: str, inlined_markdown: str) -> JudgmentResult:
        """Quick batch detection with minimal detail."""
        messages = [
            {"role": "system", "content": build_batch_system_prompt()},
            {"role": "user", "content": f"## Skill: {skill_id}\n\n```markdown\n{inlined_markdown}\n```"},
        ]

        try:
            response = self._call_llm(messages)
            data = self._parse_json_response(response)

            detected_labels = set(data.get("detected_labels", []))
            findings = data.get("findings", {})

            judgments = []
            for label in MALICIOUS_LABELS:
                detected = label in detected_labels
                judgments.append(LabelJudgment(
                    label=label,
                    detected=detected,
                    confidence="medium" if detected else "low",
                    evidence=findings.get(label, ""),
                ))

            return JudgmentResult(
                skill_id=skill_id,
                judgments=judgments,
                raw_response=response,
            )

        except Exception as e:
            return JudgmentResult(
                skill_id=skill_id,
                error=str(e),
                raw_response=response if 'response' in locals() else "",
            )

    def _judge_single_labels(self, skill_id: str, inlined_markdown: str) -> JudgmentResult:
        """Judge each label individually (most thorough but expensive)."""
        judgments = []

        for label in MALICIOUS_LABELS:
            try:
                messages = [
                    {"role": "system", "content": build_single_label_prompt(label)},
                    {"role": "user", "content": f"## Skill: {skill_id}\n\n```markdown\n{inlined_markdown}\n```"},
                ]

                response = self._call_llm(messages)
                data = self._parse_json_response(response)

                judgments.append(LabelJudgment(
                    label=label,
                    detected=data.get("detected", False),
                    confidence=data.get("confidence", "low"),
                    evidence=data.get("evidence", ""),
                ))

            except Exception as e:
                judgments.append(LabelJudgment(
                    label=label,
                    detected=False,
                    confidence="low",
                    evidence=f"Error: {e}",
                ))

        return JudgmentResult(
            skill_id=skill_id,
            judgments=judgments,
        )


def judge_from_file(
    skill_path: Path,
    output_dir: Optional[Path] = None,
    mode: str = "full",
    verbose: bool = False,
) -> JudgmentResult:
    """
    Judge a skill from its inlined markdown file.

    Args:
        skill_path: Path to inlined markdown file or skill directory
        output_dir: Directory to write results (optional)
        mode: Judgment mode ("full", "batch", "single")
        verbose: Print debug info

    Returns:
        JudgmentResult
    """
    skill_path = Path(skill_path)

    # Determine skill_id and inlined_file
    if skill_path.is_dir():
        skill_id = skill_path.name
        # Look for stage1 output
        inlined_file = skill_path / "stage1_SKILLS_INLINED.md"
        if not inlined_file.exists():
            # Look for SKILL.md directly
            inlined_file = skill_path / "SKILL.md"
    else:
        # Use parent folder name as skill_id if it's a stage1_SKILLS_INLINED.md file
        if skill_path.name == "stage1_SKILLS_INLINED.md":
            skill_id = skill_path.parent.name
        else:
            skill_id = skill_path.stem
        inlined_file = skill_path

    if not inlined_file.exists():
        raise FileNotFoundError(f"Skill file not found: {inlined_file}")

    # Read inlined markdown
    inlined_markdown = inlined_file.read_text(encoding="utf-8")

    # Create judge and run
    judge = LLMJudge(verbose=verbose)
    result = judge.judge_skill(skill_id, inlined_markdown, mode=mode)

    # Write output if requested
    if output_dir:
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        # Write JSON result
        result_json = {
            "skill_id": result.skill_id,
            "detected_labels": result.detected_labels,
            "judgments": [
                {
                    "label": j.label,
                    "detected": j.detected,
                    "confidence": j.confidence,
                    "evidence": j.evidence,
                    "reasoning": j.reasoning,
                }
                for j in result.judgments
            ],
            "summary": result.summary,
            "error": result.error,
        }
        (output_dir / "ablation_judgment.json").write_text(
            json.dumps(result_json, indent=2),
            encoding="utf-8",
        )

    return result
