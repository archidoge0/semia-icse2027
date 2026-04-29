---
name: subskill-generation-rule
description: Define and enforce project orgnization rules for generating subskills. put generated recommendation outputs under data/, place new feature scripts under subskills/<feature>/, and optionally add SKILL.md inside each feature folder to keep main skill root clean.
---

# Subskill Generate Rule

Apply these rules for future updates:

1. Store newly generated recommendation/result artifacts in `data/`.
2. Place newly generated code scripts in `subskills/<feature>/`.
3. Use one folder per feature under `subskills/`.
4. Add `SKILL.md` inside the feature folder when behavior/usage needs instructions.
5. Avoid adding one-off scripts and generated files in the main skill root.

Recommended layout:

```text
<skill>/
  SKILL.md
  config.json
  data/
  subskills/
    <feature-a>/
      SKILL.md
      *.py
    <feature-b>/
      SKILL.md
      *.py
```

## When to Use

- Creating new subskills
- Organizing existing features
- Enforcing file placement conventions
- Keeping skill root clean

## [Additional Markdown]

### README.md

# subskill-generate-rule

Defines file placement rules for skill evolution, so the main skill root stays clean and maintainable.

## Rules

1. Store newly generated recommendation/analysis artifacts in `data/`.
2. Put newly generated feature scripts in `subskills/<feature>/`.
3. Use one folder per feature under `subskills/`.
4. Add a local `SKILL.md` inside each feature folder when usage instructions are needed.
5. Do not place one-off scripts or generated artifacts in the skill root.

## Recommended Layout

```text
<skill>/
  SKILL.md
  config.json
  data/
  subskills/
    <feature-a>/
      SKILL.md
      *.py
    <feature-b>/
      SKILL.md
      *.py
```

## Examples

- Config optimization script: `subskills/config-optimization/optimize_from_aggressive.py`
- Daily recommendation script: `subskills/daily-recommendation/generate_daily_recommendation.py`
- Recommendation artifact: `data/today_recommendation_2026-02-14.json`

## When to Use

- The skill is iterated frequently and root-level temporary files accumulate.
- The workflow usually follows: optimize config first, then generate recommendations.
- New features should be independently maintainable by module.

### README.zh.md

# subskill-generate-rule

用于约束技能迭代时的新文件落盘位置，保持主技能根目录整洁、可维护。

## 规则

1. 新生成的推荐结果/分析结果文件统一放到 `data/`。
2. 新生成的功能代码统一放到 `subskills/<feature>/`。
3. 每个新功能使用独立文件夹。
4. 需要说明用法时，在该功能目录下补充 `SKILL.md`。
5. 避免把一次性脚本和生成产物直接放在技能根目录。

## 推荐目录结构

```text
<skill>/
  SKILL.md
  config.json
  data/
  subskills/
    <feature-a>/
      SKILL.md
      *.py
    <feature-b>/
      SKILL.md
      *.py
```

## 示例

- 配置优化脚本：`subskills/config-optimization/optimize_from_aggressive.py`
- 每日推荐脚本：`subskills/daily-recommendation/generate_daily_recommendation.py`
- 推荐结果：`data/today_recommendation_2026-02-14.json`

## 适用场景

- 功能持续迭代，容易在根目录堆积临时脚本和产物。
- 需要“先优化配置，再生成推荐”的固定流程。
- 希望后续新增功能可按模块独立维护。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kenera",
  "slug": "subskill-generation-rule",
  "displayName": "Subskill Generation Rule",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1771050657333,
    "commit": "https://github.com/openclaw/skills/commit/24769b77145be843dab59f58c0bcc2ec5dbb7848"
  },
  "history": []
}
```

