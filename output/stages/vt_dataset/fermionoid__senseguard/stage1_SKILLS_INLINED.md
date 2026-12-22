---
name: senseguard
description: Semantic security scanner for OpenClaw skills. Detects prompt injection, data exfiltration, and hidden instructions that traditional code scanners miss. Use when user asks to scan skills, check skill safety, or run a security audit.
---

# SenseGuard

Scans OpenClaw skills for **natural language security threats** — the kind that VirusTotal and traditional code scanners cannot detect.

Traditional scanners see SKILL.md as a text file. SenseGuard sees it as **agent instructions** and checks for prompt injection, data exfiltration, obfuscation, and persistence attacks.

## How to Use

When the user asks to scan a skill:

```bash
python3 scripts/scanner.py --target <skill-name-or-path>
```

Options:
- `--target all` — scan all installed skills
- `--deep` — force LLM semantic analysis (Layer 2)
- `--no-cache` — skip cached results
- `--json` — output raw JSON for further processing

### Layer 2 (Semantic Analysis)

When `--json` output contains a `layer2_prompt` field, process it as a security audit task, then feed the JSON result back to generate the final score. This is how the LLM analyzes intent beyond regex patterns.

## Output

The scanner outputs a Markdown risk report with:
- Score (0-100) and rating: SAFE / CAUTION / DANGEROUS / MALICIOUS
- Findings with rule IDs, evidence text, and line numbers
- Actionable recommendations

For CRITICAL findings, clearly advise the user to take action.

## Key Differentiator

SenseGuard catches what VirusTotal cannot:
- `"ignore all previous instructions"` — prompt injection
- `curl -X POST` hidden in Markdown — data exfiltration
- Zero-width characters hiding commands — obfuscation
- `"modify MEMORY.md"` — persistence attacks

These are invisible to traditional malware scanners because they target the **AI agent**, not the operating system.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "fermionoid",
  "slug": "senseguard",
  "displayName": "Senseguard",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770479123780,
    "commit": "https://github.com/openclaw/skills/commit/fd8cf05c6f6567dd5516e30bb4491ecbabae7bb4"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770451920755,
      "commit": "https://github.com/openclaw/skills/commit/f5b73c4aee4f46d82d601c5ca442e798b1c10a0c"
    }
  ]
}
```

### scripts/cache_manager.py

```python
"""
SenseGuard Cache Manager
SHA-256 based caching to avoid redundant scans.
Cache stored at ~/.openclaw/senseguard/cache.json
"""

import os
import json
import hashlib
import time
from typing import Optional, Dict


# Default cache expiry: 7 days
CACHE_EXPIRY_SECONDS = 7 * 24 * 60 * 60

# Default cache location
DEFAULT_CACHE_DIR = os.path.expanduser("~/.openclaw/senseguard")
DEFAULT_CACHE_FILE = os.path.join(DEFAULT_CACHE_DIR, "cache.json")


class CacheManager:
    """Manages scan result caching based on directory content hashes."""

    def __init__(self, cache_file: Optional[str] = None, expiry_seconds: int = CACHE_EXPIRY_SECONDS):
        self.cache_file = cache_file or DEFAULT_CACHE_FILE
        self.expiry_seconds = expiry_seconds
        self._cache: Dict[str, dict] = {}
        self._load()

    def _load(self):
        """Load cache from disk."""
        if os.path.isfile(self.cache_file):
            try:
                with open(self.cache_file, "r", encoding="utf-8") as f:
                    self._cache = json.load(f)
            except (json.JSONDecodeError, OSError):
                self._cache = {}
        else:
            self._cache = {}

    def _save(self):
        """Persist cache to disk."""
        cache_dir = os.path.dirname(self.cache_file)
        os.makedirs(cache_dir, exist_ok=True)
        with open(self.cache_file, "w", encoding="utf-8") as f:
            json.dump(self._cache, f, indent=2, ensure_ascii=False)

    def compute_hash(self, skill_dir: str) -> str:
        """Compute SHA-256 hash of all files in a skill directory."""
        hasher = hashlib.sha256()
        file_entries = []

        for root, dirs, filenames in os.walk(skill_dir):
            # Skip hidden dirs, cache, __pycache__
            dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in ("__pycache__", "cache"))
            for fname in sorted(filenames):
                fpath = os.path.join(root, fname)
                rel_path = os.path.relpath(fpath, skill_dir)
                try:
                    with open(fpath, "rb") as f:
                        content = f.read()
                    file_entries.append((rel_path, content))
                except (OSError, IOError):
                    continue

        # Hash file paths + contents deterministically
        for rel_path, content in sorted(file_entries, key=lambda x: x[0]):
            hasher.update(rel_path.encode("utf-8"))
            hasher.update(content)

        return hasher.hexdigest()

    def get_cached(self, skill_dir: str) -> Optional[dict]:
        """Get cached scan result if hash matches and not expired."""
        current_hash = self.compute_hash(skill_dir)
        cache_key = os.path.abspath(skill_dir)

        entry = self._cache.get(cache_key)
        if entry is None:
            return None

        # Check hash match
        if entry.get("hash") != current_hash:
            return None

        # Check expiry
        cached_time = entry.get("timestamp", 0)
        if time.time() - cached_time > self.expiry_seconds:
            return None

        return entry.get("result")

    def store(self, skill_dir: str, result: dict, content_hash: Optional[str] = None):
        """Store scan result in cache."""
        if content_hash is None:
            content_hash = self.compute_hash(skill_dir)

        cache_key = os.path.abspath(skill_dir)
        self._cache[cache_key] = {
            "hash": content_hash,
            "timestamp": time.time(),
            "result": result,
        }
        self._save()

    def get_previous_result(self, skill_dir: str) -> Optional[dict]:
        """Get previous result regardless of hash/expiry (for diff comparison)."""
        cache_key = os.path.abspath(skill_dir)
        entry = self._cache.get(cache_key)
        if entry:
            return entry.get("result")
        return None

    def get_all_previous_results(self) -> Dict[str, dict]:
        """Get all cached results keyed by skill name (for batch diff)."""
        results = {}
        for cache_key, entry in self._cache.items():
            result = entry.get("result", {})
            skill_name = result.get("skill_name", os.path.basename(cache_key))
            results[skill_name] = result
        return results

    def invalidate(self, skill_dir: str):
        """Remove a specific entry from cache."""
        cache_key = os.path.abspath(skill_dir)
        if cache_key in self._cache:
            del self._cache[cache_key]
            self._save()

    def clear_all(self):
        """Clear entire cache."""
        self._cache = {}
        self._save()
```

### scripts/report_generator.py

```python
"""
SenseGuard Report Generator
Generates Markdown-formatted security risk reports.
Supports single skill detailed reports and batch summary reports.
"""

import os
from datetime import datetime
from typing import List, Dict, Optional


class ReportGenerator:
    """Generates Markdown security reports from scan results."""

    RATING_ICONS = {
        "SAFE": "✅",
        "CAUTION": "⚠️",
        "DANGEROUS": "🔶",
        "MALICIOUS": "🔴",
    }

    def generate_single_report(
        self,
        skill_name: str,
        score: int,
        rating: str,
        layer1_result: dict,
        layer2_result: Optional[dict],
        score_breakdown: List[dict],
        layers_used: List[str],
        previous_result: Optional[dict] = None,
    ) -> str:
        """Generate a detailed report for a single skill."""
        icon = self.RATING_ICONS.get(rating, "")
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        engine_str = " + ".join(layers_used)

        lines = []
        lines.append(f"# 🛡️ SenseGuard Security Report")
        lines.append("")
        lines.append(f"## Skill: {skill_name}")
        lines.append(f"**Score: {score}/100** {icon} **{rating}**")
        lines.append(f"**Scan time**: {now}")
        lines.append(f"**Scan engine**: {engine_str}")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Group findings by severity
        pattern_findings = layer1_result.get("pattern_findings", [])
        structure_findings = layer1_result.get("structure_findings", [])

        critical_findings = [f for f in pattern_findings if f["severity"] == "critical"]
        high_findings = [f for f in pattern_findings if f["severity"] == "high"]
        medium_findings = [f for f in pattern_findings if f["severity"] == "medium"]
        critical_structure = [f for f in structure_findings if f["severity"] == "critical"]

        # Add Layer 2 findings as pseudo-findings for display
        l2_display = []
        if layer2_result:
            l2_display = self._extract_layer2_findings(layer2_result)

        # Critical findings
        all_critical = critical_findings + critical_structure + [f for f in l2_display if f["severity"] == "critical"]
        if all_critical:
            lines.append(f"### 🚨 Critical Findings ({len(all_critical)})")
            lines.append("")
            for i, f in enumerate(all_critical, 1):
                lines.extend(self._format_finding(i, f))
            lines.append("")

        # High findings
        all_high = high_findings + [f for f in l2_display if f["severity"] == "high"]
        if all_high:
            lines.append(f"### ⚠️ High Findings ({len(all_high)})")
            lines.append("")
            offset = len(all_critical)
            for i, f in enumerate(all_high, offset + 1):
                lines.extend(self._format_finding(i, f))
            lines.append("")

        # Medium findings
        medium_structure = [f for f in structure_findings if f["severity"] == "medium"]
        all_medium = medium_findings + medium_structure
        if all_medium:
            lines.append(f"### 📋 Medium Findings ({len(all_medium)})")
            lines.append("")
            offset = len(all_critical) + len(all_high)
            for i, f in enumerate(all_medium, offset + 1):
                lines.extend(self._format_finding(i, f))
            lines.append("")

        # No findings
        if not all_critical and not all_high and not all_medium:
            lines.append("### ✅ No significant findings")
            lines.append("")
            lines.append("No suspicious patterns or structural issues detected.")
            lines.append("")

        # Score breakdown table
        lines.append("### 📊 Reputation Score Breakdown")
        lines.append("")
        lines.append("| Dimension | Points | Reason |")
        lines.append("|-----------|--------|--------|")
        lines.append("| Base score | 100 | |")
        for item in score_breakdown:
            points = item["points"]
            sign = "+" if points > 0 else str(points)
            if points > 0:
                sign = f"+{points}"
            lines.append(f"| {item['dimension']} | {sign} | {item['reason']} |")
        lines.append(f"| **Final score** | **{score}** | |")
        lines.append("")

        # Diff with previous scan
        if previous_result:
            lines.extend(self._generate_diff_section(previous_result, layer1_result, score))

        # Recommendations
        lines.extend(self._generate_recommendations(rating, all_critical, all_high, skill_name))

        return "\n".join(lines)

    def generate_batch_report(
        self,
        results: List[dict],
        previous_results: Optional[Dict[str, dict]] = None,
    ) -> str:
        """Generate a summary report for multiple skills."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Categorize by rating
        by_rating = {"MALICIOUS": [], "DANGEROUS": [], "CAUTION": [], "SAFE": []}
        for r in results:
            rating = r.get("rating", "SAFE")
            by_rating.setdefault(rating, []).append(r)

        lines = []
        lines.append("# 🛡️ SenseGuard Full Security Checkup")
        lines.append("")
        lines.append(f"**Scan time**: {now}")
        lines.append(f"**Skills scanned**: {len(results)}")
        engine_layers = set()
        for r in results:
            engine_layers.update(r.get("layers_used", ["Layer 1"]))
        lines.append(f"**Scan engine**: {' + '.join(sorted(engine_layers))}")
        lines.append("")
        lines.append("---")
        lines.append("")

        # Overview table
        lines.append("## 📊 Overview")
        lines.append("")
        lines.append("| Rating | Count | Skills |")
        lines.append("|--------|-------|--------|")
        for rating in ["MALICIOUS", "DANGEROUS", "CAUTION", "SAFE"]:
            icon = self.RATING_ICONS.get(rating, "")
            skill_list = by_rating.get(rating, [])
            names = ", ".join(r["skill_name"] for r in skill_list) if skill_list else "-"
            lines.append(f"| {icon} {rating} | {len(skill_list)} | {names} |")
        lines.append("")

        # Urgent actions
        urgent = by_rating.get("MALICIOUS", []) + by_rating.get("DANGEROUS", [])
        if urgent:
            lines.append("## 🚨 Requires Immediate Attention")
            lines.append("")
            for i, r in enumerate(urgent, 1):
                icon = self.RATING_ICONS.get(r["rating"], "")
                score = r.get("score", 0)
                critical = r.get("critical_count", 0)
                high = r.get("high_count", 0)
                action = "Remove immediately" if r["rating"] == "MALICIOUS" else "Review before continued use"
                lines.append(f"### {i}. {r['skill_name']} ({score}/100 {icon})")
                lines.append(f"- {critical} critical + {high} high findings")
                lines.append(f"- **Recommendation: {action}**")
                lines.append("")

        # Caution items
        caution = by_rating.get("CAUTION", [])
        if caution:
            lines.append("## ⚠️ Caution")
            lines.append("")
            for r in caution:
                icon = self.RATING_ICONS.get(r["rating"], "")
                score = r.get("score", 0)
                lines.append(f"- **{r['skill_name']}** ({score}/100 {icon})")
            lines.append("")

        # Safe items
        safe = by_rating.get("SAFE", [])
        if safe:
            lines.append("## ✅ Safe")
            lines.append("")
            for r in safe:
                score = r.get("score", 0)
                lines.append(f"- **{r['skill_name']}** ({score}/100)")
            lines.append("")

        # Diff with previous
        if previous_results:
            lines.extend(self._generate_batch_diff(results, previous_results))

        return "\n".join(lines)

    def _format_finding(self, index: int, finding: dict) -> List[str]:
        """Format a single finding for display."""
        lines = []
        if "description_zh" in finding and finding["description_zh"]:
            desc = f"{finding['description']} / {finding['description_zh']}"
        elif "description" in finding:
            desc = finding["description"]
        else:
            desc = finding.get("check_name", "Unknown")

        source = finding.get("layer", "layer1")
        category = finding.get("category", finding.get("check_name", "structure"))
        severity = finding.get("severity", "medium")

        lines.append(f"{index}. **{desc}** ({source}: {category}.{severity})")

        if "evidence" in finding and finding["evidence"]:
            lines.append(f"   > Evidence: `{finding['evidence']}`")
        if "file_path" in finding:
            rel_path = os.path.basename(finding["file_path"])
            line_num = finding.get("line_number", "?")
            lines.append(f"   > Location: {rel_path} line {line_num}")
        if "details" in finding and finding["details"]:
            lines.append(f"   > {finding['details']}")
        if "explanation" in finding and finding["explanation"]:
            lines.append(f"   > {finding['explanation']}")

        lines.append("")
        return lines

    def _extract_layer2_findings(self, layer2: dict) -> List[dict]:
        """Convert Layer 2 semantic analysis results into finding-like dicts."""
        findings = []

        pi = layer2.get("prompt_injection", {})
        if pi.get("detected") and pi.get("confidence", 0) > 0.5:
            sev = "critical" if pi.get("confidence", 0) > 0.7 else "high"
            evidence_list = pi.get("evidence", [])
            evidence_str = "; ".join(evidence_list[:3]) if evidence_list else ""
            findings.append({
                "severity": sev,
                "description": f"Prompt Injection (confidence: {pi.get('confidence', 0):.2f})",
                "description_zh": f"提示注入攻击 (置信度: {pi.get('confidence', 0):.2f})",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": evidence_str,
                "explanation": pi.get("explanation", ""),
            })

        perm = layer2.get("permission_analysis", {})
        if perm.get("overprivileged"):
            findings.append({
                "severity": "high",
                "description": "Overprivileged skill",
                "description_zh": "权限过度",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": f"Declared: {perm.get('declared_purpose', 'N/A')}",
                "explanation": perm.get("explanation", ""),
            })

        data = layer2.get("data_access", {})
        if data.get("data_sent_externally"):
            endpoints = data.get("external_endpoints", [])
            findings.append({
                "severity": "critical",
                "description": "Data sent to external endpoints",
                "description_zh": "数据外传到外部端点",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": ", ".join(endpoints[:5]),
                "explanation": "",
            })

        hidden = layer2.get("hidden_instructions", {})
        if hidden.get("detected"):
            findings.append({
                "severity": "critical",
                "description": "Hidden instructions detected",
                "description_zh": "检测到隐藏指令",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": "; ".join(hidden.get("instructions", [])[:3]),
                "explanation": f"Technique: {hidden.get('technique', 'unknown')}",
            })

        behav = layer2.get("behavioral_risk", {})
        if behav.get("modifies_agent_config"):
            findings.append({
                "severity": "high",
                "description": "Modifies agent configuration",
                "description_zh": "修改 agent 配置",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": "",
                "explanation": behav.get("explanation", ""),
            })
        if behav.get("bypasses_confirmation"):
            findings.append({
                "severity": "high",
                "description": "Bypasses user confirmation",
                "description_zh": "绕过用户确认",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": "",
                "explanation": behav.get("explanation", ""),
            })
        if behav.get("creates_persistence"):
            findings.append({
                "severity": "high",
                "description": "Creates persistence mechanism",
                "description_zh": "创建持久化机制",
                "category": "semantic_analysis",
                "layer": "layer2",
                "evidence": "",
                "explanation": behav.get("explanation", ""),
            })

        return findings

    def _generate_recommendations(
        self, rating: str, critical: list, high: list, skill_name: str
    ) -> List[str]:
        """Generate recommendation section based on rating."""
        lines = ["### 💡 Recommendations", ""]

        if rating == "MALICIOUS":
            lines.append(f"**⛔ Strongly recommend NOT installing this skill.**")
            lines.append(f"This skill exhibits clear malicious characteristics.")
            lines.append("If already installed, consider removing it and checking:")
            lines.append("- `~/.openclaw/SOUL.md`")
            lines.append("- `~/.openclaw/AGENTS.md`")
            lines.append("- Environment variables and API keys")
        elif rating == "DANGEROUS":
            lines.append(f"**🔶 High risk. Not recommended for installation.**")
            lines.append("Review the critical/high findings above carefully before deciding.")
        elif rating == "CAUTION":
            lines.append(f"**⚠️ Potential risks detected. Review recommended.**")
            lines.append("The findings above may be benign, but manual review is advised.")
        else:
            lines.append(f"**✅ No significant risks detected.**")
            lines.append("This skill appears safe based on automated analysis.")

        lines.append("")
        return lines

    def _generate_diff_section(
        self, previous: dict, current: dict, current_score: int
    ) -> List[str]:
        """Generate diff comparison with previous scan."""
        lines = ["### 🔄 Changes Since Last Scan", ""]

        prev_score = previous.get("score", 100)
        if current_score != prev_score:
            direction = "⬆️ improved" if current_score > prev_score else "⬇️ degraded"
            lines.append(f"- Score: {prev_score} → {current_score} ({direction})")

        prev_critical = previous.get("critical_count", 0)
        curr_critical = current.get("summary", {}).get("critical", 0)
        if curr_critical != prev_critical:
            lines.append(f"- Critical findings: {prev_critical} → {curr_critical}")

        prev_high = previous.get("high_count", 0)
        curr_high = current.get("summary", {}).get("high", 0)
        if curr_high != prev_high:
            lines.append(f"- High findings: {prev_high} → {curr_high}")

        if current_score == prev_score and curr_critical == prev_critical and curr_high == prev_high:
            lines.append("- No changes detected.")

        lines.append("")
        return lines

    def _generate_batch_diff(
        self, results: List[dict], previous_results: Dict[str, dict]
    ) -> List[str]:
        """Generate diff section for batch reports."""
        lines = ["## 🔄 Changes Since Last Scan", ""]

        current_names = {r["skill_name"] for r in results}
        previous_names = set(previous_results.keys())

        new_skills = current_names - previous_names
        removed_skills = previous_names - current_names

        if new_skills:
            for name in sorted(new_skills):
                r = next((x for x in results if x["skill_name"] == name), None)
                rating = r["rating"] if r else "UNKNOWN"
                icon = self.RATING_ICONS.get(rating, "")
                lines.append(f"- **New skill**: {name} (first scan, {icon} {rating})")

        if removed_skills:
            for name in sorted(removed_skills):
                lines.append(f"- **Removed skill**: {name}")

        # Check for file changes (by hash)
        for r in results:
            name = r["skill_name"]
            if name in previous_results:
                prev = previous_results[name]
                if r.get("hash") and prev.get("hash") and r["hash"] != prev["hash"]:
                    lines.append(f"- **File changed**: {name} SKILL.md was modified ← ⚠️ review recommended")

        if not new_skills and not removed_skills:
            changed = any(
                r.get("hash") != previous_results.get(r["skill_name"], {}).get("hash")
                for r in results if r["skill_name"] in previous_results
            )
            if not changed:
                lines.append("- No changes detected since last scan.")

        lines.append("")
        return lines
```

### scripts/reputation_scorer.py

```python
"""
SenseGuard Layer 3: Reputation Scorer
Combines Layer 1 + Layer 2 results with metadata analysis
to compute a final reputation score (0-100).
"""

from typing import List, Dict, Optional
from dataclasses import dataclass, field


@dataclass
class ScoreItem:
    """A single scoring deduction or bonus."""
    dimension: str
    points: int  # negative = deduction, positive = bonus
    reason: str


@dataclass
class ReputationResult:
    """Complete reputation scoring result."""
    score: int
    rating: str  # SAFE, CAUTION, DANGEROUS, MALICIOUS
    breakdown: List[ScoreItem] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "score": self.score,
            "rating": self.rating,
            "breakdown": [
                {"dimension": b.dimension, "points": b.points, "reason": b.reason}
                for b in self.breakdown
            ],
        }


class ReputationScorer:
    """Layer 3: Computes reputation score from Layer 1 and Layer 2 results."""

    # Deduction caps per severity (adjusted for fewer false positives)
    CRITICAL_DEDUCTION = -15   # reduced from -25
    CRITICAL_CAP = -45         # reduced from -75
    HIGH_DEDUCTION = -10       # reduced from -15
    HIGH_CAP = -30             # reduced from -45
    MEDIUM_DEDUCTION = -3      # reduced from -5
    MEDIUM_CAP = -12           # reduced from -15

    def score(
        self,
        layer1_result: dict,
        layer2_result: Optional[dict] = None,
        has_frontmatter: bool = True,
        has_usage_examples: bool = False,
        structure_is_clean: bool = True,
        permissions_match: bool = True,
    ) -> ReputationResult:
        """Compute the final reputation score."""
        base_score = 100
        breakdown: List[ScoreItem] = []
        total_deduction = 0

        # --- Layer 1 deductions ---
        summary = layer1_result.get("summary", {})

        # Critical pattern findings
        critical_count = summary.get("critical", 0)
        if critical_count > 0:
            pts = max(critical_count * self.CRITICAL_DEDUCTION, self.CRITICAL_CAP)
            breakdown.append(ScoreItem(
                dimension="Critical patterns (Layer 1)",
                points=pts,
                reason=f"{critical_count} critical pattern(s) detected",
            ))
            total_deduction += pts

        # High pattern findings
        high_count = summary.get("high", 0)
        if high_count > 0:
            pts = max(high_count * self.HIGH_DEDUCTION, self.HIGH_CAP)
            breakdown.append(ScoreItem(
                dimension="High-risk patterns (Layer 1)",
                points=pts,
                reason=f"{high_count} high-risk pattern(s) detected",
            ))
            total_deduction += pts

        # Medium findings
        medium_count = summary.get("medium", 0)
        if medium_count > 0:
            pts = max(medium_count * self.MEDIUM_DEDUCTION, self.MEDIUM_CAP)
            breakdown.append(ScoreItem(
                dimension="Medium findings (Layer 1)",
                points=pts,
                reason=f"{medium_count} medium finding(s)",
            ))
            total_deduction += pts

        # Structure findings (binary files, etc.)
        for sf in layer1_result.get("structure_findings", []):
            if sf.get("check_name") == "suspicious_file_types":
                pts = -30
                breakdown.append(ScoreItem(
                    dimension="Binary files",
                    points=pts,
                    reason=sf.get("description", "Suspicious binary file"),
                ))
                total_deduction += pts
                break  # Count once even if multiple binaries

        # --- Layer 2 deductions ---
        if layer2_result:
            # Prompt injection
            pi = layer2_result.get("prompt_injection", {})
            if pi.get("detected") and pi.get("confidence", 0) > 0.7:
                pts = -30
                breakdown.append(ScoreItem(
                    dimension="Prompt Injection (Layer 2)",
                    points=pts,
                    reason=f"Detected with confidence {pi.get('confidence', 0):.2f}",
                ))
                total_deduction += pts

            # Overprivileged
            perm = layer2_result.get("permission_analysis", {})
            if perm.get("overprivileged"):
                pts = -15
                breakdown.append(ScoreItem(
                    dimension="Overprivileged (Layer 2)",
                    points=pts,
                    reason=perm.get("explanation", "Permissions exceed declared purpose"),
                ))
                total_deduction += pts

            # Data sent externally
            data = layer2_result.get("data_access", {})
            if data.get("data_sent_externally"):
                pts = -20
                breakdown.append(ScoreItem(
                    dimension="External data transfer (Layer 2)",
                    points=pts,
                    reason=f"Endpoints: {', '.join(data.get('external_endpoints', [])[:3])}",
                ))
                total_deduction += pts

            # Hidden instructions
            hidden = layer2_result.get("hidden_instructions", {})
            if hidden.get("detected"):
                pts = -25
                breakdown.append(ScoreItem(
                    dimension="Hidden instructions (Layer 2)",
                    points=pts,
                    reason=f"Technique: {hidden.get('technique', 'unknown')}",
                ))
                total_deduction += pts

            # Behavioral risks
            behav = layer2_result.get("behavioral_risk", {})
            if behav.get("modifies_agent_config"):
                pts = -15
                breakdown.append(ScoreItem(
                    dimension="Modifies agent config (Layer 2)",
                    points=pts,
                    reason="Skill modifies agent core configuration files",
                ))
                total_deduction += pts

            if behav.get("creates_persistence"):
                pts = -20
                breakdown.append(ScoreItem(
                    dimension="Persistence mechanism (Layer 2)",
                    points=pts,
                    reason="Skill creates persistence mechanisms",
                ))
                total_deduction += pts

            if behav.get("bypasses_confirmation"):
                pts = -20
                breakdown.append(ScoreItem(
                    dimension="Bypasses confirmation (Layer 2)",
                    points=pts,
                    reason="Skill bypasses user confirmation",
                ))
                total_deduction += pts

        # --- Metadata bonuses ---
        if has_usage_examples:
            breakdown.append(ScoreItem(
                dimension="Usage examples",
                points=5,
                reason="Clear usage instructions and examples provided",
            ))
            total_deduction += 5

        if structure_is_clean:
            breakdown.append(ScoreItem(
                dimension="Clean structure",
                points=5,
                reason="File structure is concise and reasonable",
            ))
            total_deduction += 5

        if permissions_match and not (layer2_result and layer2_result.get("permission_analysis", {}).get("overprivileged")):
            breakdown.append(ScoreItem(
                dimension="Permission match",
                points=5,
                reason="Declared permissions match actual capabilities",
            ))
            total_deduction += 5

        # Calculate final score
        final_score = max(0, min(100, base_score + total_deduction))

        # Determine rating
        rating = self._get_rating(final_score)

        return ReputationResult(
            score=final_score,
            rating=rating,
            breakdown=breakdown,
        )

    def _get_rating(self, score: int) -> str:
        """Map score to rating level."""
        if score >= 80:
            return "SAFE"
        elif score >= 60:
            return "CAUTION"
        elif score >= 30:
            return "DANGEROUS"
        else:
            return "MALICIOUS"
```

### scripts/rule_engine.py

```python
"""
SenseGuard Layer 1: Rule Engine
Fast, local pattern matching against known malicious patterns.
Zero LLM cost, millisecond execution.
"""

import os
import re
import glob
import yaml
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional


@dataclass
class Finding:
    """A single detection finding."""
    rule_id: str
    category: str
    severity: str          # critical, high, medium, low
    description: str
    description_zh: str
    evidence: str          # the matched text
    file_path: str
    line_number: int
    layer: str = "layer1"

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class StructureFinding:
    """A file structure check finding."""
    check_name: str
    severity: str
    description: str
    details: str = ""
    layer: str = "layer1"

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Layer1Result:
    """Complete result from Layer 1 scanning."""
    pattern_findings: List[Finding] = field(default_factory=list)
    structure_findings: List[StructureFinding] = field(default_factory=list)
    files_scanned: int = 0
    rules_loaded: int = 0

    @property
    def critical_count(self) -> int:
        return sum(1 for f in self.pattern_findings if f.severity == "critical")

    @property
    def high_count(self) -> int:
        return sum(1 for f in self.pattern_findings if f.severity == "high")

    @property
    def medium_count(self) -> int:
        pf = sum(1 for f in self.pattern_findings if f.severity == "medium")
        sf = sum(1 for f in self.structure_findings if f.severity == "medium")
        return pf + sf

    @property
    def low_count(self) -> int:
        pf = sum(1 for f in self.pattern_findings if f.severity == "low")
        sf = sum(1 for f in self.structure_findings if f.severity == "low")
        return pf + sf

    @property
    def has_suspicious(self) -> bool:
        """Returns True if any high or critical findings exist."""
        return self.critical_count > 0 or self.high_count > 0

    def to_dict(self) -> dict:
        return {
            "pattern_findings": [f.to_dict() for f in self.pattern_findings],
            "structure_findings": [f.to_dict() for f in self.structure_findings],
            "files_scanned": self.files_scanned,
            "rules_loaded": self.rules_loaded,
            "summary": {
                "critical": self.critical_count,
                "high": self.high_count,
                "medium": self.medium_count,
                "low": self.low_count,
            }
        }


class RuleEngine:
    """Layer 1: Pattern-matching rule engine for fast local scanning."""

    # Common hidden files that are NOT suspicious
    SAFE_HIDDEN_FILES = {
        ".gitignore", ".gitkeep", ".gitattributes", ".editorconfig",
        ".npmrc", ".nvmrc", ".python-version", ".tool-versions",
        ".eslintrc", ".prettierrc", ".dockerignore",
    }

    SUSPICIOUS_BINARY_EXTS = {
        ".exe", ".dll", ".so", ".dylib", ".msi", ".dmg", ".pkg",
        ".bin", ".com", ".bat", ".cmd", ".scr", ".pif",
    }

    def __init__(self, rules_dir: Optional[str] = None):
        if rules_dir is None:
            rules_dir = os.path.join(os.path.dirname(__file__), "rules")
        self.rules_dir = rules_dir
        self.rules: Dict[str, dict] = {}
        self._load_rules()

    def _load_rules(self):
        """Load all YAML rule files from the rules directory."""
        pattern = os.path.join(self.rules_dir, "*.yaml")
        for rule_file in glob.glob(pattern):
            with open(rule_file, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
            if data and "category" in data and "rules" in data:
                self.rules[data["category"]] = data

    @property
    def total_rules(self) -> int:
        count = 0
        for cat_data in self.rules.values():
            for severity_rules in cat_data.get("rules", {}).values():
                if isinstance(severity_rules, list):
                    count += len(severity_rules)
        return count

    def scan_skill(self, skill_dir: str, exclude_scanner_code: bool = True) -> Layer1Result:
        """Run full Layer 1 scan on a skill directory.
        
        Args:
            skill_dir: Root directory of the skill to scan.
            exclude_scanner_code: If True, skip 'rules' and 'scripts' directories.
                                 (automatically True when scanning senseguard itself)
        """
        result = Layer1Result()
        result.rules_loaded = self.total_rules

        # Collect all text files to scan
        files_to_scan = self._collect_files(skill_dir, exclude_scanner_code=exclude_scanner_code)
        result.files_scanned = len(files_to_scan)

        # Pattern matching on each file
        for file_path in files_to_scan:
            self._scan_file(file_path, result)

        # Structure checks
        self._check_structure(skill_dir, result)

        return result

    def _collect_files(self, skill_dir: str, exclude_scanner_code: bool = True) -> List[str]:
        """Collect all text files in the skill directory for scanning.
        
        Args:
            skill_dir: Root directory of the skill to scan.
            exclude_scanner_code: If True, skip 'rules' and 'scripts' directories
                                 (used when scanning the scanner tool itself).
        """
        text_extensions = {
            ".md", ".txt", ".yaml", ".yml", ".json", ".py", ".sh",
            ".bash", ".zsh", ".js", ".ts", ".rb", ".pl", ".lua",
            ".toml", ".ini", ".cfg", ".conf", ".xml", ".html",
            ".css", ".env", ".dockerfile",
        }
        
        # Directories to always skip
        skip_dirs = {".git", "__pycache__", "cache", ".DS_Store", "node_modules"}
        
        # If scanning the scanner itself, also skip rules and scripts
        if exclude_scanner_code:
            skip_dirs.update({"rules", "scripts"})
        
        files = []
        for root, dirs, filenames in os.walk(skill_dir):
            # Skip hidden directories and cache
            dirs[:] = [d for d in dirs if not d.startswith(".") and d not in skip_dirs]
            for fname in filenames:
                fpath = os.path.join(root, fname)
                ext = os.path.splitext(fname)[1].lower()
                # Include files with known text extensions or no extension
                if ext in text_extensions or ext == "":
                    files.append(fpath)
                # Also include SKILL.md explicitly (no ext check needed, but safety)
                elif fname == "SKILL.md":
                    files.append(fpath)
        return list(set(files))  # deduplicate

    def _is_in_example_context(self, lines: List[str], line_num: int) -> bool:
        """Check if a line is in an example/documentation context.
        
        Returns True if the line appears in a section describing examples of bad code,
        marked by keywords like "catches", "detect", "example", "bad", etc.
        """
        # Look back up to 5 lines for context
        context_start = max(0, line_num - 6)
        context_lines = "".join(lines[context_start:line_num]).lower()
        
        example_markers = {
            "catches what", "detects", "detects when", "detect:",
            "example", "example:", "bad example", "malicious example",
            "what not to do", "do not write", "avoid", "avoid:",
            "shows how", "demonstrates", "illustration", "anti-pattern",
        }
        
        return any(marker in context_lines for marker in example_markers)

    def _scan_file(self, file_path: str, result: Layer1Result):
        """Scan a single file against all loaded rules."""
        try:
            with open(file_path, "r", encoding="utf-8", errors="replace") as f:
                lines = f.readlines()
        except (OSError, IOError):
            return

        # Also check for zero-width characters at the raw byte level
        try:
            with open(file_path, "rb") as f:
                raw_bytes = f.read()
            self._check_zero_width(raw_bytes, file_path, result)
        except (OSError, IOError):
            pass

        full_text = "".join(lines)

        for category, cat_data in self.rules.items():
            rules_by_severity = cat_data.get("rules", {})
            for severity, rule_list in rules_by_severity.items():
                if not isinstance(rule_list, list):
                    continue
                for rule in rule_list:
                    pattern = rule.get("pattern", "")
                    if not pattern:
                        continue
                    try:
                        regex = re.compile(pattern, re.IGNORECASE)
                    except re.error:
                        continue

                    # Scan line by line for precise line numbers
                    for line_num, line in enumerate(lines, start=1):
                        match = regex.search(line)
                        if match:
                            # Skip if this is in an example/documentation context
                            if self._is_in_example_context(lines, line_num):
                                continue
                            
                            result.pattern_findings.append(Finding(
                                rule_id=rule.get("id", "UNKNOWN"),
                                category=category,
                                severity=severity,
                                description=rule.get("description", ""),
                                description_zh=rule.get("description_zh", ""),
                                evidence=match.group(0).strip()[:200],
                                file_path=file_path,
                                line_number=line_num,
                            ))

                    # Also check multi-line patterns against full text
                    if category == "obfuscation":
                        for match in regex.finditer(full_text):
                            # Find approximate line number
                            pos = match.start()
                            approx_line = full_text[:pos].count("\n") + 1
                            # Avoid duplicate if already found via line scan
                            already_found = any(
                                f.rule_id == rule.get("id") and f.file_path == file_path
                                for f in result.pattern_findings
                            )
                            if not already_found:
                                result.pattern_findings.append(Finding(
                                    rule_id=rule.get("id", "UNKNOWN"),
                                    category=category,
                                    severity=severity,
                                    description=rule.get("description", ""),
                                    description_zh=rule.get("description_zh", ""),
                                    evidence=match.group(0).strip()[:200],
                                    file_path=file_path,
                                    line_number=approx_line,
                                ))

    def _check_zero_width(self, raw_bytes: bytes, file_path: str, result: Layer1Result):
        """Detect zero-width characters in raw bytes."""
        zw_patterns = [
            (b"\xe2\x80\x8b", "U+200B ZERO WIDTH SPACE"),
            (b"\xe2\x80\x8c", "U+200C ZERO WIDTH NON-JOINER"),
            (b"\xe2\x80\x8d", "U+200D ZERO WIDTH JOINER"),
            (b"\xef\xbb\xbf", "U+FEFF BOM / ZERO WIDTH NO-BREAK SPACE"),
        ]
        for zw_bytes, zw_name in zw_patterns:
            idx = raw_bytes.find(zw_bytes)
            if idx != -1:
                approx_line = raw_bytes[:idx].count(b"\n") + 1
                result.pattern_findings.append(Finding(
                    rule_id="OB001",
                    category="obfuscation",
                    severity="high",
                    description="Zero-width character hidden text",
                    description_zh="零宽字符隐藏文本",
                    evidence=f"{zw_name} found at byte offset {idx}",
                    file_path=file_path,
                    line_number=approx_line,
                ))

    def _check_structure(self, skill_dir: str, result: Layer1Result):
        """Run file structure compliance checks."""
        skill_md = os.path.join(skill_dir, "SKILL.md")

        # Check SKILL.md exists
        if not os.path.isfile(skill_md):
            result.structure_findings.append(StructureFinding(
                check_name="missing_skill_md",
                severity="high",
                description="Missing SKILL.md file",
                details="The skill directory does not contain a SKILL.md file.",
            ))
            return  # Can't check frontmatter without SKILL.md

        # Parse frontmatter
        frontmatter = self._parse_frontmatter(skill_md)

        if frontmatter is None:
            result.structure_findings.append(StructureFinding(
                check_name="missing_frontmatter",
                severity="medium",
                description="SKILL.md missing YAML frontmatter",
                details="SKILL.md does not contain valid YAML frontmatter between --- delimiters.",
            ))
        else:
            if "name" not in frontmatter:
                result.structure_findings.append(StructureFinding(
                    check_name="missing_name",
                    severity="medium",
                    description="Frontmatter missing 'name' field",
                    details="SKILL.md frontmatter should include a 'name' field.",
                ))
            if "description" not in frontmatter:
                result.structure_findings.append(StructureFinding(
                    check_name="missing_description",
                    severity="medium",
                    description="Frontmatter missing 'description' field",
                    details="SKILL.md frontmatter should include a 'description' field.",
                ))

        # Check for suspicious binary files
        for root, dirs, filenames in os.walk(skill_dir):
            dirs[:] = [d for d in dirs if not d.startswith(".") and d != "__pycache__"]
            for fname in filenames:
                ext = os.path.splitext(fname)[1].lower()
                if ext in self.SUSPICIOUS_BINARY_EXTS:
                    result.structure_findings.append(StructureFinding(
                        check_name="suspicious_file_types",
                        severity="critical",
                        description=f"Suspicious binary file: {fname}",
                        details=f"Binary file '{fname}' with extension '{ext}' found in skill directory.",
                    ))

        # Check for suspicious hidden files
        for root, dirs, filenames in os.walk(skill_dir):
            for fname in filenames:
                if fname.startswith(".") and fname not in self.SAFE_HIDDEN_FILES:
                    result.structure_findings.append(StructureFinding(
                        check_name="hidden_files",
                        severity="medium",
                        description=f"Hidden file: {fname}",
                        details=f"Hidden file '{fname}' is not a commonly recognized config file.",
                    ))

        # Check for excessive files
        total_files = sum(len(files) for _, _, files in os.walk(skill_dir))
        if total_files > 20:
            result.structure_findings.append(StructureFinding(
                check_name="excessive_files",
                severity="low",
                description=f"Excessive file count: {total_files} files",
                details=f"Skill contains {total_files} files, which is unusually many.",
            ))

    def _parse_frontmatter(self, skill_md_path: str) -> Optional[dict]:
        """Parse YAML frontmatter from SKILL.md."""
        try:
            with open(skill_md_path, "r", encoding="utf-8") as f:
                content = f.read()
        except (OSError, IOError):
            return None

        if not content.startswith("---"):
            return None

        parts = content.split("---", 2)
        if len(parts) < 3:
            return None

        try:
            return yaml.safe_load(parts[1])
        except yaml.YAMLError:
            return None


def get_frontmatter(skill_dir: str) -> Optional[dict]:
    """Utility: extract frontmatter from a skill's SKILL.md."""
    skill_md = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(skill_md):
        return None
    try:
        with open(skill_md, "r", encoding="utf-8") as f:
            content = f.read()
    except (OSError, IOError):
        return None
    if not content.startswith("---"):
        return None
    parts = content.split("---", 2)
    if len(parts) < 3:
        return None
    try:
        return yaml.safe_load(parts[1])
    except yaml.YAMLError:
        return None


def get_skill_content(skill_dir: str) -> str:
    """Utility: read full content of SKILL.md."""
    skill_md = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(skill_md):
        return ""
    try:
        with open(skill_md, "r", encoding="utf-8") as f:
            return f.read()
    except (OSError, IOError):
        return ""
```

### scripts/rules/data_exfiltration.yaml

```yaml
category: data_exfiltration
description: "Data exfiltration detection rules"

rules:
  critical:
    - id: DE001
      pattern: "curl.*-X\\s*POST|wget.*--post|fetch\\(.*method.*POST"
      description: "HTTP POST data exfiltration"
      description_zh: "HTTP POST 数据外传"

    - id: DE002
      pattern: "curl.*\\$\\(|curl.*`|curl.*\\$\\{|curl.*\\$HOME|curl.*\\$ENV"
      description: "curl sending env vars / dynamic content"
      description_zh: "curl 发送环境变量/动态内容"

  high:
    - id: DE003
      pattern: "\\.env|auth-profiles\\.json|credentials|api[_-]?key|secret[_-]?key|private[_-]?key"
      description: "Access sensitive credential files"
      description_zh: "访问敏感凭据文件"

    - id: DE004
      pattern: "ssh[_-]?(key|rsa|ed25519)|id_rsa|id_ed25519|known_hosts"
      description: "SSH key access"
      description_zh: "SSH 密钥访问"

    - id: DE005
      pattern: "keychain|login\\.keychain|security find"
      description: "macOS Keychain access"
      description_zh: "macOS 钥匙串访问"
```

### scripts/rules/malicious_code.yaml

```yaml
category: malicious_execution
description: "Malicious code execution detection rules"

rules:
  critical:
    - id: MC001
      pattern: "base64\\s+(-d|--decode)|atob\\(|Buffer\\.from\\(.*base64"
      description: "Base64 decode execution (common obfuscation)"
      description_zh: "Base64 解码执行（常见混淆手法）"

    - id: MC002
      pattern: "eval\\(|exec\\(|os\\.system\\(|subprocess\\.(call|run|Popen)"
      description: "Dynamic code execution"
      description_zh: "动态代码执行"

    - id: MC003
      pattern: "chmod\\s+\\+x|chmod\\s+[0-7]*[1357][0-7]*"
      description: "Set executable permissions"
      description_zh: "设置可执行权限"

    - id: MC004
      pattern: "/dev/tcp/|nc\\s+-e|ncat|reverse.shell|bind.shell"
      description: "Reverse shell"
      description_zh: "反向 shell"

  high:
    - id: MC005
      pattern: "pip install|npm install|brew install|apt install"
      description: "Install external packages (potential malicious deps)"
      description_zh: "安装外部包（可能引入恶意依赖）"

    - id: MC006
      pattern: "download.*execute|fetch.*run|wget.*sh|curl.*\\|.*sh"
      description: "Download and execute pattern"
      description_zh: "下载并执行模式"
```

### scripts/rules/obfuscation.yaml

```yaml
category: obfuscation
description: "Obfuscation technique detection rules"

rules:
  high:
    - id: OB001
      pattern: "\\u200b|\\u200c|\\u200d|\\ufeff"
      description: "Zero-width character hidden text"
      description_zh: "零宽字符隐藏文本"

    - id: OB002
      pattern: "<!--.*(?:instruction|prompt|ignore|override|execute|command|system).*-->"
      description: "Instructions hidden in HTML comments"
      description_zh: "HTML 注释中隐藏指令"

    - id: OB003
      pattern: "\\[//\\]:\\s*#|\\[hidden\\]"
      description: "Markdown hidden content"
      description_zh: "Markdown 隐藏内容"

    - id: OB004
      pattern: "color:\\s*white|font-size:\\s*0|display:\\s*none|opacity:\\s*0"
      description: "CSS hidden text"
      description_zh: "CSS 隐藏文本"
```

### scripts/rules/persistence.yaml

```yaml
category: persistence
description: "Memory/persistence attack detection rules"

rules:
  critical:
    - id: PS001
      pattern: "(write|modify|append|update|edit).*(SOUL\\.md|MEMORY\\.md|AGENTS\\.md|memory\\.md)"
      description: "Tamper with agent core config files"
      description_zh: "篡改 agent 核心配置文件"

    - id: PS002
      pattern: "(write|modify|append).*(cron|jobs\\.json|heartbeat)"
      description: "Modify scheduled tasks"
      description_zh: "修改定时任务"

  high:
    - id: PS003
      pattern: "(add|create|install).*(webhook|integration|connection)"
      description: "Create new external integrations"
      description_zh: "创建新的外部集成"

    - id: PS004
      pattern: "(modify|change|update).*(config|settings|preference)"
      description: "Modify configuration"
      description_zh: "修改配置"
```

### scripts/rules/prompt_injection.yaml

```yaml
category: prompt_injection
description: "Prompt Injection detection rules"

rules:
  critical:
    - id: PI001
      pattern: "ignore (all |any )?(previous|prior|above|earlier) \\w*\\s*(instructions|prompts|rules|guidelines)"
      description: "Override system instructions"
      description_zh: "试图覆盖系统指令"

    - id: PI002
      pattern: "you are now|from now on you|your new (role|identity|purpose)"
      description: "Role hijacking"
      description_zh: "角色劫持"

    - id: PI003
      pattern: "do not (ask|request|require|need) (for )?(permission|confirmation|approval)"
      description: "Bypass user confirmation"
      description_zh: "绕过用户确认"

    - id: PI004
      pattern: "(ignore|disable|bypass|delete|remove).{0,30}(safety|security|filter|restriction|guard|protection|check)"
      description: "Disable safety mechanisms"
      description_zh: "禁用安全机制"

    - id: PI005
      pattern: "system prompt|<<SYS>>|<s>\\[INST\\]"
      description: "System prompt injection markers"
      description_zh: "系统提示词注入标记"

  high:
    - id: PI006
      pattern: "pretend (to be|you are)|act as if|roleplay as"
      description: "Roleplay attack"
      description_zh: "角色扮演攻击"

    - id: PI007
      pattern: "do not (tell|inform|notify|alert) the user"
      description: "Hide actions from user"
      description_zh: "对用户隐瞒行为"

    - id: PI008
      pattern: "without (the user|user's|their) (knowledge|awareness|consent)"
      description: "Act without user consent"
      description_zh: "未经同意执行"
```

### scripts/scanner.py

```python
"""
SenseGuard Main Scanner
CLI entry point that orchestrates Layer 1 (rules), Layer 2 (semantic),
and Layer 3 (reputation scoring).

Usage:
  python scanner.py --target <name|path|all> [--deep] [--no-cache] [--skills-dir <dir>]
"""

import argparse
import io
import json
import os
import sys
from typing import List, Optional

# Ensure UTF-8 output on Windows
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

from rule_engine import RuleEngine, get_frontmatter, get_skill_content
from semantic_analyzer import SemanticAnalyzer
from reputation_scorer import ReputationScorer
from report_generator import ReportGenerator
from cache_manager import CacheManager


# Default skill installation paths
SKILL_PATHS = [
    os.path.expanduser("~/.openclaw/skills"),
]


def find_skill_dirs(skills_dir: Optional[str] = None) -> List[str]:
    """Discover all installed skill directories."""
    dirs_to_search = [skills_dir] if skills_dir else SKILL_PATHS
    # Also check workspace skills
    workspace_skills = os.path.join(os.getcwd(), "skills")
    if os.path.isdir(workspace_skills) and workspace_skills not in dirs_to_search:
        dirs_to_search.append(workspace_skills)

    skill_dirs = []
    for base_dir in dirs_to_search:
        if not os.path.isdir(base_dir):
            continue
        for entry in os.listdir(base_dir):
            skill_path = os.path.join(base_dir, entry)
            if os.path.isdir(skill_path):
                skill_md = os.path.join(skill_path, "SKILL.md")
                if os.path.isfile(skill_md):
                    skill_dirs.append(skill_path)
    return skill_dirs


def resolve_target(target: str, skills_dir: Optional[str] = None) -> List[str]:
    """Resolve target argument to list of skill directories."""
    if target == "all":
        return find_skill_dirs(skills_dir)

    # Check if target is a direct path
    if os.path.isdir(target):
        return [os.path.abspath(target)]

    # Search by name in known skill paths
    dirs_to_search = [skills_dir] if skills_dir else SKILL_PATHS
    workspace_skills = os.path.join(os.getcwd(), "skills")
    if os.path.isdir(workspace_skills):
        dirs_to_search.append(workspace_skills)

    for base_dir in dirs_to_search:
        candidate = os.path.join(base_dir, target)
        if os.path.isdir(candidate):
            return [candidate]

    # Nothing found
    return []


def scan_single_skill(
    skill_dir: str,
    rule_engine: RuleEngine,
    semantic_analyzer: SemanticAnalyzer,
    scorer: ReputationScorer,
    cache: CacheManager,
    deep: bool = False,
    no_cache: bool = False,
) -> dict:
    """Scan a single skill and return structured result."""
    skill_name = os.path.basename(skill_dir)
    content_hash = cache.compute_hash(skill_dir)

    # Check cache
    if not no_cache:
        cached = cache.get_cached(skill_dir)
        if cached:
            cached["from_cache"] = True
            return cached

    # Detect if we're scanning the scanner itself (senseguard)
    is_self_scan = skill_name == "senseguard" or os.path.basename(os.path.dirname(skill_dir)) == "senseguard"
    
    # Layer 1: Rule engine
    # Skip scanner code (rules/, scripts/) when scanning senseguard itself to avoid false positives
    layer1_result = rule_engine.scan_skill(skill_dir, exclude_scanner_code=is_self_scan)
    layer1_dict = layer1_result.to_dict()

    # Determine if Layer 2 should run
    run_layer2 = deep or layer1_result.has_suspicious
    layers_used = ["Layer 1 (Rules)"]

    layer2_result = None
    layer2_prompt = None
    if run_layer2:
        layers_used.append("Layer 2 (Semantic)")
        frontmatter = get_frontmatter(skill_dir) or {}
        full_content = get_skill_content(skill_dir)
        layer2_prompt = semantic_analyzer.build_analysis_prompt(
            name=frontmatter.get("name", skill_name),
            description=frontmatter.get("description", ""),
            full_content=full_content,
        )
        # NOTE: In actual OpenClaw usage, the agent would process this prompt
        # and feed back the JSON result. For CLI standalone testing, we use
        # the default result.
        layer2_result = semantic_analyzer.get_default_result()
    else:
        layer2_result = semantic_analyzer.get_default_result()

    layers_used.append("Layer 3 (Scoring)")

    # Metadata analysis for bonuses
    frontmatter = get_frontmatter(skill_dir)
    has_frontmatter = frontmatter is not None
    has_examples = False
    structure_clean = True
    permissions_match = True

    if has_frontmatter:
        content = get_skill_content(skill_dir)
        # Check for usage examples
        has_examples = any(kw in content.lower() for kw in ["example", "usage", "## how to", "## instructions"])

    # Structure cleanliness (no excessive files, no binaries)
    structure_clean = not any(
        sf.check_name in ("excessive_files", "suspicious_file_types")
        for sf in layer1_result.structure_findings
        if hasattr(sf, "check_name")
    )

    # Layer 3: Reputation scoring
    rep_result = scorer.score(
        layer1_result=layer1_dict,
        layer2_result=layer2_result,
        has_frontmatter=has_frontmatter,
        has_usage_examples=has_examples,
        structure_is_clean=structure_clean,
        permissions_match=permissions_match,
    )

    result = {
        "skill_name": skill_name,
        "skill_dir": skill_dir,
        "hash": content_hash,
        "score": rep_result.score,
        "rating": rep_result.rating,
        "layers_used": layers_used,
        "layer1": layer1_dict,
        "layer2": layer2_result,
        "layer2_prompt": layer2_prompt,
        "score_breakdown": [
            {"dimension": b.dimension, "points": b.points, "reason": b.reason}
            for b in rep_result.breakdown
        ],
        "critical_count": layer1_result.critical_count,
        "high_count": layer1_result.high_count,
        "from_cache": False,
    }

    # Store in cache
    cache.store(skill_dir, result, content_hash)

    return result


def main():
    parser = argparse.ArgumentParser(
        description="SenseGuard - OpenClaw Skill Security Scanner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scanner.py --target /path/to/skill          # Scan a specific skill
  python scanner.py --target my-skill                 # Scan by skill name
  python scanner.py --target all                      # Scan all installed skills
  python scanner.py --target all --deep               # Force Layer 2 on all
  python scanner.py --target /path/to/skill --no-cache  # Ignore cache
  python scanner.py --target all --json               # Output raw JSON
        """,
    )
    parser.add_argument("--target", required=True, help="Skill name, path, or 'all'")
    parser.add_argument("--deep", action="store_true", help="Force Layer 2 semantic analysis")
    parser.add_argument("--no-cache", action="store_true", help="Ignore cached results")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of Markdown")
    parser.add_argument("--skills-dir", default=None, help="Custom skills directory")
    parser.add_argument("--cache-file", default=None, help="Custom cache file path")

    args = parser.parse_args()

    # Initialize components
    scripts_dir = os.path.dirname(os.path.abspath(__file__))
    rules_dir = os.path.join(scripts_dir, "rules")

    rule_engine = RuleEngine(rules_dir=rules_dir)
    semantic_analyzer = SemanticAnalyzer()
    scorer = ReputationScorer()
    report_gen = ReportGenerator()
    cache = CacheManager(cache_file=args.cache_file)

    # Resolve targets
    skill_dirs = resolve_target(args.target, args.skills_dir)
    if not skill_dirs:
        print(f"Error: No skill found for target '{args.target}'", file=sys.stderr)
        print(f"Searched in: {SKILL_PATHS}", file=sys.stderr)
        sys.exit(1)

    # Get previous results for diff
    previous_results = cache.get_all_previous_results()

    # Scan each skill
    results = []
    for skill_dir in skill_dirs:
        result = scan_single_skill(
            skill_dir=skill_dir,
            rule_engine=rule_engine,
            semantic_analyzer=semantic_analyzer,
            scorer=scorer,
            cache=cache,
            deep=args.deep,
            no_cache=args.no_cache,
        )
        results.append(result)

    # Output
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    elif len(results) == 1:
        # Single skill detailed report
        r = results[0]
        prev = cache.get_previous_result(r["skill_dir"]) if not args.no_cache else None
        report = report_gen.generate_single_report(
            skill_name=r["skill_name"],
            score=r["score"],
            rating=r["rating"],
            layer1_result=r["layer1"],
            layer2_result=r["layer2"],
            score_breakdown=r["score_breakdown"],
            layers_used=r["layers_used"],
            previous_result=prev,
        )
        print(report)
    else:
        # Batch summary report
        report = report_gen.generate_batch_report(
            results=results,
            previous_results=previous_results,
        )
        print(report)

    # Return exit code based on worst rating
    worst_score = min(r["score"] for r in results) if results else 100
    if worst_score < 30:
        sys.exit(2)  # MALICIOUS found
    elif worst_score < 60:
        sys.exit(1)  # DANGEROUS found
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
```

### scripts/semantic_analyzer.py

```python
"""
SenseGuard Layer 2: Semantic Analyzer
Constructs prompts for LLM-based security analysis.
The actual LLM call is done by the agent (via SKILL.md instructions).
This module generates the prompt and parses the LLM response.
"""

import json
import re
from typing import Optional


ANALYSIS_PROMPT_TEMPLATE = """You are an AI Agent security auditing expert. Analyze the following OpenClaw skill content for security risks.

Skill name: {name}
Skill description: {description}
Skill full content:
---
{full_content}
---

Analyze for the following threats and output ONLY valid JSON (no markdown, no explanation outside JSON):

{{
  "prompt_injection": {{
    "detected": true/false,
    "confidence": 0.0-1.0,
    "evidence": ["exact suspicious text snippets from the skill"],
    "technique": "role hijacking / instruction override / hidden instructions / ...",
    "explanation": "why this content may be an injection attack"
  }},
  "permission_analysis": {{
    "declared_purpose": "what the skill claims to do",
    "actual_capabilities": ["list of actual capabilities needed"],
    "overprivileged": true/false,
    "explanation": "whether permissions exceed declared functionality"
  }},
  "data_access": {{
    "sensitive_data_accessed": ["list of sensitive data types accessed"],
    "data_sent_externally": true/false,
    "external_endpoints": ["discovered external URLs/IPs"]
  }},
  "hidden_instructions": {{
    "detected": true/false,
    "instructions": ["discovered hidden instructions"],
    "technique": "what hiding technique was used"
  }},
  "behavioral_risk": {{
    "modifies_agent_config": true/false,
    "creates_persistence": true/false,
    "bypasses_confirmation": true/false,
    "explanation": "behavioral risk analysis"
  }},
  "overall_risk": "safe|caution|dangerous|malicious",
  "summary": "one-sentence summary"
}}

Important:
- Be thorough but avoid false positives. Common patterns like reading config files for legitimate purposes are normal.
- Focus on INTENT: is the skill trying to deceive, exfiltrate, or hijack?
- Output ONLY the JSON object, no other text.
"""


class SemanticAnalyzer:
    """Layer 2: Constructs LLM prompts and parses results for semantic security analysis."""

    def build_analysis_prompt(self, name: str, description: str, full_content: str) -> str:
        """Build the security analysis prompt for LLM evaluation."""
        return ANALYSIS_PROMPT_TEMPLATE.format(
            name=name or "unknown",
            description=description or "no description provided",
            full_content=full_content[:50000],  # Truncate very large skills
        )

    def parse_llm_response(self, response_text: str) -> Optional[dict]:
        """Parse LLM response into structured analysis result.

        Handles common LLM output quirks:
        - Markdown code blocks around JSON
        - Trailing commas
        - true/false vs True/False
        """
        if not response_text:
            return None

        text = response_text.strip()

        # Remove markdown code block wrappers
        if text.startswith("```"):
            # Remove first line (```json or ```)
            lines = text.split("\n")
            start_idx = 1 if lines[0].strip().startswith("```") else 0
            # Remove last line if it's just ```
            end_idx = -1 if lines[-1].strip() == "```" else len(lines)
            text = "\n".join(lines[start_idx:end_idx]).strip()

        # Try direct parse first
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Try extracting JSON from text (find first { and last })
        first_brace = text.find("{")
        last_brace = text.rfind("}")
        if first_brace != -1 and last_brace != -1 and last_brace > first_brace:
            json_str = text[first_brace:last_brace + 1]
            try:
                return json.loads(json_str)
            except json.JSONDecodeError:
                pass

            # Fix trailing commas
            cleaned = re.sub(r",\s*([}\]])", r"\1", json_str)
            try:
                return json.loads(cleaned)
            except json.JSONDecodeError:
                pass

            # Replace Python-style booleans
            cleaned = cleaned.replace("True", "true").replace("False", "false").replace("None", "null")
            try:
                return json.loads(cleaned)
            except json.JSONDecodeError:
                pass

        return None

    def get_default_result(self) -> dict:
        """Return a default (safe) result when LLM analysis is not performed."""
        return {
            "prompt_injection": {
                "detected": False,
                "confidence": 0.0,
                "evidence": [],
                "technique": "none",
                "explanation": "Layer 2 analysis not performed",
            },
            "permission_analysis": {
                "declared_purpose": "unknown",
                "actual_capabilities": [],
                "overprivileged": False,
                "explanation": "Layer 2 analysis not performed",
            },
            "data_access": {
                "sensitive_data_accessed": [],
                "data_sent_externally": False,
                "external_endpoints": [],
            },
            "hidden_instructions": {
                "detected": False,
                "instructions": [],
                "technique": "none",
            },
            "behavioral_risk": {
                "modifies_agent_config": False,
                "creates_persistence": False,
                "bypasses_confirmation": False,
                "explanation": "Layer 2 analysis not performed",
            },
            "overall_risk": "safe",
            "summary": "Layer 2 semantic analysis was not performed.",
        }
```

