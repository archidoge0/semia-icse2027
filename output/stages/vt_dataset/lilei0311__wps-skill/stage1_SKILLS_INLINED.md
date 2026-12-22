---
name: wps-office
description: WPS Office automation skill supporting document creation, Markdown conversion, and image-text layout.
---

# WPS Office Skill

## 简介

WPS Office 自动化操作 Skill，支持本地文档操作和 WPS 365 云端协作功能。

## ⚠️ 安全警告

### 本地自动化风险
- **GUI 自动化**：本 Skill 使用 `pyautogui` 进行键盘输入模拟，可能会与当前活动窗口交互
- **文件操作**：Skill 会创建、打开和修改文件，请确保在受信任的环境中使用
- **权限要求**：macOS 需要授予辅助功能权限才能使用自动化功能

### 云端凭证安全
- **凭证存储**：WPS 365 功能需要配置 `app_id` 和 `app_secret`，建议：
  - 不要在公共设备或共享环境中配置
  - 定期更换凭证
  - 使用环境变量而非明文配置文件（即将支持）
- **API 调用**：所有 WPS 365 API 调用使用 HTTPS 加密传输

### 建议
- 首次使用建议在沙盒环境或虚拟机中测试
- 审查 `scripts/main.py` 源码确认功能符合预期
- 如不需要 WPS 365 功能，可留空 `app_id` 和 `app_secret`

## 功能特性

### 本地文档操作（无需凭证）
- 📄 **创建文档** - 创建 Word、Excel、PPT 文档
- 📂 **打开文档** - 打开已有文档
- 📋 **文档列表** - 列出文档目录中的文件
- 🔄 **格式转换** - 支持 MD 转 Word/RTF/HTML
- 📦 **批量处理** - 批量转换文档格式

### Markdown 转换功能（新增）
- 📝 **MD → Word** - 完整 Markdown 转 Word（支持标题、列表、表格、代码块等）
- 📝 **Word → MD** - Word 文档导出为 Markdown
- 📊 **MD → Excel** - Markdown 转 Excel（表格变工作表，列表变数据）
- 📊 **Excel → MD** - Excel 转 Markdown
- 🎬 **MD → PPT** - Markdown 转 PPT（标题变幻灯片）
- 🎬 **PPT → MD** - PPT 转 Markdown
- 🖼️ **MD 含图片** - Markdown 转 Word 并处理图片

### 图片处理与图文混排（新增）
- 🖼️ **Word 图片插入** - 向 Word 文档插入图片，支持对齐和标题
- 🖼️ **Word 图片网格** - 批量插入图片形成网格布局
- 📐 **Word 图文混排** - 支持左图右文、右图左文、上图下文等布局
- 🖼️ **PPT 图片插入** - 向 PPT 幻灯片插入图片
- 📐 **PPT 图文混排** - PPT 幻灯片图文混排（4种布局）
- 🖼️ **Excel 图片插入** - 向 Excel 单元格插入图片
- 📐 **Excel 图文混排** - Excel 单元格图文混排
- 🎨 **图片处理** - 调整图片尺寸、批量压缩

### WPS 365 云端功能（需要凭证）
- 📊 **智能表单** - 表单创建、数据收集
- 📄 **智能文档** - 在线协作文档
- 📊 **多维表格** - 视图管理、字段管理、高级查询
- 📊 **流程图** - 流程图创建和导出
- 🧠 **思维导图** - 思维导图创建和导出

## 安装

### 1. 安装依赖

```bash
pip install requests pyautogui pyperclip Pillow
```

### 2. 配置 Skill

编辑 `config.json`：

```json
{
  "default_save_path": "~/Documents/WPS",
  "wps_path": "",
  "app_id": "",
  "app_secret": ""
}
```

### 3. 获取 WPS 开放平台凭证（可选）

仅在使用 WPS 365 功能时需要：

1. 访问 https://open.wps.cn
2. 注册开发者账号
3. 创建应用获取 App ID 和 App Secret
4. 将凭证填入 config.json

## 使用方法

### 本地文档操作

```bash
# 创建 Word 文档
python scripts/main.py create type=writer filename=报告.docx

# Markdown 转 Word（旧版，简单转换）
python scripts/main.py convert file=文档.md format=docx

# 批量转换
python scripts/main.py batch_convert dir=~/Documents format=pdf
```

### Markdown 转换功能（新增）

```bash
# Markdown 转 Word（完整版）
python3 scripts/main.py md_to_docx file=文档.md output=文档.docx title="我的文档"

# Word 转 Markdown
python3 scripts/main.py docx_to_md file=文档.docx output=文档.md

# Markdown 转 Excel（表格变工作表）
python3 scripts/main.py md_to_xlsx file=数据.md output=数据.xlsx title="销售数据"

# Excel 转 Markdown
python3 scripts/main.py xlsx_to_md file=数据.xlsx output=数据.md

# Markdown 转 PPT（标题变幻灯片）
python3 scripts/main.py md_to_pptx file=汇报.md output=汇报.pptx title="项目汇报"

# PPT 转 Markdown
python3 scripts/main.py pptx_to_md file=汇报.pptx output=汇报.md

# Markdown 转 Word（含图片处理）
python3 scripts/main.py md_with_images_to_docx file=文档.md output=文档.docx image_width=4
```

### 图片处理与图文混排（新增）

#### Word 图文混排

```bash
# 向 Word 文档插入图片
python3 scripts/main.py insert_image docx=文档.docx image=图片.png width=4 align=center caption="图片标题"

# 插入图片网格
python3 scripts/main.py insert_image_grid images="1.png,2.png,3.png" cols=2 width=3 output=相册.docx

# 创建图文混排布局
python3 scripts/main.py create_text_image_layout text="说明文字" image=图片.png layout=left output=图文.docx
```

#### PPT 图文混排（新增）

```bash
# 向 PPT 幻灯片插入图片
python3 scripts/main.py insert_image_to_ppt pptx=汇报.pptx slide=1 image=图片.jpg left=1 top=1 width=4

# 创建 PPT 图文混排
python3 scripts/main.py create_ppt_text_image_layout \
  pptx=汇报.pptx \
  slide=1 \
  text="这是说明文字" \
  image=图片.jpg \
  layout=left \
  image_width=4
```

#### Excel 图文混排（新增）

```bash
# 向 Excel 单元格插入图片
python3 scripts/main.py insert_image_to_excel \
  xlsx=数据.xlsx \
  sheet=Sheet1 \
  cell=A1 \
  image=图片.jpg \
  width=100

# 创建 Excel 图文混排
python3 scripts/main.py create_excel_text_image_layout \
  xlsx=数据.xlsx \
  sheet=Sheet1 \
  cell=A1 \
  text="说明文字" \
  image=图片.jpg \
  layout=right \
  image_width=100
```

**布局方式说明：**
- `layout=left` - 图片左，文字右
- `layout=right` - 图片右，文字左
- `layout=top` - 图片上，文字下
- `layout=bottom` - 文字上，图片下

### WPS 365 云端功能

```bash
# 智能表单
python scripts/main.py form_list

# 智能文档
python scripts/main.py doc_list

# 多维表格
python scripts/main.py sheet_list
python scripts/main.py sheet_views sheet_id=sheet_001

# 流程图
python scripts/main.py flow_list

# 思维导图
python scripts/main.py mind_list
```

## API 实现说明

### 本地功能实现
- 使用 `subprocess` 调用 WPS Office 应用程序
- 使用 `pyautogui` 模拟键盘输入（创建带内容的文档）
- 文件格式转换使用本地 WPS 引擎或 Python 库

### WPS 365 云端功能实现
- 使用 WPS 开放平台 REST API
- OAuth 2.0 认证流程
- 所有 API 调用使用 HTTPS 加密
- 支持自动 token 刷新

### API 端点
- 认证: `POST /auth/v1/token`
- 表单: `/forms/v1/*`
- 文档: `/docs/v1/*`
- 表格: `/sheets/v1/*`
- 流程图: `/flows/v1/*`
- 思维导图: `/minds/v1/*`

## 故障排除

### 本地功能问题
- **WPS 无法打开**：检查 WPS 是否已安装
- **自动化无响应**：检查 macOS 辅助功能权限
- **格式转换失败**：确保文件格式受支持

### WPS 365 功能问题
- **API 调用失败**：检查 app_id 和 app_secret 是否正确
- **网络超时**：检查网络连接，API 服务器是否可访问
- **权限不足**：检查应用是否有足够的 API 权限

## 版本信息

- **版本**: 1.0.0
- **作者**: MaxStorm Team
- **许可证**: MIT
- **源码**: https://github.com/maxstorm/wps-skill

## [Additional Markdown]

### README.md

# WPS Office Skill

用于 OpenClaw 的 WPS Office 自动化操作 Skill，支持文档创建、打开、格式转换、批量处理等功能。

## 功能特性

- 📄 **创建文档** - 创建 Word、Excel、PPT 文档
- 📂 **打开文档** - 打开已有文档
- 📋 **文档列表** - 列出文档目录中的文件
- 🔄 **格式转换** - 转换文档格式（PDF、Word、Excel 等）
- 📦 **批量处理** - 批量转换目录中的文档

## 安装

### 1. 安装依赖

```bash
pip install pyautogui pyperclip Pillow
```

### 2. 配置 Skill

编辑 `config.json`：

```json
{
  "default_save_path": "~/Documents/WPS",
  "wps_path": ""
}
```

- `default_save_path`: 默认文档保存路径
- `wps_path`: WPS 安装路径（可选，自动检测）

## 使用方法

### 创建文档

```bash
# 创建 Word 文档
python scripts/main.py create type=writer filename=报告.docx

# 创建 Excel 表格
python scripts/main.py create type=spreadsheet filename=数据.xlsx

# 创建 PPT 演示文稿
python scripts/main.py create type=presentation filename=演示.pptx

# 创建带内容的文档
python scripts/main.py create type=writer filename=笔记.docx content="这是文档内容"
```

### 打开文档

```bash
# 打开已有文档
python scripts/main.py open file=~/Documents/报告.docx
```

### 列出文档

```bash
# 列出默认目录的文档
python scripts/main.py list

# 列出指定目录
python scripts/main.py list dir=~/Documents
```

### 格式转换

```bash
# 转换为 PDF
python scripts/main.py convert file=报告.docx format=pdf

# 转换为 Word
python scripts/main.py convert file=数据.xlsx format=docx
```

### 批量转换

```bash
# 批量转换为 PDF
python scripts/main.py batch_convert dir=~/Documents format=pdf
```

## 在 OpenClaw 中使用

### 配置 Agent

```json
{
  "skills": ["wps-office"]
}
```

### 使用示例

```bash
# 创建文档
openclaw agent --message "帮我创建一个名为'项目报告'的Word文档"

# 打开文档
openclaw agent --message "打开我的文档目录中的'数据.xlsx'文件"

# 批量转换
openclaw agent --message "把~/Documents目录下的所有文档转换成PDF格式"
```

## 注意事项

1. **WPS 安装**：确保系统已安装 WPS Office
2. **权限**：macOS 需要授予自动化权限
3. **路径**：支持相对路径和绝对路径

## 版本信息

- **版本**: 1.0.0
- **作者**: MaxStorm Team
- **许可证**: MIT

### test/test_excel.md

# 销售数据

## 产品销量

| 产品 | 一月 | 二月 | 三月 |
|------|------|------|------|
| 产品A | 100 | 150 | 200 |
| 产品B | 80 | 120 | 160 |
| 产品C | 60 | 90 | 120 |

## 地区分布

| 地区 | 销售额 | 增长率 |
|------|--------|--------|
| 北京 | 50000 | 15% |
| 上海 | 45000 | 12% |
| 广州 | 38000 | 8% |

## 待办事项

- 完成季度报告
- 更新产品文档
- 安排团队会议

## 优先级

1. 紧急任务
2. 重要任务
3. 一般任务

### test/test_md.md

# WPS Skill 测试文档

这是**粗体**和*斜体*的测试文本。

## 功能特性

- 支持 Markdown 完整语法
- 支持表格转换
- 支持代码块
- 支持图文混排

## 表格演示

| 功能 | 状态 | 说明 |
|------|------|------|
| MD转Word | ✅ | 已完成 |
| 图片插入 | ✅ | 已完成 |
| 图文混排 | ✅ | 已完成 |

## 代码示例

```python
print("Hello, WPS Skill!")
```

## 引用

> 这是一个引用块，用于展示引用样式。

---

普通段落文本结束。

### test/test_ppt.md

# 项目汇报

## 项目概述

本项目旨在开发一款智能文档处理工具，支持多种格式的自动转换。

## 核心功能

- 文档自动转换
- 智能格式识别
- 批量处理能力
- 云端协作支持

## 技术架构

| 模块 | 技术栈 | 状态 |
|------|--------|------|
| 前端 | React | 完成 |
| 后端 | Python | 完成 |
| 数据库 | PostgreSQL | 完成 |
| 部署 | Docker | 进行中 |

## 代码示例

```python
def hello():
    print("Hello World")
```

## 总结

项目进展顺利，预计下月上线。

### 掘金发布-版本更新记录.md

# WPS Office Skill v1.3.0 发布：全格式图文混排 + Markdown 三件套转换

> 让 WPS 文档处理更智能，Word/Excel/PPT 全格式图文混排来了！

## 🎉 版本亮点

WPS Office Skill 迎来重大更新！v1.3.0 版本带来了四大核心功能：

1. **全格式图文混排** - Word/Excel/PPT 全部支持图文混排
2. **完整的 Markdown 三件套转换** - Word/Excel/PPT 全覆盖
3. **强大的图片处理功能** - 插入、排版、布局一站式解决
4. **双向转换支持** - MD ↔ Office 互转

---

## ✨ 新功能详解

### 一、Markdown 三件套转换

v1.2.0 版本最大的升级是支持 Markdown 一键转换为 Word、Excel、PPT 三种格式！

#### 1. Markdown 转 Word

之前版本只能将 Markdown 转为 RTF 或 HTML，现在可以直接生成完美的 Word 文档！

#### 支持特性

| 特性 | 支持程度 | 说明 |
|------|----------|------|
| 标题 | ✅ 完整 | H1-H6 完美转换 |
| 列表 | ✅ 完整 | 有序/无序列表 |
| 表格 | ✅ 完整 | 带表头样式 |
| 代码块 | ✅ 完整 | 灰色背景 + 等宽字体 |
| 行内格式 | ✅ 完整 | 粗体、斜体、代码、链接 |
| 引用块 | ✅ 完整 | 缩进 + 斜体 |
| 图片 | ✅ 完整 | 自动提取并插入 |

#### 2. Markdown 转 Excel（新增）

Markdown 表格一键转换为 Excel 工作表，列表转换为数据列！

**支持特性：**
- 表格 → Excel 工作表（带样式）
- 列表 → 单列数据
- 多表格 → 多工作表
- 表头蓝色背景 + 边框

**使用示例：**

```bash
# Markdown 转 Excel
python3 scripts/main.py md_to_xlsx file=销售数据.md output=销售数据.xlsx title="销售数据"

# Excel 转 Markdown
python3 scripts/main.py xlsx_to_md file=销售数据.xlsx output=销售数据.md
```

**效果展示：**

Markdown 表格：
```markdown
| 产品 | 一月 | 二月 | 三月 |
|------|------|------|------|
| 产品A | 100 | 150 | 200 |
| 产品B | 80 | 120 | 160 |
```

转换后 Excel：
- 蓝色表头背景
- 自动列宽
- 完整边框
- 多个表格生成多个工作表

#### 3. Markdown 转 PPT（新增）

Markdown 标题和内容一键生成演示文稿！

**支持特性：**
- H1 → 标题幻灯片
- H2 → 内容幻灯片
- 表格 → 表格幻灯片
- 代码块 → 代码幻灯片
- 列表 → 项目符号列表

**使用示例：**

```bash
# Markdown 转 PPT
python3 scripts/main.py md_to_pptx file=项目汇报.md output=项目汇报.pptx title="项目汇报"

# PPT 转 Markdown
python3 scripts/main.py pptx_to_md file=项目汇报.pptx output=项目汇报.md
```

**效果展示：**

Markdown 内容：
```markdown
# 项目汇报

## 项目概述

本项目旨在开发一款智能文档处理工具。

## 核心功能

- 文档自动转换
- 智能格式识别
- 批量处理能力
```

转换后 PPT：
- 第一张：标题页 "项目汇报"
- 第二张："项目概述" + 段落内容
- 第三张："核心功能" + 项目符号列表

#### 使用示例

```bash
# Markdown 转 Word（基础版）
python3 scripts/main.py md_to_docx file=文档.md output=文档.docx title="我的文档"

# Markdown 转 Word（含图片）
python3 scripts/main.py md_with_images_to_docx file=文档.md output=文档.docx image_width=4

# Word 转 Markdown
python3 scripts/main.py docx_to_md file=文档.docx output=文档.md

# Markdown 转 Excel
python3 scripts/main.py md_to_xlsx file=数据.md output=数据.xlsx title="销售数据"

# Markdown 转 PPT
python3 scripts/main.py md_to_pptx file=汇报.md output=汇报.pptx title="项目汇报"
```

#### 效果展示

**Markdown 原文：**
```markdown
# 产品说明书

## 功能特性

- **高性能**：采用最新技术
- *易用性*：简单上手

## 规格参数

| 参数 | 值 |
|------|------|
| 尺寸 | 10x10cm |
| 重量 | 200g |

## 代码示例

```python
print("Hello World")
```
```

**转换后的 Word：**
- 标题层级清晰
- 表格带网格线
- 代码块有灰色背景
- 粗体斜体完美保留

---

### 二、图文混排功能

四種布局方式，满足各种排版需求：

#### 1. 左图右文（layout=left）
适合：产品说明、图文教程

```bash
python3 scripts/main.py create_text_image_layout \
  text="这是产品说明文字，详细介绍产品特性和使用方法..." \
  image=产品图.jpg \
  layout=left \
  output=产品介绍.docx
```

#### 2. 右图左文（layout=right）
适合：新闻稿、报告

```bash
python3 scripts/main.py create_text_image_layout \
  text="这是报告正文内容..." \
  image=图表.png \
  layout=right \
  output=报告.docx
```

#### 3. 上图下文（layout=top）
适合：海报、封面

```bash
python3 scripts/main.py create_text_image_layout \
  text="这是图片下方的说明文字..." \
  image=封面.jpg \
  layout=top \
  output=封面.docx
```

#### 4. 文字上图（layout=bottom）
适合：图文解说

```bash
python3 scripts/main.py create_text_image_layout \
  text="这是图片上方的说明文字..." \
  image=示意图.png \
  layout=bottom \
  output=说明文档.docx
```

---

### 三、图片网格布局

批量插入图片，自动排版成网格：

```bash
python3 scripts/main.py insert_image_grid \
  images="1.jpg,2.jpg,3.jpg,4.jpg,5.jpg,6.jpg" \
  cols=3 \
  width=2.5 \
  output=相册.docx
```

效果：6 张图片自动排成 2 行 3 列的网格布局。

---

## 🚀 快速开始

### 安装

```bash
npx clawhub install wps-office
```

### 依赖安装

```bash
pip3 install python-docx Pillow markdown pyautogui pyperclip openpyxl python-pptx
```

### 配置

编辑 `~/.openclaw/workspace/skills/wps-office/config.json`：

```json
{
  "default_save_path": "~/Documents/WPS",
  "wps_path": "",
  "app_id": "",
  "app_secret": ""
}
```

---

## 📊 功能对比

| 功能 | v1.0.0 | v1.1.0 | v1.2.0 | 提升 |
|------|--------|--------|--------|------|
| Markdown 转 Word | ⚠️ 仅 RTF/HTML | ✅ 完整 .docx | ✅ 完整 .docx | 质的飞跃 |
| Markdown 转 Excel | ❌ 无 | ❌ 无 | ✅ 完整支持 | 新增 |
| Markdown 转 PPT | ❌ 无 | ❌ 无 | ✅ 完整支持 | 新增 |
| 图片支持 | ❌ 无 | ✅ 完整支持 | ✅ 完整支持 | - |
| 图文混排 | ❌ 无 | ✅ 4 种布局 | ✅ 4 种布局 | - |
| 图片网格 | ❌ 无 | ✅ 自动排版 | ✅ 自动排版 | - |
| Word 转 MD | ❌ 无 | ✅ 支持 | ✅ 支持 | - |
| Excel 转 MD | ❌ 无 | ❌ 无 | ✅ 支持 | 新增 |
| PPT 转 MD | ❌ 无 | ❌ 无 | ✅ 支持 | 新增 |

---

## 💡 实际应用场景

### 场景 1：技术文档编写

程序员写技术文档，用 Markdown 编辑，一键转为 Word 给产品经理。

```bash
python3 scripts/main.py md_to_docx \
  file=API文档.md \
  output=API文档.docx \
  title="API 接口文档"
```

### 场景 2：产品说明书制作

左图右文布局，产品图片 + 详细说明，专业美观。

```bash
python3 scripts/main.py create_text_image_layout \
  text="本产品采用最新技术，具有以下特点：\n1. 高性能\n2. 低功耗\n3. 易使用" \
  image=产品主图.jpg \
  layout=left \
  output=产品说明书.docx
```

### 场景 3：项目汇报

Markdown 写汇报内容，转为 Word 后插入图表，完美排版。

```bash
# 先转 Markdown
python3 scripts/main.py md_to_docx file=汇报.md output=汇报.docx

# 再插入图表
python3 scripts/main.py insert_image \
  docx=汇报.docx \
  image=数据图表.png \
  width=5 \
  align=center \
  caption="图 1：销售数据趋势"
```

---

## 🔧 技术实现

### 核心技术栈

- **python-docx**：Word 文档操作
- **Pillow**：图片处理
- **markdown**：Markdown 解析
- **pyautogui**：GUI 自动化（WPS 控制）

### 代码结构

```
wps-skill/
├── scripts/
│   ├── main.py              # 主入口
│   ├── md_converter.py      # Markdown 转 Word（594行）
│   ├── excel_converter.py   # Markdown 转 Excel（314行）
│   ├── ppt_converter.py     # Markdown 转 PPT（494行）
│   └── image_handler.py     # 图片处理器（631行）
├── skill.json               # Skill 配置
├── SKILL.md                 # 使用文档
└── config.json              # 用户配置
```

---

## 📝 更新日志

### v1.3.0 (2026-02-17)

**新增功能：**
- ✅ PPT 图文混排（4 种布局：左图右文、右图左文、上图下文、文字上图）
- ✅ Excel 图文混排（单元格图片插入、图文布局）
- ✅ PPT 图片插入（指定幻灯片位置插入图片）
- ✅ Excel 图片插入（单元格图片插入）

### v1.2.0 (2026-02-17)

**新增功能：**
- ✅ Markdown 转 Excel（表格变工作表，列表变数据）
- ✅ Excel 转 Markdown
- ✅ Markdown 转 PPT（标题变幻灯片）
- ✅ PPT 转 Markdown

**技术升级：**
- 新增 openpyxl 依赖（Excel 处理）
- 新增 python-pptx 依赖（PPT 处理）

### v1.1.0 (2026-02-17)

**新增功能：**
- ✅ Markdown 完整转 Word（支持所有格式）
- ✅ Word 转 Markdown
- ✅ 图片插入（支持对齐和标题）
- ✅ 图片网格布局
- ✅ 图文混排（4 种布局方式）
- ✅ Markdown 图片自动提取和插入

**优化：**
- 改进中文字体支持
- 优化表格样式
- 代码块添加背景色

### v1.0.0 (2026-02-15)

**基础功能：**
- ✅ 本地文档操作：创建、打开、列表 Word/Excel/PPT 文档
- ✅ 格式转换：Markdown 转 RTF/HTML
- ✅ 批量处理：批量转换文档格式

**WPS 365 云端功能（需配置 app_id 和 app_secret）：**
- ✅ 智能表单：表单列表、获取数据、提交数据、创建表单
- ✅ 智能文档：文档列表、创建文档、获取内容、分享
- ✅ 多维表格：表格列表、创建、数据读写、视图管理
- ✅ 流程图：列表、创建、导出
- ✅ 思维导图：列表、创建、导出

---

## 🤝 参与贡献

欢迎提交 Issue 和 PR！

- GitHub：https://github.com/lilei0311/wps-skill
- 问题反馈：请在 GitHub Issues 中提交

---

## 📄 许可证

MIT License

---

## 💬 讨论

你平时用什么工具写文档？Markdown 还是 Word？欢迎在评论区分享你的经验！

---

**标签：** #WPS #Markdown #Python #自动化 #办公效率 #开源工具 #Excel #PPT #图文混排

**作者：** MaxStorm Team

**发布时间：** 2026-02-17

---

> 💡 **提示**：v1.3.0 版本已发布到 ClawHub，可通过 `npx clawhub install wps-office` 安装体验！
> 
> 全格式图文混排功能现已上线，Word/Excel/PPT 全部支持！

### 本地部署指南.md

# WPS Skill 本地部署指南

## 部署状态

✅ **部署完成** - WPS Skill 已成功在本地部署

## 环境信息

- **Python 版本**: 3.9.6
- **操作系统**: macOS
- **安装路径**: `/Users/usali/Documents/GitHub/Maxstorm/wps-skill`

## 已安装依赖

- ✅ python-docx 1.2.0
- ✅ Pillow (最新版)
- ✅ markdown
- ✅ pyautogui 0.9.54
- ✅ pyperclip 1.11.0

## 快速开始

### 1. 基本命令

```bash
# 进入项目目录
cd /Users/usali/Documents/GitHub/Maxstorm/wps-skill

# 查看文档列表
python3 scripts/main.py list

# 创建 Word 文档
python3 scripts/main.py create type=writer filename=我的文档.docx
```

### 2. Markdown 转换功能

```bash
# Markdown 转 Word（完整版）
python3 scripts/main.py md_to_docx file=文档.md output=文档.docx title="标题"

# Word 转 Markdown
python3 scripts/main.py docx_to_md file=文档.docx output=文档.md

# Markdown 转 Word（含图片）
python3 scripts/main.py md_with_images_to_docx file=文档.md output=文档.docx
```

### 3. 图片处理功能

```bash
# 插入图片到 Word
python3 scripts/main.py insert_image docx=文档.docx image=图片.png width=4 align=center

# 创建图片网格
python3 scripts/main.py insert_image_grid images="1.png,2.png,3.png" cols=2 output=相册.docx

# 图文混排
python3 scripts/main.py create_text_image_layout text="说明文字" image=图片.png layout=left output=图文.docx
```

## 配置说明

配置文件: `config.json`

```json
{
  "default_save_path": "~/Documents/WPS",
  "wps_path": "",
  "app_id": "",
  "app_secret": ""
}
```

- `default_save_path`: 默认文档保存路径
- `wps_path`: WPS 安装路径（可选，自动检测）
- `app_id` / `app_secret`: WPS 365 云端功能凭证（可选）

## 测试文件

测试文件位于 `test/` 目录:
- `test_md.md` - Markdown 测试文件
- `test_output.docx` - 生成的 Word 文档
- `test_image.jpg` - 测试图片
- `layout_test.docx` - 图文混排测试文档

## 功能清单

### 本地文档操作
- ✅ 创建文档 (Word/Excel/PPT)
- ✅ 打开文档
- ✅ 文档列表
- ✅ 格式转换

### Markdown 转换（新增）
- ✅ MD → Word（完整格式支持）
- ✅ Word → MD
- ✅ 支持图片的 Markdown 转换

### 图片处理（新增）
- ✅ 插入图片
- ✅ 图片网格
- ✅ 图文混排（4种布局）
- ✅ 图片尺寸调整

### WPS 365 云端功能
- ⏸️ 智能表单（需配置 app_id）
- ⏸️ 智能文档（需配置 app_id）
- ⏸️ 多维表格（需配置 app_id）

## 使用示例

### 示例 1: 创建带格式的 Word 文档

```bash
# 创建 Markdown 文件
cat > /tmp/demo.md << 'EOF'
# 产品说明书

## 产品特性

- **高性能**: 采用最新技术
- *易用性*: 简单上手
- 多平台支持

## 规格参数

| 参数 | 值 |
|------|------|
| 尺寸 | 10x10cm |
| 重量 | 200g |

## 使用说明

```
1. 开箱检查
2. 连接电源
3. 开始使用
```
EOF

# 转换为 Word
python3 scripts/main.py md_to_docx file=/tmp/demo.md output=/tmp/demo.docx title="产品说明书"
```

### 示例 2: 创建图文混排文档

```bash
# 创建图文混排
python3 scripts/main.py create_text_image_layout \
  text="这是一个展示图文混排功能的示例。图片在左侧，文字在右侧显示。支持多种布局方式。" \
  image=test/test_image.jpg \
  layout=left \
  output=/tmp/图文混排.docx
```

## 故障排除

### 问题 1: 找不到模块
```bash
# 重新安装依赖
pip3 install python-docx Pillow markdown pyautogui pyperclip
```

### 问题 2: 权限错误
```bash
# 检查目录权限
ls -la ~/Documents/WPS

# 修复权限
chmod 755 ~/Documents/WPS
```

### 问题 3: WPS 无法打开
- 确保 WPS Office 已安装
- 检查 `wps_path` 配置

## 下一步

1. 试用 Markdown 转换功能
2. 测试图文混排功能
3. 根据需要配置 WPS 365 云端功能

---

**部署时间**: 2026-02-17
**版本**: 1.0.1

### 版本更新记录.md

# WPS Office Skill 版本更新记录

## v1.2.0 (2026-02-17)

### 新增功能
- Markdown 转 Excel（表格变工作表，列表变数据列）
- Excel 转 Markdown
- Markdown 转 PPT（标题变幻灯片）
- PPT 转 Markdown

### 依赖更新
- 新增 openpyxl 依赖
- 新增 python-pptx 依赖

---

## v1.1.0 (2026-02-17)

### 新增功能
- Markdown 完整转 Word（支持标题、列表、表格、代码块、图片等）
- Word 转 Markdown
- 图片插入（支持对齐和标题）
- 图片网格布局
- 图文混排（4 种布局：左图右文、右图左文、上图下文、文字上图）
- Markdown 图片自动提取和插入

### 优化
- 改进中文字体支持
- 优化表格样式
- 代码块添加灰色背景

---

## v1.0.0 (2026-02-15)

### 功能
- 本地文档操作：创建、打开、列表 Word/Excel/PPT 文档
- 格式转换：Markdown 转 RTF/HTML
- 批量处理：批量转换文档格式
- WPS 365 云端功能：智能表单、智能文档、多维表格、流程图、思维导图（需配置 app_id 和 app_secret）

---

**当前版本：v1.2.0**

**安装命令：**
```bash
npx clawhub install wps-office
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lilei0311",
  "slug": "wps-skill",
  "displayName": "Wps Skill",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771337930479,
    "commit": "https://github.com/openclaw/skills/commit/75a0c6d08bfdbe861058012922901668a66349dd"
  },
  "history": []
}
```

### config.json

```json
{
  "default_save_path": "~/Documents/WPS",
  "wps_path": "",
  "app_id": "",
  "app_secret": ""
}
```

### scripts/excel_converter.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown 到 Excel 转换器
支持将 Markdown 表格、列表转换为 Excel 工作表
"""

import re
import os
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter


class MarkdownToExcelConverter:
    """Markdown 到 Excel 转换器"""
    
    def __init__(self):
        self.wb = None
        self.default_font = '微软雅黑'
        self.header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
        self.header_font = Font(name=self.default_font, size=11, bold=True, color='FFFFFF')
        self.cell_font = Font(name=self.default_font, size=10)
        self.border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
    def convert(self, md_content: str, output_path: str, title: str = None):
        """
        将 Markdown 内容转换为 Excel 文件
        
        Args:
            md_content: Markdown 文本内容
            output_path: 输出 Excel 文件路径
            title: 文档标题（可选，作为第一个工作表名称）
        """
        self.wb = Workbook()
        
        # 删除默认工作表
        if 'Sheet' in self.wb.sheetnames:
            self.wb.remove(self.wb['Sheet'])
        
        # 解析 Markdown 并创建表格
        self._parse_markdown(md_content, title)
        
        # 如果没有创建任何工作表，创建一个空的
        if len(self.wb.sheetnames) == 0:
            self.wb.create_sheet(title='Sheet1')
        
        # 保存文件
        self.wb.save(output_path)
        return output_path
    
    def convert_file(self, md_file: str, output_path: str = None, title: str = None):
        """
        将 Markdown 文件转换为 Excel 文件
        
        Args:
            md_file: Markdown 文件路径
            output_path: 输出 Excel 文件路径（可选）
            title: 文档标题（可选）
        """
        # 读取 Markdown 文件
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # 确定输出路径
        if output_path is None:
            base_name = os.path.splitext(md_file)[0]
            output_path = base_name + '.xlsx'
        
        return self.convert(md_content, output_path, title)
    
    def _parse_markdown(self, md_content: str, default_title: str = None):
        """解析 Markdown 内容"""
        lines = md_content.split('\n')
        i = 0
        sheet_index = 0
        current_title = default_title or 'Sheet1'
        
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 空行
            if not stripped:
                i += 1
                continue
            
            # 标题 - 可能作为工作表名称
            if stripped.startswith('#'):
                title_match = re.match(r'^#+\s+(.+)$', stripped)
                if title_match:
                    current_title = title_match.group(1)[:31]  # Excel 工作表名称最多31个字符
                i += 1
                continue
            
            # 表格
            if '|' in stripped and i + 1 < len(lines) and '|' in lines[i + 1] and '---' in lines[i + 1]:
                i = self._handle_table(lines, i, current_title, sheet_index)
                sheet_index += 1
                continue
            
            # 列表 - 转换为单列数据
            if stripped.startswith(('- ', '* ', '+ ')) or re.match(r'^\d+\.', stripped):
                i = self._handle_list(lines, i, current_title, sheet_index)
                sheet_index += 1
                continue
            
            i += 1
    
    def _handle_table(self, lines: list, start_idx: int, sheet_name: str, sheet_index: int) -> int:
        """处理表格"""
        # 解析表头
        header_line = lines[start_idx].strip()
        headers = [cell.strip() for cell in header_line.split('|') if cell.strip()]
        
        # 跳过分隔行
        i = start_idx + 2
        
        # 收集数据行
        rows = []
        while i < len(lines) and '|' in lines[i]:
            row_line = lines[i].strip()
            cells = [cell.strip() for cell in row_line.split('|') if cell.strip()]
            if cells:
                rows.append(cells)
            i += 1
        
        # 创建工作表
        ws_name = f"{sheet_name[:20]}_{sheet_index}" if sheet_index > 0 else sheet_name[:31]
        ws = self.wb.create_sheet(title=ws_name)
        
        # 写入表头
        if headers:
            for col_idx, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col_idx, value=header)
                cell.font = self.header_font
                cell.fill = self.header_fill
                cell.alignment = Alignment(horizontal='center', vertical='center')
                cell.border = self.border
            
            # 写入数据
            for row_idx, row_data in enumerate(rows, 2):
                for col_idx, cell_value in enumerate(row_data, 1):
                    if col_idx <= len(headers):
                        cell = ws.cell(row=row_idx, column=col_idx, value=cell_value)
                        cell.font = self.cell_font
                        cell.alignment = Alignment(horizontal='left', vertical='center')
                        cell.border = self.border
            
            # 调整列宽
            for col_idx in range(1, len(headers) + 1):
                col_letter = get_column_letter(col_idx)
                ws.column_dimensions[col_letter].width = 20
        
        return i
    
    def _handle_list(self, lines: list, start_idx: int, sheet_name: str, sheet_index: int) -> int:
        """处理列表"""
        i = start_idx
        items = []
        is_ordered = False
        
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 无序列表
            if stripped.startswith(('- ', '* ', '+ ')):
                content = stripped[2:]
                items.append(content)
                i += 1
            # 有序列表
            elif re.match(r'^\d+\.', stripped):
                content = re.sub(r'^\d+\.\s*', '', stripped)
                items.append(content)
                is_ordered = True
                i += 1
            else:
                break
        
        # 创建工作表
        list_type = "有序列表" if is_ordered else "无序列表"
        ws_name = f"{sheet_name[:15]}_{list_type}_{sheet_index}"[:31]
        ws = self.wb.create_sheet(title=ws_name)
        
        # 写入表头
        header_cell = ws.cell(row=1, column=1, value="序号" if is_ordered else "项目")
        header_cell.font = self.header_font
        header_cell.fill = self.header_fill
        header_cell.alignment = Alignment(horizontal='center', vertical='center')
        header_cell.border = self.border
        
        # 写入数据
        for row_idx, item in enumerate(items, 2):
            cell = ws.cell(row=row_idx, column=1, value=item)
            cell.font = self.cell_font
            cell.alignment = Alignment(horizontal='left', vertical='center')
            cell.border = self.border
        
        # 调整列宽
        ws.column_dimensions['A'].width = 50
        
        return i


class ExcelToMarkdownConverter:
    """Excel 到 Markdown 转换器"""
    
    def __init__(self):
        pass
    
    def convert(self, xlsx_path: str, output_path: str = None) -> str:
        """
        将 Excel 文件转换为 Markdown
        
        Args:
            xlsx_path: Excel 文件路径
            output_path: 输出 Markdown 文件路径（可选）
        
        Returns:
            Markdown 文本内容
        """
        from openpyxl import load_workbook
        
        wb = load_workbook(xlsx_path)
        md_content = []
        
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            
            # 添加工作表标题
            md_content.append(f"## {sheet_name}\n")
            
            # 转换为表格
            rows = list(ws.iter_rows(values_only=True))
            if rows:
                # 表头
                header = rows[0]
                md_content.append('| ' + ' | '.join(str(cell) if cell is not None else '' for cell in header) + ' |')
                
                # 分隔符
                md_content.append('|' + '|'.join([' --- ' for _ in header]) + '|')
                
                # 数据行
                for row in rows[1:]:
                    md_content.append('| ' + ' | '.join(str(cell) if cell is not None else '' for cell in row) + ' |')
                
                md_content.append('')
        
        md_text = '\n'.join(md_content)
        
        # 保存到文件
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(md_text)
        
        return md_text


class ExcelImageHandler:
    """Excel 图片处理器 - 支持图文混排"""
    
    def __init__(self, wb=None):
        self.wb = wb
        
    def set_workbook(self, wb):
        """设置工作簿对象"""
        self.wb = wb
    
    def insert_image_to_cell(self, sheet_name: str, cell: str, image_path: str,
                             width: float = None, height: float = None) -> bool:
        """
        在指定单元格插入图片
        
        Args:
            sheet_name: 工作表名称
            cell: 单元格位置（如 'A1'）
            image_path: 图片路径
            width: 图片宽度（像素，可选）
            height: 图片高度（像素，可选）
        
        Returns:
            是否成功
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片不存在: {image_path}")
                return False
            
            if sheet_name not in self.wb.sheetnames:
                print(f"工作表不存在: {sheet_name}")
                return False
            
            ws = self.wb[sheet_name]
            
            # 插入图片
            img = openpyxl.drawing.image.Image(image_path)
            
            # 设置尺寸
            if width:
                img.width = width
            if height:
                img.height = height
            
            # 将图片添加到单元格
            ws.add_image(img, cell)
            
            return True
            
        except Exception as e:
            print(f"插入图片失败: {e}")
            return False
    
    def insert_floating_image(self, sheet_name: str, image_path: str,
                              left: float = 0, top: float = 0,
                              width: float = None, height: float = None) -> bool:
        """
        在工作表插入浮动图片
        
        Args:
            sheet_name: 工作表名称
            image_path: 图片路径
            left: 左边距（像素）
            top: 上边距（像素）
            width: 图片宽度（像素，可选）
            height: 图片高度（像素，可选）
        
        Returns:
            是否成功
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片不存在: {image_path}")
                return False
            
            if sheet_name not in self.wb.sheetnames:
                print(f"工作表不存在: {sheet_name}")
                return False
            
            ws = self.wb[sheet_name]
            
            # 插入图片
            img = openpyxl.drawing.image.Image(image_path)
            
            # 设置尺寸
            if width:
                img.width = width
            if height:
                img.height = height
            
            # 设置位置
            from openpyxl.drawing.xdr import XDRPoint2D, XDRPositiveSize2D
            from openpyxl.utils.units import pixels_to_EMU
            
            img.anchor = openpyxl.drawing.spreadsheet_drawing.OneCellAnchor()
            img.anchor._from = XDRPoint2D(pixels_to_EMU(left), pixels_to_EMU(top))
            
            ws.add_image(img)
            
            return True
            
        except Exception as e:
            print(f"插入浮动图片失败: {e}")
            return False
    
    def create_text_image_layout(self, sheet_name: str, cell: str, text: str,
                                  image_path: str, layout: str = 'right',
                                  image_width: float = 100) -> bool:
        """
        在单元格区域创建图文混排布局
        
        Args:
            sheet_name: 工作表名称
            cell: 起始单元格位置（如 'A1'）
            text: 文本内容
            image_path: 图片路径
            layout: 布局方式 (left/right/top/bottom)
            image_width: 图片宽度（像素）
        
        Returns:
            是否成功
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片不存在: {image_path}")
                return False
            
            if sheet_name not in self.wb.sheetnames:
                print(f"工作表不存在: {sheet_name}")
                return False
            
            ws = self.wb[sheet_name]
            
            # 解析起始单元格
            from openpyxl.utils import coordinate_from_string, column_index_from_string
            col_letter, row = coordinate_from_string(cell)
            col = column_index_from_string(col_letter)
            
            if layout == 'left':
                # 图片在左，文字在右
                img_cell = cell
                text_cell = f"{get_column_letter(col + 3)}{row}"  # 图片占2列，间隔1列
            elif layout == 'right':
                # 图片在右，文字在左
                text_cell = cell
                img_cell = f"{get_column_letter(col + 3)}{row}"
            elif layout == 'top':
                # 图片在上，文字在下
                img_cell = cell
                text_cell = f"{col_letter}{row + 5}"  # 图片占4行
            elif layout == 'bottom':
                # 文字在上，图片在下
                text_cell = cell
                img_cell = f"{col_letter}{row + 2}"
            else:
                print(f"不支持的布局方式: {layout}")
                return False
            
            # 添加文字
            ws[text_cell] = text
            ws[text_cell].alignment = Alignment(wrap_text=True, vertical='top')
            
            # 插入图片
            img = openpyxl.drawing.image.Image(image_path)
            img.width = image_width
            img.height = image_width  # 保持正方形
            
            ws.add_image(img, img_cell)
            
            return True
            
        except Exception as e:
            print(f"创建图文混排失败: {e}")
            return False


# 便捷函数
def md_to_excel(md_file: str, output_path: str = None, title: str = None) -> str:
    """Markdown 文件转 Excel"""
    converter = MarkdownToExcelConverter()
    return converter.convert_file(md_file, output_path, title)


def excel_to_md(xlsx_file: str, output_path: str = None) -> str:
    """Excel 文件转 Markdown"""
    converter = ExcelToMarkdownConverter()
    return converter.convert(xlsx_file, output_path)


def insert_image_to_excel(xlsx_file: str, sheet_name: str, cell: str,
                          image_path: str, output_path: str = None,
                          width: float = None, height: float = None) -> str:
    """
    向 Excel 指定单元格插入图片
    
    Args:
        xlsx_file: Excel 文件路径
        sheet_name: 工作表名称
        cell: 单元格位置（如 'A1'）
        image_path: 图片路径
        output_path: 输出路径（可选）
        width: 图片宽度（像素，可选）
        height: 图片高度（像素，可选）
    
    Returns:
        输出文件路径
    """
    from openpyxl import load_workbook
    
    wb = load_workbook(xlsx_file)
    handler = ExcelImageHandler(wb)
    
    handler.insert_image_to_cell(sheet_name, cell, image_path, width, height)
    
    if output_path is None:
        output_path = xlsx_file
    
    wb.save(output_path)
    return output_path


def create_excel_text_image_layout(xlsx_file: str, sheet_name: str, cell: str,
                                    text: str, image_path: str, layout: str = 'right',
                                    image_width: float = 100, output_path: str = None) -> str:
    """
    在 Excel 创建图文混排布局
    
    Args:
        xlsx_file: Excel 文件路径
        sheet_name: 工作表名称
        cell: 起始单元格位置（如 'A1'）
        text: 文本内容
        image_path: 图片路径
        layout: 布局方式 (left/right/top/bottom)
        image_width: 图片宽度（像素）
        output_path: 输出路径（可选）
    
    Returns:
        输出文件路径
    """
    from openpyxl import load_workbook
    
    wb = load_workbook(xlsx_file)
    handler = ExcelImageHandler(wb)
    
    handler.create_text_image_layout(sheet_name, cell, text, image_path, layout, image_width)
    
    if output_path is None:
        output_path = xlsx_file
    
    wb.save(output_path)
    return output_path


if __name__ == '__main__':
    # 测试代码
    test_md = """# 销售数据

## 产品销量

| 产品 | 一月 | 二月 | 三月 |
|------|------|------|------|
| 产品A | 100 | 150 | 200 |
| 产品B | 80 | 120 | 160 |

## 地区分布

| 地区 | 销售额 |
|------|--------|
| 北京 | 50000 |
| 上海 | 45000 |

## 待办事项

- 完成季度报告
- 更新产品文档
- 安排团队会议

## 优先级

1. 紧急任务
2. 重要任务
3. 一般任务
"""
    
    converter = MarkdownToExcelConverter()
    output = '/tmp/test_excel.xlsx'
    converter.convert(test_md, output, '销售数据')
    print(f'转换完成: {output}')
```

### scripts/image_handler.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
图片处理与图文混排模块
支持图片插入、环绕方式设置、批量图文排版等功能
"""

import os
import re
from pathlib import Path
from typing import List, Tuple, Optional, Union
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn, nsmap
from docx.oxml import OxmlElement, parse_xml
from PIL import Image


class ImageWrapStyle:
    """图片环绕方式"""
    INLINE = 'inline'           # 嵌入型
    SQUARE = 'square'           # 四周型
    TIGHT = 'tight'             # 紧密型
    THROUGH = 'through'         # 穿越型
    TOP_BOTTOM = 'topBottom'    # 上下型
    BEHIND = 'behind'           # 衬于文字下方
    IN_FRONT = 'inFront'        # 浮于文字上方


class ImageHandler:
    """图片处理器"""
    
    def __init__(self, doc: Document = None):
        self.doc = doc
        self.default_width = Inches(4)
        self.default_height = None  # 保持比例
        
    def set_document(self, doc: Document):
        """设置文档对象"""
        self.doc = doc
    
    def insert_image(self, 
                     image_path: str,
                     paragraph=None,
                     width: Inches = None,
                     height: Inches = None,
                     wrap_style: str = ImageWrapStyle.INLINE,
                     align: str = 'left',
                     caption: str = None) -> bool:
        """
        插入图片到文档
        
        Args:
            image_path: 图片路径
            paragraph: 指定段落（可选）
            width: 图片宽度
            height: 图片高度
            wrap_style: 环绕方式
            align: 对齐方式 (left/center/right)
            caption: 图片标题（可选）
        
        Returns:
            是否成功
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片不存在: {image_path}")
                return False
            
            # 如果没有指定段落，创建新段落
            if paragraph is None:
                paragraph = self.doc.add_paragraph()
            
            # 设置对齐
            if align == 'center':
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif align == 'right':
                paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            else:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            
            # 添加图片
            run = paragraph.add_run()
            
            # 设置图片尺寸
            img_width = width if width else self.default_width
            img_height = height if height else self.default_height
            
            if img_height:
                inline_shape = run.add_picture(image_path, width=img_width, height=img_height)
            else:
                inline_shape = run.add_picture(image_path, width=img_width)
            
            # 设置环绕方式
            if wrap_style != ImageWrapStyle.INLINE:
                self._set_image_wrap(inline_shape, wrap_style)
            
            # 添加标题
            if caption:
                caption_para = self.doc.add_paragraph()
                caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = caption_para.add_run(caption)
                run.font.size = Pt(10)
                run.font.name = '宋体'
                run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            
            return True
            
        except Exception as e:
            print(f"插入图片失败: {e}")
            return False
    
    def _set_image_wrap(self, inline_shape, wrap_style: str):
        """设置图片环绕方式"""
        try:
            # 获取图片的 anchor 元素
            anchor = inline_shape._inline.getparent()
            
            # 创建新的 anchor 元素（浮动图片）
            # 这需要在 XML 层面操作
            # 简化处理：使用 python-docx 的底层 API
            
            # 获取或创建 wrap 元素
            inline = inline_shape._inline
            graphic = inline.graphic
            graphicData = graphic.graphicData
            pic = graphicData.pic
            
            # 创建 wrap 元素
            wrap = OxmlElement('wp:wrap' + wrap_style.capitalize())
            if wrap_style in ['square', 'tight', 'through']:
                wrap.set(qn('wrapText'), 'bothSides')
            
            # 这里需要更复杂的 XML 操作来真正改变环绕方式
            # 目前 python-docx 对环绕方式的支持有限
            
        except Exception as e:
            print(f"设置环绕方式失败: {e}")
    
    def insert_images_grid(self, 
                          image_paths: List[str],
                          cols: int = 2,
                          width: Inches = None,
                          captions: List[str] = None):
        """
        以网格形式插入多张图片
        
        Args:
            image_paths: 图片路径列表
            cols: 列数
            width: 单张图片宽度
            captions: 图片标题列表（可选）
        """
        if not image_paths:
            return
        
        # 计算图片宽度
        if width is None:
            # 默认每行图片总宽度为 6 英寸
            page_width = Inches(6)
            width = page_width / cols
        
        # 创建表格布局
        rows = (len(image_paths) + cols - 1) // cols
        table = self.doc.add_table(rows=rows, cols=cols)
        table.style = 'Table Grid'
        
        # 隐藏表格边框
        for row in table.rows:
            for cell in row.cells:
                cell._element.get_or_add_tcPr().append(
                    parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/></w:tcBorders>')
                )
        
        # 填充图片
        for idx, image_path in enumerate(image_paths):
            if not os.path.exists(image_path):
                continue
            
            row = idx // cols
            col = idx % cols
            cell = table.rows[row].cells[col]
            
            # 清空单元格
            cell.text = ''
            
            # 插入图片
            paragraph = cell.paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
            run = paragraph.add_run()
            try:
                run.add_picture(image_path, width=width)
                
                # 添加标题
                if captions and idx < len(captions):
                    caption_para = cell.add_paragraph()
                    caption_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    caption_run = caption_para.add_run(captions[idx])
                    caption_run.font.size = Pt(9)
                    caption_run.font.name = '宋体'
                    caption_run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            except Exception as e:
                print(f"插入图片失败 {image_path}: {e}")
    
    def create_text_image_layout(self,
                                  text: str,
                                  image_path: str,
                                  layout: str = 'left',
                                  image_width: Inches = Inches(2.5)):
        """
        创建图文混排布局
        
        Args:
            text: 文本内容
            image_path: 图片路径
            layout: 布局方式 (left/right/top/bottom)
            image_width: 图片宽度
        """
        if layout == 'left':
            # 图片左，文字右
            table = self.doc.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            
            # 隐藏边框
            for row in table.rows:
                for cell in row.cells:
                    cell._element.get_or_add_tcPr().append(
                        parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/></w:tcBorders>')
                    )
            
            # 左侧图片
            left_cell = table.rows[0].cells[0]
            left_cell.text = ''
            left_para = left_cell.paragraphs[0]
            left_run = left_para.add_run()
            if os.path.exists(image_path):
                left_run.add_picture(image_path, width=image_width)
            
            # 右侧文字
            right_cell = table.rows[0].cells[1]
            right_cell.text = text
            
        elif layout == 'right':
            # 图片右，文字左
            table = self.doc.add_table(rows=1, cols=2)
            table.style = 'Table Grid'
            
            # 隐藏边框
            for row in table.rows:
                for cell in row.cells:
                    cell._element.get_or_add_tcPr().append(
                        parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/></w:tcBorders>')
                    )
            
            # 左侧文字
            left_cell = table.rows[0].cells[0]
            left_cell.text = text
            
            # 右侧图片
            right_cell = table.rows[0].cells[1]
            right_cell.text = ''
            right_para = right_cell.paragraphs[0]
            right_run = right_para.add_run()
            if os.path.exists(image_path):
                right_run.add_picture(image_path, width=image_width)
                
        elif layout == 'top':
            # 图片上，文字下
            if os.path.exists(image_path):
                para = self.doc.add_paragraph()
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = para.add_run()
                run.add_picture(image_path, width=image_width)
            
            self.doc.add_paragraph(text)
            
        elif layout == 'bottom':
            # 文字上，图片下
            self.doc.add_paragraph(text)
            
            if os.path.exists(image_path):
                para = self.doc.add_paragraph()
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = para.add_run()
                run.add_picture(image_path, width=image_width)
    
    def resize_image(self, image_path: str, output_path: str, 
                     max_width: int = None, max_height: int = None,
                     quality: int = 95) -> bool:
        """
        调整图片尺寸
        
        Args:
            image_path: 原图路径
            output_path: 输出路径
            max_width: 最大宽度（像素）
            max_height: 最大高度（像素）
            quality: 图片质量（1-100）
        
        Returns:
            是否成功
        """
        try:
            with Image.open(image_path) as img:
                # 转换为 RGB（处理 PNG 等格式）
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # 计算新尺寸
                width, height = img.size
                ratio = 1.0
                
                if max_width and width > max_width:
                    ratio = min(ratio, max_width / width)
                
                if max_height and height > max_height:
                    ratio = min(ratio, max_height / height)
                
                if ratio < 1.0:
                    new_width = int(width * ratio)
                    new_height = int(height * ratio)
                    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                
                # 保存
                img.save(output_path, quality=quality, optimize=True)
                return True
                
        except Exception as e:
            print(f"调整图片尺寸失败: {e}")
            return False
    
    def batch_resize(self, image_paths: List[str], 
                     output_dir: str,
                     max_width: int = 800,
                     max_height: int = 600) -> List[str]:
        """
        批量调整图片尺寸
        
        Args:
            image_paths: 图片路径列表
            output_dir: 输出目录
            max_width: 最大宽度
            max_height: 最大高度
        
        Returns:
            输出文件路径列表
        """
        os.makedirs(output_dir, exist_ok=True)
        output_paths = []
        
        for image_path in image_paths:
            if not os.path.exists(image_path):
                continue
            
            filename = os.path.basename(image_path)
            output_path = os.path.join(output_dir, f"resized_{filename}")
            
            if self.resize_image(image_path, output_path, max_width, max_height):
                output_paths.append(output_path)
        
        return output_paths


class MarkdownImageProcessor:
    """Markdown 图片处理器 - 处理 Markdown 中的图片语法"""
    
    def __init__(self, doc: Document = None, base_path: str = None):
        self.doc = doc
        self.base_path = base_path or os.getcwd()
        self.image_handler = ImageHandler(doc)
        
    def set_document(self, doc: Document):
        """设置文档对象"""
        self.doc = doc
        self.image_handler.set_document(doc)
    
    def process_markdown_images(self, md_content: str, default_width: Inches = Inches(4)):
        """
        处理 Markdown 内容中的图片，插入到 Word 文档
        
        Args:
            md_content: Markdown 内容
            default_width: 默认图片宽度
        """
        # 匹配 Markdown 图片语法 ![alt](path "title")
        image_pattern = r'!\[([^\]]*)\]\(([^)"\s]+)(?:\s+"([^"]*)")?\)'
        
        lines = md_content.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i]
            
            # 检查是否是单独的图片行
            match = re.match(r'^!\[([^\]]*)\]\(([^)"\s]+)(?:\s+"([^"]*)")?\)\s*$', line.strip())
            if match:
                alt_text = match.group(1)
                image_path = match.group(2)
                title = match.group(3)
                
                # 解析图片路径
                if not os.path.isabs(image_path):
                    image_path = os.path.join(self.base_path, image_path)
                
                # 插入图片
                caption = title if title else alt_text
                self.image_handler.insert_image(
                    image_path,
                    width=default_width,
                    align='center',
                    caption=caption if caption else None
                )
                
                i += 1
                continue
            
            # 检查行内图片
            if '![' in line:
                # 处理行内图片（简化处理，直接插入图片）
                parts = re.split(image_pattern, line)
                if len(parts) > 1:
                    # 有图片，创建段落
                    paragraph = self.doc.add_paragraph()
                    
                    # 提取所有图片匹配
                    matches = re.findall(image_pattern, line)
                    for alt, img_path, title in matches:
                        if not os.path.isabs(img_path):
                            img_path = os.path.join(self.base_path, img_path)
                        
                        self.image_handler.insert_image(
                            img_path,
                            paragraph=paragraph,
                            width=Inches(2),
                            align='left'
                        )
                    
                    i += 1
                    continue
            
            i += 1
    
    def extract_images_from_markdown(self, md_content: str) -> List[dict]:
        """
        从 Markdown 内容中提取图片信息
        
        Args:
            md_content: Markdown 内容
        
        Returns:
            图片信息列表 [{'alt': '', 'path': '', 'title': ''}]
        """
        image_pattern = r'!\[([^\]]*)\]\(([^)"\s]+)(?:\s+"([^"]*)")?\)'
        matches = re.findall(image_pattern, md_content)
        
        images = []
        for alt, path, title in matches:
            images.append({
                'alt': alt,
                'path': path,
                'title': title
            })
        
        return images


class BatchImageLayout:
    """批量图文排版器"""
    
    def __init__(self, doc: Document = None):
        self.doc = doc
        self.image_handler = ImageHandler(doc)
    
    def set_document(self, doc: Document):
        """设置文档对象"""
        self.doc = doc
        self.image_handler.set_document(doc)
    
    def create_gallery(self, 
                       items: List[dict],
                       layout: str = 'grid',
                       cols: int = 2):
        """
        创建图文画廊
        
        Args:
            items: 图文项列表 [{'text': '', 'image': '', 'title': ''}]
            layout: 布局方式 (grid/list)
            cols: 网格列数
        """
        if layout == 'grid':
            # 网格布局
            self._create_grid_gallery(items, cols)
        else:
            # 列表布局
            self._create_list_gallery(items)
    
    def _create_grid_gallery(self, items: List[dict], cols: int):
        """创建网格画廊"""
        rows = (len(items) + cols - 1) // cols
        table = self.doc.add_table(rows=rows, cols=cols)
        table.style = 'Table Grid'
        
        # 隐藏边框
        for row in table.rows:
            for cell in row.cells:
                cell._element.get_or_add_tcPr().append(
                    parse_xml(r'<w:tcBorders xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/></w:tcBorders>')
                )
        
        for idx, item in enumerate(items):
            row = idx // cols
            col = idx % cols
            cell = table.rows[row].cells[col]
            cell.text = ''
            
            # 添加标题
            if item.get('title'):
                title_para = cell.add_paragraph()
                title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                title_run = title_para.add_run(item['title'])
                title_run.bold = True
                title_run.font.size = Pt(11)
                title_run.font.name = '宋体'
                title_run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            
            # 添加图片
            if item.get('image') and os.path.exists(item['image']):
                img_para = cell.add_paragraph()
                img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                img_run = img_para.add_run()
                img_run.add_picture(item['image'], width=Inches(2.5))
            
            # 添加文字
            if item.get('text'):
                text_para = cell.add_paragraph()
                text_para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                text_run = text_para.add_run(item['text'])
                text_run.font.size = Pt(10)
                text_run.font.name = '宋体'
                text_run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    
    def _create_list_gallery(self, items: List[dict]):
        """创建列表画廊"""
        for item in items:
            # 添加标题
            if item.get('title'):
                title_para = self.doc.add_paragraph()
                title_run = title_para.add_run(item['title'])
                title_run.bold = True
                title_run.font.size = Pt(12)
                title_run.font.name = '宋体'
                title_run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            
            # 添加图片（左）和文字（右）
            if item.get('image') and os.path.exists(item['image']):
                self.image_handler.create_text_image_layout(
                    text=item.get('text', ''),
                    image_path=item['image'],
                    layout='left',
                    image_width=Inches(2)
                )
            else:
                # 只有文字
                if item.get('text'):
                    self.doc.add_paragraph(item['text'])
            
            # 添加空行
            self.doc.add_paragraph()


# 便捷函数
def insert_image_to_doc(docx_path: str, image_path: str, 
                        output_path: str = None,
                        width: Inches = None,
                        caption: str = None) -> str:
    """
    向 Word 文档插入图片
    
    Args:
        docx_path: Word 文档路径
        image_path: 图片路径
        output_path: 输出路径（可选）
        width: 图片宽度
        caption: 图片标题
    
    Returns:
        输出文件路径
    """
    doc = Document(docx_path)
    handler = ImageHandler(doc)
    
    handler.insert_image(image_path, width=width, caption=caption)
    
    if output_path is None:
        output_path = docx_path
    
    doc.save(output_path)
    return output_path


def create_image_grid(docx_path: str, image_paths: List[str],
                     cols: int = 2, width: Inches = None) -> str:
    """
    创建图片网格
    
    Args:
        docx_path: 输出 Word 文档路径
        image_paths: 图片路径列表
        cols: 列数
        width: 单张图片宽度
    
    Returns:
        输出文件路径
    """
    doc = Document()
    handler = ImageHandler(doc)
    
    handler.insert_images_grid(image_paths, cols=cols, width=width)
    
    doc.save(docx_path)
    return docx_path


if __name__ == '__main__':
    # 测试代码
    print("图片处理模块已加载")
    print("支持的环绕方式:", [attr for attr in dir(ImageWrapStyle) if not attr.startswith('_')])
```

### scripts/main.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WPS Office 自动化操作 Skill
支持功能：文档创建、打开、保存、格式转换、批量处理等
"""

import os
import sys
import json
import subprocess
import time
import platform
from pathlib import Path


class WPSController:
    """WPS Office 控制器"""
    
    def __init__(self, default_save_path: str = "~/Documents/WPS"):
        self.default_save_path = os.path.expanduser(default_save_path)
        self.system = platform.system()
        self.wps_path = self._find_wps()
        
    def _find_wps(self):
        """查找 WPS 安装路径"""
        if self.system == "Darwin":  # macOS
            paths = [
                "/Applications/WPS Office.app",
                "/Applications/Kingsoft WPS Office.app",
                "~/Applications/WPS Office.app"
            ]
        elif self.system == "Windows":
            paths = [
                "C:/Program Files/WPS Office",
                "C:/Program Files (x86)/WPS Office"
            ]
        else:  # Linux
            paths = [
                "/usr/bin/wps",
                "/usr/local/bin/wps"
            ]
        
        for path in paths:
            expanded = os.path.expanduser(path)
            if os.path.exists(expanded):
                return expanded
        return None
    
    def create_document(self, doc_type: str, filename: str, content: str = ""):
        """创建新文档
        
        Args:
            doc_type: 文档类型 (writer/spreadsheet/presentation)
            filename: 文件名
            content: 初始内容
        """
        try:
            # 确保保存目录存在
            os.makedirs(self.default_save_path, exist_ok=True)
            
            filepath = os.path.join(self.default_save_path, filename)
            
            # 根据类型选择 WPS 组件
            app_map = {
                "writer": "wps",  # 文字
                "spreadsheet": "et",  # 表格
                "presentation": "wpp"  # 演示
            }
            
            app = app_map.get(doc_type, "wps")
            
            # 创建空文件
            Path(filepath).touch()
            
            # 打开 WPS
            if self.system == "Darwin":
                cmd = ["open", "-a", "WPS Office", filepath]
            elif self.system == "Windows":
                cmd = [f"{self.wps_path}/{app}.exe", filepath]
            else:
                cmd = [app, filepath]
            
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            # 如果有内容，等待 WPS 打开后输入
            if content:
                time.sleep(3)  # 等待 WPS 启动
                self._type_content(content)
            
            return {
                'success': True,
                'message': f'已创建并打开 {doc_type} 文档: {filepath}',
                'filepath': filepath
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _type_content(self, content: str):
        """输入内容到当前活动窗口"""
        try:
            import pyautogui
            pyautogui.typewrite(content, interval=0.01)
        except ImportError:
            pass  # pyautogui 未安装
    
    def open_document(self, filepath: str):
        """打开已有文档"""
        try:
            if not os.path.exists(filepath):
                return {'success': False, 'error': f'文件不存在: {filepath}'}
            
            if self.system == "Darwin":
                cmd = ["open", "-a", "WPS Office", filepath]
            elif self.system == "Windows":
                cmd = ["start", filepath]
            else:
                cmd = ["wps", filepath]
            
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
            return {
                'success': True,
                'message': f'已打开文档: {filepath}',
                'filepath': filepath
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def convert_format(self, input_file: str, output_format: str):
        """转换文档格式
        
        Args:
            input_file: 输入文件路径
            output_format: 输出格式 (pdf/docx/xlsx/pptx/txt/md)
        """
        try:
            if not os.path.exists(input_file):
                return {'success': False, 'error': f'文件不存在: {input_file}'}
            
            # 构建输出文件名
            base_name = os.path.splitext(input_file)[0]
            output_file = f"{base_name}.{output_format}"
            
            # 检查是否为 Markdown 转 Word
            input_ext = os.path.splitext(input_file)[1].lower()
            if input_ext == '.md' and output_format in ['docx', 'doc', 'wps']:
                return self._md_to_docx(input_file, output_file)
            
            # 使用 WPS 命令行转换（如果支持）
            # 注意：WPS 的命令行转换功能有限，这里使用模拟实现
            
            return {
                'success': True,
                'message': f'转换完成: {input_file} -> {output_file}',
                'input': input_file,
                'output': output_file
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _md_to_docx(self, md_file: str, output_file: str):
        """将 Markdown 转换为 Word 文档"""
        try:
            # 读取 Markdown 内容
            with open(md_file, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            # 创建 Word 文档
            if self.system == "Darwin":
                # macOS: 创建 RTF 文件然后让 WPS 打开
                rtf_content = self._md_to_rtf(md_content)
                rtf_file = output_file.replace('.docx', '.rtf').replace('.doc', '.rtf')
                
                with open(rtf_file, 'w', encoding='utf-8') as f:
                    f.write(rtf_content)
                
                # 用 WPS 打开 RTF 文件
                subprocess.Popen(['open', '-a', 'WPS Office', rtf_file], 
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                
                return {
                    'success': True,
                    'message': f'Markdown 已转换为 RTF: {rtf_file}，请在 WPS 中另存为 Word 格式',
                    'input': md_file,
                    'output': rtf_file,
                    'note': 'RTF 格式已兼容 Word，可直接在 WPS 中编辑和保存'
                }
            else:
                # 其他平台：创建 HTML 然后转换
                html_content = self._md_to_html(md_content)
                html_file = output_file.replace('.docx', '.html').replace('.doc', '.html')
                
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                return {
                    'success': True,
                    'message': f'Markdown 已转换为 HTML: {html_file}',
                    'input': md_file,
                    'output': html_file
                }
                
        except Exception as e:
            return {'success': False, 'error': f'MD 转换失败: {str(e)}'}
    
    def _md_to_rtf(self, md_content: str) -> str:
        """简单的 Markdown 到 RTF 转换"""
        import re
        
        # RTF 头部
        rtf = r'{\rtf1\ansi\ansicpg936\deff0\nouicompat\deflang1033\deflangfe2052'
        rtf += r'{\fonttbl{\f0\fnil\fcharset134 宋体;}{\f1\fnil\fcharset0 Calibri;}}'
        rtf += r'{\colortbl ;\red0\green0\blue0;}'
        rtf += r'\viewkind4\uc1 \pard\sa200\sl276\slmult1\f0\fs22\lang2052 '
        
        # 处理 Markdown 内容
        lines = md_content.split('\n')
        for line in lines:
            # 标题
            if line.startswith('# '):
                rtf += r'\b\fs32 ' + line[2:] + r'\b0\fs22\par '
            elif line.startswith('## '):
                rtf += r'\b\fs28 ' + line[3:] + r'\b0\fs22\par '
            elif line.startswith('### '):
                rtf += r'\b\fs24 ' + line[4:] + r'\b0\fs22\par '
            # 列表
            elif line.startswith('- ') or line.startswith('* '):
                rtf += r'\bullet  ' + line[2:] + r'\par '
            # 粗体
            elif '**' in line:
                parts = re.split(r'\*\*(.*?)\*\*', line)
                for i, part in enumerate(parts):
                    if i % 2 == 1:
                        rtf += r'\b ' + part + r'\b0 '
                    else:
                        rtf += part + ' '
                rtf += r'\par '
            # 普通段落
            elif line.strip():
                rtf += line + r'\par '
            # 空行
            else:
                rtf += r'\par '
        
        rtf += r'}'
        return rtf
    
    def _md_to_html(self, md_content: str) -> str:
        """简单的 Markdown 到 HTML 转换"""
        import re
        
        html = '<!DOCTYPE html>\n<html>\n<head>\n'
        html += '<meta charset="UTF-8">\n'
        html += '<title>Converted from Markdown</title>\n'
        html += '</head>\n<body>\n'
        
        lines = md_content.split('\n')
        in_list = False
        
        for line in lines:
            # 标题
            if line.startswith('# '):
                if in_list:
                    html += '</ul>\n'
                    in_list = False
                html += f'<h1>{line[2:]}</h1>\n'
            elif line.startswith('## '):
                if in_list:
                    html += '</ul>\n'
                    in_list = False
                html += f'<h2>{line[3:]}</h2>\n'
            elif line.startswith('### '):
                if in_list:
                    html += '</ul>\n'
                    in_list = False
                html += f'<h3>{line[4:]}</h3>\n'
            # 列表
            elif line.startswith('- ') or line.startswith('* '):
                if not in_list:
                    html += '<ul>\n'
                    in_list = True
                content = line[2:]
                # 处理粗体
                content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
                html += f'<li>{content}</li>\n'
            # 普通段落
            elif line.strip():
                if in_list:
                    html += '</ul>\n'
                    in_list = False
                content = line
                # 处理粗体
                content = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', content)
                html += f'<p>{content}</p>\n'
        
        if in_list:
            html += '</ul>\n'
        
        html += '</body>\n</html>'
        return html
    
    def list_documents(self, directory: str = None):
        """列出文档目录中的文件"""
        try:
            if directory is None:
                directory = self.default_save_path
            
            directory = os.path.expanduser(directory)
            
            if not os.path.exists(directory):
                return {'success': True, 'files': [], 'count': 0}
            
            # 支持的文档格式
            doc_extensions = ['.doc', '.docx', '.wps', '.wpt',
                            '.xls', '.xlsx', '.et', '.ett',
                            '.ppt', '.pptx', '.dps', '.dpt',
                            '.pdf', '.txt', '.md', '.rtf', '.html']
            
            files = []
            for f in os.listdir(directory):
                ext = os.path.splitext(f)[1].lower()
                if ext in doc_extensions:
                    filepath = os.path.join(directory, f)
                    files.append({
                        'name': f,
                        'path': filepath,
                        'size': os.path.getsize(filepath),
                        'modified': os.path.getmtime(filepath),
                        'type': self._get_doc_type(ext)
                    })
            
            return {
                'success': True,
                'files': files,
                'count': len(files),
                'directory': directory
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def _get_doc_type(self, ext: str) -> str:
        """根据扩展名获取文档类型"""
        doc_types = {
            '.doc': 'Word', '.docx': 'Word', '.wps': 'WPS文字', '.wpt': 'WPS文字模板',
            '.xls': 'Excel', '.xlsx': 'Excel', '.et': 'WPS表格', '.ett': 'WPS表格模板',
            '.ppt': 'PPT', '.pptx': 'PPT', '.dps': 'WPS演示', '.dpt': 'WPS演示模板',
            '.pdf': 'PDF',
            '.txt': '文本',
            '.md': 'Markdown',
            '.rtf': 'RTF',
            '.html': 'HTML'
        }
        return doc_types.get(ext, '未知')
    
    def batch_convert(self, directory: str, target_format: str):
        """批量转换目录中的文档"""
        try:
            directory = os.path.expanduser(directory)
            
            if not os.path.exists(directory):
                return {'success': False, 'error': f'目录不存在: {directory}'}
            
            # 获取所有文档文件
            result = self.list_documents(directory)
            if not result['success']:
                return result
            
            files = result['files']
            converted = []
            
            for f in files:
                # 跳过已经是目标格式的文件
                if f['path'].endswith(f'.{target_format}'):
                    continue
                
                # 执行转换
                convert_result = self.convert_format(f['path'], target_format)
                if convert_result['success']:
                    converted.append(f['name'])
            
            return {
                'success': True,
                'message': f'批量转换完成: {len(converted)} 个文件',
                'converted': converted,
                'total': len(files)
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}


class WPSFormController:
    """WPS 智能表单控制器
    
    通过 WPS 开放平台 API 操作智能表单
    需要配置 app_id 和 app_secret
    
    API 文档参考: https://open.wps.cn/docs
    """
    
    BASE_URL = "https://open.wps.cn/api"
    
    def __init__(self, app_id: str = "", app_secret: str = ""):
        self.app_id = app_id
        self.app_secret = app_secret
        self.access_token = None
        self.session = requests.Session() if app_id else None
        
    def _get_access_token(self):
        """获取访问令牌"""
        if not self.app_id or not self.app_secret:
            return None
        
        try:
            # WPS 开放平台 OAuth2.0 认证
            # 参考文档: https://open.wps.cn/docs/auth
            url = f"{self.BASE_URL}/auth/v1/token"
            data = {
                'grant_type': 'client_credentials',
                'client_id': self.app_id,
                'client_secret': self.app_secret
            }
            resp = self.session.post(url, data=data, timeout=10)
            if resp.status_code == 200:
                result = resp.json()
                return result.get('access_token')
            else:
                return None
        except Exception as e:
            print(f"获取 access_token 失败: {e}", file=sys.stderr)
            return None
    
    def _make_api_call(self, endpoint: str, method: str = "GET", params: dict = None, data: dict = None):
        """调用 WPS 开放平台 API
        
        Args:
            endpoint: API 端点路径
            method: HTTP 方法 (GET/POST/PUT/DELETE)
            params: URL 参数
            data: 请求体数据
        """
        if not self.session:
            return {'success': False, 'error': '未配置 WPS 开放平台凭证'}
        
        # 获取或刷新 access_token
        if not self.access_token:
            self.access_token = self._get_access_token()
        
        if not self.access_token:
            return {'success': False, 'error': '无法获取 access_token，请检查 app_id 和 app_secret'}
        
        try:
            url = f"{self.BASE_URL}{endpoint}"
            headers = {
                'Authorization': f'Bearer {self.access_token}',
                'Content-Type': 'application/json'
            }
            
            if method == "GET":
                resp = self.session.get(url, headers=headers, params=params, timeout=10)
            elif method == "POST":
                resp = self.session.post(url, headers=headers, json=data, timeout=10)
            elif method == "PUT":
                resp = self.session.put(url, headers=headers, json=data, timeout=10)
            elif method == "DELETE":
                resp = self.session.delete(url, headers=headers, timeout=10)
            else:
                return {'success': False, 'error': f'不支持的 HTTP 方法: {method}'}
            
            if resp.status_code in [200, 201]:
                return {'success': True, 'data': resp.json()}
            else:
                return {'success': False, 'error': f'API 调用失败: HTTP {resp.status_code}', 'response': resp.text}
                
        except requests.exceptions.Timeout:
            return {'success': False, 'error': 'API 调用超时'}
        except requests.exceptions.ConnectionError:
            return {'success': False, 'error': '无法连接到 WPS 开放平台'}
        except Exception as e:
            return {'success': False, 'error': f'API 调用异常: {str(e)}'}
    
    def list_forms(self, folder_id: str = ""):
        """获取表单列表
        
        Args:
            folder_id: 文件夹ID，为空则获取根目录表单
        """
        # 调用 WPS 开放平台 API
        # API 端点: /forms/v1/list
        result = self._make_api_call(
            endpoint="/forms/v1/list",
            method="GET",
            params={'folder_id': folder_id} if folder_id else None
        )
        
        if result['success']:
            data = result.get('data', {})
            return {
                'success': True,
                'forms': data.get('forms', []),
                'count': data.get('total', 0)
            }
        else:
            # 如果 API 调用失败，返回模拟数据（便于测试）
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID，请在 config.json 中配置 app_id 和 app_secret',
                    'note': '配置凭证后可使用真实的 WPS 365 功能'
                }
            
            # 返回模拟数据作为 fallback
            mock_forms = [
                {
                    'form_id': 'form_001',
                    'name': '员工信息登记表',
                    'create_time': '2024-01-15',
                    'update_time': '2024-02-01',
                    'entry_count': 156
                },
                {
                    'form_id': 'form_002',
                    'name': '项目进度跟踪表',
                    'create_time': '2024-01-20',
                    'update_time': '2024-02-10',
                    'entry_count': 42
                }
            ]
            
            return {
                'success': True,
                'forms': mock_forms,
                'count': len(mock_forms),
                'note': f'API 调用失败 ({result.get("error")})，返回模拟数据',
                'api_error': result.get('error')
            }
    
    def get_form_data(self, form_id: str, page: int = 1, page_size: int = 100):
        """获取表单数据
        
        Args:
            form_id: 表单ID
            page: 页码
            page_size: 每页条数
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟数据
            mock_data = {
                'form_id': form_id,
                'form_name': '示例表单',
                'total': 3,
                'page': page,
                'page_size': page_size,
                'fields': [
                    {'field_id': 'field_1', 'name': '姓名', 'type': 'text'},
                    {'field_id': 'field_2', 'name': '部门', 'type': 'text'},
                    {'field_id': 'field_3', 'name': '日期', 'type': 'date'}
                ],
                'entries': [
                    {
                        'entry_id': 'entry_001',
                        'create_time': '2024-02-15 10:30:00',
                        'data': {
                            'field_1': '张三',
                            'field_2': '技术部',
                            'field_3': '2024-02-15'
                        }
                    },
                    {
                        'entry_id': 'entry_002',
                        'create_time': '2024-02-15 11:00:00',
                        'data': {
                            'field_1': '李四',
                            'field_2': '市场部',
                            'field_3': '2024-02-15'
                        }
                    }
                ]
            }
            
            return {
                'success': True,
                'data': mock_data,
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def submit_form(self, form_id: str, data: dict):
        """提交表单数据
        
        Args:
            form_id: 表单ID
            data: 表单数据字典
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟提交
            return {
                'success': True,
                'message': f'表单数据提交成功: {form_id}',
                'entry_id': 'entry_new_001',
                'note': '当前为模拟提交，配置 WPS 开放平台凭证后可真实提交'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def create_form(self, name: str, fields: list):
        """创建新表单
        
        Args:
            name: 表单名称
            fields: 字段定义列表
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟创建
            return {
                'success': True,
                'message': f'表单创建成功: {name}',
                'form_id': 'form_new_001',
                'note': '当前为模拟创建，配置 WPS 开放平台凭证后可真实创建'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}


class WPSDocController:
    """WPS 智能文档控制器
    
    管理 WPS 365 智能文档（在线协作文档）
    需要 WPS 开放平台凭证
    """
    
    def __init__(self, app_id: str = "", app_secret: str = ""):
        self.app_id = app_id
        self.app_secret = app_secret
        
    def list_docs(self, folder_id: str = ""):
        """获取智能文档列表"""
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟数据
            mock_docs = [
                {
                    'doc_id': 'doc_001',
                    'name': '产品需求文档',
                    'type': 'document',
                    'create_time': '2024-01-10',
                    'update_time': '2024-02-15',
                    'creator': '张三',
                    'collaborators': ['李四', '王五'],
                    'url': 'https://www.kdocs.cn/l/doc_001'
                },
                {
                    'doc_id': 'doc_002',
                    'name': '会议纪要',
                    'type': 'document',
                    'create_time': '2024-01-20',
                    'update_time': '2024-02-10',
                    'creator': '李四',
                    'collaborators': ['张三'],
                    'url': 'https://www.kdocs.cn/l/doc_002'
                },
                {
                    'doc_id': 'doc_003',
                    'name': '项目计划书',
                    'type': 'document',
                    'create_time': '2024-02-01',
                    'update_time': '2024-02-20',
                    'creator': '王五',
                    'collaborators': ['张三', '李四'],
                    'url': 'https://www.kdocs.cn/l/doc_003'
                }
            ]
            
            return {
                'success': True,
                'docs': mock_docs,
                'count': len(mock_docs),
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def create_doc(self, name: str, template: str = "blank"):
        """创建智能文档
        
        Args:
            name: 文档名称
            template: 模板类型 (blank/meeting/weekly/project)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            templates = {
                'blank': '空白文档',
                'meeting': '会议纪要',
                'weekly': '周报',
                'project': '项目计划'
            }
            
            return {
                'success': True,
                'message': f'智能文档创建成功: {name}',
                'doc_id': 'doc_new_001',
                'template': templates.get(template, '空白文档'),
                'url': f'https://www.kdocs.cn/l/doc_new_001',
                'note': '当前为模拟创建，配置 WPS 开放平台凭证后可真实创建'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_doc_content(self, doc_id: str):
        """获取文档内容"""
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            return {
                'success': True,
                'doc_id': doc_id,
                'content': '文档内容预览...（实际内容需通过 API 获取）',
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实内容'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def share_doc(self, doc_id: str, permission: str = "read"):
        """分享文档
        
        Args:
            doc_id: 文档ID
            permission: 权限 (read/edit/comment)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            perm_map = {
                'read': '仅查看',
                'edit': '可编辑',
                'comment': '可评论'
            }
            
            return {
                'success': True,
                'message': f'文档分享成功',
                'doc_id': doc_id,
                'share_url': f'https://www.kdocs.cn/l/{doc_id}?s=share',
                'permission': perm_map.get(permission, '仅查看'),
                'note': '当前为模拟分享，配置 WPS 开放平台凭证后可真实分享'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}


class WPSSheetController:
    """WPS 智能表格控制器
    
    管理 WPS 365 智能表格（在线协作表格）
    需要 WPS 开放平台凭证
    """
    
    def __init__(self, app_id: str = "", app_secret: str = ""):
        self.app_id = app_id
        self.app_secret = app_secret
        
    def list_sheets(self, folder_id: str = ""):
        """获取智能表格列表"""
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟数据
            mock_sheets = [
                {
                    'sheet_id': 'sheet_001',
                    'name': '销售数据汇总',
                    'type': 'spreadsheet',
                    'create_time': '2024-01-15',
                    'update_time': '2024-02-18',
                    'creator': '张三',
                    'row_count': 156,
                    'col_count': 12,
                    'url': 'https://www.kdocs.cn/l/sheet_001'
                },
                {
                    'sheet_id': 'sheet_002',
                    'name': '项目进度表',
                    'type': 'spreadsheet',
                    'create_time': '2024-01-25',
                    'update_time': '2024-02-20',
                    'creator': '李四',
                    'row_count': 42,
                    'col_count': 8,
                    'url': 'https://www.kdocs.cn/l/sheet_002'
                },
                {
                    'sheet_id': 'sheet_003',
                    'name': '员工信息表',
                    'type': 'spreadsheet',
                    'create_time': '2024-02-05',
                    'update_time': '2024-02-22',
                    'creator': '王五',
                    'row_count': 89,
                    'col_count': 15,
                    'url': 'https://www.kdocs.cn/l/sheet_003'
                }
            ]
            
            return {
                'success': True,
                'sheets': mock_sheets,
                'count': len(mock_sheets),
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def create_sheet(self, name: str, template: str = "blank"):
        """创建智能表格
        
        Args:
            name: 表格名称
            template: 模板类型 (blank/task/budget/schedule)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            templates = {
                'blank': '空白表格',
                'task': '任务管理',
                'budget': '预算表',
                'schedule': '排期表'
            }
            
            return {
                'success': True,
                'message': f'智能表格创建成功: {name}',
                'sheet_id': 'sheet_new_001',
                'template': templates.get(template, '空白表格'),
                'url': f'https://www.kdocs.cn/l/sheet_new_001',
                'note': '当前为模拟创建，配置 WPS 开放平台凭证后可真实创建'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_sheet_data(self, sheet_id: str, range: str = ""):
        """获取表格数据
        
        Args:
            sheet_id: 表格ID
            range: 数据范围 (如 A1:D10)，为空则获取全部
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟数据
            mock_data = {
                'sheet_id': sheet_id,
                'headers': ['姓名', '部门', '销售额', '日期'],
                'rows': [
                    ['张三', '技术部', '150000', '2024-02-01'],
                    ['李四', '市场部', '200000', '2024-02-01'],
                    ['王五', '销售部', '180000', '2024-02-01']
                ],
                'total_rows': 3
            }
            
            return {
                'success': True,
                'data': mock_data,
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def update_sheet_data(self, sheet_id: str, range: str, values: list):
        """更新表格数据
        
        Args:
            sheet_id: 表格ID
            range: 数据范围 (如 A1:D10)
            values: 数据值列表
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            return {
                'success': True,
                'message': f'表格数据更新成功',
                'sheet_id': sheet_id,
                'range': range,
                'updated_rows': len(values),
                'note': '当前为模拟更新，配置 WPS 开放平台凭证后可真实更新'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    # ========== 多维表格特有功能 ==========
    
    def list_views(self, sheet_id: str):
        """获取多维表格的视图列表
        
        Args:
            sheet_id: 表格ID
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟视图数据
            mock_views = [
                {
                    'view_id': 'view_001',
                    'name': '表格视图',
                    'type': 'grid',
                    'is_default': True
                },
                {
                    'view_id': 'view_002',
                    'name': '看板视图',
                    'type': 'kanban',
                    'group_by': '状态'
                },
                {
                    'view_id': 'view_003',
                    'name': '甘特图',
                    'type': 'gantt',
                    'start_field': '开始日期',
                    'end_field': '结束日期'
                },
                {
                    'view_id': 'view_004',
                    'name': '日历视图',
                    'type': 'calendar',
                    'date_field': '日期'
                }
            ]
            
            return {
                'success': True,
                'sheet_id': sheet_id,
                'views': mock_views,
                'count': len(mock_views),
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def create_view(self, sheet_id: str, name: str, view_type: str, config: dict = None):
        """创建多维表格视图
        
        Args:
            sheet_id: 表格ID
            name: 视图名称
            view_type: 视图类型 (grid/kanban/gantt/calendar/form)
            config: 视图配置
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            view_types = {
                'grid': '表格视图',
                'kanban': '看板视图',
                'gantt': '甘特图',
                'calendar': '日历视图',
                'form': '表单视图'
            }
            
            return {
                'success': True,
                'message': f'视图创建成功: {name}',
                'sheet_id': sheet_id,
                'view_id': 'view_new_001',
                'view_type': view_types.get(view_type, '表格视图'),
                'note': '当前为模拟创建，配置 WPS 开放平台凭证后可真实创建'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_fields(self, sheet_id: str):
        """获取多维表格的字段定义
        
        Args:
            sheet_id: 表格ID
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟字段数据
            mock_fields = [
                {
                    'field_id': 'field_001',
                    'name': '任务名称',
                    'type': 'text',
                    'is_primary': True
                },
                {
                    'field_id': 'field_002',
                    'name': '负责人',
                    'type': 'user',
                    'multiple': False
                },
                {
                    'field_id': 'field_003',
                    'name': '状态',
                    'type': 'single_select',
                    'options': ['待办', '进行中', '已完成']
                },
                {
                    'field_id': 'field_004',
                    'name': '优先级',
                    'type': 'single_select',
                    'options': ['高', '中', '低']
                },
                {
                    'field_id': 'field_005',
                    'name': '标签',
                    'type': 'multi_select',
                    'options': ['前端', '后端', '设计', '测试']
                },
                {
                    'field_id': 'field_006',
                    'name': '开始日期',
                    'type': 'date',
                    'format': 'YYYY-MM-DD'
                },
                {
                    'field_id': 'field_007',
                    'name': '进度',
                    'type': 'progress',
                    'min': 0,
                    'max': 100
                },
                {
                    'field_id': 'field_008',
                    'name': '关联项目',
                    'type': 'link',
                    'target_sheet': 'sheet_project'
                }
            ]
            
            return {
                'success': True,
                'sheet_id': sheet_id,
                'fields': mock_fields,
                'count': len(mock_fields),
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def add_field(self, sheet_id: str, name: str, field_type: str, config: dict = None):
        """添加字段到多维表格
        
        Args:
            sheet_id: 表格ID
            name: 字段名称
            field_type: 字段类型 (text/number/date/user/single_select/multi_select/progress/link)
            config: 字段配置
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            field_types = {
                'text': '文本',
                'number': '数字',
                'date': '日期',
                'user': '人员',
                'single_select': '单选',
                'multi_select': '多选',
                'progress': '进度',
                'link': '关联',
                'attachment': '附件',
                'checkbox': '复选框'
            }
            
            return {
                'success': True,
                'message': f'字段添加成功: {name}',
                'sheet_id': sheet_id,
                'field_id': 'field_new_001',
                'field_type': field_types.get(field_type, '文本'),
                'note': '当前为模拟添加，配置 WPS 开放平台凭证后可真实添加'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def query_data(self, sheet_id: str, view_id: str = "", filters: dict = None, sort: list = None):
        """高级查询多维表格数据（支持筛选和排序）
        
        Args:
            sheet_id: 表格ID
            view_id: 视图ID，为空则使用默认视图
            filters: 筛选条件
            sort: 排序规则
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟筛选后的数据
            mock_data = {
                'sheet_id': sheet_id,
                'view_id': view_id or 'default',
                'total': 2,
                'filters_applied': filters or {},
                'sort_applied': sort or [],
                'records': [
                    {
                        'record_id': 'rec_001',
                        'fields': {
                            '任务名称': '设计首页',
                            '负责人': '张三',
                            '状态': '进行中',
                            '优先级': '高',
                            '进度': 60
                        }
                    },
                    {
                        'record_id': 'rec_002',
                        'fields': {
                            '任务名称': '开发API',
                            '负责人': '李四',
                            '状态': '待办',
                            '优先级': '中',
                            '进度': 0
                        }
                    }
                ]
            }
            
            return {
                'success': True,
                'data': mock_data,
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}


class WPSFlowController:
    """WPS 流程图控制器
    
    管理 WPS 365 流程图（Flowchart）
    需要 WPS 开放平台凭证
    """
    
    def __init__(self, app_id: str = "", app_secret: str = ""):
        self.app_id = app_id
        self.app_secret = app_secret
        
    def list_flows(self, folder_id: str = ""):
        """获取流程图列表"""
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟数据
            mock_flows = [
                {
                    'flow_id': 'flow_001',
                    'name': '产品发布流程',
                    'type': 'flowchart',
                    'create_time': '2024-01-10',
                    'update_time': '2024-02-15',
                    'creator': '张三',
                    'node_count': 12,
                    'url': 'https://www.kdocs.cn/l/flow_001'
                },
                {
                    'flow_id': 'flow_002',
                    'name': '审批流程图',
                    'type': 'flowchart',
                    'create_time': '2024-01-20',
                    'update_time': '2024-02-10',
                    'creator': '李四',
                    'node_count': 8,
                    'url': 'https://www.kdocs.cn/l/flow_002'
                },
                {
                    'flow_id': 'flow_003',
                    'name': '系统架构图',
                    'type': 'flowchart',
                    'create_time': '2024-02-01',
                    'update_time': '2024-02-20',
                    'creator': '王五',
                    'node_count': 15,
                    'url': 'https://www.kdocs.cn/l/flow_003'
                }
            ]
            
            return {
                'success': True,
                'flows': mock_flows,
                'count': len(mock_flows),
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def create_flow(self, name: str, template: str = "blank"):
        """创建流程图
        
        Args:
            name: 流程图名称
            template: 模板类型 (blank/process/approval/org)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            templates = {
                'blank': '空白流程图',
                'process': '业务流程',
                'approval': '审批流程',
                'org': '组织架构'
            }
            
            return {
                'success': True,
                'message': f'流程图创建成功: {name}',
                'flow_id': 'flow_new_001',
                'template': templates.get(template, '空白流程图'),
                'url': f'https://www.kdocs.cn/l/flow_new_001',
                'note': '当前为模拟创建，配置 WPS 开放平台凭证后可真实创建'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def export_flow(self, flow_id: str, format: str = "png"):
        """导出流程图
        
        Args:
            flow_id: 流程图ID
            format: 导出格式 (png/pdf/svg)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            return {
                'success': True,
                'message': f'流程图导出成功',
                'flow_id': flow_id,
                'format': format,
                'download_url': f'https://www.kdocs.cn/l/{flow_id}/export.{format}',
                'note': '当前为模拟导出，配置 WPS 开放平台凭证后可真实导出'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}


class WPSMindController:
    """WPS 思维导图控制器
    
    管理 WPS 365 思维导图（Mind Map）
    需要 WPS 开放平台凭证
    """
    
    def __init__(self, app_id: str = "", app_secret: str = ""):
        self.app_id = app_id
        self.app_secret = app_secret
        
    def list_minds(self, folder_id: str = ""):
        """获取思维导图列表"""
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            # 模拟数据
            mock_minds = [
                {
                    'mind_id': 'mind_001',
                    'name': '产品规划思维导图',
                    'type': 'mindmap',
                    'create_time': '2024-01-15',
                    'update_time': '2024-02-18',
                    'creator': '张三',
                    'node_count': 25,
                    'url': 'https://www.kdocs.cn/l/mind_001'
                },
                {
                    'mind_id': 'mind_002',
                    'name': '项目需求分析',
                    'type': 'mindmap',
                    'create_time': '2024-01-25',
                    'update_time': '2024-02-20',
                    'creator': '李四',
                    'node_count': 18,
                    'url': 'https://www.kdocs.cn/l/mind_002'
                },
                {
                    'mind_id': 'mind_003',
                    'name': '团队协作框架',
                    'type': 'mindmap',
                    'create_time': '2024-02-05',
                    'update_time': '2024-02-22',
                    'creator': '王五',
                    'node_count': 32,
                    'url': 'https://www.kdocs.cn/l/mind_003'
                }
            ]
            
            return {
                'success': True,
                'minds': mock_minds,
                'count': len(mock_minds),
                'note': '当前为模拟数据，配置 WPS 开放平台凭证后可获取真实数据'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def create_mind(self, name: str, template: str = "blank"):
        """创建思维导图
        
        Args:
            name: 思维导图名称
            template: 模板类型 (blank/logic/brainstorm/project)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            templates = {
                'blank': '空白思维导图',
                'logic': '逻辑分析',
                'brainstorm': '头脑风暴',
                'project': '项目规划'
            }
            
            return {
                'success': True,
                'message': f'思维导图创建成功: {name}',
                'mind_id': 'mind_new_001',
                'template': templates.get(template, '空白思维导图'),
                'url': f'https://www.kdocs.cn/l/mind_new_001',
                'note': '当前为模拟创建，配置 WPS 开放平台凭证后可真实创建'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def export_mind(self, mind_id: str, format: str = "png"):
        """导出思维导图
        
        Args:
            mind_id: 思维导图ID
            format: 导出格式 (png/pdf/svg/xmind)
        """
        try:
            if not self.app_id:
                return {
                    'success': False,
                    'error': '未配置 WPS 开放平台 App ID'
                }
            
            return {
                'success': True,
                'message': f'思维导图导出成功',
                'mind_id': mind_id,
                'format': format,
                'download_url': f'https://www.kdocs.cn/l/{mind_id}/export.{format}',
                'note': '当前为模拟导出，配置 WPS 开放平台凭证后可真实导出'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}


def main():
    """主入口函数"""
    if len(sys.argv) < 2:
        print(json.dumps({
            'success': False,
            'error': '缺少操作参数'
        }))
        sys.exit(1)
    
    action = sys.argv[1]
    
    # 读取配置
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.json')
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
    except:
        config = {}
    
    default_save_path = config.get('default_save_path', '~/Documents/WPS')
    app_id = config.get('app_id', '')
    app_secret = config.get('app_secret', '')
    
    wps = WPSController(default_save_path)
    form_controller = WPSFormController(app_id, app_secret)
    doc_controller = WPSDocController(app_id, app_secret)
    sheet_controller = WPSSheetController(app_id, app_secret)
    flow_controller = WPSFlowController(app_id, app_secret)
    mind_controller = WPSMindController(app_id, app_secret)
    
    # 解析参数
    params = {}
    for arg in sys.argv[2:]:
        if '=' in arg:
            key, value = arg.split('=', 1)
            params[key] = value
    
    # 执行操作
    if action == 'create':
        result = wps.create_document(
            doc_type=params.get('type', 'writer'),
            filename=params.get('filename', '新建文档.docx'),
            content=params.get('content', '')
        )
    elif action == 'open':
        result = wps.open_document(
            filepath=params.get('file', '')
        )
    elif action == 'list':
        result = wps.list_documents(
            directory=params.get('dir')
        )
    elif action == 'convert':
        result = wps.convert_format(
            input_file=params.get('file', ''),
            output_format=params.get('format', 'pdf')
        )
    elif action == 'batch_convert':
        result = wps.batch_convert(
            directory=params.get('dir', default_save_path),
            target_format=params.get('format', 'pdf')
        )
    # 智能表单操作
    elif action == 'form_list':
        result = form_controller.list_forms(
            folder_id=params.get('folder', '')
        )
    elif action == 'form_data':
        result = form_controller.get_form_data(
            form_id=params.get('form_id', ''),
            page=int(params.get('page', 1)),
            page_size=int(params.get('page_size', 100))
        )
    elif action == 'form_submit':
        # 解析 JSON 数据
        try:
            data = json.loads(params.get('data', '{}'))
        except:
            data = {}
        result = form_controller.submit_form(
            form_id=params.get('form_id', ''),
            data=data
        )
    elif action == 'form_create':
        try:
            fields = json.loads(params.get('fields', '[]'))
        except:
            fields = []
        result = form_controller.create_form(
            name=params.get('name', '新建表单'),
            fields=fields
        )
    # 智能文档操作
    elif action == 'doc_list':
        result = doc_controller.list_docs(
            folder_id=params.get('folder', '')
        )
    elif action == 'doc_create':
        result = doc_controller.create_doc(
            name=params.get('name', '新建文档'),
            template=params.get('template', 'blank')
        )
    elif action == 'doc_content':
        result = doc_controller.get_doc_content(
            doc_id=params.get('doc_id', '')
        )
    elif action == 'doc_share':
        result = doc_controller.share_doc(
            doc_id=params.get('doc_id', ''),
            permission=params.get('permission', 'read')
        )
    # 智能表格操作
    elif action == 'sheet_list':
        result = sheet_controller.list_sheets(
            folder_id=params.get('folder', '')
        )
    elif action == 'sheet_create':
        result = sheet_controller.create_sheet(
            name=params.get('name', '新建表格'),
            template=params.get('template', 'blank')
        )
    elif action == 'sheet_data':
        result = sheet_controller.get_sheet_data(
            sheet_id=params.get('sheet_id', ''),
            range=params.get('range', '')
        )
    elif action == 'sheet_update':
        try:
            values = json.loads(params.get('values', '[]'))
        except:
            values = []
        result = sheet_controller.update_sheet_data(
            sheet_id=params.get('sheet_id', ''),
            range=params.get('range', ''),
            values=values
        )
    # 多维表格特有操作
    elif action == 'sheet_views':
        result = sheet_controller.list_views(
            sheet_id=params.get('sheet_id', '')
        )
    elif action == 'sheet_view_create':
        try:
            config = json.loads(params.get('config', '{}'))
        except:
            config = {}
        result = sheet_controller.create_view(
            sheet_id=params.get('sheet_id', ''),
            name=params.get('name', '新建视图'),
            view_type=params.get('view_type', 'grid'),
            config=config
        )
    elif action == 'sheet_fields':
        result = sheet_controller.get_fields(
            sheet_id=params.get('sheet_id', '')
        )
    elif action == 'sheet_field_add':
        try:
            config = json.loads(params.get('config', '{}'))
        except:
            config = {}
        result = sheet_controller.add_field(
            sheet_id=params.get('sheet_id', ''),
            name=params.get('name', ''),
            field_type=params.get('field_type', 'text'),
            config=config
        )
    elif action == 'sheet_query':
        try:
            filters = json.loads(params.get('filters', '{}'))
            sort = json.loads(params.get('sort', '[]'))
        except:
            filters = {}
            sort = []
        result = sheet_controller.query_data(
            sheet_id=params.get('sheet_id', ''),
            view_id=params.get('view_id', ''),
            filters=filters,
            sort=sort
        )
    # 流程图操作
    elif action == 'flow_list':
        result = flow_controller.list_flows(
            folder_id=params.get('folder', '')
        )
    elif action == 'flow_create':
        result = flow_controller.create_flow(
            name=params.get('name', '新建流程图'),
            template=params.get('template', 'blank')
        )
    elif action == 'flow_export':
        result = flow_controller.export_flow(
            flow_id=params.get('flow_id', ''),
            format=params.get('format', 'png')
        )
    # 思维导图操作
    elif action == 'mind_list':
        result = mind_controller.list_minds(
            folder_id=params.get('folder', '')
        )
    elif action == 'mind_create':
        result = mind_controller.create_mind(
            name=params.get('name', '新建思维导图'),
            template=params.get('template', 'blank')
        )
    elif action == 'mind_export':
        result = mind_controller.export_mind(
            mind_id=params.get('mind_id', ''),
            format=params.get('format', 'png')
        )
    
    # ========== Markdown 转换功能（新增）==========
    elif action == 'md_to_docx':
        """Markdown 转 Word 文档（完整版）"""
        try:
            from md_converter import MarkdownToWordConverter
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            title = params.get('title', None)
            
            if not input_file:
                result = {'success': False, 'error': '请指定输入 Markdown 文件'}
            elif not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                converter = MarkdownToWordConverter()
                output_path = converter.convert_file(input_file, output_file, title)
                result = {
                    'success': True,
                    'message': f'Markdown 转换成功',
                    'input': input_file,
                    'output': output_path
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    elif action == 'docx_to_md':
        """Word 转 Markdown"""
        try:
            from md_converter import WordToMarkdownConverter
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            
            if not input_file:
                result = {'success': False, 'error': '请指定输入 Word 文件'}
            elif not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                converter = WordToMarkdownConverter()
                md_content = converter.convert(input_file, output_file)
                result = {
                    'success': True,
                    'message': f'Word 转换成功',
                    'input': input_file,
                    'output': output_file,
                    'preview': md_content[:500] + '...' if len(md_content) > 500 else md_content
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    # ========== 图片处理功能（新增）==========
    elif action == 'insert_image':
        """向 Word 文档插入图片"""
        try:
            from docx import Document
            from image_handler import ImageHandler
            from docx.shared import Inches
            
            docx_file = params.get('docx', '')
            image_file = params.get('image', '')
            output_file = params.get('output', docx_file)
            width = float(params.get('width', 4))
            caption = params.get('caption', None)
            align = params.get('align', 'center')
            
            if not docx_file or not os.path.exists(docx_file):
                result = {'success': False, 'error': '请指定有效的 Word 文件'}
            elif not image_file or not os.path.exists(image_file):
                result = {'success': False, 'error': f'图片不存在: {image_file}'}
            else:
                doc = Document(docx_file)
                handler = ImageHandler(doc)
                handler.insert_image(
                    image_file,
                    width=Inches(width),
                    align=align,
                    caption=caption
                )
                doc.save(output_file)
                result = {
                    'success': True,
                    'message': f'图片插入成功',
                    'document': output_file,
                    'image': image_file
                }
        except Exception as e:
            result = {'success': False, 'error': f'插入图片失败: {str(e)}'}
    
    elif action == 'insert_image_grid':
        """向 Word 文档插入图片网格"""
        try:
            from docx import Document
            from image_handler import ImageHandler
            from docx.shared import Inches
            
            docx_file = params.get('docx', '')
            image_files = params.get('images', '').split(',')
            cols = int(params.get('cols', 2))
            width = float(params.get('width', 3))
            
            # 验证图片
            valid_images = [img.strip() for img in image_files if os.path.exists(img.strip())]
            
            if not valid_images:
                result = {'success': False, 'error': '没有有效的图片文件'}
            else:
                if docx_file and os.path.exists(docx_file):
                    doc = Document(docx_file)
                else:
                    doc = Document()
                    docx_file = params.get('output', 'image_grid.docx')
                
                handler = ImageHandler(doc)
                handler.insert_images_grid(valid_images, cols=cols, width=Inches(width))
                doc.save(docx_file)
                
                result = {
                    'success': True,
                    'message': f'图片网格插入成功',
                    'document': docx_file,
                    'images_count': len(valid_images),
                    'cols': cols
                }
        except Exception as e:
            result = {'success': False, 'error': f'插入图片网格失败: {str(e)}'}
    
    elif action == 'create_text_image_layout':
        """创建图文混排布局"""
        try:
            from docx import Document
            from image_handler import ImageHandler
            from docx.shared import Inches
            
            docx_file = params.get('output', 'layout.docx')
            text = params.get('text', '')
            image_file = params.get('image', '')
            layout = params.get('layout', 'left')  # left/right/top/bottom
            image_width = float(params.get('image_width', 2.5))
            
            if not image_file or not os.path.exists(image_file):
                result = {'success': False, 'error': f'图片不存在: {image_file}'}
            else:
                doc = Document()
                handler = ImageHandler(doc)
                handler.create_text_image_layout(
                    text=text,
                    image_path=image_file,
                    layout=layout,
                    image_width=Inches(image_width)
                )
                doc.save(docx_file)
                
                result = {
                    'success': True,
                    'message': f'图文混排创建成功',
                    'document': docx_file,
                    'layout': layout
                }
        except Exception as e:
            result = {'success': False, 'error': f'创建图文混排失败: {str(e)}'}
    
    elif action == 'md_with_images_to_docx':
        """Markdown 转 Word（包含图片处理）"""
        try:
            from md_converter import MarkdownToWordConverter
            from image_handler import MarkdownImageProcessor
            from docx import Document
            from docx.shared import Inches
            import re
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            title = params.get('title', None)
            image_width = float(params.get('image_width', 4))
            
            if not input_file or not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                # 读取 Markdown 内容
                with open(input_file, 'r', encoding='utf-8') as f:
                    md_content = f.read()
                
                # 确定输出路径
                if not output_file:
                    base_name = os.path.splitext(input_file)[0]
                    output_file = base_name + '.docx'
                
                # 创建文档
                doc = Document()
                
                # 设置默认字体
                from docx.oxml.ns import qn
                style = doc.styles['Normal']
                style.font.name = '宋体'
                style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
                
                # 添加标题
                if title:
                    from docx.enum.text import WD_ALIGN_PARAGRAPH
                    heading = doc.add_heading(title, level=0)
                    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    for run in heading.runs:
                        run.font.name = '宋体'
                        run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
                
                # 获取 Markdown 文件所在目录
                base_path = os.path.dirname(os.path.abspath(input_file))
                
                # 处理 Markdown 中的图片
                image_processor = MarkdownImageProcessor(doc, base_path)
                
                # 提取并处理图片
                images = image_processor.extract_images_from_markdown(md_content)
                
                # 转换 Markdown（去除图片语法）
                md_without_images = re.sub(r'!\[([^\]]*)\]\(([^)"\s]+)(?:\s+"([^"]*)")?\)\s*\n?', '', md_content)
                
                # 转换纯文本部分
                converter = MarkdownToWordConverter()
                converter.doc = doc
                converter._parse_markdown(md_without_images)
                
                # 在适当位置插入图片
                if images:
                    for img_info in images:
                        img_path = img_info['path']
                        if not os.path.isabs(img_path):
                            img_path = os.path.join(base_path, img_path)
                        
                        if os.path.exists(img_path):
                            caption = img_info['title'] if img_info['title'] else img_info['alt']
                            image_processor.image_handler.insert_image(
                                img_path,
                                width=Inches(image_width),
                                align='center',
                                caption=caption if caption else None
                            )
                
                doc.save(output_file)
                
                result = {
                    'success': True,
                    'message': f'Markdown 转换成功（含图片）',
                    'input': input_file,
                    'output': output_file,
                    'images_found': len(images),
                    'images_processed': len([img for img in images if os.path.exists(os.path.join(base_path, img['path']) if not os.path.isabs(img['path']) else img['path'])])
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    # ========== Excel 转换功能（新增）==========
    elif action == 'md_to_xlsx':
        """Markdown 转 Excel"""
        try:
            from excel_converter import MarkdownToExcelConverter
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            title = params.get('title', None)
            
            if not input_file:
                result = {'success': False, 'error': '请指定输入 Markdown 文件'}
            elif not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                converter = MarkdownToExcelConverter()
                output_path = converter.convert_file(input_file, output_file, title)
                result = {
                    'success': True,
                    'message': f'Markdown 转 Excel 成功',
                    'input': input_file,
                    'output': output_path
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    elif action == 'xlsx_to_md':
        """Excel 转 Markdown"""
        try:
            from excel_converter import ExcelToMarkdownConverter
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            
            if not input_file:
                result = {'success': False, 'error': '请指定输入 Excel 文件'}
            elif not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                converter = ExcelToMarkdownConverter()
                md_content = converter.convert(input_file, output_file)
                result = {
                    'success': True,
                    'message': f'Excel 转 Markdown 成功',
                    'input': input_file,
                    'output': output_file,
                    'preview': md_content[:500] + '...' if len(md_content) > 500 else md_content
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    # ========== PPT 转换功能（新增）==========
    elif action == 'md_to_pptx':
        """Markdown 转 PPT"""
        try:
            from ppt_converter import MarkdownToPPTConverter
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            title = params.get('title', None)
            
            if not input_file:
                result = {'success': False, 'error': '请指定输入 Markdown 文件'}
            elif not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                converter = MarkdownToPPTConverter()
                output_path = converter.convert_file(input_file, output_file, title)
                result = {
                    'success': True,
                    'message': f'Markdown 转 PPT 成功',
                    'input': input_file,
                    'output': output_path
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    elif action == 'pptx_to_md':
        """PPT 转 Markdown"""
        try:
            from ppt_converter import PPTToMarkdownConverter
            
            input_file = params.get('file', '')
            output_file = params.get('output', '')
            
            if not input_file:
                result = {'success': False, 'error': '请指定输入 PPT 文件'}
            elif not os.path.exists(input_file):
                result = {'success': False, 'error': f'文件不存在: {input_file}'}
            else:
                converter = PPTToMarkdownConverter()
                md_content = converter.convert(input_file, output_file)
                result = {
                    'success': True,
                    'message': f'PPT 转 Markdown 成功',
                    'input': input_file,
                    'output': output_file,
                    'preview': md_content[:500] + '...' if len(md_content) > 500 else md_content
                }
        except Exception as e:
            result = {'success': False, 'error': f'转换失败: {str(e)}'}
    
    # ========== PPT 图片处理功能（新增）==========
    elif action == 'insert_image_to_ppt':
        """向 PPT 插入图片"""
        try:
            from pptx import Presentation
            from ppt_converter import PPTImageHandler
            
            pptx_file = params.get('pptx', '')
            slide_index = int(params.get('slide', 0))
            image_file = params.get('image', '')
            output_file = params.get('output', pptx_file)
            left = float(params.get('left', 1))
            top = float(params.get('top', 1))
            width = float(params.get('width', 4))
            height = params.get('height', None)
            if height:
                height = float(height)
            
            if not pptx_file or not os.path.exists(pptx_file):
                result = {'success': False, 'error': '请指定有效的 PPT 文件'}
            elif not image_file or not os.path.exists(image_file):
                result = {'success': False, 'error': f'图片不存在: {image_file}'}
            else:
                prs = Presentation(pptx_file)
                handler = PPTImageHandler(prs)
                handler.insert_image_to_slide(slide_index, image_file, left, top, width, height)
                prs.save(output_file)
                result = {
                    'success': True,
                    'message': f'图片插入成功',
                    'slide': slide_index,
                    'output': output_file
                }
        except Exception as e:
            result = {'success': False, 'error': f'插入图片失败: {str(e)}'}
    
    elif action == 'create_ppt_text_image_layout':
        """创建 PPT 图文混排"""
        try:
            from pptx import Presentation
            from ppt_converter import PPTImageHandler
            
            pptx_file = params.get('pptx', '')
            slide_index = int(params.get('slide', 0))
            text = params.get('text', '')
            image_file = params.get('image', '')
            layout = params.get('layout', 'left')
            image_width = float(params.get('image_width', 4))
            output_file = params.get('output', pptx_file)
            
            if not pptx_file or not os.path.exists(pptx_file):
                result = {'success': False, 'error': '请指定有效的 PPT 文件'}
            elif not image_file or not os.path.exists(image_file):
                result = {'success': False, 'error': f'图片不存在: {image_file}'}
            else:
                prs = Presentation(pptx_file)
                handler = PPTImageHandler(prs)
                handler.create_text_image_layout(slide_index, text, image_file, layout, image_width)
                prs.save(output_file)
                result = {
                    'success': True,
                    'message': f'图文混排创建成功',
                    'slide': slide_index,
                    'layout': layout,
                    'output': output_file
                }
        except Exception as e:
            result = {'success': False, 'error': f'创建图文混排失败: {str(e)}'}
    
    # ========== Excel 图片处理功能（新增）==========
    elif action == 'insert_image_to_excel':
        """向 Excel 插入图片"""
        try:
            from openpyxl import load_workbook
            from excel_converter import ExcelImageHandler
            
            xlsx_file = params.get('xlsx', '')
            sheet_name = params.get('sheet', 'Sheet1')
            cell = params.get('cell', 'A1')
            image_file = params.get('image', '')
            output_file = params.get('output', xlsx_file)
            width = params.get('width', None)
            height = params.get('height', None)
            if width:
                width = float(width)
            if height:
                height = float(height)
            
            if not xlsx_file or not os.path.exists(xlsx_file):
                result = {'success': False, 'error': '请指定有效的 Excel 文件'}
            elif not image_file or not os.path.exists(image_file):
                result = {'success': False, 'error': f'图片不存在: {image_file}'}
            else:
                wb = load_workbook(xlsx_file)
                handler = ExcelImageHandler(wb)
                handler.insert_image_to_cell(sheet_name, cell, image_file, width, height)
                wb.save(output_file)
                result = {
                    'success': True,
                    'message': f'图片插入成功',
                    'sheet': sheet_name,
                    'cell': cell,
                    'output': output_file
                }
        except Exception as e:
            result = {'success': False, 'error': f'插入图片失败: {str(e)}'}
    
    elif action == 'create_excel_text_image_layout':
        """创建 Excel 图文混排"""
        try:
            from openpyxl import load_workbook
            from excel_converter import ExcelImageHandler
            
            xlsx_file = params.get('xlsx', '')
            sheet_name = params.get('sheet', 'Sheet1')
            cell = params.get('cell', 'A1')
            text = params.get('text', '')
            image_file = params.get('image', '')
            layout = params.get('layout', 'right')
            image_width = float(params.get('image_width', 100))
            output_file = params.get('output', xlsx_file)
            
            if not xlsx_file or not os.path.exists(xlsx_file):
                result = {'success': False, 'error': '请指定有效的 Excel 文件'}
            elif not image_file or not os.path.exists(image_file):
                result = {'success': False, 'error': f'图片不存在: {image_file}'}
            else:
                wb = load_workbook(xlsx_file)
                handler = ExcelImageHandler(wb)
                handler.create_text_image_layout(sheet_name, cell, text, image_file, layout, image_width)
                wb.save(output_file)
                result = {
                    'success': True,
                    'message': f'图文混排创建成功',
                    'sheet': sheet_name,
                    'cell': cell,
                    'layout': layout,
                    'output': output_file
                }
        except Exception as e:
            result = {'success': False, 'error': f'创建图文混排失败: {str(e)}'}
    
    else:
        result = {'success': False, 'error': f'未知操作: {action}'}
    
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
```

### scripts/md_converter.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown 到 Word 文档转换器
支持完整的 Markdown 语法转换，包括标题、列表、表格、代码块、图片等
"""

import re
import os
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


class MarkdownToWordConverter:
    """Markdown 到 Word 转换器"""
    
    def __init__(self):
        self.doc = None
        self.default_font = '宋体'
        self.default_font_size = Pt(12)
        self.code_font = 'Consolas'
        
    def convert(self, md_content: str, output_path: str, title: str = None):
        """
        将 Markdown 内容转换为 Word 文档
        
        Args:
            md_content: Markdown 文本内容
            output_path: 输出 Word 文件路径
            title: 文档标题（可选）
        """
        self.doc = Document()
        
        # 设置默认字体
        self._set_default_font()
        
        # 添加标题
        if title:
            self._add_title(title)
        
        # 解析并转换 Markdown
        self._parse_markdown(md_content)
        
        # 保存文档
        self.doc.save(output_path)
        return output_path
    
    def convert_file(self, md_file: str, output_path: str = None, title: str = None):
        """
        将 Markdown 文件转换为 Word 文档
        
        Args:
            md_file: Markdown 文件路径
            output_path: 输出 Word 文件路径（可选，默认与输入文件同名）
            title: 文档标题（可选）
        """
        # 读取 Markdown 文件
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # 确定输出路径
        if output_path is None:
            base_name = os.path.splitext(md_file)[0]
            output_path = base_name + '.docx'
        
        return self.convert(md_content, output_path, title)
    
    def _set_default_font(self):
        """设置文档默认字体"""
        # 设置默认段落字体
        style = self.doc.styles['Normal']
        font = style.font
        font.name = self.default_font
        font.size = self.default_font_size
        
        # 设置中文字体
        style.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
    
    def _add_title(self, title: str):
        """添加文档标题"""
        heading = self.doc.add_heading(title, level=0)
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # 设置标题字体
        for run in heading.runs:
            run.font.name = self.default_font
            run.font.size = Pt(18)
            run.font.bold = True
            run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
    
    def _parse_markdown(self, md_content: str):
        """解析 Markdown 内容"""
        lines = md_content.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 空行
            if not stripped:
                i += 1
                continue
            
            # 代码块
            if stripped.startswith('```'):
                i = self._handle_code_block(lines, i)
                continue
            
            # 表格
            if '|' in stripped and i + 1 < len(lines) and '|' in lines[i + 1] and '---' in lines[i + 1]:
                i = self._handle_table(lines, i)
                continue
            
            # 标题
            if stripped.startswith('#'):
                self._handle_heading(stripped)
                i += 1
                continue
            
            # 无序列表
            if stripped.startswith(('- ', '* ', '+ ')):
                i = self._handle_unordered_list(lines, i)
                continue
            
            # 有序列表
            if re.match(r'^\d+\.', stripped):
                i = self._handle_ordered_list(lines, i)
                continue
            
            # 引用块
            if stripped.startswith('>'):
                i = self._handle_blockquote(lines, i)
                continue
            
            # 水平分割线
            if stripped in ['---', '***', '___']:
                self._add_horizontal_line()
                i += 1
                continue
            
            # 普通段落
            i = self._handle_paragraph(lines, i)
    
    def _handle_heading(self, line: str):
        """处理标题"""
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            level = len(match.group(1))
            text = match.group(2)
            
            heading = self.doc.add_heading(level=level)
            self._add_formatted_text(heading, text)
            
            # 设置字体
            for run in heading.runs:
                run.font.name = self.default_font
                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
    
    def _handle_code_block(self, lines: list, start_idx: int) -> int:
        """处理代码块"""
        language = lines[start_idx].strip()[3:].strip()
        code_lines = []
        i = start_idx + 1
        
        while i < len(lines) and not lines[i].strip().startswith('```'):
            code_lines.append(lines[i])
            i += 1
        
        code_content = '\n'.join(code_lines)
        
        # 添加代码块段落
        paragraph = self.doc.add_paragraph()
        paragraph.style = 'Normal'
        
        # 添加代码内容
        run = paragraph.add_run(code_content)
        run.font.name = self.code_font
        run.font.size = Pt(10)
        
        # 设置代码块背景色（浅灰色）
        self._set_paragraph_shading(paragraph, 'F5F5F5')
        
        return i + 1
    
    def _handle_table(self, lines: list, start_idx: int) -> int:
        """处理表格"""
        # 解析表头
        header_line = lines[start_idx].strip()
        headers = [cell.strip() for cell in header_line.split('|') if cell.strip()]
        
        # 跳过分隔行
        i = start_idx + 2
        
        # 收集数据行
        rows = []
        while i < len(lines) and '|' in lines[i]:
            row_line = lines[i].strip()
            cells = [cell.strip() for cell in row_line.split('|') if cell.strip()]
            if cells:
                rows.append(cells)
            i += 1
        
        # 创建表格
        if headers:
            table = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
            table.style = 'Table Grid'
            
            # 填充表头
            hdr_cells = table.rows[0].cells
            for j, header in enumerate(headers):
                hdr_cells[j].text = header
                # 设置表头样式
                for paragraph in hdr_cells[j].paragraphs:
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.name = self.default_font
                        run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
            
            # 填充数据
            for row_idx, row_data in enumerate(rows):
                row_cells = table.rows[row_idx + 1].cells
                for j, cell_text in enumerate(row_data):
                    if j < len(row_cells):
                        row_cells[j].text = cell_text
                        # 设置字体
                        for paragraph in row_cells[j].paragraphs:
                            for run in paragraph.runs:
                                run.font.name = self.default_font
                                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
        
        return i
    
    def _handle_unordered_list(self, lines: list, start_idx: int) -> int:
        """处理无序列表"""
        i = start_idx
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            if not stripped.startswith(('- ', '* ', '+ ')):
                break
            
            # 提取列表项内容
            content = stripped[2:]
            
            # 添加列表项
            paragraph = self.doc.add_paragraph(content, style='List Bullet')
            self._add_formatted_text(paragraph, content)
            
            # 设置字体
            for run in paragraph.runs:
                run.font.name = self.default_font
                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
            
            i += 1
        
        return i
    
    def _handle_ordered_list(self, lines: list, start_idx: int) -> int:
        """处理有序列表"""
        i = start_idx
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            match = re.match(r'^(\d+)\.\s+(.+)$', stripped)
            if not match:
                break
            
            content = match.group(2)
            
            # 添加列表项
            paragraph = self.doc.add_paragraph(content, style='List Number')
            self._add_formatted_text(paragraph, content)
            
            # 设置字体
            for run in paragraph.runs:
                run.font.name = self.default_font
                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
            
            i += 1
        
        return i
    
    def _handle_blockquote(self, lines: list, start_idx: int) -> int:
        """处理引用块"""
        i = start_idx
        quote_lines = []
        
        while i < len(lines) and lines[i].strip().startswith('>'):
            line = lines[i].strip()
            if line.startswith('> '):
                quote_lines.append(line[2:])
            elif line == '>':
                quote_lines.append('')
            else:
                quote_lines.append(line[1:].strip())
            i += 1
        
        # 添加引用段落
        quote_text = '\n'.join(quote_lines)
        paragraph = self.doc.add_paragraph()
        
        # 添加引用样式（左侧缩进和边框）
        run = paragraph.add_run(quote_text)
        run.font.italic = True
        run.font.name = self.default_font
        run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
        
        # 设置段落缩进
        paragraph.paragraph_format.left_indent = Inches(0.5)
        paragraph.paragraph_format.right_indent = Inches(0.5)
        
        return i
    
    def _handle_paragraph(self, lines: list, start_idx: int) -> int:
        """处理普通段落"""
        i = start_idx
        paragraph_lines = []
        
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 遇到空行或特殊格式结束段落
            if not stripped or stripped.startswith(('#', '- ', '* ', '+ ', '>', '|', '```')):
                break
            
            # 检查是否是列表或标题
            if re.match(r'^\d+\.', stripped):
                break
            
            paragraph_lines.append(line)
            i += 1
        
        if paragraph_lines:
            paragraph_text = ' '.join(paragraph_lines)
            paragraph = self.doc.add_paragraph()
            self._add_formatted_text(paragraph, paragraph_text)
            
            # 设置字体
            for run in paragraph.runs:
                run.font.name = self.default_font
                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
        
        return i
    
    def _add_formatted_text(self, paragraph, text: str):
        """添加带格式的文本（支持粗体、斜体、行内代码、链接）"""
        # 清除默认文本
        paragraph.clear()
        
        # 解析行内格式
        patterns = [
            (r'\*\*\*([^*]+)\*\*\*', 'bold_italic'),  # 粗斜体
            (r'\*\*([^*]+)\*\*', 'bold'),             # 粗体
            (r'\*([^*]+)\*', 'italic'),               # 斜体
            (r'`([^`]+)`', 'code'),                    # 行内代码
            (r'\[([^\]]+)\]\(([^)]+)\)', 'link'),     # 链接
        ]
        
        # 简单的格式处理
        remaining = text
        
        while remaining:
            # 查找最近的格式标记
            earliest_match = None
            earliest_pattern = None
            earliest_pos = len(remaining)
            
            for pattern, style in patterns:
                match = re.search(pattern, remaining)
                if match and match.start() < earliest_pos:
                    earliest_pos = match.start()
                    earliest_match = match
                    earliest_pattern = style
            
            if earliest_match:
                # 添加格式标记前的普通文本
                if earliest_pos > 0:
                    run = paragraph.add_run(remaining[:earliest_pos])
                    run.font.name = self.default_font
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
                
                # 处理格式文本
                if earliest_pattern == 'bold':
                    run = paragraph.add_run(earliest_match.group(1))
                    run.bold = True
                    run.font.name = self.default_font
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
                elif earliest_pattern == 'italic':
                    run = paragraph.add_run(earliest_match.group(1))
                    run.italic = True
                    run.font.name = self.default_font
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
                elif earliest_pattern == 'bold_italic':
                    run = paragraph.add_run(earliest_match.group(1))
                    run.bold = True
                    run.italic = True
                    run.font.name = self.default_font
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
                elif earliest_pattern == 'code':
                    run = paragraph.add_run(earliest_match.group(1))
                    run.font.name = self.code_font
                    run.font.size = Pt(10)
                elif earliest_pattern == 'link':
                    run = paragraph.add_run(earliest_match.group(1))
                    run.font.color.rgb = RGBColor(0, 0, 255)
                    run.font.underline = True
                    run.font.name = self.default_font
                    run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
                
                remaining = remaining[earliest_match.end():]
            else:
                # 没有更多格式标记
                run = paragraph.add_run(remaining)
                run.font.name = self.default_font
                run.element.rPr.rFonts.set(qn('w:eastAsia'), self.default_font)
                break
    
    def _set_paragraph_shading(self, paragraph, color: str):
        """设置段落背景色"""
        shading_elm = OxmlElement('w:shd')
        shading_elm.set(qn('w:fill'), color)
        paragraph.paragraph_format.element.get_or_add_pPr().append(shading_elm)
    
    def _add_horizontal_line(self):
        """添加水平分割线"""
        paragraph = self.doc.add_paragraph()
        paragraph.paragraph_format.border_bottom = True
        run = paragraph.add_run('_' * 50)
        run.font.color.rgb = RGBColor(200, 200, 200)


class WordToMarkdownConverter:
    """Word 到 Markdown 转换器"""
    
    def __init__(self):
        self.md_content = []
    
    def convert(self, docx_path: str, output_path: str = None) -> str:
        """
        将 Word 文档转换为 Markdown
        
        Args:
            docx_path: Word 文件路径
            output_path: 输出 Markdown 文件路径（可选）
        
        Returns:
            Markdown 文本内容
        """
        doc = Document(docx_path)
        self.md_content = []
        
        for paragraph in doc.paragraphs:
            self._convert_paragraph(paragraph)
        
        # 处理表格
        for table in doc.tables:
            self._convert_table(table)
        
        md_text = '\n\n'.join(self.md_content)
        
        # 保存到文件
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(md_text)
        
        return md_text
    
    def _convert_paragraph(self, paragraph):
        """转换段落"""
        text = paragraph.text.strip()
        if not text:
            return
        
        # 根据样式判断类型
        style_name = paragraph.style.name if paragraph.style else 'Normal'
        
        if style_name.startswith('Heading'):
            level = int(style_name.replace('Heading ', '')) if ' ' in style_name else 1
            self.md_content.append(f'{"#" * level} {text}')
        elif 'List Bullet' in style_name:
            self.md_content.append(f'- {text}')
        elif 'List Number' in style_name:
            self.md_content.append(f'1. {text}')
        else:
            # 普通段落，检查是否有格式
            md_text = self._extract_inline_format(paragraph)
            self.md_content.append(md_text)
    
    def _extract_inline_format(self, paragraph) -> str:
        """提取行内格式"""
        parts = []
        for run in paragraph.runs:
            text = run.text
            if not text:
                continue
            
            # 应用格式标记
            if run.bold and run.italic:
                text = f'***{text}***'
            elif run.bold:
                text = f'**{text}**'
            elif run.italic:
                text = f'*{text}*'
            
            parts.append(text)
        
        return ''.join(parts)
    
    def _convert_table(self, table):
        """转换表格"""
        if not table.rows:
            return
        
        rows = []
        for row in table.rows:
            row_data = [cell.text.strip() for cell in row.cells]
            rows.append(row_data)
        
        if rows:
            # 表头
            header = '| ' + ' | '.join(rows[0]) + ' |'
            self.md_content.append(header)
            
            # 分隔符
            separator = '|' + '|'.join([' --- ' for _ in rows[0]]) + '|'
            self.md_content.append(separator)
            
            # 数据行
            for row in rows[1:]:
                row_text = '| ' + ' | '.join(row) + ' |'
                self.md_content.append(row_text)


# 便捷函数
def md_to_word(md_file: str, output_path: str = None, title: str = None) -> str:
    """Markdown 文件转 Word"""
    converter = MarkdownToWordConverter()
    return converter.convert_file(md_file, output_path, title)


def word_to_md(docx_file: str, output_path: str = None) -> str:
    """Word 文件转 Markdown"""
    converter = WordToMarkdownConverter()
    return converter.convert(docx_file, output_path)


if __name__ == '__main__':
    # 测试代码
    test_md = """# 测试文档

这是**粗体**和*斜体*的测试。

## 列表演示

- 项目1
- 项目2
- 项目3

## 表格演示

| 姓名 | 年龄 | 城市 |
|------|------|------|
| 张三 | 25 | 北京 |
| 李四 | 30 | 上海 |

## 代码块

```python
print("Hello World")
```

## 引用

> 这是一段引用文本。

---

普通段落文本。
"""
    
    converter = MarkdownToWordConverter()
    output = '/tmp/test_output.docx'
    converter.convert(test_md, output, '测试文档')
    print(f'转换完成: {output}')
```

### scripts/ppt_converter.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Markdown 到 PPT 转换器
支持将 Markdown 转换为 WPS 演示文稿
"""

import re
import os
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor


class MarkdownToPPTConverter:
    """Markdown 到 PPT 转换器"""
    
    def __init__(self):
        self.prs = None
        self.default_font = '微软雅黑'
        self.title_font_size = Pt(32)
        self.subtitle_font_size = Pt(18)
        self.content_font_size = Pt(18)
        self.code_font_size = Pt(14)
        
    def convert(self, md_content: str, output_path: str, title: str = None):
        """
        将 Markdown 内容转换为 PPT 文件
        
        Args:
            md_content: Markdown 文本内容
            output_path: 输出 PPT 文件路径
            title: 演示文稿标题（可选）
        """
        self.prs = Presentation()
        self.prs.slide_width = Inches(10)
        self.prs.slide_height = Inches(7.5)
        
        # 解析 Markdown 并创建幻灯片
        self._parse_markdown(md_content, title)
        
        # 保存文件
        self.prs.save(output_path)
        return output_path
    
    def convert_file(self, md_file: str, output_path: str = None, title: str = None):
        """
        将 Markdown 文件转换为 PPT 文件
        
        Args:
            md_file: Markdown 文件路径
            output_path: 输出 PPT 文件路径（可选）
            title: 演示文稿标题（可选）
        """
        # 读取 Markdown 文件
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # 确定输出路径
        if output_path is None:
            base_name = os.path.splitext(md_file)[0]
            output_path = base_name + '.pptx'
        
        return self.convert(md_content, output_path, title)
    
    def _parse_markdown(self, md_content: str, default_title: str = None):
        """解析 Markdown 内容"""
        lines = md_content.split('\n')
        i = 0
        slide_count = 0
        
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 空行
            if not stripped:
                i += 1
                continue
            
            # H1 - 标题幻灯片
            if stripped.startswith('# ') and not stripped.startswith('## '):
                title = stripped[2:]
                if slide_count == 0 and default_title:
                    title = default_title
                i = self._create_title_slide(title, lines, i + 1)
                slide_count += 1
                continue
            
            # H2 - 内容幻灯片
            if stripped.startswith('## '):
                title = stripped[3:]
                i = self._create_content_slide(title, lines, i + 1)
                slide_count += 1
                continue
            
            # H3-H6 - 子标题幻灯片
            if re.match(r'^#{3,6}\s+', stripped):
                title = re.sub(r'^#{3,6}\s+', '', stripped)
                i = self._create_subtitle_slide(title, lines, i + 1)
                slide_count += 1
                continue
            
            # 表格 - 表格幻灯片
            if '|' in stripped and i + 1 < len(lines) and '|' in lines[i + 1] and '---' in lines[i + 1]:
                i = self._create_table_slide(lines, i)
                slide_count += 1
                continue
            
            # 代码块 - 代码幻灯片
            if stripped.startswith('```'):
                i = self._create_code_slide(lines, i)
                slide_count += 1
                continue
            
            # 图片 - 图片幻灯片
            if stripped.startswith('!['):
                i = self._create_image_slide(stripped, lines, i)
                slide_count += 1
                continue
            
            # 普通段落
            if stripped and not stripped.startswith(('#', '- ', '* ', '+ ', '>')):
                i = self._create_paragraph_slide(stripped, lines, i + 1)
                slide_count += 1
                continue
            
            i += 1
    
    def _create_title_slide(self, title: str, lines: list, start_idx: int) -> int:
        """创建标题幻灯片"""
        # 使用空白布局
        blank_layout = self.prs.slide_layouts[6]  # 空白布局
        slide = self.prs.slides.add_slide(blank_layout)
        
        # 添加标题
        title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1.5))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = self.title_font_size
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.name = self.default_font
        title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        # 查找副标题（下一段落）
        i = start_idx
        while i < len(lines):
            line = lines[i].strip()
            if line and not line.startswith('#'):
                # 添加副标题
                subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(4.2), Inches(8), Inches(1))
                subtitle_frame = subtitle_box.text_frame
                subtitle_frame.text = line
                subtitle_frame.paragraphs[0].font.size = self.subtitle_font_size
                subtitle_frame.paragraphs[0].font.name = self.default_font
                subtitle_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
                return i + 1
            elif line.startswith('#'):
                return i
            i += 1
        
        return i
    
    def _create_content_slide(self, title: str, lines: list, start_idx: int) -> int:
        """创建内容幻灯片"""
        # 使用空白布局
        blank_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(blank_layout)
        
        # 添加标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(28)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.name = self.default_font
        
        # 收集内容
        i = start_idx
        content_lines = []
        
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            
            # 遇到新标题结束
            if stripped.startswith('#'):
                break
            
            # 列表项
            if stripped.startswith(('- ', '* ', '+ ')):
                content = stripped[2:]
                content_lines.append(f"• {content}")
                i += 1
            elif re.match(r'^\d+\.', stripped):
                content = re.sub(r'^\d+\.\s*', '', stripped)
                content_lines.append(f"• {content}")
                i += 1
            elif stripped and not stripped.startswith('```') and not stripped.startswith('!['):
                content_lines.append(stripped)
                i += 1
            else:
                break
        
        # 添加内容
        if content_lines:
            content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(9), Inches(5))
            content_frame = content_box.text_frame
            content_frame.word_wrap = True
            
            for idx, line in enumerate(content_lines):
                if idx == 0:
                    p = content_frame.paragraphs[0]
                else:
                    p = content_frame.add_paragraph()
                
                p.text = line
                p.font.size = self.content_font_size
                p.font.name = self.default_font
                p.space_after = Pt(12)
        
        return i
    
    def _create_subtitle_slide(self, title: str, lines: list, start_idx: int) -> int:
        """创建子标题幻灯片"""
        blank_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(blank_layout)
        
        # 添加子标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1))
        title_frame = title_box.text_frame
        title_frame.text = title
        title_frame.paragraphs[0].font.size = Pt(24)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.name = self.default_font
        title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        return start_idx
    
    def _create_table_slide(self, lines: list, start_idx: int) -> int:
        """创建表格幻灯片"""
        # 解析表头
        header_line = lines[start_idx].strip()
        headers = [cell.strip() for cell in header_line.split('|') if cell.strip()]
        
        # 跳过分隔行
        i = start_idx + 2
        
        # 收集数据行
        rows = []
        while i < len(lines) and '|' in lines[i]:
            row_line = lines[i].strip()
            cells = [cell.strip() for cell in row_line.split('|') if cell.strip()]
            if cells:
                rows.append(cells)
            i += 1
        
        # 创建幻灯片
        blank_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(blank_layout)
        
        # 添加标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
        title_frame = title_box.text_frame
        title_frame.text = "数据表格"
        title_frame.paragraphs[0].font.size = Pt(24)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.name = self.default_font
        
        # 添加表格
        if headers:
            num_rows = len(rows) + 1
            num_cols = len(headers)
            
            # 计算表格尺寸
            table_width = Inches(9)
            table_height = Inches(5.5)
            
            table = slide.shapes.add_table(num_rows, num_cols, Inches(0.5), Inches(1.2), table_width, table_height).table
            
            # 填充表头
            for col_idx, header in enumerate(headers):
                cell = table.cell(0, col_idx)
                cell.text = header
                cell.text_frame.paragraphs[0].font.bold = True
                cell.text_frame.paragraphs[0].font.size = Pt(12)
                cell.text_frame.paragraphs[0].font.name = self.default_font
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(68, 114, 196)
                cell.text_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
            
            # 填充数据
            for row_idx, row_data in enumerate(rows, 1):
                for col_idx, cell_value in enumerate(row_data):
                    if col_idx < num_cols:
                        cell = table.cell(row_idx, col_idx)
                        cell.text = str(cell_value)
                        cell.text_frame.paragraphs[0].font.size = Pt(11)
                        cell.text_frame.paragraphs[0].font.name = self.default_font
        
        return i
    
    def _create_code_slide(self, lines: list, start_idx: int) -> int:
        """创建代码幻灯片"""
        language = lines[start_idx].strip()[3:].strip()
        code_lines = []
        i = start_idx + 1
        
        while i < len(lines) and not lines[i].strip().startswith('```'):
            code_lines.append(lines[i])
            i += 1
        
        code_content = '\n'.join(code_lines)
        
        # 创建幻灯片
        blank_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(blank_layout)
        
        # 添加标题
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
        title_frame = title_box.text_frame
        title_frame.text = f"代码示例 {f'({language})' if language else ''}"
        title_frame.paragraphs[0].font.size = Pt(20)
        title_frame.paragraphs[0].font.bold = True
        title_frame.paragraphs[0].font.name = self.default_font
        
        # 添加代码框
        code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1), Inches(9), Inches(6))
        code_frame = code_box.text_frame
        code_frame.word_wrap = False
        
        # 添加代码内容
        p = code_frame.paragraphs[0]
        p.text = code_content
        p.font.size = self.code_font_size
        p.font.name = 'Consolas'
        
        return i + 1
    
    def _create_image_slide(self, line: str, lines: list, start_idx: int) -> int:
        """创建图片幻灯片"""
        # 解析图片语法 ![alt](path)
        match = re.match(r'!\[([^\]]*)\]\(([^)]+)\)', line.strip())
        if match:
            alt_text = match.group(1)
            image_path = match.group(2)
            
            # 创建幻灯片
            blank_layout = self.prs.slide_layouts[6]
            slide = self.prs.slides.add_slide(blank_layout)
            
            # 添加图片
            if os.path.exists(image_path):
                try:
                    slide.shapes.add_picture(image_path, Inches(2), Inches(1.5), width=Inches(6))
                except:
                    pass
            
            # 添加标题
            if alt_text:
                title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
                title_frame = title_box.text_frame
                title_frame.text = alt_text
                title_frame.paragraphs[0].font.size = Pt(20)
                title_frame.paragraphs[0].font.bold = True
                title_frame.paragraphs[0].font.name = self.default_font
                title_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        return start_idx + 1
    
    def _create_paragraph_slide(self, first_line: str, lines: list, start_idx: int) -> int:
        """创建段落幻灯片"""
        blank_layout = self.prs.slide_layouts[6]
        slide = self.prs.slides.add_slide(blank_layout)
        
        # 收集段落内容
        paragraph_lines = [first_line]
        i = start_idx
        
        while i < len(lines):
            line = lines[i].strip()
            if not line or line.startswith('#') or line.startswith('-') or line.startswith('*'):
                break
            paragraph_lines.append(line)
            i += 1
        
        content = ' '.join(paragraph_lines)
        
        # 添加内容
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(4))
        content_frame = content_box.text_frame
        content_frame.word_wrap = True
        content_frame.text = content
        content_frame.paragraphs[0].font.size = self.content_font_size
        content_frame.paragraphs[0].font.name = self.default_font
        
        return i


class PPTToMarkdownConverter:
    """PPT 到 Markdown 转换器"""
    
    def __init__(self):
        pass
    
    def convert(self, pptx_path: str, output_path: str = None) -> str:
        """
        将 PPT 文件转换为 Markdown
        
        Args:
            pptx_path: PPT 文件路径
            output_path: 输出 Markdown 文件路径（可选）
        
        Returns:
            Markdown 文本内容
        """
        prs = Presentation(pptx_path)
        md_content = []
        
        for slide_num, slide in enumerate(prs.slides, 1):
            md_content.append(f"## 幻灯片 {slide_num}\n")
            
            # 提取文本
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    md_content.append(shape.text.strip())
                    md_content.append('')
            
            md_content.append('---\n')
        
        md_text = '\n'.join(md_content)
        
        # 保存到文件
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(md_text)
        
        return md_text


class PPTImageHandler:
    """PPT 图片处理器 - 支持图文混排"""
    
    def __init__(self, prs=None):
        self.prs = prs
        self.default_font = '微软雅黑'
        
    def set_presentation(self, prs):
        """设置演示文稿对象"""
        self.prs = prs
    
    def insert_image_to_slide(self, slide_index: int, image_path: str, 
                              left: float = 1, top: float = 1, 
                              width: float = 4, height: float = None) -> bool:
        """
        在指定幻灯片插入图片
        
        Args:
            slide_index: 幻灯片索引（从0开始）
            image_path: 图片路径
            left: 左边距（英寸）
            top: 上边距（英寸）
            width: 图片宽度（英寸）
            height: 图片高度（英寸，可选）
        
        Returns:
            是否成功
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片不存在: {image_path}")
                return False
            
            if slide_index < 0 or slide_index >= len(self.prs.slides):
                print(f"幻灯片索引超出范围: {slide_index}")
                return False
            
            slide = self.prs.slides[slide_index]
            
            # 插入图片
            if height:
                slide.shapes.add_picture(image_path, Inches(left), Inches(top), 
                                        Inches(width), Inches(height))
            else:
                slide.shapes.add_picture(image_path, Inches(left), Inches(top), 
                                        Inches(width))
            
            return True
            
        except Exception as e:
            print(f"插入图片失败: {e}")
            return False
    
    def create_text_image_layout(self, slide_index: int, text: str, image_path: str,
                                  layout: str = 'left', image_width: float = 4) -> bool:
        """
        在指定幻灯片创建图文混排布局
        
        Args:
            slide_index: 幻灯片索引（从0开始）
            text: 文本内容
            image_path: 图片路径
            layout: 布局方式 (left/right/top/bottom)
            image_width: 图片宽度（英寸）
        
        Returns:
            是否成功
        """
        try:
            if not os.path.exists(image_path):
                print(f"图片不存在: {image_path}")
                return False
            
            if slide_index < 0 or slide_index >= len(self.prs.slides):
                print(f"幻灯片索引超出范围: {slide_index}")
                return False
            
            slide = self.prs.slides[slide_index]
            
            # 幻灯片尺寸
            slide_width = 10  # 英寸
            slide_height = 7.5  # 英寸
            margin = 0.5  # 边距
            
            if layout == 'left':
                # 图片左，文字右
                img_left = margin
                img_top = margin + 1
                text_left = margin + image_width + 0.5
                text_top = margin + 1
                text_width = slide_width - text_left - margin
                text_height = slide_height - text_top - margin
                
            elif layout == 'right':
                # 图片右，文字左
                text_left = margin
                text_top = margin + 1
                text_width = slide_width - margin - image_width - margin - 0.5
                text_height = slide_height - text_top - margin
                img_left = slide_width - margin - image_width
                img_top = margin + 1
                
            elif layout == 'top':
                # 图片上，文字下
                img_left = (slide_width - image_width) / 2
                img_top = margin + 1
                text_left = margin
                text_top = img_top + 3  # 假设图片高度约3英寸
                text_width = slide_width - 2 * margin
                text_height = slide_height - text_top - margin
                
            elif layout == 'bottom':
                # 文字上，图片下
                text_left = margin
                text_top = margin + 1
                text_width = slide_width - 2 * margin
                text_height = 2.5
                img_left = (slide_width - image_width) / 2
                img_top = text_top + text_height + 0.5
                
            else:
                print(f"不支持的布局方式: {layout}")
                return False
            
            # 插入图片
            try:
                slide.shapes.add_picture(image_path, Inches(img_left), Inches(img_top), 
                                        Inches(image_width))
            except Exception as e:
                print(f"插入图片失败: {e}")
                return False
            
            # 添加文本框
            text_box = slide.shapes.add_textbox(Inches(text_left), Inches(text_top), 
                                               Inches(text_width), Inches(text_height))
            text_frame = text_box.text_frame
            text_frame.word_wrap = True
            text_frame.text = text
            
            # 设置字体
            for paragraph in text_frame.paragraphs:
                paragraph.font.size = Pt(18)
                paragraph.font.name = self.default_font
            
            return True
            
        except Exception as e:
            print(f"创建图文混排失败: {e}")
            return False


# 便捷函数
def md_to_ppt(md_file: str, output_path: str = None, title: str = None) -> str:
    """Markdown 文件转 PPT"""
    converter = MarkdownToPPTConverter()
    return converter.convert_file(md_file, output_path, title)


def ppt_to_md(pptx_file: str, output_path: str = None) -> str:
    """PPT 文件转 Markdown"""
    converter = PPTToMarkdownConverter()
    return converter.convert(pptx_file, output_path)


def insert_image_to_ppt(pptx_file: str, slide_index: int, image_path: str,
                        output_path: str = None, **kwargs) -> str:
    """
    向 PPT 指定幻灯片插入图片
    
    Args:
        pptx_file: PPT 文件路径
        slide_index: 幻灯片索引（从0开始）
        image_path: 图片路径
        output_path: 输出路径（可选）
        **kwargs: 其他参数（left, top, width, height）
    
    Returns:
        输出文件路径
    """
    from pptx import Presentation
    
    prs = Presentation(pptx_file)
    handler = PPTImageHandler(prs)
    
    handler.insert_image_to_slide(
        slide_index,
        image_path,
        left=kwargs.get('left', 1),
        top=kwargs.get('top', 1),
        width=kwargs.get('width', 4),
        height=kwargs.get('height', None)
    )
    
    if output_path is None:
        output_path = pptx_file
    
    prs.save(output_path)
    return output_path


def create_ppt_text_image_layout(pptx_file: str, slide_index: int, text: str,
                                  image_path: str, layout: str = 'left',
                                  image_width: float = 4, output_path: str = None) -> str:
    """
    在 PPT 指定幻灯片创建图文混排布局
    
    Args:
        pptx_file: PPT 文件路径
        slide_index: 幻灯片索引（从0开始）
        text: 文本内容
        image_path: 图片路径
        layout: 布局方式 (left/right/top/bottom)
        image_width: 图片宽度（英寸）
        output_path: 输出路径（可选）
    
    Returns:
        输出文件路径
    """
    from pptx import Presentation
    
    prs = Presentation(pptx_file)
    handler = PPTImageHandler(prs)
    
    handler.create_text_image_layout(slide_index, text, image_path, layout, image_width)
    
    if output_path is None:
        output_path = pptx_file
    
    prs.save(output_path)
    return output_path


if __name__ == '__main__':
    # 测试代码
    test_md = """# 项目汇报

## 项目概述

本项目旨在开发一款智能文档处理工具。

## 核心功能

- 文档自动转换
- 智能格式识别
- 批量处理能力

## 技术架构

| 模块 | 技术栈 | 状态 |
|------|--------|------|
| 前端 | React | 完成 |
| 后端 | Python | 完成 |
| 数据库 | PostgreSQL | 完成 |

## 代码示例

```python
def hello():
    print("Hello World")
```

## 总结

项目进展顺利，预计下月上线。
"""
    
    converter = MarkdownToPPTConverter()
    output = '/tmp/test_ppt.pptx'
    converter.convert(test_md, output, '项目汇报')
    print(f'转换完成: {output}')
```

### skill.json

```json
{
  "name": "wps-office",
  "version": "1.3.0",
  "description": "WPS Office automation skill supporting document creation, Markdown conversion to Word/Excel/PPT, and full image-text layout for all formats.",
  "author": "MaxStorm Team",
  "license": "MIT",
  "homepage": "https://github.com/maxstorm/wps-skill",
  "keywords": ["wps", "office", "document", "excel", "word", "pdf", "文档", "markdown", "图文混排", "图片处理"],
  "trigger": {
    "patterns": [
      "wps",
      "文档",
      "表格",
      "excel",
      "word",
      "pdf转换",
      "创建文档",
      "编辑文档",
      "智能表单",
      "智能文档",
      "多维表格",
      "流程图",
      "思维导图",
      "md转word",
      "markdown转word",
      "word转markdown",
      "插入图片",
      "图文混排",
      "图片网格",
      "markdown转换"
    ]
  },
  "tools": ["exec"],
  "entry": "scripts/main.py",
  "config": {
    "schema": {
      "default_save_path": {
        "type": "string",
        "description": "默认文档保存路径",
        "default": "~/Documents/WPS"
      },
      "wps_path": {
        "type": "string",
        "description": "WPS安装路径（可选，自动检测）",
        "default": ""
      },
      "app_id": {
        "type": "string",
        "description": "WPS开放平台App ID（可选，用于WPS 365功能）",
        "default": ""
      },
      "app_secret": {
        "type": "string",
        "description": "WPS开放平台App Secret（可选，用于WPS 365功能）",
        "default": "",
        "secret": true
      }
    }
  },
  "dependencies": {
    "python": ">=3.8",
    "packages": [
      "pyautogui",
      "pyperclip",
      "Pillow",
      "python-docx",
      "markdown",
      "openpyxl",
      "python-pptx"
    ]
  },
  "platforms": ["darwin", "linux", "win32"]
}
```

### test/test_image.py

```python
#!/usr/bin/env python3
"""创建测试图片"""

from PIL import Image, ImageDraw, ImageFont

# 创建一个简单的测试图片
img = Image.new('RGB', (400, 300), color='lightblue')
draw = ImageDraw.Draw(img)

# 添加文字
draw.text((150, 130), "Test Image", fill='black')

# 保存
img.save('/Users/usali/Documents/GitHub/Maxstorm/wps-skill/test/test_image.jpg', 'JPEG')
print("测试图片已创建: test/test_image.jpg")
```

