---
name: seedance-story-orchestrator
description: Orchestrate script-to-final-video production with a strict stage-gated workflow (outline → episode_plan → storyboard → storyboard_images → render), using Seedream image generation, Seedance multi-shot rendering, checkpoint-based confirmation/resume, and optional FFmpeg concatenation. Use when converting txt/json/staged artifacts into storyboard videos and a final merged mp4.
---

# Seedance Story Orchestrator (v0.2.0-phase1)

阶段性方案（Phase 1）：
- 上层编排：`seedance-story-orchestrator`
- 下层执行：`seedance-video-generation/seedance.py`

以“可审计、可恢复、可控推进”为第一目标。

## Workflow（严格关卡）

固定阶段顺序：

`outline -> episode_plan -> storyboard -> storyboard_images -> render`

规则：
1. 每阶段执行后写入 `checkpoint-{stage}.json`，默认 `confirmed=false`
2. 未确认时，`run` 会立即停止并返回：
   - `pending_confirmation_stage`
   - `next_action`
3. 必须 `confirm --stage <stage>` 后再继续下一阶段

## Prerequisites

- Python 3.8+
- `seedance-video-generation` skill（必须可访问 `seedance.py`）
- `ARK_API_KEY`
- FFmpeg（用于拼接最终视频）

## Quick Start（推荐）

```bash
# 1) 运行到 render（会在每个关卡停下）
python3 {baseDir}/scripts/run_story.py run \
  --project-dir {baseDir}/outputs/my-project \
  --input-file /path/to/story.txt \
  --stage render

# 2) 按提示确认阶段（示例）
python3 {baseDir}/scripts/run_story.py confirm \
  --project-dir {baseDir}/outputs/my-project \
  --stage outline

# 3) 查看整体状态
python3 {baseDir}/scripts/run_story.py status \
  --project-dir {baseDir}/outputs/my-project
```

## End-to-End（从剧本到成片）

```bash
# 首次运行（会停在 outline）
python3 {baseDir}/scripts/run_story.py run \
  --project-dir ./my-project \
  --input-file ./story.txt \
  --stage render

# 逐关确认并继续
python3 {baseDir}/scripts/run_story.py confirm --project-dir ./my-project --stage outline
python3 {baseDir}/scripts/run_story.py run --project-dir ./my-project --stage render

python3 {baseDir}/scripts/run_story.py confirm --project-dir ./my-project --stage episode_plan
python3 {baseDir}/scripts/run_story.py run --project-dir ./my-project --stage render

python3 {baseDir}/scripts/run_story.py confirm --project-dir ./my-project --stage storyboard
python3 {baseDir}/scripts/run_story.py run --project-dir ./my-project --stage render

python3 {baseDir}/scripts/run_story.py confirm --project-dir ./my-project --stage storyboard_images
python3 {baseDir}/scripts/run_story.py run --project-dir ./my-project --stage render

python3 {baseDir}/scripts/run_story.py confirm --project-dir ./my-project --stage render
```

最终视频路径：
`./my-project/videos/run-YYYYMMDD-HHMMSS/final-video.mp4`

## Input Modes

### 1) 非结构化输入（默认推荐：sub-agent-first）

```bash
# 先生成 sub-agent 任务
python3 {baseDir}/scripts/build_subagent_task.py \
  --input-file /path/to/raw.txt \
  --output {baseDir}/outputs/subagent-task.txt

# 用 sessions_spawn 执行后，拿到结构化 JSON，再喂给 prepare
python3 {baseDir}/scripts/prepare_storyboard.py \
  --input-file /path/to/subagent-output.json \
  --output-dir {baseDir}/outputs
```

### 2) 直接文本/JSON输入

```bash
python3 {baseDir}/scripts/prepare_storyboard.py \
  --input-file /path/to/story.txt \
  --output-dir {baseDir}/outputs
```

### 3) staged artifacts 输入

```bash
python3 {baseDir}/scripts/prepare_storyboard.py \
  --staged-artifacts /path/to/staged-artifacts.v1.json \
  --output-dir {baseDir}/outputs
```

## Core Commands

### Prepare

```bash
python3 {baseDir}/scripts/prepare_storyboard.py \
  --input-file /path/to/story.txt \
  --output-dir {baseDir}/outputs
```

### Storyboard Images（Seedream）

```bash
python3 {baseDir}/scripts/seedream_image.py storyboard \
  --storyboard /path/to/storyboard.draft.v1.json \
  --output-dir {baseDir}/outputs/images
```

### Render Videos（Seedance）

```bash
python3 {baseDir}/scripts/orchestrate_story.py run \
  --storyboard /path/to/storyboard.draft.v1.json \
  --output-dir {baseDir}/outputs/videos
```

### Concat Final Video

```bash
python3 {baseDir}/scripts/concat_videos.py \
  --run-dir {baseDir}/outputs/videos/run-YYYYMMDD-HHMMSS
```

## Artifacts

主要产物：
- `plan-*/storyboard.draft.v1.json`
- `plan-*/assets.v1.json`
- `plan-*/staged-artifacts.v1.json`
- `checkpoint-{stage}.json`
- `videos/run-*/result-index.json`
- `videos/run-*/run-summary.json`
- `videos/run-*/final-video.mp4`

## Schemas & References

- `references/storyboard-v1.schema.json`
- `references/assets-v1.schema.json`
- `references/staged-artifacts-v1.schema.json`
- `references/subagent-parser-contract.md`
- `docs/design-doc-v0.2.0-phase1.md`
- `docs/logic-flow-v0.2.0-phase1.md`

## Notes (Phase 1)

- 当前是阶段性方案：优先可控、可恢复、可审计
- 自动“回传最终视频到会话”不在本阶段强制实现（可在 Phase 2 增加）
- `run_story.py` 已内置混合日志 JSON 解析与严格关卡机制

## [Additional Markdown]

### docs/design-doc-v0.2.0-phase1.md

# Seedance Story Orchestrator 设计文档（阶段性方案）

版本：v0.2.0-phase1  
状态：Draft（等待 Kenny 确认后冻结）

---

## 1. 背景与目标

`seedance-video-generation` 本身擅长**单镜头**生成，但在“剧本到成片”场景中，仍需要一个上层导演做：

1. 多镜头结构化解析（文本/混合输入）
2. 分阶段产物管理（staged artifacts）
3. 镜头级调度与结果索引
4. 自动拼接与最终交付

本方案将 `seedance-story-orchestrator` 定义为“上层编排器”，`seedance-video-generation` 作为“底层执行引擎”。

---

## 2. 范围（Phase 1）

### 2.1 In Scope（本阶段覆盖）

- 输入：txt / json / staged artifacts
- 解析：sub-agent-first（契约化输出），规则解析兜底
- 中间产物：outline / episode_plan / subject_catalog / scene_catalog / storyboard / assets
- 渲染：分镜视频串行生成（支持 dry-run）
- 拼接：FFmpeg concat 生成 `final-video.mp4`
- 状态机：严格 stage-gating（每阶段必须 confirm）
- 可恢复：通过 `project_dir` + checkpoint 续跑

### 2.2 Out of Scope（本阶段不覆盖）

- 完整自动发布到外部平台（如 Feishu/Discord 自动上传）
- 独立 TTS 管线（当前沿用 Seedance `generate_audio`）
- 高级资产库（角色长期记忆、风格库多项目复用）

---

## 3. 设计原则

1. **可验证优先**：每阶段产物落盘，便于审计与回放。
2. **失败可恢复**：任何阶段失败不破坏已确认阶段。
3. **解析鲁棒性优先**：混合 stdout 的 JSON 解析必须稳健。
4. **确认即关卡**：未 confirm 不允许推进下一阶段。
5. **最小惊讶**：路径、命令、产物命名保持一致与可预期。

---

## 4. 核心架构

### 4.1 组件

- `scripts/prepare_storyboard.py`
  - 输入解析
  - staged artifacts 合并
  - 生成 `storyboard.draft.v1.json` / `assets.v1.json` 等

- `scripts/seedream_image.py`
  - 根据 storyboard 的 `image_prompt` 产出分镜图（可 dry-run）

- `scripts/orchestrate_story.py`
  - 调用 `seedance.py create` 执行镜头级视频生成
  - 输出 `run-summary.json` / `result-index.json` / `result-index.md`

- `scripts/concat_videos.py`
  - 基于镜头输出进行 FFmpeg concat，生成最终视频

- `scripts/run_story.py`
  - 状态机总控（run / confirm / status）
  - 执行阶段推进、checkpoint 管理、自动拼接

### 4.2 关键依赖

- `seedance-video-generation/seedance.py`
- FFmpeg
- `ARK_API_KEY`

---

## 5. 数据模型与产物

### 5.1 规范文件

- `references/storyboard-v1.schema.json`
- `references/assets-v1.schema.json`
- `references/staged-artifacts-v1.schema.json`

### 5.2 主要产物

- `plan-*/storyboard.draft.v1.json`
- `plan-*/assets.v1.json`
- `plan-*/staged-artifacts.v1.json`
- `images/*`
- `videos/run-*/shot-*.json|mp4`
- `videos/run-*/final-video.mp4`
- `checkpoint-*.json`

---

## 6. 状态机（Stage-Gated Workflow）

阶段顺序：

1. `outline`
2. `episode_plan`
3. `storyboard`
4. `storyboard_images`
5. `render`

规则：

- 每阶段执行后默认 `confirmed=false`
- 必须执行 `confirm --stage <stage>` 才可继续
- 若检测到任一已存在但未确认的 checkpoint，流程立即停止并返回 `next_action`

---

## 7. 关键修复（纳入本阶段基线）

### 7.1 Fix A：assets 合并空指针

- 问题：`merge_staged_into_primary` 在 `None` 上写入
- 修复：引入 `primary_assets` 参数，统一 `merged_assets` 路径；补 staged-only 输入处理

### 7.2 Fix B：子进程输出混合日志导致 JSON 解析失败

- 问题：`json.loads(stdout)` 对日志+JSON混合文本失败
- 修复：`parse_last_json()` 提取最后一个有效 JSON 对象

### 7.3 Fix C：确认关卡未生效

- 问题：阶段虽生成 checkpoint，但流程仍自动往下跑
- 修复：`run_stages()` 内新增“未确认即中断”逻辑，并输出 `pending_confirmation_stage` + `next_action`

### 7.4 Fix D：outline 产物强依赖导致误失败

- 问题：某些输入不产生 `outline.v1.json` 即失败
- 修复：outline 文件降级为可选，不阻断流程

### 7.5 Fix E：`status/confirm` 命令读取 `project_id` 异常

- 问题：`args.project_id` 仅 run 子命令存在
- 修复：将 `project_id` 读取限定在 run 分支

---

## 8. CLI 交互契约

### 8.1 run

```bash
python3 scripts/run_story.py run \
  --project-dir /tmp/seedance_proj \
  --input-file /tmp/story.txt \
  --stage render \
  --dry-run
```

返回字段（摘要）：

- `stages_run`
- `pending_confirmation_stage`
- `ready_to_continue`
- `next_action`

### 8.2 confirm

```bash
python3 scripts/run_story.py confirm \
  --project-dir /tmp/seedance_proj \
  --stage outline
```

### 8.3 status

```bash
python3 scripts/run_story.py status --project-dir /tmp/seedance_proj
```

---

## 9. 失败处理与恢复

- 单阶段失败：保留历史产物与 checkpoint，不回滚文件
- 重新执行：同 `project_dir` 下从未确认阶段继续
- 渲染失败：可选 `--continue-on-error`（尽可能完成可执行镜头）

---

## 10. 质量门禁（发布前）

1. `python3 -m py_compile scripts/*.py`
2. 文本输入 dry-run 走通到首个关卡
3. `confirm + run` 多次推进验证 stage-gating
4. `orchestrate_story.py run --dry-run` 输出可被 `parse_last_json` 解析
5. `concat_videos.py` 在有镜头输入时可输出 `final-video.mp4`

---

## 11. 后续规划（Phase 2 建议）

1. Preflight 检查器：运行前统一检测 `ARK_API_KEY` / FFmpeg / seedance skill
2. 自动回传：将最终视频自动发送到当前 OpenClaw 会话
3. 渲染并发与速率控制：可配置并发镜头渲染
4. 场景资产缓存：跨项目复用角色/风格

---

## 12. 新 Logic Flow（文档内嵌版）

```text
[User Script Input]
      |
      v
[run_story.py run]
      |
      +--> Stage 1: outline (prepare_storyboard)
      |         |
      |         +--> write checkpoint-outline (confirmed=false)
      |         +--> STOP (wait confirm)
      |
      +--> confirm outline
      |
      +--> Stage 2: episode_plan (artifact check)
      |         |
      |         +--> checkpoint-episode_plan(false)
      |         +--> STOP (wait confirm)
      |
      +--> confirm episode_plan
      |
      +--> Stage 3: storyboard (draft check)
      |         |
      |         +--> checkpoint-storyboard(false)
      |         +--> STOP (wait confirm)
      |
      +--> confirm storyboard
      |
      +--> Stage 4: storyboard_images (seedream_image)
      |         |
      |         +--> checkpoint-storyboard_images(false)
      |         +--> STOP (wait confirm)
      |
      +--> confirm storyboard_images
      |
      +--> Stage 5: render (orchestrate_story)
                |
                +--> optional concat_videos -> final-video.mp4
                +--> checkpoint-render(false)
                +--> STOP (wait confirm)

Any stage found unconfirmed? --> immediate STOP + next_action
```

---

## 13. 兼容性声明

- 当前方案是**阶段性方案**：优先可控、可审计、可恢复。
- 在 Kenny 确认本文档后，可删除 docs 目录旧版本文档，仅保留本版与后续增量文档。

### docs/logic-flow-v0.2.0-phase1.md

# Logic Flow v0.2.0-phase1 (Stage-Gated)

## 1) High-Level

```text
Input (txt/json/staged)
   -> Prepare (storyboard/assets/staged artifacts)
   -> Confirm Gate
   -> Storyboard Images
   -> Confirm Gate
   -> Render Shots
   -> Concat Final Video
   -> Confirm Gate
   -> Delivery Ready
```

## 2) Detailed Flow

```text
┌────────────────────────────────────────────────────────────────┐
│ Command: run_story.py run --project-dir ... --stage render    │
└────────────────────────────────────────────────────────────────┘
                     │
                     v
          [Load existing checkpoints]
                     │
                     ├─ if any checkpoint exists && confirmed=false
                     │      -> STOP
                     │      -> return pending_confirmation_stage + next_action
                     │
                     v
┌─────────────────────────── Stage 1: outline ───────────────────────────┐
│ call prepare_storyboard.py                                              │
│ outputs: storyboard.draft / assets / parse-report / staged-artifacts    │
│ write checkpoint-outline (confirmed=false)                              │
└──────────────────────────────────────────────────────────────────────────┘
                     │
                     v
                 STOP (wait confirm outline)
                     │
                     v
┌──────────────────────── Stage 2: episode_plan ──────────────────────────┐
│ validate episode-plan artifact exists                                   │
│ write checkpoint-episode_plan (confirmed=false)                         │
└──────────────────────────────────────────────────────────────────────────┘
                     │
                     v
              STOP (wait confirm episode_plan)
                     │
                     v
┌────────────────────────── Stage 3: storyboard ──────────────────────────┐
│ validate storyboard draft exists                                        │
│ write checkpoint-storyboard (confirmed=false)                           │
└──────────────────────────────────────────────────────────────────────────┘
                     │
                     v
               STOP (wait confirm storyboard)
                     │
                     v
┌─────────────────────── Stage 4: storyboard_images ──────────────────────┐
│ call seedream_image.py storyboard ...                                   │
│ write checkpoint-storyboard_images (confirmed=false)                    │
└──────────────────────────────────────────────────────────────────────────┘
                     │
                     v
            STOP (wait confirm storyboard_images)
                     │
                     v
┌──────────────────────────── Stage 5: render ────────────────────────────┐
│ call orchestrate_story.py run ...                                       │
│ parse mixed stdout via parse_last_json()                                │
│ optional: concat_videos.py -> final-video.mp4                           │
│ write checkpoint-render (confirmed=false)                               │
└──────────────────────────────────────────────────────────────────────────┘
                     │
                     v
                 STOP (wait confirm render)
```

## 3) Confirm Flow

```text
run_story.py confirm --stage <stage>
  -> write checkpoint-<stage>.json { confirmed: true, timestamp, notes }
  -> run run_story.py run again to continue next stage
```

## 4) Status Flow

```text
run_story.py status --project-dir <dir>
  -> aggregate checkpoint-outline ... checkpoint-render
  -> output each stage confirmed/timestamp/notes
```

## 5) Failure & Recovery

- Any stage failure does not delete artifacts.
- Re-run with same `project_dir`.
- Workflow resumes from first unconfirmed stage.

### references/subagent-parser-contract.md

# Sub-Agent Parser Contract (v0.1)

Use this contract when delegating non-JSON script parsing to a sub-agent.

## Goal

Convert raw user input (text/txt/markdown/partial json) into:

1. `storyboard` (`storyboard.v1`)
2. `assets` (`assets.v1`)
3. `parse_report`

Return a **single JSON object** only.

## Required Output Shape

```json
{
  "storyboard": {
    "version": "storyboard.v1",
    "project_id": "string",
    "global": {
      "model": "doubao-seedance-1-5-pro-251215",
      "image_model": "doubao-seedream-5-0-260128",
      "ratio": "16:9",
      "duration": 5,
      "resolution": "720p",
      "generate_audio": true,
      "return_last_frame": false
    },
    "continuity": {
      "mode": "style-anchor",
      "chain_last_frame": false
    },
    "prompt_policy": {
      "exclude_control_fields_from_model_prompt": true,
      "inject_global_capsule_each_shot": true,
      "optimization_level": "balanced"
    },
    "shots": [
      {
        "id": "s01-01",
        "title": "scene title",
        "prompt": "model-visible prompt only",
        "ratio": "16:9",
        "duration": 5,
        "resolution": "480p",
        "draft": true,
        "return_last_frame": true,
        "generate_audio": true,
        "meta": {
          "source_raw_id": "S1-01"
        }
      }
    ]
  },
  "assets": {
    "assets_version": "assets.v1",
    "project_id": "string",
    "style_capsule": {
      "summary": "string",
      "visual_rules": ["string"],
      "raw_style_text": "string"
    },
    "characters": [
      {
        "id": "char-xxx",
        "name": "xxx",
        "description": "string"
      }
    ]
  },
  "parse_report": {
    "input_type": "text|txt|json",
    "shots_detected": 0,
    "characters_detected": 0,
    "warnings": ["string"],
    "inferred_fields": ["string"]
  }
}
```

## Parsing Rules

1. Preserve user intent; optimize wording for video generation clarity.
2. Keep control metadata out of model-visible shot prompt.
3. For Chinese in-frame text, explicitly request legibility and no garbling.
4. Include global style + character anchors in each shot prompt as needed.
5. If continuity is uncertain, default to `style-anchor` and `chain_last_frame=false`.
6. If user explicitly requests chaining (`first_frame=上一条last_frame`), set `chain_last_frame=true`.

## Prompt Template (for parent agent)

Use this when spawning sub-agent:

```text
你是 storyboard 解析子代理。请将下面的原始输入解析为严格 JSON，输出必须符合以下结构：
- storyboard (version=storyboard.v1)
- assets (assets_version=assets.v1)
- parse_report

约束：
1) 仅输出 JSON，不要 markdown。
2) model 使用 doubao-seedance-1-5-pro-251215。
3) image_model 使用 doubao-seedream-5-0-260128。
4) continuity 默认 mode=style-anchor。
5) 画内中文文字要强调“清晰可读、无乱码”。
6) 不要把“模型参数/输出尾帧/首帧来源”等控制字段直接拼进 prompt。

原始输入如下：
<<<RAW_INPUT>>>
{raw_input_here}
<<<END_RAW_INPUT>>>
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kkenny0",
  "slug": "seedance-story-orchestrator",
  "displayName": "Seedance Video Generation Extension",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1772009247653,
    "commit": "https://github.com/openclaw/skills/commit/044d6f3f94c33e2d40ab840365c143b946a664d7"
  },
  "history": []
}
```

### examples/resume-summary-sample.json

```json
{
  "version": "orchestrator-run.v1",
  "run_id": "sample-run-0001",
  "project_id": "explainer-comic-demo",
  "results": [
    {
      "shot_id": "s01",
      "task_id": "task-s01-ok",
      "status": "succeeded",
      "video_url": "https://example.invalid/s01.mp4",
      "last_frame_url": "https://example.invalid/s01-last.jpg",
      "output_file": "outputs/sample/s01.mp4",
      "retries_used": 0
    },
    {
      "shot_id": "s02",
      "task_id": "task-s02-fail",
      "status": "failed",
      "error": "mock"
    }
  ]
}
```

### examples/storyboard-demo.v1.json

```json
{
  "version": "storyboard.v1",
  "project_id": "explainer-comic-demo",
  "global": {
    "model": "doubao-seedance-1-5-pro-251215",
    "ratio": "9:16",
    "duration": 5,
    "resolution": "720p",
    "generate_audio": true,
    "return_last_frame": true,
    "service_tier": "default"
  },
  "continuity": {
    "chain_last_frame": true
  },
  "shots": [
    {
      "id": "s01",
      "prompt": "解说漫画风格，雨夜城市远景，镜头推进到主角办公室窗边，紧张氛围，动态光影"
    },
    {
      "id": "s02",
      "prompt": "延续上一镜头，主角转身看向镜头，神情从疑惑到坚定，背景仍是夜雨霓虹"
    },
    {
      "id": "s03",
      "prompt": "延续角色与场景一致性，主角指向屏幕上的关键数据图，镜头轻微推近，漫画分镜感"
    }
  ]
}
```

### examples/subagent-output-sample.json

```json
{
  "storyboard": {
    "version": "storyboard.v1",
    "project_id": "subagent-sample",
    "global": {
      "model": "doubao-seedance-1-5-pro-251215",
      "image_model": "doubao-seedream-5-0-260128",
      "ratio": "16:9",
      "duration": 5,
      "resolution": "720p",
      "generate_audio": true,
      "return_last_frame": false
    },
    "continuity": {
      "mode": "style-anchor",
      "chain_last_frame": false
    },
    "prompt_policy": {
      "exclude_control_fields_from_model_prompt": true,
      "inject_global_capsule_each_shot": true,
      "optimization_level": "balanced"
    },
    "shots": [
      {
        "id": "s01-01",
        "title": "示例镜头",
        "prompt": "末世科幻街头，人物左手腕青蓝色全息倒计时，电影感写实风格",
        "ratio": "16:9",
        "duration": 5,
        "resolution": "720p",
        "draft": true,
        "return_last_frame": true,
        "generate_audio": true
      }
    ]
  },
  "assets": {
    "assets_version": "assets.v1",
    "project_id": "subagent-sample",
    "style_capsule": {
      "summary": "末世科幻冷色调",
      "visual_rules": ["左手腕青蓝色全息倒计时"],
      "raw_style_text": "末世科幻冷色调"
    },
    "characters": []
  },
  "parse_report": {
    "input_type": "json-subagent",
    "shots_detected": 1,
    "characters_detected": 0,
    "warnings": [],
    "inferred_fields": []
  }
}
```

### references/assets-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.com/assets-v1.schema.json",
  "title": "Story Orchestrator Assets v1",
  "type": "object",
  "required": ["assets_version", "project_id", "style_capsule", "characters"],
  "properties": {
    "assets_version": { "const": "assets.v1" },
    "project_id": { "type": "string" },
    "style_capsule": {
      "type": "object",
      "required": ["summary", "visual_rules", "raw_style_text"],
      "properties": {
        "summary": { "type": "string" },
        "visual_rules": { "type": "array", "items": { "type": "string" } },
        "raw_style_text": { "type": "string" }
      },
      "additionalProperties": true
    },
    "characters": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["id", "name", "description"],
        "properties": {
          "id": { "type": "string" },
          "name": { "type": "string" },
          "description": { "type": "string" },
          "reference_images": { "type": "array", "items": { "type": "string" } }
        },
        "additionalProperties": true
      }
    }
  },
  "additionalProperties": true
}
```

### references/staged-artifacts-v1.schema.json

```json
{
  "version": "staged-artifacts.v1",
  "project_id": "seedance-orchestrator",
  "outline": {
    "episode_count": 0,
    "genre": "",
    "duration_minutes": 0,
    "summary": ""
  },
  "episode_plan": {
    "episode_id": "",
    "scene_count": 0,
    "characters": [],
    "main_conflict": ""
  },
  "subject_catalog": {
    "project_id": "seedance-orchestrator",
    "subjects": []
  },
  "scene_catalog": {
    "project_id": "seedance-orchestrator",
    "scenes": []
  },
  "storyboard": {
    "version": "storyboard.v1",
    "project_id": "string",
    "global": {},
    "continuity": {},
    "shots": []
  }
}
```

### references/storyboard-v1.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://example.com/seedance-storyboard-v1.schema.json",
  "title": "Seedance Storyboard v1",
  "type": "object",
  "required": ["version", "shots"],
  "properties": {
    "version": { "const": "storyboard.v1" },
    "project_id": { "type": "string" },
    "global": {
      "type": "object",
      "properties": {
        "model": { "type": "string" },
        "ratio": { "type": "string", "enum": ["16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive"] },
        "duration": { "type": "integer", "minimum": -1, "maximum": 12 },
        "resolution": { "type": "string", "enum": ["480p", "720p", "1080p"] },
        "generate_audio": { "type": "boolean" },
        "draft": { "type": "boolean" },
        "return_last_frame": { "type": "boolean" },
        "service_tier": { "type": "string", "enum": ["default", "flex"] },
        "seed": { "type": "integer" }
      },
      "additionalProperties": true
    },
    "continuity": {
      "type": "object",
      "properties": {
        "chain_last_frame": { "type": "boolean" }
      },
      "additionalProperties": true
    },
    "shots": {
      "type": "array",
      "minItems": 1,
      "items": {
        "type": "object",
        "required": ["id"],
        "properties": {
          "id": { "type": "string" },
          "prompt": { "type": "string" },
          "image": { "type": "string" },
          "first_frame": { "type": "string" },
          "last_frame": { "type": "string" },
          "ref_images": { "type": "array", "items": { "type": "string" }, "maxItems": 4 },
          "model": { "type": "string" },
          "ratio": { "type": "string" },
          "duration": { "type": "integer" },
          "resolution": { "type": "string" },
          "generate_audio": { "type": "boolean" },
          "draft": { "type": "boolean" },
          "return_last_frame": { "type": "boolean" },
          "service_tier": { "type": "string" },
          "seed": { "type": "integer" },
          "camera_fixed": { "type": "boolean" },
          "watermark": { "type": "boolean" }
        },
        "additionalProperties": true
      }
    }
  },
  "additionalProperties": true
}
```

### scripts/build_subagent_task.py

```python
#!/usr/bin/env python3
"""Build sub-agent parsing task prompt from raw input + contract.

This helper prepares a deterministic task payload for sessions_spawn.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def load_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build sub-agent parser task prompt")
    parser.add_argument("--input-file", required=True, help="Raw input text/txt/md/json file")
    parser.add_argument("--contract-file", required=True, help="Path to subagent-parser-contract.md")
    parser.add_argument("--output", help="Write prompt to this file")
    parser.add_argument("--project-id", default="", help="Optional project id hint")
    args = parser.parse_args()

    raw_input = load_text(Path(args.input_file).expanduser()).strip()
    contract = load_text(Path(args.contract_file).expanduser()).strip()

    prompt = f"""你是 storyboard 解析子代理。请严格根据以下契约输出 JSON。

[Contract]
{contract}

[Extra Requirements]
1) 仅输出 JSON，不要 markdown，不要解释。
2) 模型默认：video=doubao-seedance-1-5-pro-251215, image=doubao-seedream-5-0-260128。
3) continuity 默认 mode=style-anchor，除非原文明确要求 chain-last-frame。
4) 画内中文文字请强化“清晰可读、无乱码”。
5) 若 project_id 缺失，使用: {args.project_id or 'story-auto'}。

[Raw Input]
<<<RAW_INPUT>>>
{raw_input}
<<<END_RAW_INPUT>>>
"""

    if args.output:
        out_path = Path(args.output).expanduser()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(prompt, encoding="utf-8")
        print(str(out_path))
    else:
        print(prompt)


if __name__ == "__main__":
    main()
```

### scripts/concat_videos.py

```python
#!/usr/bin/env python3
"""Concatenate multiple video clips into a final video.

Uses FFmpeg for concatenation. Supports both copy mode (fast) and re-encode mode.

Usage:
    python3 scripts/concat_videos.py \
        --run-dir outputs/videos/run-20260224-223000 \
        --output final-video.mp4

    python3 scripts/concat_videos.py \
        --videos clip1.mp4 clip2.mp4 clip3.mp4 \
        --output final-video.mp4
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional


class ConcatError(Exception):
    pass


def find_ffmpeg() -> str:
    """Find ffmpeg executable."""
    # Try common locations
    candidates = [
        "ffmpeg",
        "/usr/local/bin/ffmpeg",
        "/usr/bin/ffmpeg",
        "/opt/homebrew/bin/ffmpeg",
    ]
    
    for cmd in candidates:
        try:
            result = subprocess.run(
                [cmd, "-version"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0:
                return cmd
        except (subprocess.SubprocessError, FileNotFoundError):
            continue
    
    raise ConcatError(
        "FFmpeg not found. Please install FFmpeg:\n"
        "  macOS: brew install ffmpeg\n"
        "  Ubuntu: sudo apt install ffmpeg\n"
        "  Windows: choco install ffmpeg"
    )


def get_video_files_from_run_dir(run_dir: Path) -> List[Path]:
    """Extract video file paths from run directory, sorted by shot order."""
    # Read run-summary.json to get correct order
    summary_path = run_dir / "run-summary.json"
    if summary_path.exists():
        with open(summary_path, "r", encoding="utf-8") as f:
            summary = json.load(f)
        
        results = summary.get("results", [])
        video_files = []
        for r in results:
            output_file = r.get("output_file", "")
            if output_file and Path(output_file).exists():
                video_files.append(Path(output_file))
        return video_files
    
    # Fallback: glob and sort by filename
    video_files = sorted(run_dir.glob("*.mp4"))
    return video_files


def get_video_duration(video_path: Path, ffmpeg_cmd: str) -> float:
    """Get video duration in seconds using ffprobe."""
    cmd = [
        ffmpeg_cmd.replace("ffmpeg", "ffprobe"),
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return float(result.stdout.strip())
    except (subprocess.SubprocessError, ValueError):
        pass
    
    return 0.0


def concat_videos(
    video_files: List[Path],
    output_path: Path,
    ffmpeg_cmd: str,
    re_encode: bool = False,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Concatenate video files using FFmpeg concat demuxer."""
    
    if not video_files:
        raise ConcatError("No video files to concatenate")
    
    # Verify all files exist
    missing = [str(v) for v in video_files if not v.exists()]
    if missing:
        raise ConcatError(f"Missing video files: {', '.join(missing)}")
    
    # Create file list for concat demuxer
    output_path = output_path.resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    filelist_path = output_path.parent / f"concat-filelist-{datetime.now().strftime('%Y%m%d%H%M%S')}.txt"
    
    with open(filelist_path, "w", encoding="utf-8") as f:
        for video in video_files:
            # Escape single quotes in path
            safe_path = str(video.resolve()).replace("'", "'\\''")
            f.write(f"file '{safe_path}'\n")
    
    # Build FFmpeg command
    if re_encode:
        # Re-encode for compatibility (slower but more reliable)
        cmd = [
            ffmpeg_cmd,
            "-f", "concat",
            "-safe", "0",
            "-i", str(filelist_path),
            "-c:v", "libx264",
            "-c:a", "aac",
            "-movflags", "+faststart",
            "-y",
            str(output_path),
        ]
    else:
        # Stream copy (fast, but requires same codec)
        cmd = [
            ffmpeg_cmd,
            "-f", "concat",
            "-safe", "0",
            "-i", str(filelist_path),
            "-c", "copy",
            "-movflags", "+faststart",
            "-y",
            str(output_path),
        ]
    
    if dry_run:
        # Calculate total duration
        total_duration = sum(get_video_duration(v, ffmpeg_cmd) for v in video_files)
        
        return {
            "dry_run": True,
            "command": " ".join(cmd),
            "video_count": len(video_files),
            "total_duration_seconds": total_duration,
            "output_path": str(output_path),
            "filelist_path": str(filelist_path),
        }
    
    # Run FFmpeg
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=3600,  # 1 hour max
        )
        
        if result.returncode != 0:
            raise ConcatError(f"FFmpeg failed:\n{result.stderr}")
        
    except subprocess.TimeoutExpired:
        raise ConcatError("FFmpeg timeout (exceeded 1 hour)")
    
    finally:
        # Clean up file list
        if filelist_path.exists():
            filelist_path.unlink()
    
    # Get output file info
    output_size = output_path.stat().st_size if output_path.exists() else 0
    output_duration = get_video_duration(output_path, ffmpeg_cmd)
    
    return {
        "ok": True,
        "output_path": str(output_path),
        "video_count": len(video_files),
        "output_size_bytes": output_size,
        "output_duration_seconds": output_duration,
        "re_encoded": re_encode,
    }


def concat_from_run_dir(
    run_dir: Path,
    output_path: Optional[Path],
    ffmpeg_cmd: str,
    re_encode: bool = False,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Concatenate videos from a run directory."""
    
    video_files = get_video_files_from_run_dir(run_dir)
    
    if not video_files:
        raise ConcatError(f"No video files found in: {run_dir}")
    
    # Default output path
    if not output_path:
        output_path = run_dir / "final-video.mp4"
    
    result = concat_videos(
        video_files=video_files,
        output_path=output_path,
        ffmpeg_cmd=ffmpeg_cmd,
        re_encode=re_encode,
        dry_run=dry_run,
    )
    
    result["run_dir"] = str(run_dir)
    result["source_videos"] = [str(v) for v in video_files]
    
    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Concatenate video clips into final video",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # From run directory (auto-detects video order from run-summary.json)
  python3 scripts/concat_videos.py --run-dir outputs/videos/run-20260224-223000

  # From explicit video list
  python3 scripts/concat_videos.py --videos clip1.mp4 clip2.mp4 clip3.mp4 --output final.mp4

  # Re-encode for compatibility
  python3 scripts/concat_videos.py --run-dir outputs/videos/run-xxx --re-encode

  # Dry run
  python3 scripts/concat_videos.py --run-dir outputs/videos/run-xxx --dry-run
""",
    )
    
    # Input options (mutually exclusive)
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--run-dir",
        help="Run directory containing video clips and run-summary.json",
    )
    input_group.add_argument(
        "--videos",
        nargs="+",
        help="List of video files to concatenate (in order)",
    )
    
    # Output options
    parser.add_argument(
        "--output",
        help="Output video path (default: run-dir/final-video.mp4 or concat-output.mp4)",
    )
    parser.add_argument(
        "--re-encode",
        action="store_true",
        help="Re-encode videos for compatibility (slower but more reliable)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview without actually concatenating",
    )
    
    args = parser.parse_args()
    
    # Find FFmpeg
    ffmpeg_cmd = find_ffmpeg()
    
    if args.run_dir:
        run_dir = Path(args.run_dir).expanduser()
        if not run_dir.exists():
            raise ConcatError(f"Run directory not found: {run_dir}")
        
        output_path = Path(args.output).expanduser() if args.output else None
        
        result = concat_from_run_dir(
            run_dir=run_dir,
            output_path=output_path,
            ffmpeg_cmd=ffmpeg_cmd,
            re_encode=args.re_encode,
            dry_run=args.dry_run,
        )
    
    else:
        # Explicit video list
        video_files = [Path(v).expanduser() for v in args.videos]
        
        if args.output:
            output_path = Path(args.output).expanduser()
        else:
            output_path = Path.cwd() / "concat-output.mp4"
        
        result = concat_videos(
            video_files=video_files,
            output_path=output_path,
            ffmpeg_cmd=ffmpeg_cmd,
            re_encode=args.re_encode,
            dry_run=args.dry_run,
        )
        
        result["source_videos"] = [str(v) for v in video_files]
    
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except ConcatError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
```

### scripts/orchestrate_story.py

```python
#!/usr/bin/env python3
"""Seedance Story Orchestrator (v0.1.1)

Orchestrate multi-shot generation by delegating per-shot execution to
seedance-video-generation's seedance.py.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

DEFAULT_MODEL = "doubao-seedance-1-5-pro-251215"
ALLOWED_RATIOS = {"16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive"}
ALLOWED_RES = {"480p", "720p", "1080p"}


class OrchestratorError(Exception):
    pass


@dataclass
class ShotResult:
    shot_id: str
    task_id: str
    status: str
    video_url: str = ""
    last_frame_url: str = ""
    output_file: str = ""
    retries_used: int = 0
    error: str = ""
    skipped: bool = False
    resumed_from_run_id: str = ""


def load_json(path: Path) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def resolve_seedance_script(explicit: Optional[str]) -> Path:
    candidates: List[Path] = []
    if explicit:
        candidates.append(Path(explicit).expanduser())

    env_path = os.environ.get("SEEDANCE_SCRIPT")
    if env_path:
        candidates.append(Path(env_path).expanduser())

    home = Path.home()
    candidates.extend([
        home / ".openclaw" / "skills" / "seedance-video-generation" / "seedance.py",
        Path.cwd() / "skills" / "seedance-video-generation" / "seedance.py",
        Path(__file__).resolve().parent.parent / "seedance-video-generation" / "seedance.py",
    ])

    for candidate in candidates:
        if candidate.exists() and candidate.is_file():
            return candidate.resolve()

    raise OrchestratorError(
        "Cannot find seedance.py. Set --seedance-script or SEEDANCE_SCRIPT, "
        "or install seedance-video-generation under ~/.openclaw/skills."
    )


def validate_storyboard(data: Dict[str, Any]) -> None:
    if data.get("version") != "storyboard.v1":
        raise OrchestratorError("storyboard.version must be 'storyboard.v1'.")

    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        raise OrchestratorError("storyboard.shots must be a non-empty array.")

    seen_ids = set()
    for i, shot in enumerate(shots):
        sid = shot.get("id")
        if not sid:
            raise OrchestratorError(f"shots[{i}] missing required field: id")
        if sid in seen_ids:
            raise OrchestratorError(f"Duplicate shot id: {sid}")
        seen_ids.add(sid)

        ratio = shot.get("ratio")
        if ratio and ratio not in ALLOWED_RATIOS:
            raise OrchestratorError(f"shots[{i}].ratio unsupported: {ratio}")

        resolution = shot.get("resolution")
        if resolution and resolution not in ALLOWED_RES:
            raise OrchestratorError(f"shots[{i}].resolution unsupported: {resolution}")

    global_cfg = data.get("global", {})
    if isinstance(global_cfg, dict):
        ratio = global_cfg.get("ratio")
        if ratio and ratio not in ALLOWED_RATIOS:
            raise OrchestratorError(f"global.ratio unsupported: {ratio}")
        resolution = global_cfg.get("resolution")
        if resolution and resolution not in ALLOWED_RES:
            raise OrchestratorError(f"global.resolution unsupported: {resolution}")


def run_json_command(cmd: List[str]) -> Dict[str, Any]:
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise OrchestratorError(
            f"Command failed ({result.returncode}): {' '.join(cmd)}\n{result.stderr.strip()}"
        )

    stdout = result.stdout.strip()
    if not stdout:
        return {}
    try:
        return json.loads(stdout)
    except json.JSONDecodeError as exc:
        raise OrchestratorError(
            f"Non-JSON output from command: {' '.join(cmd)}\n"
            f"stdout:\n{stdout[:1200]}"
        ) from exc


def bool_str(v: bool) -> str:
    return "true" if v else "false"


def pick_value(shot: Dict[str, Any], global_cfg: Dict[str, Any], key: str, default: Any = None) -> Any:
    if key in shot:
        return shot.get(key)
    if key in global_cfg:
        return global_cfg.get(key)
    return default


def build_create_command(
    seedance_script: Path,
    shot: Dict[str, Any],
    global_cfg: Dict[str, Any],
    injected_first_frame: Optional[str],
) -> List[str]:
    cmd: List[str] = [
        "python3",
        str(seedance_script),
        "create",
    ]

    prompt = shot.get("prompt")
    if prompt:
        cmd.extend(["--prompt", prompt])

    image = shot.get("first_frame") or shot.get("image") or injected_first_frame
    if image:
        cmd.extend(["--image", image])

    last_frame = shot.get("last_frame")
    if last_frame:
        cmd.extend(["--last-frame", last_frame])

    ref_images = shot.get("ref_images")
    if ref_images:
        cmd.append("--ref-images")
        cmd.extend(ref_images)

    model = pick_value(shot, global_cfg, "model", DEFAULT_MODEL)
    if model:
        cmd.extend(["--model", str(model)])

    ratio = pick_value(shot, global_cfg, "ratio")
    if ratio:
        cmd.extend(["--ratio", str(ratio)])

    duration = pick_value(shot, global_cfg, "duration")
    if duration is not None:
        cmd.extend(["--duration", str(duration)])

    resolution = pick_value(shot, global_cfg, "resolution")
    if resolution:
        cmd.extend(["--resolution", str(resolution)])

    seed = pick_value(shot, global_cfg, "seed")
    if seed is not None:
        cmd.extend(["--seed", str(seed)])

    for key, flag in [
        ("camera_fixed", "--camera-fixed"),
        ("watermark", "--watermark"),
        ("generate_audio", "--generate-audio"),
        ("draft", "--draft"),
        ("return_last_frame", "--return-last-frame"),
    ]:
        val = pick_value(shot, global_cfg, key)
        if val is not None:
            cmd.extend([flag, bool_str(bool(val))])

    service_tier = pick_value(shot, global_cfg, "service_tier")
    if service_tier:
        cmd.extend(["--service-tier", str(service_tier)])

    return cmd


def wait_task_status(
    seedance_script: Path,
    task_id: str,
    poll_interval: int,
) -> Dict[str, Any]:
    while True:
        status_json = run_json_command([
            "python3", str(seedance_script), "status", task_id
        ])

        status = status_json.get("status")
        if status in {"succeeded", "failed", "expired", "cancelled"}:
            return status_json

        time.sleep(poll_interval)


def download_video(video_url: str, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(video_url, output_path)


def load_resume_success_map(resume_summary: Optional[Path]) -> Tuple[str, Dict[str, ShotResult]]:
    if not resume_summary:
        return "", {}

    data = load_json(resume_summary)
    run_id = str(data.get("run_id", ""))
    results = data.get("results", [])
    if not isinstance(results, list):
        raise OrchestratorError("resume summary format invalid: results must be an array")

    success_map: Dict[str, ShotResult] = {}
    for item in results:
        if not isinstance(item, dict):
            continue
        shot_id = item.get("shot_id")
        if not shot_id:
            continue
        if item.get("status") != "succeeded":
            continue

        success_map[shot_id] = ShotResult(
            shot_id=shot_id,
            task_id=str(item.get("task_id", "")),
            status="succeeded",
            video_url=str(item.get("video_url", "")),
            last_frame_url=str(item.get("last_frame_url", "")),
            output_file=str(item.get("output_file", "")),
            retries_used=int(item.get("retries_used", 0) or 0),
            skipped=True,
            resumed_from_run_id=run_id,
        )

    return run_id, success_map


def write_result_index(run_dir: Path, run_id: str, project_id: str, results: List[ShotResult]) -> Tuple[Path, Path]:
    by_shot = {
        r.shot_id: {
            "status": r.status,
            "task_id": r.task_id,
            "output_file": r.output_file,
            "output_exists": bool(r.output_file and Path(r.output_file).exists()),
            "video_url": r.video_url,
            "last_frame_url": r.last_frame_url,
            "retries_used": r.retries_used,
            "skipped": r.skipped,
            "resumed_from_run_id": r.resumed_from_run_id,
            "error": r.error,
        }
        for r in results
    }

    index_json = {
        "version": "result-index.v1",
        "run_id": run_id,
        "project_id": project_id,
        "shots_total": len(results),
        "by_shot": by_shot,
    }

    json_path = run_dir / "result-index.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(index_json, f, ensure_ascii=False, indent=2)

    md_path = run_dir / "result-index.md"
    lines = [
        "# Result Index",
        "",
        "| shot_id | status | task_id | output_file | retries | skipped |",
        "|---|---|---|---|---:|---|",
    ]
    for r in results:
        lines.append(
            f"| {r.shot_id} | {r.status} | {r.task_id or '-'} | {r.output_file or '-'} | {r.retries_used} | {'yes' if r.skipped else 'no'} |"
        )

    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    return json_path, md_path


def run_story(
    storyboard_path: Path,
    output_dir: Path,
    seedance_script: Path,
    poll_interval: int,
    max_retries: int,
    retry_backoff_seconds: int,
    retry_backoff_multiplier: float,
    dry_run: bool,
    resume_summary: Optional[Path],
    force_rerun_existing: bool,
    continue_on_error: bool,
) -> Dict[str, Any]:
    data = load_json(storyboard_path)
    validate_storyboard(data)

    global_cfg = data.get("global", {}) if isinstance(data.get("global"), dict) else {}
    continuity = data.get("continuity", {}) if isinstance(data.get("continuity"), dict) else {}
    chain_last_frame = bool(continuity.get("chain_last_frame", False))

    resumed_from_run_id, resume_success_map = load_resume_success_map(resume_summary)

    run_id = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = output_dir / f"run-{run_id}"
    run_dir.mkdir(parents=True, exist_ok=True)

    results: List[ShotResult] = []
    previous_last_frame: Optional[str] = None

    shots: List[Dict[str, Any]] = data["shots"]

    for idx, shot in enumerate(shots, start=1):
        shot_id = shot["id"]

        if not force_rerun_existing and shot_id in resume_success_map:
            reused = resume_success_map[shot_id]
            results.append(reused)
            if reused.last_frame_url:
                previous_last_frame = reused.last_frame_url
            print(f"[RESUME] Shot {idx}/{len(shots)} ({shot_id}) -> reused from run {reused.resumed_from_run_id or 'unknown'}")
            continue

        injected_first_frame = None
        if chain_last_frame and not shot.get("first_frame") and not shot.get("image"):
            injected_first_frame = previous_last_frame

        create_cmd = build_create_command(seedance_script, shot, global_cfg, injected_first_frame)

        if dry_run:
            print(f"[DRY-RUN] Shot {idx}/{len(shots)} ({shot_id})")
            print("  Command:", " ".join(create_cmd))
            results.append(ShotResult(shot_id=shot_id, task_id="DRY_RUN", status="planned"))
            continue

        shot_success = False
        last_error = ""

        for attempt in range(max_retries + 1):
            try:
                print(f"[RUN] Shot {idx}/{len(shots)} ({shot_id}) attempt {attempt + 1}/{max_retries + 1}")

                create_json = run_json_command(create_cmd)
                task_id = create_json.get("task_id") or create_json.get("id")
                if not task_id:
                    raise OrchestratorError(f"Shot {shot_id}: missing task_id in create response")

                status_json = wait_task_status(seedance_script, task_id, poll_interval)
                status = status_json.get("status", "unknown")

                if status != "succeeded":
                    raise OrchestratorError(
                        f"Shot {shot_id}: task {task_id} ended with status={status}"
                    )

                content = status_json.get("content", {})
                video_url = content.get("video_url", "")
                last_frame_url = content.get("last_frame_url", "")

                output_file = ""
                if video_url:
                    filename = f"{idx:02d}-{shot_id}-{task_id}.mp4"
                    output_path = run_dir / filename
                    download_video(video_url, output_path)
                    output_file = str(output_path)

                results.append(
                    ShotResult(
                        shot_id=shot_id,
                        task_id=task_id,
                        status=status,
                        video_url=video_url,
                        last_frame_url=last_frame_url,
                        output_file=output_file,
                        retries_used=attempt,
                    )
                )

                if last_frame_url:
                    previous_last_frame = last_frame_url

                shot_success = True
                break

            except Exception as exc:
                last_error = str(exc)
                if attempt < max_retries:
                    delay = int(retry_backoff_seconds * (retry_backoff_multiplier ** attempt))
                    delay = max(1, delay)
                    print(f"[WARN] Shot {shot_id} failed on attempt {attempt + 1}: {last_error}")
                    print(f"[RETRY] Waiting {delay}s before next attempt...")
                    time.sleep(delay)
                    continue

                results.append(
                    ShotResult(
                        shot_id=shot_id,
                        task_id="",
                        status="failed",
                        retries_used=attempt,
                        error=last_error,
                    )
                )
                print(f"[ERROR] Shot {shot_id} failed after {attempt + 1} attempts")
                break

        if not shot_success and not continue_on_error:
            break

    all_done = len(results) == len(shots)
    all_success = all(r.status in {"succeeded", "planned"} for r in results)
    overall_status = "succeeded" if results and all_done and all_success else "failed"

    index_json_path, index_md_path = write_result_index(
        run_dir=run_dir,
        run_id=run_id,
        project_id=str(data.get("project_id", "")),
        results=results,
    )

    summary = {
        "version": "orchestrator-run.v1",
        "run_id": run_id,
        "project_id": data.get("project_id", ""),
        "storyboard": str(storyboard_path.resolve()),
        "seedance_script": str(seedance_script),
        "overall_status": overall_status,
        "chain_last_frame": chain_last_frame,
        "shots_total": len(shots),
        "shots_done": len(results),
        "resume_summary": str(resume_summary.resolve()) if resume_summary else "",
        "resumed_from_run_id": resumed_from_run_id,
        "index_json": str(index_json_path),
        "index_md": str(index_md_path),
        "results": [r.__dict__ for r in results],
    }

    summary_path = run_dir / "run-summary.json"
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(json.dumps({
        "run_dir": str(run_dir),
        "summary": str(summary_path),
        "index_json": str(index_json_path),
        "index_md": str(index_md_path),
        "overall_status": overall_status,
    }, ensure_ascii=False, indent=2))
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Seedance Story Orchestrator")
    sub = parser.add_subparsers(dest="command")

    p_run = sub.add_parser("run", help="Run storyboard generation")
    p_run.add_argument("--storyboard", required=True, help="Path to storyboard.v1 json")
    p_run.add_argument("--output-dir", default="./outputs", help="Output directory")
    p_run.add_argument("--seedance-script", help="Path to seedance.py")
    p_run.add_argument("--poll-interval", type=int, default=15, help="Poll interval seconds")
    p_run.add_argument("--max-retries", type=int, default=1, help="Retries per shot")
    p_run.add_argument("--retry-backoff-seconds", type=int, default=5, help="Base retry backoff seconds")
    p_run.add_argument("--retry-backoff-multiplier", type=float, default=2.0, help="Retry backoff multiplier")
    p_run.add_argument("--resume-summary", help="Path to previous run-summary.json for resume")
    p_run.add_argument("--force-rerun-existing", action="store_true", help="Ignore resume cache and rerun all shots")
    p_run.add_argument("--continue-on-error", action="store_true", help="Continue remaining shots even if one shot fails")
    p_run.add_argument("--dry-run", action="store_true", help="Print plan only")

    p_validate = sub.add_parser("validate", help="Validate storyboard json")
    p_validate.add_argument("--storyboard", required=True, help="Path to storyboard.v1 json")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "validate":
        data = load_json(Path(args.storyboard).expanduser())
        validate_storyboard(data)
        print(json.dumps({"ok": True, "storyboard": str(Path(args.storyboard).resolve())}, ensure_ascii=False))
        return

    if args.command == "run":
        seedance_script = resolve_seedance_script(args.seedance_script)
        run_story(
            storyboard_path=Path(args.storyboard).expanduser(),
            output_dir=Path(args.output_dir).expanduser(),
            seedance_script=seedance_script,
            poll_interval=max(2, args.poll_interval),
            max_retries=max(0, args.max_retries),
            retry_backoff_seconds=max(1, args.retry_backoff_seconds),
            retry_backoff_multiplier=max(1.0, args.retry_backoff_multiplier),
            dry_run=args.dry_run,
            resume_summary=Path(args.resume_summary).expanduser() if args.resume_summary else None,
            force_rerun_existing=args.force_rerun_existing,
            continue_on_error=args.continue_on_error,
        )
        return


if __name__ == "__main__":
    try:
        main()
    except OrchestratorError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
```

### scripts/prepare_storyboard.py

```python
#!/usr/bin/env python3
"""Prepare storyboard/asset artifacts from unstructured inputs.

v0.1.6-a scope:
- Parse text/txt/json input
- Extract staged artifacts (outline/episode/subject/scene)
- Build storyboard.draft.v1.json + assets.v1.json
- Output independent stage JSON files
- Emit parse-report.md + confirmation-message.md
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

DEFAULT_VIDEO_MODEL = "doubao-seedance-1-5-pro-251215"
DEFAULT_IMAGE_MODEL = "doubao-seedream-5-0-260128"


class PrepareError(Exception):
    pass


def load_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")


def load_json(path: Path) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def detect_input_type(raw: str) -> str:
    txt = raw.strip()
    if not txt:
        return "empty"
    if txt.startswith("{") or txt.startswith("["):
        try:
            json.loads(txt)
            return "json"
        except json.JSONDecodeError:
            return "text"
    return "text"


def to_shot_id(raw_id: str, idx: int) -> str:
    if raw_id:
        m = re.search(r"(\d+)(?:\D+)?(\d+)?", raw_id)
        if m:
            if m.group(2):
                return f"s{int(m.group(1)):02d}-{int(m.group(2)):02d}"
            return f"s{int(m.group(1)):02d}"
    return f"s{idx:02d}"


def parse_outline(raw: str) -> Optional[Dict[str, Any]]:
    """Extract outline from raw text if marked with 【大纲】."""
    m = re.search(r"【\s*大纲\s*】(?P<body>.*?)(?:【\s*单集策划\s*】|【\s*主体列表\s*】|【\s*场景列表\s*】|$)", raw, flags=re.S)
    if not m:
        return None

    body = m.group("body").strip()
    # Try to extract key fields
    title = ""
    summary = ""
    tags = []

    for ln in body.splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if re.match(r"^标题[:：]", ln):
            title = re.split(r"[:：]", ln, 1)[1].strip()
        elif re.match(r"^概述[:：]", ln) or re.match(r"^总结[:：]", ln):
            summary = re.split(r"[:：]", ln, 1)[1].strip()
        elif re.match(r"^标签[:：]", ln) or re.match(r"^tag[:：]", ln, flags=re.I):
            tags_part = re.split(r"[:：]", ln, 1)[1].strip()
            tags = [t.strip() for t in tags_part.split(",")]

    return {
        "version": "outline.v1",
        "title": title,
        "summary": summary or body[:500],
        "tags": tags,
        "raw_text": body,
    }


def parse_episode_plan(raw: str) -> Optional[Dict[str, Any]]:
    """Extract episode plan from raw text if marked with 【单集策划】."""
    m = re.search(r"【\s*单集策划\s*】(?P<body>.*?)(?:【\s*主体列表\s*】|【\s*场景列表\s*】|$)", raw, flags=re.S)
    if not m:
        return None

    body = m.group("body").strip()
    # Parse episode structure
    episodes = []
    current: Optional[Dict[str, Any]] = None

    for ln in body.splitlines():
        ln = ln.strip()
        if not ln:
            continue

        # Detect episode header like "第1集" or "Ep 1"
        m_ep = re.match(r"^(?:第|Ep)\s*(\d+)\s*[集集](.*)", ln)
        if m_ep:
            if current:
                episodes.append(current)
            ep_num = int(m_ep.group(1))
            ep_title = m_ep.group(2).strip() or f"第{ep_num}集"
            current = {
                "id": f"ep-{ep_num:02d}",
                "number": ep_num,
                "title": ep_title,
                "summary": "",
                "shots": [],
            }
            continue

        if current:
            # Try to parse shots with pattern like "S1-01: description"
            m_shot = re.match(r"^([A-Za-z]\d+-\d+)\s*[:：]\s*(.+)", ln)
            if m_shot:
                shot_id = m_shot.group(1)
                shot_desc = m_shot.group(2).strip()
                current["shots"].append({
                    "id": shot_id,
                    "description": shot_desc,
                })
            else:
                # Accumulate summary
                current["summary"] = (current["summary"] + " " + ln).strip()

    if current:
        episodes.append(current)

    return {
        "version": "episode-plan.v1",
        "episodes": episodes,
        "raw_text": body,
    }


def parse_subject_catalog(raw: str) -> Optional[Dict[str, Any]]:
    """Extract subject catalog from raw text if marked with 【主体列表】."""
    m = re.search(r"【\s*主体列表\s*】(?P<body>.*?)(?:【\s*场景列表\s*】|【\s*角色视觉锚定\s*】|$)", raw, flags=re.S)
    if not m:
        return None

    body = m.group("body").strip()
    subjects = []
    current: Optional[Dict[str, Any]] = None

    for ln in body.splitlines():
        ln = ln.strip()
        if not ln:
            continue

        # Detect subject header like "主体: 角色名" or "Subject: Name"
        m_sub = re.match(r"^(?:主体|Subject)[:：]\s*(.+)", ln, flags=re.I)
        if m_sub:
            if current:
                subjects.append(current)
            name = m_sub.group(1).strip()
            current = {
                "id": f"subj-{name}",
                "name": name,
                "type": "character",
                "description": "",
                "traits": [],
            }
            continue

        if current:
            # Trait lines like "- feature"
            if re.match(r"^[-*•]\s+", ln):
                trait = re.sub(r"^[-*•]\s+", "", ln).strip()
                current["traits"].append(trait)
            else:
                current["description"] = (current["description"] + " " + ln).strip()

    if current:
        subjects.append(current)

    return {
        "version": "subject-catalog.v1",
        "subjects": subjects,
        "raw_text": body,
    }


def parse_scene_catalog(raw: str) -> Optional[Dict[str, Any]]:
    """Extract scene catalog from raw text if marked with 【场景列表】."""
    m = re.search(r"【\s*场景列表\s*】(?P<body>.*?)(?:##\s*以下为逐条分镜|【\s*全局世界观|$)", raw, flags=re.S)
    if not m:
        return None

    body = m.group("body").strip()
    scenes = []

    # Parse lines like "Scene 1: Location" or "场景1: 地点"
    for ln in body.splitlines():
        ln = ln.strip()
        if not ln:
            continue

        m_scene = re.match(r"^(?:Scene|场景)\s*(\d+)\s*[:：]\s*(.+)", ln, flags=re.I)
        if m_scene:
            scene_num = int(m_scene.group(1))
            location = m_scene.group(2).strip()
            scenes.append({
                "id": f"scn-{scene_num:02d}",
                "number": scene_num,
                "location": location,
            })

    return {
        "version": "scene-catalog.v1",
        "scenes": scenes,
        "raw_text": body,
    }


def parse_global_capsules(raw: str) -> Tuple[Dict[str, Any], List[str], str]:
    warnings: List[str] = []

    style_section = ""
    m_style = re.search(
        r"【\s*全局世界观与风格设定\s*】(?P<body>.*?)(?:【\s*角色视觉锚定\s*】|##\s*以下为逐条分镜|$)",
        raw,
        flags=re.S,
    )
    if m_style:
        style_section = m_style.group("body").strip()
    else:
        warnings.append("未检测到【全局世界观与风格设定】段落，使用空风格胶囊。")

    role_section = ""
    m_roles = re.search(
        r"【\s*角色视觉锚定\s*】(?P<body>.*?)(?:##\s*以下为逐条分镜|$)",
        raw,
        flags=re.S,
    )
    if m_roles:
        role_section = m_roles.group("body").strip()

    characters: List[Dict[str, Any]] = []
    current: Optional[Dict[str, Any]] = None
    for ln in role_section.splitlines():
        line = ln.strip()
        if not line:
            continue
        m = re.match(r"角色[:：]\s*(.+)", line)
        if m:
            if current:
                current["description"] = "；".join(current.get("_parts", []))
                current.pop("_parts", None)
                characters.append(current)
            name = m.group(1).strip()
            current = {"id": f"char-{name}", "name": name, "_parts": []}
            continue
        if current and re.match(r"^[*\-•]\s+", line):
            current["_parts"].append(re.sub(r"^[*\-•]\s+", "", line))

    if current:
        current["description"] = "；".join(current.get("_parts", []))
        current.pop("_parts", None)
        characters.append(current)

    if role_section and not characters:
        warnings.append("检测到角色段落但未成功解析角色条目。")

    style_rules = [
        re.sub(r"^[*\-•]\s+", "", ln.strip())
        for ln in style_section.splitlines()
        if re.match(r"^[*\-•]\s+", ln.strip())
    ]

    style_capsule = {
        "summary": re.sub(r"\s+", " ", style_section)[:600],
        "visual_rules": style_rules,
        "raw_style_text": style_section,
    }

    return style_capsule, characters, "\n".join(warnings)


def split_shot_blocks(raw: str) -> List[Tuple[str, str]]:
    matches = list(re.finditer(r"【\s*([A-Za-z]\d+-\d+)\s*】", raw))
    blocks: List[Tuple[str, str]] = []

    if matches:
        for i, m in enumerate(matches):
            start = m.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(raw)
            shot_id = m.group(1)
            body = raw[start:end].strip()
            blocks.append((shot_id, body))
        return blocks

    # fallback: split by headings like "场景1" or markdown separators
    chunks = [c.strip() for c in re.split(r"\n\s*---+\s*\n", raw) if c.strip()]
    if len(chunks) > 1:
        for idx, c in enumerate(chunks, start=1):
            blocks.append((f"S1-{idx:02d}", c))
        return blocks

    return [("S1-01", raw.strip())]


def parse_table_field(block: str, key: str) -> str:
    pattern = rf"\|\s*\*\*?{re.escape(key)}\*\*?\s*\|\s*(.*?)\s*\|"
    m = re.search(pattern, block, flags=re.S)
    return m.group(1).strip() if m else ""


def parse_labeled_fields(block: str) -> Dict[str, str]:
    keys = {
        "scene": ["场景", "场景名称"],
        "visual": ["画面内容"],
        "camera": ["镜头语言", "运镜"],
        "audio": ["音频", "音频氛围"],
        "narration": ["旁白"],
        "constraints": ["硬性约束", "约束"],
        "params": ["生成参数", "模型参数"],
    }

    out: Dict[str, str] = {k: "" for k in keys}

    lines = block.splitlines()
    current: Optional[str] = None

    def maybe_label(line: str) -> Optional[str]:
        for k, aliases in keys.items():
            for alias in aliases:
                if re.match(rf"^\s*{re.escape(alias)}\s*[:：]", line):
                    return k
        return None

    for raw_ln in lines:
        ln = raw_ln.strip()
        if not ln:
            continue

        label_key = maybe_label(ln)
        if label_key:
            current = label_key
            val = re.split(r"[:：]", ln, maxsplit=1)[1].strip() if re.search(r"[:：]", ln) else ""
            if val:
                out[current] = (out[current] + "\n" + val).strip() if out[current] else val
            continue

        if current:
            # stop at obvious new section title
            if ln.startswith("##"):
                current = None
                continue
            out[current] = (out[current] + "\n" + ln).strip() if out[current] else ln

    # scene fallback
    if not out["scene"]:
        m_scene = re.search(r"场景\d+\s*[:：]\s*(.+)", block)
        if m_scene:
            out["scene"] = m_scene.group(1).strip()

    return out


def naturalize_constraints(text: str) -> str:
    if not text:
        return ""
    parts = []
    for ln in text.splitlines():
        s = re.sub(r"^[*\-•]\d\)\.(]+\s*", "", ln.strip())
        if s:
            parts.append(s)
    return "；".join(parts)


def infer_resolution(params: str, default: str = "720p") -> str:
    m = re.search(r"(480p|720p|1080p)", params, flags=re.I)
    return m.group(1).lower() if m else default


def infer_ratio(params: str, default: str = "16:9") -> str:
    m = re.search(r"(16:9|4:3|1:1|3:4|9:16|21:9|adaptive)", params, flags=re.I)
    return m.group(1) if m else default


def infer_duration(params: str, default: int = 5) -> int:
    m = re.search(r"(\d+)\s*(?:s|秒)", params, flags=re.I)
    if m:
        try:
            return int(m.group(1))
        except ValueError:
            pass
    return default


def compile_prompt(
    scene: str,
    visual: str,
    camera: str,
    narration: str,
    constraints: str,
    style_capsule: Dict[str, Any],
    character_capsule: List[Dict[str, Any]],
) -> Dict[str, str]:
    """Compile dual prompts: image_prompt (Seedream) + video_prompt (Seedance)."""
    style_summary = style_capsule.get("summary", "").strip()

    # Image prompt: 画风/景别/视角/机位/内容
    image_chunks: List[str] = []

    if style_summary:
        image_chunks.append(f"画风：{style_summary}")

    # Infer shot_size from visual/camera
    shot_size = "中景"
    shot_size_map = {
        "特写": ["特写", "close-up", "特写镜头"],
        "近景": ["近景", "中近景", "close-up"],
        "中景": ["中景", "medium shot"],
        "全景": ["全景", "wide shot", "全景镜头"],
        "远景": ["远景", "long shot", "远景镜头"],
    }
    combined = (visual or "") + " " + (camera or "")
    for size, keywords in shot_size_map.items():
        if any(k in combined.lower() for k in keywords):
            shot_size = size
            break
    image_chunks.append(f"景别：{shot_size}")

    # Infer view_angle
    view_angle = "平视"
    view_angle_map = {
        "俯视": ["俯视", "top-down", "上帝视角", "鸟瞰"],
        "仰视": ["仰视", "low-angle", "仰拍"],
        "侧视": ["侧视", "侧面"],
        "正面": ["正面", "front"],
    }
    for angle, keywords in view_angle_map.items():
        if any(k in combined.lower() for k in keywords):
            view_angle = angle
            break
    image_chunks.append(f"视角：{view_angle}")

    # Infer camera_position
    camera_position = "固定机位"
    camera_pos_map = {
        "跟随": ["跟", "following", "跟随"],
        "移动": ["移", "移动", "pan", "tracking"],
        "推": ["推", "push-in", "dolly in"],
        "拉": ["拉", "pull-out", "dolly out"],
    }
    for pos, keywords in camera_pos_map.items():
        if any(k in combined.lower() for k in keywords):
            camera_position = pos
            break
    image_chunks.append(f"机位：{camera_position}")

    if character_capsule:
        char_desc = "；".join([f"{c.get('name')}：{c.get('description', '')}" for c in character_capsule])
        image_chunks.append(f"角色：{char_desc}")

    if scene:
        image_chunks.append(f"场景：{scene}")

    if visual:
        image_chunks.append(f"画面内容：{visual}")

    c = naturalize_constraints(constraints)
    if c:
        image_chunks.append(f"关键视觉约束：{c}")

    # screen text hint (model-generated, no post overlay)
    quoted = re.findall(r"[“\"]([^”\"]{1,16})[”\"]", (visual or "") + "\n" + (constraints or ""))
    if quoted:
        t = quoted[0]
        if re.search(r"[\u4e00-\u9fff]", t):
            image_chunks.append(
                f"画内文字：清晰可读的简体中文全息文字""{t}""，字形完整、无乱码、边缘清晰。"
            )

    # Video prompt: dynamic description, movement, audio
    video_chunks: List[str] = []

    if style_summary:
        video_chunks.append(f"全局风格：{style_summary}")

    if scene:
        video_chunks.append(f"场景目标：{scene}")

    if visual:
        video_chunks.append(f"画面内容：{visual}")

    if camera:
        video_chunks.append(f"镜头语言：{camera}")

    c = naturalize_constraints(constraints)
    if c:
        video_chunks.append(f"关键视觉约束：{c}")

    if narration:
        video_chunks.append(f"旁白内容（请完整自然输出）：{narration}")

    return {
        "image_prompt": "\n".join([x for x in image_chunks if x]).strip(),
        "video_prompt": "\n".join([x for x in video_chunks if x]).strip(),
    }


def pick_value(shot: Dict[str, Any], global_cfg: Dict[str, Any], key: str, default: Any = None) -> Any:
    if key in shot:
        return shot.get(key)
    if key in global_cfg:
        return global_cfg.get(key)
    return default


def to_shot_id(raw_id: str, idx: int) -> str:
    if raw_id:
        m = re.search(r"(\d+)(?:\D+)?(\d+)?", raw_id)
        if m:
            if m.group(2):
                return f"s{int(m.group(1)):02d}-{int(m.group(2)):02d}"
            return f"s{int(m.group(1)):02d}"
    return f"s{idx:02d}"


def parse_text_story(
    raw: str,
    project_id: str,
    continuity_mode: str,
    default_ratio: str,
    default_resolution: str,
    default_duration: int,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    """Parse text and return: (storyboard, assets, report, staged_artifacts)"""
    style_capsule, characters, global_warn = parse_global_capsules(raw)

    # Parse staged artifacts
    outline = parse_outline(raw)
    episode_plan = parse_episode_plan(raw)
    subject_catalog = parse_subject_catalog(raw)
    scene_catalog = parse_scene_catalog(raw)

    # Build staged artifacts dict
    staged_artifacts = {
        "version": "staged-artifacts.v1",
        "project_id": project_id,
        "outline": outline if outline else None,
        "episode_plan": episode_plan if episode_plan else None,
        "subject_catalog": subject_catalog if subject_catalog else None,
        "scene_catalog": scene_catalog if scene_catalog else None,
    }

    blocks = split_shot_blocks(raw)
    shots: List[Dict[str, Any]] = []
    warnings: List[str] = []
    inferred_fields: List[str] = [
        "global.model=doubao-seedance-1-5-pro-251215",
        "global.image_model=doubao-seedream-5-0-260128",
        "global.generate_audio=true",
    ]

    chain_last_frame = False

    seen_ids: set[str] = set()

    for idx, (raw_id, body) in enumerate(blocks, start=1):
        fields = parse_labeled_fields(body)

        params = fields.get("params", "")
        resolution = infer_resolution(params, default_resolution)
        ratio = infer_ratio(params, default_ratio)
        duration = infer_duration(params, default_duration)
        draft = bool(re.search(r"\bdraft\b", params, flags=re.I))
        return_last_frame = bool(re.search(r"return_last_frame\s*=\s*true|return-last-frame|return_last_frame=true", params, flags=re.I))

        use_prev = bool(re.search(r"first_frame\s*=\s*上一条last_frame|上一条\s*last_frame", params, flags=re.I))
        if use_prev:
            chain_last_frame = True

        base_shot_id = to_shot_id(raw_id, idx)
        shot_id = base_shot_id
        if shot_id in seen_ids:
            warnings.append(f"检测到重复镜头编号 {base_shot_id}，已跳过重复块。")
            continue
        seen_ids.add(shot_id)

        prompts = compile_prompt(
            scene=fields.get("scene", ""),
            visual=fields.get("visual", ""),
            camera=fields.get("camera", ""),
            narration=fields.get("narration", ""),
            constraints=fields.get("constraints", ""),
            style_capsule=style_capsule,
            character_capsule=characters,
        )

        shot: Dict[str, Any] = {
            "id": shot_id,
            "title": fields.get("scene", "") or raw_id,
            # v1 backward compatibility: unified prompt
            "prompt": prompts.get("video_prompt", ""),
            # v0.1.6-a new fields: dual prompts
            "image_prompt": prompts.get("image_prompt", ""),
            "video_prompt": prompts.get("video_prompt", ""),
            # explicit fields (from Seko)
            "visual_description": fields.get("visual", ""),
            "composition": fields.get("camera", ""),
            "camera_movement": fields.get("camera", ""),
            "voice_role": "",
            "dialogue": fields.get("narration", ""),
            # technical fields
            "ratio": ratio,
            "duration": duration,
            "resolution": resolution,
            "draft": draft,
            "return_last_frame": return_last_frame,
            "generate_audio": True,
            "meta": {
                "source_raw_id": raw_id,
                "source_fields": fields,
            },
        }
        if use_prev:
            shot["use_prev_last_frame"] = True

        shots.append(shot)

    continuity = {
        "mode": continuity_mode,
        "chain_last_frame": chain_last_frame if continuity_mode != "off" else False,
    }

    storyboard = {
        "version": "storyboard.v1",
        "project_id": project_id,
        "global": {
            "model": DEFAULT_VIDEO_MODEL,
            "image_model": DEFAULT_IMAGE_MODEL,
            "ratio": default_ratio,
            "duration": default_duration,
            "resolution": default_resolution,
            "generate_audio": True,
            "return_last_frame": False,
        },
        "continuity": continuity,
        "prompt_policy": {
            "exclude_control_fields_from_model_prompt": True,
            "inject_global_capsule_each_shot": True,
            "optimization_level": "balanced",
        },
        "shots": shots,
    }

    if global_warn:
        warnings.extend(global_warn.splitlines())

    assets = {
        "assets_version": "assets.v1",
        "project_id": project_id,
        "style_capsule": style_capsule,
        "characters": characters,
    }

    report = {
        "input_type": "text",
        "shots_detected": len(shots),
        "characters_detected": len(characters),
        "warnings": warnings,
        "inferred_fields": inferred_fields,
        "stages_detected": [
            ("outline", outline is not None),
            ("episode_plan", episode_plan is not None),
            ("subject_catalog", subject_catalog is not None),
            ("scene_catalog", scene_catalog is not None),
        ],
    }

    return storyboard, assets, report, staged_artifacts


def load_staged_artifacts(path: Optional[Path]) -> Tuple[Optional[Dict[str, Any]], Optional[Dict[str, Any]]]:
    """Load v0.1.5-b staged-artifacts.json if exists."""
    if not path or not path.exists():
        return None, None

    try:
        obj = load_json(path)
    except json.JSONDecodeError:
        raise PrepareError(f"Staged artifacts 文件格式错误：{path}")

    # Expected structure:
    # {
    #   "version": "staged-artifacts.v1",
    #   "outline": {...},
    #   "episode_plan": {...},
    #   "subject_catalog": {...},
    #   "scene_catalog": {...},
    #   "storyboard": {"version":"storyboard.v1", ...},
    #   "assets": {...}
    # }

    if not isinstance(obj, dict):
        raise PrepareError(f"Staged artifacts 格式错误：应为对象")

    version = obj.get("version")
    if version != "staged-artifacts.v1":
        raise PrepareError(f"Staged artifacts 版本不支持：{version}")

    sb = obj.get("storyboard")
    assets = obj.get("assets")

    if not isinstance(sb, dict):
        raise PrepareError("Staged artifacts 中缺少 storyboard")

    if not isinstance(assets, dict):
        raise PrepareError("Staged artifacts 中缺少 assets")

    return sb, assets


def merge_staged_into_primary(
    primary: Dict[str, Any],
    primary_assets: Dict[str, Any],
    staged_sb: Optional[Dict[str, Any]],
    staged_assets: Optional[Dict[str, Any]],
    global_cfg_override: Optional[Dict[str, Any]] = None,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """Merge staged artifacts into primary storyboard/assets if provided."""
    merged_assets = dict(primary_assets or {})

    if not staged_sb:
        if staged_assets:
            merged_assets = {**merged_assets, **staged_assets}
        return primary, merged_assets

    # Merge global settings
    if global_cfg_override:
        primary["global"] = {**primary.get("global", {}), **global_cfg_override}

    # Override shots with staged shot data if any
    staged_shots = staged_sb.get("shots", []) if isinstance(staged_sb.get("shots"), list) else []
    if staged_shots:
        # Create lookup map
        staged_map = {s.get("id"): s for s in staged_shots}
        for i, shot in enumerate(primary.get("shots", [])):
            sid = shot.get("id")
            if sid in staged_map:
                # Preserve explicitly set fields
                override = staged_map[sid]
                for k, v in override.items():
                    if k != "id" and v is not None:
                        shot[k] = v
            if i >= len(staged_shots):
                # Append any extra shots from staged that aren't in primary
                primary["shots"].append(override)

    # Merge assets
    if staged_assets:
        if staged_assets.get("style_capsule"):
            existing = merged_assets.get("style_capsule", {}) if isinstance(merged_assets, dict) else {}
            merged_assets["style_capsule"] = {**existing, **staged_assets.get("style_capsule")}

        if staged_assets.get("characters"):
            merged_assets["characters"] = staged_assets.get("characters")

        # Keep other staged asset keys too
        for k, v in staged_assets.items():
            if k not in merged_assets:
                merged_assets[k] = v

    # Ensure project_id consistency
    if staged_sb.get("project_id"):
        primary["project_id"] = staged_sb.get("project_id")

    if isinstance(merged_assets, dict):
        merged_assets["project_id"] = primary.get("project_id", merged_assets.get("project_id", ""))

    return primary, merged_assets


def parse_any_input(
    raw: str,
    project_id: str,
    continuity_mode: str,
    default_ratio: str,
    default_resolution: str,
    default_duration: int,
    staged_path: Optional[Path] = None,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    input_type = detect_input_type(raw)

    if input_type == "empty" and not staged_path:
        raise PrepareError("输入为空，无法生成 storyboard。")

    if input_type == "json":
        obj = json.loads(raw)
        if isinstance(obj, dict):
            # Case A: already storyboard.v1
            if obj.get("version") == "storyboard.v1":
                storyboard = obj
                assets = {
                    "assets_version": "assets.v1",
                    "project_id": storyboard.get("project_id", project_id),
                    "style_capsule": {"summary": "", "visual_rules": [], "raw_style_text": ""},
                    "characters": [],
                }
                report = {
                    "input_type": "json",
                    "shots_detected": len(storyboard.get("shots", [])) if isinstance(storyboard.get("shots"), list) else 0,
                    "characters_detected": 0,
                    "warnings": ["输入已是 storyboard.v1，按原样输出 draft。"],
                    "inferred_fields": [],
                    "stages_detected": [],
                }
                staged_artifacts = {
                    "version": "staged-artifacts.v1",
                    "project_id": storyboard.get("project_id", project_id),
                    "outline": None,
                    "episode_plan": None,
                    "subject_catalog": None,
                    "scene_catalog": None,
                }
                return storyboard, assets, report, staged_artifacts

            # Case B: sub-agent packaged output
            # {
            #   "storyboard": {"version":"storyboard.v1", ...},
            #   "assets": {"assets_version":"assets.v1", ...},
            #   "parse_report": {...}
            # }
            sb = obj.get("storyboard")
            if isinstance(sb, dict) and sb.get("version") == "storyboard.v1":
                storyboard = sb
                assets = obj.get("assets") if isinstance(obj.get("assets"), dict) else {
                    "assets_version": "assets.v1",
                    "project_id": sb.get("project_id", project_id),
                    "style_capsule": {"summary": "", "visual_rules": [], "raw_style_text": ""},
                    "characters": [],
                }
                report = obj.get("parse_report") if isinstance(obj.get("parse_report"), dict) else {
                    "input_type": "json-subagent",
                    "shots_detected": len(storyboard.get("shots", [])) if isinstance(storyboard.get("shots"), list) else 0,
                    "characters_detected": len(assets.get("characters", [])) if isinstance(assets.get("characters"), list) else 0,
                    "warnings": ["检测到 sub-agent 结构化输出，已直接采用。"],
                    "inferred_fields": [],
                    "stages_detected": [],
                }
                staged_artifacts = {
                    "version": "staged-artifacts.v1",
                    "project_id": storyboard.get("project_id", project_id),
                    "outline": obj.get("outline") if isinstance(obj.get("outline"), dict) else None,
                    "episode_plan": obj.get("episode_plan") if isinstance(obj.get("episode_plan"), dict) else None,
                    "subject_catalog": obj.get("subject_catalog") if isinstance(obj.get("subject_catalog"), dict) else None,
                    "scene_catalog": obj.get("scene_catalog") if isinstance(obj.get("scene_catalog"), dict) else None,
                }
                return storyboard, assets, report, staged_artifacts

    # Load staged artifacts if path provided
    if staged_path:
        staged_sb, staged_assets = load_staged_artifacts(staged_path)
    else:
        staged_sb, staged_assets = None, None

    # Case C: staged-only input (no raw text/json)
    if input_type == "empty" and staged_sb:
        storyboard = staged_sb
        assets = staged_assets if isinstance(staged_assets, dict) else {
            "assets_version": "assets.v1",
            "project_id": storyboard.get("project_id", project_id),
            "style_capsule": {"summary": "", "visual_rules": [], "raw_style_text": ""},
            "characters": [],
        }
        report = {
            "input_type": "staged-only",
            "shots_detected": len(storyboard.get("shots", [])) if isinstance(storyboard.get("shots"), list) else 0,
            "characters_detected": len(assets.get("characters", [])) if isinstance(assets.get("characters"), list) else 0,
            "warnings": [f"仅使用 staged artifacts: {staged_path}"],
            "inferred_fields": [],
            "stages_detected": [],
        }
        final_staged = {
            "version": "staged-artifacts.v1",
            "project_id": storyboard.get("project_id", project_id),
            "outline": None,
            "episode_plan": None,
            "subject_catalog": None,
            "scene_catalog": None,
            "storyboard": storyboard,
            "assets": assets,
        }
        return storyboard, assets, report, final_staged

    # Fallback to text parser
    primary_storyboard, primary_assets, report, primary_staged = parse_text_story(
        raw=raw,
        project_id=project_id,
        continuity_mode=continuity_mode,
        default_ratio=default_ratio,
        default_resolution=default_resolution,
        default_duration=default_duration,
    )

    # Merge staged into primary
    storyboard, assets = merge_staged_into_primary(
        primary=primary_storyboard,
        primary_assets=primary_assets,
        staged_sb=staged_sb,
        staged_assets=staged_assets,
        global_cfg_override={
            "model": DEFAULT_VIDEO_MODEL,
            "image_model": DEFAULT_IMAGE_MODEL,
        },
    )

    # Merge stage artifacts from staged input if provided
    final_staged = primary_staged
    if staged_sb:
        final_staged = {
            **primary_staged,
            **staged_sb,
        }

    report["input_type"] = f"{'text' if not staged_path else 'json+staged'}"
    if staged_sb or staged_assets:
        report["warnings"].append(f"已加载并合并 staged artifacts：{staged_path}")

    return storyboard, assets, report, final_staged


def render_parse_report(report: Dict[str, Any]) -> str:
    warnings = report.get("warnings", []) or []
    inferred = report.get("inferred_fields", []) or []
    stages_detected = report.get("stages_detected", []) or []

    lines = [
        "# Parse Report",
        "",
        f"- input_type: `{report.get('input_type', 'unknown')}`",
        f"- shots_detected: `{report.get('shots_detected', 0)}`",
        f"- characters_detected: `{report.get('characters_detected', 0)}`",
        "",
        "## Stages Detected",
    ]

    if stages_detected:
        for stage_name, detected in stages_detected:
            status = "✓" if detected else "✗"
            lines.append(f"- {status} `{stage_name}`")
    else:
        lines.append("- (none)")

    lines.append("")
    lines.append("## Inferred Fields")
    if inferred:
        lines.extend([f"- {x}" for x in inferred])
    else:
        lines.append("- (none)")

    lines.append("")
    lines.append("## Warnings")
    if warnings:
        lines.extend([f"- {x}" for x in warnings])
    else:
        lines.append("- (none)")

    return "\n".join(lines) + "\n"


def render_confirmation_message(storyboard: Dict[str, Any], plan_dir: Path) -> str:
    shots = storyboard.get("shots", []) if isinstance(storyboard.get("shots"), list) else []
    continuity = storyboard.get("continuity", {}) if isinstance(storyboard.get("continuity"), dict) else {}

    lines = [
        "# Confirmation Request",
        "",
        "已生成可执行草稿，请确认：",
        f"- project_id: `{storyboard.get('project_id', '')}`",
        f"- shots: `{len(shots)}`",
        f"- continuity.mode: `{continuity.get('mode', 'style-anchor')}`",
        f"- continuity.chain_last_frame: `{continuity.get('chain_last_frame', False)}`",
        "",
        "## Shot Summary",
    ]

    for i, s in enumerate(shots, start=1):
        lines.append(f"- {i}. `{s.get('id', f's{i:02d}')}` | `{s.get('title', '')}`")

    lines.extend([
        "",
        "## Next Step",
        f"1. 如需修改，请编辑：`{plan_dir / 'storyboard.draft.v1.json'}`",
        f"2. 确认后可复制为：`{plan_dir / 'storyboard.confirmed.v1.json'}`",
        "3. 执行 run：",
        "```bash",
        f"python3 scripts/orchestrate_story.py run --storyboard {plan_dir / 'storyboard.confirmed.v1.json'}",
        "```",
    ])

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare storyboard/assets from unstructured input")
    parser.add_argument("--input-text", help="Raw text input")
    parser.add_argument("--input-file", help="Path to txt/json file")
    parser.add_argument("--staged-artifacts", help="Path to v0.1.5-b staged-artifacts.json")
    parser.add_argument("--output-dir", default="./outputs", help="Output directory")
    parser.add_argument("--project-id", help="Optional project id")
    parser.add_argument("--continuity-mode", choices=["style-anchor", "chain-last-frame", "hybrid", "off"], default="style-anchor")
    parser.add_argument("--default-ratio", default="16:9")
    parser.add_argument("--default-resolution", default="720p")
    parser.add_argument("--default-duration", type=int, default=5)

    args = parser.parse_args()

    if not args.input_text and not args.input_file and not args.staged_artifacts:
        raise PrepareError("请提供 --input-text、--input-file 或 --staged-artifacts。")

    if args.input_text and args.input_file:
        raise PrepareError("--input-text 与 --input-file 只能二选一。")

    raw = ""
    if args.input_text or args.input_file:
        if args.input_text:
            raw = args.input_text or ""
        else:
            raw = load_text(Path(args.input_file).expanduser())

    # staged-only mode is allowed
    if not raw and not args.staged_artifacts:
        raise PrepareError("输入为空，无法生成 storyboard。")

    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    project_id = args.project_id or f"story-{ts}"
    plan_dir = Path(args.output_dir).expanduser() / f"plan-{ts}"
    plan_dir.mkdir(parents=True, exist_ok=True)

    storyboard, assets, report, staged_artifacts = parse_any_input(
        raw=raw,
        project_id=project_id,
        continuity_mode=args.continuity_mode,
        default_ratio=args.default_ratio,
        default_resolution=args.default_resolution,
        default_duration=args.default_duration,
        staged_path=Path(args.staged_artifacts).expanduser() if args.staged_artifacts else None,
    )

    # ensure project_id consistency
    storyboard["project_id"] = storyboard.get("project_id") or project_id
    assets["project_id"] = storyboard["project_id"]
    staged_artifacts["project_id"] = storyboard["project_id"]

    draft_path = plan_dir / "storyboard.draft.v1.json"
    assets_path = plan_dir / "assets.v1.json"
    report_path = plan_dir / "parse-report.md"
    confirm_path = plan_dir / "confirmation-message.md"
    staged_path = plan_dir / "staged-artifacts.v1.json"

    # Write main files
    draft_path.write_text(json.dumps(storyboard, ensure_ascii=False, indent=2), encoding="utf-8")
    assets_path.write_text(json.dumps(assets, ensure_ascii=False, indent=2), encoding="utf-8")
    report_path.write_text(render_parse_report(report), encoding="utf-8")
    confirm_path.write_text(render_confirmation_message(storyboard, plan_dir), encoding="utf-8")

    # Write staged artifacts file
    staged_path.write_text(json.dumps(staged_artifacts, ensure_ascii=False, indent=2), encoding="utf-8")

    # Write individual stage JSON files if they exist
    output_files = {
        "storyboard_draft": str(draft_path),
        "assets": str(assets_path),
        "parse_report": str(report_path),
        "confirmation_message": str(confirm_path),
        "staged_artifacts": str(staged_path),
    }

    if staged_artifacts.get("outline"):
        outline_path = plan_dir / "outline.v1.json"
        outline_path.write_text(json.dumps(staged_artifacts["outline"], ensure_ascii=False, indent=2), encoding="utf-8")
        output_files["outline"] = str(outline_path)

    if staged_artifacts.get("episode_plan"):
        episode_path = plan_dir / "episode-plan.v1.json"
        episode_path.write_text(json.dumps(staged_artifacts["episode_plan"], ensure_ascii=False, indent=2), encoding="utf-8")
        output_files["episode_plan"] = str(episode_path)

    if staged_artifacts.get("subject_catalog"):
        subject_path = plan_dir / "subject-catalog.v1.json"
        subject_path.write_text(json.dumps(staged_artifacts["subject_catalog"], ensure_ascii=False, indent=2), encoding="utf-8")
        output_files["subject_catalog"] = str(subject_path)

    if staged_artifacts.get("scene_catalog"):
        scene_path = plan_dir / "scene-catalog.v1.json"
        scene_path.write_text(json.dumps(staged_artifacts["scene_catalog"], ensure_ascii=False, indent=2), encoding="utf-8")
        output_files["scene_catalog"] = str(scene_path)

    print(json.dumps(
        {
            "ok": True,
            "plan_dir": str(plan_dir),
            **output_files,
        },
        ensure_ascii=False,
        indent=2,
    ))


if __name__ == "__main__":
    try:
        main()
    except PrepareError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
```

### scripts/run_story.py

```python
#!/usr/bin/env python3
"""Staged Workflow Runner (v0.1.6-a)

Implements Seko-style state machine for story production:

- outline_confirmed → episode_plan_confirmed → storyboard_confirmed →
  storyboard_images_confirmed → render_approved
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

# Path to sibling scripts
SCRIPT_DIR = Path(__file__).resolve().parent


class RunStoryError(Exception):
    pass


@dataclass
class StageStatus:
    """Represents the status of a single stage."""
    stage: str
    confirmed: bool
    checkpoint_path: Optional[Path]
    timestamp: Optional[str]
    notes: str = ""


def load_json(path: Path) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_last_json(stdout: str) -> Dict[str, Any]:
    """Parse the last JSON object from mixed stdout logs."""
    text = (stdout or "").strip()
    if not text:
        return {}

    # Fast path: pure JSON
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Robust path: find last balanced {...}
    for i in range(len(text) - 1, -1, -1):
        if text[i] != "{":
            continue
        candidate = text[i:]
        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            continue

    raise RunStoryError("Failed to parse JSON output from subprocess")


def save_json(path: Path, data: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def resolve_prepare_script() -> Path:
    """Find prepare_storyboard.py."""
    return SCRIPT_DIR / "prepare_storyboard.py"


def resolve_orchestrate_script() -> Path:
    """Find orchestrate_story.py."""
    return SCRIPT_DIR / "orchestrate_story.py"


def resolve_seedream_script() -> Path:
    """Find seedream_image.py."""
    return SCRIPT_DIR / "seedream_image.py"


def resolve_seedance_script() -> Path:
    """Find seedance.py from seedance-video-generation skill."""
    candidates = [
        Path.home() / ".openclaw" / "skills" / "seedance-video-generation" / "seedance.py",
        Path.cwd() / "skills" / "seedance-video-generation" / "seedance.py",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate.resolve()
    raise RunStoryError("Cannot find seedance.py. Please install seedance-video-generation skill.")


def get_stage_checkpoint_path(project_dir: Path, stage: str) -> Path:
    """Get checkpoint file path for a stage."""
    return project_dir / f"checkpoint-{stage}.json"


def load_stage_status(project_dir: Path, stage: str) -> StageStatus:
    """Load stage status from checkpoint file."""
    checkpoint_path = get_stage_checkpoint_path(project_dir, stage)
    if not checkpoint_path.exists():
        return StageStatus(
            stage=stage,
            confirmed=False,
            checkpoint_path=None,
            timestamp=None,
        )

    data = load_json(checkpoint_path)
    return StageStatus(
        stage=stage,
        confirmed=data.get("confirmed", False),
        checkpoint_path=checkpoint_path,
        timestamp=data.get("timestamp"),
        notes=data.get("notes", ""),
    )


def save_stage_status(project_dir: Path, stage: str, confirmed: bool, notes: str = "") -> Path:
    """Save stage status to checkpoint file."""
    checkpoint_path = get_stage_checkpoint_path(project_dir, stage)
    data = {
        "stage": stage,
        "confirmed": confirmed,
        "timestamp": datetime.now().isoformat(),
        "notes": notes,
    }
    save_json(checkpoint_path, data)
    return checkpoint_path


def stage_outline(
    project_dir: Path,
    input_text: Optional[str],
    input_file: Optional[Path],
    project_id: str,
) -> StageStatus:
    """Stage 1: Generate outline."""
    print(f"\n=== Stage: outline ===")

    # Check if already confirmed
    current = load_stage_status(project_dir, "outline")
    if current.confirmed:
        print(f"[SKIP] Outline already confirmed at {current.timestamp}")
        print(f"  Checkpoint: {current.checkpoint_path}")
        return current

    # Run prepare_storyboard.py
    prepare_script = resolve_prepare_script()
    cmd = [
        "python3", str(prepare_script),
        "--project-id", project_id,
        "--output-dir", str(project_dir),
    ]
    if input_text:
        cmd.extend(["--input-text", input_text])
    elif input_file:
        cmd.extend(["--input-file", str(input_file)])
    else:
        raise RunStoryError("Either --input-text or --input-file is required for outline stage")

    print(f"[RUN] Generating outline...")
    print(f"  Command: {' '.join(cmd)}")

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RunStoryError(f"Failed to generate outline:\n{result.stderr}")

    output = parse_last_json(result.stdout)
    plan_dir = Path(output.get("plan_dir"))

    # Outline artifact may be absent for free-form inputs; do not hard fail
    outline_path = plan_dir / "outline.v1.json"

    # Mark as pending confirmation
    checkpoint_path = save_stage_status(
        project_dir=project_dir,
        stage="outline",
        confirmed=False,
        notes=f"Generated at {plan_dir}, awaiting manual confirmation",
    )

    print(f"\n[DONE] Outline stage prepared")
    if outline_path.exists():
        print(f"  Outline artifact: {outline_path}")
    else:
        print("  Outline artifact: (not extracted; proceed with storyboard draft review)")
    print(f"  Plan directory: {plan_dir}")
    print(f"  Checkpoint: {checkpoint_path}")
    print(f"\n[ACTION] Please review outline and run: python3 {__file__} confirm --stage outline")

    return load_stage_status(project_dir, "outline")


def stage_episode_plan(
    project_dir: Path,
    project_id: str,
) -> StageStatus:
    """Stage 2: Generate episode plan."""
    print(f"\n=== Stage: episode_plan ===")

    # Check if already confirmed
    current = load_stage_status(project_dir, "episode_plan")
    if current.confirmed:
        print(f"[SKIP] Episode plan already confirmed at {current.timestamp}")
        print(f"  Checkpoint: {current.checkpoint_path}")
        return current

    # Episode plan should already be generated by prepare_storyboard.py
    # Find the latest plan directory
    plan_dirs = sorted(project_dir.glob("plan-*"), reverse=True)
    if not plan_dirs:
        raise RunStoryError("No plan directory found. Run outline stage first.")

    latest_plan = plan_dirs[0]
    episode_path = latest_plan / "episode-plan.v1.json"
    if not episode_path.exists():
        raise RunStoryError(f"Episode plan artifact not found: {episode_path}")

    # Mark as pending confirmation
    checkpoint_path = save_stage_status(
        project_dir=project_dir,
        stage="episode_plan",
        confirmed=False,
        notes=f"Generated at {latest_plan}, awaiting manual confirmation",
    )

    print(f"\n[DONE] Episode plan ready")
    print(f"  Episode artifact: {episode_path}")
    print(f"  Checkpoint: {checkpoint_path}")
    print(f"\n[ACTION] Please review episode plan and run: python3 {__file__} confirm --stage episode_plan")

    return load_stage_status(project_dir, "episode_plan")


def stage_storyboard(
    project_dir: Path,
    project_id: str,
) -> StageStatus:
    """Stage 3: Generate storyboard."""
    print(f"\n=== Stage: storyboard ===")

    # Check if already confirmed
    current = load_stage_status(project_dir, "storyboard")
    if current.confirmed:
        print(f"[SKIP] Storyboard already confirmed at {current.timestamp}")
        print(f"  Checkpoint: {current.checkpoint_path}")
        return current

    # Find the latest plan directory
    plan_dirs = sorted(project_dir.glob("plan-*"), reverse=True)
    if not plan_dirs:
        raise RunStoryError("No plan directory found. Run earlier stages first.")

    latest_plan = plan_dirs[0]
    storyboard_path = latest_plan / "storyboard.draft.v1.json"
    if not storyboard_path.exists():
        raise RunStoryError(f"Storyboard draft not found: {storyboard_path}")

    # Mark as pending confirmation
    checkpoint_path = save_stage_status(
        project_dir=project_dir,
        stage="storyboard",
        confirmed=False,
        notes=f"Generated at {latest_plan}, awaiting manual confirmation",
    )

    print(f"\n[DONE] Storyboard ready")
    print(f"  Storyboard draft: {storyboard_path}")
    print(f"  Checkpoint: {checkpoint_path}")
    print(f"\n[ACTION] Please review storyboard and run: python3 {__file__} confirm --stage storyboard")

    return load_stage_status(project_dir, "storyboard")


def stage_storyboard_images(
    project_dir: Path,
    project_id: str,
    dry_run: bool,
) -> StageStatus:
    """Stage 4: Generate storyboard images."""
    print(f"\n=== Stage: storyboard_images ===")

    # Check if already confirmed
    current = load_stage_status(project_dir, "storyboard_images")
    if current.confirmed:
        print(f"[SKIP] Storyboard images already confirmed at {current.timestamp}")
        print(f"  Checkpoint: {current.checkpoint_path}")
        return current

    # Find storyboard
    plan_dirs = sorted(project_dir.glob("plan-*"), reverse=True)
    if not plan_dirs:
        raise RunStoryError("No plan directory found. Run earlier stages first.")

    latest_plan = plan_dirs[0]
    storyboard_path = latest_plan / "storyboard.draft.v1.json"
    if not storyboard_path.exists():
        raise RunStoryError(f"Storyboard not found: {storyboard_path}")

    # Run seedream_image.py
    seedream_script = resolve_seedream_script()
    cmd = [
        "python3", str(seedream_script),
        "storyboard",
        "--storyboard", str(storyboard_path),
        "--output-dir", str(project_dir / "images"),
    ]
    if dry_run:
        cmd.append("--dry-run")

    print(f"[RUN] Generating storyboard images...")
    print(f"  Command: {' '.join(cmd)}")

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RunStoryError(f"Failed to generate storyboard images:\n{result.stderr}")

    output = parse_last_json(result.stdout)
    images_dir = Path(output.get("images_dir", ""))

    # Mark as pending confirmation
    checkpoint_path = save_stage_status(
        project_dir=project_dir,
        stage="storyboard_images",
        confirmed=False,
        notes=f"Generated to {images_dir}, awaiting manual confirmation",
    )

    print(f"\n[DONE] Storyboard images ready")
    print(f"  Images directory: {images_dir}")
    print(f"  Checkpoint: {checkpoint_path}")
    print(f"\n[ACTION] Please review images and run: python3 {__file__} confirm --stage storyboard_images")

    return load_stage_status(project_dir, "storyboard_images")


def stage_render(
    project_dir: Path,
    project_id: str,
    dry_run: bool,
    continue_on_error: bool,
    auto_concat: bool = True,
) -> StageStatus:
    """Stage 5: Render videos and optionally concatenate."""
    print(f"\n=== Stage: render ===")

    # Check if already confirmed
    current = load_stage_status(project_dir, "render")
    if current.confirmed:
        print(f"[SKIP] Render already confirmed at {current.timestamp}")
        print(f"  Checkpoint: {current.checkpoint_path}")
        return current

    # Find storyboard
    plan_dirs = sorted(project_dir.glob("plan-*"), reverse=True)
    if not plan_dirs:
        raise RunStoryError("No plan directory found. Run earlier stages first.")

    latest_plan = plan_dirs[0]
    storyboard_path = latest_plan / "storyboard.draft.v1.json"
    if not storyboard_path.exists():
        raise RunStoryError(f"Storyboard not found: {storyboard_path}")

    # Run orchestrate_story.py
    orch_script = resolve_orchestrate_script()
    cmd = [
        "python3", str(orch_script),
        "run",
        "--storyboard", str(storyboard_path),
        "--output-dir", str(project_dir / "videos"),
    ]
    if dry_run:
        cmd.append("--dry-run")
    if continue_on_error:
        cmd.append("--continue-on-error")

    print(f"[RUN] Rendering videos...")
    print(f"  Command: {' '.join(cmd)}")

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RunStoryError(f"Failed to render videos:\n{result.stderr}")

    output = parse_last_json(result.stdout)
    run_dir = Path(output.get("run_dir", ""))

    # Auto-concatenate videos if enabled and not dry-run
    final_video_path = None
    if auto_concat and not dry_run and run_dir.exists():
        print(f"\n[RUN] Concatenating videos into final video...")
        
        concat_script = SCRIPT_DIR / "concat_videos.py"
        concat_cmd = [
            "python3", str(concat_script),
            "--run-dir", str(run_dir),
            "--output", str(run_dir / "final-video.mp4"),
        ]
        
        concat_result = subprocess.run(concat_cmd, capture_output=True, text=True)
        if concat_result.returncode == 0:
            concat_output = parse_last_json(concat_result.stdout)
            final_video_path = concat_output.get("output_path", "")
            print(f"  Final video: {final_video_path}")
        else:
            print(f"  [WARN] Concatenation failed: {concat_result.stderr}")
            print(f"  You can manually run: python3 {concat_script} --run-dir {run_dir}")

    # Mark as pending confirmation
    notes = f"Rendered to {run_dir}"
    if final_video_path:
        notes += f", final video: {final_video_path}"
    
    checkpoint_path = save_stage_status(
        project_dir=project_dir,
        stage="render",
        confirmed=False,
        notes=notes,
    )

    print(f"\n[DONE] Render complete")
    print(f"  Run directory: {run_dir}")
    if final_video_path:
        print(f"  Final video: {final_video_path}")
    print(f"  Checkpoint: {checkpoint_path}")
    print(f"\n[ACTION] Please review videos and run: python3 {__file__} confirm --stage render")

    return load_stage_status(project_dir, "render")


def run_stages(
    project_dir: Path,
    project_id: str,
    input_text: Optional[str],
    input_file: Optional[Path],
    stage: str,
    dry_run: bool,
    continue_on_error: bool,
    auto_concat: bool = True,
) -> Dict[str, Any]:
    """Run stages up to the specified stage."""
    stages = ["outline", "episode_plan", "storyboard", "storyboard_images", "render"]

    if stage not in stages:
        raise RunStoryError(f"Invalid stage: {stage}. Must be one of: {', '.join(stages)}")

    # Run each stage in sequence
    results: Dict[str, StageStatus] = {}
    pending_confirmation_stage: Optional[str] = None

    for s in stages:
        if stages.index(s) > stages.index(stage):
            break

        existing = load_stage_status(project_dir, s)
        if existing.checkpoint_path and not existing.confirmed:
            results[s] = existing
            pending_confirmation_stage = s
            break

        if s == "outline":
            results[s] = stage_outline(
                project_dir=project_dir,
                input_text=input_text,
                input_file=input_file,
                project_id=project_id,
            )
        elif s == "episode_plan":
            results[s] = stage_episode_plan(
                project_dir=project_dir,
                project_id=project_id,
            )
        elif s == "storyboard":
            results[s] = stage_storyboard(
                project_dir=project_dir,
                project_id=project_id,
            )
        elif s == "storyboard_images":
            results[s] = stage_storyboard_images(
                project_dir=project_dir,
                project_id=project_id,
                dry_run=dry_run,
            )
        elif s == "render":
            results[s] = stage_render(
                project_dir=project_dir,
                project_id=project_id,
                dry_run=dry_run,
                continue_on_error=continue_on_error,
                auto_concat=auto_concat,
            )

        if not results[s].confirmed:
            pending_confirmation_stage = s
            break

    # Summarize results
    summary = {
        "project_dir": str(project_dir),
        "project_id": project_id,
        "stages_run": list(results.keys()),
        "pending_confirmation_stage": pending_confirmation_stage,
        "ready_to_continue": pending_confirmation_stage is None,
        "next_action": (
            f"python3 {__file__} confirm --project-dir {project_dir} --stage {pending_confirmation_stage}"
            if pending_confirmation_stage
            else "none"
        ),
        "stages_summary": [
            {
                "stage": s,
                "confirmed": results[s].confirmed,
                "timestamp": results[s].timestamp,
                "checkpoint": str(results[s].checkpoint_path) if results[s].checkpoint_path else None,
            }
            for s in results
        ],
    }

    return summary


def confirm_stage(project_dir: Path, stage: str, notes: str) -> Dict[str, Any]:
    """Confirm a stage."""
    checkpoint_path = save_stage_status(
        project_dir=project_dir,
        stage=stage,
        confirmed=True,
        notes=notes,
    )

    status = load_stage_status(project_dir, stage)

    return {
        "stage": stage,
        "confirmed": status.confirmed,
        "checkpoint": str(checkpoint_path),
        "timestamp": status.timestamp,
    }


def status_report(project_dir: Path) -> Dict[str, Any]:
    """Generate status report for all stages."""
    stages = ["outline", "episode_plan", "storyboard", "storyboard_images", "render"]
    results: List[Dict[str, Any]] = []

    for s in stages:
        status = load_stage_status(project_dir, s)
        results.append({
            "stage": s,
            "confirmed": status.confirmed,
            "timestamp": status.timestamp,
            "checkpoint": str(status.checkpoint_path) if status.checkpoint_path else None,
            "notes": status.notes,
        })

    return {
        "project_dir": str(project_dir),
        "stages": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Staged Story Workflow Runner (v0.1.6-a)")
    sub = parser.add_subparsers(dest="command", required=True)

    # Run command
    p_run = sub.add_parser("run", help="Run stages")
    p_run.add_argument("--project-dir", required=True, help="Project directory")
    p_run.add_argument("--project-id", help="Project ID")
    p_run.add_argument("--input-text", help="Input text (required for outline stage)")
    p_run.add_argument("--input-file", help="Input file (required for outline stage)")
    p_run.add_argument("--stage", default="render", help="Run up to this stage")
    p_run.add_argument("--dry-run", action="store_true", help="Dry run")
    p_run.add_argument("--continue-on-error", action="store_true", help="Continue on error")
    p_run.add_argument("--auto-concat", dest="auto_concat", action="store_true", default=True,
                       help="Auto-concatenate videos into final video (default: True)")
    p_run.add_argument("--no-auto-concat", dest="auto_concat", action="store_false",
                       help="Disable auto-concatenation")

    # Confirm command
    p_confirm = sub.add_parser("confirm", help="Confirm a stage")
    p_confirm.add_argument("--project-dir", required=True, help="Project directory")
    p_confirm.add_argument("--stage", required=True, help="Stage to confirm")
    p_confirm.add_argument("--notes", default="", help="Confirmation notes")

    # Status command
    p_status = sub.add_parser("status", help="Show status report")
    p_status.add_argument("--project-dir", required=True, help="Project directory")

    args = parser.parse_args()

    project_dir = Path(args.project_dir).expanduser()
    project_dir.mkdir(parents=True, exist_ok=True)

    if args.command == "run":
        project_id = args.project_id or "project-001"
        summary = run_stages(
            project_dir=project_dir,
            project_id=project_id,
            input_text=args.input_text,
            input_file=Path(args.input_file).expanduser() if args.input_file else None,
            stage=args.stage,
            dry_run=args.dry_run,
            continue_on_error=args.continue_on_error,
            auto_concat=args.auto_concat,
        )
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return

    if args.command == "confirm":
        result = confirm_stage(
            project_dir=project_dir,
            stage=args.stage,
            notes=args.notes,
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return

    if args.command == "status":
        report = status_report(project_dir=project_dir)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return


if __name__ == "__main__":
    try:
        main()
    except RunStoryError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
```

### scripts/seedream_image.py

```python
#!/usr/bin/env python3
"""Seedream image generation helper for seedance-story-orchestrator.

Default model: doubao-seedream-5-0-260128
API: https://ark.cn-beijing.volces.com/api/v3/images/generations
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional

BASE_URL = "https://ark.cn-beijing.volces.com/api/v3/images/generations"
DEFAULT_MODEL = "doubao-seedream-5-0-260128"


class SeedreamError(Exception):
    pass


def get_api_key() -> str:
    key = os.environ.get("ARK_API_KEY")
    if not key:
        raise SeedreamError("ARK_API_KEY environment variable is not set.")
    return key


def api_request(payload: Dict[str, Any]) -> Dict[str, Any]:
    api_key = get_api_key()

    req = urllib.request.Request(
        BASE_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        try:
            obj = json.loads(raw)
            msg = obj.get("error", {}).get("message", raw)
        except json.JSONDecodeError:
            msg = raw
        raise SeedreamError(f"HTTP {e.code}: {msg}")
    except urllib.error.URLError as e:
        raise SeedreamError(f"Network error: {e.reason}")


def find_first_url(obj: Any) -> str:
    if isinstance(obj, dict):
        for k in ("url", "image_url", "imageUrl"):
            v = obj.get(k)
            if isinstance(v, str) and v.startswith(("http://", "https://")):
                return v
        for v in obj.values():
            u = find_first_url(v)
            if u:
                return u
    elif isinstance(obj, list):
        for item in obj:
            u = find_first_url(item)
            if u:
                return u
    return ""


def parse_bool(v: str) -> bool:
    s = str(v).strip().lower()
    if s in {"1", "true", "yes", "y"}:
        return True
    if s in {"0", "false", "no", "n"}:
        return False
    raise argparse.ArgumentTypeError(f"Boolean expected, got: {v}")


def create_one(
    prompt: str,
    model: str,
    size: str,
    response_format: str,
    sequential_image_generation: str,
    stream: bool,
    watermark: bool,
    dry_run: bool,
) -> Dict[str, Any]:
    payload = {
        "model": model,
        "prompt": prompt,
        "sequential_image_generation": sequential_image_generation,
        "response_format": response_format,
        "size": size,
        "stream": stream,
        "watermark": watermark,
    }

    if dry_run:
        return {"dry_run": True, "payload": payload, "image_url": ""}

    resp = api_request(payload)
    image_url = find_first_url(resp)
    return {"payload": payload, "response": resp, "image_url": image_url}


def cmd_create(args: argparse.Namespace) -> None:
    out = create_one(
        prompt=args.prompt,
        model=args.model,
        size=args.size,
        response_format=args.response_format,
        sequential_image_generation=args.sequential_image_generation,
        stream=args.stream,
        watermark=args.watermark,
        dry_run=args.dry_run,
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))


def cmd_storyboard(args: argparse.Namespace) -> None:
    storyboard_path = Path(args.storyboard).expanduser()
    if not storyboard_path.exists():
        raise SeedreamError(f"storyboard file not found: {storyboard_path}")

    data = json.loads(storyboard_path.read_text(encoding="utf-8"))
    shots = data.get("shots", [])
    if not isinstance(shots, list) or not shots:
        raise SeedreamError("storyboard.shots must be a non-empty array")

    run_id = time.strftime("%Y%m%d-%H%M%S")
    out_dir = Path(args.output_dir).expanduser() if args.output_dir else storyboard_path.parent
    images_dir = out_dir / f"images-{run_id}"
    images_dir.mkdir(parents=True, exist_ok=True)

    results: List[Dict[str, Any]] = []
    failures = 0

    for i, shot in enumerate(shots, start=1):
        shot_id = shot.get("id", f"s{i:02d}")

        # v0.1.6-a: Prefer image_prompt over prompt (fallback for backward compatibility)
        prompt = str(
            shot.get(args.prompt_field) or
            shot.get("image_prompt") or
            shot.get("prompt") or
            ""
        ).strip()

        if not prompt:
            results.append({
                "shot_id": shot_id,
                "status": "skipped",
                "error": "missing prompt",
            })
            failures += 1
            continue

        try:
            out = create_one(
                prompt=prompt,
                model=args.model,
                size=args.size,
                response_format=args.response_format,
                sequential_image_generation=args.sequential_image_generation,
                stream=args.stream,
                watermark=args.watermark,
                dry_run=args.dry_run,
            )
            results.append({
                "shot_id": shot_id,
                "status": "succeeded",
                "prompt": prompt,
                "image_url": out.get("image_url", ""),
                "dry_run": bool(args.dry_run),
                "raw": out.get("response", out.get("payload", {})),
            })
        except Exception as exc:
            failures += 1
            results.append({
                "shot_id": shot_id,
                "status": "failed",
                "prompt": prompt,
                "error": str(exc),
            })

        if args.sleep_seconds > 0 and i < len(shots):
            time.sleep(args.sleep_seconds)

    out_obj = {
        "version": "storyboard.images.v1",
        "run_id": run_id,
        "storyboard": str(storyboard_path.resolve()),
        "model": args.model,
        "size": args.size,
        "response_format": args.response_format,
        "shots_total": len(shots),
        "failures": failures,
        "shots": results,
    }

    out_path = Path(args.output).expanduser() if args.output else images_dir / f"storyboard.images.v1.json"
    out_path.write_text(json.dumps(out_obj, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps({
        "ok": failures == 0,
        "output": str(out_path),
        "images_dir": str(images_dir),
        "shots_total": len(shots),
        "failures": failures,
    }, ensure_ascii=False, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(description="Seedream image generation helper")
    sub = parser.add_subparsers(dest="command")

    p_create = sub.add_parser("create", help="Generate one image")
    p_create.add_argument("--prompt", required=True)
    p_create.add_argument("--model", default=DEFAULT_MODEL)
    p_create.add_argument("--size", default="2K")
    p_create.add_argument("--response-format", default="url", choices=["url", "b64_json"])
    p_create.add_argument("--sequential-image-generation", default="disabled", choices=["disabled", "auto", "enabled"])
    p_create.add_argument("--stream", type=parse_bool, default=False)
    p_create.add_argument("--watermark", type=parse_bool, default=True)
    p_create.add_argument("--dry-run", action="store_true")

    p_story = sub.add_parser("storyboard", help="Generate one image per shot from storyboard")
    p_story.add_argument("--storyboard", required=True)
    p_story.add_argument("--output")
    p_story.add_argument("--output-dir")
    p_story.add_argument("--prompt-field", default="image_prompt", help="Shot field to use as prompt (default: image_prompt for v0.1.6-a)")
    p_story.add_argument("--model", default=DEFAULT_MODEL)
    p_story.add_argument("--size", default="2K")
    p_story.add_argument("--response-format", default="url", choices=["url", "b64_json"])
    p_story.add_argument("--sequential-image-generation", default="disabled", choices=["disabled", "auto", "enabled"])
    p_story.add_argument("--stream", type=parse_bool, default=False)
    p_story.add_argument("--watermark", type=parse_bool, default=True)
    p_story.add_argument("--sleep-seconds", type=float, default=0.0)
    p_story.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "create":
        cmd_create(args)
    elif args.command == "storyboard":
        cmd_storyboard(args)


if __name__ == "__main__":
    try:
        main()
    except SeedreamError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
```

