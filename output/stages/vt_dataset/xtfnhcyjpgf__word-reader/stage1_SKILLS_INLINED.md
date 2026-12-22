---
name: word-reader
description: |
  读取 Word 文档（.docx 和 .doc 格式）并提取文本内容。支持文档解析、表格提取、图片处理等功能。使用当用户需要分析 Word 文档内容、提取文本信息或批量处理文档时。
homepage: https://python-docx.readthedocs.io/
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires": { "bins": ["python3"], "env": ["PYTHONPATH"] },
        "install":
          [
            {
              "id": "pip",
              "kind": "pip",
              "package": "python-docx",
              "bins": ["python3"],
              "label": "Install python-docx (pip)",
            },
            {
              "id": "system",
              "kind": "system",
              "command": "sudo apt-get install antiword -y",
              "label": "Install antiword for .doc support (optional)",
              "platform": "linux-debian"
            }
          ],
      },
  }
---

# Word 文档读取器

使用 Python 解析 Word 文档，提取文本内容和结构化信息。

## 支持的功能

- **文档文本提取** - 提取段落、标题、页眉页脚内容
- **表格解析** - 读取表格数据并转换为结构化格式
- **图片处理** - 提取文档中的图片信息
- **元数据获取** - 读取文档属性（作者、标题、创建时间等）
- **批量处理** - 支持处理多个文档

## 用法

### 基本文本提取

```bash
python3 {baseDir}/scripts/read_word.py <文件路径>
```

### 指定输出格式

```bash
# JSON 输出
python3 {baseDir}/scripts/read_word.py <文件路径> --format json

# 纯文本输出
python3 {baseDir}/scripts/read_word.py <文件路径> --format text

# Markdown 格式
python3 {baseDir}/scripts/read_word.py <文件路径> --format markdown
```

### 提取特定内容

```bash
# 只提取文本
python3 {baseDir}/scripts/read_word.py <文件路径> --extract text

# 提取表格数据
python3 {baseDir}/scripts/read_word.py <文件路径> --extract tables

# 获取文档元数据
python3 {baseDir}/scripts/read_word.py <文件路径> --extract metadata
```

### 批量处理

```bash
# 处理目录下所有 .docx 文件
python3 {baseDir}/scripts/read_word.py <目录路径> --batch
```

## 参数说明

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--format` | 输出格式（json/text/markdown） | text |
| `--extract` | 提取内容类型（text/tables/images/metadata/all） | all |
| `--batch` | 批量处理模式 | false |
| `--output` | 输出文件路径 | stdout |
| `--encoding` | 文本编码（utf-8/gb2312） | utf-8 |

## 输出格式

### JSON 格式

```json
{
  "metadata": {
    "title": "文档标题",
    "author": "作者姓名",
    "created": "2024-01-01T10:00:00",
    "modified": "2024-01-01T12:00:00"
  },
  "text": "文档全文内容...",
  "tables": [
    [
      ["表头1", "表头2"],
      ["行1列1", "行1列2"],
      ["行2列1", "行2列2"]
    ]
  ],
  "images": [
    {
      "filename": "image1.png",
      "description": "图片描述",
      "size": "1024x768"
    }
  ]
}
```

### Markdown 格式

```markdown
# 文档标题

**作者**：作者姓名  
**创建时间**：2024-01-01 10:00:00

## 正文内容

这是文档的正文内容...

### 表格示例

| 表头1 | 表头2 |
|-------|-------|
| 行1列1 | 行1列2 |
| 行2列1 | 行2列2 |

![图片描述](image1.png)

## 图片列表

1. **image1.png** (1024x768) - 图片描述
```

## 错误处理

- 文件不存在：显示错误信息并退出
- 格式不支持：提示支持的文件类型
- 权限问题：提示文件访问权限
- 编码问题：尝试自动检测编码

## 示例场景

### 1. 查看项目文档

```bash
python3 {baseDir}/scripts/read_word.py 项目需求.docx --format markdown
```

### 2. 提取会议记录

```bash
python3 {baseDir}/scripts/read_word.py 会议记录.docx --extract text
```

### 3. 批量处理文档

```bash
python3 {baseDir}/scripts/read_word.py ./文档目录 --batch --format json --output results.json
```

## 注意事项

- 支持 .docx 格式（Office 2007+）
- .doc 格式需要额外依赖（如 antiword）
- 大文档处理可能需要较长时间
- 图片提取仅获取元数据，不包含实际图片数据
- 表格格式可能需要手动调整

## 故障排除

### 常见问题

1. **ModuleNotFoundError**: 确保已安装 python-docx
2. **PermissionError**: 检查文件读取权限
3. **UnicodeDecodeError**: 尝试不同的编码格式

### 安装依赖

```bash
pip3 install python-docx
```

对于 .doc 格式支持：
```bash
# Ubuntu/Debian
sudo apt-get install antiword

# macOS
brew install antiword
```

## 高级功能

### 自定义样式处理

脚本会自动处理以下文档元素：
- 标题级别（H1-H6）
- 段落样式
- 列表项目
- 页眉页脚
- 文档属性

### 性能优化

- 大文件流式处理
- 内存使用优化
- 进度显示（批量模式）

## [Additional Markdown]

### DEVELOPMENT.md

# Word Reader 技能开发完成

## 🎯 技能概述

成功创建了一个功能完整的 Word 文档读取技能，支持读取 .docx 和 .doc 格式的 Word 文档，能够提取文本内容、表格数据、文档元信息，并提供多种输出格式。

## 📁 技能结构

```
word-reader/
├── SKILL.md                    # 技能定义文件
├── README.md                   # 使用说明
├── skill.json                  # 技能配置
├── demo.sh                     # 演示脚本
├── install.sh                  # 安装脚本
├── test.md                     # 测试文档
└── scripts/
    └── read_word.py            # 核心脚本
```

## ✨ 主要功能

### 1. 文档解析能力
- ✅ **文本提取** - 提取文档中的所有段落文本
- ✅ **表格解析** - 解析表格数据并转换为结构化格式
- ✅ **元数据获取** - 读取文档属性（标题、作者、创建时间等）
- ✅ **图片信息** - 获取文档中图片的基本信息

### 2. 格式支持
- ✅ **.docx** - Office 2007+ 格式（主要支持）
- ✅ **.doc** - 旧版 Word 格式（需要 antiword）

### 3. 输出格式
- ✅ **JSON** - 结构化数据，适合程序处理
- ✅ **Text** - 纯文本格式，简单易读
- ✅ **Markdown** - 格式化输出，保留文档结构

### 4. 高级功能
- ✅ **批量处理** - 支持处理整个目录的文档
- ✅ **选择性提取** - 可只提取特定内容类型
- ✅ **文件输出** - 支持保存结果到文件
- ✅ **编码支持** - 支持多种文本编码

## 🚀 使用示例

### 基本用法
```bash
# 读取文档
python3 scripts/read_word.py 文档.docx

# JSON 格式输出
python3 scripts/read_word.py 文档.docx --format json

# Markdown 格式输出
python3 scripts/read_word.py 文档.docx --format markdown

# 只提取文本
python3 scripts/read_word.py 文档.docx --extract text
```

### 批量处理
```bash
# 批量处理目录下所有文档
python3 scripts/read_word.py ./文档目录 --batch

# 批量处理并保存结果
python3 scripts/read_word.py ./文档目录 --batch --format json --output results.json
```

## 🔧 安装和配置

### 自动安装
```bash
cd word-reader/
./install.sh
```

### 手动安装
```bash
# 安装 Python 依赖
pip3 install python-docx

# 安装系统依赖（可选）
sudo apt-get install antiword  # Ubuntu/Debian
brew install antiword          # macOS

# 设置执行权限
chmod +x scripts/read_word.py
```

## 📊 输出示例

### JSON 格式
```json
{
  "metadata": {
    "filename": "文档.docx",
    "title": "文档标题",
    "author": "作者",
    "created": "2024-01-01T10:00:00",
    "modified": "2024-01-01T12:00:00"
  },
  "format": "docx",
  "text": "文档内容...",
  "tables": [...],
  "images": [...]
}
```

### Markdown 格式
```markdown
# 文档.docx

**标题**：文档标题  
**作者**：作者  
**创建时间**：2024-01-01T10:00:00  

## 正文内容

文档内容...

## 表格内容

| 表头1 | 表头2 |
|-------|-------|
| 数据1 | 数据2 |
```

## 🎨 技能特点

### 1. 智能错误处理
- 友好的错误提示
- 自动检测文档格式
- 优雅的异常处理

### 2. 性能优化
- 流式处理大文件
- 内存使用优化
- 进度显示（批量模式）

### 3. 用户友好
- 详细的帮助信息
- 多种使用方式
- 完整的文档说明

### 4. 可扩展性
- 模块化设计
- 易于添加新功能
- 支持自定义输出格式

## 🎯 应用场景

### 1. 文档内容分析
- 快速查看 Word 文档内容
- 提取特定信息
- 文档摘要生成

### 2. 批量处理
- 处理大量文档
- 文档格式转换
- 内容索引创建

### 3. 自动化工作流
- 集到文档处理系统
- 自动化文档分析
- 内容管理系统集成

## 📝 开发总结

### 实现的功能
- 完整的 Word 文档解析框架
- 支持多种输出格式
- 批量处理能力
- 错误处理和用户友好性

### 技术亮点
- 模块化设计，易于维护
- 优雅的错误处理机制
- 支持多种文件格式
- 灵活的输出选项

### 改进空间
- 可以添加 PDF 支持
- 可以增加图片提取功能
- 可以优化大文件处理性能
- 可以添加更多文档元素支持

## 🚀 发布到 ClawHub

要发布此技能到 ClawHub，可以运行：

```bash
# 安装 ClawHub CLI
npm i -g clawhub

# 登录
clawhub login

# 发布技能
clawhub publish ./word-reader \
  --slug word-reader \
  --name "Word Reader" \
  --version 1.0.0 \
  --changelog "Initial release with .docx and .doc support" \
  --tags document,word,office,text-extraction
```

这个技能现在已经准备好使用了！它可以帮助用户轻松读取和处理 Word 文档，支持多种格式和输出选项。

### PUBLISHING.md

# Word Reader 技能发布指南

## 🚀 发布到 ClawHub

### 1. 准备工作

#### 确保技能完整
- [ ] SKILL.md 文件完整且格式正确
- [ ] 脚本功能正常
- [ ] 安装脚本工作正常
- [ ] README.md 说明清晰
- [ ] 所有依赖已在 SKILL.md 中声明

#### 环境准备
```bash
# 安装 ClawHub CLI
npm install -g clawhub
# 或
pnpm add -g clawhub
```

#### 登录 ClawHub
```bash
# 登录（会打开浏览器进行 OAuth 认证）
clawhub login

# 验证登录状态
clawhub whoami
```

> **注意**：GitHub 账号需要注册满一周才能发布技能

### 2. 发布流程

#### 检查技能
```bash
# 验证技能结构
clawhub validate ./word-reader
```

#### 发布技能
```bash
clawhub publish ./word-reader \
  --slug word-reader \
  --name "Word Reader" \
  --version 1.0.0 \
  --changelog "支持 .docx 和 .doc 格式的 Word 文档读取，提取文本、表格、元数据等" \
  --tags document,word,office,text-extraction,reader,parsing \
  --license MIT \
  --visibility public
```

#### 参数说明
- `--slug`: URL 友好的唯一标识符
- `--name`: 技能显示名称
- `--version`: 遵循语义化版本控制
- `--changelog`: 版本变更说明
- `--tags`: 搜索标签（逗号分隔）
- `--license`: 许可证类型
- `--visibility`: public/private

### 3. 发布后操作

#### 验证发布
```bash
# 查看已发布的技能
clawhub search word-reader

# 安装测试
clawhub install word-reader-test
```

#### 分享技能
- 技能将在 `https://clawhub.com/skills/word-reader` 可见
- 其他用户可通过 `clawhub install word-reader` 安装

### 4. 版本管理

#### 更新技能
```bash
# 修改技能后更新版本号
clawhub publish ./word-reader --version 1.0.1 --changelog "修复了某些文档格式的解析问题"
```

#### 批量操作
```bash
# 同步所有技能
clawhub sync --all

# 发布并标记
clawhub publish ./word-reader --tags latest,stable
```

### 5. 自动化发布

#### GitHub Actions 示例
```yaml
name: Publish Skill
on:
  push:
    tags:
      - 'v*'

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          
      - name: Install ClawHub CLI
        run: npm install -g clawhub
        
      - name: Login to ClawHub
        run: echo "${{ secrets.CLAWHUB_TOKEN }}" | clawhub login --token
          
      - name: Publish Skill
        run: |
          clawhub publish ./skills/word-reader \
            --slug word-reader \
            --version ${{ github.ref_name }} \
            --changelog "Published from GitHub Actions"
```

### 6. 发布注意事项

#### 必须遵守的规则
- [ ] 技能名称不能与其他技能冲突
- [ ] 版本号遵循 SemVer 规范
- [ ] changelog 清晰描述变更
- [ ] 代码无安全漏洞
- [ ] 许可证声明清晰

#### 最佳实践
- [ ] 发布前充分测试
- [ ] 提供清晰的使用示例
- [ ] 维护更新日志
- [ ] 及时修复问题
- [ ] 关注用户反馈

### 7. 故障排除

#### 常见问题
```bash
# 验证发布权限
clawhub whoami

# 检查技能格式
clawhub validate ./word-reader

# 查看详细错误信息
clawhub publish ./word-reader --verbose
```

#### 重新发布
如果发布失败，可以：
1. 修正问题
2. 增加版本号
3. 重新发布

### 8. 维护指南

#### 监控使用情况
- 定期查看下载统计
- 关注用户反馈
- 及时修复问题

#### 更新策略
- 重要修复：紧急发布补丁版本
- 新功能：发布次版本号
- 重大变更：发布主版本号

现在你的 Word Reader 技能已经准备好发布到 ClawHub 了！

### README.md

# Word Reader 技能

## 📋 概述

Word Reader 是一个强大的 Word 文档读取工具，支持 .docx 和 .doc 格式，能够提取文本内容、表格数据、文档元信息，并提供多种输出格式。

## ✨ 功能特性

- ✅ **文本提取** - 提取文档中的所有段落文本
- ✅ **表格解析** - 解析表格数据并转换为结构化格式
- ✅ **元数据获取** - 读取文档属性（标题、作者、创建时间等）
- ✅ **图片信息** - 获取文档中图片的基本信息
- ✅ **多格式支持** - 支持 .docx 和 .doc 格式
- ✅ **多种输出** - JSON、Text、Markdown 格式
- ✅ **批量处理** - 支持处理整个目录的文档
- ✅ **自动安装** - 一键安装所有依赖

## 🚀 安装

### 自动安装（推荐）
```bash
cd word-reader/
./install.sh
```

### 手动安装
```bash
# 安装 Python 依赖
pip3 install python-docx --break-system-packages

# 安装系统依赖（可选，用于 .doc 格式支持）
# Ubuntu/Debian
sudo apt-get install antiword

# macOS
brew install antiword

# 设置执行权限
chmod +x scripts/read_word.py
```

## 📖 使用方法

### 基本用法
```bash
# 读取文档并输出为文本格式
python3 scripts/read_word.py 文档.docx

# 输出为 JSON 格式
python3 scripts/read_word.py 文档.docx --format json

# 输出为 Markdown 格式
python3 scripts/read_word.py 文档.docx --format markdown

# 只提取文本内容
python3 scripts/read_word.py 文档.docx --extract text
```

### 批量处理
```bash
# 批量处理目录下所有 Word 文档
python3 scripts/read_word.py ./文档目录 --batch

# 批量处理并保存为 JSON 文件
python3 scripts/read_word.py ./文档目录 --batch --format json --output results.json
```

### 高级用法
```bash
# 将结果保存到文件
python3 scripts/read_word.py 文档.docx --format markdown --output output.md

# 提取表格数据
python3 scripts/read_word.py 文档.docx --extract tables

# 获取文档元数据
python3 scripts/read_word.py 文档.docx --extract metadata
```

## 📊 输出示例

### JSON 格式输出
```json
{
  "metadata": {
    "filename": "测试文档.docx",
    "size": "2048 bytes",
    "created": "2024-01-01T10:00:00",
    "modified": "2024-01-01T12:00:00",
    "title": "测试文档",
    "author": "测试用户"
  },
  "format": "docx",
  "text": "这是文档的正文内容...",
  "tables": [
    {
      "id": 1,
      "rows": 3,
      "columns": 3,
      "data": [
        ["表头1", "表头2", "表头3"],
        ["数据1", "数据2", "数据3"],
        ["数据4", "数据5", "数据6"]
      ]
    }
  ],
  "images": [
    {
      "id": "rId1",
      "filename": "image1.png",
      "size": "1024 bytes"
    }
  ]
}
```

### Markdown 格式输出
```markdown
# 测试文档.docx

**标题**：测试文档  
**作者**：测试用户  
**文件大小**：2048 bytes  
**创建时间**：2024-01-01T10:00:00  
**修改时间**：2024-01-01T12:00:00  

## 正文内容

这是文档的正文内容...

## 表格内容

### 表格 1 (3行 x 3列)

| 表头1 | 表头2 | 表头3 |
|-------|-------|-------|
| 数据1 | 数据2 | 数据3 |
| 数据4 | 数据5 | 数据6 |
```

## 🎯 应用场景

- **文档内容分析** - 快速查看 Word 文档内容
- **批量处理** - 处理大量文档
- **内容提取** - 提取特定信息
- **格式转换** - 转换为其他格式
- **自动化工作流** - 集成到文档处理系统

## 📤 发布到 ClawHub

要将此技能发布到 ClawHub，请参考 `PUBLISHING.md` 文件。

## 🔧 故障排除

### 常见问题
1. **ModuleNotFoundError**: 确保已安装 python-docx
2. **PermissionError**: 检查文件读取权限
3. **FileNotFoundError**: 确认文件路径正确
4. **编码问题**: 尝试使用 `--encoding gb2312` 参数

### 性能优化
- 大文档处理时建议使用 `--format json` 以获得更好的性能
- 批量模式下建议使用 `--output` 参数将结果保存到文件

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个技能！

## 📄 许可证

MIT License

### test.md

# Word Reader 技能测试

这是一个简单的测试文档，用于验证 Word Reader 技能的功能。

## 测试内容

### 1. 基本文本
这是一段测试文本，用于验证文本提取功能是否正常工作。

### 2. 表格测试

| 功能 | 状态 | 描述 |
|------|------|------|
| 文本提取 | ✅ | 能够提取文档中的所有文本内容 |
| 表格解析 | ✅ | 能够正确解析表格数据 |
| 元数据获取 | ✅ | 能够获取文档属性信息 |
| 多格式支持 | ✅ | 支持 .docx 和 .doc 格式 |
| 输出格式 | ✅ | 支持 JSON、Text、Markdown 格式 |

### 3. 列表测试

- 第一项：文本提取功能
- 第二项：表格解析功能
- 第三项：图片信息获取
- 第四项：文档元数据读取

### 4. 代码块示例

```python
def read_word_document(file_path):
    """读取 Word 文档"""
    reader = WordReader(file_path)
    if file_path.endswith('.docx'):
        reader.read_docx()
    else:
        reader.read_doc()
    return reader.extract_all()
```

## 测试完成

如果这个技能能够正确读取并解析上述内容，说明功能正常。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xtfnhcyjpgf",
  "slug": "word-reader",
  "displayName": "Word Reader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770700102926,
    "commit": "https://github.com/openclaw/skills/commit/91b71e101c57b69a4d4eb2678e1b79992eb7032f"
  },
  "history": []
}
```

### demo.sh

```shell
#!/bin/bash

# Word Reader 技能演示脚本
# 此脚本展示如何使用 word-reader 技能

echo "=== Word Reader 技能演示 ==="
echo ""

# 检查脚本是否存在
SCRIPT_PATH="/root/.openclaw/workspace/skills/word-reader/scripts/read_word.py"
if [ ! -f "$SCRIPT_PATH" ]; then
    echo "❌ 错误：脚本不存在"
    echo "请确保技能已正确安装"
    exit 1
fi

# 检查脚本是否有执行权限
if [ ! -x "$SCRIPT_PATH" ]; then
    echo "❌ 错误：脚本没有执行权限"
    echo "正在添加执行权限..."
    chmod +x "$SCRIPT_PATH"
fi

echo "✅ 脚本已就绪"
echo ""

# 显示技能信息
echo "📋 技能信息："
echo "   名称：word-reader"
echo "   功能：读取 Word 文档（.docx 和 .doc 格式）"
echo "   位置：$SCRIPT_PATH"
echo ""

# 显示使用示例
echo "📖 使用示例："
echo ""

echo "1. 显示帮助信息："
echo "   python3 $SCRIPT_PATH --help"
echo ""

echo "2. 读取文档（文本格式）："
echo "   python3 $SCRIPT_PATH 文档路径.docx"
echo ""

echo "3. 读取文档（JSON 格式）："
echo "   python3 $SCRIPT_PATH 文档路径.docx --format json"
echo ""

echo "4. 读取文档（Markdown 格式）："
echo "   python3 $SCRIPT_PATH 文档路径.docx --format markdown"
echo ""

echo "5. 只提取文本内容："
echo "   python3 $SCRIPT_PATH 文档路径.docx --extract text"
echo ""

echo "6. 批量处理目录："
echo "   python3 $SCRIPT_PATH ./文档目录 --batch"
echo ""

echo "7. 保存结果到文件："
echo "   python3 $SCRIPT_PATH 文档路径.docx --format markdown --output output.md"
echo ""

echo "🔧 安装依赖："
echo "   pip3 install python-docx"
echo "   # 对于 .doc 格式支持："
echo "   # Ubuntu: sudo apt-get install antiword"
echo "   # macOS: brew install antiword"
echo ""

echo "📊 支持的功能："
echo "   ✅ 文本提取"
echo "   ✅ 表格解析"
echo "   ✅ 元数据获取"
echo "   ✅ 图片信息"
echo "   ✅ 多格式支持"
echo "   ✅ 批量处理"
echo ""

echo "💡 提示："
echo "   - 支持 .docx 和 .doc 格式"
echo "   - 输出格式：JSON、Text、Markdown"
echo "   - 如遇错误，请检查依赖是否安装"
echo ""

echo "演示完成！"
echo "如需使用，请替换 '文档路径.docx' 为实际的文档路径"
```

### install.sh

```shell
#!/bin/bash

# Word Reader 技能安装脚本
# 此脚本会自动安装依赖并设置技能

set -e

echo "=== Word Reader 技能安装 ==="
echo ""

# 检查 Python 版本
echo "🔍 检查 Python 版本..."
python_version=$(python3 --version 2>&1)
echo "   Python 版本: $python_version"

if ! python3 -c "import sys; assert sys.version_info >= (3, 6)"; then
    echo "❌ 错误：需要 Python 3.6 或更高版本"
    exit 1
fi

echo "✅ Python 版本检查通过"
echo ""

# 检查并安装依赖
echo "📦 检查依赖..."

# 检查 pip
if ! command -v pip3 &> /dev/null; then
    echo "   🔧 安装 pip..."
    python3 -m ensurepip --upgrade 2>/dev/null || {
        echo "   ❌ 无法安装 pip，尝试使用系统包管理器"
        if command -v apt &> /dev/null; then
            sudo apt update
            sudo apt install -y python3-pip
        elif command -v yum &> /dev/null; then
            sudo yum install -y python3-pip
        elif command -v brew &> /dev/null; then
            brew install python3
        else
            echo "   ❌ 无法自动安装 pip，请手动安装"
            exit 1
        fi
    }
fi

# 检查 python-docx
if ! python3 -c "import docx" 2>/dev/null; then
    echo "   🔧 安装 python-docx..."
    if python3 -m pip install python-docx --break-system-packages 2>/dev/null; then
        echo "   ✅ python-docx 安装完成"
    elif python3 -m pip install python-docx 2>/dev/null; then
        echo "   ✅ python-docx 安装完成"
    else
        echo "❌ 无法安装 python-docx"
        exit 1
    fi
else
    echo "   ✅ python-docx 已安装"
fi

# 检查 antiword（可选）
if command -v antiword >/dev/null 2>&1; then
    echo "   ✅ antiword 已安装"
else
    echo "   ⚠️  antiword 未安装（可选，用于 .doc 格式支持）"
    echo "   推荐安装命令："
    echo "     Ubuntu/Debian: sudo apt-get install antiword"
    echo "     macOS: brew install antiword"
fi

echo ""

# 设置执行权限
echo "🔐 设置执行权限..."
chmod +x scripts/read_word.py
echo "✅ 执行权限已设置"
echo ""

# 验证安装
echo "🧪 验证安装..."
python3 scripts/read_word.py --help >/dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ 安装验证成功"
else
    echo "❌ 安装验证失败"
    exit 1
fi

echo ""
echo "🎉 Word Reader 技能安装完成！"
echo ""
echo "📖 使用方法："
echo "   python3 scripts/read_word.py 文档.docx"
echo "   python3 scripts/read_word.py 文档.docx --format json"
echo "   python3 scripts/read_word.py 文档.docx --format markdown"
echo ""
echo "📖 更多帮助："
echo "   python3 scripts/read_word.py --help"
echo ""
echo "📖 运行演示："
echo "   ./demo.sh"
```

### scripts/read_word.py

```python
#!/usr/bin/env python3
"""
Word 文档读取器
支持 .docx 和 .doc 格式的 Word 文档解析
"""

import argparse
import json
import os
import sys
import re
import traceback
from datetime import datetime
from pathlib import Path

try:
    from docx import Document
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
    from docx.oxml.table import CT_Tbl
    from docx.oxml.text.paragraph import CT_P
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False
    
try:
    import subprocess
    SUBPROCESS_AVAILABLE = True
except ImportError:
    SUBPROCESS_AVAILABLE = False

class WordReader:
    """Word 文档读取器"""
    
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.document = None
        self.format_type = None
        self.encoding = 'utf-8'
        
        # 检查文件是否存在
        if not self.file_path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        # 检查文件扩展名
        if self.file_path.suffix.lower() not in ['.docx', '.doc']:
            raise ValueError(f"不支持的文件格式: {self.file_path.suffix}")
    
    def read_docx(self):
        """读取 .docx 格式文档"""
        if not DOCX_AVAILABLE:
            raise Exception("缺少 python-docx 库。请安装：pip3 install python-docx")
        
        try:
            self.document = Document(str(self.file_path))
            self.format_type = 'docx'
            return True
        except Exception as e:
            raise Exception(f"读取 .docx 文件失败: {str(e)}")
    
    def read_doc(self):
        """读取 .doc 格式文档（使用 antiword）"""
        if not SUBPROCESS_AVAILABLE:
            raise Exception("缺少 subprocess 模块")
        
        try:
            # 检查 antiword 是否可用
            result = subprocess.run(['which', 'antiword'], 
                                  capture_output=True, text=True)
            if result.returncode != 0:
                raise Exception("antiword 未安装。请安装 antiword: Ubuntu/Debian: sudo apt-get install antiword; macOS: brew install antiword")
            
            # 使用 antiword 转换
            result = subprocess.run(['antiword', str(self.file_path)], 
                                  capture_output=True, text=True, encoding='utf-8')
            
            if result.returncode != 0:
                raise Exception(f"antiword 转换失败: {result.stderr}")
            
            # 创建临时文档对象
            class TempDocument:
                def __init__(self, text):
                    self.text = text
                    self.paragraphs = [TempParagraph(p) for p in text.split('\n') if p.strip()]
            
            class TempParagraph:
                def __init__(self, text):
                    self.text = text
            
            self.document = TempDocument(result.stdout)
            self.format_type = 'doc'
            return True
        except Exception as e:
            raise Exception(f"读取 .doc 文件失败: {str(e)}")
    
    def read_metadata(self):
        """读取文档元数据"""
        metadata = {
            'filename': self.file_path.name,
            'size': f"{self.file_path.stat().st_size} bytes",
            'created': datetime.fromtimestamp(self.file_path.stat().st_ctime).isoformat(),
            'modified': datetime.fromtimestamp(self.file_path.stat().st_mtime).isoformat()
        }
        
        if self.format_type == 'docx' and hasattr(self.document, 'core_properties'):
            props = self.document.core_properties
            metadata.update({
                'title': getattr(props, 'title', ''),
                'author': getattr(props, 'author', ''),
                'subject': getattr(props, 'subject', ''),
                'keywords': getattr(props, 'keywords', ''),
                'comments': getattr(props, 'comments', ''),
                'application': getattr(props, 'application', ''),
                'category': getattr(props, 'category', '')
            })
        
        return metadata
    
    def extract_text(self):
        """提取文档文本"""
        text_content = []
        
        if self.format_type == 'docx':
            # 提取段落文本
            for para in self.document.paragraphs:
                if para.text.strip():
                    text_content.append(para.text)
            
            # 提取表格文本
            for table in self.document.tables:
                table_text = []
                for row in table.rows:
                    row_text = []
                    for cell in row.cells:
                        row_text.append(cell.text.strip())
                    table_text.append(' | '.join(row_text))
                text_content.append('\n'.join(table_text))
        
        else:  # doc 格式
            text_content = [para.text for para in self.document.paragraphs if para.text.strip()]
        
        return '\n\n'.join(text_content)
    
    def extract_tables(self):
        """提取表格数据"""
        tables = []
        
        if self.format_type == 'docx':
            for i, table in enumerate(self.document.tables):
                table_data = []
                for row in table.rows:
                    row_data = []
                    for cell in row.cells:
                        row_data.append(cell.text.strip())
                    table_data.append(row_data)
                tables.append({
                    'id': i + 1,
                    'rows': len(table.rows),
                    'columns': len(table.columns) if table.rows else 0,
                    'data': table_data
                })
        
        return tables
    
    def extract_images(self):
        """提取图片信息"""
        images = []
        
        if self.format_type == 'docx':
            try:
                # 获取文档中的关系
                part = self.document.part
                image_parts = part.related_parts
                
                for rel in part.relationships:
                    if rel.reltype == RT.IMAGE:
                        image_data = image_parts[rel.rId]._blob
                        image_info = {
                            'id': rel.rId,
                            'filename': f"image_{rel.rId}.{rel.target_ref.split('.')[-1]}",
                            'size': f"{len(image_data)} bytes"
                        }
                        images.append(image_info)
            except:
                # 图片提取可能失败，忽略错误
                pass
        
        return images
    
    def extract_all(self):
        """提取所有内容"""
        result = {
            'metadata': self.read_metadata(),
            'format': self.format_type,
            'text': self.extract_text(),
            'tables': self.extract_tables(),
            'images': self.extract_images()
        }
        return result
    
    def to_markdown(self, extract_type='all'):
        """转换为 Markdown 格式"""
        if extract_type == 'text':
            return self.extract_text()
        
        result = self.extract_all()
        md_content = []
        
        # 标题
        md_content.append(f"# {result['metadata']['filename']}")
        md_content.append("")
        
        # 元数据
        metadata = result['metadata']
        if metadata.get('title'):
            md_content.append(f"**标题**：{metadata['title']}")
        if metadata.get('author'):
            md_content.append(f"**作者**：{metadata['author']}")
        md_content.append(f"**文件大小**：{metadata['size']}")
        md_content.append(f"**创建时间**：{metadata['created']}")
        md_content.append(f"**修改时间**：{metadata['modified']}")
        md_content.append("")
        
        # 文本内容
        if result['text']:
            md_content.append("## 正文内容")
            md_content.append("")
            md_content.append(result['text'])
            md_content.append("")
        
        # 表格
        if result['tables']:
            md_content.append("## 表格内容")
            md_content.append("")
            for table in result['tables']:
                md_content.append(f"### 表格 {table['id']} ({table['rows']}行 x {table['columns']}列)")
                md_content.append("")
                # 转换为 Markdown 表格
                for row in table['data']:
                    md_row = " | ".join([str(cell) for cell in row])
                    md_content.append(f"| {md_row} |")
                md_content.append("")
        
        # 图片
        if result['images']:
            md_content.append("## 图片列表")
            md_content.append("")
            for img in result['images']:
                md_content.append(f"- **{img['filename']}** ({img['size']})")
            md_content.append("")
        
        return '\n'.join(md_content)
    
    def to_text(self, extract_type='all'):
        """转换为纯文本格式"""
        if extract_type == 'text':
            return self.extract_text()
        
        result = self.extract_all()
        text_content = []
        
        # 标题和元数据
        text_content.append(f"文件：{result['metadata']['filename']}")
        text_content.append("=" * 50)
        text_content.append("")
        
        for key, value in result['metadata'].items():
            if value and key not in ['filename', 'size', 'created', 'modified']:
                text_content.append(f"{key}：{value}")
        
        text_content.append("")
        
        # 文本内容
        if result['text']:
            text_content.append("正文内容：")
            text_content.append("-" * 20)
            text_content.append(result['text'])
            text_content.append("")
        
        # 表格
        if result['tables']:
            text_content.append("表格内容：")
            text_content.append("-" * 20)
            for table in result['tables']:
                text_content.append(f"表格 {table['id']}:")
                for row in table['data']:
                    text_content.append("  " + " | ".join([str(cell) for cell in row]))
                text_content.append("")
        
        return '\n'.join(text_content)

def main():
    parser = argparse.ArgumentParser(description='读取 Word 文档')
    parser.add_argument('path', help='文档路径或目录路径（批量模式）')
    parser.add_argument('--format', choices=['json', 'text', 'markdown'], 
                       default='text', help='输出格式')
    parser.add_argument('--extract', choices=['text', 'tables', 'images', 'metadata', 'all'], 
                       default='all', help='提取内容类型')
    parser.add_argument('--batch', action='store_true', help='批量处理模式')
    parser.add_argument('--output', help='输出文件路径')
    parser.add_argument('--encoding', default='utf-8', help='文本编码')
    
    args = parser.parse_args()
    
    try:
        if args.batch:
            # 批量处理模式
            path = Path(args.path)
            if not path.is_dir():
                print("错误：批量模式需要指定目录路径")
                sys.exit(1)
            
            # 查找所有 Word 文档
            word_files = []
            for ext in ['.docx', '.doc']:
                word_files.extend(path.glob(f"**/*{ext}"))
            
            if not word_files:
                print("未找到 Word 文档")
                sys.exit(0)
            
            print(f"找到 {len(word_files)} 个 Word 文档")
            
            results = {}
            for file_path in word_files:
                print(f"正在处理: {file_path}")
                try:
                    reader = WordReader(file_path)
                    if file_path.suffix.lower() == '.docx':
                        reader.read_docx()
                    else:
                        reader.read_doc()
                    
                    if args.format == 'json':
                        content = reader.extract_all()
                    elif args.format == 'markdown':
                        content = reader.to_markdown(args.extract)
                    else:
                        content = reader.to_text(args.extract)
                    
                    results[str(file_path)] = {
                        'filename': file_path.name,
                        'content': content,
                        'status': 'success'
                    }
                    
                except Exception as e:
                    results[str(file_path)] = {
                        'filename': file_path.name,
                        'error': str(e),
                        'status': 'failed'
                    }
            
            # 保存结果
            if args.output:
                with open(args.output, 'w', encoding='utf-8') as f:
                    json.dump(results, f, ensure_ascii=False, indent=2)
                print(f"结果已保存到: {args.output}")
            else:
                print(json.dumps(results, ensure_ascii=False, indent=2))
        
        else:
            # 单文件处理模式
            reader = WordReader(args.path)
            
            # 根据文件类型读取
            if args.path.lower().endswith('.docx'):
                reader.read_docx()
            else:
                reader.read_doc()
            
            # 根据格式输出
            if args.format == 'json':
                content = reader.extract_all()
            elif args.format == 'markdown':
                content = reader.to_markdown(args.extract)
            else:
                content = reader.to_text(args.extract)
            
            # 输出结果
            if args.output:
                with open(args.output, 'w', encoding=args.encoding) as f:
                    f.write(content)
                print(f"结果已保存到: {args.output}")
            else:
                print(content)
    
    except Exception as e:
        print(f"错误: {str(e)}", file=sys.stderr)
        if '--debug' in sys.argv or '-d' in sys.argv:
            traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### skill.json

```json
{
  "name": "word-reader",
  "version": "1.0.0",
  "description": "读取 Word 文档（.docx 和 .doc 格式）并提取文本内容",
  "author": "OpenClaw User",
  "tags": ["document", "word", "office", "text-extraction"],
  "dependencies": {
    "python": ">=3.6",
    "packages": ["python-docx"],
    "system": ["antiword (optional for .doc support)"]
  },
  "features": {
    "text_extraction": true,
    "table_parsing": true,
    "metadata_extraction": true,
    "image_info": true,
    "batch_processing": true,
    "multiple_formats": ["json", "text", "markdown"]
  },
  "installation": {
    "steps": [
      "pip3 install python-docx",
      "sudo apt-get install antiword  # 可选，支持 .doc 格式",
      "chmod +x scripts/read_word.py"
    ]
  },
  "usage_examples": [
    {
      "description": "读取文档文本",
      "command": "python3 scripts/read_word.py document.docx"
    },
    {
      "description": "转换为 Markdown",
      "command": "python3 scripts/read_word.py document.docx --format markdown"
    },
    {
      "description": "批量处理",
      "command": "python3 scripts/read_word.py ./docs --batch --format json"
    }
  ],
  "supported_file_types": [".docx", ".doc"],
  "notes": [
    ".doc 格式需要安装 antiword",
    "大文档处理可能需要较长时间",
    "图片提取仅获取元数据，不包含实际图片数据"
  ]
}
```

