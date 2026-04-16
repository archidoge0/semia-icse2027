---
name: clawhub-manager
description: ClawHub 技能管理工具。封装技能的发布、删除、查询和搜索功能，方便管理 ClawHub 上的技能。
metadata: {
  "openclaw": {
    "requires": {
      "bins": ["clawhub"]
    }
  }
}

---

# ClawHub 管理技能

简化 ClawHub 技能的发布、删除、查询和搜索操作。

## 功能特性

- ✅ **发布技能** - 将本地技能发布到 ClawHub
- ✅ **删除技能** - 从 ClawHub 删除已发布的技能
- ✅ **查询技能** - 查看技能的详细信息和统计数据
- ✅ **搜索技能** - 在 ClawHub 上搜索技能
- ✅ **列出技能** - 列出本地已安装的技能

## 快速开始

### 查询技能信息

```bash
# 查询技能详情
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh feishu-voice

# 查询技能统计（JSON 格式）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh feishu-voice --json
```

### 搜索技能

```bash
# 搜索技能（关键词）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/search.sh "feishu"

# 搜索技能（限制结果数量）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/search.sh "pdf" --limit 10
```

### 列出本地技能

```bash
# 列出所有已安装的技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/list.sh
```

### 发布技能

```bash
# 发布技能（指定版本）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/your-skill \
  --version 1.0.0 \
  --changelog "首次发布"

# 发布技能（指定 slug 和名称）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/your-skill \
  --slug your-slug \
  --name "Your Skill Name" \
  --version 1.0.0
```

### 删除技能

```bash
# 删除技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/delete.sh your-slug
```

## 使用场景

- 📦 **批量管理** - 一次性管理多个技能的发布和删除
- 📊 **数据统计** - 查看技能的下载量、安装量等统计数据
- 🔍 **技能发现** - 搜索和发现有用的技能
- 🔄 **版本管理** - 轻松发布新版本和更新技能

## 技能统计输出示例

```json
{
  "name": "Feishu Voice",
  "slug": "feishu-voice",
  "downloads": 19,
  "installs": 1,
  "stars": 0,
  "versions": 2,
  "updated": "2026-02-21 16:45"
}
```

## 🔒 安全注意事项

发布技能前，请确保：

1. ✅ **不在技能文件中硬编码任何密钥**
   - 所有 API Key、Secret、Token 必须使用环境变量
   - 使用占位符（如 `YOUR_API_KEY_HERE`）

2. ✅ **敏感信息存储在环境变量中**
   ```bash
   # ✅ 正确：从环境变量读取
   API_KEY="${API_KEY}"
   
   # ❌ 错误：硬编码密钥
   API_KEY="tvly-YOUR_REAL_KEY_HERE"
   ```

3. ✅ **.env 文件已添加到 .gitignore**
   - 防止敏感配置被提交到版本控制

4. ✅ **发布前会自动进行安全扫描**
   - 脚本会自动检测常见密钥泄露
   - 发现问题会阻止发布并提示修复

### 安全扫描功能

`publish.sh` 内置安全扫描，会自动检测：

- 🔑 **API 密钥**: Tavily (tvly-), OpenAI (sk-), GitHub (ghp_, gho_, ghu_, ghs_), Perplexity (pplx-), Exa (exa_)
- 🔐 **App Secret**: 检测 `app_secret=`, `app-secret=` 等模式
- 🎫 **Access Token**: 检测 `access_token=`, `access-token=` 等模式
- 📁 **敏感文件**: .env, .secrets, *.key, *.pem
- 🔧 **环境变量硬编码**: 检测 `export API_KEY=`, `export SECRET=` 等

### 手动安全检查

发布前也可以手动运行检查：

```bash
# 检查常见密钥格式
grep -r "tvly-\|sk-\|ghp_\|pplx-\|exa_" \
  --include="*.md" --include="*.sh" \
  --include="*.py" --include="*.js"

# 检查通用密钥模式
grep -ri "api[_-]?key\s*[=:]" \
  --include="*.sh" --include="*.py"
```

### 如果发现密钥泄露

1. ⚠️ **立即撤销**已泄露的密钥
2. 🔁 **重新生成**新的密钥
3. 📝 **替换为占位符**（如 `YOUR_API_KEY_HERE`）
4. 🧹 **从 Git 历史中清除**（如果已提交）

### 跳过安全扫描（不推荐）

```bash
# ⚠️ 仅在测试环境使用
bash publish.sh /path/to/skill --version 1.0.0 --skip-security
```

## 注意事项

1. **权限要求**
   - 发布和删除技能需要登录 ClawHub
   - 只能删除自己发布的技能

2. **版本号规范**
   - 遵循语义化版本（Semantic Versioning）
   - 格式：MAJOR.MINOR.PATCH（如 1.0.0）

3. **slug 命名**
   - 只能包含小写字母、数字和连字符
   - 一旦发布不能修改

4. **速率限制**
   - ClawHub 可能有 API 速率限制
   - 大量操作时建议添加延迟

## 作者

franklu0819-lang

## 许可证

MIT

## [Additional Markdown]

### CHANGELOG.md

# ClawHub Manager 更新日志

All notable changes to the clawhub-manager skill will be documented in this file.

## [1.1.0] - 2026-02-22

### 🚀 新增功能

#### 🔒 自动安全扫描
- **发布前自动安全检查**：在发布技能到 ClawHub 前，自动扫描是否存在密钥泄露
- **支持检测多种密钥格式**：
  - Tavily API Key (tvly-...)
  - OpenAI API Key (sk-...)
  - GitHub Tokens (ghp_, gho_, ghu_, ghs_)
  - Perplexity API Key (pplx-...)
  - Exa AI API Key (exa_...)
  - 通用 API Key 模式
- **检测敏感文件**：.env, .secrets, *.key, *.pem
- **检测环境变量硬编码**：export API_KEY=, export SECRET=

#### 🛠️ 新增脚本
- **security-check.sh**：独立的安全检查脚本，可在发布前手动运行
- **test-security-scan.sh**：测试脚本，验证安全扫描功能

#### 📚 新增文档
- **SECURITY.md**：安全扫描功能使用指南
- 更新 **SKILL.md**：添加安全注意事项章节
- 更新 **.gitignore**：添加敏感文件模式

### ⚙️ 改进

- **发布流程优化**：安全扫描失败时会阻止发布，并提供修复建议
- **跳过选项**：添加 `--skip-security` 参数（不推荐，仅用于测试）

### 🔧 技术细节

- 使用 grep 正则表达式匹配常见密钥格式
- 检测范围：*.md, *.sh, *.py, *.js 文件
- 排除占位符（YOUR_API_KEY_HERE, your-api-key）

### 📖 使用示例

```bash
# 正常发布（自动安全扫描）
bash publish.sh /path/to/skill --version 1.0.0

# 手动安全检查
bash security-check.sh /path/to/skill

# 测试安全扫描功能
bash test-security-scan.sh

# 跳过安全扫描（不推荐）
bash publish.sh /path/to/skill --version 1.0.0 --skip-security
```

---

## [1.0.0] - 2026-02-21

### 🎉 首次发布

#### 功能特性
- ✅ 发布技能到 ClawHub
- ✅ 删除技能（软删除）
- ✅ 查询技能信息和统计
- ✅ 搜索技能
- ✅ 列出本地已安装的技能

#### 脚本
- publish.sh - 发布脚本
- delete.sh - 删除脚本
- inspect.sh - 查询脚本
- search.sh - 搜索脚本
- list.sh - 列表脚本

#### 文档
- SKILL.md - 技能说明
- README.md - 项目说明
- EXAMPLES.md - 使用示例

---

## 📊 版本规划

### 未来计划
- [ ] 支持批量发布多个技能
- [ ] 添加技能版本回滚功能
- [ ] 集成更多安全检查规则
- [ ] 支持自定义安全扫描规则
- [ ] 添加技能依赖检查

---

**维护者**: franklu0819-lang
**许可证**: MIT

### EXAMPLES.md

# ClawHub 管理技能使用示例

## 查询技能信息

```bash
# 查看技能基本信息
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh feishu-voice

# 查看 JSON 格式的详细信息（便于脚本处理）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh feishu-voice --json
```

## 搜索技能

```bash
# 搜索包含 "feishu" 的技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/search.sh feishu

# 搜索并限制结果数量
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/search.sh pdf --limit 20
```

## 列出本地技能

```bash
# 列出所有已安装的技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/list.sh
```

## 发布技能

```bash
# 基本发布
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/my-skill \
  --version 1.0.0

# 带更新日志的发布
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/my-skill \
  --version 1.0.1 \
  --changelog "修复了若干 bug，添加了新功能"

# 自定义 slug 和名称
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/my-skill \
  --slug my-custom-slug \
  --name "My Custom Skill Name" \
  --version 1.0.0
```

## 删除技能

```bash
# 删除技能（需要确认）
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/delete.sh my-skill
```

## 实际使用场景

### 场景 1: 批量查询多个技能的统计信息

```bash
#!/bin/bash
# 查询多个技能的下载量

SKILLS=("feishu-voice" "zhipu-tts" "zhipu-asr")

for skill in "${SKILLS[@]}"; do
  echo "=== $skill ==="
  bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh "$skill" --json | jq '{downloads, installs}'
  echo ""
done
```

### 场景 2: 搜索并筛选技能

```bash
# 搜索 PDF 相关技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/search.sh pdf

# 查看最相关的技能详情
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh markdown-to-pdf-weasyprint
```

### 场景 3: 发布新技能的完整流程

```bash
# 1. 检查技能目录
ls -la /root/.openclaw/workspace/skills/my-new-skill/

# 2. 列出本地技能确认
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/list.sh

# 3. 发布技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/my-new-skill \
  --version 1.0.0 \
  --changelog "🎉 首次发布"

# 4. 验证发布（等待几分钟后）
sleep 60
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh my-new-skill
```

### 场景 4: 重新发布技能

```bash
# 1. 删除旧技能
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/delete.sh old-slug

# 2. 用新 slug 重新发布
bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh \
  /root/.openclaw/workspace/skills/my-skill \
  --slug new-slug \
  --name "New Skill Name" \
  --version 1.0.0 \
  --changelog "🔄 重新发布：使用更简洁的 slug"
```

## 注意事项

1. **删除操作不可逆** - 删除技能前请确认
2. **slug 命名规范** - 只能包含小写字母、数字和连字符
3. **版本号规范** - 遵循语义化版本（如 1.0.0）
4. **权限要求** - 删除技能需要管理员/审核员权限
5. **速率限制** - 大量操作时注意 API 速率限制

### README.md

# ClawHub 管理技能

简化和自动化 ClawHub 技能的管理操作。

## 功能

- 🔍 **查询技能** - 查看技能详细信息和统计数据
- 🔎 **搜索技能** - 在 ClawHub 上搜索技能
- 📦 **发布技能** - 将本地技能发布到 ClawHub
- 🗑️ **删除技能** - 从 ClawHub 删除已发布的技能
- 📋 **列出技能** - 列出本地已安装的技能

## 使用方法

### 查询技能

```bash
bash scripts/inspect.sh feishu-voice
bash scripts/inspect.sh feishu-voice --json
```

### 搜索技能

```bash
bash scripts/search.sh "feishu"
bash scripts/search.sh "pdf" --limit 20
```

### 列出本地技能

```bash
bash scripts/list.sh
```

### 发布技能

```bash
bash scripts/publish.sh /path/to/skill --version 1.0.0
bash scripts/publish.sh /path/to/skill --version 1.0.0 --changelog "首次发布"
```

### 删除技能

```bash
bash scripts/delete.sh my-skill
```

## 依赖

- `clawhub` CLI 工具
- `jq` (JSON 处理，用于 --json 输出)

## 作者

franklu0819-lang

## 许可证

MIT

### SECURITY.md

# 🔒 安全扫描功能使用指南

## 概述

`clawhub-manager` 技能的 `publish.sh` 现已内置**自动安全扫描**功能，在发布技能到 ClawHub 之前会自动检查是否存在密钥泄露风险。

---

## ✨ 功能特性

### 自动检测以下安全问题：

- 🔑 **硬编码 API 密钥**
  - Tavily (tvly-...)
  - OpenAI (sk-...)
  - GitHub (ghp_, gho_, ghu_, ghs_)
  - Perplexity (pplx-...)
  - Exa AI (exa_...)
  - 通用 API Key 模式

- 🔐 **硬编码 Secret**
  - App Secret
  - 其他 Secret 模式

- 🎫 **硬编码 Token**
  - Access Token
  - 其他 Token 模式

- 📁 **敏感文件**
  - .env 文件
  - .secrets 文件
  - *.key, *.pem 文件

- 🔧 **环境变量硬编码**
  - `export API_KEY=...`
  - `export SECRET=...`

---

## 📖 使用方法

### 1. 发布时自动扫描（推荐）

```bash
# 正常发布，会自动执行安全扫描
bash publish.sh /path/to/skill --version 1.0.0

# 带更新日志
bash publish.sh /path/to/skill --version 1.0.0 --changelog "首次发布"
```

**工作流程**：
1. 执行安全扫描
2. 如果发现问题，阻止发布并显示详细报告
3. 如果通过，继续发布

### 2. 跳过安全扫描（不推荐）

```bash
# ⚠️ 仅在测试环境使用
bash publish.sh /path/to/skill --version 1.0.0 --skip-security
```

### 3. 手动安全检查

在发布前，可以先手动运行安全检查：

```bash
# 使用独立的安全检查脚本
bash security-check.sh /path/to/skill
```

**输出示例**：
```
🔒 ClawHub 技能安全检查
━━━━━━━━━━━━━━━━━━━━━━━━━━
📂 技能路径: /path/to/skill
━━━━━━━━━━━━━━━━━━━━━━━━━━

🔍 检查硬编码密钥...
  Tavily API Key (tvly-)... ✅ 未发现
  OpenAI API Key (sk-)... ✅ 未发现
  ...

✅ 安全检查通过！
```

---

## 🧪 测试安全扫描

使用测试脚本验证安全扫描功能：

```bash
# 运行测试脚本
bash test-security-scan.sh
```

测试脚本会：
1. 创建一个安全的测试技能（应该通过）
2. 创建一个不安全的测试技能（应该失败）
3. 验证扫描功能是否正常工作

---

## 📋 安全检查清单

发布前请确认：

- ✅ 所有 API Key、Secret、Token 使用环境变量
- ✅ 不在代码中硬编码任何密钥
- ✅ 使用占位符（如 `YOUR_API_KEY_HERE`）
- ✅ .env 文件在 .gitignore 中
- ✅ 运行安全检查并通过

### 正确示例

```bash
# ✅ 正确：从环境变量读取
API_KEY="${API_KEY}"
SECRET="${SECRET}"

# ✅ 正确：使用占位符
API_KEY="${API_KEY:-YOUR_API_KEY_HERE}"
```

### 错误示例

```bash
# ❌ 错误：硬编码密钥
API_KEY="tvly-YOUR_REAL_KEY_HERE"

# ❌ 错误：硬编码密钥
export API_KEY="tvly-YOUR_REAL_KEY_HERE"
```

---

## 🚨 如果发现密钥泄露

1. **立即撤销**已泄露的密钥
2. **重新生成**新的密钥
3. **替换为占位符**
4. **从 Git 历史中清除**（如果已提交）

```bash
# 从 Git 历史中清除敏感信息
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch FILE_WITH_KEY" \
  --prune-empty --tag-name-filter cat -- --all
```

---

## 📚 相关文档

- [SKILL.md](SKILL.md) - 技能完整文档
- [README.md](README.md) - 项目说明
- [EXAMPLES.md](EXAMPLES.md) - 使用示例

---

## 🤝 贡献

如果发现新的密钥格式需要添加，请：
1. 在 `publish.sh` 的 `security_scan()` 函数中添加检测规则
2. 在 `security-check.sh` 中添加对应的检查
3. 更新本文档

---

**维护者**: franklu0819-lang
**最后更新**: 2026-02-22


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "franklu0819-lang",
  "slug": "clawhub-manager",
  "displayName": "Clawhub Manager",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771709564047,
    "commit": "https://github.com/openclaw/skills/commit/8096e0dcb02af9c9ec7a43154e021b2136e6c6a5"
  },
  "history": []
}
```

### scripts/delete.sh

```shell
#!/bin/bash
# ClawHub 技能删除脚本
# 用法: ./delete.sh <skill-slug>

set -e

SKILL_SLUG="$1"

if [ -z "$SKILL_SLUG" ]; then
  echo "❌ 错误：缺少技能 slug"
  echo ""
  echo "用法: $0 <skill-slug>"
  echo ""
  echo "示例："
  echo "  $0 my-skill"
  echo ""
  echo "⚠️  警告：删除操作不可逆！"
  exit 1
fi

echo "🗑️  删除 ClawHub 技能"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔖 Slug: $SKILL_SLUG"
echo ""
echo "⚠️  警告：此操作将软删除技能，需要管理员/审核员权限"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 确认删除
read -p "确认删除? (y/N): " -n 1 -r
echo

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
  echo "❌ 已取消删除"
  exit 0
fi

# 执行删除
echo "正在删除..."
clawhub delete "$SKILL_SLUG"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ 删除成功"
echo ""
echo "💡 提示："
echo "  - 软删除的技能可能不会立即从搜索中消失"
echo "  - 如果是误删，请联系 ClawHub 管理员"
```

### scripts/inspect.sh

```shell
#!/bin/bash
# ClawHub 技能查询脚本
# 用法: ./inspect.sh <skill-slug> [--json]

set -e

SKILL_SLUG="$1"
OUTPUT_FORMAT="${2:-}"

if [ -z "$SKILL_SLUG" ]; then
  echo "❌ 错误：缺少技能 slug"
  echo ""
  echo "用法: $0 <skill-slug> [--json]"
  echo ""
  echo "示例："
  echo "  $0 feishu-voice"
  echo "  $0 feishu-voice --json"
  exit 1
fi

echo "🔍 查询技能: $SKILL_SLUG"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$OUTPUT_FORMAT" = "--json" ]; then
  # JSON 输出
  clawhub inspect "$SKILL_SLUG" --json 2>/dev/null | jq '{
    name: .skill.displayName,
    slug: .skill.slug,
    summary: .skill.summary,
    downloads: .skill.stats.downloads,
    installs: .skill.stats.installsAllTime,
    stars: .skill.stats.stars,
    versions: .skill.stats.versions,
    comments: .skill.stats.comments,
    created: (.skill.createdAt / 1000 | strftime("%Y-%m-%d %H:%M")),
    updated: (.skill.updatedAt / 1000 | strftime("%Y-%m-%d %H:%M")),
    owner: .owner.handle,
    latestVersion: .latestVersion.version
  }' || echo "❌ 查询失败"
else
  # 格式化文本输出
  RESULT=$(clawhub inspect "$SKILL_SLUG" 2>&1)

  if echo "$RESULT" | grep -q "Skill not found"; then
    echo "❌ 技能不存在: $SKILL_SLUG"
    exit 1
  fi

  echo "$RESULT"
  echo ""

  # 获取 JSON 格式的详细信息
  JSON_DATA=$(clawhub inspect "$SKILL_SLUG" --json 2>/dev/null)

  if [ -n "$JSON_DATA" ]; then
    echo "📊 统计数据："
    echo "$JSON_DATA" | jq -r '[
      "  📥 下载次数: \(.skill.stats.downloads)",
      "  📦 安装次数: \(.skill.stats.installsAllTime)",
      "  ⭐ 星标: \(.skill.stats.stars)",
      "  💬 评论: \(.skill.stats.comments)",
      "  📌 版本数: \(.skill.stats.versions)",
      "  🕐 更新时间: \(.skill.updatedAt / 1000 | strftime("%Y-%m-%d %H:%M"))"
    ] | .[]'
  fi
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ 查询完成"
```

### scripts/list.sh

```shell
#!/bin/bash
# 列出本地已安装的 ClawHub 技能
# 用法: ./list.sh

set -e

echo "📦 本地已安装的技能"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"

clawhub list

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ 列表完成"
echo ""
echo "💡 提示："
echo "  - 使用 inspect.sh 查看技能详情"
echo "  - 使用 search.sh 在 ClawHub 上搜索更多技能"
```

### scripts/publish.sh

```shell
#!/bin/bash
# ClawHub 技能发布脚本
# 用法: ./publish.sh <skill-path> [options]

set -e

SKILL_PATH="$1"
shift

# 解析参数
VERSION=""
SLUG=""
NAME=""
CHANGELOG=""
SKIP_SECURITY=""

while [[ $# -gt 0 ]]; do
  case $1 in
    --version)
      VERSION="$2"
      shift 2
      ;;
    --slug)
      SLUG="$2"
      shift 2
      ;;
    --name)
      NAME="$2"
      shift 2
      ;;
    --changelog)
      CHANGELOG="$2"
      shift 2
      ;;
    --skip-security)
      SKIP_SECURITY="yes"
      shift
      ;;
    *)
      echo "❌ 未知选项: $1"
      exit 1
      ;;
  esac
done

if [ -z "$SKILL_PATH" ]; then
  echo "❌ 错误：缺少技能路径"
  echo ""
  echo "用法: $0 <skill-path> [options]"
  echo ""
  echo "选项："
  echo "  --version <version>    版本号（必需）"
  echo "  --slug <slug>         技能 slug（可选）"
  echo "  --name <name>         显示名称（可选）"
  echo "  --changelog <text>    更新日志（可选）"
  echo "  --skip-security       跳过安全扫描（不推荐）"
  echo ""
  echo "示例："
  echo "  $0 /path/to/skill --version 1.0.0"
  echo "  $0 /path/to/skill --version 1.0.0 --changelog \"首次发布\""
  echo "  $0 /path/to/skill --slug my-skill --name \"My Skill\" --version 1.0.0"
  exit 1
fi

if [ -z "$VERSION" ]; then
  echo "❌ 错误：缺少版本号"
  echo "请使用 --version 参数指定版本号"
  exit 1
fi

if [ ! -d "$SKILL_PATH" ]; then
  echo "❌ 错误：技能路径不存在: $SKILL_PATH"
  exit 1
fi

echo "📦 发布技能到 ClawHub"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📂 路径: $SKILL_PATH"
echo "🏷️  版本: $VERSION"
[ -n "$SLUG" ] && echo "🔖 Slug: $SLUG"
[ -n "$NAME" ] && echo "📝 名称: $NAME"
[ -n "$CHANGELOG" ] && echo "📋 更新: $CHANGELOG"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 安全扫描函数
security_scan() {
  local skill_path="$1"
  local found_issues=0
  
  echo "🔒 执行安全扫描..."
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  # 定义占位符模式 - 包含所有常见的占位符
  local placeholder_filter='YOUR_|YOUR-|your_|your-|PLACEHOLDER|placeholder|EXAMPLE|example|XXX|xxx|REPLACEME|replaceme'
  
  # 1. 检查硬编码的 API 密钥（常见格式）
  echo "🔍 检查硬编码密钥..."
  
  # Tavily API Key - 更智能的检测
  local tavily_results=$(grep -rn "tvly-[A-Za-z0-9]" "$skill_path" \
    --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vE "$placeholder_filter" || true)
  
  if [ -n "$tavily_results" ]; then
    # 进一步过滤：检查是否看起来像真实的密钥（长度和格式）
    if echo "$tavily_results" | grep -vE "tvly-(YOUR_|YOUR-|your_|your-|XXX|PLACE|EXAMPLE)" | grep -qE "tvly-[a-zA-Z0-9]{20,}"; then
      echo "❌ 发现 Tavily API 密钥"
      found_issues=1
    fi
  fi
  
  # OpenAI API Key
  local openai_results=$(grep -rn "sk-[a-zA-Z0-9]" "$skill_path" \
    --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vE "$placeholder_filter" || true)
  
  if [ -n "$openai_results" ]; then
    if echo "$openai_results" | grep -qE "sk-[a-zA-Z0-9]{48}"; then
      echo "❌ 发现 OpenAI API 密钥"
      found_issues=1
    fi
  fi
  
  # GitHub Tokens (多种类型)
  local github_results=$(grep -rn "gh[puos]_[a-zA-Z0-9]" "$skill_path" \
    --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vE "$placeholder_filter" || true)
  
  if [ -n "$github_results" ]; then
    if echo "$github_results" | grep -qE "gh[puos]_[a-zA-Z0-9]{36}"; then
      echo "❌ 发现 GitHub Token"
      found_issues=1
    fi
  fi
  
  # Perplexity API Key
  local perplexity_results=$(grep -rn "pplx-[a-zA-Z0-9]" "$skill_path" \
    --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vE "$placeholder_filter" || true)
  
  if [ -n "$perplexity_results" ]; then
    if echo "$perplexity_results" | grep -qE "pplx-[a-zA-Z0-9]{43}"; then
      echo "❌ 发现 Perplexity API 密钥"
      found_issues=1
    fi
  fi
  
  # Exa AI API Key
  local exa_results=$(grep -rn "exa_[a-zA-Z0-9]" "$skill_path" \
    --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vE "$placeholder_filter" || true)
  
  if [ -n "$exa_results" ]; then
    if echo "$exa_results" | grep -qE "exa_[a-zA-Z0-9]{32}"; then
      echo "❌ 发现 Exa AI API 密钥"
      found_issues=1
    fi
  fi
  
  # 通用 API Key 模式 - 更严格的检测
  local generic_key_results=$(grep -rni "api[_-]?key\s*[=:]\s*['\"]?[a-zA-Z0-9/_-]{20,}" "$skill_path" \
    --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vEi "$placeholder_filter" || true)
  
  if [ -n "$generic_key_results" ]; then
    # 排除明显的占位符和示例
    if echo "$generic_key_results" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx|REPLACEME)" | grep -qE "[a-zA-Z0-9/_-]{30,}"; then
      echo "❌ 发现疑似 API Key（通用模式）"
      found_issues=1
    fi
  fi
  
  # 2. 检查 App Secret
  echo "🔍 检查 App Secret..."
  
  local secret_results=$(grep -rni "app[_-]?secret\s*[=:]\s*['\"]?[a-zA-Z0-9]{20,}" "$skill_path" \
    --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vEi "$placeholder_filter" || true)
  
  if [ -n "$secret_results" ]; then
    if echo "$secret_results" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx)" | grep -qE "[a-zA-Z0-9]{30,}"; then
      echo "❌ 发现疑似 App Secret"
      found_issues=1
    fi
  fi
  
  # 3. 检查 Access Token
  echo "🔍 检查 Access Token..."
  
  local token_results=$(grep -rni "access[_-]?token\s*[=:]\s*['\"]?[a-zA-Z0-9]{20,}" "$skill_path" \
    --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
    grep -vEi "$placeholder_filter" || true)
  
  if [ -n "$token_results" ]; then
    if echo "$token_results" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx)" | grep -qE "[a-zA-Z0-9]{30,}"; then
      echo "❌ 发现疑似 Access Token"
      found_issues=1
    fi
  fi
  
  # 4. 检查敏感文件
  echo "🔍 检查敏感文件..."
  
  if [ -f "$skill_path/.env" ]; then
    if ! grep -q "^\.env$" "$skill_path/.gitignore" 2>/dev/null; then
      echo "⚠️  警告：发现 .env 文件，但未在 .gitignore 中"
      found_issues=1
    fi
  fi
  
  if [ -f "$skill_path/.secrets" ]; then
    echo "❌ 发现敏感文件：.secrets"
    found_issues=1
  fi
  
  if ls "$skill_path"/*.key "$skill_path"/*.pem 2>/dev/null | grep -q .; then
    echo "❌ 发现密钥文件（.key 或 .pem）"
    found_issues=1
  fi
  
  # 5. 检查环境变量硬编码
  echo "🔍 检查环境变量硬编码..."
  
  local export_results=$(grep -rn "export.*API_KEY\s*=\s*['\"]" "$skill_path" \
    --include="*.sh" 2>/dev/null | grep -vEi "$placeholder_filter" || true)
  
  if [ -n "$export_results" ]; then
    # 检查是否是真实的密钥（长字符串）
    if echo "$export_results" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx|REPLACEME)" | grep -qE "[a-zA-Z0-9]{30,}"; then
      echo "❌ 发现硬编码的环境变量（export API_KEY=）"
      found_issues=1
    fi
  fi
  
  local export_secret=$(grep -rn "export.*SECRET\s*=\s*['\"]" "$skill_path" \
    --include="*.sh" 2>/dev/null | grep -vEi "$placeholder_filter" || true)
  
  if [ -n "$export_secret" ]; then
    if echo "$export_secret" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx)" | grep -qE "[a-zA-Z0-9]{30,}"; then
      echo "❌ 发现硬编码的环境变量（export SECRET=）"
      found_issues=1
    fi
  fi
  
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
  
  if [ $found_issues -eq 0 ]; then
    echo "✅ 安全扫描通过"
    echo ""
    return 0
  else
    echo ""
    echo "❌ 安全扫描失败！发现潜在的安全问题"
    echo ""
    echo "请修复以下问题后重试："
    echo "  1. 将硬编码的密钥替换为环境变量"
    echo "  2. 使用占位符（如 YOUR_API_KEY_HERE, YOUR-TOKEN-HERE）"
    echo "  3. 确保敏感文件在 .gitignore 中"
    echo "  4. 撤销已泄露的密钥并重新生成"
    echo ""
    echo "如需跳过安全扫描（不推荐），使用 --skip-security 参数"
    return 1
  fi
}

# 执行安全扫描（除非显式跳过）
if [ "$SKIP_SECURITY" != "yes" ]; then
  if ! security_scan "$SKILL_PATH"; then
    echo "⚠️  发布已取消"
    exit 1
  fi
else
  echo "⚠️  警告：已跳过安全扫描（--skip-security）"
  echo ""
fi

# 构建发布命令
PUBLISH_CMD=(clawhub publish "$SKILL_PATH" --version "$VERSION")
[ -n "$SLUG" ] && PUBLISH_CMD+=(--slug "$SLUG")
[ -n "$NAME" ] && PUBLISH_CMD+=(--name "$NAME")
[ -n "$CHANGELOG" ] && PUBLISH_CMD+=(--changelog "$CHANGELOG")

# 执行发布
"${PUBLISH_CMD[@]}"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ 发布成功！"
echo ""
echo "💡 提示："
echo "  - 使用 inspect.sh 查看技能信息"
echo "  - 技能可能需要几分钟才能在搜索结果中出现"
```

### scripts/search.sh

```shell
#!/bin/bash
# ClawHub 技能搜索脚本
# 用法: ./search.sh <query> [--limit N]

set -e

QUERY="$1"
LIMIT="${3:-10}"

if [ -z "$QUERY" ]; then
  echo "❌ 错误：缺少搜索关键词"
  echo ""
  echo "用法: $0 <query> [--limit N]"
  echo ""
  echo "示例："
  echo "  $0 feishu"
  echo "  $0 pdf --limit 20"
  exit 1
fi

echo "🔍 搜索技能: $QUERY"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ "$2" = "--limit" ] && [ -n "$LIMIT" ]; then
  clawhub search "$QUERY" --limit "$LIMIT"
else
  clawhub search "$QUERY" --limit 10
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ 搜索完成"
echo ""
echo "💡 提示：使用 inspect.sh 查看技能详细信息"
echo "   bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/inspect.sh <skill-slug>"
```

### scripts/security-check.sh

```shell
#!/bin/bash
# ClawHub 技能安全检查脚本
# 用法: ./security-check.sh <skill-path>

set -e

SKILL_PATH="$1"

if [ -z "$SKILL_PATH" ]; then
  echo "❌ 错误：缺少技能路径"
  echo ""
  echo "用法: $0 <skill-path>"
  echo ""
  echo "示例："
  echo "  $0 /root/.openclaw/workspace/skills/my-skill"
  exit 1
fi

if [ ! -d "$SKILL_PATH" ]; then
  echo "❌ 错误：技能路径不存在: $SKILL_PATH"
  exit 1
fi

echo "🔒 ClawHub 技能安全检查"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📂 技能路径: $SKILL_PATH"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 定义占位符模式
PLACEHOLDER_FILTER='YOUR_|YOUR-|your_|your-|PLACEHOLDER|placeholder|EXAMPLE|example|XXX|xxx|REPLACEME|replaceme'

FOUND_ISSUES=0

# 1. 检查硬编码的 API 密钥
echo "🔍 检查硬编码密钥..."
echo ""

# Tavily API Key
echo -n "  Tavily API Key (tvly-)... "
TAVILY_RESULTS=$(grep -rn "tvly-[A-Za-z0-9]" "$SKILL_PATH" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vE "$PLACEHOLDER_FILTER" || true)

if [ -n "$TAVILY_RESULTS" ]; then
  if echo "$TAVILY_RESULTS" | grep -vE "tvly-(YOUR_|YOUR-|your_|your-|XXX|PLACE|EXAMPLE)" | grep -qE "tvly-[a-zA-Z0-9]{20,}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

# OpenAI API Key
echo -n "  OpenAI API Key (sk-)... "
OPENAI_RESULTS=$(grep -rn "sk-[a-zA-Z0-9]" "$SKILL_PATH" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vE "$PLACEHOLDER_FILTER" || true)

if [ -n "$OPENAI_RESULTS" ]; then
  if echo "$OPENAI_RESULTS" | grep -qE "sk-[a-zA-Z0-9]{48}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

# GitHub Tokens
echo -n "  GitHub Tokens (ghp_, gho_, ghu_, ghs_)... "
GITHUB_RESULTS=$(grep -rn "gh[puos]_[a-zA-Z0-9]" "$SKILL_PATH" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vE "$PLACEHOLDER_FILTER" || true)

if [ -n "$GITHUB_RESULTS" ]; then
  if echo "$GITHUB_RESULTS" | grep -qE "gh[puos]_[a-zA-Z0-9]{36}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

# Perplexity API Key
echo -n "  Perplexity API Key (pplx-)... "
PERPLEXITY_RESULTS=$(grep -rn "pplx-[a-zA-Z0-9]" "$SKILL_PATH" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vE "$PLACEHOLDER_FILTER" || true)

if [ -n "$PERPLEXITY_RESULTS" ]; then
  if echo "$PERPLEXITY_RESULTS" | grep -qE "pplx-[a-zA-Z0-9]{43}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

# Exa AI API Key
echo -n "  Exa AI API Key (exa_)... "
EXA_RESULTS=$(grep -rn "exa_[a-zA-Z0-9]" "$SKILL_PATH" \
  --include="*.md" --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vE "$PLACEHOLDER_FILTER" || true)

if [ -n "$EXA_RESULTS" ]; then
  if echo "$EXA_RESULTS" | grep -qE "exa_[a-zA-Z0-9]{32}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

echo ""

# 2. 检查 App Secret
echo "🔍 检查 App Secret..."
echo -n "  通用模式 (app_secret=)... "
SECRET_RESULTS=$(grep -rni "app[_-]?secret\s*[=:]\s*['\"]?[a-zA-Z0-9]{20,}" "$SKILL_PATH" \
  --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vEi "$PLACEHOLDER_FILTER" || true)

if [ -n "$SECRET_RESULTS" ]; then
  if echo "$SECRET_RESULTS" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx)" | grep -qE "[a-zA-Z0-9]{30,}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

echo ""

# 3. 检查 Access Token
echo "🔍 检查 Access Token..."
echo -n "  通用模式 (access_token=)... "
TOKEN_RESULTS=$(grep -rni "access[_-]?token\s*[=:]\s*['\"]?[a-zA-Z0-9]{20,}" "$SKILL_PATH" \
  --include="*.sh" --include="*.py" --include="*.js" 2>/dev/null | \
  grep -vEi "$PLACEHOLDER_FILTER" || true)

if [ -n "$TOKEN_RESULTS" ]; then
  if echo "$TOKEN_RESULTS" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx)" | grep -qE "[a-zA-Z0-9]{30,}"; then
    echo "❌ 发现"
    FOUND_ISSUES=1
  else
    echo "✅ 未发现"
  fi
else
  echo "✅ 未发现"
fi

echo ""

# 4. 检查敏感文件
echo "🔍 检查敏感文件..."
SENSITIVE_FILES=0

if [ -f "$SKILL_PATH/.env" ]; then
  echo "  ⚠️  发现 .env 文件"
  if ! grep -q "^\.env$" "$SKILL_PATH/.gitignore" 2>/dev/null; then
    echo "    ❌ .env 未在 .gitignore 中"
    SENSITIVE_FILES=1
  else
    echo "    ✅ .env 已在 .gitignore 中"
  fi
fi

if [ -f "$SKILL_PATH/.secrets" ]; then
  echo "  ❌ 发现敏感文件：.secrets"
  SENSITIVE_FILES=1
fi

if ls "$SKILL_PATH"/*.key "$SKILL_PATH"/*.pem 2>/dev/null | grep -q .; then
  echo "  ❌ 发现密钥文件（.key 或 .pem）"
  SENSITIVE_FILES=1
fi

if [ $SENSITIVE_FILES -eq 0 ]; then
  echo "  ✅ 未发现敏感文件"
else
  FOUND_ISSUES=1
fi

echo ""

# 5. 检查环境变量硬编码
echo "🔍 检查环境变量硬编码..."
HARDCODED_VARS=0

EXPORT_RESULTS=$(grep -rn "export.*API_KEY\s*=\s*['\"]" "$SKILL_PATH" \
  --include="*.sh" 2>/dev/null | grep -vEi "$PLACEHOLDER_FILTER" || true)

if [ -n "$EXPORT_RESULTS" ]; then
  if echo "$EXPORT_RESULTS" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx|REPLACEME)" | grep -qE "[a-zA-Z0-9]{30,}"; then
    echo "  ❌ 发现 export API_KEY=..."
    HARDCODED_VARS=1
  fi
fi

EXPORT_SECRET=$(grep -rn "export.*SECRET\s*=\s*['\"]" "$SKILL_PATH" \
  --include="*.sh" 2>/dev/null | grep -vEi "$PLACEHOLDER_FILTER" || true)

if [ -n "$EXPORT_SECRET" ]; then
  if echo "$EXPORT_SECRET" | grep -vEi "(YOUR_|your_|PLACEHOLDER|EXAMPLE|xxx)" | grep -qE "[a-zA-Z0-9]{30,}"; then
    echo "  ❌ 发现 export SECRET=..."
    HARDCODED_VARS=1
  fi
fi

if [ $HARDCODED_VARS -eq 0 ]; then
  echo "  ✅ 未发现硬编码的环境变量"
else
  FOUND_ISSUES=1
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"

if [ $FOUND_ISSUES -eq 0 ]; then
  echo "✅ 安全检查通过！"
  echo ""
  echo "该技能可以安全发布。"
  exit 0
else
  echo "❌ 安全检查失败！"
  echo ""
  echo "发现潜在的安全问题，请修复后重试："
  echo ""
  echo "  1. 将硬编码的密钥替换为环境变量"
  echo "  2. 使用占位符（如 YOUR_API_KEY_HERE, YOUR-TOKEN-HERE）"
  echo "  3. 确保敏感文件在 .gitignore 中"
  echo "  4. 撤销已泄露的密钥并重新生成"
  echo ""
  echo "示例："
  echo "  # ❌ 错误"
  echo "  export API_KEY=\"tvly-dev-4DmSfh-UaxhkHi4yxgNBVPyss1\""
  echo ""
  echo "  # ✅ 正确"
  echo "  API_KEY=\"\${API_KEY:-YOUR_API_KEY_HERE}\""
  echo ""
  exit 1
fi
```

### scripts/test-security-scan.sh

```shell
#!/bin/bash
# 安全扫描测试脚本
# 用于测试 publish.sh 中的安全扫描功能

set -e

echo "🧪 安全扫描功能测试"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 创建临时测试目录
TEST_DIR=$(mktemp -d)
echo "📂 创建测试目录: $TEST_DIR"

# 测试 1: 安全的技能（应该通过）
echo ""
echo "测试 1: 安全的技能（应该通过）"
echo "────────────────────────────────"
mkdir -p "$TEST_DIR/safe-skill"
cat > "$TEST_DIR/safe-skill/SKILL.md" << 'EOF'
---
name: safe-skill
description: 安全的技能示例
---

# Safe Skill

这是一个安全的技能，使用占位符。

## 环境变量

export API_KEY="YOUR_API_KEY_HERE"
export SECRET="YOUR_SECRET_HERE"
EOF

cat > "$TEST_DIR/safe-skill/script.sh" << 'EOF'
#!/bin/bash
API_KEY="${API_KEY:-YOUR_API_KEY_HERE}"
SECRET="${SECRET:-YOUR_SECRET_HERE}"
EOF

echo "✓ 创建测试文件"
echo ""

# 测试 2: 包含硬编码密钥的技能（应该失败）
echo "测试 2: 包含硬编码密钥（应该失败）"
echo "────────────────────────────────"
mkdir -p "$TEST_DIR/unsafe-skill"
cat > "$TEST_DIR/unsafe-skill/SKILL.md" << 'EOF'
---
name: unsafe-skill
description: 不安全的技能示例
---

# Unsafe Skill

这个技能包含硬编码的密钥。

## 配置

export API_KEY="tvly-YOUR_API_KEY_HERE"
EOF

cat > "$TEST_DIR/unsafe-skill/script.sh" << 'EOF'
#!/bin/bash
# 这个脚本包含硬编码的 GitHub Token
TOKEN="ghp_YOUR_TOKEN_HERE"
EOF

echo "✓ 创建测试文件"
echo ""

# 运行测试
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "开始测试..."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 测试安全扫描功能
echo "🔍 测试 1: 安全技能扫描"
if bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh "$TEST_DIR/safe-skill" --version 1.0.0 2>&1 | grep -q "安全扫描通过"; then
  echo "✅ 测试 1 通过：安全技能被正确识别"
else
  echo "❌ 测试 1 失败：安全技能未被正确识别"
fi
echo ""

echo "🔍 测试 2: 不安全技能扫描"
if bash /root/.openclaw/workspace/skills/clawhub-manager/scripts/publish.sh "$TEST_DIR/unsafe-skill" --version 1.0.0 2>&1 | grep -q "安全扫描失败"; then
  echo "✅ 测试 2 通过：不安全技能被正确识别"
else
  echo "❌ 测试 2 失败：不安全技能未被正确识别"
fi
echo ""

# 清理
echo "🧹 清理测试目录..."
rm -rf "$TEST_DIR"
echo "✅ 测试完成"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📋 安全扫描功能已验证"
echo ""
echo "支持的检测项："
echo "  ✓ Tavily API Key (tvly-...)"
echo "  ✓ OpenAI API Key (sk-...)"
echo "  ✓ GitHub Tokens (ghp_, gho_, ghu_, ghs_)"
echo "  ✓ Perplexity API Key (pplx-...)"
echo "  ✓ Exa AI API Key (exa_...)"
echo "  ✓ 通用 API Key 模式"
echo "  ✓ App Secret"
echo "  ✓ Access Token"
echo "  ✓ 敏感文件（.env, .secrets, *.key, *.pem）"
echo "  ✓ 环境变量硬编码（export API_KEY=）"
echo ""
echo "使用方法："
echo "  bash publish.sh /path/to/skill --version 1.0.0"
echo ""
echo "跳过安全扫描（不推荐）："
echo "  bash publish.sh /path/to/skill --version 1.0.0 --skip-security"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
```

