---
name: arxiv-paper-processor
description: "Tool-only paper processing skill with a manual language parameter: supports batch artifact download for many papers or single-paper download, then the model manually reads source/PDF and writes summary.md in the selected language. Use when per-paper comprehension should be model-driven instead of script-generated."
---

# ArXiv Paper Processor

Use this skill for per-paper manual summarization, with optional batch artifact download.

- Single-paper mode: process one paper directory (e.g. `<run_dir>/<arxiv_id>/`).
- Batch predownload mode: process many paper directories under one run dir before writing summaries.

## Language Parameter

- Use a workflow language parameter (for example `English` or `Chinese`) and apply it manually.
- The per-paper `summary.md` must be written in the selected language.
- If download scripts are called directly, pass `--language <LANG>` for traceability.

## Core Principle

Scripts only fetch artifacts. The model performs reading and writing.

## Non-negotiable Constraint

- Do not generate `summary.md` by script-based snippet extraction, regex harvesting, or template autofill.
- Do not use Python/shell scripts to auto-compose section text from abstract/introduction fragments.
- Scripts in this skill are only for artifact download (`source`/`pdf`) and trace logs.
- The final `summary.md` must come from model-side reading and synthesis of the paper content.

## Optional Batch Artifact Download (Many Papers)

Use this first when Stage B has many papers:

```bash
python3 scripts/download_papers_batch.py \
  --run-dir /path/to/run \
  --artifact source_then_pdf \
  --max-workers 3 \
  --min-interval-sec 5 \
  --language English
```

Key behavior:

- Supports `--artifact source`, `--artifact pdf`, or `--artifact source_then_pdf` (default).
- Supports concurrency (`--max-workers`) and safe throttling/retry (`--min-interval-sec`, retry args).
- Uses run-local throttle state by default (`<run_dir>/.runtime/arxiv_download_state.json`) to reduce 429 risk.
- Skips papers that already have usable `source/source_extract/*.tex` or existing `source/paper.pdf` (unless `--force`).
- Resume-friendly: if a paper already has a completed `summary.md`, you can skip that paper's summary-writing step.
- Writes batch log to `<run_dir>/download_batch_log.json` by default.

## Step 1: Download Source (Preferred)

```bash
python3 scripts/download_arxiv_source.py \
  --paper-dir /path/to/run/2602.00528 \
  --language English
```

This writes:

- `source/source_bundle.bin`
- `source/source_extract/`
- `source/download_source_log.json`

If usable source already exists and `--force` is not set, the script reuses local artifacts.

## Step 2: If Needed, Download PDF

```bash
python3 scripts/download_arxiv_pdf.py \
  --paper-dir /path/to/run/2602.00528 \
  --language English
```

This writes:

- `source/paper.pdf`
- `source/download_pdf_log.json`

If PDF already exists and `--force` is not set, the script reuses local artifacts.

## Step 3: Model Reads and Summarizes

1. If `summary.md` already exists and follows the required format, skip this paper and mark it complete.
2. Read `metadata.md` first.
3. If `source/source_extract/` already exists with readable `.tex` files, use it directly.
4. Otherwise, if `source/paper.pdf` already exists, use PDF directly.
5. If neither exists, run download scripts (single-paper scripts or batch script) first.
6. Manually write `summary.md` in the same paper directory, in the selected language.

Do not rely on rule-based auto summarization.
Do not rely on auto-extracted snippets as the primary writing basis.

## Quality Requirement

- Every section should include paper-specific details that are traceable to full-text reading.
- Section 4/5/10 should reflect concrete method and evaluation details, not generic wording.
- If key details are unclear in the source, explicitly note uncertainty instead of guessing.
- Match the detail level shown in `references/summary-example-en.md` and `references/summary-example-zh.md`.
- If your draft is clearly shorter or less specific than the examples, expand it before finishing.

## Required Output

- `<paper_dir>/summary.md` in fixed section format.
- Pay special attention to section `## 10. Brief Conclusion`: write a 3-4 sentence mini-conclusion that covers contribution, method, evaluation setup, and results with paper-specific details.
- In section `## 1. Paper Snapshot`, use exact keys: `ArXiv ID`, `Title`, `Authors`, `Publish date`, `Primary category`, `Reading basis`.
- Do not use key variants such as `Reading source`, `Author list`, `Published on`, or lowercase key names.

See `references/summary-format.md` for exact section requirements.

## Related Skills

This skill is a sub-skill of `arxiv-summarizer-orchestrator`.

Pipeline position:

1. Step 1 (upstream): `arxiv-search-collector` produces the selected paper directories and metadata.
2. Step 2 (this skill): `arxiv-paper-processor` downloads artifacts and writes one `summary.md` per paper.
3. Step 3 (downstream): `arxiv-batch-reporter` uses these per-paper summaries to generate the final collection report.

Use this skill together with Step 1 and Step 3 for full end-to-end execution.

## [Additional Markdown]

### references/summary-example-en.md

## 1. Paper Snapshot

- ArXiv ID: 2601.14027
- Title: Numina-Lean-Agent: An Open and General Agentic Reasoning System for Formal Mathematics
- Authors: Junqi Liu, Zihao Zhou, Zekai Zhu, Marco Dos Santos, Weikun He, Jiawei Liu, Ran Wang, Yunzhou Xie, Junqiao Zhao, Qiufeng Wang, Lihong Zhi, Jia Li, Wenda Li
- Publish date: 2026-01-20
- Primary category: cs.AI
- Reading basis: source (source/source_extract/example_paper.tex)

## 2. Research Objective

The paper asks whether formal mathematics can be solved effectively by a general coding agent with strong tools, instead of by a narrowly specialized theorem-proving model. The authors aim to build an open, modular system that can use Lean feedback loops, retrieval, and auxiliary reasoning tools while keeping the model backbone replaceable. They also want to test whether this design can handle both benchmark competition tasks and long-horizon collaborative formalization with humans.

## 3. Method Overview

Numina-Lean-Agent combines a coding-agent core with a Lean-centered MCP tool ecosystem. Lean-LSP-MCP provides fine-grained interaction with Lean projects, including goal states, diagnostics, proof execution, and tactic-level feedback. LeanDex adds semantic retrieval over Lean codebases to help the agent reuse relevant definitions and lemmas. An informal prover module uses a generator-verifier loop to draft, critique, and revise informal proof sketches before or during formal proof construction. A discussion-partner module allows multi-model consultation when the primary trajectory stalls.

For hard, long-horizon problems, the agent follows a recursive blueprint strategy. It first decomposes objectives into subgoals, then alternates between formalization attempts and revision rounds based on Lean errors and missing lemmas. For bottleneck subproblems (for example Putnam A5), the system can invoke subagent decomposition to parallelize reasoning branches conceptually, while still respecting the evaluation setting's sequential execution constraints.

## 4. Data and Evaluation

The paper reports two evaluation tracks.

- Benchmark proving track: Putnam 2025 formalized set (12 problems), compared with Aristotle, Seed-Prover 1.5, and Axiom.
- Collaborative research track: formalization work on Effective Brascamp-Lieb inequalities with a mathematician, a Lean expert, and the agent.

Benchmark conditions are explicitly constrained to reduce confounds.

- Sequential execution only (no parallel runs for solving).
- Internet search disabled during benchmark solving.
- Consistent problem statements aligned with Seed-Prover setup.
- Budget constraints are reported, with typical spend around USD 50 per problem and larger allocations on difficult instances (for example A5 and B6).

The paper also provides ablation studies for tool components (informal prover, subagent strategy) and efficiency views (time and proof code length), which helps separate pure solve-rate gains from practical cost-quality tradeoffs.

## 5. Key Results

On Putnam 2025, Numina-Lean-Agent reaches 12/12 solved, matching the strongest reported system and surpassing other baselines with lower solve counts. Ablation results show substantial dependence on the informal reasoning and decomposition machinery: removing the informal prover drops performance sharply, adding it recovers most tasks, and enabling subagent strategy closes the hardest remaining gaps.

The informal-prover design is further validated on problem B4: iterative critique-and-rewrite solves the task within a small number of rounds, while an independent-sampling baseline fails under comparable call budget. Efficiency tables show competitive wall-clock behavior despite strict sequential operation, including faster completion than some baselines on selected problems. Proof-length comparisons indicate shorter Lean code than other agentic baselines on multiple items, suggesting less redundant or less meandering formal traces in those cases.

In the Brascamp-Lieb collaboration case, the team produces more than 8,000 lines of Lean over less than two weeks of intermittent work, and the agent contributes dozens of new formal objects (definitions, lemmas, theorems). This supports the claim that the system is not only a benchmark solver but also useful in realistic research-style formalization workflows.

## 6. Strengths

- Demonstrates that a tool-rich general coding agent can match state-of-the-art benchmark performance in formal math.
- Provides an explicit modular architecture, making it easier to swap model backbones and extend tool capabilities.
- Includes both benchmark and real collaborative case-study evidence, improving external validity.
- Reports ablations and efficiency metrics (time, budget, code length), not only top-line accuracy.
- Uses open release strategy, which improves reproducibility compared with closed, purely proprietary stacks.

## 7. Limitations and Risks

- The generated Lean scripts can still be verbose and stylistically non-idiomatic, increasing downstream cleanup cost.
- Type-conversion and library-interface edge cases remain brittle failure points even when high-level math is correct.
- Strong benchmark performance does not automatically guarantee maintainable Mathlib-quality code style.
- Hard instances can require disproportionately high budget and runtime, which may limit practical scalability.
- Multi-tool orchestration increases system complexity and can make error attribution harder when failures occur.

## 8. Reproducibility Notes

The authors provide code and formal solutions, but faithful reproduction still requires matching several moving parts: Lean environment versions, MCP tool behavior, retrieval indices, and prompting/runtime policies. To compare fairly with reported results, benchmark replication should preserve the same constraints (sequential execution and no internet during solving) and similar budget regimes. For collaborative case-study reproduction, process-level documentation and human-in-the-loop protocols matter as much as code artifacts.

## 9. Practical Takeaways

A strong practical takeaway is that formal theorem proving can now be approached as an agent-engineering problem, not only as a model-training problem. Investing in robust Lean interaction loops, retrieval quality, and iterative planning can produce large gains without retraining specialized provers. In deployment, teams should expect a tradeoff between solve power and code elegance, and should budget for human review/refactor passes on difficult outputs. The architecture is especially suitable where extensibility and tooling integration are priorities.

## 10. Brief Conclusion

This paper presents Numina-Lean-Agent, a modular formal reasoning system that combines a general coding agent with Lean interaction tools, retrieval, and auxiliary reasoning modules. Under strict Putnam 2025 evaluation constraints, it achieves 12/12 solved and shows through ablations that informal reasoning and subagent decomposition are key contributors to performance. Beyond benchmark tasks, the Brascamp-Lieb case study shows the same architecture can support sustained, research-oriented human-agent formalization at multi-thousand-line scale. Overall, the results suggest that tool-centric agent design is a credible and practical alternative to narrowly specialized theorem-prover training pipelines.

### references/summary-example-zh.md

## 1. Paper Snapshot

- ArXiv ID: 2601.14027
- Title: Numina-Lean-Agent: An Open and General Agentic Reasoning System for Formal Mathematics
- Authors: Junqi Liu, Zihao Zhou, Zekai Zhu, Marco Dos Santos, Weikun He, Jiawei Liu, Ran Wang, Yunzhou Xie, Junqiao Zhao, Qiufeng Wang, Lihong Zhi, Jia Li, Wenda Li
- Publish date: 2026-01-20
- Primary category: cs.AI
- Reading basis: source (source/source_extract/example_paper.tex)

## 2. Research Objective

本文核心问题是：形式化数学是否可以由“通用编码智能体 + 强工具链”有效完成，而不必依赖窄域定制的专用定理证明模型。作者目标是构建一个开放、模块化、可替换底座模型的系统，让智能体能够在 Lean 反馈回路、语义检索和辅助推理工具支持下稳定推进证明。论文还希望验证这种架构不仅能在竞赛基准上取得领先结果，也能在真实的人机协作形式化项目中长期工作。

## 3. Method Overview

Numina-Lean-Agent 以通用 coding agent 为核心，并围绕 Lean 构建 MCP 工具生态。Lean-LSP-MCP 提供对 Lean 项目的细粒度交互能力，包括目标态、诊断信息、证明执行与策略试探。LeanDex 提供 Lean 生态语义检索，帮助系统复用现有定义和定理。Informal Prover 使用“生成-校验-修正”循环，先构造非形式化证明草稿，再根据反馈迭代提升。Discussion Partner 在主推理路径受阻时提供多模型讨论支持。

对于长程或高难任务，系统采用递归蓝图流程：先分解子目标，再在“形式化尝试 - 根据 Lean 报错修正”的循环中推进。面对瓶颈子问题（文中重点例子为 Putnam A5），系统可引入子智能体分解策略以拓展搜索覆盖，同时在基准评测设置下依然遵守串行执行约束。

## 4. Data and Evaluation

论文包含两条评测主线。

- 基准证明主线：Putnam 2025 形式化题集（12 题），对比 Aristotle、Seed-Prover 1.5、Axiom。
- 协作形式化主线：与数学家和 Lean 专家协作完成 Effective Brascamp-Lieb inequalities 的形式化工作。

Putnam 评测条件被明确限制，以保证可比性。

- 仅允许串行执行，不使用并行求解。
- 解题过程中禁用互联网搜索。
- 题目陈述与 Seed-Prover 设置保持一致。
- 报告预算约束：常规题目单题约 50 美元，困难题（如 A5、B6）预算显著更高。

此外，论文提供了工具组件消融（如去掉 informal prover、去掉 subagent 策略）和效率视角（耗时、代码长度），使读者不仅看到 solve rate，也能看到成本和工程可行性。

## 5. Key Results

在 Putnam 2025 上，Numina-Lean-Agent 达到 12/12 solved，与最强系统持平，并超过若干 solved 数更低的基线。消融结果显示系统性能明显依赖 informal 推理和分解机制：去掉 informal prover 后成绩显著下滑，加入后恢复大部分题目，再加 subagent 策略可补齐最困难题。

论文还用 B4 展示 informal-prover 设计价值：在相近调用预算下，迭代式“批判-重写”流程可在较少轮次内完成，而独立采样策略在更多轮次仍未成功。效率表明，尽管全程串行，系统在部分题目上仍有较好时间表现；代码长度对比也显示在若干题目上比其他 agentic 基线更短，说明证明轨迹在这些案例中更紧凑。

在 Brascamp-Lieb 协作案例中，团队在不足两周的间歇协作中产出超过 8000 行 Lean 代码，智能体贡献了数十个新的形式化对象（定义、引理、定理）。这说明该系统并非只适用于榜单任务，也能支持真实研究型形式化工作。

## 6. Strengths

- 证明了“通用编码智能体 + 工具链”可以在形式化数学基准上达到 SOTA 级别表现。
- 架构模块化明确，底座模型和工具组件可替换，扩展性强。
- 同时给出基准评测与真实协作案例，外部有效性更好。
- 不仅报告 solved 数，还给出消融、时间、预算和代码长度等工程指标。
- 代码与结果开放发布，相比纯闭源系统更有复现实用价值。

## 7. Limitations and Risks

- 生成的 Lean 代码仍可能冗长且不够 idiomatic，后续人工重构成本较高。
- 类型转换与库接口边角问题依然容易成为失败瓶颈，即使高层数学思路正确。
- 基准高分并不等于可直接达到 Mathlib 级工程风格。
- 极难样例的预算和耗时可能显著膨胀，影响规模化落地。
- 多工具编排提高系统复杂度，失败时根因定位也更困难。

## 8. Reproducibility Notes

作者公开了代码与形式化解答，但严格复现仍需要对齐多项条件：Lean 版本、MCP 工具行为、检索索引、提示与运行策略。若要公平对比论文结果，应保持相同评测约束（串行执行、解题期间禁网）及近似预算设置。对于协作案例，流程文档和人机协作协议同样关键，不能只依赖代码产物。

## 9. Practical Takeaways

一个重要实践结论是：形式化证明已可被视作“智能体工程问题”，而不仅是“模型训练问题”。在不专门训练证明器的前提下，强化 Lean 交互回路、检索质量和迭代规划，仍可显著提升最终解题能力。落地时应预留人工审阅和重构环节，以平衡求解能力与代码优雅性。对于强调可扩展性和工具整合的团队，这种架构具有较高现实价值。

## 10. Brief Conclusion

本文提出 Numina-Lean-Agent，通过将通用编码智能体与 Lean 交互工具、语义检索和辅助推理模块组合，构建了一个可扩展的形式化推理系统。在 Putnam 2025 的严格串行与禁网条件下，系统达到 12/12 的解题结果，并通过消融实验证明 informal 推理与 subagent 分解对性能提升具有关键作用。除基准任务外，Brascamp-Lieb 协作案例表明该架构能够支撑持续的人机协作研究级形式化，产出达到多千行规模。整体上，论文为“以工具为中心的通用智能体路线”提供了充分且具有工程意义的实证支持。

### references/summary-format.md

# Summary Format Reference

Write `<paper_dir>/summary.md` with this exact section layout:

1. `## 1. Paper Snapshot`
2. `## 2. Research Objective`
3. `## 3. Method Overview`
4. `## 4. Data and Evaluation`
5. `## 5. Key Results`
6. `## 6. Strengths`
7. `## 7. Limitations and Risks`
8. `## 8. Reproducibility Notes`
9. `## 9. Practical Takeaways`
10. `## 10. Brief Conclusion`

## Mandatory Notes

- Write the whole `summary.md` in the workflow-selected language.
- Keep section numbering (`## 1.` ... `## 10.`) but localize section titles and body text to the selected language.
- Section 10 should be a fuller mini-conclusion (3-4 sentences, similar information density to an abstract-style wrap-up).
- Section 10 must include what the paper does, the main method, how evaluation is conducted, and what results are reported.
- Section 10 should include paper-specific detail rather than generic wording (for example, if the paper builds a pipeline, mention its key pipeline components).
- Base the write-up on full-text reading from source/PDF plus metadata.
- Keep claims grounded in paper content; avoid generic statements.
- Do not use scripts, regex, or snippet extraction to auto-compose section text.
- Match the length and specificity shown in `references/summary-example-en.md` and `references/summary-example-zh.md`.

## Minimal Snapshot Fields

In section 1 include:

- Use these exact field names (same spelling and capitalization):
  - `ArXiv ID`
  - `Title`
  - `Authors`
  - `Publish date`
  - `Primary category`
  - `Reading basis`
- `Reading basis` value must be `source` or `pdf` (you may append a short path/detail note in parentheses).

Example snapshot block:

```markdown
- ArXiv ID: 2602.00528
- Title: Example Paper Title
- Authors: Alice A., Bob B.
- Publish date: 2026-02-01
- Primary category: cs.AI
- Reading basis: source (source/source_extract/main.tex)
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xukp20",
  "slug": "arxiv-paper-processor",
  "displayName": "Arxiv Paper Processor",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771071295341,
    "commit": "https://github.com/openclaw/skills/commit/f6a0b62debe4b872da70cced7bf2233b0110120d"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "ArXiv Paper Processor"
  short_description: "Download paper artifacts (single/batch) and write manual summary.md"
  default_prompt: "Process paper directories: batch-download artifacts if needed, then manually read source/PDF and write summary.md."
```

### scripts/download_arxiv_pdf.py

```python
#!/usr/bin/env python3
"""Download arXiv PDF for one paper directory."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import re
import time
from contextlib import contextmanager
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

try:
    import fcntl
except ImportError:  # pragma: no cover - non-Unix fallback
    fcntl = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download arXiv PDF into paper_dir/source/paper.pdf.")
    parser.add_argument("--paper-dir", required=True, help="Paper directory containing metadata.")
    parser.add_argument("--arxiv-id", default="", help="Optional explicit arXiv ID override.")
    parser.add_argument(
        "--request-timeout", type=int, default=45, help="HTTP timeout seconds."
    )
    parser.add_argument(
        "--user-agent",
        default="arxiv-paper-pdf-downloader/1.0 (contact: local-agent)",
        help="HTTP user agent.",
    )
    parser.add_argument(
        "--language",
        default="English",
        help="Requested workflow language (logged for traceability).",
    )
    parser.add_argument(
        "--rate-state-path",
        default="",
        help=(
            "Optional throttle-state JSON path. Default: "
            "<run_dir>/.runtime/arxiv_download_state.json"
        ),
    )
    parser.add_argument(
        "--min-interval-sec",
        type=float,
        default=5.0,
        help="Minimum interval between download requests in seconds. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max",
        type=int,
        default=4,
        help="Max retries on 429/503/network errors. Total attempts = retry-max + 1.",
    )
    parser.add_argument(
        "--retry-base-sec",
        type=float,
        default=5.0,
        help="Base retry backoff seconds before exponential growth.",
    )
    parser.add_argument(
        "--retry-max-sec",
        type=float,
        default=120.0,
        help="Cap for each retry wait duration in seconds.",
    )
    parser.add_argument(
        "--retry-jitter-sec",
        type=float,
        default=1.0,
        help="Random jitter upper bound added to each retry wait.",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing pdf file.")
    return parser.parse_args()


def load_metadata(paper_dir: Path) -> dict[str, Any]:
    json_path = paper_dir / "metadata.json"
    if json_path.exists():
        try:
            data = json.loads(json_path.read_text())
            if isinstance(data, dict):
                return data
        except json.JSONDecodeError:
            pass

    md_path = paper_dir / "metadata.md"
    if not md_path.exists():
        return {}

    data: dict[str, Any] = {}
    for line in md_path.read_text().splitlines():
        m = re.match(r"^- \*\*(.+?)\*\*: ?(.*)$", line.strip())
        if not m:
            continue
        key, value = m.group(1), m.group(2)
        if key == "ArXiv ID":
            data["base_id"] = value.strip()
        elif key == "Versioned ID":
            data["id"] = value.strip()
        elif key == "Abs URL":
            data["abs_url"] = value.strip()
        elif key == "ArXiv 编号":
            data["base_id"] = value.strip()
        elif key == "版本编号":
            data["id"] = value.strip()
        elif key == "摘要页链接":
            data["abs_url"] = value.strip()
    return data


def normalize_arxiv_id(raw: str) -> str:
    raw = str(raw or "").strip()
    if not raw:
        return ""
    m = re.search(r"/(?:abs|pdf)/([^/?#]+)", raw)
    if m:
        raw = m.group(1)
    return raw.split("/")[-1]


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def resolve_arxiv_id(metadata: dict[str, Any], cli_id: str) -> str:
    if cli_id.strip():
        return normalize_arxiv_id(cli_id)
    for key in ("id", "base_id", "abs_url"):
        value = metadata.get(key, "")
        if value:
            return normalize_arxiv_id(value)
    return ""


def fetch_bytes(url: str, timeout: int, user_agent: str) -> bytes:
    req = Request(url, headers={"User-Agent": user_agent})
    with urlopen(req, timeout=timeout) as resp:
        return resp.read()


def load_rate_state(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_rate_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def default_rate_state_path(paper_dir: Path) -> Path:
    return paper_dir.parent / ".runtime" / "arxiv_download_state.json"


@contextmanager
def rate_state_lock(lock_path: Path):
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as lock_fp:
        if fcntl is not None:
            fcntl.flock(lock_fp.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(lock_fp.fileno(), fcntl.LOCK_UN)


def acquire_request_slot(state_path: Path, min_interval_sec: float) -> float:
    interval = max(0.0, min_interval_sec)
    lock_path = state_path.with_name(f"{state_path.name}.lock")
    with rate_state_lock(lock_path):
        state = load_rate_state(state_path)
        now_ts = time.time()
        last_ts = float(state.get("last_request_ts", 0.0) or 0.0)
        cooldown_until_ts = float(state.get("cooldown_until_ts", 0.0) or 0.0)
        wait_sec = max(0.0, interval - (now_ts - last_ts), cooldown_until_ts - now_ts)
        if wait_sec > 0:
            time.sleep(wait_sec)
        reserved_ts = time.time()
        state["last_request_ts"] = reserved_ts
        state["last_request_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
        if cooldown_until_ts <= reserved_ts:
            state.pop("cooldown_until_ts", None)
            state.pop("cooldown_until_utc", None)
        save_rate_state(state_path, state)
    return wait_sec


def register_server_cooldown(state_path: Path, cooldown_sec: float) -> None:
    cooldown = max(0.0, cooldown_sec)
    if cooldown <= 0:
        return
    lock_path = state_path.with_name(f"{state_path.name}.lock")
    with rate_state_lock(lock_path):
        state = load_rate_state(state_path)
        now_ts = time.time()
        old_until_ts = float(state.get("cooldown_until_ts", 0.0) or 0.0)
        new_until_ts = max(old_until_ts, now_ts + cooldown)
        state["cooldown_until_ts"] = new_until_ts
        state["cooldown_until_utc"] = dt.datetime.fromtimestamp(
            new_until_ts,
            tz=dt.timezone.utc,
        ).isoformat()
        save_rate_state(state_path, state)


def parse_retry_after_seconds(raw_value: str) -> float:
    value = (raw_value or "").strip()
    if not value:
        return 0.0
    if re.fullmatch(r"\d+", value):
        return max(0.0, float(int(value)))
    try:
        parsed = parsedate_to_datetime(value)
    except Exception:
        return 0.0
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    delta = (parsed - dt.datetime.now(dt.timezone.utc)).total_seconds()
    return max(0.0, delta)


def is_retryable_http(code: int) -> bool:
    return code in {429, 500, 502, 503, 504}


def fetch_with_retry(
    *,
    url: str,
    timeout: int,
    user_agent: str,
    state_path: Path,
    min_interval_sec: float,
    retry_max: int,
    retry_base_sec: float,
    retry_max_sec: float,
    retry_jitter_sec: float,
) -> bytes:
    max_retry = max(0, retry_max)
    for attempt in range(max_retry + 1):
        acquire_request_slot(state_path, min_interval_sec)
        try:
            return fetch_bytes(url, timeout=timeout, user_agent=user_agent)
        except HTTPError as exc:
            code = int(getattr(exc, "code", 0) or 0)
            if not is_retryable_http(code) or attempt >= max_retry:
                raise
            headers = getattr(exc, "headers", None)
            retry_after = 0.0
            if headers is not None:
                retry_after = parse_retry_after_seconds(headers.get("Retry-After", ""))
            backoff = min(
                max(0.0, retry_max_sec),
                max(0.0, retry_base_sec) * (2**attempt),
            ) + random.uniform(0.0, max(0.0, retry_jitter_sec))
            register_server_cooldown(state_path, max(retry_after, backoff))
        except (URLError, TimeoutError):
            if attempt >= max_retry:
                raise
            backoff = min(
                max(0.0, retry_max_sec),
                max(0.0, retry_base_sec) * (2**attempt),
            ) + random.uniform(0.0, max(0.0, retry_jitter_sec))
            register_server_cooldown(state_path, backoff)
    raise RuntimeError("unreachable retry branch")


def run() -> int:
    args = parse_args()
    paper_dir = Path(args.paper_dir).expanduser().resolve()
    if not paper_dir.exists() or not paper_dir.is_dir():
        print(f"[ERROR] paper directory not found: {paper_dir}")
        return 1

    metadata = load_metadata(paper_dir)
    arxiv_id = resolve_arxiv_id(metadata, args.arxiv_id)
    if not arxiv_id:
        print("[ERROR] arXiv ID not found. Provide --arxiv-id or valid metadata.")
        return 1

    source_dir = paper_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)

    effective_rate_state_path = (
        Path(args.rate_state_path).expanduser().resolve()
        if args.rate_state_path.strip()
        else default_rate_state_path(paper_dir)
    )

    pdf_path = source_dir / "paper.pdf"
    fetched_from_network = False
    if pdf_path.exists() and not args.force:
        blob = pdf_path.read_bytes()
    else:
        url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
        try:
            blob = fetch_with_retry(
                url=url,
                timeout=args.request_timeout,
                user_agent=args.user_agent,
                state_path=effective_rate_state_path,
                min_interval_sec=args.min_interval_sec,
                retry_max=args.retry_max,
                retry_base_sec=args.retry_base_sec,
                retry_max_sec=args.retry_max_sec,
                retry_jitter_sec=args.retry_jitter_sec,
            )
        except (HTTPError, URLError, TimeoutError) as exc:
            print(f"[ERROR] pdf download failed: {exc}")
            return 1
        pdf_path.write_bytes(blob)
        fetched_from_network = True

    if len(blob) < 5000:
        print("[ERROR] downloaded PDF is too small; verify arXiv ID/version.")
        return 1

    payload = {
        "paper_dir": str(paper_dir),
        "arxiv_id": arxiv_id,
        "language": args.language,
        "language_normalized": normalize_language(args.language),
        "pdf_path": str(pdf_path),
        "pdf_size_bytes": len(blob),
        "fetched_from_network": fetched_from_network,
        "rate_state_path": str(effective_rate_state_path),
        "min_interval_sec": args.min_interval_sec,
        "retry_max": args.retry_max,
        "retry_base_sec": args.retry_base_sec,
        "retry_max_sec": args.retry_max_sec,
        "retry_jitter_sec": args.retry_jitter_sec,
    }
    (source_dir / "download_pdf_log.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

### scripts/download_arxiv_source.py

```python
#!/usr/bin/env python3
"""Download and extract arXiv source bundle for one paper directory."""

from __future__ import annotations

import argparse
import datetime as dt
import gzip
import io
import json
import random
import re
import tarfile
import time
from contextlib import contextmanager
from email.utils import parsedate_to_datetime
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

try:
    import fcntl
except ImportError:  # pragma: no cover - non-Unix fallback
    fcntl = None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Download and extract arXiv source into paper_dir/source/.")
    parser.add_argument("--paper-dir", required=True, help="Paper directory containing metadata.")
    parser.add_argument("--arxiv-id", default="", help="Optional explicit arXiv ID override.")
    parser.add_argument(
        "--request-timeout", type=int, default=45, help="HTTP timeout seconds."
    )
    parser.add_argument(
        "--user-agent",
        default="arxiv-paper-source-downloader/1.0 (contact: local-agent)",
        help="HTTP user agent.",
    )
    parser.add_argument(
        "--language",
        default="English",
        help="Requested workflow language (logged for traceability).",
    )
    parser.add_argument(
        "--rate-state-path",
        default="",
        help=(
            "Optional throttle-state JSON path. Default: "
            "<run_dir>/.runtime/arxiv_download_state.json"
        ),
    )
    parser.add_argument(
        "--min-interval-sec",
        type=float,
        default=5.0,
        help="Minimum interval between download requests in seconds. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max",
        type=int,
        default=4,
        help="Max retries on 429/503/network errors. Total attempts = retry-max + 1.",
    )
    parser.add_argument(
        "--retry-base-sec",
        type=float,
        default=5.0,
        help="Base retry backoff seconds before exponential growth.",
    )
    parser.add_argument(
        "--retry-max-sec",
        type=float,
        default=120.0,
        help="Cap for each retry wait duration in seconds.",
    )
    parser.add_argument(
        "--retry-jitter-sec",
        type=float,
        default=1.0,
        help="Random jitter upper bound added to each retry wait.",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing source bundle.")
    return parser.parse_args()


def load_metadata(paper_dir: Path) -> dict[str, Any]:
    json_path = paper_dir / "metadata.json"
    if json_path.exists():
        try:
            data = json.loads(json_path.read_text())
            if isinstance(data, dict):
                return data
        except json.JSONDecodeError:
            pass

    md_path = paper_dir / "metadata.md"
    if not md_path.exists():
        return {}

    data: dict[str, Any] = {}
    field_map = {
        "ArXiv ID": "base_id",
        "Versioned ID": "id",
        "Abs URL": "abs_url",
        "ArXiv 编号": "base_id",
        "版本编号": "id",
        "摘要页链接": "abs_url",
    }
    for line in md_path.read_text().splitlines():
        m = re.match(r"^- \*\*(.+?)\*\*: ?(.*)$", line.strip())
        if not m:
            continue
        key, value = m.group(1), m.group(2)
        mapped = field_map.get(key)
        if mapped:
            data[mapped] = value.strip()
    return data


def normalize_arxiv_id(raw: str) -> str:
    raw = str(raw or "").strip()
    if not raw:
        return ""
    m = re.search(r"/(?:abs|pdf)/([^/?#]+)", raw)
    if m:
        raw = m.group(1)
    return raw.split("/")[-1]


def normalize_language(raw: str) -> str:
    low = raw.strip().lower()
    if low in {"zh", "zh-cn", "zh-hans", "chinese", "cn", "中文", "汉语", "简体中文"}:
        return "zh"
    return "en"


def resolve_arxiv_id(metadata: dict[str, Any], cli_id: str) -> str:
    if cli_id.strip():
        return normalize_arxiv_id(cli_id)
    for key in ("id", "base_id", "abs_url"):
        value = metadata.get(key, "")
        if value:
            return normalize_arxiv_id(value)
    return ""


def fetch_bytes(url: str, timeout: int, user_agent: str) -> bytes:
    req = Request(url, headers={"User-Agent": user_agent})
    with urlopen(req, timeout=timeout) as resp:
        return resp.read()


def load_rate_state(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def save_rate_state(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, ensure_ascii=False) + "\n")


def default_rate_state_path(paper_dir: Path) -> Path:
    return paper_dir.parent / ".runtime" / "arxiv_download_state.json"


@contextmanager
def rate_state_lock(lock_path: Path):
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as lock_fp:
        if fcntl is not None:
            fcntl.flock(lock_fp.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(lock_fp.fileno(), fcntl.LOCK_UN)


def acquire_request_slot(state_path: Path, min_interval_sec: float) -> float:
    interval = max(0.0, min_interval_sec)
    lock_path = state_path.with_name(f"{state_path.name}.lock")
    with rate_state_lock(lock_path):
        state = load_rate_state(state_path)
        now_ts = time.time()
        last_ts = float(state.get("last_request_ts", 0.0) or 0.0)
        cooldown_until_ts = float(state.get("cooldown_until_ts", 0.0) or 0.0)
        wait_sec = max(0.0, interval - (now_ts - last_ts), cooldown_until_ts - now_ts)
        if wait_sec > 0:
            time.sleep(wait_sec)
        reserved_ts = time.time()
        state["last_request_ts"] = reserved_ts
        state["last_request_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
        if cooldown_until_ts <= reserved_ts:
            state.pop("cooldown_until_ts", None)
            state.pop("cooldown_until_utc", None)
        save_rate_state(state_path, state)
    return wait_sec


def register_server_cooldown(state_path: Path, cooldown_sec: float) -> None:
    cooldown = max(0.0, cooldown_sec)
    if cooldown <= 0:
        return
    lock_path = state_path.with_name(f"{state_path.name}.lock")
    with rate_state_lock(lock_path):
        state = load_rate_state(state_path)
        now_ts = time.time()
        old_until_ts = float(state.get("cooldown_until_ts", 0.0) or 0.0)
        new_until_ts = max(old_until_ts, now_ts + cooldown)
        state["cooldown_until_ts"] = new_until_ts
        state["cooldown_until_utc"] = dt.datetime.fromtimestamp(
            new_until_ts,
            tz=dt.timezone.utc,
        ).isoformat()
        save_rate_state(state_path, state)


def parse_retry_after_seconds(raw_value: str) -> float:
    value = (raw_value or "").strip()
    if not value:
        return 0.0
    if re.fullmatch(r"\d+", value):
        return max(0.0, float(int(value)))
    try:
        parsed = parsedate_to_datetime(value)
    except Exception:
        return 0.0
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    delta = (parsed - dt.datetime.now(dt.timezone.utc)).total_seconds()
    return max(0.0, delta)


def is_retryable_http(code: int) -> bool:
    return code in {429, 500, 502, 503, 504}


def fetch_with_retry(
    *,
    url: str,
    timeout: int,
    user_agent: str,
    state_path: Path,
    min_interval_sec: float,
    retry_max: int,
    retry_base_sec: float,
    retry_max_sec: float,
    retry_jitter_sec: float,
) -> bytes:
    max_retry = max(0, retry_max)
    for attempt in range(max_retry + 1):
        acquire_request_slot(state_path, min_interval_sec)
        try:
            return fetch_bytes(url, timeout=timeout, user_agent=user_agent)
        except HTTPError as exc:
            code = int(getattr(exc, "code", 0) or 0)
            if not is_retryable_http(code) or attempt >= max_retry:
                raise
            headers = getattr(exc, "headers", None)
            retry_after = 0.0
            if headers is not None:
                retry_after = parse_retry_after_seconds(headers.get("Retry-After", ""))
            backoff = min(
                max(0.0, retry_max_sec),
                max(0.0, retry_base_sec) * (2**attempt),
            ) + random.uniform(0.0, max(0.0, retry_jitter_sec))
            register_server_cooldown(state_path, max(retry_after, backoff))
        except (URLError, TimeoutError):
            if attempt >= max_retry:
                raise
            backoff = min(
                max(0.0, retry_max_sec),
                max(0.0, retry_base_sec) * (2**attempt),
            ) + random.uniform(0.0, max(0.0, retry_jitter_sec))
            register_server_cooldown(state_path, backoff)
    raise RuntimeError("unreachable retry branch")


def extract_tar_safely(archive: tarfile.TarFile, dest_dir: Path) -> None:
    root = dest_dir.resolve()
    for member in archive.getmembers():
        target = (dest_dir / member.name).resolve()
        if not str(target).startswith(str(root)):
            raise ValueError(f"Unsafe path in tar: {member.name}")
    archive.extractall(dest_dir)


def extract_from_blob(blob: bytes, dest_dir: Path) -> tuple[bool, str]:
    # case 1: tar directly
    try:
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:*") as archive:
            extract_tar_safely(archive, dest_dir)
        return True, "tar extracted"
    except tarfile.TarError:
        pass

    # case 2: gzip payload
    try:
        gz_blob = gzip.decompress(blob)
    except OSError:
        gz_blob = b""

    if gz_blob:
        try:
            with tarfile.open(fileobj=io.BytesIO(gz_blob), mode="r:*") as archive:
                extract_tar_safely(archive, dest_dir)
            return True, "gzip->tar extracted"
        except tarfile.TarError:
            if b"\\documentclass" in gz_blob[:2048] or b"\\begin{document}" in gz_blob[:2048]:
                (dest_dir / "main.tex").write_bytes(gz_blob)
                return True, "gzip plain tex extracted"

    # case 3: plain tex
    if b"\\documentclass" in blob[:2048] or b"\\begin{document}" in blob[:2048]:
        (dest_dir / "main.tex").write_bytes(blob)
        return True, "plain tex extracted"

    return False, "source payload format not recognized"


def run() -> int:
    args = parse_args()
    paper_dir = Path(args.paper_dir).expanduser().resolve()
    if not paper_dir.exists() or not paper_dir.is_dir():
        print(f"[ERROR] paper directory not found: {paper_dir}")
        return 1

    metadata = load_metadata(paper_dir)
    arxiv_id = resolve_arxiv_id(metadata, args.arxiv_id)
    if not arxiv_id:
        print("[ERROR] arXiv ID not found. Provide --arxiv-id or valid metadata.")
        return 1

    source_dir = paper_dir / "source"
    source_dir.mkdir(parents=True, exist_ok=True)

    bundle_path = source_dir / "source_bundle.bin"
    extract_dir = source_dir / "source_extract"
    extract_dir.mkdir(parents=True, exist_ok=True)

    effective_rate_state_path = (
        Path(args.rate_state_path).expanduser().resolve()
        if args.rate_state_path.strip()
        else default_rate_state_path(paper_dir)
    )

    fetched_from_network = False
    if bundle_path.exists() and not args.force:
        blob = bundle_path.read_bytes()
    else:
        url = f"https://arxiv.org/e-print/{arxiv_id}"
        try:
            blob = fetch_with_retry(
                url=url,
                timeout=args.request_timeout,
                user_agent=args.user_agent,
                state_path=effective_rate_state_path,
                min_interval_sec=args.min_interval_sec,
                retry_max=args.retry_max,
                retry_base_sec=args.retry_base_sec,
                retry_max_sec=args.retry_max_sec,
                retry_jitter_sec=args.retry_jitter_sec,
            )
        except (HTTPError, URLError, TimeoutError) as exc:
            print(f"[ERROR] source download failed: {exc}")
            return 1
        bundle_path.write_bytes(blob)
        fetched_from_network = True

    ok, note = extract_from_blob(blob, extract_dir)

    tex_files = sorted(str(p.relative_to(paper_dir)) for p in extract_dir.rglob("*.tex") if p.is_file())
    payload = {
        "paper_dir": str(paper_dir),
        "arxiv_id": arxiv_id,
        "language": args.language,
        "language_normalized": normalize_language(args.language),
        "source_bundle": str(bundle_path),
        "source_extract_dir": str(extract_dir),
        "fetched_from_network": fetched_from_network,
        "extract_ok": ok,
        "extract_note": note,
        "tex_file_count": len(tex_files),
        "tex_files": tex_files[:50],
        "rate_state_path": str(effective_rate_state_path),
        "min_interval_sec": args.min_interval_sec,
        "retry_max": args.retry_max,
        "retry_base_sec": args.retry_base_sec,
        "retry_max_sec": args.retry_max_sec,
        "retry_jitter_sec": args.retry_jitter_sec,
    }

    (source_dir / "download_source_log.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    )
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

### scripts/download_papers_batch.py

```python
#!/usr/bin/env python3
"""Batch download source/pdf artifacts for multiple arXiv paper directories."""

from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import json
import shlex
import subprocess
from pathlib import Path
from typing import Any


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Batch download paper artifacts for a run directory. "
            "Supports source/pdf/source_then_pdf with concurrency control."
        )
    )
    parser.add_argument(
        "--run-dir",
        default="",
        help=(
            "Run directory that contains per-paper subdirectories. "
            "If provided and no explicit paper list is given, paper directories are auto-discovered."
        ),
    )
    parser.add_argument(
        "--paper-dir",
        action="append",
        default=[],
        help="Explicit paper directory. Repeat this flag for multiple papers.",
    )
    parser.add_argument(
        "--paper-dirs-file",
        default="",
        help="Optional text file with one paper directory path per line.",
    )
    parser.add_argument(
        "--artifact",
        default="source_then_pdf",
        choices=["source", "pdf", "source_then_pdf"],
        help="Artifact policy per paper. Default source_then_pdf.",
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=3,
        help="Max concurrent papers. Default 3.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Optional limit for paper count after discovery. 0 means no limit.",
    )
    parser.add_argument("--language", default="English", help="Workflow language for trace logs.")
    parser.add_argument(
        "--request-timeout",
        type=int,
        default=45,
        help="HTTP timeout seconds forwarded to per-paper scripts.",
    )
    parser.add_argument(
        "--user-agent",
        default="arxiv-paper-batch-downloader/1.0 (contact: local-agent)",
        help="HTTP user agent forwarded to per-paper scripts.",
    )
    parser.add_argument(
        "--rate-state-path",
        default="",
        help=(
            "Optional throttle-state JSON path forwarded to per-paper scripts. "
            "If empty, scripts use <run_dir>/.runtime/arxiv_download_state.json."
        ),
    )
    parser.add_argument(
        "--min-interval-sec",
        type=float,
        default=5.0,
        help="Minimum interval between requests across workers. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max",
        type=int,
        default=4,
        help="Retry max forwarded to per-paper scripts. Default 4.",
    )
    parser.add_argument(
        "--retry-base-sec",
        type=float,
        default=5.0,
        help="Retry base seconds forwarded to per-paper scripts. Default 5.0.",
    )
    parser.add_argument(
        "--retry-max-sec",
        type=float,
        default=120.0,
        help="Retry max seconds forwarded to per-paper scripts. Default 120.0.",
    )
    parser.add_argument(
        "--retry-jitter-sec",
        type=float,
        default=1.0,
        help="Retry jitter seconds forwarded to per-paper scripts. Default 1.0.",
    )
    parser.add_argument("--force", action="store_true", help="Force redownload and overwrite existing artifacts.")
    parser.add_argument(
        "--continue-on-error",
        action="store_true",
        help="Continue processing other papers if one fails.",
    )
    parser.add_argument("--python-bin", default="python3", help="Python executable for sub-calls.")
    parser.add_argument(
        "--source-script",
        default="",
        help="Optional explicit path to download_arxiv_source.py.",
    )
    parser.add_argument(
        "--pdf-script",
        default="",
        help="Optional explicit path to download_arxiv_pdf.py.",
    )
    parser.add_argument(
        "--output-log",
        default="",
        help=(
            "Optional batch log output path. "
            "Default: <run_dir>/download_batch_log.json when --run-dir is set."
        ),
    )
    parser.add_argument("--print-commands", action="store_true", help="Print subcommands before execution.")
    return parser.parse_args()


def parse_last_json_block(raw: str) -> dict[str, Any]:
    lines = raw.strip().splitlines()
    for idx in range(len(lines) - 1, -1, -1):
        if lines[idx].lstrip().startswith("{"):
            chunk = "\n".join(lines[idx:])
            try:
                data = json.loads(chunk)
            except json.JSONDecodeError:
                continue
            if isinstance(data, dict):
                return data
    return {}


def read_paper_dirs_file(path: Path) -> list[Path]:
    out: list[Path] = []
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        out.append(Path(line).expanduser().resolve())
    return out


def discover_paper_dirs(run_dir: Path) -> list[Path]:
    out: list[Path] = []
    for child in sorted(run_dir.iterdir()):
        if not child.is_dir():
            continue
        if child.name in {"query_results", "query_selection"}:
            continue
        if (child / "metadata.md").exists() or (child / "metadata.json").exists():
            out.append(child.resolve())
    return out


def unique_paths(paths: list[Path]) -> list[Path]:
    out: list[Path] = []
    seen: set[str] = set()
    for path in paths:
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        out.append(path.resolve())
    return out


def has_usable_source(paper_dir: Path) -> bool:
    extract_dir = paper_dir / "source" / "source_extract"
    if not extract_dir.exists():
        return False
    return any(p.is_file() for p in extract_dir.rglob("*.tex"))


def has_pdf(paper_dir: Path) -> bool:
    pdf_path = paper_dir / "source" / "paper.pdf"
    if not pdf_path.exists() or not pdf_path.is_file():
        return False
    return pdf_path.stat().st_size > 0


def is_paper_dir(path: Path) -> bool:
    return path.is_dir() and ((path / "metadata.md").exists() or (path / "metadata.json").exists())


def build_common_flags(args: argparse.Namespace) -> list[str]:
    flags = [
        "--language",
        args.language,
        "--request-timeout",
        str(args.request_timeout),
        "--user-agent",
        args.user_agent,
        "--min-interval-sec",
        str(args.min_interval_sec),
        "--retry-max",
        str(args.retry_max),
        "--retry-base-sec",
        str(args.retry_base_sec),
        "--retry-max-sec",
        str(args.retry_max_sec),
        "--retry-jitter-sec",
        str(args.retry_jitter_sec),
    ]
    if args.rate_state_path.strip():
        flags += ["--rate-state-path", args.rate_state_path.strip()]
    if args.force:
        flags.append("--force")
    return flags


def build_source_cmd(args: argparse.Namespace, source_script: Path, paper_dir: Path) -> list[str]:
    return [
        args.python_bin,
        str(source_script),
        "--paper-dir",
        str(paper_dir),
        *build_common_flags(args),
    ]


def build_pdf_cmd(args: argparse.Namespace, pdf_script: Path, paper_dir: Path) -> list[str]:
    return [
        args.python_bin,
        str(pdf_script),
        "--paper-dir",
        str(paper_dir),
        *build_common_flags(args),
    ]


def run_cmd(cmd: list[str], *, print_command: bool) -> dict[str, Any]:
    if print_command:
        print("[CMD] " + " ".join(shlex.quote(part) for part in cmd))
    proc = subprocess.run(cmd, text=True, capture_output=True)
    parsed = parse_last_json_block(proc.stdout)
    return {
        "command": cmd,
        "return_code": proc.returncode,
        "stdout": proc.stdout.strip(),
        "stderr": proc.stderr.strip(),
        "result": parsed,
    }


def source_ok_from_result(run_result: dict[str, Any]) -> bool:
    result = run_result.get("result", {})
    if not isinstance(result, dict):
        return False
    extract_ok = bool(result.get("extract_ok", False))
    tex_count = int(result.get("tex_file_count", 0) or 0)
    return extract_ok and tex_count > 0


def process_one_paper(
    *,
    args: argparse.Namespace,
    source_script: Path,
    pdf_script: Path,
    paper_dir: Path,
) -> dict[str, Any]:
    start_ts = dt.datetime.now(dt.timezone.utc)
    entry: dict[str, Any] = {
        "paper_dir": str(paper_dir),
        "artifact_mode": args.artifact,
        "started_at_utc": start_ts.isoformat(),
        "precheck": {
            "has_usable_source": has_usable_source(paper_dir),
            "has_pdf": has_pdf(paper_dir),
        },
        "actions": [],
    }

    if args.artifact == "source":
        if entry["precheck"]["has_usable_source"] and not args.force:
            entry["status"] = "skipped_existing_source"
        else:
            call_result = run_cmd(
                build_source_cmd(args, source_script, paper_dir),
                print_command=args.print_commands,
            )
            entry["actions"].append({"type": "source", **call_result})
            entry["status"] = "ok" if call_result["return_code"] == 0 else "error"

    elif args.artifact == "pdf":
        if entry["precheck"]["has_pdf"] and not args.force:
            entry["status"] = "skipped_existing_pdf"
        else:
            call_result = run_cmd(
                build_pdf_cmd(args, pdf_script, paper_dir),
                print_command=args.print_commands,
            )
            entry["actions"].append({"type": "pdf", **call_result})
            entry["status"] = "ok" if call_result["return_code"] == 0 else "error"

    else:  # source_then_pdf
        if entry["precheck"]["has_usable_source"] and not args.force:
            entry["status"] = "skipped_existing_source"
        elif entry["precheck"]["has_pdf"] and not args.force:
            entry["status"] = "skipped_existing_pdf"
        else:
            source_result = run_cmd(
                build_source_cmd(args, source_script, paper_dir),
                print_command=args.print_commands,
            )
            entry["actions"].append({"type": "source", **source_result})
            if source_result["return_code"] != 0:
                entry["status"] = "error"
            elif source_ok_from_result(source_result):
                entry["status"] = "ok"
            else:
                pdf_result = run_cmd(
                    build_pdf_cmd(args, pdf_script, paper_dir),
                    print_command=args.print_commands,
                )
                entry["actions"].append({"type": "pdf", **pdf_result})
                entry["status"] = "ok" if pdf_result["return_code"] == 0 else "error"

    end_ts = dt.datetime.now(dt.timezone.utc)
    entry["finished_at_utc"] = end_ts.isoformat()
    entry["duration_sec"] = round((end_ts - start_ts).total_seconds(), 3)
    entry["postcheck"] = {
        "has_usable_source": has_usable_source(paper_dir),
        "has_pdf": has_pdf(paper_dir),
    }
    return entry


def resolve_script(path_arg: str, default_name: str) -> Path:
    if path_arg.strip():
        return Path(path_arg).expanduser().resolve()
    return (Path(__file__).resolve().parent / default_name).resolve()


def run() -> int:
    args = parse_args()

    source_script = resolve_script(args.source_script, "download_arxiv_source.py")
    pdf_script = resolve_script(args.pdf_script, "download_arxiv_pdf.py")
    if not source_script.exists():
        print(f"[ERROR] source script not found: {source_script}")
        return 1
    if not pdf_script.exists():
        print(f"[ERROR] pdf script not found: {pdf_script}")
        return 1

    run_dir: Path | None = None
    paper_dirs: list[Path] = []
    if args.run_dir.strip():
        run_dir = Path(args.run_dir).expanduser().resolve()
        if not run_dir.exists() or not run_dir.is_dir():
            print(f"[ERROR] run directory not found: {run_dir}")
            return 1
        paper_dirs.extend(discover_paper_dirs(run_dir))

    for paper_dir in args.paper_dir:
        paper_dirs.append(Path(paper_dir).expanduser().resolve())

    if args.paper_dirs_file.strip():
        file_path = Path(args.paper_dirs_file).expanduser().resolve()
        if not file_path.exists():
            print(f"[ERROR] paper-dirs-file not found: {file_path}")
            return 1
        paper_dirs.extend(read_paper_dirs_file(file_path))

    paper_dirs = unique_paths(paper_dirs)
    paper_dirs = [path for path in paper_dirs if is_paper_dir(path)]

    if args.limit > 0:
        paper_dirs = paper_dirs[: args.limit]

    if not paper_dirs:
        print("[ERROR] no valid paper directories found.")
        return 1

    max_workers = max(1, args.max_workers)
    results: list[dict[str, Any]] = []
    failed = 0
    stop_requested = False

    with cf.ThreadPoolExecutor(max_workers=max_workers) as pool:
        future_map = {
            pool.submit(
                process_one_paper,
                args=args,
                source_script=source_script,
                pdf_script=pdf_script,
                paper_dir=paper_dir,
            ): paper_dir
            for paper_dir in paper_dirs
        }
        for fut in cf.as_completed(future_map):
            paper_dir = future_map[fut]
            try:
                item = fut.result()
            except Exception as exc:  # pragma: no cover - defensive
                item = {
                    "paper_dir": str(paper_dir),
                    "artifact_mode": args.artifact,
                    "status": "error",
                    "actions": [],
                    "exception": repr(exc),
                }
            results.append(item)
            if item.get("status") == "error":
                failed += 1
                if not args.continue_on_error:
                    stop_requested = True
            if stop_requested:
                for pending in future_map:
                    pending.cancel()
                break

    results.sort(key=lambda x: x.get("paper_dir", ""))
    status_counter: dict[str, int] = {}
    for item in results:
        status = str(item.get("status", "unknown"))
        status_counter[status] = status_counter.get(status, 0) + 1

    payload = {
        "artifact_mode": args.artifact,
        "run_dir": str(run_dir) if run_dir else "",
        "paper_count": len(results),
        "max_workers": max_workers,
        "language": args.language,
        "status_counter": status_counter,
        "failed_count": failed,
        "stopped_early": stop_requested,
        "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "results": results,
    }

    output_log = args.output_log.strip()
    if not output_log and run_dir is not None:
        output_log = str((run_dir / "download_batch_log.json").resolve())
    if output_log:
        log_path = Path(output_log).expanduser().resolve()
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
        payload["output_log"] = str(log_path)

    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 1 if failed > 0 and not args.continue_on_error else 0


def main() -> None:
    raise SystemExit(run())


if __name__ == "__main__":
    main()
```

