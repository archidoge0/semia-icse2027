---
name: pyzotero-cli
version: 2.2.0
description: Python scripts for Zotero - supports search, browse, add items, and full collection management. Both local API and online Web API modes.
homepage: https://github.com/urschrei/pyzotero
metadata:
  {
    "openclaw":
      {
        "emoji": "📚",
        "requires": { "anyBins": ["pyzotero"], "bins": ["python3"] },
        "install":
          [
            {
              "id": "pipx_lib",
              "kind": "pipx",
              "package": "pyzotero",
              "label": "Install pyzotero library (pipx - recommended)",
              "platforms": ["linux-debian", "linux-ubuntu", "linux-arch", "linux-fedora", "linux-rhel"],
            },
            {
              "id": "pip_lib",
              "kind": "pip",
              "package": "pyzotero",
              "label": "Install pyzotero library (pip)",
            },
          ],
      },
  }
---

# Pyzotero CLI - Python Scripts

使用 Python 脚本调用 pyzotero 库，支持本地 Zotero API 和在线 Web API 两种模式。

## 快速开始

```bash
# 安装 pyzotero 库
pipx install pyzotero

# 设置环境变量 (可选)
export ZOTERO_LOCAL="true"  # 使用本地 API (默认)
# export ZOTERO_LOCAL="false"  # 使用在线 API

# 搜索库
python3 scripts/zotero_tool.py search -q "machine learning"

# 全文搜索 (包括 PDF)
python3 scripts/zotero_tool.py search -q "attention mechanisms" --fulltext

# 列出所有集合
python3 scripts/zotero_tool.py listcollections
```

📖 **详细指南:** [QUICKSTART.md](QUICKSTART.md)

## 环境变量配置

### ZOTERO_LOCAL (必需)
控制使用本地 API 还是在线 API:

| 值 | 模式 | 说明 |
|---|---|---|
| `"true"` (默认) | 本地模式 | 使用本地 Zotero 7+ 的本地 API |
| `"false"` | 在线模式 | 使用 Zotero Web API |

### ZOTERO_USER_ID (在线模式必需)
您的 Zotero 用户 ID，在在线模式下需要设置。

### ZOTERO_API_KEY (在线模式必需)
您的 Zotero API Key，在在线模式下需要设置。

### 配置示例

**本地模式 (推荐):**
```bash
export ZOTERO_LOCAL="true"
python3 scripts/zotero_tool.py search -q "python"
```

**在线模式:**
```bash
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"
python3 scripts/zotero_tool.py search -q "python"
```

## 安装

### pipx (推荐)
```bash
pipx install pyzotero
```

### pip (通用)
```bash
pip install --user pyzotero
export PATH="$HOME/.local/bin:$PATH"
```

📖 **完整安装指南:** [INSTALL.md](INSTALL.md)

## 前提条件

### 本地模式配置

**需要在 Zotero 7+ 中启用本地 API:**

1. 打开 Zotero 7 (或更新版本)
2. 进入 **编辑 > 首选项 > 高级** (macOS: **Zotero > 设置 > 高级**)
3. 勾选 **"允许此计算机上的其他应用程序与 Zotero 通信"**
4. 重启 Zotero

### 在线模式配置

**需要获取 API 密钥:**

1. 访问 https://www.zotero.org/settings/keys
2. 点击 "Create new private key"
3. 授予读取权限 (Read access to library and files)
4. 复制密钥并设置环境变量:
   ```bash
   export ZOTERO_USER_ID="your_user_id"
   export ZOTERO_API_KEY="your_key"
   ```

## 核心命令

| 命令 | 说明 |
|------|------|
| `python3 scripts/zotero_tool.py search -q "关键词"` | 搜索库 |
| `python3 scripts/zotero_tool.py search --fulltext` | 全文搜索 (包括 PDF) |
| `python3 scripts/zotero_tool.py search --collection ID` | 在特定集合中搜索 |
| `python3 scripts/zotero_tool.py listcollections` | 列出所有集合 |
| `python3 scripts/zotero_tool.py itemtypes` | 列出项目类型 |
| `python3 scripts/zotero_tool.py item KEY` | 获取单个项目详情 |
| `python3 scripts/zotero_tool.py add -t "标题"` | **添加单个项目** |
| `python3 scripts/zotero_tool.py add-from-json file.json` | **批量添加项目** |
| `python3 scripts/zotero_tool.py collection-create -n "名称"` | **创建新集合** |
| `python3 scripts/zotero_tool.py collection-rename KEY -n "新名"` | **重命名集合** |
| `python3 scripts/zotero_tool.py collection-delete KEY -y` | **删除集合** |
| `python3 scripts/zotero_tool.py collection-add-item ITEM -c COLL` | **添加项目到集合** |
| `python3 scripts/zotero_tool.py collection-remove-item ITEM -c COLL` | **从集合移除项目** |
| `python3 scripts/zotero_tool.py collection-list KEY` | **列出集合中的项目** |

## 使用示例

### 基本搜索
```bash
# 搜索标题和元数据
python3 scripts/zotero_tool.py search -q "machine learning"

# 短语搜索
python3 scripts/zotero_tool.py search -q "\"deep learning\""
```

### 全文搜索
```bash
# 在 PDF 和附件中搜索
python3 scripts/zotero_tool.py search -q "neural networks" --fulltext
```

### 高级过滤
```bash
# 按项目类型过滤
python3 scripts/zotero_tool.py search -q "methodology" --itemtype book

# 在特定集合中搜索
python3 scripts/zotero_tool.py search --collection ABC123 -q "test"

# 限制结果数量
python3 scripts/zotero_tool.py search -q "python" -l 10
```

### 获取项目详情
```bash
# 获取单个项目
python3 scripts/zotero_tool.py item ABC123XYZ
```

### 添加单个项目
```bash
# 添加期刊文章
python3 scripts/zotero_tool.py add -t "文章标题" -a "FirstName LastName" -p "期刊名" -d "2024"

# 添加带 DOI 和标签的文章
python3 scripts/zotero_tool.py add -t "AI 在医学中的应用" -a "张三" "李四" -p "中华医学杂志" -d "2024" --doi "10.xxxx/xxxxx" --tags AI 医学 machine-learning

# 添加带摘要和 URL 的文章
python3 scripts/zotero_tool.py add -t "Python 数据分析" -a "王五" -p "计算机学报" -d "2024" --url "https://example.com" --abstract "本文介绍了..." --tags python 数据分析
```

### 批量添加项目
```bash
# 从 JSON 文件批量添加
python3 scripts/zotero_tool.py add-from-json papers.json

# JSON 文件格式示例:
[
  {
    "itemType": "journalArticle",
    "title": "文章标题",
    "creators": [{"firstName": "First", "lastName": "Last", "creatorType": "author"}],
    "publicationTitle": "期刊名",
    "date": "2024",
    "DOI": "10.xxxx/xxxxx",
    "tags": [{"tag": "tag1", "type": 1}],
    "abstractNote": "摘要"
  }
]
```

### 集合管理
```bash
# 创建新集合
python3 scripts/zotero_tool.py collection-create -n "新集合名称"

# 创建子集合
python3 scripts/zotero_tool.py collection-create -n "子集合" -p PARENT_KEY

# 重命名集合
python3 scripts/zotero_tool.py collection-rename COLLECTION_KEY -n "新名称"

# 删除集合（需要确认）
python3 scripts/zotero_tool.py collection-delete COLLECTION_KEY
python3 scripts/zotero_tool.py collection-delete COLLECTION_KEY -y  # 跳过确认

# 添加项目到集合
python3 scripts/zotero_tool.py collection-add-item ITEM_KEY -c COLLECTION_KEY

# 从集合移除项目
python3 scripts/zotero_tool.py collection-remove-item ITEM_KEY -c COLLECTION_KEY

# 列出集合中的项目
python3 scripts/zotero_tool.py collection-list COLLECTION_KEY
python3 scripts/zotero_tool.py collection-list COLLECTION_KEY -l 50  # 显示 50 个
```

## 输出格式

### 人类可读格式 (默认)
```bash
python3 scripts/zotero_tool.py search -q "python"
```

### JSON 输出
```bash
# 输出 JSON 格式
python3 scripts/zotero_tool.py search -q "topic" --json

# 使用 jq 处理
python3 scripts/zotero_tool.py search -q "topic" --json | jq '.[].data.title'

# 保存到文件
python3 scripts/zotero_tool.py search -q "topic" --json > results.json
```

## 文档

| 文档 | 说明 |
|------|------|
| [QUICKSTART.md](QUICKSTART.md) | 5 分钟快速入门 |
| [INSTALL.md](INSTALL.md) | 详细安装指南 |
| [EXAMPLES.md](EXAMPLES.md) | 实用使用示例 |
| [README.md](README.md) | 项目概览 |

## 故障排除

**本地模式连接错误:**
```
确保 Zotero 正在运行
启用本地 API: 设置 > 高级 > "允许此计算机上的其他应用程序与 Zotero 通信"
重启 Zotero
```

**在线模式认证错误:**
```bash
# 检查环境变量是否正确设置
echo $ZOTERO_USER_ID
echo $ZOTERO_API_KEY

# 确认 ZOTERO_LOCAL 设置为 false
export ZOTERO_LOCAL="false"
```

**模块未找到错误:**
```bash
# 确保已安装 pyzotero
pipx install pyzotero
# 或
pip install --user pyzotero
```

**权限错误 (PEP 668 系统):**
```bash
pipx install pyzotero
```

📖 **详细故障排除:** [INSTALL.md](INSTALL.md)

## 快速参考

```bash
# 设置模式
export ZOTERO_LOCAL="true"   # 本地模式 (默认)
export ZOTERO_LOCAL="false"  # 在线模式

# 在线模式需要额外设置
export ZOTERO_USER_ID="your_id"
export ZOTERO_API_KEY="your_key"

# 搜索
python3 scripts/zotero_tool.py search -q "topic"
python3 scripts/zotero_tool.py search -q "topic" --fulltext
python3 scripts/zotero_tool.py search -q "topic" --json

# 列表
python3 scripts/zotero_tool.py listcollections
python3 scripts/zotero_tool.py itemtypes

# 获取项目
python3 scripts/zotero_tool.py item ITEM_KEY

# 过滤
python3 scripts/zotero_tool.py search -q "topic" --itemtype journalArticle
python3 scripts/zotero_tool.py search --collection ABC123 -q "topic"
```

---

**完整文档:**
- [QUICKSTART.md](QUICKSTART.md) - 快速入门
- [INSTALL.md](INSTALL.md) - 安装详情
- [EXAMPLES.md](EXAMPLES.md) - 使用示例
- [README.md](README.md) - 完整概览

## 脚本说明

本技能提供 Python 脚本 `scripts/zotero_tool.py`，通过 pyzotero 库与 Zotero 交互:

- **本地模式** (`ZOTERO_LOCAL="true"`): 直接连接到运行中的 Zotero 7+ 本地实例
- **在线模式** (`ZOTERO_LOCAL="false"`): 通过 Zotero Web API 访问您的在线库

所有功能与原版 pyzotero-cli 保持一致，但使用 Python 脚本方式调用，更灵活且易于集成到其他 Python 项目中。

## [Additional Markdown]

### CHANGELOG_v2.md

# Pyzotero CLI v2.0.0 更新说明

## 重大变更

本次更新将 pyzotero-cli 从纯 CLI 工具重写为 Python 脚本调用方式，提供更灵活的集成能力。

## 新特性

### 1. Python 脚本调用方式

**v1.x (旧版):**
```bash
pyzotero search -q "machine learning"
```

**v2.x (新版):**
```bash
python3 scripts/pyzotero.py search -q "machine learning"
```

### 2. 双模式支持

新增 `ZOTERO_LOCAL` 环境变量，支持在本地 API 和在线 API 之间切换:

#### 本地模式 (默认)
```bash
export ZOTERO_LOCAL="true"
python3 scripts/pyzotero.py search -q "topic"
```
- 直接连接本地运行的 Zotero 7+
- 无需 API 密钥
- 快速、离线可用

#### 在线模式
```bash
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"
python3 scripts/pyzotero.py search -q "topic"
```
- 通过 Zotero Web API 访问
- 支持远程访问
- 需要 API 密钥

### 3. 完整功能同步

所有原版 pyzotero-cli 的功能都已保留:

- ✅ 基本搜索
- ✅ 全文搜索 (包括 PDF)
- ✅ 按项目类型过滤
- ✅ 按集合过滤
- ✅ JSON 输出
- ✅ 列出集合
- ✅ 列出项目类型
- ✅ 获取项目详情

## 迁移指南

### 从 v1.x 升级到 v2.x

1. **更新技能**
   ```bash
   cd /root/.openclaw/workspace/skills/pyzotero-cli
   # 技能已自动更新
   ```

2. **修改命令调用方式**
   
   旧版:
   ```bash
   pyzotero search -q "topic"
   ```
   
   新版:
   ```bash
   python3 scripts/pyzotero.py search -q "topic"
   ```

3. **设置环境变量 (可选)**
   ```bash
   # 添加到 ~/.bashrc 或 ~/.zshrc
   export ZOTERO_LOCAL="true"
   ```

### 创建快捷方式 (可选)

如果您希望继续使用简短的命令，可以创建别名或包装脚本:

**方法一：Shell 别名**
```bash
# 添加到 ~/.bashrc 或 ~/.zshrc
alias pyzotero='python3 /root/.openclaw/workspace/skills/pyzotero-cli/scripts/pyzotero.py'
```

**方法二：包装脚本**
```bash
#!/bin/bash
python3 /root/.openclaw/workspace/skills/pyzotero-cli/scripts/pyzotero.py "$@"
```

保存为 `/usr/local/bin/pyzotero` 并添加执行权限:
```bash
chmod +x /usr/local/bin/pyzotero
```

## 文件结构变更

### v1.x
```
pyzotero-cli/
├── SKILL.md
├── README.md
├── QUICKSTART.md
├── INSTALL.md
└── EXAMPLES.md
```

### v2.x
```
pyzotero-cli/
├── SKILL.md               (已更新)
├── README.md
├── QUICKSTART.md          (已更新)
├── INSTALL.md
├── EXAMPLES.md
├── _meta.json             (版本更新为 2.0.0)
└── scripts/               (新增)
    ├── pyzotero.py        (新增 - 主脚本)
    └── examples.py        (新增 - 示例脚本)
```

## 环境变量参考

| 变量名 | 必需性 | 默认值 | 说明 |
|--------|--------|--------|------|
| `ZOTERO_LOCAL` | 否 | `"true"` | `"true"`=本地模式，`"false"`=在线模式 |
| `ZOTERO_USER_ID` | 在线模式必需 | - | Zotero 用户 ID |
| `ZOTERO_API_KEY` | 在线模式必需 | - | Zotero API 密钥 |

## 兼容性

- **Python 版本:** Python 3.6+
- **pyzotero 库版本:** 最新版本
- **Zotero 版本:** 
  - 本地模式：Zotero 7+
  - 在线模式：任意版本 (通过 Web API)

## 已知问题

无已知问题。

## 后续计划

- [ ] 添加批量操作支持
- [ ] 支持写入操作 (创建、修改、删除项目)
- [ ] 添加同步功能
- [ ] 支持附件管理
- [ ] 添加注释和高亮管理

## 反馈与支持

如有问题或建议，请在 OpenClaw 社区反馈。

---

**发布日期:** 2026-02-23  
**版本:** 2.0.0  
**破坏性变更:** 是 (命令调用方式变更)

### EXAMPLES.md

# Pyzotero CLI 使用示例

实用的 Python 脚本使用示例和工作流。

## 目录

1. [基本搜索示例](#基本搜索示例)
2. [高级搜索技巧](#高级搜索技巧)
3. [集合管理](#集合管理)
4. [JSON 输出处理](#json 输出处理)
5. [日常工作流](#日常工作流)
6. [自动化脚本](#自动化脚本)

---

## 基本搜索示例

### 示例 1: 简单关键词搜索

```bash
python3 scripts/zotero_tool.py search -q "machine learning"
```

**输出:**
```
✓ 已连接到本地 Zotero
找到 5 个项目:

1. [journalArticle] Machine Learning: A Probabilistic Perspective
   作者：Kevin P. Murphy
   年份：2012
   标签：machine-learning, probabilistic
   链接：https://www.zotero.org/user/items/ABC123

2. [book] Pattern Recognition and Machine Learning
   作者：Christopher M. Bishop
   年份：2006
   标签：pattern-recognition, machine-learning
   链接：https://www.zotero.org/user/items/DEF456
```

---

### 示例 2: 短语搜索

```bash
python3 scripts/zotero_tool.py search -q "\"deep learning\""
```

搜索精确匹配的短语。

---

### 示例 3: 限制结果数量

```bash
python3 scripts/zotero_tool.py search -q "python" -l 10
```

只显示前 10 个结果。

---

## 高级搜索技巧

### 示例 4: 全文搜索 (包括 PDF)

```bash
python3 scripts/zotero_tool.py search -q "neural networks" --fulltext
```

搜索标题、摘要以及 PDF 附件的全文内容。

---

### 示例 5: 按项目类型过滤

```bash
# 只搜索期刊文章
python3 scripts/zotero_tool.py search -q "machine learning" --itemtype journalArticle

# 只搜索书籍
python3 scripts/zotero_tool.py search -q "python" --itemtype book

# 只搜索会议论文
python3 scripts/zotero_tool.py search -q "deep learning" --itemtype conferencePaper
```

---

### 示例 6: 在特定集合中搜索

```bash
# 首先获取集合 ID
python3 scripts/zotero_tool.py listcollections

# 然后在特定集合中搜索
python3 scripts/zotero_tool.py search --collection ABC123 -q "test"
```

---

### 示例 7: 组合过滤

```bash
# 在特定集合中搜索特定期刊文章
python3 scripts/zotero_tool.py search \
  --collection ABC123 \
  -q "neural networks" \
  --itemtype journalArticle \
  -l 20
```

---

## 集合管理

### 示例 8: 列出所有集合

```bash
python3 scripts/zotero_tool.py listcollections
```

**输出:**
```
✓ 已连接到本地 Zotero
共有 5 个集合:

1. 📁 机器学习
   密钥：ABC123

2. 📁 深度学习
   密钥：DEF456

3. 📁 自然语言处理
   密钥：GHI789
```

---

### 示例 9: JSON 格式输出集合

```bash
python3 scripts/zotero_tool.py listcollections --json
```

---

## JSON 输出处理

### 示例 10: 基本 JSON 输出

```bash
python3 scripts/zotero_tool.py search -q "python" --json
```

---

### 示例 11: 使用 jq 提取标题

```bash
python3 scripts/zotero_tool.py search -q "machine learning" --json | jq '.[].data.title'
```

**输出:**
```
"Machine Learning: A Probabilistic Perspective"
"Pattern Recognition and Machine Learning"
```

---

### 示例 12: 统计结果数量

```bash
python3 scripts/zotero_tool.py search -q "python" --json | jq 'length'
```

**输出:**
```
15
```

---

### 示例 13: 提取作者信息

```bash
python3 scripts/zotero_tool.py search -q "deep learning" --json | \
  jq '.[].data.creators[] | select(.creatorType == "author") | .lastName'
```

---

### 示例 14: 导出到文件

```bash
# 导出为 JSON
python3 scripts/zotero_tool.py search -q "machine learning" --json > results.json

# 导出为文本
python3 scripts/zotero_tool.py search -q "machine learning" > results.txt
```

---

### 示例 15: 生成引用列表

```bash
python3 scripts/zotero_tool.py search -q "machine learning" --json | jq -r '
  .[] | 
  "\(.data.creators[0].lastName // "Unknown") (\(.data.date[:4] // "n.d.")). \(.data.title). \(.data.publicationTitle // "")"
'
```

**输出:**
```
Murphy (2012). Machine Learning: A Probabilistic Perspective. MIT Press
Bishop (2006). Pattern Recognition and Machine Learning. Springer
```

---

## 日常工作流

### 示例 16: 每日文献回顾

```bash
#!/bin/bash
# daily_review.sh

echo "=== 每日文献回顾 ==="
echo "日期：$(date +%Y-%m-%d)"
echo ""

# 搜索最近添加的机器学习文献
echo "📚 机器学习新文献:"
python3 scripts/zotero_tool.py search -q "machine learning" -l 5

echo ""
echo "📚 深度学习新文献:"
python3 scripts/zotero_tool.py search -q "deep learning" -l 5

echo ""
echo "=== 回顾完成 ==="
```

使用方法:
```bash
chmod +x daily_review.sh
./daily_review.sh
```

---

### 示例 17: 按主题整理文献

```bash
#!/bin/bash
# organize_by_topic.sh

topics=("machine learning" "deep learning" "natural language processing" "computer vision")

for topic in "${topics[@]}"; do
  echo "================================"
  echo "主题：$topic"
  echo "================================"
  
  python3 scripts/zotero_tool.py search -q "$topic" --itemtype journalArticle -l 10
  
  echo ""
done
```

---

### 示例 18: 生成阅读清单

```bash
#!/bin/bash
# reading_list.sh

echo "# 阅读清单"
echo "生成时间：$(date)"
echo ""

# 搜索关键主题的文献
python3 scripts/zotero_tool.py search -q "attention mechanism" --json | jq -r '
  .[] | 
  "- [ ] \(.data.title) (\(.data.date[:4] // "n.d."))"
'
```

---

## 自动化脚本

### 示例 19: Python 自动化脚本

```python
#!/usr/bin/env python3
"""
自动搜索并导出文献
"""

import subprocess
import json

def search_zotero(query, limit=10):
    """搜索 Zotero 并返回结果"""
    cmd = [
        'python3', 'scripts/zotero_tool.py',
        'search', '-q', query,
        '--json', '-l', str(limit)
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        return json.loads(result.stdout)
    else:
        print(f"错误：{result.stderr}")
        return []

def main():
    topics = ["machine learning", "deep learning", "neural networks"]
    
    for topic in topics:
        print(f"\n搜索：{topic}")
        items = search_zotero(topic, limit=5)
        
        for i, item in enumerate(items, 1):
            title = item['data'].get('title', 'N/A')
            print(f"  {i}. {title}")

if __name__ == '__main__':
    main()
```

---

### 示例 20: 定期检查新文献

```python
#!/usr/bin/env python3
"""
定期检查特定主题的新文献
"""

import subprocess
import json
import time
from datetime import datetime

def check_new_items(topic, last_check):
    """检查自上次以来的新文献"""
    cmd = [
        'python3', 'scripts/zotero_tool.py',
        'search', '-q', topic,
        '--json', '-l', '100'
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        items = json.loads(result.stdout)
        # 过滤新文献 (简化示例，实际需要比较日期)
        return items[:10]
    return []

def main():
    topics = ["transformer", "attention mechanism"]
    
    while True:
        for topic in topics:
            print(f"\n检查新文献：{topic}")
            items = check_new_items(topic, None)
            
            if items:
                print(f"找到 {len(items)} 篇新文献")
                for item in items[:3]:
                    print(f"  - {item['data'].get('title', 'N/A')}")
            else:
                print("  暂无新文献")
        
        # 每小时检查一次
        time.sleep(3600)

if __name__ == '__main__':
    main()
```

---

## 在线模式示例

### 示例 21: 使用在线 API

```bash
# 设置环境变量
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"

# 搜索
python3 scripts/zotero_tool.py search -q "machine learning"
```

---

### 示例 22: 切换模式

```bash
# 本地模式
export ZOTERO_LOCAL="true"
python3 scripts/zotero_tool.py listcollections

# 在线模式
export ZOTERO_LOCAL="false"
python3 scripts/zotero_tool.py listcollections
```

---

## 故障排除示例

### 示例 23: 调试连接问题

```bash
# 测试本地连接
export ZOTERO_LOCAL="true"
python3 scripts/zotero_tool.py listcollections

# 测试在线连接
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_id"
export ZOTERO_API_KEY="your_key"
python3 scripts/zotero_tool.py listcollections

# 检查环境变量
echo "ZOTERO_LOCAL=$ZOTERO_LOCAL"
echo "ZOTERO_USER_ID=$ZOTERO_USER_ID"
```

---

## 更多资源

- 📖 [QUICKSTART.md](QUICKSTART.md) - 快速入门
- 📚 [INSTALL.md](INSTALL.md) - 安装指南
- 🔧 [SKILL.md](SKILL.md) - 完整命令参考
- 📝 [CHANGELOG_v2.md](CHANGELOG_v2.md) - v2.0.0 更新说明

---

**提示:** 将这些示例脚本保存到 `~/.bin/` 目录并添加到 PATH，方便日常使用！

### INSTALL.md

# Pyzotero CLI Installation Guide

使用 Python 脚本方式调用 pyzotero 库的详细安装指南。

## 目录

1. [前提条件](#前提条件)
2. [安装方法](#安装方法)
3. [平台特定说明](#平台特定说明)
4. [配置访问模式](#配置访问模式)
5. [故障排除](#故障排除)
6. [卸载](#卸载)

---

## 前提条件

### 必需软件

- **Python 3.7+** - 用于运行 pyzotero 脚本
- **pip** 或 **pipx** - 用于安装包
- **Zotero 7+** - 用于本地 API 访问 (本地模式需要)

### 检查系统

检查 Python 3 是否已安装:
```bash
python3 --version
```

检查 pip 是否已安装:
```bash
pip3 --version
```

检查 pipx 是否已安装:
```bash
pipx --version
```

---

## 安装方法

### 方法一：pipx (推荐)

pipx 在隔离的虚拟环境中安装 Python 包。

#### 为什么推荐 pipx?

- **PEP 668 兼容**: 防止与系统 Python 包冲突
- **隔离环境**: 每个应用有自己的虚拟环境
- **干净卸载**: 易于移除，无副作用
- **安全性**: 减少系统级包冲突风险

#### 安装步骤

**1. 安装 pipx**

**Debian/Ubuntu:**
```bash
sudo apt update
sudo apt install pipx -y
pipx ensurepath
```

**Arch Linux:**
```bash
sudo pacman -S pipx
pipx ensurepath
```

**Fedora:**
```bash
sudo dnf install pipx
pipx ensurepath
```

**macOS (Homebrew):**
```bash
brew install pipx
pipx ensurepath
```

**2. 安装 pyzotero**
```bash
pipx install pyzotero
```

**3. 验证安装**
```bash
python3 -c "from pyzotero import zotero; print('pyzotero 已安装')"
```

---

### 方法二：pip (通用)

#### 系统级安装 (需要 sudo)
```bash
sudo pip install pyzotero
```

#### 用户级安装 (推荐)
```bash
pip install --user pyzotero
export PATH="$HOME/.local/bin:$PATH"
```

将 PATH 导出添加到 `~/.bashrc` 或 `~/.zshrc`:
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

---

### 方法三：虚拟环境

适合开发或测试:

```bash
# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装 pyzotero
pip install pyzotero

# 验证
python3 -c "from pyzotero import zotero; print('OK')"
```

---

## 平台特定说明

### Debian 11+ / Ubuntu 23.04+ (PEP 668 系统)

这些系统实施了 PEP 668，禁止使用系统 pip 安装包。

**推荐方案:**
```bash
pipx install pyzotero
```

**备选方案:**
```bash
pip install --user pyzotero
export PATH="$HOME/.local/bin:$PATH"
```

### Arch Linux

```bash
# 使用 pipx (推荐)
pipx install pyzotero

# 或使用 pip
pip install --user pyzotero
```

### Fedora 34+

```bash
# 安装 pipx
sudo dnf install pipx
pipx ensurepath

# 安装 pyzotero
pipx install pyzotero
```

### macOS

```bash
# 使用 Homebrew 安装 pipx
brew install pipx
pipx ensurepath

# 安装 pyzotero
pipx install pyzotero
```

### Windows

```bash
# 使用 pip
pip install pyzotero

# 或下载 Zotero 桌面版后使用内置 Python
```

---

## 配置访问模式

### 模式一：本地模式 (默认，推荐)

适用于本地有 Zotero 7+ 安装的情况。

**配置步骤:**

1. **打开 Zotero 7+**

2. **启用本地 API:**
   - Windows/Linux: 编辑 > 首选项 > 高级
   - macOS: Zotero > 设置 > 高级

3. **勾选:** "允许此计算机上的其他应用程序与 Zotero 通信"

4. **重启 Zotero**

5. **设置环境变量 (可选，默认为 true):**
   ```bash
   export ZOTERO_LOCAL="true"
   ```

6. **测试连接:**
   ```bash
   cd /root/.openclaw/workspace/skills/pyzotero-cli
   python3 scripts/zotero_tool.py listcollections
   ```

**输出示例:**
```
✓ 已连接到本地 Zotero
共有 5 个集合:

1. 📁 未命名集合
   密钥：ABC123
```

---

### 模式二：在线模式

适用于远程访问或无 Zotero 安装的服务器。

**配置步骤:**

1. **获取 API 密钥:**
   - 访问 https://www.zotero.org/settings/keys
   - 点击 "Create new private key"
   - 授予读取权限 (Read access to library and files)
   - 复制密钥

2. **获取用户 ID:**
   - 访问 https://www.zotero.org/settings/keys
   - 在 "Your userID for use in API calls" 处找到

3. **设置环境变量:**
   ```bash
   export ZOTERO_LOCAL="false"
   export ZOTERO_USER_ID="your_user_id"
   export ZOTERO_API_KEY="your_api_key"
   ```

4. **永久设置 (可选):**
   ```bash
   echo 'export ZOTERO_LOCAL="false"' >> ~/.bashrc
   echo 'export ZOTERO_USER_ID="your_user_id"' >> ~/.bashrc
   echo 'export ZOTERO_API_KEY="your_api_key"' >> ~/.bashrc
   source ~/.bashrc
   ```

5. **测试连接:**
   ```bash
   python3 scripts/zotero_tool.py listcollections
   ```

---

## 故障排除

### 问题 1: 无法连接到本地 Zotero

**错误信息:**
```
✗ 无法连接到本地 Zotero: ...
```

**解决方案:**

1. 确保 Zotero 正在运行
2. 检查是否启用本地 API:
   - 设置 > 高级 > "允许此计算机上的其他应用程序与 Zotero 通信"
3. 重启 Zotero
4. 确认使用的是 Zotero 7 或更新版本

---

### 问题 2: 模块未找到

**错误信息:**
```
ModuleNotFoundError: No module named 'pyzotero'
```

**解决方案:**

```bash
# 使用 pipx 安装
pipx install pyzotero

# 或使用 pip
pip install --user pyzotero
```

---

### 问题 3: 权限错误 (PEP 668)

**错误信息:**
```
error: externally-managed-environment
```

**解决方案:**

使用 pipx 或 --user 标志:

```bash
# 推荐
pipx install pyzotero

# 备选
pip install --user pyzotero
```

---

### 问题 4: 在线模式认证失败

**错误信息:**
```
✗ 无法连接到 Zotero 在线 API: ...
```

**解决方案:**

1. 检查环境变量是否正确设置:
   ```bash
   echo $ZOTERO_LOCAL
   echo $ZOTERO_USER_ID
   echo $ZOTERO_API_KEY
   ```

2. 确认 API 密钥有效:
   - 访问 https://www.zotero.org/settings/keys
   - 检查密钥是否已过期或被撤销

3. 确认用户 ID 正确:
   - 用户 ID 是数字，不是用户名

---

### 问题 5: 命令执行无输出

**可能原因:**

1. Zotero 库为空
2. 搜索关键词无匹配结果

**解决方案:**

```bash
# 检查是否有项目
python3 scripts/zotero_tool.py listcollections

# 使用更宽泛的搜索词
python3 scripts/zotero_tool.py search -q "test" -l 5
```

---

## 卸载

### 使用 pipx 安装
```bash
pipx uninstall pyzotero
```

### 使用 pip 安装
```bash
pip uninstall pyzotero
```

### 删除技能 (可选)
```bash
rm -rf /root/.openclaw/workspace/skills/pyzotero-cli
```

---

## 验证安装

运行以下命令验证安装是否成功:

```bash
# 检查 pyzotero 库
python3 -c "from pyzotero import zotero; print('✓ pyzotero 库已安装')"

# 检查脚本
cd /root/.openclaw/workspace/skills/pyzotero-cli
python3 scripts/zotero_tool.py --help

# 测试连接 (本地模式)
python3 scripts/zotero_tool.py listcollections
```

---

## 下一步

安装完成后:

1. 📖 阅读 [QUICKSTART.md](QUICKSTART.md) 快速开始
2. 💡 查看 [EXAMPLES.md](EXAMPLES.md) 了解使用示例
3. 📚 参考 [SKILL.md](SKILL.md) 获取完整命令参考
4. 🔧 查看 [CHANGELOG_v2.md](CHANGELOG_v2.md) 了解 v2.0.0 更新内容

---

**更新日期:** 2026-02-23  
**版本:** 2.0.0

### OPENCLAW_USAGE.md

# 在 OpenClaw 中使用 Pyzotero CLI

本文档说明如何在 OpenClaw 会话中使用 pyzotero-cli 技能。

## 快速使用

### 1. 确保已安装 pyzotero 库

```bash
pipx install pyzotero
```

### 2. 配置环境变量 (可选)

在 OpenClaw 会话中设置:

```bash
export ZOTERO_LOCAL="true"  # 本地模式 (默认)
```

或在线模式:

```bash
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"
```

### 3. 在 OpenClaw 中使用

**搜索文献:**
```
/python3 /root/.openclaw/workspace/skills/pyzotero-cli/scripts/zotero_tool.py search -q "machine learning"
```

**列出集合:**
```
/python3 /root/.openclaw/workspace/skills/pyzotero-cli/scripts/zotero_tool.py listcollections
```

## 在 OpenClaw 技能中使用

您可以在其他 OpenClaw 技能或脚本中调用 pyzotero:

```python
import subprocess

def search_zotero(query):
    cmd = [
        'python3',
        '/root/.openclaw/workspace/skills/pyzotero-cli/scripts/zotero_tool.py',
        'search', '-q', query,
        '-l', '10'
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout
```

## 每日文献推送示例

创建一个定时任务脚本:

```python
#!/usr/bin/env python3
"""
每日眼科学文献推送 (示例)
"""

import subprocess
import json

def get_literature(topic, limit=10):
    """获取指定主题的文献"""
    cmd = [
        'python3',
        '/root/.openclaw/workspace/skills/pyzotero-cli/scripts/zotero_tool.py',
        'search', '-q', topic,
        '--json', '-l', str(limit)
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        return json.loads(result.stdout)
    return []

def format_literature(items):
    """格式化文献列表"""
    text = f"📚 找到 {len(items)} 篇文献:\n\n"
    
    for i, item in enumerate(items, 1):
        data = item.get('data', {})
        title = data.get('title', '无标题')
        authors = []
        
        for c in data.get('creators', [])[:2]:
            if c.get('lastName'):
                authors.append(c['lastName'])
        
        year = data.get('date', '')[:4] if data.get('date') else 'n.d.'
        
        text += f"{i}. **{title}**\n"
        if authors:
            text += f"   作者：{', '.join(authors)}\n"
        text += f"   年份：{year}\n\n"
    
    return text

if __name__ == '__main__':
    # 搜索眼科学文献
    items = get_literature('ophthalmology', limit=10)
    text = format_literature(items)
    print(text)
```

## 注意事项

1. **本地模式**: 确保 Zotero 7+ 正在运行并启用本地 API
2. **在线模式**: 确保 API 密钥有效且有读取权限
3. **路径**: 使用绝对路径 `/root/.openclaw/workspace/skills/pyzotero-cli/scripts/zotero_tool.py`
4. **Python**: 确保 Python 3 已安装并可访问

## 相关文档

- [SKILL.md](SKILL.md) - 完整技能文档
- [QUICKSTART.md](QUICKSTART.md) - 快速入门
- [EXAMPLES.md](EXAMPLES.md) - 使用示例
- [INSTALL.md](INSTALL.md) - 安装指南

### QUICKSTART.md

# Pyzotero CLI 快速入门

5 分钟快速开始使用 Python 脚本管理您的 Zotero 库。

## 1. 安装 pyzotero 库 (2 分钟)

### 推荐方式 (pipx)
```bash
pipx install pyzotero
```

### 备选方式 (pip)
```bash
pip install --user pyzotero
export PATH="$HOME/.local/bin:$PATH"
```

## 2. 配置访问模式 (1 分钟)

### 模式一：本地模式 (推荐)

**适用场景:** Zotero 7+ 已安装在本地，需要快速访问

**配置步骤:**
1. 打开 Zotero 7 (或更新版本)
2. 进入 **编辑 > 首选项 > 高级**
3. 勾选 **"允许此计算机上的其他应用程序与 Zotero 通信"**
4. 重启 Zotero

**验证配置:**
```bash
export ZOTERO_LOCAL="true"
python3 scripts/zotero_tool.py listcollections
```

### 模式二：在线模式

**适用场景:** 需要远程访问 Zotero 库，或在无 Zotero 安装的服务器上运行

**配置步骤:**
1. 访问 https://www.zotero.org/settings/keys
2. 点击 "Create new private key"
3. 授予读取权限
4. 复制密钥并设置环境变量:

```bash
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"
```

**验证配置:**
```bash
python3 scripts/zotero_tool.py listcollections
```

## 3. 基本命令 (2 分钟)

### 搜索文献
```bash
# 基本搜索
python3 scripts/zotero_tool.py search -q "machine learning"

# 全文搜索 (包括 PDF 内容)
python3 scripts/zotero_tool.py search -q "neural networks" --fulltext

# 按类型过滤
python3 scripts/zotero_tool.py search -q "python" --itemtype journalArticle

# 限制结果数量
python3 scripts/zotero_tool.py search -q "deep learning" -l 10
```

### 浏览集合
```bash
# 列出所有集合
python3 scripts/zotero_tool.py listcollections
```

### 查看项目类型
```bash
# 列出所有项目类型
python3 scripts/zotero_tool.py itemtypes
```

### 获取项目详情
```bash
# 获取单个项目 (需要项目密钥)
python3 scripts/zotero_tool.py item ABC123XYZ
```

## 4. 输出格式

### 人类可读格式 (默认)
```bash
python3 scripts/zotero_tool.py search -q "python"
```

输出示例:
```
找到 3 个项目:

1. [journalArticle] Python Machine Learning
   作者：Sebastian Raschka
   年份：2015
   标签：machine-learning, python
   链接：https://www.zotero.org/user/items/ABC123
```

### JSON 格式
```bash
python3 scripts/zotero_tool.py search -q "python" --json
```

使用 jq 处理:
```bash
# 提取标题
python3 scripts/zotero_tool.py search -q "python" --json | jq '.[].data.title'

# 统计数量
python3 scripts/zotero_tool.py search -q "python" --json | jq 'length'

# 保存到文件
python3 scripts/zotero_tool.py search -q "python" --json > results.json
```

## 5. 常用工作流

### 每日文献回顾
```bash
# 搜索最近添加的机器学习文献
python3 scripts/zotero_tool.py search -q "machine learning" -l 20

# 导出为 JSON 进行进一步处理
python3 scripts/zotero_tool.py search -q "machine learning" --json > daily_review.json
```

### 按主题整理
```bash
# 搜索特定主题的期刊文章
python3 scripts/zotero_tool.py search -q "deep learning" --itemtype journalArticle

# 搜索特定集合中的内容
python3 scripts/zotero_tool.py search --collection ABC123 -q "test"
```

### 快速获取引用信息
```bash
# 获取特定项目的详细信息
python3 scripts/zotero_tool.py item ITEM_KEY

# 获取 JSON 格式用于引用管理
python3 scripts/zotero_tool.py item ITEM_KEY --json
```

## 6. 故障排除

### 本地模式连接失败
```
问题：无法连接到本地 Zotero

解决方案:
1. 确保 Zotero 正在运行
2. 检查是否启用本地 API: 
   设置 > 高级 > "允许此计算机上的其他应用程序与 Zotero 通信"
3. 重启 Zotero
```

### 在线模式认证失败
```
问题：API 认证错误

解决方案:
1. 检查 ZOTERO_USER_ID 是否正确
2. 检查 ZOTERO_API_KEY 是否有效
3. 确认 ZOTERO_LOCAL="false"
```

### 模块未找到
```
问题：ModuleNotFoundError: No module named 'pyzotero'

解决方案:
pipx install pyzotero
# 或
pip install --user pyzotero
```

## 7. 下一步

- 📖 阅读 [INSTALL.md](INSTALL.md) 了解详细安装指南
- 💡 查看 [EXAMPLES.md](EXAMPLES.md) 获取更多使用示例
- 📚 参考 [README.md](README.md) 了解完整功能
- 🔧 查看 [SKILL.md](SKILL.md) 获取完整命令参考

## 命令速查表

```bash
# 环境设置
export ZOTERO_LOCAL="true"                    # 本地模式
export ZOTERO_LOCAL="false"                   # 在线模式
export ZOTERO_USER_ID="your_id"              # 在线模式用户 ID
export ZOTERO_API_KEY="your_key"             # 在线模式 API 密钥

# 搜索
python3 scripts/zotero_tool.py search -q "关键词"
python3 scripts/zotero_tool.py search -q "关键词" --fulltext
python3 scripts/zotero_tool.py search -q "关键词" --itemtype journalArticle
python3 scripts/zotero_tool.py search -q "关键词" --json

# 浏览
python3 scripts/zotero_tool.py listcollections
python3 scripts/zotero_tool.py itemtypes

# 获取详情
python3 scripts/zotero_tool.py item ITEM_KEY
```

---

**提示:** 将常用命令添加到您的 `~/.bashrc` 或 `~/.zshrc` 中以便快速访问！

### README.md

# Pyzotero CLI Skill for OpenClaw

使用 Python 脚本调用 pyzotero 库，支持本地 Zotero API 和在线 Web API 两种模式。

## 📦 包含内容

### 核心文档
- **[SKILL.md](SKILL.md)** - 完整技能文档，包含功能、安装和命令参考
- **[INSTALL.md](INSTALL.md)** - 详细安装指南，支持 PEP 668/pipx
- **[QUICKSTART.md](QUICKSTART.md)** - 5 分钟快速入门
- **[EXAMPLES.md](EXAMPLES.md)** - 实用命令行示例和工作流
- **[CHANGELOG_v2.md](CHANGELOG_v2.md)** - v2.0.0 更新说明
- **[README.md](README.md)** - 本文件 - 项目概览

### Python 脚本
- **scripts/zotero_tool.py** - 主脚本，提供完整的 Zotero 库管理功能
- **scripts/examples.py** - 示例脚本，展示各种使用场景

## 🚀 快速开始

### 1. 安装 pyzotero 库

**使用 pipx (推荐):**
```bash
pipx install pyzotero
```

**使用 pip:**
```bash
pip install --user pyzotero
export PATH="$HOME/.local/bin:$PATH"
```

### 2. 配置访问模式

**本地模式 (默认，推荐):**
```bash
export ZOTERO_LOCAL="true"
# 确保 Zotero 7+ 正在运行，并在 设置 > 高级 中启用本地 API
```

**在线模式:**
```bash
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"
```

### 3. 基本使用

```bash
cd /root/.openclaw/workspace/skills/pyzotero-cli

# 列出所有集合
python3 scripts/zotero_tool.py listcollections

# 搜索文献
python3 scripts/zotero_tool.py search -q "machine learning"

# 全文搜索 (包括 PDF)
python3 scripts/zotero_tool.py search -q "neural networks" --fulltext

# 获取项目详情
python3 scripts/zotero_tool.py item ABC123XYZ
```

## 🎯 核心功能

### 搜索功能
- ✅ 基本关键词搜索
- ✅ 全文搜索 (包括 PDF 附件)
- ✅ 按项目类型过滤 (期刊文章、书籍、会议论文等)
- ✅ 按集合过滤
- ✅ 限制结果数量
- ✅ JSON 输出格式

### 浏览功能
- ✅ 列出所有集合
- ✅ 列出项目类型
- ✅ 获取单个项目详情

### 访问模式
- ✅ **本地模式**: 直接连接本地 Zotero 7+，快速、离线可用
- ✅ **在线模式**: 通过 Zotero Web API 远程访问

### 输出格式
- ✅ 人类可读格式 (默认)
- ✅ JSON 格式 (用于自动化处理)

## 🌟 v2.0.0 新特性

### 1. Python 脚本调用方式

从 CLI 工具改为 Python 脚本，更灵活且易于集成:

**v1.x (旧版):**
```bash
pyzotero search -q "topic"
```

**v2.x (新版):**
```bash
python3 scripts/zotero_tool.py search -q "topic"
```

### 2. 双模式支持

新增 `ZOTERO_LOCAL` 环境变量，支持本地和在线 API 切换:

```bash
# 本地模式 (默认)
export ZOTERO_LOCAL="true"

# 在线模式
export ZOTERO_LOCAL="false"
export ZOTERO_USER_ID="your_user_id"
export ZOTERO_API_KEY="your_api_key"
```

### 3. 完整功能同步

所有原版 pyzotero-cli 功能都已保留并改进。

## 📊 使用场景

### 场景 1: 每日文献回顾
```bash
python3 scripts/zotero_tool.py search -q "machine learning" -l 10
```

### 场景 2: 按主题整理文献
```bash
python3 scripts/zotero_tool.py search -q "deep learning" --itemtype journalArticle
```

### 场景 3: 导出文献数据
```bash
python3 scripts/zotero_tool.py search -q "python" --json > results.json
```

### 场景 4: 自动化工作流
```python
# 在 Python 脚本中调用
import subprocess
subprocess.run(['python3', 'scripts/zotero_tool.py', 'search', '-q', 'topic'])
```

## 🔧 环境变量

| 变量名 | 必需性 | 默认值 | 说明 |
|--------|--------|--------|------|
| `ZOTERO_LOCAL` | 否 | `"true"` | `"true"`=本地模式，`"false"`=在线模式 |
| `ZOTERO_USER_ID` | 在线模式必需 | - | Zotero 用户 ID |
| `ZOTERO_API_KEY` | 在线模式必需 | - | Zotero API 密钥 |

## 📚 文档结构

### 入门文档
- **[QUICKSTART.md](QUICKSTART.md)** - 5 分钟快速开始
- **[INSTALL.md](INSTALL.md)** - 详细安装和配置指南

### 参考文档
- **[SKILL.md](SKILL.md)** - 完整技能和命令参考
- **[EXAMPLES.md](EXAMPLES.md)** - 实用示例和工作流

### 其他
- **[CHANGELOG_v2.md](CHANGELOG_v2.md)** - v2.0.0 更新说明
- **[README.md](README.md)** - 项目概览 (本文件)

## 🛠️ 故障排除

### 本地模式连接失败
```
解决方案:
1. 确保 Zotero 正在运行
2. 启用本地 API: 设置 > 高级 > "允许此计算机上的其他应用程序与 Zotero 通信"
3. 重启 Zotero
```

### 模块未找到
```bash
pipx install pyzotero
# 或
pip install --user pyzotero
```

### 在线模式认证失败
```bash
# 检查环境变量
echo $ZOTERO_LOCAL
echo $ZOTERO_USER_ID
echo $ZOTERO_API_KEY

# 确认设置为在线模式
export ZOTERO_LOCAL="false"
```

## 📖 完整文档

| 文档 | 说明 |
|------|------|
| [QUICKSTART.md](QUICKSTART.md) | 5 分钟快速入门 |
| [INSTALL.md](INSTALL.md) | 详细安装指南 |
| [SKILL.md](SKILL.md) | 完整技能和命令参考 |
| [EXAMPLES.md](EXAMPLES.md) | 实用示例和工作流 |
| [CHANGELOG_v2.md](CHANGELOG_v2.md) | v2.0.0 更新说明 |

## 🎓 学习路径

1. **快速开始** → 阅读 [QUICKSTART.md](QUICKSTART.md)
2. **安装配置** → 参考 [INSTALL.md](INSTALL.md)
3. **基本使用** → 查看 [SKILL.md](SKILL.md) 的核心命令
4. **高级用法** → 学习 [EXAMPLES.md](EXAMPLES.md) 的工作流
5. **深入了解** → 阅读 [CHANGELOG_v2.md](CHANGELOG_v2.md) 了解更新详情

## 💡 提示

- 将常用命令添加到 `~/.bashrc` 或 `~/.zshrc` 中
- 使用 JSON 输出配合 `jq` 进行数据处理
- 本地模式更快且无需 API 密钥 (推荐)
- 在线模式适合远程访问和服务器部署

---

**版本:** 2.0.0  
**更新日期:** 2026-02-23  
**许可:** 同 pyzotero 库许可

**上游项目:** https://github.com/urschrei/pyzotero


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "killgfat",
  "slug": "pyzotero",
  "displayName": "Pyzotero",
  "latest": {
    "version": "2.2.0",
    "publishedAt": 1772151019543,
    "commit": "https://github.com/openclaw/skills/commit/4f1889ba8b4fb1e5753201484405e3d25ba3826b"
  },
  "history": [
    {
      "version": "2.0.1",
      "publishedAt": 1771854921486,
      "commit": "https://github.com/openclaw/skills/commit/e9519911c4bbd60e4122fb3d10f7b17235bff783"
    },
    {
      "version": "0.2.0",
      "publishedAt": 1770611117084,
      "commit": "https://github.com/openclaw/skills/commit/be0fdfda69e57f0341fe3c95c8853f70d6e48a0e"
    }
  ]
}
```

### scripts/examples.py

```python
#!/usr/bin/env python3
"""
PyZotero 使用示例脚本

演示如何使用 pyzotero.py 脚本的各种功能
"""

import subprocess
import os
import json

# 设置环境变量 (根据需要修改)
# os.environ['ZOTERO_LOCAL'] = 'true'  # 本地模式
# os.environ['ZOTERO_LOCAL'] = 'false'  # 在线模式
# os.environ['ZOTERO_USER_ID'] = 'your_user_id'
# os.environ['ZOTERO_API_KEY'] = 'your_api_key'

SCRIPT_PATH = os.path.join(os.path.dirname(__file__), 'pyzotero.py')


def run_command(args):
    """运行 pyzotero.py 命令"""
    cmd = ['python3', SCRIPT_PATH] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout, result.stderr, result.returncode


def example_basic_search():
    """示例 1: 基本搜索"""
    print("=" * 60)
    print("示例 1: 基本搜索")
    print("=" * 60)
    
    stdout, stderr, code = run_command(['search', '-q', 'machine learning', '-l', '5'])
    print(stdout)
    if stderr:
        print(f"[STDERR] {stderr}")


def example_fulltext_search():
    """示例 2: 全文搜索"""
    print("\n" + "=" * 60)
    print("示例 2: 全文搜索 (包括 PDF)")
    print("=" * 60)
    
    stdout, stderr, code = run_command(['search', '-q', 'neural networks', '--fulltext', '-l', '5'])
    print(stdout)
    if stderr:
        print(f"[STDERR] {stderr}")


def example_filtered_search():
    """示例 3: 按类型过滤搜索"""
    print("\n" + "=" * 60)
    print("示例 3: 按项目类型过滤")
    print("=" * 60)
    
    stdout, stderr, code = run_command(['search', '-q', 'python', '--itemtype', 'journalArticle', '-l', '5'])
    print(stdout)
    if stderr:
        print(f"[STDERR] {stderr}")


def example_json_output():
    """示例 4: JSON 输出"""
    print("\n" + "=" * 60)
    print("示例 4: JSON 输出")
    print("=" * 60)
    
    stdout, stderr, code = run_command(['search', '-q', 'deep learning', '--json', '-l', '3'])
    
    if code == 0:
        data = json.loads(stdout)
        print(f"找到 {len(data)} 个项目")
        if data:
            print(f"\n第一个项目标题：{data[0]['data'].get('title', 'N/A')}")
    if stderr:
        print(f"[STDERR] {stderr}")


def example_list_collections():
    """示例 5: 列出所有集合"""
    print("\n" + "=" * 60)
    print("示例 5: 列出所有集合")
    print("=" * 60)
    
    stdout, stderr, code = run_command(['listcollections'])
    print(stdout)
    if stderr:
        print(f"[STDERR] {stderr}")


def example_item_types():
    """示例 6: 列出项目类型"""
    print("\n" + "=" * 60)
    print("示例 6: 列出项目类型")
    print("=" * 60)
    
    stdout, stderr, code = run_command(['itemtypes'])
    print(stdout)
    if stderr:
        print(f"[STDERR] {stderr}")


def example_daily_review():
    """示例 7: 每日文献回顾工作流"""
    print("\n" + "=" * 60)
    print("示例 7: 每日文献回顾工作流")
    print("=" * 60)
    
    # 搜索最近添加的论文 (假设标签包含 "2024" 或 "new")
    topics = ['machine learning', 'deep learning', 'artificial intelligence']
    
    for topic in topics:
        print(f"\n📚 搜索主题：{topic}")
        stdout, stderr, code = run_command(['search', '-q', topic, '-l', '3'])
        if code == 0 and stdout.strip():
            # 只显示前几行
            lines = stdout.split('\n')[:10]
            print('\n'.join(lines))
            print("...")


def main():
    print("PyZotero 使用示例")
    print("请确保已正确配置环境变量并启动 Zotero (本地模式) 或设置 API 密钥 (在线模式)\n")
    
    # 运行所有示例
    example_basic_search()
    example_fulltext_search()
    example_filtered_search()
    example_json_output()
    example_list_collections()
    example_item_types()
    example_daily_review()
    
    print("\n" + "=" * 60)
    print("所有示例完成!")
    print("=" * 60)


if __name__ == '__main__':
    main()
```

### scripts/zotero_tool.py

```python
#!/usr/bin/env python3
"""
PyZotero Python Script - 支持本地和在线 API 的 Zotero 库管理工具

环境变量:
  ZOTERO_LOCAL: "true" 或 "false" (默认："true")
    - true: 使用本地 Zotero API (需要 Zotero 7+ 运行并启用本地访问)
    - false: 使用 Zotero 在线 Web API (需要 API Key)
  
  ZOTERO_USER_ID: (在线 API 必需) 您的 Zotero 用户 ID
  ZOTERO_API_KEY: (在线 API 必需) 您的 Zotero API Key

用法:
  python3 pyzotero.py search -q "关键词"
  python3 pyzotero.py listcollections
  python3 pyzotero.py itemtypes
  python3 pyzotero.py item ITEM_KEY
"""

import os
import sys
import json
import argparse
from datetime import datetime

# 导入 pyzotero
try:
    from pyzotero import zotero
    print("✓ pyzotero 导入成功", file=sys.stderr)
except Exception as e:
    print(f"错误：无法导入 pyzotero 库：{type(e).__name__}: {e}", file=sys.stderr)
    print("请运行：pipx install pyzotero 或 pip install --user --break-system-packages pyzotero", file=sys.stderr)
    sys.exit(1)


def get_zotero_instance():
    """
    根据 ZOTERO_LOCAL 环境变量创建 Zotero 实例
    
    返回:
        zotero.Zotero 或 zotero.Zotero 本地实例
    """
    local_mode = os.environ.get('ZOTERO_LOCAL', 'true').lower() == 'true'
    
    if local_mode:
        # 本地模式：使用本地 Zotero API
        try:
            zot = zotero.Zotero('local', 'user')
            # 测试连接
            zot.num_items()
            print(f"✓ 已连接到本地 Zotero", file=sys.stderr)
            return zot
        except Exception as e:
            print(f"✗ 无法连接到本地 Zotero: {e}", file=sys.stderr)
            print(f"提示：请确保 Zotero 正在运行，并在 设置 > 高级 > 中启用", file=sys.stderr)
            print(f"      '允许此计算机上的其他应用程序与 Zotero 通信'", file=sys.stderr)
            sys.exit(1)
    else:
        # 在线模式：使用 Zotero Web API
        user_id = os.environ.get('ZOTERO_USER_ID')
        api_key = os.environ.get('ZOTERO_API_KEY')
        
        if not user_id or not api_key:
            print("错误：在线模式需要设置 ZOTERO_USER_ID 和 ZOTERO_API_KEY 环境变量", file=sys.stderr)
            print(f"提示：export ZOTERO_USER_ID='your_user_id'", file=sys.stderr)
            print(f"      export ZOTERO_API_KEY='your_api_key'", file=sys.stderr)
            sys.exit(1)
        
        try:
            zot = zotero.Zotero(user_id, 'user', api_key)
            # 测试连接
            zot.num_items()
            print(f"✓ 已连接到 Zotero 在线 API (用户：{user_id})", file=sys.stderr)
            return zot
        except Exception as e:
            print(f"✗ 无法连接到 Zotero 在线 API: {e}", file=sys.stderr)
            sys.exit(1)


def search_items(zot, query, fulltext=False, itemtype=None, collection=None, limit=20, json_output=False):
    """搜索 Zotero 库中的项目"""
    try:
        # 构建搜索参数
        params = {'q': query, 'limit': limit}
        
        if fulltext:
            params['qmode'] = 'everything'
        
        if itemtype:
            params['itemType'] = itemtype
        
        if collection:
            params['collection'] = collection
        
        items = zot.top(**params)
        
        if not items:
            print("未找到匹配的项目。")
            return
        
        if json_output:
            print(json.dumps(items, indent=2, ensure_ascii=False))
        else:
            print(f"找到 {len(items)} 个项目:\n")
            for i, item in enumerate(items, 1):
                data = item.get('data', {})
                title = data.get('title', '无标题')
                item_type = data.get('itemType', 'unknown')
                creators = data.get('creators', [])
                authors = []
                for c in creators[:2]:  # 只显示前两个作者
                    if c.get('firstName') and c.get('lastName'):
                        authors.append(f"{c['firstName']} {c['lastName']}")
                    elif c.get('name'):
                        authors.append(c['name'])
                
                year = data.get('date', '')[:4] if data.get('date') else '无年份'
                
                print(f"{i}. [{item_type}] {title}")
                if authors:
                    print(f"   作者：{', '.join(authors)}")
                print(f"   年份：{year}")
                
                # 显示标签
                tags = data.get('tags', [])
                if tags:
                    tag_list = [t['tag'] for t in tags[:5]]
                    print(f"   标签：{', '.join(tag_list)}")
                
                print(f"   链接：https://www.zotero.org/{zot.library_id}/items/{item['key']}")
                print()
                
    except Exception as e:
        print(f"搜索失败：{e}", file=sys.stderr)
        sys.exit(1)


def list_collections(zot, json_output=False):
    """列出所有集合"""
    try:
        collections = zot.collections()
        
        if not collections:
            print("未找到任何集合。")
            return
        
        if json_output:
            print(json.dumps(collections, indent=2, ensure_ascii=False))
        else:
            print(f"共有 {len(collections)} 个集合:\n")
            for i, coll in enumerate(collections, 1):
                data = coll.get('data', {})
                name = data.get('name', '未命名')
                key = coll.get('key', '')
                parent = data.get('parentCollection', '')
                indent = "  " if parent else ""
                print(f"{i}. {indent}📁 {name}")
                print(f"   密钥：{key}")
                if parent:
                    print(f"   父集合：{parent}")
                print()
                
    except Exception as e:
        print(f"获取集合失败：{e}", file=sys.stderr)
        sys.exit(1)


def list_item_types(zot, json_output=False):
    """列出所有项目类型"""
    try:
        item_types = zot.item_types()
        
        if json_output:
            print(json.dumps(item_types, indent=2, ensure_ascii=False))
        else:
            print(f"共有 {len(item_types)} 种项目类型:\n")
            for i, it in enumerate(item_types, 1):
                print(f"{i}. {it['itemType']}")
                
    except Exception as e:
        print(f"获取项目类型失败：{e}", file=sys.stderr)
        sys.exit(1)


def get_item(zot, item_key, json_output=False):
    """获取单个项目详情"""
    try:
        item = zot.item(item_key)
        
        if not item:
            print("未找到该项目。")
            return
        
        if json_output:
            print(json.dumps(item, indent=2, ensure_ascii=False))
        else:
            data = item.get('data', {})
            print(f"标题：{data.get('title', '无标题')}")
            print(f"类型：{data.get('itemType', 'unknown')}")
            print(f"日期：{data.get('date', '无日期')}")
            
            creators = data.get('creators', [])
            if creators:
                print("\n作者/创作者:")
                for c in creators:
                    if c.get('firstName') and c.get('lastName'):
                        print(f"  - {c['firstName']} {c['lastName']} ({c.get('creatorType', 'Author')})")
                    elif c.get('name'):
                        print(f"  - {c['name']}")
            
            # 显示摘要
            if data.get('abstractNote'):
                print(f"\n摘要：{data['abstractNote'][:500]}")
            
            # 显示标签
            tags = data.get('tags', [])
            if tags:
                print(f"\n标签：{', '.join([t['tag'] for t in tags])}")
            
            # 显示附件
            attachments = zot.children(item_key)
            if attachments:
                print(f"\n附件 ({len(attachments)}):")
                for att in attachments[:5]:
                    att_data = att.get('data', {})
                    print(f"  - {att_data.get('title', '未命名')} ({att_data.get('itemType', 'unknown')})")
            
            print(f"\n链接：https://www.zotero.org/{zot.library_id}/items/{item_key}")
                
    except Exception as e:
        print(f"获取项目失败：{e}", file=sys.stderr)
        sys.exit(1)


def add_item(zot, item_data, json_output=False):
    """
    添加单个项目到 Zotero
    
    参数:
        zot: Zotero 实例
        item_data: 包含项目信息的字典，格式如下：
            {
                "itemType": "journalArticle",
                "title": "文章标题",
                "creators": [{"firstName": "First", "lastName": "Last", "creatorType": "author"}],
                "publicationTitle": "期刊名",
                "date": "2024",
                "DOI": "10.xxxx/xxxxx",
                "tags": [{"tag": "tag1", "type": 1}],
                "abstractNote": "摘要",
                "url": "网址"
            }
    """
    try:
        # 创建项目
        response = zot.create_items([item_data])
        
        if json_output:
            print(json.dumps(response, indent=2, ensure_ascii=False))
        else:
            print(f"✓ 成功添加：{item_data.get('title', '无标题')}")
            
            # 返回新项目的 key
            if response.get('success'):
                new_key = response['success'][0]
                print(f"  项目密钥：{new_key}")
                print(f"  链接：https://www.zotero.org/{zot.library_id}/items/{new_key}")
            
    except Exception as e:
        print(f"✗ 添加失败：{e}", file=sys.stderr)
        
        # 尝试使用 item_template 方法
        try:
            print("   尝试使用备用方法...", file=sys.stderr)
            
            # 获取模板
            template = zot.item_template(item_data['itemType'])
            
            # 更新模板数据
            for key, value in item_data.items():
                if key in template['data']:
                    template['data'][key] = value
            
            # 创建项目
            response = zot.create_items([template])
            
            if json_output:
                print(json.dumps(response, indent=2, ensure_ascii=False))
            else:
                print(f"✓ 备用方法成功：{item_data.get('title', '无标题')}")
                
        except Exception as e2:
            print(f"✗ 备用方法也失败：{e2}", file=sys.stderr)
            sys.exit(1)


def add_items_from_json(zot, json_file, json_output=False):
    """
    从 JSON 文件批量添加项目
    
    参数:
        zot: Zotero 实例
        json_file: JSON 文件路径，包含项目列表
    """
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            items = json.load(f)
        
        if not isinstance(items, list):
            items = [items]
        
        print(f"准备添加 {len(items)} 个项目...\n")
        
        success_count = 0
        fail_count = 0
        
        for i, item_data in enumerate(items, 1):
            title_short = item_data.get('title', '无标题')[:50]
            try:
                add_item(zot, item_data, json_output=False)
                success_count += 1
            except Exception as e:
                print(f"✗ [{i}/{len(items)}] 失败：{title_short}... - {e}", file=sys.stderr)
                fail_count += 1
        
        print(f"\n{'='*60}")
        print(f"完成！成功添加 {success_count}/{len(items)} 个项目")
        if fail_count > 0:
            print(f"失败 {fail_count} 个")
        print(f"{'='*60}")
            
    except FileNotFoundError:
        print(f"错误：找不到文件 {json_file}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"错误：JSON 文件格式不正确：{e}", file=sys.stderr)
        sys.exit(1)


def create_collection(zot, name, parent_key=None, json_output=False):
    """
    创建新集合
    
    参数:
        zot: Zotero 实例
        name: 集合名称
        parent_key: 父集合密钥（可选，用于创建子集合）
    """
    try:
        collection_data = {
            'name': name,
            'parentCollection': parent_key if parent_key else ''
        }
        
        response = zot.create_collections([collection_data])
        
        if json_output:
            print(json.dumps(response, indent=2, ensure_ascii=False))
        else:
            # 响应格式：{'successful': {'0': {...}}, 'success': {'0': 'KEY'}}
            if isinstance(response, dict):
                if response.get('success'):
                    # 获取第一个成功的密钥
                    success_keys = list(response['success'].values())
                    if success_keys:
                        new_key = success_keys[0]
                        print(f"✓ 成功创建集合：{name}")
                        print(f"  集合密钥：{new_key}")
                        if parent_key:
                            print(f"  父集合：{parent_key}")
                elif response.get('successful'):
                    # 另一种响应格式
                    success_data = list(response['successful'].values())[0]
                    new_key = success_data.get('key', 'unknown')
                    print(f"✓ 成功创建集合：{name}")
                    print(f"  集合密钥：{new_key}")
                else:
                    print(f"✗ 创建失败：{response}")
            else:
                print(f"✓ 成功创建集合：{name}")
                
    except Exception as e:
        print(f"✗ 创建集合失败：{e}", file=sys.stderr)
        sys.exit(1)


def delete_collection(zot, collection_key, confirm=False):
    """
    删除集合
    
    参数:
        zot: Zotero 实例
        collection_key: 集合密钥
        confirm: 是否需要确认
    """
    try:
        import requests
        
        # 获取集合信息（包括版本）
        collections = zot.collections()
        coll = None
        for c in collections:
            if c['key'] == collection_key:
                coll = c
                break
        
        if not coll:
            print(f"✗ 找不到集合：{collection_key}", file=sys.stderr)
            sys.exit(1)
        
        name = coll['data'].get('name', '未知')
        version = coll['data'].get('version', 0)
        
        if not confirm:
            print(f"⚠️  警告：即将删除集合 '{name}' ({collection_key})")
            print(f"   此操作不可恢复！")
            response = input("确认删除？(y/N): ")
            if response.lower() != 'y':
                print("已取消删除。")
                return
        
        # 使用 requests 直接调用 API 删除
        user_id = zot.library_id
        api_key = zot.api_key
        url = f'https://api.zotero.org/users/{user_id}/collections/{collection_key}'
        
        headers = {
            'Zotero-API-Key': api_key,
            'If-Unmodified-Since-Version': str(version)
        }
        
        resp = requests.delete(url, headers=headers)
        
        if resp.status_code == 204:
            print(f"✓ 成功删除集合：{name}")
        else:
            print(f"✗ 删除失败：HTTP {resp.status_code} - {resp.text}")
            sys.exit(1)
        
    except Exception as e:
        print(f"✗ 删除集合失败：{e}", file=sys.stderr)
        sys.exit(1)


def rename_collection(zot, collection_key, new_name):
    """
    重命名集合
    
    参数:
        zot: Zotero 实例
        collection_key: 集合密钥
        new_name: 新名称
    """
    try:
        # 获取所有集合并查找
        collections = zot.collections()
        coll = None
        for c in collections:
            if c['key'] == collection_key:
                coll = c
                break
        
        if not coll:
            print(f"✗ 找不到集合：{collection_key}", file=sys.stderr)
            sys.exit(1)
        
        old_name = coll['data'].get('name', '未知')
        
        # 使用 create_collections 进行更新（需要 key 和 version）
        update_data = {
            'key': collection_key,
            'name': new_name,
            'version': coll['data']['version']
        }
        
        zot.create_collections([update_data])
        
        print(f"✓ 成功重命名：'{old_name}' → '{new_name}'")
        
    except Exception as e:
        print(f"✗ 重命名集合失败：{e}", file=sys.stderr)
        sys.exit(1)


def add_item_to_collection(zot, item_key, collection_key):
    """
    添加项目到集合
    
    参数:
        zot: Zotero 实例
        item_key: 项目密钥
        collection_key: 集合密钥
    """
    try:
        # 获取项目当前集合
        item = zot.item(item_key)
        collections = item['data'].get('collections', [])
        
        if collection_key not in collections:
            collections.append(collection_key)
            item['data']['collections'] = collections
            zot.update_item(item)
            
            # 获取集合名称
            coll = zot.collection(collection_key)
            coll_name = coll['data'].get('name', '未知')
            
            print(f"✓ 成功添加项目到集合：{coll_name}")
        else:
            print(f"ℹ️  项目已在该集合中")
        
    except Exception as e:
        print(f"✗ 添加项目失败：{e}", file=sys.stderr)
        sys.exit(1)


def remove_item_from_collection(zot, item_key, collection_key):
    """
    从集合移除项目
    
    参数:
        zot: Zotero 实例
        item_key: 项目密钥
        collection_key: 集合密钥
    """
    try:
        item = zot.item(item_key)
        collections = item['data'].get('collections', [])
        
        if collection_key in collections:
            collections.remove(collection_key)
            item['data']['collections'] = collections
            zot.update_item(item)
            
            coll = zot.collection(collection_key)
            coll_name = coll['data'].get('name', '未知')
            
            print(f"✓ 成功从集合移除：{coll_name}")
        else:
            print(f"ℹ️  项目不在该集合中")
        
    except Exception as e:
        print(f"✗ 移除项目失败：{e}", file=sys.stderr)
        sys.exit(1)


def list_collection_items(zot, collection_key, limit=20, json_output=False):
    """
    列出集合中的所有项目
    
    参数:
        zot: Zotero 实例
        collection_key: 集合密钥
        limit: 结果数量限制
        json_output: 是否输出 JSON
    """
    try:
        # 获取集合信息
        coll = zot.collection(collection_key)
        coll_name = coll['data'].get('name', '未知')
        
        # 获取集合中的项目
        items = zot.collection_items(collection_key, limit=limit)
        
        if not items:
            print(f"集合 '{coll_name}' 中没有项目。")
            return
        
        if json_output:
            print(json.dumps(items, indent=2, ensure_ascii=False))
        else:
            print(f"📁 集合：{coll_name} ({len(items)} 个项目)\n")
            for i, item in enumerate(items, 1):
                data = item.get('data', {})
                title = data.get('title', '无标题')
                item_type = data.get('itemType', 'unknown')
                creators = data.get('creators', [])
                
                authors = []
                for c in creators[:2]:
                    if c.get('firstName') and c.get('lastName'):
                        authors.append(f"{c['firstName']} {c['lastName']}")
                    elif c.get('name'):
                        authors.append(c['name'])
                
                year = data.get('date', '')[:4] if data.get('date') else ''
                
                print(f"{i}. [{item_type}] {title}")
                if authors:
                    print(f"   作者：{', '.join(authors)}")
                if year:
                    print(f"   年份：{year}")
                print()
                
    except Exception as e:
        print(f"✗ 获取集合项目失败：{e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='PyZotero Python 脚本 - Zotero 库管理工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
环境变量:
  ZOTERO_LOCAL     "true" 或 "false" (默认："true")
                   - true: 使用本地 Zotero API
                   - false: 使用 Zotero 在线 Web API
  
  ZOTERO_USER_ID   (在线模式必需) 您的 Zotero 用户 ID
  ZOTERO_API_KEY   (在线模式必需) 您的 Zotero API Key

可用命令:
  search           搜索 Zotero 库
  listcollections  列出所有集合
  itemtypes        列出所有项目类型
  item             获取单个项目详情
  add              添加单个项目到 Zotero
  add-from-json    从 JSON 文件批量添加项目

示例:
  # 搜索
  python3 pyzotero.py search -q "machine learning"
  python3 pyzotero.py search -q "neural networks" --fulltext
  python3 pyzotero.py search -q "python" --itemtype journalArticle --json
  
  # 浏览
  python3 pyzotero.py listcollections
  python3 pyzotero.py itemtypes
  
  # 获取详情
  python3 pyzotero.py item ABC123
  
  # 添加单个项目
  python3 pyzotero.py add -t "文章标题" -a "FirstName LastName" -p "期刊名" -d "2024" --doi "10.xxxx/xxxxx"
  python3 pyzotero.py add -t "Python 文献" --tags ophthalmology python AI
  
  # 从 JSON 批量添加
  python3 pyzotero.py add-from-json papers.json
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # search 命令
    search_parser = subparsers.add_parser('search', help='搜索 Zotero 库')
    search_parser.add_argument('-q', '--query', required=True, help='搜索关键词')
    search_parser.add_argument('--fulltext', action='store_true', help='全文搜索 (包括 PDF)')
    search_parser.add_argument('--itemtype', help='按项目类型过滤')
    search_parser.add_argument('--collection', help='在特定集合中搜索')
    search_parser.add_argument('-l', '--limit', type=int, default=20, help='结果数量限制 (默认：20)')
    search_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # listcollections 命令
    lc_parser = subparsers.add_parser('listcollections', help='列出所有集合')
    lc_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # itemtypes 命令
    it_parser = subparsers.add_parser('itemtypes', help='列出所有项目类型')
    it_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # item 命令
    item_parser = subparsers.add_parser('item', help='获取单个项目详情')
    item_parser.add_argument('item_key', help='项目密钥 (key)')
    item_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # add 命令 - 添加单个项目
    add_parser = subparsers.add_parser('add', help='添加单个项目到 Zotero')
    add_parser.add_argument('--type', dest='itemtype', default='journalArticle', 
                           help='项目类型 (默认：journalArticle)')
    add_parser.add_argument('-t', '--title', required=True, help='标题')
    add_parser.add_argument('-a', '--authors', nargs='+', help='作者列表 (格式：FirstName LastName)')
    add_parser.add_argument('-p', '--publication', help='期刊/出版物名称')
    add_parser.add_argument('-d', '--date', help='发表日期 (格式：YYYY 或 YYYY-MM-DD)')
    add_parser.add_argument('--doi', help='DOI 号')
    add_parser.add_argument('--url', help='URL 链接')
    add_parser.add_argument('--abstract', help='摘要')
    add_parser.add_argument('--tags', nargs='+', help='标签列表')
    add_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # add-from-json 命令 - 从 JSON 文件批量添加
    addjson_parser = subparsers.add_parser('add-from-json', help='从 JSON 文件批量添加项目')
    addjson_parser.add_argument('json_file', help='JSON 文件路径')
    addjson_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # collection-create 命令 - 创建集合
    coll_create_parser = subparsers.add_parser('collection-create', help='创建新集合')
    coll_create_parser.add_argument('-n', '--name', required=True, help='集合名称')
    coll_create_parser.add_argument('-p', '--parent', help='父集合密钥（创建子集合）')
    coll_create_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    # collection-delete 命令 - 删除集合
    coll_del_parser = subparsers.add_parser('collection-delete', help='删除集合')
    coll_del_parser.add_argument('collection_key', help='集合密钥')
    coll_del_parser.add_argument('-y', '--yes', action='store_true', dest='confirm', help='确认删除（跳过提示）')
    
    # collection-rename 命令 - 重命名集合
    coll_rename_parser = subparsers.add_parser('collection-rename', help='重命名集合')
    coll_rename_parser.add_argument('collection_key', help='集合密钥')
    coll_rename_parser.add_argument('-n', '--name', required=True, help='新名称')
    
    # collection-add-item 命令 - 添加项目到集合
    coll_add_parser = subparsers.add_parser('collection-add-item', help='添加项目到集合')
    coll_add_parser.add_argument('item_key', help='项目密钥')
    coll_add_parser.add_argument('-c', '--collection', required=True, help='集合密钥')
    
    # collection-remove-item 命令 - 从集合移除项目
    coll_remove_parser = subparsers.add_parser('collection-remove-item', help='从集合移除项目')
    coll_remove_parser.add_argument('item_key', help='项目密钥')
    coll_remove_parser.add_argument('-c', '--collection', required=True, help='集合密钥')
    
    # collection-list 命令 - 列出集合中的项目
    coll_list_parser = subparsers.add_parser('collection-list', help='列出集合中的项目')
    coll_list_parser.add_argument('collection_key', help='集合密钥')
    coll_list_parser.add_argument('-l', '--limit', type=int, default=20, help='结果数量限制')
    coll_list_parser.add_argument('--json', action='store_true', dest='json_output', help='输出 JSON 格式')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    # 获取 Zotero 实例
    zot = get_zotero_instance()
    
    # 执行命令
    if args.command == 'search':
        search_items(
            zot, 
            args.query, 
            fulltext=args.fulltext,
            itemtype=args.itemtype,
            collection=args.collection,
            limit=args.limit,
            json_output=args.json_output
        )
    elif args.command == 'listcollections':
        list_collections(zot, json_output=args.json_output)
    elif args.command == 'itemtypes':
        list_item_types(zot, json_output=args.json_output)
    elif args.command == 'item':
        get_item(zot, args.item_key, json_output=args.json_output)
    elif args.command == 'add':
        # 构建项目数据
        item_data = {
            "itemType": args.itemtype,
            "title": args.title
        }
        
        # 添加作者
        if args.authors:
            creators = []
            for author in args.authors:
                parts = author.split(' ', 1)
                if len(parts) == 2:
                    creators.append({"firstName": parts[0], "lastName": parts[1], "creatorType": "author"})
                else:
                    creators.append({"name": parts[0], "creatorType": "author"})
            item_data["creators"] = creators
        
        # 添加其他字段
        if args.publication:
            item_data["publicationTitle"] = args.publication
        if args.date:
            item_data["date"] = args.date
        if args.doi:
            item_data["DOI"] = args.doi
        if args.url:
            item_data["url"] = args.url
        if args.abstract:
            item_data["abstractNote"] = args.abstract
        if args.tags:
            item_data["tags"] = [{"tag": tag, "type": 1} for tag in args.tags]
        
        add_item(zot, item_data, json_output=args.json_output)
    
    elif args.command == 'add-from-json':
        add_items_from_json(zot, args.json_file, json_output=args.json_output)
    
    elif args.command == 'collection-create':
        create_collection(zot, args.name, parent_key=args.parent, json_output=args.json_output)
    
    elif args.command == 'collection-delete':
        delete_collection(zot, args.collection_key, confirm=args.confirm)
    
    elif args.command == 'collection-rename':
        rename_collection(zot, args.collection_key, args.name)
    
    elif args.command == 'collection-add-item':
        add_item_to_collection(zot, args.item_key, args.collection)
    
    elif args.command == 'collection-remove-item':
        remove_item_from_collection(zot, args.item_key, args.collection)
    
    elif args.command == 'collection-list':
        list_collection_items(zot, args.collection_key, limit=args.limit, json_output=args.json_output)


if __name__ == '__main__':
    main()
```

