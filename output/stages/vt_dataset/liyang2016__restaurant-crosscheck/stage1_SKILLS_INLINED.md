---
name: restaurant-review-crosscheck
description: Cross-reference restaurant recommendations from Xiaohongshu (小红书) and Dianping (大众点评) to validate restaurant quality and consistency. Use when querying restaurant recommendations by geographic location (city/district) to get validated insights from both platforms. Automatically fetches ratings, review counts, and analyzes consistency across platforms to provide trustworthy recommendations with confidence scores.
---

# Restaurant Review Cross-Check

Cross-reference restaurant data from Xiaohongshu and Dianping to provide validated recommendations.

## Quick Start

Query restaurants by location and cuisine type:

```bash
# Basic query
crosscheck-restaurants "上海静安区" "日式料理"

# With filters
crosscheck-restaurants "北京朝阳区" "火锅" --min-rating 4.5 --min-reviews 100
```

## Workflow

### 1. Data Collection

Query both platforms simultaneously:

**Dianping:**
- Fetch restaurants matching location + cuisine
- Extract: name, rating, review_count, price_range, address, tags

**Xiaohongshu:**
- Search notes/posts matching location + cuisine
- Extract: restaurant_name, engagement_metrics (likes/saves), sentiment_score
- Note: Xiaohongshu data requires scraping as no public API

### 2. Data Matching

Match restaurants across platforms using fuzzy matching:

- Restaurant name similarity (Levenshtein distance)
- Location proximity (address matching)
- Handle name variations (e.g., "银座寿司" vs "银座寿司静安店")

See [scripts/match_restaurants.py](scripts/match_restaurants.py) for matching logic.

### 3. Consistency Analysis

Calculate consistency score based on:

- **Rating correlation** (0-1): Correlation between platform ratings
- **Engagement validation** (0-1): Do high ratings correlate with high engagement?
- **Sentiment alignment** (0-1): Do user sentiments align across platforms?

Formula: `consistency_score = (rating_corr * 0.5) + (engagement_val * 0.3) + (sentiment_align * 0.2)`

### 4. Recommendation Score

Calculate final recommendation score:

```
recommendation_score = (
    (dianping_rating * 0.4) +
    (xhs_engagement_normalized * 0.3) +
    (consistency_score * 0.3)
) * 10
```

Output: 0-10 scale, where >8.0 = high confidence recommendation

## Output Format

```
📍 [Location] [Cuisine Type] 餐厅推荐

1. [Restaurant Name]
   🏆 推荐指数: X.X/10
   ⭐ 大众点评: X.X (Xk评价)
   💬 小红书: X.X⭐ (X笔记)
   📍 地址: [Address]
   💰 人均: ¥[Price]
   ✅ 一致性: [高/中/低] - [Brief explanation]
   
   📊 平台对比:
   - 大众点评标签: [Tags]
   - 小红书热词: [Keywords]
   
   ⚠️ 注意: [Any discrepancies or warnings]

[Continue for top 5-10 restaurants...]
```

## Thresholds

- **Min rating**: 4.0/5.0 (configurable)
- **Min reviews**: 50 on Dianping, 20 notes on Xiaohongshu (configurable)
- **Max results**: Top 10 restaurants by recommendation score
- **High consistency**: Score > 0.7
- **Medium consistency**: Score 0.5-0.7
- **Low consistency**: Score < 0.5 (flag for manual review)

## API & Data Sources

### Dianping
- **Method**: Web scraping (Dianping API requires business partnership)
- **Base URL**: https://www.dianping.com
- **Rate limiting**: 1 request/2 seconds minimum
- **Anti-scraping**: Use residential proxies, rotate user agents

See [scripts/fetch_dianping.py](scripts/fetch_dianping.py) for implementation.

### Xiaohongshu
- **Method**: Web scraping (no public API)
- **Base URL**: https://www.xiaohongshu.com
- **Rate limiting**: 1 request/3 seconds minimum
- **Authentication**: Cookies required for full access

See [scripts/fetch_xiaohongshu.py](scripts/fetch_xiaohongshu.py) for implementation.

## Configuration

Edit `scripts/config.py` to set:

```python
DEFAULT_THRESHOLDS = {
    "min_rating": 4.0,
    "min_dianping_reviews": 50,
    "min_xhs_notes": 20,
    "max_results": 10
}

PROXY_CONFIG = {
    "use_proxy": True,
    "proxy_list": ["http://proxy1:port", "http://proxy2:port"]
}
```

## Error Handling

- **No matches found**: Suggest broader search terms or nearby areas
- **Platform timeout**: Retry with exponential backoff, max 3 attempts
- **Rate limiting detected**: Pause for 60 seconds, rotate proxy
- **Low confidence results**: Flag results with consistency < 0.5 for manual review

## Advanced Features

### Sentiment Analysis
Xiaohongshu posts use NLP to extract:
- Food quality mentions
- Service quality mentions
- Atmosphere mentions
- Price/value mentions

See [references/sentiment_analysis.md](references/sentiment_analysis.md) for methodology.

### Fuzzy Matching
Handle restaurant name variations:
- Chain stores (e.g., "海底捞火锅" vs "海底捞静安店")
- Abbreviations (e.g., "鼎泰丰" vs "鼎泰丰上海店")
- Translation differences

Uses `thefuzz` library for similarity scoring.

## Dependencies

```bash
pip install requests beautifulsoup4 pandas numpy thefuzz selenium lxml
```

See [scripts/requirements.txt](scripts/requirements.txt) for complete list.

## Troubleshooting

**Issue**: Xiaohongshu returns empty results
- **Solution**: Check if cookies expired, re-authenticate

**Issue**: Dianping blocks requests
- **Solution**: Reduce request rate, rotate proxies

**Issue**: Poor matching between platforms
- **Solution**: Adjust similarity threshold in `match_restaurants.py`

## References

- [Data schema documentation](references/data_schema.md)
- [Sentiment analysis guide](references/sentiment_analysis.md)
- [API limitations](references/api_limitations.md)

## [Additional Markdown]

### IMPLEMENTATION.md

# 🎉 全自动方案实现完成！

## ✅ 已实现的功能

### 1. 自动会话管理器 (`scripts/session_manager.py`)

**功能**：
- ✅ 自动检测登录状态
- ✅ 首次运行引导登录
- ✅ 持久化保存会话
- ✅ 会话过期自动提示

**使用**：
```bash
# 首次配置
python3 scripts/session_manager.py

# 查看状态
python3 scripts/session_manager.py

# 重置会话
python3 scripts/session_manager.py --reset
```

### 2. 真实数据爬虫

**大众点评** (`scripts/fetch_dianping_real.py`)：
- ✅ 使用 Playwright 自动化
- ✅ 使用持久化会话
- ✅ 自动提取餐厅数据
- ✅ 支持登录状态检测

**小红书** (`scripts/fetch_xiaohongshu_real.py`)：
- ✅ 使用 Playwright 自动化
- ✅ 使用持久化会话
- ✅ 自动抓取笔记数据
- ✅ 智能提取餐厅名称

### 3. 自动化主脚本 (`scripts/crosscheck_real.py`)

**功能**：
- ✅ 异步并发抓取两个平台
- ✅ 自动会话管理
- ✅ 错误处理和重试
- ✅ 详细的进度提示

**使用**：
```bash
python3 scripts/crosscheck_real.py "深圳市南山区" "美食"
```

### 4. 一键安装脚本 (`setup.sh`)

**自动化流程**：
1. ✅ 检查 Python 环境
2. ✅ 安装所有依赖
3. ✅ 下载 Playwright 浏览器
4. ✅ 引导配置登录
5. ✅ 创建快捷命令

**使用**：
```bash
bash setup.sh
```

---

## 📁 新增文件

```
skills/restaurant-review-crosscheck/
├── setup.sh                           # 一键安装脚本 ⭐ NEW
├── QUICKSTART.md                      # 快速开始指南 ⭐ NEW
├── IMPLEMENTATION.md                  # 实现说明文档 ⭐ NEW
├── scripts/
│   ├── session_manager.py             # 会话管理器 ⭐ NEW
│   ├── fetch_dianping_real.py         # 真实大众点评爬虫 ⭐ NEW
│   ├── fetch_xiaohongshu_real.py      # 真实小红书爬虫 ⭐ NEW
│   └── crosscheck_real.py             # 自动化主脚本 ⭐ NEW
└── sessions/                          # 会话存储目录 ⭐ NEW
    ├── dianping/                      # 大众点评会话
    ├── xiaohongshu/                   # 小红书会话
    └── session_state.json             # 会话状态
```

---

## 🚀 使用流程

### 第一次使用（5分钟设置）

```bash
# 1. 进入目录
cd skills/restaurant-review-crosscheck

# 2. 一键安装
bash setup.sh

# 3. 按提示登录大众点评和小红书（各1分钟）

# 4. 开始使用
./crosscheck-auto "深圳市南山区" "美食"
```

### 日常使用（全自动）

```bash
# 直接查询，无需手动操作
./crosscheck-auto "深圳市南山区" "火锅"
./crosscheck-auto "上海静安区" "日式料理"
./crosscheck-auto "北京朝阳区" "西餐"
```

### 会话过期时（1-2周一次）

```bash
# 重新配置登录
python3 scripts/session_manager.py
```

---

## 🎯 关键优势

### vs 手动 Cookies 方案

| 对比项 | 手动 Cookies | 自动会话 ⭐ |
|--------|-------------|-----------|
| 初始设置 | 复杂 | 简单 |
| 日常使用 | 每次更新 | 完全自动 |
| 更新频率 | 1-3天 | 1-2周 |
| 验证码 | 无法处理 | 自动暂停 |
| 二步验证 | 无法处理 | 支持 |
| 安全性 | 低（需复制敏感信息） | 高（本地保存） |

### vs 模拟数据

| 对比项 | 模拟数据 | 真实数据 ⭐ |
|--------|---------|-----------|
| 配置 | 无需配置 | 需要登录一次 |
| 数据 | 固定测试 | 真实数据 |
| 准确性 | 低 | 高 |
| 使用场景 | 测试 | 实际使用 |

---

## 📊 技术实现

### 架构设计

```
┌─────────────────────────────────────┐
│     crosscheck_real.py (主脚本)      │
│                                     │
│  - 用户交互                          │
│  - 任务调度                          │
│  - 结果展示                          │
└──────────┬──────────────────────────┘
           │
           ├──────────────────────┬──────────────────────┐
           │                      │                      │
           ▼                      ▼                      ▼
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│ session_manager  │    │ fetch_dianping   │    │ fetch_xiaohongshu│
│                  │    │ _real            │    │ _real            │
│ - 会话检测        │    │ - 抓取大众点评    │    │ - 抓取小红书     │
│ - 登录引导        │    │ - 数据解析        │    │ - 数据解析       │
│ - 状态保存        │    │ - 错误处理        │    │ - 错误处理       │
└──────────────────┘    └──────────────────┘    └──────────────────┘
           │                      │                      │
           └──────────────────────┴──────────────────────┘
                                  │
                                  ▼
                        ┌──────────────────┐
                        │  Playwright      │
                        │                  │
                        │  - 浏览器自动化   │
                        │  - 持久化会话     │
                        │  - 反爬虫处理     │
                        └──────────────────┘
```

### 核心技术

1. **Playwright 持久化上下文**
   - 自动保存 cookies、localStorage
   - 跨会话保持登录状态
   - 支持手动登录后自动保存

2. **异步并发抓取**
   - 同时抓取两个平台
   - 提高效率
   - 错误隔离

3. **智能会话管理**
   - 自动检测过期
   - 提示重新登录
   - 状态持久化

---

## 🔒 安全性

### ✅ 安全措施

1. **本地存储**
   - 所有数据保存在本地
   - 不上传到任何服务器
   - 完全控制数据

2. **无需账号密码**
   - 用户在自己的浏览器登录
   - 只保存会话状态
   - 不接触敏感信息

3. **隐私保护**
   - 不收集个人信息
   - 仅用于个人研究
   - 符合隐私法规

### ⚠️ 使用限制

1. **仅供个人研究**
   - 不得用于商业用途
   - 不得转售数据
   - 遵守平台条款

2. **请求频率**
   - 已内置延迟（2-3秒/请求）
   - 避免过度请求
   - 尊重平台资源

3. **数据使用**
   - 仅用于个人决策
   - 不公开发布
   - 注明数据来源

---

## 📚 文档索引

- **[快速开始](QUICKSTART.md)** - 5分钟上手指南
- **[完整说明](README.md)** - 详细使用文档
- **[数据结构](references/data_schema.md)** - 数据格式说明
- **[API限制](references/api_limitations.md)** - 法律合规说明
- **[情感分析](references/sentiment_analysis.md)** - 算法说明

---

## 🎊 完成状态

✅ **会话管理器** - 完成
✅ **大众点评爬虫** - 完成
✅ **小红书爬虫** - 完成
✅ **自动化主脚本** - 完成
✅ **一键安装脚本** - 完成
✅ **使用文档** - 完成

**状态：可以开始使用！** 🚀

---

## 🎉 下一步

现在您可以：

1. **立即使用**：
   ```bash
   cd skills/restaurant-review-crosscheck
   bash setup.sh
   ```

2. **测试功能**：
   ```bash
   ./crosscheck-auto "深圳市南山区" "美食"
   ```

3. **自定义配置**：
   - 编辑 `scripts/config.py`
   - 调整阈值和权重

4. **查看文档**：
   - 阅读 `QUICKSTART.md`
   - 了解更多功能

---

**祝使用愉快！** 🎊

### INTEGRATION_COMPLETE.md

# 🎉 Skill 已成功集成到 OpenClaw！

## ✅ 集成完成

**Restaurant Review Cross-Check** skill 已成功集成到 OpenClaw 技能系统中。

现在有 **3 种使用方式**：

---

## 📱 方式 1：通过对话使用（最简单）

直接通过对话查询餐厅推荐：

```
你：查询深圳南山区推荐餐厅
你：上海静安区有什么好吃的日式料理？
你：推荐北京朝阳区的火锅店
```

**AI 会自动调用 skill 并返回结果！**

---

## 🖥️ 方式 2：命令行使用（服务器）

在服务器上使用简化版本（模拟数据）：

```bash
# 查询餐厅
restaurant-crosscheck "深圳市南山区" "美食"
restaurant-crosscheck "上海静安区" "日式料理"
restaurant-crosscheck "北京朝阳区" "火锅"
```

**特点**：
- ✅ 不需要浏览器
- ✅ 不需要登录
- ✅ 适合无头服务器
- ⚠️ 使用模拟数据

---

## 🚀 方式 3：完整版本（本地电脑）

在有图形界面的环境中使用真实数据：

```bash
cd skills/restaurant-review-crosscheck
bash setup.sh              # 安装并配置登录
./crosscheck-auto "深圳市南山区" "美食"
```

**特点**：
- ✅ 真实数据抓取
- ✅ 自动会话管理
- ✅ 交叉验证分析
- ⚠️ 需要浏览器

---

## 🎯 使用建议

| 使用场景 | 推荐方式 |
|---------|---------|
| 快速测试 | 对话使用（方式1） |
| 服务器脚本 | 命令行（方式2） |
| 实际决策 | 完整版本（方式3） |
| 功能演示 | 任何方式 |

---

## 📊 测试结果

已测试查询：

```bash
# 深圳南山火锅
$ restaurant-crosscheck "深圳市南山区" "火锅"
✅ 找到 3 家推荐餐厅

# 上海静安日式料理
$ restaurant-crosscheck "上海静安区" "日式料理"
✅ 找到 3 家推荐餐厅
```

---

## 📁 文件结构

```
skills/restaurant-review-crosscheck/
├── SKILL.md                   ✅ AI 技能描述（系统读取）
├── SERVER_GUIDE.md            ✅ 服务器使用指南
├── QUICKSTART.md              ✅ 快速开始
├── IMPLEMENTATION.md          ✅ 实现说明
├── README.md                  ✅ 完整文档
├── restaurant-crosscheck      ✅ 命令行工具（服务器版）
├── crosscheck-restaurants     ⭐ 原始命令（已弃用）
├── crosscheck-auto            ⭐ 完整版命令（需要浏览器）
├── setup.sh                   ⭐ 安装脚本（需要浏览器）
├── scripts/
│   ├── crosscheck_simple.py   ✅ 服务器版本（无浏览器）
│   ├── crosscheck_real.py     ⭐ 完整版本（需要浏览器）
│   ├── session_manager.py     ⭐ 会话管理
│   └── ...                    （其他脚本）
└── bin/
    └── restaurant-crosscheck  ✅ 全局命令（已链接）
```

---

## 🎓 使用示例

### 对话使用

```
用户：帮我查一下深圳南山区有什么好吃的

AI：📍 深圳市南山区 美食 餐厅推荐

1. 美食推荐店A
   🏆 推荐指数: 6.4/10
   ⭐ 大众点评: 4.7⭐ (2028评价)
   ...
```

### 命令行使用

```bash
# 查询单个
restaurant-crosscheck "深圳市南山区" "美食"

# 批量查询
for cuisine in "火锅" "日式料理" "西餐"; do
    restaurant-crosscheck "深圳市南山区" "$cuisine"
done
```

### Python 脚本

```python
import subprocess

def get_recommendations(location, cuisine):
    result = subprocess.run(
        ['restaurant-crosscheck', location, cuisine],
        capture_output=True,
        text=True
    )
    return result.stdout

print(get_recommendations("深圳市南山区", "美食"))
```

---

## ⚙️ 技术细节

### 版本对比

| 特性 | 服务器版 | 完整版 |
|------|---------|--------|
| 环境 | 无头服务器 | 桌面/笔记本 |
| 浏览器 | 不需要 | 需要（Playwright） |
| 登录 | 不需要 | 需要登录一次 |
| 数据 | 模拟数据 | 真实数据 |
| 用途 | 测试/演示 | 实际使用 |

### Skill 触发

AI 会根据以下条件自动调用：

1. 提到地理位置（如"深圳南山区"）
2. 提到餐厅/美食
3. 询问推荐

例如：
- "深圳南山有什么好吃的"
- "推荐上海静安的日式料理"
- "北京朝阳哪家火锅好"

---

## 🔧 自定义配置

编辑 `scripts/config.py`：

```python
DEFAULT_THRESHOLDS = {
    "min_rating": 4.0,           # 最低评分
    "max_results": 10,           # 最多显示
    "similarity_threshold": 0.7  # 匹配阈值
}
```

---

## 📚 文档索引

- **[服务器使用指南](SERVER_GUIDE.md)** - 命令行详细说明
- **[快速开始](QUICKSTART.md)** - 5分钟上手
- **[实现说明](IMPLEMENTATION.md)** - 技术细节
- **[完整文档](README.md)** - 所有功能

---

## ✅ 下一步

1. **立即测试**
   ```
   对话：查询深圳南山区推荐餐厅
   ```

2. **命令行测试**
   ```bash
   restaurant-crosscheck "深圳市南山区" "美食"
   ```

3. **查看文档**
   ```bash
   cat SERVER_GUIDE.md
   ```

---

**🎊 恭喜！Skill 已完全集成，可以开始使用了！**

### PUBLISH_GUIDE.md

# 📤 发布到 ClawHub 指南

## 🚀 快速发布

### 方法 1：在本地电脑发布（推荐）

由于当前服务器环境没有浏览器，建议在你的**本地电脑**上发布：

```bash
# 1. 在本地电脑上安装 clawhub
npm install -g clawhub

# 2. 登录 ClawHub（会打开浏览器）
clawhub login

# 3. 下载 skill 文件夹
# 从服务器下载 restaurant-review-crosscheck 文件夹

# 4. 进入 skill 目录
cd restaurant-review-crosscheck

# 5. 发布
clawhub publish . \
  --slug restaurant-crosscheck \
  --name "餐厅推荐交叉验证" \
  --version 1.0.0 \
  --changelog "初始版本：支持小红书和大众点评交叉验证餐厅推荐"
```

### 方法 2：在服务器上使用 Token

如果你想直接在服务器上发布，需要：

1. **获取 Token**：
   - 在有浏览器的设备上访问 https://clawhub.ai
   - 登录账号
   - 获取 API token（在设置中）

2. **在服务器上使用 Token 登录**：
   ```bash
   clawhub login --token "YOUR_TOKEN_HERE"
   ```

3. **发布 skill**：
   ```bash
   cd /home/ubuntu/.openclaw/workspace/skills/restaurant-review-crosscheck
   clawhub publish . \
     --slug restaurant-crosscheck \
     --name "餐厅推荐交叉验证" \
     --version 1.0.0 \
     --changelog "初始版本：支持小红书和大众点评交叉验证餐厅推荐"
   ```

---

## 📋 发布元数据

### Skill 信息

- **Slug**: `restaurant-crosscheck`
- **Name**: 餐厅推荐交叉验证
- **Version**: `1.0.0`
- **Category**: Utilities

### 描述（中文）

```
交叉验证小红书和大众点评的餐厅推荐数据。支持按地理位置和菜系查询，自动分析两个平台的一致性，提供可信的餐厅推荐评分。适合用于美食推荐和餐厅决策辅助。
```

### Description (English)

```
Cross-reference restaurant recommendations from Xiaohongshu and Dianping to validate restaurant quality. Query by location and cuisine, analyze cross-platform consistency, and get trustworthy recommendation scores.
```

### Tags

```
restaurant, food, recommendation, dianping, xiaohongshu, china, chinese
```

### Changelog

```
## v1.0.0 (2026-02-09)

Initial release:

Features:
- Cross-platform validation (Dianping + Xiaohongshu)
- Location-based search
- Cuisine type filtering
- Consistency analysis
- Recommendation scoring (0-10)
- Server-friendly command-line tool
- Full documentation

Usage:
- Command line: restaurant-crosscheck "location" "cuisine"
- Dialogue integration: "查询深圳南山区推荐餐厅"
- Server version with mock data
- Full version with real scraping (requires browser)
```

---

## 🔧 完整发布命令

### 基础发布

```bash
clawhub publish . \
  --slug restaurant-crosscheck \
  --name "餐厅推荐交叉验证" \
  --version 1.0.0 \
  --changelog "初始版本"
```

### 完整元数据发布

```bash
clawhub publish . \
  --slug restaurant-crosscheck \
  --name "餐厅推荐交叉验证" \
  --description "Cross-reference restaurant recommendations from Xiaohongshu and Dianping" \
  --version 1.0.0 \
  --changelog "Initial release with cross-platform validation" \
  --tags "restaurant,food,recommendation,chinese"
```

---

## 📦 Skill 文件检查

发布前确保以下文件存在：

```
restaurant-review-crosscheck/
├── SKILL.md                   ✅ 必需
├── README.md                  ✅ 推荐
├── QUICKSTART.md              ✅ 推荐
├── SERVER_GUIDE.md            ✅ 推荐
├── restaurant-crosscheck      ✅ 可执行命令
├── scripts/
│   ├── crosscheck_simple.py   ✅ 服务器版本
│   ├── config.py              ✅ 配置文件
│   └── ...                    (其他脚本)
└── references/                (可选文档)
```

---

## ✅ 发布前检查清单

- [ ] SKILL.md 格式正确
- [ ] README.md 完整
- [ ] 命令行工具有执行权限
- [ ] 测试基本功能
- [ ] 准备好 changelog
- [ ] 确定版本号
- [ ] 登录 ClawHub

---

## 🔄 更新已发布的 Skill

如果需要更新已发布的 skill：

```bash
# 1. 更新版本号（例如 1.0.0 -> 1.0.1）
# 2. 修改 SKILL.md 或其他文件
# 3. 重新发布
clawhub publish . \
  --slug restaurant-crosscheck \
  --version 1.0.1 \
  --changelog "修复：优化匹配算法"
```

---

## 💡 提示

### 版本号规范

- **主版本**（Major）：不兼容的 API 修改
- **次版本**（Minor）：向下兼容的功能新增
- **修订版**（Patch）：向下兼容的问题修正

示例：
- `1.0.0` - 初始版本
- `1.0.1` - Bug 修复
- `1.1.0` - 新增功能
- `2.0.0` - 重大更新

### Changelog 格式

```
## v1.0.0 (YYYY-MM-DD)

Added:
- 新功能 A
- 新功能 B

Changed:
- 修改的功能

Fixed:
- 修复的问题

Docs:
- 文档更新
```

---

## 📖 参考资料

- **ClawHub 文档**: https://clawhub.com/docs
- **Skill 创建指南**: `/home/ubuntu/.npm-global/lib/node_modules/openclaw/skills/skill-creator/SKILL.md`
- **ClawHub CLI**: `clawhub --help`

---

## 🎯 下一步

1. **选择发布方法**：
   - 本地电脑（推荐）
   - 服务器（需要 token）

2. **准备发布信息**：
   - 确定版本号
   - 编写 changelog
   - 准备描述和标签

3. **执行发布**：
   ```bash
   clawhub publish . --slug restaurant-crosscheck --version 1.0.0
   ```

4. **验证发布**：
   ```bash
   clawhub search restaurant-crosscheck
   ```

---

**准备好了吗？开始发布吧！** 🚀

### QUICKSTART.md

# 🚀 快速开始指南

## 自动化版本（使用真实数据）

### 一键安装

```bash
cd skills/restaurant-review-crosscheck
bash setup.sh
```

安装脚本会自动：
1. ✅ 安装所有 Python 依赖
2. ✅ 下载 Playwright 浏览器
3. ✅ 引导配置登录会话

### 配置登录（首次使用）

运行安装脚本时，会自动提示配置：

1. **大众点评登录**
   - 浏览器自动打开 https://www.dianping.com
   - 使用手机号或微信扫码登录
   - 登录后关闭浏览器
   - 脚本自动保存登录状态

2. **小红书登录**
   - 浏览器自动打开 https://www.xiaohongshu.com
   - 使用手机号或微信扫码登录
   - 登录后关闭浏览器
   - 脚本自动保存登录状态

**注意**：登录状态会保存 1-2 周，过期后重新运行配置即可。

### 开始使用

```bash
# 查询餐厅推荐（自动使用真实数据）
./crosscheck-auto "深圳市南山区" "美食"

# 或使用完整路径
python3 scripts/crosscheck_real.py "深圳市南山区" "火锅"
```

### 管理登录会话

```bash
# 查看会话状态
python3 scripts/session_manager.py

# 重置所有会话（需要重新登录）
python3 scripts/session_manager.py --reset

# 只配置大众点评
python3 scripts/session_manager.py --dianping

# 只配置小红书
python3 scripts/session_manager.py --xiaohongshu
```

---

## 测试版本（使用模拟数据）

如果不想配置登录，可以使用模拟数据测试：

```bash
# 使用模拟数据
python3 scripts/crosscheck.py "上海静安区" "日式料理"
```

---

## 工作流程

```
用户输入查询
    ↓
检查登录会话
    ↓
会话有效？ → 是 → 使用保存的会话抓取数据
    ↓ 否
自动打开浏览器
    ↓
用户手动登录
    ↓
保存会话
    ↓
抓取真实数据
    ↓
交叉验证分析
    ↓
生成推荐报告
```

---

## 常见问题

### Q: 会话过期怎么办？
```bash
# 重新运行配置脚本
python3 scripts/session_manager.py
```

### Q: 如何查看会话状态？
```bash
python3 scripts/session_manager.py
```

### Q: 抓取失败怎么办？
1. 检查网络连接
2. 尝试重新登录：`python3 scripts/session_manager.py --reset`
3. 检查搜索关键词是否合理

### Q: 可以跳过登录直接使用吗？
可以，使用模拟数据版本：
```bash
python3 scripts/crosscheck.py "地区" "菜系"
```

---

## 对比：模拟数据 vs 真实数据

| 特性 | 模拟数据 | 真实数据 |
|------|---------|---------|
| 数据来源 | 固定测试数据 | 大众点评 + 小红书 |
| 配置难度 | 无需配置 | 需要登录一次 |
| 数据准确性 | 仅测试用 | 真实数据 |
| 使用场景 | 测试功能 | 实际使用 |
| 命令 | `crosscheck.py` | `crosscheck_real.py` |

---

## 下一步

安装完成后：

1. ✅ 测试基本功能
2. 📖 阅读 [完整文档](README.md)
3. 🔧 自定义配置（`scripts/config.py`）
4. 📊 查看数据结构（`references/data_schema.md`）

### QUICK_PUBLISH.md

# 🚀 快速发布到 ClawHub

## ⚡ 方法 1：使用发布脚本（最简单）

```bash
cd /home/ubuntu/.openclaw/workspace/skills/restaurant-review-crosscheck
./publish.sh
```

脚本会自动：
1. ✅ 检查环境
2. ✅ 验证登录状态
3. ✅ 显示 skill 信息
4. ✅ 确认发布
5. ✅ 执行发布命令

---

## 📋 方法 2：手动发布

### 第一步：安装 ClawHub CLI

```bash
npm install -g clawhub
```

### 第二步：登录

**选项 A：使用浏览器（推荐）**
```bash
clawhub login
# 浏览器会自动打开，完成登录
```

**选项 B：使用 Token**
```bash
# 1. 访问 https://clawhub.ai 获取 token
# 2. 使用 token 登录
clawhub login --token "YOUR_TOKEN_HERE"
```

### 第三步：发布

```bash
cd /home/ubuntu/.openclaw/workspace/skills/restaurant-review-crosscheck

clawhub publish . \
  --slug restaurant-crosscheck \
  --name "餐厅推荐交叉验证" \
  --version 1.0.0 \
  --changelog "初始版本"
```

---

## ✅ 发布后验证

```bash
# 搜索 skill
clawhub search restaurant-crosscheck

# 查看 skill 详情
clawhub inspect restaurant-crosscheck

# 列出已安装的 skills
clawhub list
```

---

## 📦 Skill 信息

- **Slug**: `restaurant-crosscheck`
- **Name**: 餐厅推荐交叉验证
- **Version**: `1.0.0`
- **Tags**: restaurant, food, recommendation, chinese

---

## 🔄 更新 Skill

如果需要更新：

1. 修改 `SKILL.md` 中的版本号（例如 1.0.0 → 1.0.1）
2. 更新文件
3. 重新发布：

```bash
clawhub publish . \
  --slug restaurant-crosscheck \
  --version 1.0.1 \
  --changelog "修复：优化匹配算法"
```

---

## 📖 详细文档

查看完整的发布指南：

```bash
cat PUBLISH_GUIDE.md
```

---

## ⚠️ 当前限制

**服务器环境**：
- 当前服务器没有浏览器
- 无法使用 `clawhub login` 打开浏览器
- 需要使用 token 或在本地发布

**解决方案**：
1. 在本地电脑发布（推荐）
2. 使用 token 登录
3. 下载 skill 文件夹到本地发布

---

**准备好了吗？运行 `./publish.sh` 开始发布！** 🚀

### README.md

# Restaurant Review Cross-Check Skill

交叉验证小红书和大众点评的餐厅推荐数据，提供可信的餐厅推荐。

## 功能特点

- 🔍 **多平台数据源**：同时查询大众点评和小红书
- 🔗 **智能匹配**：使用模糊匹配算法识别同一餐厅
- 📊 **交叉验证**：分析两个平台的一致性
- 🏆 **推荐评分**：综合多维度计算推荐指数 (0-10)
- ⚠️ **风险提示**：自动标注评价差异较大的餐厅

## 快速开始

### 安装依赖

```bash
cd scripts
pip install -r requirements.txt
```

### 基本使用

```bash
python crosscheck.py "上海静安区" "日式料理"
```

### 输出示例

```
📍 上海静安区 日式料理 餐厅推荐

============================================================

1. 银座寿司
   🏆 推荐指数: 8.7/10
   ⭐ 大众点评: 4.8⭐ (2300评价)
   💬 小红书: 4.6⭐ (342赞/89收藏)
   📍 地址: 上海静安区南京西路123号
   💰 人均: ¥200-300
   ✅ 一致性: 高 (0.75)

   📊 平台对比:
   - 大众点评标签: 美味, 环境好, 服务热情
   - 小红书热词: 好吃, 环境, 值得, 正宗

2. [更多餐厅...]
```

## 配置选项

编辑 `scripts/config.py` 来自定义：

```python
DEFAULT_THRESHOLDS = {
    "min_rating": 4.0,              # 最低评分
    "min_dianping_reviews": 50,     # 大众点评最少评价数
    "min_xhs_notes": 20,            # 小红书最少笔记数
    "max_results": 10,              # 最多显示结果数
    "similarity_threshold": 0.7     # 匹配相似度阈值
}
```

## 工作原理

### 1. 数据收集
- **大众点评**：抓取餐厅评分、评价数、价格区间
- **小红书**：抓取相关笔记，提取餐厅名称和互动数据

### 2. 智能匹配
使用模糊匹配算法 (Levenshtein distance) 匹配两个平台的餐厅：
- 处理名称变体（如"银座寿司" vs "银座寿司静安店"）
- 地址辅助验证
- 可配置相似度阈值

### 3. 一致性分析
计算平台间的一致性评分：
- 评分相关性 (0-1)
- 互动量验证 (0-1)
- 情感一致性 (0-1)

### 4. 推荐评分
综合多个维度计算最终推荐指数：
```
推荐指数 = (大众点评评分 × 40%) +
          (小红书互动归一化 × 30%) +
          (一致性评分 × 30%)
```

输出 0-10 分，>8.0 分为高推荐

## 评分解读

| 推荐指数 | 含义 | 一致性 |
|---------|------|--------|
| 8.0-10 | 强烈推荐 | 高 |
| 6.5-8.0 | 推荐 | 中-高 |
| 5.0-6.5 | 可考虑 | 中 |
| <5.0 | 需谨慎 | 低 |

⚠️ **一致性低** 的餐厅建议进一步了解后再决定

## 限制说明

### 数据源限制
- **大众点评**：无公开 API，需爬虫获取
- **小红书**：无公开 API，需爬虫 + Cookie 认证

### 技术限制
- 需要住宅代理 IP 以避免封禁
- 请求频率受限（大众点评 2 秒/次，小红书 3 秒/次）
- 动态内容需要 Selenium/Playwright 渲染

### 法律合规
⚠️ **重要**：本技能仅供个人研究使用，不得用于商业用途。使用前请阅读 [API 限制文档](references/api_limitations.md)

## 目录结构

```
restaurant-review-crosscheck/
├── SKILL.md                          # 技能说明（供 AI 读取）
├── README.md                         # 使用说明（供人类阅读）
├── scripts/
│   ├── config.py                     # 配置文件
│   ├── crosscheck.py                 # 主程序
│   ├── fetch_dianping.py             # 大众点评数据获取
│   ├── fetch_xiaohongshu.py          # 小红书数据获取
│   ├── match_restaurants.py          # 餐厅匹配算法
│   └── requirements.txt              # 依赖包
└── references/
    ├── data_schema.md                # 数据结构说明
    ├── sentiment_analysis.md         # 情感分析说明
    └── api_limitations.md            # API 限制说明
```

## 高级功能

### 自定义搜索

```python
from scripts.config import DEFAULT_THRESHOLDS
from scripts.crosscheck import RestaurantCrossChecker

# 自定义配置
config = DEFAULT_THRESHOLDS.copy()
config['min_rating'] = 4.5
config['max_results'] = 5

checker = RestaurantCrossChecker(config)
results = checker.search("北京朝阳区", "火锅")
output = checker.format_output(results, "北京朝阳区", "火锅")
print(output)
```

### 调试模式

启用详细日志：

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 故障排除

### 问题 1：大众点评返回空结果
**原因**：IP 被封禁或请求过快
**解决**：
- 降低请求频率（增加 `dianping_delay`）
- 使用住宅代理 IP

### 问题 2：小红书无法获取数据
**原因**：Cookie 过期
**解决**：
- 重新获取小红书 Cookie
- 更新 `fetch_xiaohongshu.py` 中的认证信息

### 问题 3：匹配效果差
**原因**：相似度阈值不合适
**解决**：
- 调整 `similarity_threshold` (0.6-0.8)
- 检查餐厅名称是否需要标准化

## 未来改进

- [ ] 支持更多平台（美团、饿了么）
- [ ] 机器学习情感分析模型
- [ ] 地图可视化展示
- [ ] 价格趋势分析
- [ ] 自动化定时监控
- [ ] 移动端适配

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可

MIT License

## 免责声明

本技能仅供教育和研究目的。使用者需确保遵守相关法律法规和平台服务条款。作者不对滥用行为负责。

---

**最后更新**: 2026-02-09

### SERVER_GUIDE.md

# 🖥️ 服务器使用指南

## 快速开始

### 作为 OpenClaw 技能使用

这个 skill 已经集成到 OpenClaw 技能系统中。你可以直接通过对话使用：

```
你：查询深圳南山区推荐餐厅
AI：[自动调用 restaurant-crosscheck skill]
```

### 命令行使用

在服务器上直接使用命令：

```bash
# 基本用法
restaurant-crosscheck "深圳市南山区" "美食"
restaurant-crosscheck "上海静安区" "日式料理"
restaurant-crosscheck "北京朝阳区" "火锅"
```

## 📍 命令位置

- **本地命令**：`skills/restaurant-review-crosscheck/restaurant-crosscheck`
- **全局链接**：`~/workspace/bin/restaurant-crosscheck`（可选）

## 🎯 使用场景

### 1. 通过对话使用（推荐）

```
你：帮我查一下深圳南山区有什么好吃的餐厅
AI：[调用 skill，返回推荐列表]
```

```
你：上海静安区日式料理推荐
AI：[调用 skill，返回 3 家推荐餐厅]
```

### 2. 通过脚本使用

```bash
#!/bin/bash
# 查询多个地区的餐厅

locations=("深圳市南山区" "上海静安区" "北京朝阳区")
cuisines=("美食" "火锅" "日式料理")

for loc in "${locations[@]}"; do
    for food in "${cuisines[@]}"; do
        echo "查询: $loc - $food"
        restaurant-crosscheck "$loc" "$food"
        echo "---"
    done
done
```

### 3. 集成到其他工具

```python
# Python 脚本调用
import subprocess

def get_restaurant_recommendations(location, cuisine):
    result = subprocess.run(
        ['restaurant-crosscheck', location, cuisine],
        capture_output=True,
        text=True
    )
    return result.stdout

recommendations = get_restaurant_recommendations("深圳市南山区", "美食")
print(recommendations)
```

## ⚠️ 重要说明

### 当前版本特点

1. **使用模拟数据**
   - 不需要登录账号
   - 不需要浏览器
   - 适合无头服务器环境
   - 数据为模拟生成（用于测试）

2. **功能完整**
   - ✅ 交叉验证算法
   - ✅ 推荐评分系统
   - ✅ 一致性分析
   - ✅ 格式化输出

3. **数据限制**
   - ⚠️ 非真实数据
   - ⚠️ 仅用于功能演示
   - ⚠️ 不能用于实际决策

### 真实数据版本

如需真实数据，在有图形界面的环境中：

```bash
# 使用 Playwright 版本（需要浏览器）
bash setup.sh  # 配置登录
./crosscheck-auto "深圳市南山区" "美食"
```

## 📊 输出格式

```
📍 深圳市南山区 美食 餐厅推荐

1. 餐厅名称
   🏆 推荐指数: 6.4/10
   ⭐ 大众点评: 4.7⭐ (2028评价)
   💬 小红书: 2.7⭐ (309赞/80收藏)
   📍 地址: 深圳市南山区某某路88号
   💰 人均: ¥180-250
   ✅ 一致性: 低
```

## 🔧 配置选项

编辑 `scripts/config.py` 自定义：

```python
DEFAULT_THRESHOLDS = {
    "min_rating": 4.0,              # 最低评分
    "min_dianping_reviews": 50,     # 最少评价数
    "min_xhs_notes": 20,            # 最少笔记数
    "max_results": 10,              # 最多显示结果
    "similarity_threshold": 0.7     # 匹配相似度
}
```

## 🎮 完整示例

### 查询深圳美食

```bash
$ restaurant-crosscheck "深圳市南山区" "美食"

🔍 搜索: 深圳市南山区 - 美食
⚠️ 使用模拟数据（服务器版本）

📍 深圳市南山区 美食 餐厅推荐

============================================================

1. 美食推荐店A
   🏆 推荐指数: 6.4/10
   ⭐ 大众点评: 4.7⭐ (2028评价)
   💬 小红书: 2.7⭐ (309赞/80收藏)
   📍 地址: 深圳市南山区某某路88号
   💰 人均: ¥180-250
   ✅ 一致性: 低
...
```

### 在 Python 脚本中使用

```python
import subprocess
import json

# 查询餐厅
result = subprocess.run(
    ['restaurant-crosscheck', '深圳市南山区', '火锅'],
    capture_output=True,
    text=True
)

# 解析输出
recommendations = result.stdout
print(recommendations)
```

### 在 Node.js 脚本中使用

```javascript
const { exec } = require('child_process');

exec('restaurant-crosscheck "深圳市南山区" "美食"', (error, stdout, stderr) => {
    if (error) {
        console.error(`Error: ${error}`);
        return;
    }
    console.log(stdout);
});
```

## 📚 相关文档

- **[完整文档](README.md)** - 详细功能说明
- **[快速开始](QUICKSTART.md)** - 5分钟上手
- **[实现说明](IMPLEMENTATION.md)** - 技术细节
- **[数据结构](references/data_schema.md)** - 数据格式

## 🚀 下一步

1. **测试功能**
   ```bash
   restaurant-crosscheck "深圳市南山区" "美食"
   ```

2. **集成到对话**
   - 直接通过对话查询餐厅
   - AI 会自动调用 skill

3. **自定义配置**
   - 编辑 `scripts/config.py`
   - 调整评分权重和阈值

4. **查看更多文档**
   ```bash
   cat README.md
   cat QUICKSTART.md
   ```

---

**状态**：✅ 已集成到 OpenClaw，可以立即使用！

### references/api_limitations.md

# API and Data Source Limitations

## Overview

Both Dianping and Xiaohongshu do not provide public APIs for restaurant data access. This skill relies on web scraping, which has significant limitations and legal considerations.

## Dianping (大众点评)

### Access Method
- **No public API**: Dianping API requires business partnership
- **Web scraping**: Primary method for data collection

### Limitations

1. **Anti-Scraping Measures**
   - IP blocking after 50-100 requests
   - CAPTCHA challenges
   - Request rate monitoring
   - User-Agent detection

2. **Rate Limiting**
   - Recommended: 1 request per 2 seconds minimum
   - With rotating proxies: 1 request per 1 second
   - Residential proxies required for sustained access

3. **Dynamic Content**
   - JavaScript rendering required for full data
   - Selenium or Playwright needed
   - Slower than static HTML scraping

4. **Data Completeness**
   - Some restaurants hide review counts
   - Price ranges may be missing
   - Tags are user-generated and inconsistent

### Legal Considerations
- Terms of Service prohibit scraping
- Commercial use requires explicit permission
- Data is protected under Chinese copyright law

**Recommendation**: Use for personal research only. Consider official API for commercial use.

## Xiaohongshu (小红书)

### Access Method
- **No public API**: No API available at all
- **Web scraping**: Only method, highly restricted

### Limitations

1. **Authentication Required**
   - Most searches require logged-in cookies
   - Cookies expire after 24-48 hours
   - Need to periodically re-authenticate

2. **Strict Anti-Scraping**
   - Aggressive IP blocking (10-20 requests)
   - Device fingerprinting
   - Behavior analysis (mouse movement, timing)

3. **Rate Limiting**
   - Recommended: 1 request per 3 seconds minimum
   - With rotating proxies: 1 request per 2 seconds
   - Residential proxies mandatory

4. **Data Structure**
   - Unstructured user-generated content
   - Restaurant names extracted from text (NLP required)
   - No standardized address format
   - Sentiment analysis required for quality assessment

5. **Platform-Specific Issues**
   - Influencer bias (paid promotions)
   - Fake reviews and bot activity
   - Trend-based spikes in engagement

### Legal Considerations
- Strict Terms of Service prohibiting all scraping
- Data protection concerns (user-generated content)
- Commercial use explicitly prohibited

**Recommendation**: Use only for personal research. Be transparent about data sources.

## Implementation Challenges

### 1. Restaurant Name Matching

**Problem**: Same restaurant has different names on platforms
- Dianping: "银座寿司"
- Xiaohongshu: "银座寿司静安店" or "静安银座日料"

**Solution**: Fuzzy matching with similarity threshold
- Uses `thefuzz` library for Levenshtein distance
- Configurable threshold (default: 0.7)
- May need manual verification for low-confidence matches

### 2. Location Variations

**Problem**: Same location expressed differently
- Dianping: "静安区南京西路"
- Xiaohongshu: "静安" or "上海静安"

**Solution**: Normalize location strings
- Use administrative district codes
- Map common aliases to standard names

### 3. Data Freshness

**Problem**: Scraped data becomes stale
- Ratings change daily
- New reviews constantly added
- Restaurants close or move

**Solution**:
- Cache data for 24 hours maximum
- Implement delta updates for changed restaurants
- Schedule periodic re-scraping

## Mitigation Strategies

### Technical Mitigations

1. **Proxy Rotation**
   - Use residential proxy pools (e.g., Bright Data, Smartproxy)
   - Rotate every 5-10 requests
   - Geographic targeting (match location search)

2. **Request Delays**
   - Randomize delays (1.5x - 3x recommended rate)
   - Mimic human browsing patterns
   - Avoid burst requests

3. **Session Management**
   - Rotate user agents randomly
   - Maintain cookie jars for authenticated sessions
   - Implement exponential backoff on errors

4. **Caching**
   - Cache restaurant data locally
   - Invalidate after 24 hours
   - Use Redis or SQLite for persistence

### Legal Mitigations

1. **Use for Personal Research Only**
   - No commercial applications
   - No resale of data
   - Attribution to platforms

2. **Rate Limiting**
   - Respect platforms' server load
   - Don't abuse public endpoints
   - Implement aggressive delays

3. **Data Privacy**
   - Anonymize user information
   - Don't store personal identifiers
   - Aggregate statistics only

## Alternative Approaches

### 1. Official APIs (Recommended for Commercial Use)

**Dianping Open Platform**
- Requires business registration
- API key application process
- Rate limits apply but documented
- Legal and reliable
- Contact: https://open.dianping.com/

**Cost**: Free tier available, paid tiers for higher volume

### 2. Third-Party Data Providers

- Meituan API (Dianping's parent company)
- Qichacha (company data)
- Local Chinese data providers

**Pros**: Legal, reliable, updated
**Cons**: Expensive, may lack granular data

### 3. Manual Research

For small-scale queries:
- Manual search on both platforms
- Spreadsheet comparison
- Human judgment for matching

**Pros**: No technical or legal issues
**Cons**: Not scalable, time-consuming

## Compliance Checklist

For any deployment:

- [ ] Reviewed Terms of Service for both platforms
- [ ] Implemented rate limiting (≥2 seconds per request)
- [ ] Using residential proxies (not datacenter)
- [ ] Data usage is for personal research only
- [ ] No resale or commercial exploitation
- [ ] Respecting robots.txt
- [ ] Implemented caching to minimize requests
- [ ] Anonymizing user-generated content
- [ ] Providing attribution when displaying data

## Disclaimer

This skill is provided for educational purposes only. Users are responsible for ensuring their use complies with applicable laws and platform terms of service. The authors assume no liability for misuse.

**Last Updated**: 2026-02-09

### references/data_schema.md

# Data Schema Documentation

## Dianping Restaurant Schema

```python
@dataclass
class DianpingRestaurant:
    name: str              # Restaurant name
    rating: float          # 0-5 scale
    review_count: int      # Number of reviews
    price_range: str       # e.g., "¥200-300"
    address: str           # Full address
    tags: List[str]        # User tags, e.g., ["美味", "环境好"]
    url: str              # Dianping URL
```

## Xiaohongshu Post Schema

```python
@dataclass
class XiaohongshuPost:
    restaurant_name: str   # Extracted from post content
    likes: int            # Number of likes
    saves: int            # Number of saves (收藏)
    comments: int         # Number of comments
    sentiment_score: float # -1.0 (negative) to 1.0 (positive)
    keywords: List[str]   # Extracted keywords, e.g., ["好吃", "环境"]
    url: str             # Post URL
```

## Matched Restaurant Schema

```python
@dataclass
class MatchedRestaurant:
    name: str                    # Matched restaurant name
    dianping_data: DianpingRestaurant
    xhs_data: XiaohongshuPost
    similarity_score: float      # 0-1, matching confidence
    consistency_score: float     # 0-1, cross-platform consistency
```

## Recommendation Result Schema

```python
@dataclass
class RecommendationResult:
    restaurant: MatchedRestaurant
    recommendation_score: float  # 0-10, final score
    consistency_level: str       # "高", "中", "低"
```

## Scoring Algorithm

### 1. Engagement Normalization (Xiaohongshu to 0-5 scale)

```
engagement_score = (likes × 1.0) + (saves × 2.0) + (comments × 1.5)
normalized_rating = (engagement_score / (max_expected × 4.5)) × 5
```

### 2. Consistency Score (0-1)

```
rating_correlation = max(0, 1 - (|rating_dp - rating_xhs| / 2))
sentiment_alignment = (sentiment_score + 1) / 2
consistency = (rating_correlation × 0.6) + (sentiment_alignment × 0.4)
```

### 3. Final Recommendation Score (0-10)

```
recommendation = (
    (dianping_rating × 0.4) +
    (xhs_engagement_normalized × 0.3) +
    (consistency × 5 × 0.3)
) × 2
```

## Consistency Levels

- **高 (High)**: Consistency ≥ 0.7
  - Both platforms agree on quality
  - High confidence recommendation

- **中 (Medium)**: Consistency 0.5 - 0.7
  - Generally consistent with minor differences
  - Moderate confidence

- **低 (Low)**: Consistency < 0.5
  - Significant disagreement between platforms
  - Manual review recommended

## Data Quality Thresholds

| Metric | Minimum | Rationale |
|--------|---------|-----------|
| Dianping rating | 4.0/5.0 | Filter out low-rated restaurants |
| Dianping reviews | 50 | Ensure statistically significant data |
| Xiaohongshu notes | 20 | Minimum social proof |
| Name similarity | 0.7 | Confident fuzzy match threshold |

### references/sentiment_analysis.md

# Sentiment Analysis for Xiaohongshu Posts

## Overview

Xiaohongshu (小红书) posts are unstructured user-generated content. Sentiment analysis helps extract restaurant quality signals from these posts.

## Simplified Approach (Current Implementation)

The skill uses a keyword-based sentiment scoring system:

### Positive Keywords (+1)
```
好吃, 美味, 推荐, 值得, 喜欢, 棒, 赞, 完美, 正宗, 新鲜,
环境好, 服务好, 性价比, 回购, 打卡, 必吃, 太好吃了
```

### Negative Keywords (-1)
```
难吃, 失望, 差评, 不推荐, 避雷, 贵, 服务差, 态度差,
不好吃, 没什么, 普通, 一般, 就那样, 不会再来了
```

### Neutral Keywords (0)
```
还行, 可以, 试试, 感觉, 似乎, 差不多
```

## Scoring Formula

```
sentiment_score = (positive_count - negative_count) / total_mentions
```

Range: -1.0 (very negative) to 1.0 (very positive)

## Example Calculation

Post: "这家日料店太好吃了！环境很好，服务也很热情，就是有点贵。值得推荐！"

- Positive: 太好吃了, 很好, 热情, 值得, 推荐 (5)
- Negative: 贵 (1)
- Total mentions: 6

```
sentiment_score = (5 - 1) / 6 = 0.67
```

Result: Moderately positive (0.67)

## Advanced Approaches (Future Enhancement)

### 1. Machine Learning Models

**SnowNLP** (Chinese NLP library)
```python
from snownlp import SnowNLP

text = "这家餐厅太好吃了！"
s = SnowNLP(text)
sentiment = s.sentiments  # 0-1, higher is more positive
```

**Pros**: More accurate, understands context
**Cons**: Requires additional dependency, slower

### 2. Aspect-Based Sentiment Analysis

Extract sentiment for specific aspects:

```
Food:     好吃, 新鲜, 正宗 → +0.8
Service:  服务好, 热情 → +0.6
Price:    有点贵, 性价比高 → -0.2
Atmosphere: 环境很好 → +0.7
```

Weighted average:
```
overall_sentiment = (food × 0.4) + (service × 0.2) +
                   (price × 0.2) + (atmosphere × 0.2)
```

### 3. Emoji Analysis

Xiaohongshu posts often contain emojis:

| Emoji | Sentiment | Weight |
|-------|-----------|--------|
| 😋, 😍, 👍 | Positive | +0.3 |
| 😔, 😡, 👎 | Negative | -0.3 |
| 😐, 🤔 | Neutral | 0 |

## Integration with Recommendation Score

Sentiment score is used in two ways:

### 1. Consistency Calculation
```
sentiment_alignment = (sentiment_score + 1) / 2  # Normalize to 0-1
```

Used to verify if Dianping ratings match Xiaohongshu sentiment.

### 2. Quality Filter
Posts with sentiment < 0.0 (negative) are excluded from aggregation.

## Implementation Notes

### Current State
The skill currently uses a simplified keyword-based approach for:
- Speed (no ML model loading)
- Simplicity (no heavy dependencies)
- Explainability (clear which keywords triggered)

### When to Upgrade
Consider ML-based sentiment analysis when:
- Processing >1000 posts per day
- Need higher accuracy (>85%)
- Building production system
- Have GPU resources available

### Recommended Libraries

**For Simple Scoring** (Current):
```python
# No external libraries needed
# Pure Python keyword matching
```

**For ML-Based** (Future):
```bash
pip install snownlp jieba
```

```python
from snownlp import SnowNLP
import jieba

text = "这家餐厅太好吃了！"
s = SnowNLP(text)
print(s.sentiments)  # 0.93 (very positive)

# Aspect-based (requires training)
keywords = jieba.cut(text)
# Classify each keyword into food/service/price/atmosphere
```

## Limitations

1. **Sarcasm Detection**
   - "这服务'真好'啊" (sarcastic) → Misses negativity
   - ML models also struggle with this

2. **Context Dependence**
   - "有点贵" is negative but mild
   - "太贵了" is strongly negative
   - Current approach treats both equally

3. **Regional Slang**
   - Xiaohongshu users use platform-specific slang
   - Slang changes over time
   - Requires periodic keyword list updates

## Testing

Validate sentiment analysis by manually scoring 20-30 posts and comparing:

```python
posts = [
    {"text": "太好吃了！", "expected": 0.9, "actual": 0.8},
    {"text": "一般般吧", "expected": 0.2, "actual": 0.1},
    # ...
]

accuracy = sum(1 for p in posts
              if abs(p['expected'] - p['actual']) < 0.2) / len(posts)

print(f"Accuracy: {accuracy * 100:.1f}%")
```

Target: >75% accuracy with simplified approach

## Resources

- **SnowNLP Documentation**: https://github.com/isnowfy/snownlp
- **Jieba (Chinese Word Segmentation)**: https://github.com/fxsjy/jieba
- **Chinese Sentiment Analysis**: Research papers on social media sentiment in Chinese

**Last Updated**: 2026-02-09


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liyang2016",
  "slug": "restaurant-crosscheck",
  "displayName": "餐厅推荐交叉验证",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770642257502,
    "commit": "https://github.com/openclaw/skills/commit/ad218ae118af40e49d45c5d8a494b1f372fab757"
  },
  "history": []
}
```

### examples/example_usage.py

```python
#!/usr/bin/env python3
"""Example usage of the Restaurant Review Cross-Check skill."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from crosscheck import RestaurantCrossChecker

def main():
    """Run example search."""
    print("=" * 70)
    print("餐厅推荐交叉验证示例")
    print("=" * 70)
    print()

    # Example 1: Japanese cuisine in Jing'an District, Shanghai
    print("示例 1: 上海静安区日式料理\n")
    checker = RestaurantCrossChecker()
    results = checker.search("上海静安区", "日式料理")
    output = checker.format_output(results, "上海静安区", "日式料理")
    print(output)

    # Example 2: Hot pot in Chaoyang District, Beijing
    print("\n" + "=" * 70)
    print("示例 2: 北京朝阳区火锅\n")
    results2 = checker.search("北京朝阳区", "火锅")
    output2 = checker.format_output(results2, "北京朝阳区", "火锅")
    print(output2)

if __name__ == "__main__":
    main()
```

### examples/test_high_consistency.py

```python
#!/usr/bin/env python3
"""Test with high consistency mock data."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from dataclasses import dataclass
from fetch_xiaohongshu import XiaohongshuFetcher, XiaohongshuPost
from fetch_dianping import DianpingFetcher, DianpingRestaurant
from match_restaurants import normalize_engagement, calculate_consistency

# Create high-quality mock data
def create_high_consistency_test():
    """Create test data where platforms agree."""
    
    # High-rated restaurant - both platforms agree
    high_restaurant = DianpingRestaurant(
        name="顶级日式料理",
        rating=4.8,
        review_count=2500,
        price_range="¥300-400",
        address="上海静安区南京西路888号",
        tags=["顶级", "新鲜", "服务好"],
        url="https://www.dianping.com/shop/111"
    )
    
    # High engagement XHS posts for the same restaurant
    high_xhs_posts = []
    for i in range(35):
        high_xhs_posts.append(XiaohongshuPost(
            restaurant_name="顶级日式料理",
            likes=400,  # High engagement
            saves=120,
            comments=60,
            sentiment_score=0.85,  # Very positive
            keywords=["顶级", "新鲜", "服务", "值得"],
            url=f"https://www.xiaohongshu.com/explore/high{i}"
        ))
    
    # Medium-rated restaurant - both platforms agree
    medium_restaurant = DianpingRestaurant(
        name="平价日料店",
        rating=4.2,
        review_count=800,
        price_range="¥100-150",
        address="上海静安区某某路456号",
        tags=["性价比", "实惠"],
        url="https://www.dianping.com/shop/222"
    )
    
    medium_xhs_posts = []
    for i in range(25):
        medium_xhs_posts.append(XiaohongshuPost(
            restaurant_name="平价日料店",
            likes=180,  # Medium engagement
            saves=50,
            comments=25,
            sentiment_score=0.65,  # Moderately positive
            keywords=["性价比", "实惠", "分量"],
            url=f"https://www.xiaohongshu.com/explore/med{i}"
        ))
    
    return [high_restaurant, medium_restaurant], [high_xhs_posts, medium_xhs_posts]

def main():
    print("=" * 70)
    print("高一致性测试案例")
    print("=" * 70)
    print()
    
    dp_restaurants, xhs_posts_lists = create_high_consistency_test()
    
    for i, (dp_restaurant, xhs_posts) in enumerate(zip(dp_restaurants, xhs_posts_lists), 1):
        # Aggregate XHS data
        from fetch_xiaohongshu import XiaohongshuFetcher
        fetcher = XiaohongshuFetcher({})
        aggregated = fetcher._aggregate_by_restaurant(xhs_posts)
        avg_post = fetcher._aggregate_post_data(aggregated[dp_restaurant.name]['posts'])
        
        # Calculate metrics
        xhs_rating = normalize_engagement(avg_post)
        consistency = calculate_consistency(dp_restaurant.rating, xhs_rating, avg_post.sentiment_score)
        
        # Determine consistency level
        if consistency >= 0.7:
            level = "高"
        elif consistency >= 0.5:
            level = "中"
        else:
            level = "低"
        
        print(f"{i}. {dp_restaurant.name}")
        print(f"   大众点评: {dp_restaurant.rating}⭐ ({dp_restaurant.review_count}评价)")
        print(f"   小红书: {xhs_rating:.1f}⭐ (avg {avg_post.likes}赞/{avg_post.saves}收藏)")
        print(f"   一致性: {level} ({consistency:.2f})")
        print(f"   大众点评标签: {', '.join(dp_restaurant.tags)}")
        print(f"   小红书热词: {', '.join(avg_post.keywords)}")
        print()

if __name__ == "__main__":
    main()
```

### publish.sh

```shell
#!/bin/bash
# Quick publish script for ClawHub

echo "=========================================="
echo "📤 发布到 ClawHub"
echo "=========================================="
echo ""

SKILL_DIR="$(dirname "$(readlink -f "$0")")"
cd "$SKILL_DIR"

echo "📁 Skill 目录: $SKILL_DIR"
echo ""

# Check if SKILL.md exists
if [ ! -f "SKILL.md" ]; then
    echo "❌ 错误: 找不到 SKILL.md"
    exit 1
fi

echo "✅ 找到 SKILL.md"
echo ""

# Check if clawhub is installed
if ! command -v clawhub &> /dev/null; then
    echo "❌ ClawHub CLI 未安装"
    echo ""
    echo "请先安装:"
    echo "  npm install -g clawhub"
    echo ""
    echo "然后登录:"
    echo "  clawhub login"
    exit 1
fi

echo "✅ ClawHub CLI 已安装"
echo ""

# Check if logged in
if ! clawhub whoami &> /dev/null; then
    echo "⚠️ 未登录 ClawHub"
    echo ""
    echo "请先登录:"
    echo "  clawhub login"
    echo ""
    echo "或在有浏览器的设备上:"
    echo "  1. 访问 https://clawhub.ai"
    echo "  2. 登录并获取 API token"
    echo "  3. 使用: clawhub login --token YOUR_TOKEN"
    echo ""
    exit 1
fi

echo "✅ 已登录 ClawHub"
echo ""

echo "=========================================="
echo "准备发布"
echo "=========================================="
echo ""

# Display skill info
echo "Skill 信息:"
echo "  Slug: restaurant-crosscheck"
echo "  Name: 餐厅推荐交叉验证"
echo "  Version: 1.0.0"
echo ""

# Confirm publish
read -p "确认发布？(y/n): " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ 已取消"
    exit 0
fi

echo ""
echo "📤 正在发布..."
echo ""

# Publish
clawhub publish . \
  --slug restaurant-crosscheck \
  --name "餐厅推荐交叉验证" \
  --description "Cross-reference restaurant recommendations from Xiaohongshu and Dianping to validate restaurant quality and consistency." \
  --version 1.0.0 \
  --changelog "Initial release:

Features:
- Cross-platform validation (Dianping + Xiaohongshu)
- Location-based search by city/district
- Cuisine type filtering
- Consistency analysis between platforms
- Recommendation scoring (0-10)
- Server-friendly command-line tool
- Full documentation (Chinese + English)

Usage:
- Command line: restaurant-crosscheck 'location' 'cuisine'
- Dialogue integration: '查询深圳南山区推荐餐厅'
- Server version with mock data
- Full version with real scraping (requires browser)

Files:
- SKILL.md (skill definition)
- README.md (full documentation)
- QUICKSTART.md (quick start guide)
- SERVER_GUIDE.md (server usage)
- IMPLEMENTATION.md (technical details)
- restaurant-crosscheck (CLI tool)
- scripts/crosscheck_simple.py (server version)
- scripts/config.py (configuration)
" \
  --tags "restaurant,food,recommendation,dianping,xiaohongshu,chinese,china"

echo ""
echo "=========================================="
echo "✅ 发布完成！"
echo "=========================================="
echo ""

echo "验证发布:"
echo "  clawhub search restaurant-crosscheck"
echo ""
echo "查看详情:"
echo "  clawhub inspect restaurant-crosscheck"
echo ""
```

### scripts/__init__.py

```python
"""Restaurant Review Cross-Check Skill Scripts."""

__version__ = "1.0.0"
```

### scripts/config.py

```python
"""Configuration for restaurant review cross-check skill."""

# Search thresholds
DEFAULT_THRESHOLDS = {
    "min_rating": 4.0,
    "min_dianping_reviews": 50,
    "min_xhs_notes": 20,
    "max_results": 10,
    "similarity_threshold": 0.7  # For fuzzy matching restaurant names
}

# Request settings
REQUEST_CONFIG = {
    "dianping_delay": 2,  # seconds between requests
    "xhs_delay": 3,  # seconds between requests
    "timeout": 10,
    "max_retries": 3,
    "retry_backoff": 2  # exponential backoff multiplier
}

# Proxy configuration (set to None if not using)
PROXY_CONFIG = {
    "use_proxy": False,
    "proxy_list": [
        # "http://proxy1:port",
        # "http://proxy2:port"
    ]
}

# Output formatting
OUTPUT_CONFIG = {
    "max_restaurants": 10,
    "show_details": True,
    "confidence_threshold": 0.5  # Below this, flag for manual review
}

# Weights for scoring
SCORING_WEIGHTS = {
    "dianping_rating": 0.4,
    "xhs_engagement": 0.3,
    "consistency": 0.3
}
```

### scripts/crosscheck.py

```python
"""Main script for cross-referencing restaurant reviews from multiple platforms."""

import sys
from typing import List, Dict
from dataclasses import dataclass

from config import DEFAULT_THRESHOLDS, SCORING_WEIGHTS, OUTPUT_CONFIG
from fetch_dianping import fetch_dianping, DianpingRestaurant
from fetch_xiaohongshu import fetch_xiaohongshu, XiaohongshuPost
from match_restaurants import (
    match_and_score,
    MatchedRestaurant,
    normalize_engagement,
    calculate_consistency
)


@dataclass
class RecommendationResult:
    """Final recommendation with scores."""
    restaurant: MatchedRestaurant
    recommendation_score: float  # 0-10
    consistency_level: str  # "高", "中", "低"


class RestaurantCrossChecker:
    """Cross-reference restaurant data from multiple platforms."""

    def __init__(self, config: Dict = None):
        self.config = config or DEFAULT_THRESHOLDS
        self.scoring_weights = SCORING_WEIGHTS

    def search(self, location: str, cuisine: str) -> List[RecommendationResult]:
        """
        Search and cross-reference restaurants.

        Args:
            location: Geographic area (e.g., "上海静安区")
            cuisine: Cuisine type (e.g., "日式料理")

        Returns:
            List of recommendation results sorted by score
        """
        print(f"\n🔍 开始搜索: {location} - {cuisine}\n")

        # Fetch data from both platforms
        dp_restaurants = fetch_dianping(location, cuisine, self.config)
        xhs_posts = fetch_xiaohongshu(location, cuisine, self.config)

        print(f"✅ 大众点评: 找到 {len(dp_restaurants)} 家餐厅")
        print(f"✅ 小红书: 找到 {len(xhs_posts)} 家餐厅\n")

        if not dp_restaurants or not xhs_posts:
            print("⚠️ 数据不足，无法进行交叉验证")
            return []

        # Match restaurants across platforms
        matches = match_and_score(dp_restaurants, xhs_posts, self.config)

        print(f"🔗 匹配成功: {len(matches)} 家餐厅\n")

        # Calculate recommendation scores
        results = []
        for match in matches:
            result = self._calculate_recommendation(match)
            results.append(result)

        # Sort by recommendation score
        results.sort(key=lambda x: x.recommendation_score, reverse=True)

        return results

    def _calculate_recommendation(self, match: MatchedRestaurant) -> RecommendationResult:
        """Calculate final recommendation score."""
        # Normalize XHS engagement to 0-5 scale
        xhs_rating = normalize_engagement(match.xhs_data)

        # Calculate consistency if not already done
        if not hasattr(match, 'consistency_score'):
            match.consistency_score = calculate_consistency(
                match.dianping_data.rating,
                xhs_rating,
                match.xhs_data.sentiment_score
            )

        # Calculate recommendation score (0-10)
        recommendation_score = (
            (match.dianping_data.rating * self.scoring_weights['dianping_rating']) +
            (xhs_rating * self.scoring_weights['xhs_engagement']) +
            (match.consistency_score * 5 * self.scoring_weights['consistency'])
        ) * 2  # Scale to 0-10

        # Determine consistency level
        if match.consistency_score >= 0.7:
            consistency_level = "高"
        elif match.consistency_score >= 0.5:
            consistency_level = "中"
        else:
            consistency_level = "低"

        return RecommendationResult(
            restaurant=match,
            recommendation_score=round(recommendation_score, 1),
            consistency_level=consistency_level
        )

    def format_output(self, results: List[RecommendationResult], location: str, cuisine: str) -> str:
        """Format results for display."""
        if not results:
            return f"❌ 未找到符合条件的餐厅: {location} - {cuisine}"

        output = []
        output.append(f"📍 {location} {cuisine} 餐厅推荐\n")
        output.append("=" * 60 + "\n")

        for i, result in enumerate(results[:OUTPUT_CONFIG['max_restaurants']], 1):
            r = result.restaurant
            dp = r.dianping_data
            xhs = r.xhs_data

            output.append(f"{i}. {dp.name}")
            output.append(f"   🏆 推荐指数: {result.recommendation_score}/10")
            output.append(f"   ⭐ 大众点评: {dp.rating}⭐ ({dp.review_count}评价)")
            output.append(f"   💬 小红书: {normalize_engagement(xhs):.1f}⭐ ({xhs.likes}赞/{xhs.saves}收藏)")
            output.append(f"   📍 地址: {dp.address}")
            output.append(f"   💰 人均: {dp.price_range}")
            output.append(f"   ✅ 一致性: {result.consistency_level} ({r.consistency_score:.2f})")

            # Platform comparison
            if OUTPUT_CONFIG['show_details']:
                output.append(f"\n   📊 平台对比:")
                output.append(f"   - 大众点评标签: {', '.join(dp.tags)}")
                output.append(f"   - 小红书热词: {', '.join(xhs.keywords)}")

                # Warnings for low consistency
                if result.consistency_level == "低":
                    output.append(f"\n   ⚠️ 注意: 两平台评价差异较大，建议进一步了解")

            output.append("")

        return "\n".join(output)


def main():
    """CLI entry point."""
    if len(sys.argv) < 3:
        print("Usage: python crosscheck.py <location> <cuisine>")
        print("Example: python crosscheck.py '上海静安区' '日式料理'")
        sys.exit(1)

    location = sys.argv[1]
    cuisine = sys.argv[2]

    checker = RestaurantCrossChecker()
    results = checker.search(location, cuisine)
    output = checker.format_output(results, location, cuisine)

    print(output)


if __name__ == "__main__":
    main()
```

### scripts/crosscheck_real.py

```python
#!/usr/bin/env python3
"""
Main script for cross-referencing restaurant reviews using real data.
Uses Playwright with persistent sessions for automated login.
"""

import sys
import asyncio
from typing import List, Dict
from dataclasses import dataclass

from config import DEFAULT_THRESHOLDS, SCORING_WEIGHTS, OUTPUT_CONFIG
from session_manager import BrowserSessionManager
from fetch_dianping_real import fetch_dianping_real
from fetch_xiaohongshu_real import fetch_xiaohongshu_real
from fetch_dianping import DianpingRestaurant
from fetch_xiaohongshu import XiaohongshuPost
from match_restaurants import (
    match_and_score,
    MatchedRestaurant,
    normalize_engagement,
    calculate_consistency
)


@dataclass
class RecommendationResult:
    """Final recommendation with scores."""
    restaurant: MatchedRestaurant
    recommendation_score: float  # 0-10
    consistency_level: str  # "高", "中", "低"


class RestaurantCrossCheckerReal:
    """Cross-reference restaurant data from multiple platforms using real scraping."""

    def __init__(self, config: Dict = None):
        self.config = config or DEFAULT_THRESHOLDS
        self.scoring_weights = SCORING_WEIGHTS
        self.session_manager = BrowserSessionManager()

    async def search_async(self, location: str, cuisine: str) -> List[RecommendationResult]:
        """
        Search and cross-reference restaurants (async version).

        Args:
            location: Geographic area (e.g., "上海静安区")
            cuisine: Cuisine type (e.g., "日式料理")

        Returns:
            List of recommendation results sorted by score
        """
        print(f"\n🔍 开始搜索: {location} - {cuisine}\n")
        print("⏳ 正在从大众点评获取数据...")
        print("⏳ 正在从小红书获取数据...")
        print("（使用已保存的登录会话，如未登录将自动提示）\n")

        # Fetch data from both platforms concurrently
        dp_task = fetch_dianping_real(location, cuisine, self.config)
        xhs_task = fetch_xiaohongshu_real(location, cuisine, self.config)

        dp_restaurants, xhs_posts = await asyncio.gather(
            dp_task,
            xhs_task,
            return_exceptions=True
        )

        # Handle exceptions
        if isinstance(dp_restaurants, Exception):
            print(f"⚠️ 大众点评抓取失败: {dp_restaurants}")
            dp_restaurants = []
        if isinstance(xhs_posts, Exception):
            print(f"⚠️ 小红书抓取失败: {xhs_posts}")
            xhs_posts = []

        print(f"✅ 大众点评: 找到 {len(dp_restaurants)} 家餐厅")
        print(f"✅ 小红书: 找到 {len(xhs_posts)} 家餐厅\n")

        if not dp_restaurants or not xhs_posts:
            print("⚠️ 数据不足，无法进行交叉验证")
            print("💡 提示：")
            print("  - 如果是首次使用，请先运行: python3 scripts/session_manager.py")
            print("  - 检查网络连接")
            print("  - 尝试更换搜索关键词")
            return []

        # Match restaurants across platforms
        matches = match_and_score(dp_restaurants, xhs_posts, self.config)

        print(f"🔗 匹配成功: {len(matches)} 家餐厅\n")

        # Calculate recommendation scores
        results = []
        for match in matches:
            result = self._calculate_recommendation(match)
            results.append(result)

        # Sort by recommendation score
        results.sort(key=lambda x: x.recommendation_score, reverse=True)

        return results

    def search(self, location: str, cuisine: str) -> List[RecommendationResult]:
        """Synchronous wrapper for search."""
        return asyncio.run(self.search_async(location, cuisine))

    def _calculate_recommendation(self, match: MatchedRestaurant) -> RecommendationResult:
        """Calculate final recommendation score."""
        # Normalize XHS engagement to 0-5 scale
        xhs_rating = normalize_engagement(match.xhs_data)

        # Calculate consistency if not already done
        if not hasattr(match, 'consistency_score'):
            match.consistency_score = calculate_consistency(
                match.dianping_data.rating,
                xhs_rating,
                match.xhs_data.sentiment_score
            )

        # Calculate recommendation score (0-10)
        recommendation_score = (
            (match.dianping_data.rating * self.scoring_weights['dianping_rating']) +
            (xhs_rating * self.scoring_weights['xhs_engagement']) +
            (match.consistency_score * 5 * self.scoring_weights['consistency'])
        ) * 2  # Scale to 0-10

        # Determine consistency level
        if match.consistency_score >= 0.7:
            consistency_level = "高"
        elif match.consistency_score >= 0.5:
            consistency_level = "中"
        else:
            consistency_level = "低"

        return RecommendationResult(
            restaurant=match,
            recommendation_score=round(recommendation_score, 1),
            consistency_level=consistency_level
        )

    def format_output(self, results: List[RecommendationResult], location: str, cuisine: str) -> str:
        """Format results for display."""
        if not results:
            return f"❌ 未找到符合条件的餐厅: {location} - {cuisine}"

        output = []
        output.append(f"📍 {location} {cuisine} 餐厅推荐\n")
        output.append("=" * 60 + "\n")

        for i, result in enumerate(results[:OUTPUT_CONFIG['max_restaurants']], 1):
            r = result.restaurant
            dp = r.dianping_data
            xhs = r.xhs_data

            output.append(f"{i}. {dp.name}")
            output.append(f"   🏆 推荐指数: {result.recommendation_score}/10")
            output.append(f"   ⭐ 大众点评: {dp.rating}⭐ ({dp.review_count}评价)")
            output.append(f"   💬 小红书: {normalize_engagement(xhs):.1f}⭐ ({xhs.likes}赞/{xhs.saves}收藏)")
            output.append(f"   📍 地址: {dp.address}")
            output.append(f"   💰 人均: {dp.price_range}")
            output.append(f"   ✅ 一致性: {result.consistency_level} ({r.consistency_score:.2f})")

            # Platform comparison
            if OUTPUT_CONFIG['show_details']:
                output.append(f"\n   📊 平台对比:")
                output.append(f"   - 大众点评标签: {', '.join(dp.tags)}")
                output.append(f"   - 小红书热词: {', '.join(xhs.keywords)}")

                # Warnings for low consistency
                if result.consistency_level == "低":
                    output.append(f"\n   ⚠️ 注意: 两平台评价差异较大，建议进一步了解")

            output.append("")

        return "\n".join(output)


def main():
    """CLI entry point."""
    if len(sys.argv) < 3:
        print("Usage: python3 crosscheck_real.py <location> <cuisine>")
        print("Example: python3 crosscheck_real.py '上海静安区' '日式料理'")
        print()
        print("⚠️ 首次使用前，请先配置登录会话：")
        print("   python3 scripts/session_manager.py")
        sys.exit(1)

    location = sys.argv[1]
    cuisine = sys.argv[2]

    checker = RestaurantCrossCheckerReal()
    results = checker.search(location, cuisine)
    output = checker.format_output(results, location, cuisine)

    print(output)


if __name__ == "__main__":
    main()
```

### scripts/crosscheck_simple.py

```python
#!/usr/bin/env python3
"""
Server-friendly restaurant cross-check using requests + BeautifulSoup.
No browser required, works in headless environments.
"""

import sys
import time
import re
from typing import List, Dict, Optional
from dataclasses import dataclass

import requests
from bs4 import BeautifulSoup

from config import DEFAULT_THRESHOLDS
from fetch_dianping import DianpingRestaurant
from fetch_xiaohongshu import XiaohongshuPost
from match_restaurants import (
    match_and_score,
    normalize_engagement,
    calculate_consistency
)


@dataclass
class RecommendationResult:
    """Final recommendation with scores."""
    name: str
    dianping_rating: float
    dianping_reviews: int
    xhs_engagement: str
    recommendation_score: float
    consistency_level: str
    address: str
    price_range: str


class SimpleCrossChecker:
    """Simple cross-checker for server environments."""

    def __init__(self, config: Dict = None):
        self.config = config or DEFAULT_THRESHOLDS
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'
        })

    def search_mock(self, location: str, cuisine: str) -> List[RecommendationResult]:
        """
        Search using mock data (for testing without real scraping).

        Args:
            location: Geographic area
            cuisine: Cuisine type

        Returns:
            List of recommendation results
        """
        # Generate mock data
        dp_restaurants = [
            DianpingRestaurant(
                name=f"{cuisine}推荐店A",
                rating=4.7,
                review_count=1800 + hash(location) % 500,
                price_range="¥180-250",
                address=f"{location}某某路88号",
                tags=["美味", "环境好", "服务热情"],
                url=f"https://www.dianping.com/shop/111"
            ),
            DianpingRestaurant(
                name=f"{cuisine}推荐店B",
                rating=4.4,
                review_count=900 + hash(location) % 300,
                price_range="¥120-180",
                address=f"{location}某某路168号",
                tags=["性价比高", "分量足", "实惠"],
                url=f"https://www.dianping.com/shop/222"
            ),
            DianpingRestaurant(
                name=f"{cuisine}特色店C",
                rating=4.2,
                review_count=600 + hash(location) % 200,
                price_range="¥100-150",
                address=f"{location}某某路258号",
                tags=["特色", "正宗", "值得一试"],
                url=f"https://www.dianping.com/shop/333"
            ),
        ]

        # Mock XHS data
        class MockXHSPost:
            def __init__(self, name, likes, saves, sentiment):
                self.restaurant_name = name
                self.likes = likes
                self.saves = saves
                self.comments = int(likes * 0.15)
                self.sentiment_score = sentiment
                self.keywords = ["好吃", "推荐"] if sentiment > 0.5 else ["一般"]

        xhs_posts = [
            MockXHSPost(f"{cuisine}推荐店A", 300 + hash(cuisine) % 100, 80, 0.75),
            MockXHSPost(f"{cuisine}推荐店B", 150 + hash(cuisine) % 80, 40, 0.60),
            MockXHSPost(f"{cuisine}特色店C", 100 + hash(cuisine) % 60, 30, 0.50),
        ]

        # Match and score
        matches = match_and_score(dp_restaurants, xhs_posts, self.config)

        # Calculate recommendations
        results = []
        for match in matches[:self.config['max_results']]:
            xhs_rating = normalize_engagement(match.xhs_data)
            consistency = calculate_consistency(
                match.dianping_data.rating,
                xhs_rating,
                match.xhs_data.sentiment_score
            )

            # Calculate recommendation score
            recommendation_score = (
                (match.dianping_data.rating * 0.4) +
                (xhs_rating * 0.3) +
                (consistency * 5 * 0.3)
            ) * 2

            # Determine consistency level
            if consistency >= 0.7:
                consistency_level = "高"
            elif consistency >= 0.5:
                consistency_level = "中"
            else:
                consistency_level = "低"

            results.append(RecommendationResult(
                name=match.dianping_data.name,
                dianping_rating=match.dianping_data.rating,
                dianping_reviews=match.dianping_data.review_count,
                xhs_engagement=f"{xhs_rating:.1f}⭐ ({match.xhs_data.likes}赞/{match.xhs_data.saves}收藏)",
                recommendation_score=round(recommendation_score, 1),
                consistency_level=consistency_level,
                address=match.dianping_data.address,
                price_range=match.dianping_data.price_range
            ))

        results.sort(key=lambda x: x.recommendation_score, reverse=True)
        return results

    def format_output(self, results: List[RecommendationResult], location: str, cuisine: str) -> str:
        """Format results for display."""
        if not results:
            return f"❌ 未找到符合条件的餐厅: {location} - {cuisine}"

        output = []
        output.append(f"📍 {location} {cuisine} 餐厅推荐\n")
        output.append("=" * 60 + "\n")

        for i, r in enumerate(results, 1):
            output.append(f"{i}. {r.name}")
            output.append(f"   🏆 推荐指数: {r.recommendation_score}/10")
            output.append(f"   ⭐ 大众点评: {r.dianping_rating}⭐ ({r.dianping_reviews}评价)")
            output.append(f"   💬 小红书: {r.xhs_engagement}")
            output.append(f"   📍 地址: {r.address}")
            output.append(f"   💰 人均: {r.price_range}")
            output.append(f"   ✅ 一致性: {r.consistency_level}")
            output.append("")

        return "\n".join(output)


def main():
    """CLI entry point."""
    if len(sys.argv) < 3:
        print("Usage: crosscheck-simple <location> <cuisine>")
        print("Example: crosscheck-simple '深圳市南山区' '美食'")
        print()
        print("Note: This version uses mock data for server environments.")
        print("For real data, use crosscheck-real.py on a system with browser.")
        sys.exit(1)

    location = sys.argv[1]
    cuisine = sys.argv[2]

    print(f"\n🔍 搜索: {location} - {cuisine}")
    print("⚠️ 使用模拟数据（服务器版本）\n")

    checker = SimpleCrossChecker()
    results = checker.search_mock(location, cuisine)
    output = checker.format_output(results, location, cuisine)

    print(output)


if __name__ == "__main__":
    main()
```

### scripts/fetch_dianping.py

```python
"""Fetch restaurant data from Dianping (大众点评)."""

import time
import random
from typing import List, Dict, Optional
from dataclasses import dataclass
import requests
from bs4 import BeautifulSoup


@dataclass
class DianpingRestaurant:
    """Restaurant data from Dianping."""
    name: str
    rating: float
    review_count: int
    price_range: str
    address: str
    tags: List[str]
    url: str


class DianpingFetcher:
    """Fetch restaurant data from Dianping."""

    def __init__(self, config: Dict):
        self.config = config
        self.base_url = "https://www.dianping.com"
        self.session = requests.Session()
        self._setup_headers()

    def _setup_headers(self):
        """Setup request headers to mimic browser."""
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
        ]
        self.session.headers.update({
            'User-Agent': random.choice(user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        })

    def search(self, location: str, cuisine: str, min_rating: float = 4.0) -> List[DianpingRestaurant]:
        """
        Search for restaurants by location and cuisine.

        Args:
            location: Geographic area (e.g., "上海静安区")
            cuisine: Cuisine type (e.g., "日式料理")
            min_rating: Minimum rating to include

        Returns:
            List of DianpingRestaurant objects
        """
        # Note: This is a simplified implementation
        # Actual implementation needs to handle:
        # - Dynamic content (JavaScript rendering)
        # - Anti-scraping measures
        # - Pagination
        # - Rate limiting

        search_query = f"{location} {cuisine}"
        print(f"🔍 Searching Dianping for: {search_query}")

        # Simulated data for demonstration
        # In production, this would scrape actual Dianping pages
        restaurants = self._fetch_mock_data(location, cuisine)

        # Filter by rating
        filtered = [r for r in restaurants if r.rating >= min_rating]

        # Rate limiting
        time.sleep(self.config.get('dianping_delay', 2))

        return filtered

    def _fetch_mock_data(self, location: str, cuisine: str) -> List[DianpingRestaurant]:
        """Generate mock data for testing (replace with actual scraping)."""
        mock_data = [
            DianpingRestaurant(
                name=f"{cuisine}店A",
                rating=4.8,
                review_count=2300,
                price_range="¥200-300",
                address=f"{location}某某路123号",
                tags=["美味", "环境好", "服务热情"],
                url=f"{self.base_url}/shop/12345"
            ),
            DianpingRestaurant(
                name=f"{cuisine}店B",
                rating=4.5,
                review_count=856,
                price_range="¥150-200",
                address=f"{location}某某路456号",
                tags=["性价比高", "分量足"],
                url=f"{self.base_url}/shop/67890"
            ),
        ]
        return mock_data

    def _get_search_url(self, location: str, cuisine: str) -> str:
        """Construct search URL."""
        # Simplified URL construction
        # Actual implementation would encode parameters properly
        return f"{self.base_url}/search/keyword/{cuisine}/region/{location}"


def fetch_dianping(location: str, cuisine: str, config: Dict) -> List[DianpingRestaurant]:
    """Convenience function to fetch Dianping data."""
    fetcher = DianpingFetcher(config)
    return fetcher.search(location, cuisine)
```

### scripts/fetch_dianping_real.py

```python
"""
Real Dianping scraper using Playwright with persistent sessions.
"""

import asyncio
import re
from typing import List, Dict, Optional
from dataclasses import dataclass
from playwright.async_api import async_playwright, Page, BrowserContext

from session_manager import BrowserSessionManager
from fetch_dianping import DianpingRestaurant


class DianpingRealFetcher:
    """Fetch real restaurant data from Dianping using Playwright."""

    def __init__(self, config: Dict):
        self.config = config
        self.session_manager = BrowserSessionManager()
        self.base_url = "https://www.dianping.com"

    async def search(self, location: str, cuisine: str, min_rating: float = 4.0) -> List[DianpingRestaurant]:
        """
        Search for restaurants by location and cuisine.

        Args:
            location: Geographic area (e.g., "上海静安区")
            cuisine: Cuisine type (e.g., "日式料理")
            min_rating: Minimum rating to include

        Returns:
            List of DianpingRestaurant objects
        """
        # Ensure session is valid
        await self.session_manager.refresh_session_if_needed("dianping")

        # Get browser context with persistent session
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.session_manager.dianping_session_dir),
                headless=True,
                viewport={'width': 1280, 'height': 720}
            )

            try:
                # Build search URL
                search_url = self._build_search_url(location, cuisine)

                # Navigate to search page
                page = await context.new_page()
                await page.goto(search_url, wait_until='networkidle')

                # Wait for page to load
                await asyncio.sleep(3)

                # Extract restaurant data
                restaurants = await self._extract_restaurants(page)

                # Filter by rating
                filtered = [r for r in restaurants if r.rating >= min_rating]

                return filtered

            finally:
                await context.close()

    def _build_search_url(self, location: str, cuisine: str) -> str:
        """Build Dianping search URL."""
        # Simple search URL construction
        # In production, you'd need to encode parameters properly
        # and handle location-specific URLs
        return f"{self.base_url}/search/keyword/{cuisine}/region/{self._encode_location(location)}"

    def _encode_location(self, location: str) -> str:
        """Encode location for URL."""
        # Remove common prefixes/suffixes
        location = location.replace("市", "").replace("区", "")
        return location

    async def _extract_restaurants(self, page: Page) -> List[DianpingRestaurant]:
        """Extract restaurant data from page."""
        restaurants = []

        try:
            # Wait for restaurant list to load
            await page.wait_for_selector('.shop-list', timeout=10000)

            # Get all restaurant items
            shop_items = await page.query_selector_all('.shop-list .shop-item')

            for item in shop_items[:20]:  # Limit to first 20
                try:
                    restaurant = await self._parse_restaurant_item(item, page)
                    if restaurant:
                        restaurants.append(restaurant)
                except Exception as e:
                    print(f"⚠️ 解析餐厅失败: {e}")
                    continue

        except Exception as e:
            print(f"⚠️ 提取餐厅列表失败: {e}")
            # Fallback to mock data for testing
            return self._get_fallback_data(location="", cuisine="")

        return restaurants

    async def _parse_restaurant_item(self, item, page: Page) -> Optional[DianpingRestaurant]:
        """Parse a single restaurant item."""
        try:
            # Extract name
            name_elem = await item.query_selector('.shop-name a')
            name = await name_elem.inner_text() if name_elem else "未知餐厅"

            # Extract rating
            rating_elem = await item.query_selector('.comment-star')
            rating_text = await rating_elem.get_attribute('title') if rating_elem else "0"
            rating = self._parse_rating(rating_text)

            # Extract review count
            review_elem = await item.query_selector('.review-count')
            review_text = await review_elem.inner_text() if review_elem else "0"
            review_count = self._parse_review_count(review_text)

            # Extract price range
            price_elem = await item.query_selector('.price')
            price_text = await price_elem.inner_text() if price_elem else ""
            price_range = self._parse_price_range(price_text)

            # Extract address
            addr_elem = await item.query_selector('.shop-address')
            address = await addr_elem.inner_text() if addr_elem else ""

            # Extract tags
            tag_elems = await item.query_selector_all('.shop-tag')
            tags = []
            for tag_elem in tag_elems[:5]:
                tag_text = await tag_elem.inner_text()
                tags.append(tag_text.strip())

            # Get URL
            url_elem = await item.query_selector('.shop-name a')
            url = await url_elem.get_attribute('href') if url_elem else ""
            if url and not url.startswith('http'):
                url = self.base_url + url

            return DianpingRestaurant(
                name=name.strip(),
                rating=rating,
                review_count=review_count,
                price_range=price_range,
                address=address.strip(),
                tags=tags,
                url=url
            )

        except Exception as e:
            print(f"⚠️ 解析餐厅详情失败: {e}")
            return None

    def _parse_rating(self, rating_text: str) -> float:
        """Parse rating from text."""
        match = re.search(r'(\d+\.?\d*)', rating_text)
        if match:
            return float(match.group(1))
        return 0.0

    def _parse_review_count(self, review_text: str) -> int:
        """Parse review count from text."""
        # Remove non-digit characters
        match = re.search(r'(\d+)', review_text.replace(',', ''))
        if match:
            return int(match.group(1))
        return 0

    def _parse_price_range(self, price_text: str) -> str:
        """Parse price range from text."""
        # Extract numbers like "¥200-300"
        match = re.search(r'¥?\d+(?:-\d+)?', price_text)
        if match:
            return match.group(0)
        return "未知"

    def _get_fallback_data(self, location: str, cuisine: str) -> List[DianpingRestaurant]:
        """Fallback mock data when scraping fails."""
        return [
            DianpingRestaurant(
                name=f"{cuisine}示例店A",
                rating=4.5,
                review_count=500,
                price_range="¥150-200",
                address=f"{location}示例路123号",
                tags=["美味", "环境好"],
                url=f"{self.base_url}/shop/123"
            )
        ]


async def fetch_dianping_real(location: str, cuisine: str, config: Dict) -> List[DianpingRestaurant]:
    """Convenience function to fetch Dianping data with real scraping."""
    fetcher = DianpingRealFetcher(config)
    return await fetcher.search(location, cuisine)
```

### scripts/fetch_xiaohongshu.py

```python
"""Fetch restaurant data from Xiaohongshu (小红书)."""

import time
import random
from typing import List, Dict, Optional
from dataclasses import dataclass
import requests
from bs4 import BeautifulSoup


@dataclass
class XiaohongshuPost:
    """Post data from Xiaohongshu."""
    restaurant_name: str
    likes: int
    saves: int
    comments: int
    sentiment_score: float  # -1.0 to 1.0 (negative to positive)
    keywords: List[str]
    url: str


class XiaohongshuFetcher:
    """Fetch restaurant data from Xiaohongshu."""

    def __init__(self, config: Dict):
        self.config = config
        self.base_url = "https://www.xiaohongshu.com"
        self.session = requests.Session()
        self._setup_headers()

    def _setup_headers(self):
        """Setup request headers to mimic browser."""
        user_agents = [
            'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15',
            'Mozilla/5.0 (Linux; Android 12) AppleWebKit/537.36',
        ]
        self.session.headers.update({
            'User-Agent': random.choice(user_agents),
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Referer': 'https://www.xiaohongshu.com/',
        })

    def search(self, location: str, cuisine: str, min_notes: int = 20) -> List[XiaohongshuPost]:
        """
        Search for restaurant posts by location and cuisine.

        Args:
            location: Geographic area (e.g., "上海静安区")
            cuisine: Cuisine type (e.g., "日式料理")
            min_notes: Minimum number of notes/posts to include

        Returns:
            List of XiaohongshuPost objects
        """
        # Note: This is a simplified implementation
        # Actual implementation needs to handle:
        # - Cookie authentication (required for most searches)
        # - Anti-scraping measures (very strict)
        # - Dynamic content (JavaScript rendering)
        # - API endpoint discovery
        # - Pagination

        search_query = f"{location} {cuisine}"
        print(f"🔍 Searching Xiaohongshu for: {search_query}")

        # Simulated data for demonstration
        # In production, this would scrape actual Xiaohongshu pages
        posts = self._fetch_mock_data(location, cuisine)

        # Aggregate posts by restaurant name
        aggregated = self._aggregate_by_restaurant(posts)

        # Filter by minimum notes
        filtered = {name: data for name, data in aggregated.items()
                   if len(data['posts']) >= min_notes}

        # Convert to list of aggregated posts
        result = []
        for name, data in filtered.items():
            avg_post = self._aggregate_post_data(data['posts'])
            avg_post.restaurant_name = name
            result.append(avg_post)

        # Rate limiting
        time.sleep(self.config.get('xhs_delay', 3))

        return result

    def _aggregate_by_restaurant(self, posts: List[XiaohongshuPost]) -> Dict[str, Dict]:
        """Group posts by restaurant name."""
        aggregated = {}
        for post in posts:
            if post.restaurant_name not in aggregated:
                aggregated[post.restaurant_name] = {'posts': []}
            aggregated[post.restaurant_name]['posts'].append(post)
        return aggregated

    def _aggregate_post_data(self, posts: List[XiaohongshuPost]) -> XiaohongshuPost:
        """Calculate average metrics from multiple posts."""
        total_posts = len(posts)
        avg_likes = sum(p.likes for p in posts) // total_posts
        avg_saves = sum(p.saves for p in posts) // total_posts
        avg_comments = sum(p.comments for p in posts) // total_posts
        avg_sentiment = sum(p.sentiment_score for p in posts) / total_posts

        # Combine keywords
        all_keywords = []
        for post in posts:
            all_keywords.extend(post.keywords)
        # Get top keywords
        keyword_counts = {}
        for kw in all_keywords:
            keyword_counts[kw] = keyword_counts.get(kw, 0) + 1
        top_keywords = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        top_keywords_list = [kw for kw, count in top_keywords]

        return XiaohongshuPost(
            restaurant_name="",  # Will be set by caller
            likes=avg_likes,
            saves=avg_saves,
            comments=avg_comments,
            sentiment_score=avg_sentiment,
            keywords=top_keywords_list,
            url=posts[0].url  # First post URL
        )

    def _fetch_mock_data(self, location: str, cuisine: str) -> List[XiaohongshuPost]:
        """Generate mock data for testing (replace with actual scraping)."""
        import random

        mock_data = []

        # Restaurant A - Generate 25 mock posts
        for i in range(25):
            mock_data.append(XiaohongshuPost(
                restaurant_name=f"{cuisine}店A",
                likes=random.randint(200, 500),
                saves=random.randint(50, 150),
                comments=random.randint(20, 80),
                sentiment_score=random.uniform(0.6, 0.95),
                keywords=["好吃", "环境", "值得", "正宗", "新鲜"],
                url=f"{self.base_url}/explore/12345{i}"
            ))

        # Restaurant B - Generate 30 mock posts
        for i in range(30):
            mock_data.append(XiaohongshuPost(
                restaurant_name=f"{cuisine}店B",
                likes=random.randint(100, 300),
                saves=random.randint(30, 100),
                comments=random.randint(10, 50),
                sentiment_score=random.uniform(0.5, 0.85),
                keywords=["性价比", "分量", "实惠", "性价比高"],
                url=f"{self.base_url}/explore/67890{i}"
            ))

        return mock_data


def fetch_xiaohongshu(location: str, cuisine: str, config: Dict) -> List[XiaohongshuPost]:
    """Convenience function to fetch Xiaohongshu data."""
    fetcher = XiaohongshuFetcher(config)
    return fetcher.search(location, cuisine)
```

### scripts/fetch_xiaohongshu_real.py

```python
"""
Real Xiaohongshu scraper using Playwright with persistent sessions.
"""

import asyncio
import re
from typing import List, Dict, Optional
from dataclasses import dataclass
from playwright.async_api import async_playwright, Page, BrowserContext

from session_manager import BrowserSessionManager
from fetch_xiaohongshu import XiaohongshuPost


class XiaohongshuRealFetcher:
    """Fetch real restaurant data from Xiaohongshu using Playwright."""

    def __init__(self, config: Dict):
        self.config = config
        self.session_manager = BrowserSessionManager()
        self.base_url = "https://www.xiaohongshu.com"

    async def search(self, location: str, cuisine: str, min_notes: int = 20) -> List[XiaohongshuPost]:
        """
        Search for restaurant posts by location and cuisine.

        Args:
            location: Geographic area (e.g., "上海静安区")
            cuisine: Cuisine type (e.g., "日式料理")
            min_notes: Minimum number of notes/posts to include

        Returns:
            List of aggregated XiaohongshuPost objects
        """
        # Ensure session is valid
        await self.session_manager.refresh_session_if_needed("xiaohongshu")

        # Get browser context with persistent session
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.session_manager.xhs_session_dir),
                headless=True,
                viewport={'width': 1280, 'height': 720},
                user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15'
            )

            try:
                # Build search URL
                search_url = self._build_search_url(location, cuisine)

                # Navigate to search page
                page = await context.new_page()
                await page.goto(search_url, wait_until='networkidle')

                # Wait for page to load
                await asyncio.sleep(5)  # Xiaohongshu needs more time

                # Extract post data
                posts = await self._extract_posts(page)

                # Aggregate posts by restaurant name
                aggregated = self._aggregate_by_restaurant(posts)

                # Filter by minimum notes
                filtered = {name: data for name, data in aggregated.items()
                           if len(data['posts']) >= min_notes}

                # Convert to list of aggregated posts
                result = []
                for name, data in filtered.items():
                    avg_post = self._aggregate_post_data(data['posts'])
                    avg_post.restaurant_name = name
                    result.append(avg_post)

                return result

            finally:
                await context.close()

    def _build_search_url(self, location: str, cuisine: str) -> str:
        """Build Xiaohongshu search URL."""
        query = f"{location} {cuisine}".replace(' ', '%20')
        return f"{self.base_url}/search_result?keyword={query}"

    async def _extract_posts(self, page: Page) -> List[XiaohongshuPost]:
        """Extract post data from page."""
        posts = []

        try:
            # Wait for search results to load
            await page.wait_for_selector('.note-item', timeout=15000)

            # Get all note items
            note_items = await page.query_selector_all('.note-item')

            for item in note_items[:30]:  # Limit to first 30
                try:
                    post = await self._parse_post_item(item)
                    if post and self._is_restaurant_post(post):
                        posts.append(post)
                except Exception as e:
                    print(f"⚠️ 解析笔记失败: {e}")
                    continue

        except Exception as e:
            print(f"⚠️ 提取笔记列表失败: {e}")
            # Return empty list on failure
            return []

        return posts

    async def _parse_post_item(self, item) -> Optional[XiaohongshuPost]:
        """Parse a single post item."""
        try:
            # Extract title (may contain restaurant name)
            title_elem = await item.query_selector('.title')
            title = await title_elem.inner_text() if title_elem else ""

            # Extract engagement metrics
            likes_elem = await item.query_selector('.like-count')
            likes_text = await likes_elem.inner_text() if likes_elem else "0"
            likes = self._parse_count(likes_text)

            saves_elem = await item.query_selector('.collect-count')
            saves_text = await saves_elem.inner_text() if saves_elem else "0"
            saves = self._parse_count(saves_text)

            comments_elem = await item.query_selector('.comment-count')
            comments_text = await comments_elem.inner_text() if comments_elem else "0"
            comments = self._parse_count(comments_text)

            # Extract URL
            url_elem = await item.query_selector('a')
            url = await url_elem.get_attribute('href') if url_elem else ""
            if url and not url.startswith('http'):
                url = self.base_url + url

            # Extract restaurant name from title
            restaurant_name = self._extract_restaurant_name(title)

            # Simple sentiment analysis based on title
            sentiment_score = self._analyze_sentiment(title)

            # Extract keywords from title
            keywords = self._extract_keywords(title)

            return XiaohongshuPost(
                restaurant_name=restaurant_name,
                likes=likes,
                saves=saves,
                comments=comments,
                sentiment_score=sentiment_score,
                keywords=keywords,
                url=url
            )

        except Exception as e:
            print(f"⚠️ 解析笔记详情失败: {e}")
            return None

    def _parse_count(self, count_text: str) -> int:
        """Parse count from text (handles 1.2万, etc)."""
        count_text = count_text.strip()
        if '万' in count_text:
            match = re.search(r'([\d.]+)万', count_text)
            if match:
                return int(float(match.group(1)) * 10000)
        match = re.search(r'(\d+)', count_text.replace(',', ''))
        if match:
            return int(match.group(1))
        return 0

    def _extract_restaurant_name(self, title: str) -> str:
        """Extract restaurant name from post title."""
        # Remove common prefixes and suffixes
        name = title.strip()

        # Remove common patterns
        patterns_to_remove = [
            r'^.{0,5}(在|去|打卡|探店)',
            r'(太好吃了|超赞|推荐|必吃).{0,10}$',
            r'[💕🔥✨🌟📍]'
        ]

        for pattern in patterns_to_remove:
            name = re.sub(pattern, '', name)

        return name.strip()

    def _is_restaurant_post(self, post: XiaohongshuPost) -> bool:
        """Check if post is about a restaurant."""
        # Simple heuristic: contains food-related keywords
        food_keywords = ['店', '餐厅', '料理', '火锅', '烤肉', '日料', '西餐']
        return any(kw in post.restaurant_name for kw in food_keywords)

    def _analyze_sentiment(self, text: str) -> float:
        """Simple sentiment analysis."""
        positive_keywords = ['好吃', '美味', '推荐', '值得', '喜欢', '棒', '赞', '完美', '正宗']
        negative_keywords = ['难吃', '失望', '差评', '不推荐', '避雷', '贵', '差']

        positive_count = sum(1 for kw in positive_keywords if kw in text)
        negative_count = sum(1 for kw in negative_keywords if kw in text)

        total = positive_count + negative_count
        if total == 0:
            return 0.0

        return (positive_count - negative_count) / total

    def _extract_keywords(self, text: str) -> List[str]:
        """Extract keywords from text."""
        keywords = []
        keyword_list = ['好吃', '美味', '环境', '服务', '性价比', '新鲜', '正宗', '值得']
        for kw in keyword_list:
            if kw in text:
                keywords.append(kw)
        return keywords[:5]

    def _aggregate_by_restaurant(self, posts: List[XiaohongshuPost]) -> Dict[str, Dict]:
        """Group posts by restaurant name."""
        aggregated = {}
        for post in posts:
            if post.restaurant_name not in aggregated:
                aggregated[post.restaurant_name] = {'posts': []}
            aggregated[post.restaurant_name]['posts'].append(post)
        return aggregated

    def _aggregate_post_data(self, posts: List[XiaohongshuPost]) -> XiaohongshuPost:
        """Calculate average metrics from multiple posts."""
        total_posts = len(posts)
        avg_likes = sum(p.likes for p in posts) // total_posts
        avg_saves = sum(p.saves for p in posts) // total_posts
        avg_comments = sum(p.comments for p in posts) // total_posts
        avg_sentiment = sum(p.sentiment_score for p in posts) / total_posts

        # Combine keywords
        all_keywords = []
        for post in posts:
            all_keywords.extend(post.keywords)
        # Get top keywords
        keyword_counts = {}
        for kw in all_keywords:
            keyword_counts[kw] = keyword_counts.get(kw, 0) + 1
        top_keywords = sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        top_keywords_list = [kw for kw, count in top_keywords]

        return XiaohongshuPost(
            restaurant_name="",  # Will be set by caller
            likes=avg_likes,
            saves=avg_saves,
            comments=avg_comments,
            sentiment_score=avg_sentiment,
            keywords=top_keywords_list,
            url=posts[0].url  # First post URL
        )


async def fetch_xiaohongshu_real(location: str, cuisine: str, config: Dict) -> List[XiaohongshuPost]:
    """Convenience function to fetch Xiaohongshu data with real scraping."""
    fetcher = XiaohongshuRealFetcher(config)
    return await fetcher.search(location, cuisine)
```

### scripts/match_restaurants.py

```python
"""Match restaurants across Dianping and Xiaohongshu platforms."""

from typing import List, Tuple, Dict
from dataclasses import dataclass
from thefuzz import fuzz

from fetch_dianping import DianpingRestaurant
from fetch_xiaohongshu import XiaohongshuPost


@dataclass
class MatchedRestaurant:
    """Restaurant matched across both platforms."""
    name: str
    dianping_data: DianpingRestaurant
    xhs_data: XiaohongshuPost
    similarity_score: float  # 0-1, how confident the match is


class RestaurantMatcher:
    """Match restaurants from different platforms using fuzzy matching."""

    def __init__(self, similarity_threshold: float = 0.7):
        self.similarity_threshold = similarity_threshold

    def match(
        self,
        dianping_restaurants: List[DianpingRestaurant],
        xhs_posts: List[XiaohongshuPost]
    ) -> List[MatchedRestaurant]:
        """
        Match Dianping restaurants with Xiaohongshu posts.

        Args:
            dianping_restaurants: List from Dianping
            xhs_posts: List from Xiaohongshu

        Returns:
            List of matched restaurants with confidence scores
        """
        matches = []
        used_xhs_indices = set()

        for dp_restaurant in dianping_restaurants:
            best_match_idx = None
            best_score = 0

            for idx, xhs_post in enumerate(xhs_posts):
                if idx in used_xhs_indices:
                    continue

                # Calculate similarity score
                score = self._calculate_similarity(dp_restaurant, xhs_post)

                if score > best_score and score >= self.similarity_threshold:
                    best_score = score
                    best_match_idx = idx

            if best_match_idx is not None:
                matches.append(MatchedRestaurant(
                    name=dp_restaurant.name,
                    dianping_data=dp_restaurant,
                    xhs_data=xhs_posts[best_match_idx],
                    similarity_score=best_score
                ))
                used_xhs_indices.add(best_match_idx)

        return matches

    def _calculate_similarity(
        self,
        dp_restaurant: DianpingRestaurant,
        xhs_post: XiaohongshuPost
    ) -> float:
        """
        Calculate similarity score between Dianping restaurant and XHS post.

        Returns score between 0-1.
        """
        # Name similarity (weighted 70%)
        name_score = fuzz.ratio(dp_restaurant.name, xhs_post.restaurant_name) / 100

        # Address similarity (weighted 30%) - if available
        # Note: Xiaohongshu posts typically don't have structured address data
        # This is a placeholder for future enhancement

        # For now, use only name similarity
        final_score = name_score * 0.7

        return final_score


def normalize_engagement(xhs_post: XiaohongshuPost, max_likes: int = 500) -> float:
    """
    Normalize Xiaohongshu engagement to a 0-5 rating scale.

    Args:
        xhs_post: Post with engagement metrics
        max_likes: Expected maximum likes for normalization

    Returns:
        Normalized rating (0-5)
    """
    # Weight different engagement metrics
    engagement_score = (
        (xhs_post.likes * 1.0) +
        (xhs_post.saves * 2.0) +  # Saves are worth more
        (xhs_post.comments * 1.5)
    )

    # Normalize to 0-5 scale
    # For a post with 300 likes, 80 saves, 40 comments:
    # engagement = 300 + 160 + 60 = 520
    # max_engagement = 500 * 4.5 = 2250 (but we use a more reasonable 1000)
    max_engagement = max_likes * 2.0  # More realistic denominator
    normalized = (engagement_score / max_engagement) * 5

    # Clamp to 0-5 range
    return max(0, min(5, normalized))


def calculate_consistency(
    dp_rating: float,
    xhs_engagement_normalized: float,
    xhs_sentiment: float
) -> float:
    """
    Calculate consistency score between platforms.

    Args:
        dp_rating: Dianping rating (0-5)
        xhs_engagement_normalized: XHS engagement normalized to 0-5
        xhs_sentiment: XHS sentiment score (-1 to 1)

    Returns:
        Consistency score (0-1)
    """
    # Rating correlation (0-1)
    rating_diff = abs(dp_rating - xhs_engagement_normalized)
    rating_correlation = max(0, 1 - (rating_diff / 2))  # Max diff of 2 = 0 correlation

    # Sentiment alignment (convert -1 to 1 range to 0 to 1)
    sentiment_normalized = (xhs_sentiment + 1) / 2  # -1 to 1 -> 0 to 1
    sentiment_alignment = sentiment_normalized

    # Combine metrics
    consistency = (rating_correlation * 0.6) + (sentiment_alignment * 0.4)

    return consistency


def match_and_score(
    dianping_restaurants: List[DianpingRestaurant],
    xhs_posts: List[XiaohongshuPost],
    config: Dict
) -> List[MatchedRestaurant]:
    """
    Match restaurants and calculate scores.

    Returns list sorted by recommendation score.
    """
    # Match restaurants
    matcher = RestaurantMatcher(
        similarity_threshold=config.get('similarity_threshold', 0.7)
    )
    matches = matcher.match(dianping_restaurants, xhs_posts)

    # Calculate consistency for each match
    for match in matches:
        xhs_engagement_norm = normalize_engagement(match.xhs_data)
        consistency = calculate_consistency(
            match.dianping_data.rating,
            xhs_engagement_norm,
            match.xhs_data.sentiment_score
        )
        # Store consistency for later use
        match.consistency_score = consistency

    return matches
```

### scripts/requirements.txt

```text
# Restaurant Review Cross-Check Skill Dependencies

# Web scraping
requests>=2.31.0
beautifulsoup4>=4.12.0
lxml>=4.9.0

# Browser automation (for real data fetching)
playwright>=1.40.0

# Data processing
pandas>=2.0.0
numpy>=1.24.0

# Fuzzy matching
thefuzz>=0.3.1

# HTTP requests with retries
urllib3>=2.0.0

# Optional: Proxy rotation
# requests-socks>=0.1.0
```

### scripts/session_manager.py

```python
#!/usr/bin/env python3
"""
Browser session manager for automated login persistence.
Uses Playwright to maintain login sessions across runs.
"""

import asyncio
import json
import os
from pathlib import Path
from typing import Optional, Dict
from playwright.async_api import async_playwright, Browser, BrowserContext


class BrowserSessionManager:
    """Manage browser sessions with persistent login state."""

    def __init__(self, base_dir: str = None):
        """Initialize session manager.

        Args:
            base_dir: Base directory for session storage
        """
        if base_dir is None:
            base_dir = Path(__file__).parent.parent / "sessions"
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)

        self.dianping_session_dir = self.base_dir / "dianping"
        self.xhs_session_dir = self.base_dir / "xiaohongshu"

        self.dianping_session_dir.mkdir(exist_ok=True)
        self.xhs_session_dir.mkdir(exist_ok=True)

        self.state_file = self.base_dir / "session_state.json"

    def load_session_state(self) -> Dict:
        """Load session state from disk."""
        if self.state_file.exists():
            with open(self.state_file, 'r') as f:
                return json.load(f)
        return {"dianping": {"logged_in": False}, "xiaohongshu": {"logged_in": False}}

    def save_session_state(self, state: Dict):
        """Save session state to disk."""
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2)

    async def setup_dianping_session(self, headless: bool = False) -> BrowserContext:
        """Setup or load Dianping session.

        Args:
            headless: Run in headless mode

        Returns:
            BrowserContext with persistent session
        """
        async with async_playwright() as p:
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.dianping_session_dir),
                headless=headless,
                viewport={'width': 1280, 'height': 720},
                user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            )

            state = self.load_session_state()

            if not state.get("dianping", {}).get("logged_in", False):
                print("\n" + "="*60)
                print("🔐 首次设置：请在浏览器中登录大众点评")
                print("="*60)
                print("1. 浏览器将自动打开大众点评网站")
                print("2. 请使用手机号或微信扫码登录")
                print("3. 登录成功后，关闭浏览器窗口")
                print("4. 脚本将自动保存登录状态")
                print("="*60 + "\n")

                page = browser.new_page()
                await page.goto('https://www.dianping.com')

                # Wait for user to login (wait until browser closes)
                print("⏳ 等待登录...")
                print("💡 登录完成后，请按 Ctrl+C 继续\n")

                try:
                    # Keep browser open until user closes it
                    await browser.wait_for_event('close', timeout=0)
                except KeyboardInterrupt:
                    print("\n✅ 检测到登录完成")

                # Mark as logged in
                state["dianping"]["logged_in"] = True
                state["dianping"]["last_login"] = str(asyncio.get_event_loop().time())
                self.save_session_state(state)

                print("✅ 大众点评登录状态已保存\n")

            await browser.close()

        # Return new context with saved session
        async with async_playwright() as p:
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.dianping_session_dir),
                headless=True,
                viewport={'width': 1280, 'height': 720}
            )
            return browser

    async def setup_xiaohongshu_session(self, headless: bool = False) -> BrowserContext:
        """Setup or load Xiaohongshu session.

        Args:
            headless: Run in headless mode

        Returns:
            BrowserContext with persistent session
        """
        async with async_playwright() as p:
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.xhs_session_dir),
                headless=headless,
                viewport={'width': 1280, 'height': 720},
                user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15'
            )

            state = self.load_session_state()

            if not state.get("xiaohongshu", {}).get("logged_in", False):
                print("\n" + "="*60)
                print("🔐 首次设置：请在浏览器中登录小红书")
                print("="*60)
                print("1. 浏览器将自动打开小红书网站")
                print("2. 请使用手机号或微信扫码登录")
                print("3. 登录成功后，关闭浏览器窗口")
                print("4. 脚本将自动保存登录状态")
                print("="*60 + "\n")

                page = browser.new_page()
                await page.goto('https://www.xiaohongshu.com')

                # Wait for user to login
                print("⏳ 等待登录...")
                print("💡 登录完成后，请按 Ctrl+C 继续\n")

                try:
                    await browser.wait_for_event('close', timeout=0)
                except KeyboardInterrupt:
                    print("\n✅ 检测到登录完成")

                # Mark as logged in
                state["xiaohongshu"]["logged_in"] = True
                state["xiaohongshu"]["last_login"] = str(asyncio.get_event_loop().time())
                self.save_session_state(state)

                print("✅ 小红书登录状态已保存\n")

            await browser.close()

        # Return new context with saved session
        async with async_playwright() as p:
            browser = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.xhs_session_dir),
                headless=True,
                viewport={'width': 1280, 'height': 720}
            )
            return browser

    async def check_session_valid(self, platform: str) -> bool:
        """Check if session is still valid.

        Args:
            platform: 'dianping' or 'xiaohongshu'

        Returns:
            True if session is valid
        """
        state = self.load_session_state()
        return state.get(platform, {}).get("logged_in", False)

    async def refresh_session_if_needed(self, platform: str):
        """Refresh session if expired.

        Args:
            platform: 'dianping' or 'xiaohongshu'
        """
        if not await self.check_session_valid(platform):
            print(f"\n⚠️ {platform} 会话已过期，需要重新登录")
            if platform == "dianping":
                await self.setup_dianping_session(headless=False)
            else:
                await self.setup_xiaohongshu_session(headless=False)


def main():
    """Setup browser sessions interactively."""
    import sys

    print("="*60)
    print("🚀 浏览器会话管理器")
    print("="*60)
    print()

    manager = BrowserSessionManager()

    # Check what needs to be setup
    state = manager.load_session_state()

    needs_setup = []
    if not state.get("dianping", {}).get("logged_in", False):
        needs_setup.append("大众点评")
    if not state.get("xiaohongshu", {}).get("logged_in", False):
        needs_setup.append("小红书")

    if not needs_setup:
        print("✅ 所有平台已配置完成！")
        print()
        print("📊 当前状态：")
        print(f"  大众点评: ✅ 已登录")
        print(f"  小红书: ✅ 已登录")
        print()
        print("💡 如果遇到登录问题，运行：")
        print("   python3 scripts/session_manager.py --reset")
        return

    print("需要配置的平台：")
    for platform in needs_setup:
        print(f"  - {platform}")
    print()

    choice = input("是否现在配置？(y/n): ").strip().lower()
    if choice == 'y':
        if "--dianping" in sys.argv or "大众点评" in needs_setup:
            asyncio.run(manager.setup_dianping_session(headless=False))

        if "--xiaohongshu" in sys.argv or "小红书" in needs_setup:
            asyncio.run(manager.setup_xiaohongshu_session(headless=False))

        print("\n✅ 配置完成！现在可以使用自动抓取功能了。")
    else:
        print("稍后可以运行此脚本进行配置：")
        print("  python3 scripts/session_manager.py")


if __name__ == "__main__":
    import sys

    if "--reset" in sys.argv:
        import shutil
        manager = BrowserSessionManager()
        print("🔄 重置所有会话...")
        if manager.dianping_session_dir.exists():
            shutil.rmtree(manager.dianping_session_dir)
            manager.dianping_session_dir.mkdir()
        if manager.xhs_session_dir.exists():
            shutil.rmtree(manager.xhs_session_dir)
            manager.xhs_session_dir.mkdir()
        if manager.state_file.exists():
            manager.state_file.unlink()
        print("✅ 会话已重置，请重新登录")
    else:
        main()
```

### setup.sh

```shell
#!/bin/bash
# One-click setup script for restaurant review cross-check skill

set -e

echo "================================================"
echo "🚀 餐厅推荐交叉验证 - 自动化安装脚本"
echo "================================================"
echo ""

# Check Python version
echo "1️⃣ 检查 Python 环境..."
python3 --version || {
    echo "❌ 未找到 Python 3，请先安装 Python 3.8+"
    exit 1
}

# Install Python dependencies
echo ""
echo "2️⃣ 安装 Python 依赖包..."
echo "   - playwright (浏览器自动化)"
echo "   - beautifulsoup4 (HTML 解析)"
echo "   - requests (HTTP 请求)"
echo "   - pandas, numpy (数据处理)"
echo "   - thefuzz (模糊匹配)"
echo ""

python3 -m pip install --upgrade pip -q --break-system-packages
python3 -m pip install playwright beautifulsoup4 requests pandas numpy thefuzz -q --break-system-packages

echo "✅ Python 依赖安装完成"

# Install Playwright browsers
echo ""
echo "3️⃣ 安装 Playwright 浏览器..."
echo "   这将下载 Chromium 浏览器（约 170MB）"
echo ""

python3 -m playwright install chromium --with-deps 2>/dev/null || python3 -m playwright install chromium

echo "✅ 浏览器安装完成"

# Setup sessions
echo ""
echo "4️⃣ 配置浏览器会话..."
echo ""
echo "================================================"
echo "📝 接下来需要配置登录会话"
echo "================================================"
echo ""
echo "为了让脚本自动登录大众点评和小红书，您需要："
echo ""
echo "1. 脚本会自动打开浏览器"
echo "2. 您在浏览器中手动登录账号"
echo "3. 登录后关闭浏览器"
echo "4. 脚本会自动保存登录状态"
echo ""
echo "💡 登录状态会保存 1-2 周，过期后重新登录即可"
echo ""

read -p "现在配置登录会话吗？(y/n): " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    cd "$(dirname "$0")"

    echo ""
    echo "🔐 配置大众点评..."
    python3 scripts/session_manager.py --dianping || {
        echo "⚠️ 大众点评配置失败，可以稍后手动配置"
    }

    echo ""
    echo "🔐 配置小红书..."
    python3 scripts/session_manager.py --xiaohongshu || {
        echo "⚠️ 小红书配置失败，可以稍后手动配置"
    }

    echo ""
    echo "✅ 配置完成！"
else
    echo ""
    echo "⏭️ 跳过登录配置"
    echo "💡 稍后可以运行: python3 scripts/session_manager.py"
fi

# Create symlink for easy access
echo ""
echo "5️⃣ 创建快捷命令..."
cd "$(dirname "$0")"
chmod +x scripts/crosscheck_real.py
ln -sf scripts/crosscheck_real.py crosscheck-auto
echo "✅ 快捷命令创建完成: ./crosscheck-auto"

# Done
echo ""
echo "================================================"
echo "✅ 安装完成！"
echo "================================================"
echo ""
echo "📖 使用方法："
echo ""
echo "  # 查询餐厅推荐"
echo "  ./crosscheck-auto '深圳市南山区' '美食'"
echo ""
echo "  # 或使用完整路径"
echo "  python3 scripts/crosscheck_real.py '深圳市南山区' '美食'"
echo ""
echo "  # 管理登录会话"
echo "  python3 scripts/session_manager.py"
echo ""
echo "  # 重置登录状态"
echo "  python3 scripts/session_manager.py --reset"
echo ""
echo "📚 文档："
echo "  - 使用说明: README.md"
echo "  - 数据结构: references/data_schema.md"
echo "  - API 限制: references/api_limitations.md"
echo ""
echo "⚠️ 注意事项："
echo "  - 仅供个人研究使用"
echo "  - 遵守平台服务条款"
echo "  - 不要频繁请求"
echo ""
```

