---
name: arxiv-batch-reporter
description: "Build the final collection report in two steps: model writes a report template, then script injects each paper's Brief Conclusion and abs URL from summary.md by arXiv-id placeholders."
---

# ArXiv Batch Reporter

Use this skill after per-paper `summary.md` files exist.

## Core Principle

The model writes report structure; scripts inject per-paper conclusion text.

## Constraint

- Per-paper text in final report must come directly from each paper's `summary.md` section `## 10. Brief Conclusion`.
- Do not paraphrase or manually rewrite this per-paper conclusion text in final report.

## Commands

Step 1: build model context bundle.

```bash
python3 scripts/collect_summaries_bundle.py \
  --base-dir /path/to/run-dir \
  --language English
```

Step 2: model writes `collection_report_template.md` under `base-dir` using placeholder lines for papers.

Step 3: render final report from template.

```bash
python3 scripts/render_collection_report.py \
  --base-dir /path/to/run-dir \
  --template-file collection_report_template.md \
  --output-file collection_report.md \
  --language English
```

## Language Parameter

- `--language` controls scaffold/inserted-label language.
- Set this parameter manually for each run.
- Default is `English` when omitted.
- Chinese aliases supported: `Chinese`, `zh`, `zh-cn`, `中文`.
- When non-English is selected (for example Chinese), generated labels/prompts are localized.

## Placeholder Syntax in Template

In each paper leaf entry, add one placeholder line containing arXiv id.

Only supported syntax (standalone line):

```text
{{ARXIV_BRIEF:2602.12276}}
```

`render_collection_report.py` replaces that one placeholder line with:

- brief conclusion text extracted from summary section 10
- generated abs URL: `https://arxiv.org/abs/<arxiv_id>`

Fallback rule: if section 10 heading is missing, use content under the last `##` heading.

## Output

- `<base-dir>/summaries_bundle.md`
- `<base-dir>/collection_report_template.md` (model-authored)
- `<base-dir>/collection_report.md` (rendered final output)

Use `references/report-format.md` for the expected report structure.
Use `references/report-example-lean4-en.md`, `references/report-example-llm-math-en.md`, and `references/report-example-multimodal-en.md` for tree-structure examples with lint-friendly spacing.

## Related Skills

This skill is a sub-skill of `arxiv-summarizer-orchestrator`.

It is intended to run after:

1. `arxiv-search-collector` (selected paper directories + metadata)
2. `arxiv-paper-processor` (per-paper `summary.md`)

This skill consumes the summary outputs from Step 2 and should be used together with Steps 1 and 2 to produce the final collection report.

## [Additional Markdown]

### references/report-example-lean4-en.md

# ArXiv Collection Report Template (Example, English)

## Unified Overview

- Topic: LLM applications in Lean 4 formalization
- Selected Time Range: 2026-01-14 to 2026-02-13
- Target Paper Count Range: 5-10
- Actual Paper Count: 6
- Base Directory: `/path/to/run-dir`

## Hierarchical Classification (Tree-like)

### 1. Formalization Infrastructure

#### 1.1 Proof Certificate Integration

- Paper Title: PBLean: Pseudo-Boolean Proof Certificates for Lean 4
  {{ARXIV_BRIEF:2602.08692}}

#### 1.2 Verified Toolchain Components

- Paper Title: Example Paper B
  {{ARXIV_BRIEF:2602.10001}}

### 2. Benchmark and Evaluation

#### 2.1 Constructive Reasoning Benchmarks

- Paper Title: Construction-Verification: A Benchmark for Applied Mathematics in Lean 4
  {{ARXIV_BRIEF:2602.01291}}

#### 2.2 End-to-End Workflow Evaluation

- Paper Title: Example Paper C
  {{ARXIV_BRIEF:2602.10002}}

### 3. Agentic and Pipeline Systems

#### 3.1 Retrieval-Reasoning Pipelines

- Paper Title: Example Paper D
  {{ARXIV_BRIEF:2602.10003}}

#### 3.2 Tool-Use Orchestration

- Paper Title: Example Paper E
  {{ARXIV_BRIEF:2602.10004}}

## Concise Overall Synthesis

The collected papers are complementary across three layers: formal infrastructure, evaluation methodology, and agentic workflow implementation. Infrastructure papers strengthen trust and proof reuse inside Lean 4, while benchmark papers expose realistic capability gaps in constructive tasks. Pipeline-oriented papers focus on system composition and orchestration quality. Together, they indicate that practical Lean 4 + LLM progress depends on balanced improvements in theorem infrastructure, benchmark design, and end-to-end pipeline engineering.

### references/report-example-llm-math-en.md

# ArXiv Collection Report Template (Example, LLM for Math)

## Unified Overview

- Topic: LLM for mathematical reasoning and theorem discovery
- Selected Time Range: 2026-01-01 to 2026-02-01
- Target Paper Count Range: 10-20
- Actual Paper Count: 12
- Base Directory: `/path/to/llm-math-run-dir`

## Hierarchical Classification (Tree-like)

### 1. Symbolic-Neural Reasoning Foundations

#### 1.1 Formal Proof Interaction

- Paper Title: Example LLM-Math Paper A
  {{ARXIV_BRIEF:2601.10001}}

- Paper Title: Example LLM-Math Paper B
  {{ARXIV_BRIEF:2601.10002}}

#### 1.2 Theorem Search and Conjecture Generation

- Paper Title: Example LLM-Math Paper C
  {{ARXIV_BRIEF:2601.10003}}

### 2. Data and Benchmark Design

#### 2.1 Proof-Centric Benchmarks

- Paper Title: Example LLM-Math Paper D
  {{ARXIV_BRIEF:2601.10004}}

- Paper Title: Example LLM-Math Paper E
  {{ARXIV_BRIEF:2601.10005}}

#### 2.2 Curriculum and Data Filtering

- Paper Title: Example LLM-Math Paper F
  {{ARXIV_BRIEF:2601.10006}}

### 3. System and Agent Pipelines

#### 3.1 Tool-Augmented Solvers

- Paper Title: Example LLM-Math Paper G
  {{ARXIV_BRIEF:2601.10007}}

- Paper Title: Example LLM-Math Paper H
  {{ARXIV_BRIEF:2601.10008}}

#### 3.2 Verification and Self-Refinement Loops

- Paper Title: Example LLM-Math Paper I
  {{ARXIV_BRIEF:2601.10009}}

## Concise Overall Synthesis

This collection shows a three-layer progression for LLM-for-math systems: foundational reasoning modules, benchmark/data construction, and execution pipelines with external tools. Strong papers combine formal verification or symbolic checks with robust search strategies. Benchmark design remains a key bottleneck because evaluation formats strongly influence apparent capability. The most promising direction is closed-loop systems that jointly optimize generation, checking, and iterative correction.

### references/report-example-multimodal-en.md

# ArXiv Collection Report Template (Example, Multimodal LLM Research)

## Unified Overview

- Topic: Multimodal large language models for perception-reasoning-generation
- Selected Time Range: 2025-12-15 to 2026-02-15
- Target Paper Count Range: 15-30
- Actual Paper Count: 18
- Base Directory: `/path/to/multimodal-run-dir`

## Hierarchical Classification (Tree-like)

### 1. Core Architecture and Alignment

#### 1.1 Vision-Language Backbone Design

- Paper Title: Example Multimodal Paper A
  {{ARXIV_BRIEF:2512.20001}}

- Paper Title: Example Multimodal Paper B
  {{ARXIV_BRIEF:2512.20002}}

#### 1.2 Cross-Modal Alignment Objectives

- Paper Title: Example Multimodal Paper C
  {{ARXIV_BRIEF:2512.20003}}

### 2. Data Mixture and Training Strategy

#### 2.1 Synthetic and Web-Scale Data Curation

- Paper Title: Example Multimodal Paper D
  {{ARXIV_BRIEF:2601.20004}}

- Paper Title: Example Multimodal Paper E
  {{ARXIV_BRIEF:2601.20005}}

#### 2.2 Instruction Tuning and Preference Optimization

- Paper Title: Example Multimodal Paper F
  {{ARXIV_BRIEF:2601.20006}}

### 3. Evaluation and Application Systems

#### 3.1 OCR, Chart, and Document Understanding

- Paper Title: Example Multimodal Paper G
  {{ARXIV_BRIEF:2602.20007}}

- Paper Title: Example Multimodal Paper H
  {{ARXIV_BRIEF:2602.20008}}

#### 3.2 Agentic Tool Use in Visual Environments

- Paper Title: Example Multimodal Paper I
  {{ARXIV_BRIEF:2602.20009}}

## Concise Overall Synthesis

The papers cluster into architecture/alignment, training data strategy, and downstream evaluation systems. Architecture-focused work improves modality fusion and long-context grounding, while data-focused work controls robustness and generalization. Evaluation-oriented papers highlight that benchmark coverage is still uneven, especially for high-resolution documents and multi-step visual tool use. End-to-end progress depends on jointly designing model architecture, data curation, and realistic task evaluation.

### references/report-format.md

# Collection Report Template Format

Write one template file under run `base-dir`, e.g. `collection_report_template.md`.
Then render final report with:

```bash
python3 scripts/render_collection_report.py \
  --base-dir /path/to/run-dir \
  --template-file collection_report_template.md \
  --output-file collection_report.md \
  --language English
```

## Required Sections

### 1. Unified Overview

Include:

- topic
- selected time range
- target paper count range
- actual paper count

### 2. Hierarchical Classification (Tree-like)

Requirements:

- Use moderate depth (not too flat, not too deep).
- Avoid putting all papers in one bucket.
- Avoid over-fragmenting into many singleton categories without meaning.
- Good default depth: `domain -> subtopic -> paper list`.
- For each paper entry in a leaf category, include:
  - `paper title`
  - one placeholder line with arXiv id
- Do not include local filesystem paths (for example absolute paper directory paths).
- Do not manually write/paraphrase per-paper conclusion text.
- Do not manually write per-paper arXiv URL in template.

Placeholder line format (standalone line):

```text
{{ARXIV_BRIEF:2602.12276}}
```

Render behavior:

- The placeholder line is replaced by:
  - `Brief Conclusion`/`简要结论`: direct text from `summary.md` section `## 10. Brief Conclusion` (or localized equivalent).
  - `arXiv` URL: `https://arxiv.org/abs/<arxiv_id>`.
- Fallback: if section 10 heading is missing, use content under the last `##` heading in `summary.md`.

### 3. Concise Overall Synthesis

Requirements:

- Place this after the full tree.
- Summarize key themes and major differences across categories.
- Keep concise.

## Category Granularity Guidance

- Keep category names semantically meaningful.
- Keep category depth readable for humans.
- If a category has only one weakly related paper, merge or rename categories.

## Markdown Lint Note

- Use blank lines before and after every list block.
- This avoids markdownlint `MD032/blanks-around-lists` violations.

## Examples

- Lean 4 / formalization example: `references/report-example-lean4-en.md`
- LLM for Math example: `references/report-example-llm-math-en.md`
- Multimodal LLM research example: `references/report-example-multimodal-en.md`

## Language

Follow the language requested by workflow parameter (default English).


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xukp20",
  "slug": "arxiv-batch-reporter",
  "displayName": "Arxiv Batch Reporter",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771071343764,
    "commit": "https://github.com/openclaw/skills/commit/676d49d1c17adec9030916cd5e9cf795cec6a98b"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "ArXiv Batch Reporter"
  short_description: "Build report from per-paper summaries and task metadata"
  default_prompt: "Aggregate paper summaries into a collection report in base dir."
```

### scripts/collect_summaries_bundle.py

```python
#!/usr/bin/env python3
"""Collect all paper summaries under a run directory into one long markdown bundle."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Concatenate all summary.md files for model-level final synthesis.")
    parser.add_argument("--base-dir", required=True, help="Run directory containing paper subdirectories.")
    parser.add_argument(
        "--output-file",
        default="summaries_bundle.md",
        help="Output bundle markdown file under base dir.",
    )
    parser.add_argument(
        "--language",
        default="English",
        help="Bundle scaffold language. Default: English.",
    )
    parser.add_argument(
        "--summary-file-name",
        default="summary.md",
        help="Per-paper summary file name.",
    )
    parser.add_argument(
        "--print-to-stdout",
        action="store_true",
        help="Print full bundle markdown to stdout after writing file.",
    )
    return parser.parse_args()


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def parse_metadata_md(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data: dict[str, Any] = {}
    mapping = {
        "ArXiv ID": "base_id",
        "Versioned ID": "id",
        "Title": "title",
        "Primary Category": "primary_category",
        "Published": "published",
        "ArXiv 编号": "base_id",
        "版本编号": "id",
        "标题": "title",
        "主分类": "primary_category",
        "发布时间": "published",
    }
    text = path.read_text()
    for line in text.splitlines():
        m = re.match(r"^- \*\*(.+?)\*\*: ?(.*)$", line.strip())
        if not m:
            continue
        key, value = m.group(1), m.group(2)
        mapped = mapping.get(key)
        if mapped:
            data[mapped] = value.strip()
    return data


def extract_brief_conclusion(summary_text: str) -> str:
    heading = re.compile(
        r"^##\s*(?:10\.\s*)?(Brief Conclusion|简短总结|简要结论|结论总结)\s*$",
        flags=re.IGNORECASE | re.MULTILINE,
    )
    m = heading.search(summary_text)
    if m:
        rest = summary_text[m.end() :]
        next_heading = re.search(r"^##\s+", rest, flags=re.MULTILINE)
        block = rest[: next_heading.start()] if next_heading else rest
        line = re.sub(r"\s+", " ", block).strip()
        if line:
            return line

    headings = list(re.finditer(r"^##\s+", summary_text, flags=re.MULTILINE))
    if headings:
        tail = summary_text[headings[-1].end() :]
        line = re.sub(r"\s+", " ", tail).strip()
        if line:
            return line
    return ""


def rel(path: Path, base: Path) -> str:
    try:
        return str(path.relative_to(base))
    except ValueError:
        return str(path)


def collect_papers(base_dir: Path, summary_file_name: str) -> list[dict[str, Any]]:
    papers: list[dict[str, Any]] = []
    for child in sorted(base_dir.iterdir()):
        if not child.is_dir() or child.name.startswith("."):
            continue
        meta_json = child / "metadata.json"
        meta_md = child / "metadata.md"
        summary_path = child / summary_file_name
        if not meta_json.exists() and not meta_md.exists():
            continue

        metadata = read_json(meta_json) if meta_json.exists() else {}
        if not metadata:
            metadata = parse_metadata_md(meta_md)

        summary_text = summary_path.read_text() if summary_path.exists() else ""

        arxiv_id = str(metadata.get("base_id") or metadata.get("id") or child.name)
        title = str(metadata.get("title") or "(untitled)")
        primary_category = str(metadata.get("primary_category") or "unknown")
        published = str(metadata.get("published") or "")
        brief = extract_brief_conclusion(summary_text)

        papers.append(
            {
                "arxiv_id": arxiv_id,
                "title": title,
                "primary_category": primary_category,
                "published": published,
                "paper_dir": child,
                "summary_path": summary_path if summary_path.exists() else None,
                "summary_text": summary_text,
                "brief": brief,
            }
        )
    return papers


def load_task_meta(base_dir: Path) -> dict[str, Any]:
    data = read_json(base_dir / "task_meta.json")
    if data:
        return data
    return {}


def render_bundle(
    *,
    base_dir: Path,
    language: str,
    lang_code: str,
    task_meta: dict[str, Any],
    papers: list[dict[str, Any]],
) -> str:
    params = task_meta.get("params", {}) if isinstance(task_meta, dict) else {}
    topic = params.get("topic", "")
    target = params.get("target_range", "")
    from_date = params.get("from_date", "")
    to_date = params.get("to_date", "")

    if lang_code == "zh":
        lines = [
            "# 论文总结汇总包",
            "",
            f"- **生成时间**: {dt.datetime.now(dt.timezone.utc).isoformat()}",
            f"- **语言参数**: {language}",
            f"- **基础目录**: `{base_dir}`",
            f"- **主题**: {topic}",
            f"- **目标数量范围**: {target}",
            f"- **时间范围**: {from_date} to {to_date}",
            f"- **论文数量**: {len(papers)}",
            "",
            "## 给模型的任务",
            "",
            "根据下方所有论文的元数据和摘要内容，写出层次化论文集报告。",
            "要求：类别层次适中、每个叶子类列出论文题目和简短总结，最后给整体精简总结。",
            "",
            "## 论文条目",
            "",
        ]
    else:
        lines = [
            "# Paper Summary Bundle",
            "",
            f"- **Generated At**: {dt.datetime.now(dt.timezone.utc).isoformat()}",
            f"- **Language Parameter**: {language}",
            f"- **Base Directory**: `{base_dir}`",
            f"- **Topic**: {topic}",
            f"- **Target Range**: {target}",
            f"- **Time Window**: {from_date} to {to_date}",
            f"- **Paper Count**: {len(papers)}",
            "",
            "## Model Task",
            "",
            "Use all metadata + summary blocks below to produce a hierarchical collection report.",
            "Keep category depth moderate and end with one concise overall synthesis paragraph.",
            "",
            "## Paper Entries",
            "",
        ]

    for i, paper in enumerate(papers, start=1):
        if lang_code == "zh":
            lines += [
                "",
                f"### {i}. {paper['title']} ({paper['arxiv_id']})",
                "",
                f"- 分类: {paper['primary_category']}",
                f"- 发布时间: {paper['published']}",
                f"- 目录: `{rel(paper['paper_dir'], base_dir)}`",
                f"- 摘要路径: `{rel(paper['summary_path'], base_dir) if paper['summary_path'] else '(缺失)'}`",
                f"- 简短总结: {paper['brief'] or '(缺失)'}",
                "",
                "#### 完整摘要",
                "",
            ]
        else:
            lines += [
                "",
                f"### {i}. {paper['title']} ({paper['arxiv_id']})",
                "",
                f"- Category: {paper['primary_category']}",
                f"- Published: {paper['published']}",
                f"- Directory: `{rel(paper['paper_dir'], base_dir)}`",
                f"- Summary Path: `{rel(paper['summary_path'], base_dir) if paper['summary_path'] else '(missing)'}`",
                f"- Brief Conclusion: {paper['brief'] or '(missing)'}",
                "",
                "#### Full Summary",
                "",
            ]
        if paper["summary_text"]:
            lines.append(paper["summary_text"].rstrip())
        else:
            lines.append("(缺失 summary.md)" if lang_code == "zh" else "(missing summary.md)")

    return normalize_markdown_layout("\n".join(lines).rstrip() + "\n")


def normalize_markdown_layout(text: str) -> str:
    """Normalize heading/list spacing for markdownlint-friendly output."""
    normalized = normalize_heading_blank_lines(text)
    normalized = normalize_list_blank_lines(normalized)
    # Re-run heading spacing in case list normalization changed nearby context.
    return normalize_heading_blank_lines(normalized)


def normalize_heading_blank_lines(text: str) -> str:
    """Ensure markdown headings are surrounded by blank lines (MD022-friendly)."""
    src_lines = text.splitlines()
    out: list[str] = []
    in_fence = False
    heading_re = re.compile(r"^#{1,6}\s+\S")

    for line in src_lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue

        is_heading = (not in_fence) and bool(heading_re.match(stripped))
        if is_heading:
            if out and out[-1].strip():
                out.append("")
            out.append(line)
            out.append("")
            continue

        out.append(line)

    # Collapse repeated blank lines to one line for cleaner output.
    compact: list[str] = []
    blank = False
    for line in out:
        if line.strip() == "":
            if blank:
                continue
            blank = True
            compact.append("")
        else:
            blank = False
            compact.append(line)

    return "\n".join(compact).rstrip() + "\n"


def normalize_list_blank_lines(text: str) -> str:
    """Ensure list blocks have surrounding blank lines (MD032-friendly)."""
    src_lines = text.splitlines()
    out: list[str] = []
    in_fence = False
    in_list = False
    list_re = re.compile(r"^\s*(?:[-+*]|\d+\.)\s+\S")

    for line in src_lines:
        stripped = line.strip()

        if stripped.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            in_list = False
            continue

        if in_fence:
            out.append(line)
            continue

        is_list_item = bool(list_re.match(line))

        if is_list_item:
            if out and out[-1].strip():
                out.append("")
            out.append(line)
            in_list = True
            continue

        if in_list:
            if stripped == "":
                out.append(line)
                in_list = False
                continue

            # Allow indented continuation lines to stay in list context.
            if re.match(r"^\s{2,}\S", line):
                out.append(line)
                continue

            if out and out[-1].strip():
                out.append("")
            out.append(line)
            in_list = False
            continue

        out.append(line)

    compact: list[str] = []
    blank = False
    for line in out:
        if line.strip() == "":
            if blank:
                continue
            blank = True
            compact.append("")
        else:
            blank = False
            compact.append(line)

    return "\n".join(compact).rstrip() + "\n"


def run() -> int:
    args = parse_args()
    base_dir = Path(args.base_dir).expanduser().resolve()
    if not base_dir.exists() or not base_dir.is_dir():
        print(f"[ERROR] base directory not found: {base_dir}")
        return 1

    lang_code = normalize_language(args.language)
    task_meta = load_task_meta(base_dir)
    papers = collect_papers(base_dir, args.summary_file_name)

    bundle_text = render_bundle(
        base_dir=base_dir,
        language=args.language,
        lang_code=lang_code,
        task_meta=task_meta,
        papers=papers,
    )

    output_path = base_dir / args.output_file
    output_path.write_text(bundle_text)

    payload = {
        "base_dir": str(base_dir),
        "language": args.language,
        "language_normalized": lang_code,
        "paper_count": len(papers),
        "bundle_path": str(output_path),
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))

    if args.print_to_stdout:
        print("\n===== BUNDLE START =====\n")
        print(bundle_text)
        print("\n===== BUNDLE END =====\n")

    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

### scripts/render_collection_report.py

```python
#!/usr/bin/env python3
"""Render collection_report.md from a model-authored template with arXiv-id placeholders.

The template should contain all human-authored parts (overview, tree structure, final synthesis).
For each paper leaf entry, include one placeholder line with an arXiv id. This script replaces
that placeholder line with:
- brief conclusion text extracted from summary.md section 10
- arXiv abs URL
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


PLACEHOLDER_RE = re.compile(
    r"^\s*\{\{\s*ARXIV_BRIEF\s*:\s*([0-9]{4}\.[0-9]{4,5}(?:v\d+)?)\s*\}\}\s*$"
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Render final collection report by filling arXiv-id placeholders from per-paper summary.md files."
    )
    parser.add_argument("--base-dir", required=True, help="Run directory containing paper subdirectories.")
    parser.add_argument(
        "--template-file",
        default="collection_report_template.md",
        help="Template markdown file name or path. Default: collection_report_template.md",
    )
    parser.add_argument(
        "--output-file",
        default="collection_report.md",
        help="Rendered report file name under base dir. Default: collection_report.md",
    )
    parser.add_argument(
        "--summary-file-name",
        default="summary.md",
        help="Per-paper summary file name. Default: summary.md",
    )
    parser.add_argument(
        "--language",
        default="English",
        help="Output label language for inserted lines. Default: English.",
    )
    parser.add_argument(
        "--allow-missing",
        action="store_true",
        help="Do not fail when a placeholder cannot be resolved; keep original line.",
    )
    parser.add_argument(
        "--print-to-stdout",
        action="store_true",
        help="Print rendered report to stdout after writing.",
    )
    return parser.parse_args()


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def parse_placeholder_id(line: str) -> str | None:
    m = PLACEHOLDER_RE.match(line)
    if not m:
        return None
    return m.group(1).strip()


def base_arxiv_id(arxiv_id: str) -> str:
    m = re.match(r"^([0-9]{4}\.[0-9]{4,5})(?:v\d+)?$", arxiv_id)
    if m:
        return m.group(1)
    return arxiv_id


def resolve_paper_dir(base_dir: Path, arxiv_id: str) -> Path | None:
    raw = arxiv_id.strip()
    base = base_arxiv_id(raw)
    candidates = [base_dir / raw, base_dir / base]
    for candidate in candidates:
        if candidate.exists() and candidate.is_dir():
            return candidate
    return None


def extract_brief_conclusion(summary_text: str) -> str:
    heading = re.compile(
        r"^##\s*(?:10\.\s*)?(?:Brief Conclusion|简短总结|简要结论|结论总结)\s*$",
        flags=re.IGNORECASE | re.MULTILINE,
    )
    m = heading.search(summary_text)
    if m:
        rest = summary_text[m.end() :]
        next_heading = re.search(r"^##\s+", rest, flags=re.MULTILINE)
        block = rest[: next_heading.start()] if next_heading else rest
        content = block.strip("\n")
        if content.strip():
            return content

    # Fallback: use the last level-2 section content.
    headings = list(re.finditer(r"^##\s+", summary_text, flags=re.MULTILINE))
    if headings:
        last = headings[-1]
        tail = summary_text[last.end() :].strip("\n")
        if tail.strip():
            return tail

    return ""


def injected_lines(
    *,
    source_line: str,
    brief_text: str,
    arxiv_id: str,
    lang_code: str,
) -> list[str]:
    indent = re.match(r"^(\s*)", source_line).group(1)
    marker_match = re.match(r"^\s*([*+-])\s+", source_line)
    marker = marker_match.group(1) if marker_match else "-"
    item_prefix = f"{indent}{marker} "
    cont_prefix = f"{indent}  "

    if lang_code == "zh":
        brief_label = "简要结论"
        url_label = "arXiv"
    else:
        brief_label = "Brief Conclusion"
        url_label = "ArXiv Abs URL"

    brief_lines = brief_text.splitlines() if brief_text else ["(missing brief conclusion)"]
    out = [f"{item_prefix}{brief_label}: {brief_lines[0]}"]
    for line in brief_lines[1:]:
        out.append(f"{cont_prefix}{line}")
    out.append(f"{item_prefix}{url_label}: https://arxiv.org/abs/{base_arxiv_id(arxiv_id)}")
    return out


def resolve_template_path(base_dir: Path, template_file: str) -> Path:
    candidate = Path(template_file).expanduser()
    if candidate.is_absolute():
        return candidate
    return base_dir / candidate


def run() -> int:
    args = parse_args()
    base_dir = Path(args.base_dir).expanduser().resolve()
    if not base_dir.exists() or not base_dir.is_dir():
        print(f"[ERROR] base directory not found: {base_dir}")
        return 1

    template_path = resolve_template_path(base_dir, args.template_file)
    if not template_path.exists():
        print(f"[ERROR] template file not found: {template_path}")
        return 1

    lang_code = normalize_language(args.language)
    template_text = template_path.read_text()

    output_lines: list[str] = []
    replaced = 0
    unresolved: list[dict[str, str]] = []

    for line_no, line in enumerate(template_text.splitlines(), start=1):
        maybe_id = parse_placeholder_id(line)
        if not maybe_id:
            output_lines.append(line)
            continue

        paper_dir = resolve_paper_dir(base_dir, maybe_id)
        if not paper_dir:
            unresolved.append({"line": str(line_no), "arxiv_id": maybe_id, "reason": "paper directory not found"})
            output_lines.append(line)
            continue

        summary_path = paper_dir / args.summary_file_name
        if not summary_path.exists():
            unresolved.append({"line": str(line_no), "arxiv_id": maybe_id, "reason": f"missing {args.summary_file_name}"})
            output_lines.append(line)
            continue

        summary_text = summary_path.read_text()
        brief = extract_brief_conclusion(summary_text)
        if not brief.strip():
            unresolved.append({"line": str(line_no), "arxiv_id": maybe_id, "reason": "brief conclusion empty"})
            output_lines.append(line)
            continue

        output_lines.extend(
            injected_lines(
                source_line=line,
                brief_text=brief,
                arxiv_id=maybe_id,
                lang_code=lang_code,
            )
        )
        replaced += 1

    output_path = (base_dir / args.output_file).resolve()
    rendered = "\n".join(output_lines).rstrip() + "\n"
    output_path.write_text(rendered)

    payload = {
        "base_dir": str(base_dir),
        "template_path": str(template_path),
        "output_path": str(output_path),
        "language": args.language,
        "language_normalized": lang_code,
        "placeholders_replaced": replaced,
        "unresolved_count": len(unresolved),
        "unresolved": unresolved,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))

    if unresolved and not args.allow_missing:
        print("[ERROR] unresolved placeholders found. Re-run with --allow-missing to keep unresolved placeholders.")
        return 1

    if replaced == 0:
        print("[ERROR] no placeholders were replaced. Check template placeholder syntax.")
        return 1

    if args.print_to_stdout:
        print("\n===== RENDERED REPORT START =====\n")
        print(rendered)
        print("\n===== RENDERED REPORT END =====\n")

    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

