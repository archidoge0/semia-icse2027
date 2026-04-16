---
name: openclaw-reportstudio-community
description: Generate polished, read-only business reports from CSV/XLSX into static deliverables (xlsx+pdf+pptx) using ReportStudio Community. Use when a user says things like “用这个表生成月报/周报/经营分析/PPT+PDF汇报材料”, provides a file path, asks for trends (day/week/month), TopN breakdowns by a dimension/metric, or wants professional exports without hallucinated claims.
---

# openclaw-reportstudio-community

将用户的自然语言需求 + 本地 CSV/XLSX 文件，转成可交付的 **XLSX + PDF + PPTX**（社区版：只读、安全、保守洞察）。

## 工作流（自然语言触发）

### 1) 先把“人话”解析成参数

从用户话里抽取（缺省就用默认）：

- `file`: 输入文件路径（必填）
- `prompt`: 用户意图（必填，原话或等价改写）
- `out_dir`: 输出目录（默认 `./artifacts`）
- `formats`: 默认 `xlsx,pdf,pptx`
- `grain`: `day|week|month`（默认 `month`）
- `dim`: 拆解维度（可选；默认用第一个维度列）
- `measure`: 拆解指标（可选；默认用第一个数值列）
- `topn`: 默认 10
- `time_range`: `YYYY-MM-DD..YYYY-MM-DD`（可选）

如果用户没有给文件路径：先追问“文件在哪里/发我路径”。

### 2) 执行 ReportStudio（不改源文件）

优先用当前 python 环境直接运行：

```bash
python -m reportstudio.cli.main \
  --file <PATH> \
  --prompt "<PROMPT>" \
  --out-dir <OUT_DIR> \
  --formats xlsx,pdf,pptx \
  --topn 10 \
  --grain month
```

需要指定拆解维度/指标时：

```bash
  --dim <DIM_COL> \
  --measure <MEASURE_COL>
```

> 可选：使用 `scripts/run_reportstudio.py` 做一层薄包装，方便做 artifacts 存在性校验与 JSON 捕获。

### 3) 回传“可验收”的结果

- 把 stdout 的 JSON 作为主输出（包含 `artifacts/warnings/tables/meta`）。
- 同时给用户一句人话总结：产物有哪些、是否有 warnings（历史不足/截断/字段未识别等）。

### 4) 保守原则（必须遵守）

- 不编造因果；只输出数据支持的、可量化的结论。
- 历史不足就写 warning，不硬算 DoD/WoW/MoM/YoY。
- 社区版只读：不写 DB、不改源文件、不默认外网。

## 验收

需要验收清单时，读取：`references/acceptance.md`

## [Additional Markdown]

### references/acceptance.md

# 验收清单（OpenClaw skill：openclaw-reportstudio-community）

目标：确保 skill 在“自然语言触发”的情况下，稳定地产出 **xlsx + pdf + pptx**，并且遵守社区版安全边界。

## A. 前置检查

- ReportStudio 本体可运行（在同机 python 环境中可 import / 可执行）。
- 输入文件为 CSV 或 XLSX，路径可读。

建议先在命令行确认一次：

```bash
python -m reportstudio.cli.main --help
```

## B. 自然语言触发（核心验收）

用一段自然语言指令（含文件路径 + 产物要求），例如：

- “用 `./data.xlsx` 生成月报，输出到 `./artifacts`，要 xlsx+pdf+pptx。”
- “用 `sales.csv` 做周报，趋势按 week，拆解维度用 region，指标用 revenue。”

验收点：
1) agent 能自动抽取关键参数：file/prompt/out-dir/formats/grain/dim/measure/topn/time-range
2) 最终运行 ReportStudio 后，返回的 JSON 至少包含：
   - `artifacts[]`（path 存在）
   - `warnings[]`
   - `tables.trend[]` 与 `tables.breakdowns[]`（当 schema 支持时）
   - `meta.kpis`、`meta.grain`

## C. 导出物验收

- XLSX：存在 `Summary/Trend/Breakdowns` sheet
- PPTX：5 张 slide（封面/KPI/趋势/拆解/风险建议）
- PDF：包含 cover + KPI + trend + breakdown + warnings/actions 等结构页面（近似 6 页）

## D. 大数据治理验收

构造 >= 6001 行的日粒度趋势数据，运行后必须满足：
- `warnings` 包含趋势截断提示：
  - `Trend table: exported first 5000 rows (truncated from N).`
- XLSX Trend sheet 顶部包含 NOTE（明确截断）

## E. 安全边界验收

- 输入源文件不被修改（mtime/sha 不变）
- 不做外网请求也可运行
- 不导出 raw 明细 dump（XLSX 只含聚合）

## F. 常见失败模式

- 没有 date 列：趋势/环比会跳过，warnings 必须明确说明
- 没有 numeric 列：KPI/拆解会跳过，warnings 必须明确说明
- previous=0 / total change=0：delta/share 计算会跳过并 warnings


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xutianliang77-create",
  "slug": "openclaw-reportstudio-community",
  "displayName": "openclaw-reportstudio-community",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770807392179,
    "commit": "https://github.com/openclaw/skills/commit/bd3cf628f2aabe43263e391650f81c2e0fa47ccd"
  },
  "history": []
}
```

### scripts/run_reportstudio.py

```python
#!/usr/bin/env python3
"""Thin wrapper to execute ReportStudio Community and capture its JSON output.

This script is meant to be used by the OpenClaw skill workflow so the agent can:
- run ReportStudio deterministically
- validate artifacts exist
- surface warnings clearly

It does NOT modify the input file.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--file", required=True)
    p.add_argument("--prompt", required=True)
    p.add_argument("--out-dir", default="./artifacts")
    p.add_argument("--formats", default="xlsx,pdf,pptx")
    p.add_argument("--topn", type=int, default=10)
    p.add_argument("--grain", choices=["day", "week", "month"], default="month")
    p.add_argument("--dim", default=None)
    p.add_argument("--measure", default=None)
    p.add_argument("--time-range", default=None)
    p.add_argument(
        "--repo-dir",
        default=None,
        help="Path to ReportStudio repo (if omitted, uses current python environment)",
    )
    return p.parse_args()


def main() -> None:
    ns = parse_args()

    cmd = [
        sys.executable,
        "-m",
        "reportstudio.cli.main",
        "--file",
        ns.file,
        "--prompt",
        ns.prompt,
        "--out-dir",
        ns.out_dir,
        "--formats",
        ns.formats,
        "--topn",
        str(ns.topn),
        "--grain",
        ns.grain,
    ]
    if ns.dim:
        cmd += ["--dim", ns.dim]
    if ns.measure:
        cmd += ["--measure", ns.measure]
    if ns.time_range:
        cmd += ["--time-range", ns.time_range]

    cwd = ns.repo_dir or None
    p = subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, text=True)

    payload = json.loads(p.stdout)

    # Basic post-checks: artifacts exist
    for a in payload.get("artifacts", []):
        path = a.get("path")
        if path:
            if not Path(path).exists():
                raise SystemExit(f"Missing artifact: {path}")

    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
```

