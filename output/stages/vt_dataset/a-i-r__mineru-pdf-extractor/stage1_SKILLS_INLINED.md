---
name: mineru-pdf-extractor
description: Extract PDF content to Markdown using MinerU API. Supports formulas, tables, OCR. Provides both local file and online URL parsing methods.
author: Community
version: 1.0.0
homepage: https://mineru.net/
source: https://github.com/opendatalab/MinerU
env:
  - name: MINERU_TOKEN
    description: "MinerU API token for authentication (primary)"
    required: true
  - name: MINERU_API_KEY
    description: "Alternative API token if MINERU_TOKEN is not set"
    required: false
  - name: MINERU_BASE_URL
    description: "API base URL (optional, defaults to https://mineru.net/api/v4)"
    required: false
    default: "https://mineru.net/api/v4"
tools:
  required:
    - name: curl
      description: "HTTP client for API requests and file downloads"
    - name: unzip
      description: "Archive extraction tool for result ZIP files"
  optional:
    - name: jq
      description: "JSON processor for enhanced parsing and security (recommended)"
---

# MinerU PDF Extractor

Extract PDF documents to structured Markdown using the MinerU API. Supports formula recognition, table extraction, and OCR.

> **Note**: This is a community skill, not an official MinerU product. You need to obtain your own API key from [MinerU](https://mineru.net/).

---

## 📁 Skill Structure

```
mineru-pdf-extractor/
├── SKILL.md                          # English documentation
├── SKILL_zh.md                       # Chinese documentation
├── docs/                             # Documentation
│   ├── Local_File_Parsing_Guide.md   # Local PDF parsing detailed guide (English)
│   ├── Online_URL_Parsing_Guide.md   # Online PDF parsing detailed guide (English)
│   ├── MinerU_本地文档解析完整流程.md  # Local parsing complete guide (Chinese)
│   └── MinerU_在线文档解析完整流程.md  # Online parsing complete guide (Chinese)
└── scripts/                          # Executable scripts
    ├── local_file_step1_apply_upload_url.sh    # Local parsing Step 1
    ├── local_file_step2_upload_file.sh         # Local parsing Step 2
    ├── local_file_step3_poll_result.sh         # Local parsing Step 3
    ├── local_file_step4_download.sh            # Local parsing Step 4
    ├── online_file_step1_submit_task.sh        # Online parsing Step 1
    └── online_file_step2_poll_result.sh        # Online parsing Step 2
```

---

## 🔧 Requirements

### Required Environment Variables

Scripts automatically read MinerU Token from environment variables (choose one):

```bash
# Option 1: Set MINERU_TOKEN
export MINERU_TOKEN="your_api_token_here"

# Option 2: Set MINERU_API_KEY
export MINERU_API_KEY="your_api_token_here"
```

### Required Command-Line Tools

- `curl` - For HTTP requests (usually pre-installed)
- `unzip` - For extracting results (usually pre-installed)

### Optional Tools

- `jq` - For enhanced JSON parsing and security (recommended but not required)
  - If not installed, scripts will use fallback methods
  - Install: `apt-get install jq` (Debian/Ubuntu) or `brew install jq` (macOS)

### Optional Configuration

```bash
# Set API base URL (default is pre-configured)
export MINERU_BASE_URL="https://mineru.net/api/v4"
```

> 💡 **Get Token**: Visit https://mineru.net/apiManage/docs to register and obtain an API Key

---

## 📄 Feature 1: Parse Local PDF Documents

For locally stored PDF files. Requires 4 steps.

### Quick Start

```bash
cd scripts/

# Step 1: Apply for upload URL
./local_file_step1_apply_upload_url.sh /path/to/your.pdf
# Output: BATCH_ID=xxx UPLOAD_URL=xxx

# Step 2: Upload file
./local_file_step2_upload_file.sh "$UPLOAD_URL" /path/to/your.pdf

# Step 3: Poll for results
./local_file_step3_poll_result.sh "$BATCH_ID"
# Output: FULL_ZIP_URL=xxx

# Step 4: Download results
./local_file_step4_download.sh "$FULL_ZIP_URL" result.zip extracted/
```

### Script Descriptions

#### local_file_step1_apply_upload_url.sh

Apply for upload URL and batch_id.

**Usage:**
```bash
./local_file_step1_apply_upload_url.sh <pdf_file_path> [language] [layout_model]
```

**Parameters:**
- `language`: `ch` (Chinese), `en` (English), `auto` (auto-detect), default `ch`
- `layout_model`: `doclayout_yolo` (fast), `layoutlmv3` (accurate), default `doclayout_yolo`

**Output:**
```
BATCH_ID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
UPLOAD_URL=https://mineru.oss-cn-shanghai.aliyuncs.com/...
```

---

#### local_file_step2_upload_file.sh

Upload PDF file to the presigned URL.

**Usage:**
```bash
./local_file_step2_upload_file.sh <upload_url> <pdf_file_path>
```

---

#### local_file_step3_poll_result.sh

Poll extraction results until completion or failure.

**Usage:**
```bash
./local_file_step3_poll_result.sh <batch_id> [max_retries] [retry_interval_seconds]
```

**Output:**
```
FULL_ZIP_URL=https://cdn-mineru.openxlab.org.cn/pdf/.../xxx.zip
```

---

#### local_file_step4_download.sh

Download result ZIP and extract.

**Usage:**
```bash
./local_file_step4_download.sh <zip_url> [output_zip_filename] [extract_directory_name]
```

**Output Structure:**
```
extracted/
├── full.md              # 📄 Markdown document (main result)
├── images/              # 🖼️ Extracted images
├── content_list.json    # Structured content
└── layout.json          # Layout analysis data
```

### Detailed Documentation

📚 **Complete Guide**: See `docs/Local_File_Parsing_Guide.md`

---

## 🌐 Feature 2: Parse Online PDF Documents (URL Method)

For PDF files already available online (e.g., arXiv, websites). Only 2 steps, more concise and efficient.

### Quick Start

```bash
cd scripts/

# Step 1: Submit parsing task (provide URL directly)
./online_file_step1_submit_task.sh "https://arxiv.org/pdf/2410.17247.pdf"
# Output: TASK_ID=xxx

# Step 2: Poll results and auto-download/extract
./online_file_step2_poll_result.sh "$TASK_ID" extracted/
```

### Script Descriptions

#### online_file_step1_submit_task.sh

Submit parsing task for online PDF.

**Usage:**
```bash
./online_file_step1_submit_task.sh <pdf_url> [language] [layout_model]
```

**Parameters:**
- `pdf_url`: Complete URL of the online PDF (required)
- `language`: `ch` (Chinese), `en` (English), `auto` (auto-detect), default `ch`
- `layout_model`: `doclayout_yolo` (fast), `layoutlmv3` (accurate), default `doclayout_yolo`

**Output:**
```
TASK_ID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
```

---

#### online_file_step2_poll_result.sh

Poll extraction results, automatically download and extract when complete.

**Usage:**
```bash
./online_file_step2_poll_result.sh <task_id> [output_directory] [max_retries] [retry_interval_seconds]
```

**Output Structure:**
```
extracted/
├── full.md              # 📄 Markdown document (main result)
├── images/              # 🖼️ Extracted images
├── content_list.json    # Structured content
└── layout.json          # Layout analysis data
```

### Detailed Documentation

📚 **Complete Guide**: See `docs/Online_URL_Parsing_Guide.md`

---

## 📊 Comparison of Two Parsing Methods

| Feature | **Local PDF Parsing** | **Online PDF Parsing** |
|---------|----------------------|------------------------|
| **Steps** | 4 steps | 2 steps |
| **Upload Required** | ✅ Yes | ❌ No |
| **Average Time** | 30-60 seconds | 10-20 seconds |
| **Use Case** | Local files | Files already online (arXiv, websites, etc.) |
| **File Size Limit** | 200MB | Limited by source server |

---

## ⚙️ Advanced Usage

### Batch Process Local Files

```bash
for pdf in /path/to/pdfs/*.pdf; do
    echo "Processing: $pdf"
    
    # Step 1
    result=$(./local_file_step1_apply_upload_url.sh "$pdf" 2>&1)
    batch_id=$(echo "$result" | grep BATCH_ID | cut -d= -f2)
    upload_url=$(echo "$result" | grep UPLOAD_URL | cut -d= -f2)
    
    # Step 2
    ./local_file_step2_upload_file.sh "$upload_url" "$pdf"
    
    # Step 3
    zip_url=$(./local_file_step3_poll_result.sh "$batch_id" | grep FULL_ZIP_URL | cut -d= -f2)
    
    # Step 4
    filename=$(basename "$pdf" .pdf)
    ./local_file_step4_download.sh "$zip_url" "${filename}.zip" "${filename}_extracted"
done
```

### Batch Process Online Files

```bash
for url in \
  "https://arxiv.org/pdf/2410.17247.pdf" \
  "https://arxiv.org/pdf/2409.12345.pdf"; do
    echo "Processing: $url"
    
    # Step 1
    result=$(./online_file_step1_submit_task.sh "$url" 2>&1)
    task_id=$(echo "$result" | grep TASK_ID | cut -d= -f2)
    
    # Step 2
    filename=$(basename "$url" .pdf)
    ./online_file_step2_poll_result.sh "$task_id" "${filename}_extracted"
done
```

---

## ⚠️ Notes

1. **Token Configuration**: Scripts prioritize `MINERU_TOKEN`, fall back to `MINERU_API_KEY` if not found
2. **Token Security**: Do not hard-code tokens in scripts; use environment variables
3. **URL Accessibility**: For online parsing, ensure the provided URL is publicly accessible
4. **File Limits**: Single file recommended not exceeding 200MB, maximum 600 pages
5. **Network Stability**: Ensure stable network when uploading large files
6. **Security**: This skill includes input validation and sanitization to prevent JSON injection and directory traversal attacks
7. **Optional jq**: Installing `jq` provides enhanced JSON parsing and additional security checks

---

## 📚 Reference Documentation

| Document | Description |
|----------|-------------|
| `docs/Local_File_Parsing_Guide.md` | Detailed curl commands and parameters for local PDF parsing |
| `docs/Online_URL_Parsing_Guide.md` | Detailed curl commands and parameters for online PDF parsing |

External Resources:
- 🏠 **MinerU Official**: https://mineru.net/
- 📖 **API Documentation**: https://mineru.net/apiManage/docs
- 💻 **GitHub Repository**: https://github.com/opendatalab/MinerU

---

*Skill Version: 1.0.0*  
*Release Date: 2026-02-18*  
*Community Skill - Not affiliated with MinerU official*

## [Additional Markdown]

### SKILL_zh.md

---
name: mineru-pdf-extractor
description: 使用 MinerU API 将 PDF 解析为 Markdown，支持公式、表格、OCR。提供本地文件和在线 URL 两种解析方式。
author: Community
version: 1.0.0
homepage: https://mineru.net/
source: https://github.com/opendatalab/MinerU
env:
  - name: MINERU_TOKEN
    description: "MinerU API 认证令牌（主要方式）"
    required: true
  - name: MINERU_API_KEY
    description: "备选 API 令牌（当 MINERU_TOKEN 未设置时使用）"
    required: false
  - name: MINERU_BASE_URL
    description: "API 基础地址（可选，默认为 https://mineru.net/api/v4）"
    required: false
    default: "https://mineru.net/api/v4"
tools:
  required:
    - name: curl
      description: "HTTP 客户端，用于 API 请求和文件下载"
    - name: unzip
      description: "压缩包解压工具，用于解压结果 ZIP 文件"
  optional:
    - name: jq
      description: "JSON 处理器，用于增强解析和安全性（推荐安装）"
---

# MinerU PDF Extractor

使用 MinerU API 将 PDF 文档解析为结构化 Markdown，支持公式识别、表格提取和 OCR。

> **注意**：这是一个社区技能，非 MinerU 官方产品。你需要从 [MinerU](https://mineru.net/) 获取自己的 API 密钥。

---

## 📁 技能结构

```
mineru-pdf-extractor/
├── SKILL.md                          # 英文版说明文档
├── SKILL_zh.md                       # 中文版说明文档（本文件）
├── docs/                             # 参考资料
│   ├── Local_File_Parsing_Guide.md   # 本地 PDF 解析详细指南（英文）
│   ├── Online_URL_Parsing_Guide.md   # 在线 PDF 解析详细指南（英文）
│   ├── MinerU_本地文档解析完整流程.md  # 本地解析完整流程（中文）
│   └── MinerU_在线文档解析完整流程.md  # 在线解析完整流程（中文）
└── scripts/                          # 可执行脚本
    ├── local_file_step1_apply_upload_url.sh    # 本地解析步骤 1
    ├── local_file_step2_upload_file.sh         # 本地解析步骤 2
    ├── local_file_step3_poll_result.sh         # 本地解析步骤 3
    ├── local_file_step4_download.sh            # 本地解析步骤 4
    ├── online_file_step1_submit_task.sh        # 在线解析步骤 1
    └── online_file_step2_poll_result.sh        # 在线解析步骤 2
```

---

## 🔧 环境要求

### 必需环境变量

脚本会自动从环境变量中读取 MinerU Token（二选一）：

```bash
# 方式 1：设置 MINERU_TOKEN
export MINERU_TOKEN="your_api_token_here"

# 方式 2：设置 MINERU_API_KEY
export MINERU_API_KEY="your_api_token_here"
```

### 必需命令行工具

- `curl` - 用于 HTTP 请求（系统通常自带）
- `unzip` - 用于解压结果（系统通常自带）

### 可选工具

- `jq` - 用于增强 JSON 解析和安全性（推荐但非必需）
  - 如未安装，脚本将使用备用方法
  - 安装：`apt-get install jq`（Debian/Ubuntu）或 `brew install jq`（macOS）

### 可选配置

```bash
# 设置 API 基础地址（默认已配置）
export MINERU_BASE_URL="https://mineru.net/api/v4"
```

> 💡 **获取 Token**：访问 https://mineru.net/apiManage/docs 注册并获取 API 密钥

---

## 📄 功能一：解析本地 PDF 文档

适用于本地存储的 PDF 文件，需要 4 个步骤。

### 快速开始

```bash
cd scripts/

# 步骤 1：申请上传 URL
./local_file_step1_apply_upload_url.sh /path/to/your.pdf
# 输出：BATCH_ID=xxx UPLOAD_URL=xxx

# 步骤 2：上传文件
./local_file_step2_upload_file.sh "$UPLOAD_URL" /path/to/your.pdf

# 步骤 3：轮询结果
./local_file_step3_poll_result.sh "$BATCH_ID"
# 输出：FULL_ZIP_URL=xxx

# 步骤 4：下载结果
./local_file_step4_download.sh "$FULL_ZIP_URL" result.zip extracted/
```

### 脚本说明

#### local_file_step1_apply_upload_url.sh

申请上传 URL 和 batch_id。

**用法：**
```bash
./local_file_step1_apply_upload_url.sh <pdf文件路径> [语言] [布局模型]
```

**参数：**
- `语言`：`ch`（中文）、`en`（英文）、`auto`（自动），默认 `ch`
- `布局模型`：`doclayout_yolo`（快速）、`layoutlmv3`（精准），默认 `doclayout_yolo`

**输出：**
```
BATCH_ID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
UPLOAD_URL=https://mineru.oss-cn-shanghai.aliyuncs.com/...
```

---

#### local_file_step2_upload_file.sh

上传 PDF 文件到预签名 URL。

**用法：**
```bash
./local_file_step2_upload_file.sh <upload_url> <pdf文件路径>
```

---

#### local_file_step3_poll_result.sh

轮询提取结果，直到完成或失败。

**用法：**
```bash
./local_file_step3_poll_result.sh <batch_id> [最大重试次数] [重试间隔秒数]
```

**输出：**
```
FULL_ZIP_URL=https://cdn-mineru.openxlab.org.cn/pdf/.../xxx.zip
```

---

#### local_file_step4_download.sh

下载结果 ZIP 并解压。

**用法：**
```bash
./local_file_step4_download.sh <zip_url> [输出zip文件名] [解压目录名]
```

**输出文件结构：**
```
extracted/
├── full.md              # 📄 Markdown 文档（主要结果）
├── images/              # 🖼️ 提取的图片
├── content_list.json    # 结构化内容
└── layout.json          # 版面分析数据
```

### 详细文档

📚 **完整流程文档**：见 `docs/MinerU_本地文档解析完整流程.md`

---

## 🌐 功能二：解析在线 PDF 文档（URL 方式）

适用于已在线的 PDF 文件（如 arXiv、网站等），只需 2 个步骤，更简洁高效。

### 快速开始

```bash
cd scripts/

# 步骤 1：提交解析任务（直接提供 URL）
./online_file_step1_submit_task.sh "https://arxiv.org/pdf/2410.17247.pdf"
# 输出：TASK_ID=xxx

# 步骤 2：轮询结果并自动下载解压
./online_file_step2_poll_result.sh "$TASK_ID" extracted/
```

### 脚本说明

#### online_file_step1_submit_task.sh

提交在线 PDF 的解析任务。

**用法：**
```bash
./online_file_step1_submit_task.sh <pdf_url> [语言] [布局模型]
```

**参数：**
- `pdf_url`：在线 PDF 的完整 URL（必填）
- `语言`：`ch`（中文）、`en`（英文）、`auto`（自动），默认 `ch`
- `布局模型`：`doclayout_yolo`（快速）、`layoutlmv3`（精准），默认 `doclayout_yolo`

**输出：**
```
TASK_ID=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
```

---

#### online_file_step2_poll_result.sh

轮询提取结果，完成后自动下载并解压。

**用法：**
```bash
./online_file_step2_poll_result.sh <task_id> [输出目录] [最大重试次数] [重试间隔秒数]
```

**输出文件结构：**
```
extracted/
├── full.md              # 📄 Markdown 文档（主要结果）
├── images/              # 🖼️ 提取的图片
├── content_list.json    # 结构化内容
└── layout.json          # 版面分析数据
```

### 详细文档

📚 **完整流程文档**：见 `docs/MinerU_在线文档解析完整流程.md`

---

## 📊 两种解析方式对比

| 特性 | **本地 PDF 解析** | **在线 PDF 解析** |
|------|-------------------|-------------------|
| **步骤数** | 4 步 | 2 步 |
| **是否需要上传** | ✅ 是 | ❌ 否 |
| **平均耗时** | 30-60 秒 | 10-20 秒 |
| **适用场景** | 本地文件 | 文件已在线（arXiv、网站等） |
| **文件大小限制** | 200MB | 受限于源服务器 |

---

## ⚙️ 高级用法

### 批量处理本地文件

```bash
for pdf in /path/to/pdfs/*.pdf; do
    echo "处理：$pdf"
    
    # 步骤 1
    result=$(./local_file_step1_apply_upload_url.sh "$pdf" 2>&1)
    batch_id=$(echo "$result" | grep BATCH_ID | cut -d= -f2)
    upload_url=$(echo "$result" | grep UPLOAD_URL | cut -d= -f2)
    
    # 步骤 2
    ./local_file_step2_upload_file.sh "$upload_url" "$pdf"
    
    # 步骤 3
    zip_url=$(./local_file_step3_poll_result.sh "$batch_id" | grep FULL_ZIP_URL | cut -d= -f2)
    
    # 步骤 4
    filename=$(basename "$pdf" .pdf)
    ./local_file_step4_download.sh "$zip_url" "${filename}.zip" "${filename}_extracted"
done
```

### 批量处理在线文件

```bash
for url in \
  "https://arxiv.org/pdf/2410.17247.pdf" \
  "https://arxiv.org/pdf/2409.12345.pdf"; do
    echo "处理：$url"
    
    # 步骤 1
    result=$(./online_file_step1_submit_task.sh "$url" 2>&1)
    task_id=$(echo "$result" | grep TASK_ID | cut -d= -f2)
    
    # 步骤 2
    filename=$(basename "$url" .pdf)
    ./online_file_step2_poll_result.sh "$task_id" "${filename}_extracted"
done
```

---

## ⚠️ 注意事项

1. **Token 配置**：脚本优先读取 `MINERU_TOKEN`，如不存在则读取 `MINERU_API_KEY`
2. **Token 安全**：不要将 Token 硬编码在脚本中，建议通过环境变量传入
3. **URL 可访问性**：在线解析时，确保提供的 URL 是公开可访问的
4. **文件限制**：单文件建议不超过 200MB，最多 600 页
5. **网络稳定**：上传大文件时确保网络稳定
6. **安全性**：本技能包含输入验证和清理，以防止 JSON 注入和目录遍历攻击
7. **可选 jq**：安装 `jq` 可提供增强的 JSON 解析和额外的安全检查

---

## 📚 参考文档

| 文档 | 说明 |
|------|------|
| `docs/MinerU_本地文档解析完整流程.md` | 本地 PDF 解析的详细 curl 命令和参数说明（中文） |
| `docs/MinerU_在线文档解析完整流程.md` | 在线 PDF 解析的详细 curl 命令和参数说明（中文） |
| `docs/Local_File_Parsing_Guide.md` | 本地 PDF 解析详细指南（英文） |
| `docs/Online_URL_Parsing_Guide.md` | 在线 PDF 解析详细指南（英文） |

外部资源：
- 🏠 **MinerU 官网**：https://mineru.net/
- 📖 **API 文档**：https://mineru.net/apiManage/docs
- 💻 **GitHub 仓库**：https://github.com/opendatalab/MinerU

---

*技能版本：1.0.0*  
*发布日期：2026-02-18*  
*社区技能 - 非 MinerU 官方产品*

### docs/Local_File_Parsing_Guide.md

# MinerU Local File Parsing Complete Guide

> Parse local PDF files to Markdown using MinerU API, supports formulas, tables, OCR

---

## 📋 Prerequisites

### 1. Environment Requirements
- `curl` command (usually pre-installed)
- `unzip` tool (for extracting results)
- MinerU API Token
- `jq` (optional but recommended for enhanced JSON parsing and security)

### 2. Configure Environment Variables

Scripts automatically read MinerU Token from environment variables (choose one):

```bash
# Option 1: Set MINERU_TOKEN
export MINERU_TOKEN="your_api_token_here"

# Option 2: Set MINERU_API_KEY (alias, also works)
export MINERU_API_KEY="your_api_token_here"

# Optional: Set API base URL (default is pre-configured)
export MINERU_BASE_URL="https://mineru.net/api/v4"
```

> 💡 **Get Token**: Visit https://mineru.net/apiManage/docs

---

## 🚀 Complete Process (4 Steps)

### Step 1: Apply for Upload URL

**Command:**
```bash
curl -s -X POST "${MINERU_BASE_URL}/file-urls/batch" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d '{
        "enable_formula": true,
        "language": "ch",
        "enable_table": true,
        "layout_model": "doclayout_yolo",
        "enable_ocr": true,
        "files": [{"name": "YOUR_PDF_FILE.pdf", "is_ocr": true}]
    }'
```

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `enable_formula` | bool | No | Enable formula recognition, default true |
| `enable_table` | bool | No | Enable table recognition, default true |
| `enable_ocr` | bool | No | Enable OCR, default true |
| `language` | string | No | Language: `ch` (Chinese) / `en` (English) / `auto` |
| `layout_model` | string | No | Layout model: `doclayout_yolo` (fast) / `layoutlmv3` (accurate) |
| `files` | array | Yes | File list, each file contains `name` and `is_ocr` |

**Success Response:**
```json
{
  "code": 0,
  "msg": "ok",
  "trace_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "data": {
    "batch_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "file_urls": [
      "https://mineru.oss-cn-shanghai.aliyuncs.com/.../YOUR_PDF_FILE.pdf?Expires=..."
    ]
  }
}
```

**Extract Key Fields:**
- `batch_id`: Task batch ID for subsequent queries
- `file_urls[0]`: Presigned upload URL (valid for ~15 minutes)

---

### Step 2: Upload PDF File

**Command:**
```bash
curl -X PUT "YOUR_UPLOAD_URL_FROM_STEP1" \
    --upload-file "/path/to/YOUR_PDF_FILE.pdf"
```

**Parameters:**

| Parameter | Description |
|-----------|-------------|
| `YOUR_UPLOAD_URL_FROM_STEP1` | Upload URL returned from Step 1 (`file_urls[0]`) |
| `--upload-file` | Local PDF file path |

**Note:**
- ❌ Do NOT add `-H "Content-Type"` header
- ✅ Use `--upload-file` parameter directly

**Success Response:**
```
(No output, HTTP 200 means success)
```

---

### Step 3: Poll Extraction Results

**Command:**
```bash
curl -X GET "${MINERU_BASE_URL}/extract-results/batch/YOUR_BATCH_ID" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}"
```

**Parameters:**

| Parameter | Description |
|-----------|-------------|
| `YOUR_BATCH_ID` | `batch_id` returned from Step 1 |

**Polling Strategy:**
- Wait 5 seconds before first query
- Query every 5 seconds
- Maximum 60 retries (~5 minutes)

**Response Status Descriptions:**

| state | Meaning | Action |
|-------|---------|--------|
| `done` | ✅ Extraction complete | Get `full_zip_url` to download results |
| `running` | 🔄 Processing | Continue polling |
| `waiting-file` | ⏳ Waiting for file | Continue polling |
| `pending` | ⏳ Queued | Continue polling |
| `failed` | ❌ Extraction failed | Check `err_msg` for error info |

**Success Response (done status):**
```json
{
  "code": 0,
  "msg": "ok",
  "trace_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "data": {
    "batch_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "extract_result": [{
      "file_name": "YOUR_PDF_FILE.pdf",
      "state": "done",
      "err_msg": "",
      "full_zip_url": "https://cdn-mineru.openxlab.org.cn/pdf/.../xxxx.zip"
    }]
  }
}
```

**Extract Key Fields:**
- `full_zip_url`: Result ZIP package download URL

---

### Step 4: Download and Extract Results

**Command:**
```bash
# Download ZIP package
curl -L -o "result.zip" \
  "YOUR_FULL_ZIP_URL_FROM_STEP3"

# Extract to folder
unzip -q "result.zip" -d "extracted_folder"
```

**Extracted File Structure:**
```
extracted_folder/
├── full.md                    # 📄 Complete Markdown (main result)
├── xxxxxxxx_content_list.json # Structured content list
├── xxxxxxxx_origin.pdf        # Original PDF copy
├── layout.json                # Layout analysis data
└── images/                    # 🖼️ Extracted images folder
    ├── image_001.png
    ├── image_002.png
    └── ...
```

**Key Output Files:**

| File | Description |
|------|-------------|
| `full.md` | 📄 Parsed complete Markdown document (most commonly used) |
| `images/` | All images extracted from document |
| `content_list.json` | Structured content with position info for each text segment |
| `layout.json` | Detailed layout analysis data |

---

## 📝 Complete One-Piece Script (Secure Version)

### Local File Parsing Script (local_parse.sh)

```bash
#!/bin/bash
# MinerU Local File Parsing Script (Secure Version)
# Usage: ./local_parse.sh <pdf_file_path> [output_directory]
#
# This script implements security measures to prevent:
# - JSON injection attacks via input sanitization
# - Directory traversal attacks via path validation
# - Unsafe file operations via filename validation

set -e

# ============================================================================
# SECURITY FUNCTIONS
# ============================================================================

# Function: escape_json
# Purpose: Escape special characters in strings to prevent JSON injection
# Security: Prevents breaking JSON structure via malicious input
# Arguments:
#   $1 - Input string to escape
# Returns: Escaped string safe for JSON embedding
escape_json() {
    local str="$1"
    # Escape backslashes first to avoid double-escaping
    str="${str//\\/\\\\}"
    # Escape double quotes to prevent JSON injection
    str="${str//\"/\\\"}"
    # Escape newlines
    str="${str//$'\n'/\\n}"
    # Escape carriage returns
    str="${str//$'\r'/\\r}"
    echo "$str"
}

# Function: validate_filename
# Purpose: Sanitize filenames to prevent malicious file names
# Security: Only allows alphanumeric, dots, underscores, and hyphens
#           Removes any special characters that could be exploited
# Arguments:
#   $1 - Input filename
# Returns: Sanitized filename
validate_filename() {
    local filename="$1"
    # Check if filename contains only allowed characters
    # Allowed: a-z, A-Z, 0-9, . (dot), _ (underscore), - (hyphen)
    if [[ ! "$filename" =~ ^[a-zA-Z0-9._-]+$ ]]; then
        echo "⚠️  Warning: Filename contains special characters, sanitizing..." >&2
        # Remove all characters except allowed ones
        filename=$(echo "$filename" | tr -cd 'a-zA-Z0-9._-')
    fi
    echo "$filename"
}

# Function: validate_dirname
# Purpose: Validate directory names to prevent directory traversal attacks
# Security: Prevents ".." sequences and absolute paths that could escape
#           the intended directory and write to system locations
# Arguments:
#   $1 - Input directory name
# Returns: Validated directory name
# Exits: If directory name is invalid
validate_dirname() {
    local dir="$1"
    
    # SECURITY CHECK 1: Prevent directory traversal via ".."
    # Attack example: "../../../etc/passwd" could overwrite system files
    if [[ "$dir" == *".."* ]]; then
        echo "❌ Error: Invalid directory name. Cannot contain '..'" >&2
        exit 1
    fi
    
    # SECURITY CHECK 2: Prevent absolute paths
    # Attack example: "/etc/cron.d/malicious" could write to system directories
    if [[ "$dir" == /* ]]; then
        echo "❌ Error: Invalid directory name. Cannot start with '/'" >&2
        exit 1
    fi
    
    # SECURITY CHECK 3: Limit directory name length
    # Prevents buffer overflow attacks and keeps paths manageable
    if [ ${#dir} -gt 255 ]; then
        echo "❌ Error: Directory name too long (max 255 chars)" >&2
        exit 1
    fi
    
    echo "$dir"
}

# ============================================================================
# CONFIGURATION & SETUP
# ============================================================================

# Support MINERU_TOKEN or MINERU_API_KEY environment variables
# This provides flexibility for different user preferences
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

# Validate that API token is configured
if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ Error: Please set MINERU_TOKEN or MINERU_API_KEY environment variable"
    exit 1
fi

# ============================================================================
# INPUT VALIDATION
# ============================================================================

# Validate PDF file path argument
PDF_PATH="${1:-}"
if [ -z "$PDF_PATH" ] || [ ! -f "$PDF_PATH" ]; then
    echo "❌ Error: Please provide a valid PDF file path"
    echo "Usage: $0 <pdf_file_path> [output_directory]"
    exit 1
fi

# Get output directory with default value
OUTPUT_DIR="${2:-extracted_result}"

# SECURITY: Validate output directory to prevent directory traversal
# This ensures extracted files stay within intended location
OUTPUT_DIR=$(validate_dirname "$OUTPUT_DIR")

# Configuration for polling
MAX_RETRIES=60          # Maximum number of status check attempts
RETRY_INTERVAL=5        # Seconds between checks

# ============================================================================
# FILE NAME PROCESSING
# ============================================================================

# Extract filename from path
FILENAME=$(basename "$PDF_PATH")

# SECURITY: Sanitize filename to prevent injection attacks
# This removes any special characters that could break JSON or be malicious
FILENAME=$(validate_filename "$FILENAME")

# Create JSON-safe version of filename for API requests
SAFE_FILENAME=$(escape_json "$FILENAME")

# Display processing information
echo "=== MinerU Local File Parsing ==="
echo "PDF File: $PDF_PATH"
echo "Output Directory: $OUTPUT_DIR"
echo ""

# ============================================================================
# STEP 1: Apply for Upload URL
# ============================================================================

echo "=== Step 1: Apply for Upload URL ==="

# Build JSON payload securely
# SECURITY: Use jq if available for proper JSON construction
# This prevents JSON injection via malicious filenames
if command -v jq &> /dev/null; then
    # jq method: Safely constructs JSON with proper escaping
    JSON_PAYLOAD=$(jq -n \
        --arg name "$SAFE_FILENAME" \
        --arg lang "ch" \
        '{
            enable_formula: true,
            language: $lang,
            enable_table: true,
            layout_model: "doclayout_yolo",
            enable_ocr: true,
            files: [{name: $name, is_ocr: true}]
        }')
else
    # Fallback method: Use pre-escaped filename
    # Note: This is less secure but works without jq
    JSON_PAYLOAD="{
        \"enable_formula\": true,
        \"language\": \"ch\",
        \"enable_table\": true,
        \"layout_model\": \"doclayout_yolo\",
        \"enable_ocr\": true,
        \"files\": [{\"name\": \"$SAFE_FILENAME\", \"is_ocr\": true}]
    }"
fi

# Send request to MinerU API
STEP1_RESPONSE=$(curl -s -X POST "${MINERU_BASE_URL}/file-urls/batch" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d "$JSON_PAYLOAD")

# ============================================================================
# RESPONSE PARSING (Secure)
# ============================================================================

# SECURITY: Use jq for safe JSON parsing if available
# jq properly handles JSON structure and prevents injection via responses
if command -v jq &> /dev/null; then
    # Extract fields safely using jq
    CODE=$(echo "$STEP1_RESPONSE" | jq -r '.code // 1')
    BATCH_ID=$(echo "$STEP1_RESPONSE" | jq -r '.data.batch_id // empty')
    UPLOAD_URL=$(echo "$STEP1_RESPONSE" | jq -r '.data.file_urls[0] // empty')
else
    # Fallback: Use grep with limited pattern matching
    # This is less robust but doesn't require jq
    CODE=$(echo "$STEP1_RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    BATCH_ID=$(echo "$STEP1_RESPONSE" | grep -o '"batch_id":"[^"]*"' | head -1 | cut -d'"' -f4)
    UPLOAD_URL=$(echo "$STEP1_RESPONSE" | grep -o '"file_urls":\[[^\]]*\]' | grep -o '"https://[^"]*"' | head -1 | tr -d '"')
fi

# Validate response
if [ "$CODE" != "0" ] || [ -z "$BATCH_ID" ]; then
    echo "❌ Failed to apply for upload URL"
    exit 1
fi

echo "✅ Batch ID: $BATCH_ID"

# ============================================================================
# STEP 2: Upload File
# ============================================================================

echo ""
echo "=== Step 2: Upload File ==="

# Upload file to presigned URL
# Note: Do NOT add Content-Type header, it breaks signature
curl -X PUT "$UPLOAD_URL" --upload-file "$PDF_PATH"
echo "✅ Upload successful"

# ============================================================================
# STEP 3: Poll Extraction Results
# ============================================================================

echo ""
echo "=== Step 3: Poll Extraction Results ==="

# Wait for processing to start
sleep 5

# Poll until completion or max retries
for ((attempt=1; attempt<=MAX_RETRIES; attempt++)); do
    echo "[Attempt $attempt/$MAX_RETRIES] Querying..."
    
    # Query extraction status
    RESPONSE=$(curl -s -X GET "${MINERU_BASE_URL}/extract-results/batch/${BATCH_ID}" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${MINERU_TOKEN}")
    
    # Parse status from response
    if command -v jq &> /dev/null; then
        STATE=$(echo "$RESPONSE" | jq -r '.data.extract_result[0].state // empty')
    else
        STATE=$(echo "$RESPONSE" | grep -o '"state":"[^"]*"' | head -1 | cut -d'"' -f4)
    fi
    
    echo "Status: $STATE"
    
    # Check extraction status
    if [ "$STATE" = "done" ]; then
        # Extract ZIP URL
        if command -v jq &> /dev/null; then
            ZIP_URL=$(echo "$RESPONSE" | jq -r '.data.extract_result[0].full_zip_url // empty')
        else
            ZIP_URL=$(echo "$RESPONSE" | grep -o '"full_zip_url":"[^"]*"' | head -1 | cut -d'"' -f4)
        fi
        echo "✅ Extraction complete!"
        break
    elif [ "$STATE" = "failed" ]; then
        echo "❌ Extraction failed"
        exit 1
    fi
    
    # Wait before next check
    sleep $RETRY_INTERVAL
done

# Validate that we got a ZIP URL
if [ -z "$ZIP_URL" ]; then
    echo "❌ Polling timeout or failed"
    exit 1
fi

# SECURITY: Validate ZIP URL to ensure it comes from official CDN
# Prevents potential redirection attacks or malicious URLs
if [[ ! "$ZIP_URL" =~ ^https://cdn-mineru\.openxlab\.org\.cn/ ]]; then
    echo "❌ Error: Invalid ZIP URL"
    exit 1
fi

# ============================================================================
# STEP 4: Download and Extract Results
# ============================================================================

echo ""
echo "=== Step 4: Download and Extract Results ==="

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Download result ZIP
curl -L -o "${OUTPUT_DIR}/result.zip" "$ZIP_URL"

# SECURITY: Validate ZIP file before extraction
# Prevents extraction of malicious or corrupted archives
if ! unzip -t "${OUTPUT_DIR}/result.zip" &>/dev/null; then
    echo "❌ Error: Invalid ZIP file"
    rm -f "${OUTPUT_DIR}/result.zip"
    exit 1
fi

# Extract ZIP contents
unzip -q "${OUTPUT_DIR}/result.zip" -d "$OUTPUT_DIR/extracted"

# ============================================================================
# COMPLETION
# ============================================================================

echo ""
echo "✅ Complete! Results saved to: $OUTPUT_DIR/extracted/"
echo ""
echo "Key files:"
echo "  📄 $OUTPUT_DIR/extracted/full.md - Markdown document"
echo "  🖼️  $OUTPUT_DIR/extracted/images/ - Extracted images"
```

---

## 🔒 Security Features Explained

### 1. Input Sanitization
- **Filename Validation**: Only allows alphanumeric characters, dots, underscores, and hyphens
- **Directory Validation**: Prevents directory traversal via `..` sequences and absolute paths
- **JSON Escaping**: Properly escapes special characters to prevent JSON injection

### 2. URL Validation
- **ZIP URL Whitelist**: Only accepts downloads from official MinerU CDN (`cdn-mineru.openxlab.org.cn`)
- **Pattern Matching**: Uses strict regex patterns to validate URL format

### 3. File Operations
- **ZIP Validation**: Tests ZIP integrity before extraction using `unzip -t`
- **Path Confinement**: Ensures all operations stay within the intended working directory

### 4. Response Parsing
- **jq Priority**: Uses `jq` for safe JSON parsing when available
- **Fallback Methods**: Limited pattern matching as fallback without external dependencies

---

## ⚠️ Common Issues

### 1. Signature Error (SignatureDoesNotMatch)
**Cause:** Added `Content-Type` header during upload  
**Solution:** Remove `-H "Content-Type: application/pdf"`, only use `--upload-file`

### 2. URL Expired
**Cause:** Presigned URL valid for ~15 minutes  
**Solution:** Re-execute Step 1 to get a new URL

### 3. File Size Limits
- Single file maximum 200 MB
- Single file maximum 600 pages

### 4. Concurrency Limits
Depends on your MinerU plan

---

## 📚 References

- MinerU Official: https://mineru.net/
- API Documentation: https://mineru.net/apiManage/docs
- Online URL Parsing Guide: See `Online_URL_Parsing_Guide.md`

---

*Document Version: 1.0.0*  
*Release Date: 2026-02-18*

### docs/MinerU_在线文档解析完整流程.md

# MinerU 在线文档解析完整流程（URL 方式，安全加固版本）

> 直接使用 MinerU API 解析在线 PDF（无需本地上传），支持公式、表格、OCR 识别
> 本版本包含安全加固，防止 JSON 注入、目录遍历等攻击

---

## 📋 前置准备

### 1. 环境要求
- `curl` 命令（系统自带）
- `unzip` 工具（用于解压结果）
- MinerU API Token
- `jq`（可选但推荐，用于增强 JSON 解析和安全性）

### 2. 配置环境变量

脚本会自动从环境变量中读取 MinerU Token（二选一）：

```bash
# 方式1: 设置 MINERU_TOKEN
export MINERU_TOKEN="your_api_token_here"

# 方式2: 设置 MINERU_API_KEY（别名，同样有效）
export MINERU_API_KEY="your_api_token_here"

# 可选: 设置 API 基础地址（默认已配置）
export MINERU_BASE_URL="https://mineru.net/api/v4"
```

> 💡 **获取 Token**: 访问 https://mineru.net/apiManage/docs

---

## 🚀 完整流程（2 个步骤）

在线文档解析比本地上传**更简洁**，只需 **2 步**！

### Step 1: 提交解析任务（提供 URL）

**命令：**
```bash
curl -X POST "${MINERU_BASE_URL}/extract/task" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d '{
        "url": "https://example.com/path/to/your.pdf",
        "enable_formula": true,
        "language": "ch",
        "enable_table": true,
        "layout_model": "doclayout_yolo"
    }'
```

**参数说明：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `url` | string | ✅ **是** | 在线 PDF 的完整 URL（支持 http/https） |
| `enable_formula` | bool | 否 | 启用公式识别，默认 true |
| `enable_table` | bool | 否 | 启用表格识别，默认 true |
| `language` | string | 否 | 语言：`ch`(中文)/`en`(英文)/`auto` |
| `layout_model` | string | 否 | 版面模型：`doclayout_yolo`(快)/`layoutlmv3`(准) |

**成功返回值：**
```json
{
  "code": 0,
  "msg": "ok",
  "data": {
    "task_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
  }
}
```

**提取关键字段：**
- `task_id`：任务 ID，用于后续查询结果

---

### Step 2: 轮询提取结果

**命令：**
```bash
curl -X GET "${MINERU_BASE_URL}/extract/task/YOUR_TASK_ID" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}"
```

**参数说明：**

| 参数 | 说明 |
|------|------|
| `YOUR_TASK_ID` | Step 1 返回的 `task_id` |

**轮询策略：**
- 首次查询前等待 5 秒
- 每隔 5 秒查询一次
- 最多轮询 60 次（约 5 分钟）

**返回值状态说明：**

| state | 含义 | 操作 |
|-------|------|------|
| `done` | ✅ 提取完成 | 获取 `full_zip_url` 下载结果 |
| `running` | 🔄 正在处理 | 继续轮询 |
| `pending` | ⏳ 排队中 | 继续轮询 |
| `failed` | ❌ 提取失败 | 查看 `err_msg` 错误信息 |

**成功返回值（done 状态）：**
```json
{
  "code": 0,
  "msg": "ok",
  "data": {
    "task_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "state": "done",
    "err_msg": "",
    "full_zip_url": "https://cdn-mineru.openxlab.org.cn/pdf/.../xxxx.zip"
  }
}
```

**提取关键字段：**
- `full_zip_url`：结果 ZIP 包下载地址

---

### Step 3: 下载并解压结果

**命令：**
```bash
# 下载 ZIP 包
curl -L -o "result.zip" \
  "YOUR_FULL_ZIP_URL_FROM_STEP2"

# 解压到文件夹
unzip -q "result.zip" -d "extracted_folder"
```

**解压后的文件结构：**
```
extracted_folder/
├── full.md                    # 📄 完整 Markdown（主要结果）
├── xxxxxxxx_content_list.json # 结构化内容列表
├── xxxxxxxx_origin.pdf        # 原始 PDF 副本
├── layout.json                # 版面分析数据
└── images/                    # 🖼️ 提取的图片文件夹
    ├── image_001.png
    ├── image_002.png
    └── ...
```

**关键输出文件：**

| 文件 | 说明 |
|------|------|
| `full.md` | 📄 解析后的完整 Markdown 文档（最常用） |
| `images/` | 文档中提取的所有图片 |
| `content_list.json` | 结构化内容，包含每段文字的位置信息 |
| `layout.json` | 详细的版面分析数据 |

---

## 📝 完整一键脚本（安全加固版本）

### 在线文档解析脚本（online_parse.sh）

```bash
#!/bin/bash
# MinerU 在线文档解析脚本（安全加固版本）
# 用法: ./online_parse.sh <PDF_URL> [输出目录]
#
# 本脚本实现以下安全措施：
# - 通过输入清理防止 JSON 注入攻击
# - 通过路径验证防止目录遍历攻击
# - 通过 URL 验证防止恶意 URL 攻击

set -e

# ============================================================================
# 安全函数
# ============================================================================

# 函数: escape_json
# 用途: 转义字符串中的特殊字符，防止 JSON 注入
# 安全: 防止通过恶意输入破坏 JSON 结构
# 参数:
#   $1 - 需要转义的输入字符串
# 返回: 适合嵌入 JSON 的安全字符串
escape_json() {
    local str="$1"
    # 首先转义反斜杠，避免双重转义
    str="${str//\\/\\\\}"
    # 转义双引号防止 JSON 注入
    str="${str//\"/\\\"}"
    # 转义换行符
    str="${str//$'\n'/\\n}"
    # 转义回车符
    str="${str//$'\r'/\\r}"
    echo "$str"
}

# 函数: validate_url
# 用途: 验证 PDF URL 格式并防止恶意 URL
# 安全: 确保 URL 指向 PDF 文件并使用 http/https 协议
# 参数:
#   $1 - 输入 URL
# 返回: 验证后的 URL
# 退出: 如果 URL 无效
validate_url() {
    local url="$1"
    
    # 安全检查: 验证 URL 格式
    # 必须以 http:// 或 https:// 开头，以 .pdf 结尾
    # 这可以防止：
    # - 文件协议攻击 (file:///etc/passwd)
    # - JavaScript 协议攻击 (javascript:alert(1))
    # - 其他恶意协议
    if [[ ! "$url" =~ ^https?://[a-zA-Z0-9.-]+/.*\.pdf$ ]]; then
        echo "❌ 错误: 无效的 URL 格式。必须是 http(s)://.../...pdf" >&2
        exit 1
    fi
    
    echo "$url"
}

# 函数: validate_dirname
# 用途: 验证目录名，防止目录遍历攻击
# 安全: 防止 ".." 序列和绝对路径逃离目标目录
#       写入系统位置
# 参数:
#   $1 - 输入目录名
# 返回: 验证后的目录名
# 退出: 如果目录名无效
validate_dirname() {
    local dir="$1"
    
    # 安全检查 1: 通过 ".." 防止目录遍历
    # 攻击示例: "../../../etc/passwd" 可能覆盖系统文件
    if [[ "$dir" == *".."* ]]; then
        echo "❌ 错误: 无效的目录名。不能包含 '..'" >&2
        exit 1
    fi
    
    # 安全检查 2: 防止绝对路径
    # 攻击示例: "/etc/cron.d/malicious" 可能写入系统目录
    if [[ "$dir" == /* ]]; then
        echo "❌ 错误: 无效的目录名。不能以 '/' 开头" >&2
        exit 1
    fi
    
    # 安全检查 3: 限制目录名长度
    # 防止缓冲区溢出攻击，保持路径可管理
    if [ ${#dir} -gt 255 ]; then
        echo "❌ 错误: 目录名太长（最大 255 字符）" >&2
        exit 1
    fi
    
    echo "$dir"
}

# ============================================================================
# 配置与设置
# ============================================================================

# 支持 MINERU_TOKEN 或 MINERU_API_KEY 环境变量
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

# 验证 API token 是否已配置
if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ 错误: 请设置 MINERU_TOKEN 或 MINERU_API_KEY 环境变量"
    exit 1
fi

# ============================================================================
# 输入验证
# ============================================================================

# 从参数获取 PDF URL
PDF_URL="${1:-}"
if [ -z "$PDF_URL" ]; then
    echo "❌ 错误: 请提供 PDF URL 地址"
    echo "用法: $0 <PDF_URL> [输出目录]"
    echo ""
    echo "示例:"
    echo "  $0 \"https://arxiv.org/pdf/2410.17247.pdf\""
    exit 1
fi

# 安全: 验证 URL 格式防止恶意 URL
PDF_URL=$(validate_url "$PDF_URL")

# 创建 JSON 安全版本的 URL
SAFE_URL=$(escape_json "$PDF_URL")

# 获取输出目录，使用默认值
OUTPUT_DIR="${2:-online_result}"

# 安全: 验证输出目录防止目录遍历
OUTPUT_DIR=$(validate_dirname "$OUTPUT_DIR")

# 轮询配置
MAX_RETRIES=60          # 最大状态检查次数
RETRY_INTERVAL=5        # 检查间隔秒数

# ============================================================================
# 步骤 1: 提交解析任务
# ============================================================================

echo "=== 步骤 1: 提交解析任务 ==="
echo "PDF URL: ${PDF_URL:0:60}..."

# 安全构建 JSON 数据
# 安全: 如可用使用 jq 进行正确的 JSON 构建
if command -v jq &> /dev/null; then
    # jq 方法: 使用正确转义安全构建 JSON
    JSON_PAYLOAD=$(jq -n \
        --arg url "$SAFE_URL" \
        --arg lang "ch" \
        '{
            url: $url,
            enable_formula: true,
            language: $lang,
            enable_table: true,
            layout_model: "doclayout_yolo"
        }')
else
    # 备用方法: 使用预转义的 URL
    JSON_PAYLOAD="{
        \"url\": \"$SAFE_URL\",
        \"enable_formula\": true,
        \"language\": \"ch\",
        \"enable_table\": true,
        \"layout_model\": \"doclayout_yolo\"
    }"
fi

# 发送请求到 MinerU API
STEP1_RESPONSE=$(curl -s -X POST "${MINERU_BASE_URL}/extract/task" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d "$JSON_PAYLOAD")

# ============================================================================
# 响应解析（安全方式）
# ============================================================================

# 安全: 如可用使用 jq 进行安全 JSON 解析
if command -v jq &> /dev/null; then
    CODE=$(echo "$STEP1_RESPONSE" | jq -r '.code // 1')
    TASK_ID=$(echo "$STEP1_RESPONSE" | jq -r '.data.task_id // empty')
else
    CODE=$(echo "$STEP1_RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    TASK_ID=$(echo "$STEP1_RESPONSE" | grep -o '"task_id":"[^"]*"' | head -1 | cut -d'"' -f4)
fi

if [ "$CODE" != "0" ] || [ -z "$TASK_ID" ]; then
    echo "❌ 提交任务失败"
    exit 1
fi

echo "✅ 任务提交成功"
echo "Task ID: $TASK_ID"
echo ""

# ============================================================================
# 步骤 2: 轮询提取结果
# ============================================================================

echo "=== 步骤 2: 轮询提取结果 ==="
echo "等待 5 秒让系统开始处理..."
sleep 5

# 轮询直到完成或达到最大重试次数
for ((attempt=1; attempt<=MAX_RETRIES; attempt++)); do
    echo "[尝试 $attempt/$MAX_RETRIES] 查询中..."
    
    # 查询提取状态
    RESPONSE=$(curl -s -X GET "${MINERU_BASE_URL}/extract/task/${TASK_ID}" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${MINERU_TOKEN}")
    
    # 从响应解析状态
    if command -v jq &> /dev/null; then
        STATE=$(echo "$RESPONSE" | jq -r '.data.state // empty')
    else
        STATE=$(echo "$RESPONSE" | grep -o '"state":"[^"]*"' | head -1 | cut -d'"' -f4)
    fi
    
    echo "状态: $STATE"
    
    # 检查提取状态
    if [ "$STATE" = "done" ]; then
        # 提取 ZIP URL
        if command -v jq &> /dev/null; then
            ZIP_URL=$(echo "$RESPONSE" | jq -r '.data.full_zip_url // empty')
        else
            ZIP_URL=$(echo "$RESPONSE" | grep -o '"full_zip_url":"[^"]*"' | head -1 | cut -d'"' -f4)
        fi
        echo "✅ 提取完成!"
        break
    elif [ "$STATE" = "failed" ]; then
        # 提取错误信息
        if command -v jq &> /dev/null; then
            ERR_MSG=$(echo "$RESPONSE" | jq -r '.data.err_msg // "未知错误"')
        else
            ERR_MSG=$(echo "$RESPONSE" | grep -o '"err_msg":"[^"]*"' | head -1 | cut -d'"' -f4)
        fi
        echo "❌ 提取失败: $ERR_MSG"
        exit 1
    fi
    
    # 下次检查前等待
    sleep $RETRY_INTERVAL
done

# 验证是否获取到 ZIP URL
if [ -z "$ZIP_URL" ]; then
    echo "❌ 轮询超时"
    exit 1
fi

# 安全: 验证 ZIP URL 确保来自官方 CDN
if [[ ! "$ZIP_URL" =~ ^https://cdn-mineru\.openxlab\.org\.cn/ ]]; then
    echo "❌ 错误: 无效的 ZIP URL"
    exit 1
fi

# ============================================================================
# 下载并解压结果
# ============================================================================

echo ""
echo "=== 下载并解压结果 ==="

# 创建输出目录
mkdir -p "$OUTPUT_DIR"

# 下载结果 ZIP
curl -L -o "${OUTPUT_DIR}/result.zip" "$ZIP_URL"

# 安全: 解压前验证 ZIP 文件
if ! unzip -t "${OUTPUT_DIR}/result.zip" &>/dev/null; then
    echo "❌ 错误: 无效的 ZIP 文件"
    rm -f "${OUTPUT_DIR}/result.zip"
    exit 1
fi

# 解压 ZIP 内容
echo "解压中..."
unzip -q "${OUTPUT_DIR}/result.zip" -d "$OUTPUT_DIR/extracted"

# ============================================================================
# 完成
# ============================================================================

echo ""
echo "✅ 完成! 结果保存在: $OUTPUT_DIR/extracted/"
echo ""
echo "关键文件:"
echo "  📄 $OUTPUT_DIR/extracted/full.md - Markdown 文档"
echo "  🖼️  $OUTPUT_DIR/extracted/images/ - 提取的图片"
```

---

## 🔒 安全特性说明

### 1. URL 验证
- **格式检查**: 确保 URL 以 http:// 或 https:// 开头，以 .pdf 结尾
- **协议白名单**: 防止 file://、javascript:// 等危险协议
- **模式匹配**: 使用严格正则验证 URL 结构

### 2. 输入清理
- **目录验证**: 通过 `..` 序列防止目录遍历
- **路径限制**: 阻止可能逃离工作目录的绝对路径
- **JSON 转义**: 正确转义特殊字符防止 JSON 注入

### 3. 文件操作
- **ZIP 验证**: 解压前测试 ZIP 完整性
- **URL 白名单**: 只接受来自官方 MinerU CDN 的下载
- **安全解析**: 可用时使用 jq 进行安全 JSON 解析

---

## 🔧 使用示例

### 示例 1: 解析 arXiv 论文

```bash
export MINERU_TOKEN="your_token_here"

./online_parse.sh "https://arxiv.org/pdf/2410.17247.pdf"
```

### 示例 2: 解析在线 PDF

```bash
export MINERU_TOKEN="your_token_here"

./online_parse.sh \
  "https://www.example.com/documents/report.pdf" \
  "my_report"
```

### 示例 3: 手动执行各步骤

```bash
export MINERU_TOKEN="your_token_here"

# 步骤 1: 提交任务
curl -X POST "https://mineru.net/api/v4/extract/task" \
  -H "Authorization: Bearer $MINERU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://arxiv.org/pdf/2410.17247.pdf",
    "enable_formula": true,
    "language": "en"
  }'
# 返回: {"task_id": "xxx"}

# 步骤 2: 轮询结果（循环直到 state=done）
curl "https://mineru.net/api/v4/extract/task/xxx" \
  -H "Authorization: Bearer $MINERU_TOKEN"

# 步骤 3: 下载解压
curl -L -o result.zip "https://cdn-mineru.openxlab.org.cn/pdf/.../xxx.zip"
unzip -q result.zip -d extracted/
```

---

## 📊 在线解析 vs 本地上传对比

| 特性 | **在线 URL 解析** | **本地上传解析** |
|------|-------------------|------------------|
| **步骤数** | 2 步 | 4 步 |
| **是否需要上传** | ❌ 否 | ✅ 是 |
| **平均耗时** | 10-20 秒 | 30-60 秒 |
| **网络要求** | 只需下载结果 | 需要上传+下载 |
| **适用场景** | 文件已在线（arXiv、网站等） | 本地文件 |
| **文件大小限制** | 受限于源服务器 | 200MB |

---

## ⚠️ 注意事项

1. **URL 可访问性**: 确保提供的 URL 是公开可访问的，MinerU 服务器需要能下载该文件
2. **URL 编码**: 如果 URL 包含中文或特殊字符，确保已正确编码
3. **Token 安全**: 不要将 MINERU_TOKEN 硬编码在脚本中
4. **文件限制**: 源文件大小建议不超过 200MB

---

## 📚 参考文档

| 文档 | 说明 |
|------|------|
| `MinerU_本地文档解析完整流程.md` | 本地 PDF 解析的详细 curl 命令和参数说明（中文） |

外部资源:
- MinerU 官网: https://mineru.net/
- API 文档: https://mineru.net/apiManage/docs
- GitHub: https://github.com/opendatalab/MinerU

---

*文档版本: 1.0.0*  
*发布日期: 2026-02-18*

### docs/MinerU_本地文档解析完整流程.md

# MinerU 本地文档解析完整流程（安全加固版本）

> 使用 MinerU API 将 PDF 解析为 Markdown，支持公式、表格、OCR 识别
> 本版本包含安全加固，防止 JSON 注入、目录遍历等攻击

---

## 📋 前置准备

### 1. 环境要求
- `curl` 命令（系统自带）
- `unzip` 工具（用于解压结果）
- MinerU API Token
- `jq`（可选但推荐，用于增强 JSON 解析和安全性）

### 2. 配置环境变量

脚本会自动从环境变量中读取 MinerU Token（二选一）：

```bash
# 方式1: 设置 MINERU_TOKEN
export MINERU_TOKEN="your_api_token_here"

# 方式2: 设置 MINERU_API_KEY（别名，同样有效）
export MINERU_API_KEY="your_api_token_here"

# 可选: 设置 API 基础地址（默认已配置）
export MINERU_BASE_URL="https://mineru.net/api/v4"
```

> 💡 **获取 Token**: 访问 https://mineru.net/apiManage/docs

---

## 🚀 完整流程（4 个步骤）

### Step 1: 申请上传 URL

**命令：**
```bash
curl -s -X POST "${MINERU_BASE_URL}/file-urls/batch" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d '{
        "enable_formula": true,
        "language": "ch",
        "enable_table": true,
        "layout_model": "doclayout_yolo",
        "enable_ocr": true,
        "files": [{"name": "YOUR_PDF_FILE.pdf", "is_ocr": true}]
    }'
```

**参数说明：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `enable_formula` | bool | 否 | 启用公式识别，默认 true |
| `enable_table` | bool | 否 | 启用表格识别，默认 true |
| `enable_ocr` | bool | 否 | 启用 OCR，默认 true |
| `language` | string | 否 | 语言：`ch`(中文)/`en`(英文)/`auto` |
| `layout_model` | string | 否 | 版面模型：`doclayout_yolo`(快)/`layoutlmv3`(准) |
| `files` | array | 是 | 文件列表，每个文件包含 `name` 和 `is_ocr` |

**成功返回值：**
```json
{
  "code": 0,
  "msg": "ok",
  "data": {
    "batch_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "file_urls": [
      "https://mineru.oss-cn-shanghai.aliyuncs.com/.../YOUR_PDF_FILE.pdf?Expires=..."
    ]
  }
}
```

**提取关键字段：**
- `batch_id`：任务批次 ID，后续查询用
- `file_urls[0]`：预签名上传 URL（有效期约 15 分钟）

---

### Step 2: 上传 PDF 文件

**命令：**
```bash
curl -X PUT "YOUR_UPLOAD_URL_FROM_STEP1" \
    --upload-file "/path/to/YOUR_PDF_FILE.pdf"
```

**参数说明：**

| 参数 | 说明 |
|------|------|
| `YOUR_UPLOAD_URL_FROM_STEP1` | Step 1 返回的 `file_urls[0]` |
| `--upload-file` | 本地 PDF 文件路径 |

**注意：**
- ❌ 不要添加 `-H "Content-Type"` header
- ✅ 直接使用 `--upload-file` 参数

**成功返回值：**
```
（无输出，HTTP 200 即成功）
```

---

### Step 3: 轮询提取结果

**命令：**
```bash
curl -s -X GET "${MINERU_BASE_URL}/extract-results/batch/YOUR_BATCH_ID" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}"
```

**参数说明：**

| 参数 | 说明 |
|------|------|
| `YOUR_BATCH_ID` | Step 1 返回的 `batch_id` |

**轮询策略：**
- 首次查询前等待 5 秒
- 每隔 5 秒查询一次
- 最多轮询 60 次（约 5 分钟）

**返回值状态说明：**

| state | 含义 | 操作 |
|-------|------|------|
| `done` | ✅ 提取完成 | 获取 `full_zip_url` 下载结果 |
| `running` | 🔄 正在处理 | 继续轮询 |
| `waiting-file` | ⏳ 等待文件 | 继续轮询 |
| `pending` | ⏳ 排队中 | 继续轮询 |
| `converting` | 🔄 转换中 | 继续轮询 |
| `failed` | ❌ 提取失败 | 查看 `err_msg` 错误信息 |

**成功返回值（done 状态）：**
```json
{
  "code": 0,
  "msg": "ok",
  "data": {
    "batch_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "extract_result": [
      {
        "file_name": "YOUR_PDF_FILE.pdf",
        "state": "done",
        "err_msg": "",
        "full_zip_url": "https://cdn-mineru.openxlab.org.cn/pdf/.../xxxx.zip"
      }
    ]
  }
}
```

**提取关键字段：**
- `full_zip_url`：结果 ZIP 包下载地址

---

### Step 4: 下载并解压结果

**命令：**
```bash
# 下载 ZIP 包
curl -L -o "result.zip" \
  "YOUR_FULL_ZIP_URL_FROM_STEP3"

# 解压到文件夹
unzip -q "result.zip" -d "extracted_folder"
```

**解压后的文件结构：**
```
extracted_folder/
├── full.md                    # 📄 完整 Markdown（主要结果）
├── xxxxxxxx_content_list.json # 结构化内容列表
├── xxxxxxxx_origin.pdf        # 原始 PDF 副本
├── layout.json                # 版面分析数据
└── images/                    # 🖼️ 提取的图片文件夹
    ├── image_001.png
    ├── image_002.png
    └── ...
```

**关键输出文件：**

| 文件 | 说明 |
|------|------|
| `full.md` | 📄 解析后的完整 Markdown 文档（最常用） |
| `images/` | 文档中提取的所有图片 |
| `content_list.json` | 结构化内容，包含每段文字的位置信息 |
| `layout.json` | 详细的版面分析数据 |

---

## 📝 完整一键脚本（安全加固版本）

### 本地文件解析脚本（local_parse.sh）

```bash
#!/bin/bash
# MinerU 本地文件解析脚本（安全加固版本）
# 用法: ./local_parse.sh <PDF文件路径> [输出目录]
#
# 本脚本实现以下安全措施：
# - 通过输入清理防止 JSON 注入攻击
# - 通过路径验证防止目录遍历攻击
# - 通过文件名验证防止恶意文件名

set -e

# ============================================================================
# 安全函数
# ============================================================================

# 函数: escape_json
# 用途: 转义字符串中的特殊字符，防止 JSON 注入
# 安全: 防止通过恶意输入破坏 JSON 结构
# 参数:
#   $1 - 需要转义的输入字符串
# 返回: 适合嵌入 JSON 的安全字符串
escape_json() {
    local str="$1"
    # 首先转义反斜杠，避免双重转义
    str="${str//\\/\\\\}"
    # 转义双引号防止 JSON 注入
    str="${str//\"/\\\"}"
    # 转义换行符
    str="${str//$'\n'/\\n}"
    # 转义回车符
    str="${str//$'\r'/\\r}"
    echo "$str"
}

# 函数: validate_filename
# 用途: 清理文件名，防止恶意文件名
# 安全: 只允许字母数字、点、下划线和连字符
#       移除可能被利用的特殊字符
# 参数:
#   $1 - 输入文件名
# 返回: 清理后的文件名
validate_filename() {
    local filename="$1"
    # 检查文件名是否只包含允许的字符
    # 允许: a-z, A-Z, 0-9, .（点）, _（下划线）, -（连字符）
    if [[ ! "$filename" =~ ^[a-zA-Z0-9._-]+$ ]]; then
        echo "⚠️  警告: 文件名包含特殊字符，正在清理..." >&2
        # 移除所有不允许的字符
        filename=$(echo "$filename" | tr -cd 'a-zA-Z0-9._-')
    fi
    echo "$filename"
}

# 函数: validate_dirname
# 用途: 验证目录名，防止目录遍历攻击
# 安全: 防止 ".." 序列和绝对路径逃离目标目录
#       写入系统位置
# 参数:
#   $1 - 输入目录名
# 返回: 验证后的目录名
# 退出: 如果目录名无效
validate_dirname() {
    local dir="$1"
    
    # 安全检查 1: 通过 ".." 防止目录遍历
    # 攻击示例: "../../../etc/passwd" 可能覆盖系统文件
    if [[ "$dir" == *".."* ]]; then
        echo "❌ 错误: 无效的目录名。不能包含 '..'" >&2
        exit 1
    fi
    
    # 安全检查 2: 防止绝对路径
    # 攻击示例: "/etc/cron.d/malicious" 可能写入系统目录
    if [[ "$dir" == /* ]]; then
        echo "❌ 错误: 无效的目录名。不能以 '/' 开头" >&2
        exit 1
    fi
    
    # 安全检查 3: 限制目录名长度
    # 防止缓冲区溢出攻击，保持路径可管理
    if [ ${#dir} -gt 255 ]; then
        echo "❌ 错误: 目录名太长（最大 255 字符）" >&2
        exit 1
    fi
    
    echo "$dir"
}

# ============================================================================
# 配置与设置
# ============================================================================

# 支持 MINERU_TOKEN 或 MINERU_API_KEY 环境变量
# 为不同用户提供灵活性
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

# 验证 API token 是否已配置
if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ 错误: 请设置 MINERU_TOKEN 或 MINERU_API_KEY 环境变量"
    exit 1
fi

# ============================================================================
# 输入验证
# ============================================================================

# 验证 PDF 文件路径参数
PDF_PATH="${1:-}"
if [ -z "$PDF_PATH" ] || [ ! -f "$PDF_PATH" ]; then
    echo "❌ 错误: 请提供有效的 PDF 文件路径"
    echo "用法: $0 <PDF文件路径> [输出目录]"
    exit 1
fi

# 获取输出目录，使用默认值
OUTPUT_DIR="${2:-extracted_result}"

# 安全: 验证输出目录防止目录遍历
# 确保解压文件保持在预期位置
OUTPUT_DIR=$(validate_dirname "$OUTPUT_DIR")

# 轮询配置
MAX_RETRIES=60          # 最大状态检查次数
RETRY_INTERVAL=5        # 检查间隔秒数

# ============================================================================
# 文件名处理
# ============================================================================

# 从路径中提取文件名
FILENAME=$(basename "$PDF_PATH")

# 安全: 清理文件名防止注入攻击
# 移除可能破坏 JSON 或具有恶意的特殊字符
FILENAME=$(validate_filename "$FILENAME")

# 创建适合 API 请求的 JSON 安全版本文件名
SAFE_FILENAME=$(escape_json "$FILENAME")

# 显示处理信息
echo "=== MinerU 本地文件解析 ==="
echo "PDF 文件: $PDF_PATH"
echo "输出目录: $OUTPUT_DIR"
echo ""

# ============================================================================
# 步骤 1: 申请上传 URL
# ============================================================================

echo "=== 步骤 1: 申请上传 URL ==="

# 安全构建 JSON 数据
# 安全: 如可用使用 jq 进行正确的 JSON 构建
# 这可以防止通过恶意文件名进行 JSON 注入
if command -v jq &> /dev/null; then
    # jq 方法: 使用正确转义安全构建 JSON
    JSON_PAYLOAD=$(jq -n \
        --arg name "$SAFE_FILENAME" \
        --arg lang "ch" \
        '{
            enable_formula: true,
            language: $lang,
            enable_table: true,
            layout_model: "doclayout_yolo",
            enable_ocr: true,
            files: [{name: $name, is_ocr: true}]
        }')
else
    # 备用方法: 使用预转义的文件名
    # 注意: 这安全性较低但无需 jq 也能工作
    JSON_PAYLOAD="{
        \"enable_formula\": true,
        \"language\": \"ch\",
        \"enable_table\": true,
        \"layout_model\": \"doclayout_yolo\",
        \"enable_ocr\": true,
        \"files\": [{\"name\": \"$SAFE_FILENAME\", \"is_ocr\": true}]
    }"
fi

# 发送请求到 MinerU API
STEP1_RESPONSE=$(curl -s -X POST "${MINERU_BASE_URL}/file-urls/batch" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d "$JSON_PAYLOAD")

# ============================================================================
# 响应解析（安全方式）
# ============================================================================

# 安全: 如可用使用 jq 进行安全 JSON 解析
# jq 正确处理 JSON 结构，防止通过响应注入
if command -v jq &> /dev/null; then
    # 使用 jq 安全提取字段
    CODE=$(echo "$STEP1_RESPONSE" | jq -r '.code // 1')
    BATCH_ID=$(echo "$STEP1_RESPONSE" | jq -r '.data.batch_id // empty')
    UPLOAD_URL=$(echo "$STEP1_RESPONSE" | jq -r '.data.file_urls[0] // empty')
else
    # 备用: 使用带有限模式匹配的 grep
    # 这健壮性较低但不需要 jq
    CODE=$(echo "$STEP1_RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    BATCH_ID=$(echo "$STEP1_RESPONSE" | grep -o '"batch_id":"[^"]*"' | head -1 | cut -d'"' -f4)
    UPLOAD_URL=$(echo "$STEP1_RESPONSE" | grep -o '"file_urls":\[[^\]]*\]' | grep -o '"https://[^"]*"' | head -1 | tr -d '"')
fi

# 验证响应
if [ "$CODE" != "0" ] || [ -z "$BATCH_ID" ]; then
    echo "❌ 申请上传 URL 失败"
    exit 1
fi

echo "✅ Batch ID: $BATCH_ID"

# ============================================================================
# 步骤 2: 上传文件
# ============================================================================

echo ""
echo "=== 步骤 2: 上传文件 ==="

# 上传文件到预签名 URL
# 注意: 不要添加 Content-Type header，会破坏签名
curl -X PUT "$UPLOAD_URL" --upload-file "$PDF_PATH"
echo "✅ 上传成功"

# ============================================================================
# 步骤 3: 轮询提取结果
# ============================================================================

echo ""
echo "=== 步骤 3: 轮询提取结果 ==="

# 等待处理开始
sleep 5

# 轮询直到完成或达到最大重试次数
for ((attempt=1; attempt<=MAX_RETRIES; attempt++)); do
    echo "[尝试 $attempt/$MAX_RETRIES] 查询中..."
    
    # 查询提取状态
    RESPONSE=$(curl -s -X GET "${MINERU_BASE_URL}/extract-results/batch/${BATCH_ID}" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${MINERU_TOKEN}")
    
    # 从响应解析状态
    if command -v jq &> /dev/null; then
        STATE=$(echo "$RESPONSE" | jq -r '.data.extract_result[0].state // empty')
    else
        STATE=$(echo "$RESPONSE" | grep -o '"state":"[^"]*"' | head -1 | cut -d'"' -f4)
    fi
    
    echo "状态: $STATE"
    
    # 检查提取状态
    if [ "$STATE" = "done" ]; then
        # 提取 ZIP URL
        if command -v jq &> /dev/null; then
            ZIP_URL=$(echo "$RESPONSE" | jq -r '.data.extract_result[0].full_zip_url // empty')
        else
            ZIP_URL=$(echo "$RESPONSE" | grep -o '"full_zip_url":"[^"]*"' | head -1 | cut -d'"' -f4)
        fi
        echo "✅ 提取完成!"
        break
    elif [ "$STATE" = "failed" ]; then
        echo "❌ 提取失败"
        exit 1
    fi
    
    # 下次检查前等待
    sleep $RETRY_INTERVAL
done

# 验证是否获取到 ZIP URL
if [ -z "$ZIP_URL" ]; then
    echo "❌ 轮询超时或失败"
    exit 1
fi

# 安全: 验证 ZIP URL 确保来自官方 CDN
# 防止潜在的重定向攻击或恶意 URL
if [[ ! "$ZIP_URL" =~ ^https://cdn-mineru\.openxlab\.org\.cn/ ]]; then
    echo "❌ 错误: 无效的 ZIP URL"
    exit 1
fi

# ============================================================================
# 步骤 4: 下载并解压结果
# ============================================================================

echo ""
echo "=== 步骤 4: 下载并解压结果 ==="

# 创建输出目录
mkdir -p "$OUTPUT_DIR"

# 下载结果 ZIP
curl -L -o "${OUTPUT_DIR}/result.zip" "$ZIP_URL"

# 安全: 解压前验证 ZIP 文件
# 防止解压恶意或损坏的压缩包
if ! unzip -t "${OUTPUT_DIR}/result.zip" &>/dev/null; then
    echo "❌ 错误: 无效的 ZIP 文件"
    rm -f "${OUTPUT_DIR}/result.zip"
    exit 1
fi

# 解压 ZIP 内容
unzip -q "${OUTPUT_DIR}/result.zip" -d "$OUTPUT_DIR/extracted"

# ============================================================================
# 完成
# ============================================================================

echo ""
echo "✅ 完成! 结果保存在: $OUTPUT_DIR/extracted/"
echo ""
echo "关键文件:"
echo "  📄 $OUTPUT_DIR/extracted/full.md - Markdown 文档"
echo "  🖼️  $OUTPUT_DIR/extracted/images/ - 提取的图片"
```

---

## 🔒 安全特性说明

### 1. 输入清理
- **文件名验证**: 只允许字母数字字符、点、下划线和连字符
- **目录验证**: 通过 `..` 序列和绝对路径防止目录遍历
- **JSON 转义**: 正确转义特殊字符防止 JSON 注入

### 2. URL 验证
- **ZIP URL 白名单**: 只接受来自官方 MinerU CDN (`cdn-mineru.openxlab.org.cn`) 的下载
- **模式匹配**: 使用严格正则表达式验证 URL 格式

### 3. 文件操作
- **ZIP 验证**: 使用 `unzip -t` 在解压前测试 ZIP 完整性
- **路径限制**: 确保所有操作保持在预期工作目录内

### 4. 响应解析
- **jq 优先**: 可用时使用 `jq` 进行安全 JSON 解析
- **备用方法**: 无需外部依赖时的有限模式匹配

---

## ⚠️ 常见问题

### 1. 签名错误 (SignatureDoesNotMatch)
**原因:** 上传时添加了 `Content-Type` header  
**解决:** 去掉 `-H "Content-Type: application/pdf"`，只用 `--upload-file`

### 2. URL 过期
**原因:** 预签名 URL 有效期约 15 分钟  
**解决:** 重新执行 Step 1 获取新的 URL

### 3. 文件大小限制
- 单文件最大 200 MB
- 单文件最多 600 页

### 4. 并发限制
根据 MinerU 套餐不同而定

---

## 📚 参考链接

- MinerU 官网: https://mineru.net/
- API 文档: https://mineru.net/apiManage/docs
- 在线 URL 解析指南: 见 `MinerU_在线文档解析完整流程.md`

---

*文档版本: 1.0.0*  
*发布日期: 2026-02-18*

### docs/Online_URL_Parsing_Guide.md

# MinerU Online Document Parsing Complete Guide (URL Method)

> Parse online PDFs directly using MinerU API (no local upload needed), supports formulas, tables, OCR

---

## 📋 Prerequisites

### 1. Environment Requirements
- `curl` command (usually pre-installed)
- `unzip` tool (for extracting results)
- MinerU API Token
- `jq` (optional but recommended for enhanced JSON parsing and security)

### 2. Configure Environment Variables

Scripts automatically read MinerU Token from environment variables (choose one):

```bash
# Option 1: Set MINERU_TOKEN
export MINERU_TOKEN="your_api_token_here"

# Option 2: Set MINERU_API_KEY (alias, also works)
export MINERU_API_KEY="your_api_token_here"

# Optional: Set API base URL (default is pre-configured)
export MINERU_BASE_URL="https://mineru.net/api/v4"
```

> 💡 **Get Token**: Visit https://mineru.net/apiManage/docs

---

## 🚀 Complete Process (2 Steps)

Online document parsing is **more concise** than local upload, only requires **2 steps**!

### Step 1: Submit Parsing Task (Provide URL)

**Command:**
```bash
curl -X POST "${MINERU_BASE_URL}/extract/task" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d '{
        "url": "https://example.com/path/to/your.pdf",
        "enable_formula": true,
        "language": "ch",
        "enable_table": true,
        "layout_model": "doclayout_yolo"
    }'
```

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `url` | string | ✅ **Yes** | Complete URL of online PDF (supports http/https) |
| `enable_formula` | bool | No | Enable formula recognition, default true |
| `enable_table` | bool | No | Enable table recognition, default true |
| `language` | string | No | Language: `ch` (Chinese) / `en` (English) / `auto` |
| `layout_model` | string | No | Layout model: `doclayout_yolo` (fast) / `layoutlmv3` (accurate) |

**Success Response:**
```json
{
  "code": 0,
  "msg": "ok",
  "trace_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "data": {
    "task_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
  }
}
```

**Extract Key Fields:**
- `task_id`: Task ID for subsequent result queries

---

### Step 2: Poll Extraction Results

**Command:**
```bash
curl -X GET "${MINERU_BASE_URL}/extract/task/YOUR_TASK_ID" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}"
```

**Parameters:**

| Parameter | Description |
|-----------|-------------|
| `YOUR_TASK_ID` | `task_id` returned from Step 1 |

**Polling Strategy:**
- Wait 5 seconds before first query
- Query every 5 seconds
- Maximum 60 retries (~5 minutes)

**Response Status Descriptions:**

| state | Meaning | Action |
|-------|---------|--------|
| `done` | ✅ Extraction complete | Get `full_zip_url` to download results |
| `running` | 🔄 Processing | Continue polling |
| `pending` | ⏳ Queued | Continue polling |
| `failed` | ❌ Extraction failed | Check `err_msg` for error info |

**Success Response (done status):**
```json
{
  "code": 0,
  "msg": "ok",
  "trace_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
  "data": {
    "task_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
    "state": "done",
    "err_msg": "",
    "full_zip_url": "https://cdn-mineru.openxlab.org.cn/pdf/.../xxxx.zip"
  }
}
```

**Extract Key Fields:**
- `full_zip_url`: Result ZIP package download URL

---

### Step 3: Download and Extract Results

**Command:**
```bash
# Download ZIP package
curl -L -o "result.zip" \
  "YOUR_FULL_ZIP_URL_FROM_STEP2"

# Extract to folder
unzip -q "result.zip" -d "extracted_folder"
```

**Extracted File Structure:**
```
extracted_folder/
├── full.md                    # 📄 Complete Markdown (main result)
├── xxxxxxxx_content_list.json # Structured content list
├── xxxxxxxx_origin.pdf        # Original PDF copy
├── layout.json                # Layout analysis data
└── images/                    # 🖼️ Extracted images folder
    ├── image_001.png
    ├── image_002.png
    └── ...
```

**Key Output Files:**

| File | Description |
|------|-------------|
| `full.md` | 📄 Parsed complete Markdown document (most commonly used) |
| `images/` | All images extracted from document |
| `content_list.json` | Structured content with position info for each text segment |
| `layout.json` | Detailed layout analysis data |

---

## 📝 Complete One-Piece Script (Secure Version)

### Online Document Parsing Script (online_parse.sh)

```bash
#!/bin/bash
# MinerU Online Document Parsing Script (Secure Version)
# Usage: ./online_parse.sh <pdf_url> [output_directory]
#
# This script implements security measures to prevent:
# - JSON injection attacks via input sanitization
# - Directory traversal attacks via path validation
# - Malicious URL attacks via URL validation

set -e

# ============================================================================
# SECURITY FUNCTIONS
# ============================================================================

# Function: escape_json
# Purpose: Escape special characters in strings to prevent JSON injection
# Security: Prevents breaking JSON structure via malicious input
# Arguments:
#   $1 - Input string to escape
# Returns: Escaped string safe for JSON embedding
escape_json() {
    local str="$1"
    # Escape backslashes first to avoid double-escaping
    str="${str//\\/\\\\}"
    # Escape double quotes to prevent JSON injection
    str="${str//\"/\\\"}"
    # Escape newlines
    str="${str//$'\n'/\\n}"
    # Escape carriage returns
    str="${str//$'\r'/\\r}"
    echo "$str"
}

# Function: validate_url
# Purpose: Validate PDF URL format and prevent malicious URLs
# Security: Ensures URL points to a PDF file and uses http/https protocol
# Arguments:
#   $1 - Input URL
# Returns: Validated URL
# Exits: If URL is invalid
validate_url() {
    local url="$1"
    
    # SECURITY CHECK: Validate URL format
    # Must start with http:// or https:// and end with .pdf
    # This prevents:
    # - File protocol attacks (file:///etc/passwd)
    # - JavaScript protocol attacks (javascript:alert(1))
    # - Other malicious protocols
    if [[ ! "$url" =~ ^https?://[a-zA-Z0-9.-]+/.*\.pdf$ ]]; then
        echo "❌ Error: Invalid URL format. Must be http(s)://.../...pdf" >&2
        exit 1
    fi
    
    echo "$url"
}

# Function: validate_dirname
# Purpose: Validate directory names to prevent directory traversal attacks
# Security: Prevents ".." sequences and absolute paths that could escape
#           the intended directory and write to system locations
# Arguments:
#   $1 - Input directory name
# Returns: Validated directory name
# Exits: If directory name is invalid
validate_dirname() {
    local dir="$1"
    
    # SECURITY CHECK 1: Prevent directory traversal via ".."
    # Attack example: "../../../etc/passwd" could overwrite system files
    if [[ "$dir" == *".."* ]]; then
        echo "❌ Error: Invalid directory name. Cannot contain '..'" >&2
        exit 1
    fi
    
    # SECURITY CHECK 2: Prevent absolute paths
    # Attack example: "/etc/cron.d/malicious" could write to system directories
    if [[ "$dir" == /* ]]; then
        echo "❌ Error: Invalid directory name. Cannot start with '/'" >&2
        exit 1
    fi
    
    # SECURITY CHECK 3: Limit directory name length
    # Prevents buffer overflow attacks and keeps paths manageable
    if [ ${#dir} -gt 255 ]; then
        echo "❌ Error: Directory name too long (max 255 chars)" >&2
        exit 1
    fi
    
    echo "$dir"
}

# ============================================================================
# CONFIGURATION & SETUP
# ============================================================================

# Support MINERU_TOKEN or MINERU_API_KEY environment variables
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

# Validate that API token is configured
if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ Error: Please set MINERU_TOKEN or MINERU_API_KEY environment variable"
    exit 1
fi

# ============================================================================
# INPUT VALIDATION
# ============================================================================

# Get PDF URL from arguments
PDF_URL="${1:-}"
if [ -z "$PDF_URL" ]; then
    echo "❌ Error: Please provide PDF URL address"
    echo "Usage: $0 <pdf_url> [output_directory]"
    echo ""
    echo "Example:"
    echo "  $0 \"https://arxiv.org/pdf/2410.17247.pdf\""
    exit 1
fi

# SECURITY: Validate URL format to prevent malicious URLs
PDF_URL=$(validate_url "$PDF_URL")

# Create JSON-safe version of URL
SAFE_URL=$(escape_json "$PDF_URL")

# Get output directory with default value
OUTPUT_DIR="${2:-online_result}"

# SECURITY: Validate output directory to prevent directory traversal
OUTPUT_DIR=$(validate_dirname "$OUTPUT_DIR")

# Configuration for polling
MAX_RETRIES=60          # Maximum number of status check attempts
RETRY_INTERVAL=5        # Seconds between checks

# ============================================================================
# STEP 1: Submit Parsing Task
# ============================================================================

echo "=== Step 1: Submit Parsing Task ==="
echo "PDF URL: ${PDF_URL:0:60}..."

# Build JSON payload securely
# SECURITY: Use jq if available for proper JSON construction
if command -v jq &> /dev/null; then
    # jq method: Safely constructs JSON with proper escaping
    JSON_PAYLOAD=$(jq -n \
        --arg url "$SAFE_URL" \
        --arg lang "ch" \
        '{
            url: $url,
            enable_formula: true,
            language: $lang,
            enable_table: true,
            layout_model: "doclayout_yolo"
        }')
else
    # Fallback method: Use pre-escaped URL
    JSON_PAYLOAD="{
        \"url\": \"$SAFE_URL\",
        \"enable_formula\": true,
        \"language\": \"ch\",
        \"enable_table\": true,
        \"layout_model\": \"doclayout_yolo\"
    }"
fi

# Send request to MinerU API
STEP1_RESPONSE=$(curl -s -X POST "${MINERU_BASE_URL}/extract/task" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d "$JSON_PAYLOAD")

# ============================================================================
# RESPONSE PARSING (Secure)
# ============================================================================

# SECURITY: Use jq for safe JSON parsing if available
if command -v jq &> /dev/null; then
    CODE=$(echo "$STEP1_RESPONSE" | jq -r '.code // 1')
    TASK_ID=$(echo "$STEP1_RESPONSE" | jq -r '.data.task_id // empty')
else
    CODE=$(echo "$STEP1_RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    TASK_ID=$(echo "$STEP1_RESPONSE" | grep -o '"task_id":"[^"]*"' | head -1 | cut -d'"' -f4)
fi

if [ "$CODE" != "0" ] || [ -z "$TASK_ID" ]; then
    echo "❌ Failed to submit task"
    exit 1
fi

echo "✅ Task submitted successfully"
echo "Task ID: $TASK_ID"
echo ""

# ============================================================================
# STEP 2: Poll Extraction Results
# ============================================================================

echo "=== Step 2: Poll Extraction Results ==="
echo "Waiting 5 seconds for system to start processing..."
sleep 5

# Poll until completion or max retries
for ((attempt=1; attempt<=MAX_RETRIES; attempt++)); do
    echo "[Attempt $attempt/$MAX_RETRIES] Querying..."
    
    # Query extraction status
    RESPONSE=$(curl -s -X GET "${MINERU_BASE_URL}/extract/task/${TASK_ID}" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${MINERU_TOKEN}")
    
    # Parse status from response
    if command -v jq &> /dev/null; then
        STATE=$(echo "$RESPONSE" | jq -r '.data.state // empty')
    else
        STATE=$(echo "$RESPONSE" | grep -o '"state":"[^"]*"' | head -1 | cut -d'"' -f4)
    fi
    
    echo "Status: $STATE"
    
    # Check extraction status
    if [ "$STATE" = "done" ]; then
        # Extract ZIP URL
        if command -v jq &> /dev/null; then
            ZIP_URL=$(echo "$RESPONSE" | jq -r '.data.full_zip_url // empty')
        else
            ZIP_URL=$(echo "$RESPONSE" | grep -o '"full_zip_url":"[^"]*"' | head -1 | cut -d'"' -f4)
        fi
        echo "✅ Extraction complete!"
        break
    elif [ "$STATE" = "failed" ]; then
        # Extract error message
        if command -v jq &> /dev/null; then
            ERR_MSG=$(echo "$RESPONSE" | jq -r '.data.err_msg // "Unknown error"')
        else
            ERR_MSG=$(echo "$RESPONSE" | grep -o '"err_msg":"[^"]*"' | head -1 | cut -d'"' -f4)
        fi
        echo "❌ Extraction failed: $ERR_MSG"
        exit 1
    fi
    
    # Wait before next check
    sleep $RETRY_INTERVAL
done

# Validate that we got a ZIP URL
if [ -z "$ZIP_URL" ]; then
    echo "❌ Polling timeout"
    exit 1
fi

# SECURITY: Validate ZIP URL to ensure it comes from official CDN
if [[ ! "$ZIP_URL" =~ ^https://cdn-mineru\.openxlab\.org\.cn/ ]]; then
    echo "❌ Error: Invalid ZIP URL"
    exit 1
fi

# ============================================================================
# DOWNLOAD AND EXTRACT RESULTS
# ============================================================================

echo ""
echo "=== Download and Extract Results ==="

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Download result ZIP
curl -L -o "${OUTPUT_DIR}/result.zip" "$ZIP_URL"

# SECURITY: Validate ZIP file before extraction
if ! unzip -t "${OUTPUT_DIR}/result.zip" &>/dev/null; then
    echo "❌ Error: Invalid ZIP file"
    rm -f "${OUTPUT_DIR}/result.zip"
    exit 1
fi

# Extract ZIP contents
echo "Extracting..."
unzip -q "${OUTPUT_DIR}/result.zip" -d "$OUTPUT_DIR/extracted"

# ============================================================================
# COMPLETION
# ============================================================================

echo ""
echo "✅ Complete! Results saved to: $OUTPUT_DIR/extracted/"
echo ""
echo "Key files:"
echo "  📄 $OUTPUT_DIR/extracted/full.md - Markdown document"
echo "  🖼️  $OUTPUT_DIR/extracted/images/ - Extracted images"
```

---

## 🔒 Security Features Explained

### 1. URL Validation
- **Format Check**: Ensures URL starts with http:// or https:// and ends with .pdf
- **Protocol Whitelist**: Prevents file://, javascript://, and other dangerous protocols
- **Pattern Matching**: Uses strict regex to validate URL structure

### 2. Input Sanitization
- **Directory Validation**: Prevents directory traversal via `..` sequences
- **Path Confinement**: Blocks absolute paths that could escape working directory
- **JSON Escaping**: Properly escapes special characters to prevent JSON injection

### 3. File Operations
- **ZIP Validation**: Tests ZIP integrity before extraction
- **URL Whitelist**: Only accepts downloads from official MinerU CDN
- **Safe Parsing**: Uses jq for secure JSON parsing when available

---

## 🔧 Usage Examples

### Example 1: Parse arXiv Paper

```bash
export MINERU_TOKEN="your_token_here"

./online_parse.sh "https://arxiv.org/pdf/2410.17247.pdf"
```

### Example 2: Parse Online PDF

```bash
export MINERU_TOKEN="your_token_here"

./online_parse.sh \
  "https://www.example.com/documents/report.pdf" \
  "my_report"
```

### Example 3: Manual Execution of Each Step

```bash
export MINERU_TOKEN="your_token_here"

# Step 1: Submit task
curl -X POST "https://mineru.net/api/v4/extract/task" \
  -H "Authorization: Bearer $MINERU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://arxiv.org/pdf/2410.17247.pdf",
    "enable_formula": true,
    "language": "en"
  }'
# Returns: {"task_id": "xxx"}

# Step 2: Poll results (loop until state=done)
curl "https://mineru.net/api/v4/extract/task/xxx" \
  -H "Authorization: Bearer $MINERU_TOKEN"

# Step 3: Download and extract
curl -L -o result.zip "https://cdn-mineru.openxlab.org.cn/pdf/.../xxx.zip"
unzip -q result.zip -d extracted/
```

---

## 📊 Online vs Local Parsing Comparison

| Feature | **Online URL Parsing** | **Local Upload Parsing** |
|---------|------------------------|--------------------------|
| **Steps** | 2 steps | 4 steps |
| **Upload Required** | ❌ No | ✅ Yes |
| **Average Time** | 10-20 seconds | 30-60 seconds |
| **Network Requirements** | Download results only | Upload + download |
| **Use Case** | Files already online (arXiv, websites, etc.) | Local files |
| **File Size Limit** | Limited by source server | 200MB |

---

## ⚠️ Notes

1. **URL Accessibility**: Ensure the provided URL is publicly accessible, MinerU servers need to download the file
2. **URL Encoding**: If URL contains Chinese or special characters, ensure proper encoding
3. **Token Security**: Do not hard-code MINERU_TOKEN in scripts
4. **File Limits**: Source file size recommended not exceeding 200MB

---

## 📚 References

| Document | Description |
|----------|-------------|
| `Local_File_Parsing_Guide.md` | Detailed curl commands and parameters for local PDF parsing |

External Resources:
- MinerU Official: https://mineru.net/
- API Documentation: https://mineru.net/apiManage/docs
- GitHub: https://github.com/opendatalab/MinerU

---

*Document Version: 1.0.0*  
*Release Date: 2026-02-18*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "a-i-r",
  "slug": "mineru-pdf-extractor",
  "displayName": "MinerU PDF Extractor",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771418740678,
    "commit": "https://github.com/openclaw/skills/commit/362d2f83a122fb38b6dc1f57434af8f759779f53"
  },
  "history": [
    {
      "version": "1.0.4",
      "publishedAt": 1771405595624,
      "commit": "https://github.com/openclaw/skills/commit/10bef0ed0613c6f0a49e05e9ab1c0e710a5316a5"
    }
  ]
}
```

### scripts/local_file_step1_apply_upload_url.sh

```shell
#!/bin/bash
# MinerU Local File Parsing Step 1: Apply for Upload URL (Secure Version)
# Usage: ./local_file_step1_apply_upload_url.sh <pdf_file_path> [language] [layout_model]

set -e

# Security functions
escape_json() {
    local str="$1"
    str="${str//\\/\\\\}"
    str="${str//\"/\\\"}"
    str="${str//$'\n'/\\n}"
    str="${str//$'\r'/\\r}"
    echo "$str"
}

validate_filename() {
    local filename="$1"
    # Only allow alphanumeric, dots, underscores, hyphens
    if [[ ! "$filename" =~ ^[a-zA-Z0-9._-]+$ ]]; then
        echo "⚠️  Warning: Filename contains special characters, sanitizing..."
        filename=$(echo "$filename" | tr -cd 'a-zA-Z0-9._-')
    fi
    echo "$filename"
}

# Support MINERU_TOKEN or MINERU_API_KEY environment variables
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ Error: Please set MINERU_TOKEN or MINERU_API_KEY environment variable"
    exit 1
fi

PDF_PATH="${1:-}"
if [ -z "$PDF_PATH" ] || [ ! -f "$PDF_PATH" ]; then
    echo "❌ Error: Please provide a valid PDF file path"
    echo "Usage: $0 <pdf_file_path> [language] [layout_model]"
    exit 1
fi

LANGUAGE="${2:-ch}"
LAYOUT_MODEL="${3:-doclayout_yolo}"

# Validate language parameter
if [[ ! "$LANGUAGE" =~ ^(ch|en|auto)$ ]]; then
    echo "❌ Error: Language must be 'ch', 'en', or 'auto'"
    exit 1
fi

# Validate layout model parameter
if [[ ! "$LAYOUT_MODEL" =~ ^(doclayout_yolo|layoutlmv3)$ ]]; then
    echo "❌ Error: Layout model must be 'doclayout_yolo' or 'layoutlmv3'"
    exit 1
fi

FILENAME=$(basename "$PDF_PATH")
# Sanitize filename
FILENAME=$(validate_filename "$FILENAME")
SAFE_FILENAME=$(escape_json "$FILENAME")

echo "=== Step 1: Apply for Upload URL ==="
echo "File: $FILENAME"
echo "Language: $LANGUAGE"
echo "Layout Model: $LAYOUT_MODEL"

# Build secure JSON using jq if available
if command -v jq &> /dev/null; then
    JSON_PAYLOAD=$(jq -n \
        --arg name "$SAFE_FILENAME" \
        --arg lang "$LANGUAGE" \
        --arg model "$LAYOUT_MODEL" \
        '{
            enable_formula: true,
            language: $lang,
            enable_table: true,
            layout_model: $model,
            enable_ocr: true,
            files: [{name: $name, is_ocr: true}]
        }')
else
    # Fallback to manual construction (escaped)
    JSON_PAYLOAD="{
        \"enable_formula\": true,
        \"language\": \"$LANGUAGE\",
        \"enable_table\": true,
        \"layout_model\": \"$LAYOUT_MODEL\",
        \"enable_ocr\": true,
        \"files\": [{\"name\": \"$SAFE_FILENAME\", \"is_ocr\": true}]
    }"
fi

RESPONSE=$(curl -s -X POST "${MINERU_BASE_URL}/file-urls/batch" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d "$JSON_PAYLOAD")

echo ""
echo "Response:"
echo "$RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$RESPONSE"

# Secure response parsing
if command -v jq &> /dev/null; then
    CODE=$(echo "$RESPONSE" | jq -r '.code // 1')
    BATCH_ID=$(echo "$RESPONSE" | jq -r '.data.batch_id // empty')
    UPLOAD_URL=$(echo "$RESPONSE" | jq -r '.data.file_urls[0] // empty')
else
    CODE=$(echo "$RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    BATCH_ID=$(echo "$RESPONSE" | grep -o '"batch_id":"[^"]*"' | head -1 | cut -d'"' -f4)
    UPLOAD_URL=$(echo "$RESPONSE" | grep -o '"file_urls":\[[^\]]*\]' | grep -o '"https://[^"]*"' | head -1 | tr -d '"')
fi

if [ "$CODE" != "0" ] || [ -z "$BATCH_ID" ]; then
    echo ""
    echo "❌ Failed to apply for upload URL"
    exit 1
fi

echo ""
echo "✅ Success"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "BATCH_ID=$BATCH_ID"
echo "UPLOAD_URL=$UPLOAD_URL"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 Next Step: Execute Step 2 to upload file"
echo "   ./local_file_step2_upload_file.sh \"$UPLOAD_URL\" \"$PDF_PATH\""
```

### scripts/local_file_step2_upload_file.sh

```shell
#!/bin/bash
# MinerU Local File Parsing Step 2: Upload File
# Usage: ./local_file_step2_upload_file.sh <upload_url> <pdf_file_path>

set -e

UPLOAD_URL="${1:-}"
PDF_PATH="${2:-}"

if [ -z "$UPLOAD_URL" ] || [ -z "$PDF_PATH" ]; then
    echo "❌ Error: Insufficient parameters"
    echo "Usage: $0 <upload_url> <pdf_file_path>"
    echo ""
    echo "Example:"
    echo "  $0 \"https://mineru.oss-cn-shanghai.aliyuncs.com/...\" \"/path/to/file.pdf\""
    exit 1
fi

if [ ! -f "$PDF_PATH" ]; then
    echo "❌ Error: PDF file does not exist: $PDF_PATH"
    exit 1
fi

FILENAME=$(basename "$PDF_PATH")
echo "=== Step 2: Upload File ==="
echo "File: $FILENAME"
echo "Size: $(du -h "$PDF_PATH" | cut -f1)"
echo ""

curl -X PUT "$UPLOAD_URL" --upload-file "$PDF_PATH"

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ File uploaded successfully"
    echo ""
    echo "💡 Next Step: Execute Step 3 to poll results"
    echo "   Use the BATCH_ID from Step 1"
else
    echo ""
    echo "❌ File upload failed"
    exit 1
fi
```

### scripts/local_file_step3_poll_result.sh

```shell
#!/bin/bash
# MinerU Local File Parsing Step 3: Poll Extraction Results
# Usage: ./local_file_step3_poll_result.sh <batch_id> [max_retries] [retry_interval_seconds]

set -e

# Support MINERU_TOKEN or MINERU_API_KEY environment variables
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ Error: Please set MINERU_TOKEN or MINERU_API_KEY environment variable"
    exit 1
fi

BATCH_ID="${1:-}"
if [ -z "$BATCH_ID" ]; then
    echo "❌ Error: Please provide batch_id"
    echo "Usage: $0 <batch_id> [max_retries] [retry_interval_seconds]"
    echo ""
    echo "Example:"
    echo "  $0 xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    exit 1
fi

MAX_RETRIES="${2:-60}"
RETRY_INTERVAL="${3:-5}"

echo "=== Step 3: Poll Extraction Results ==="
echo "Batch ID: $BATCH_ID"
echo "Max Retries: $MAX_RETRIES"
echo "Retry Interval: $RETRY_INTERVAL seconds"
echo ""
echo "Waiting 5 seconds for system to start processing..."
sleep 5

for ((attempt=1; attempt<=MAX_RETRIES; attempt++)); do
    echo ""
    echo "[Attempt $attempt/$MAX_RETRIES] $(date '+%H:%M:%S') Querying..."
    
    RESPONSE=$(curl -s -X GET "${MINERU_BASE_URL}/extract-results/batch/${BATCH_ID}" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${MINERU_TOKEN}")
    
    # Check code
    CODE=$(echo "$RESPONSE" | grep -o '"code":[0-9]*' | cut -d':' -f2)
    if [ "$CODE" != "0" ]; then
        echo "⚠️ API Error: $RESPONSE"
        sleep $RETRY_INTERVAL
        continue
    fi
    
    # Parse state
    STATE=$(echo "$RESPONSE" | grep -o '"state":"[^"]*"' | head -1 | cut -d'"' -f4)
    echo "Status: $STATE"
    
    case "$STATE" in
        "done")
            echo ""
            echo "✅ Extraction Complete!"
            ZIP_URL=$(echo "$RESPONSE" | grep -o '"full_zip_url":"[^"]*"' | head -1 | cut -d'"' -f4)
            echo ""
            echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            echo "FULL_ZIP_URL=$ZIP_URL"
            echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            echo ""
            echo "💡 Next Step: Execute Step 4 to download results"
            echo "   ./local_file_step4_download.sh \"$ZIP_URL\" \"output.zip\" \"extracted_folder\""
            exit 0
            ;;
        "failed")
            ERR_MSG=$(echo "$RESPONSE" | grep -o '"err_msg":"[^"]*"' | head -1 | cut -d'"' -f4)
            echo ""
            echo "❌ Extraction Failed: $ERR_MSG"
            exit 1
            ;;
        "running"|"waiting-file"|"pending"|"converting")
            echo "Processing... Waiting ${RETRY_INTERVAL} seconds"
            sleep $RETRY_INTERVAL
            ;;
        *)
            echo "Unknown status: $STATE"
            echo "Waiting ${RETRY_INTERVAL} seconds..."
            sleep $RETRY_INTERVAL
            ;;
    esac
done

echo ""
echo "❌ Polling timeout, waited $((MAX_RETRIES * RETRY_INTERVAL)) seconds"
exit 1
```

### scripts/local_file_step4_download.sh

```shell
#!/bin/bash
# MinerU Local File Parsing Step 4: Download and Extract Results (Secure Version)
# Usage: ./local_file_step4_download.sh <zip_url> [output_zip_filename] [extract_directory_name]

set -e

# Security functions
validate_dirname() {
    local dir="$1"
    # Prevent directory traversal - disallow .. and absolute paths
    if [[ "$dir" == *".."* ]] || [[ "$dir" == /* ]]; then
        echo "❌ Error: Invalid directory name. Cannot contain '..' or start with '/'"
        exit 1
    fi
    # Limit length
    if [ ${#dir} -gt 255 ]; then
        echo "❌ Error: Directory name too long (max 255 chars)"
        exit 1
    fi
    echo "$dir"
}

sanitize_filename() {
    local name="$1"
    # Only allow safe characters
    name=$(echo "$name" | tr -cd 'a-zA-Z0-9._-')
    # Limit length
    if [ ${#name} -gt 255 ]; then
        name="${name:0:255}"
    fi
    echo "$name"
}

ZIP_URL="${1:-}"
if [ -z "$ZIP_URL" ]; then
    echo "❌ Error: Please provide ZIP download URL"
    exit 1
fi

# Validate URL format
if [[ ! "$ZIP_URL" =~ ^https://cdn-mineru\.openxlab\.org\.cn/ ]]; then
    echo "❌ Error: Invalid ZIP URL. Must be from cdn-mineru.openxlab.org.cn"
    exit 1
fi

ZIP_FILENAME="${2:-result.zip}"
EXTRACT_DIR="${3:-extracted}"

# Sanitize inputs
ZIP_FILENAME=$(sanitize_filename "$ZIP_FILENAME")
EXTRACT_DIR=$(validate_dirname "$EXTRACT_DIR")

echo "=== Step 4: Download and Extract Results ==="
echo "ZIP URL: ${ZIP_URL:0:60}..."
echo "Output File: $ZIP_FILENAME"
echo "Extract Directory: $EXTRACT_DIR"
echo ""

# Create secure working directory
WORK_DIR="$(pwd)"
EXTRACT_PATH="$WORK_DIR/$EXTRACT_DIR"

# Ensure directory is within working directory
if [[ ! "$EXTRACT_PATH" =~ ^"$WORK_DIR" ]]; then
    echo "❌ Error: Extract path escapes working directory"
    exit 1
fi

# Download ZIP
echo "📥 Downloading..."
curl -L -o "$ZIP_FILENAME" "$ZIP_URL"

if [ ! -f "$ZIP_FILENAME" ]; then
    echo "❌ Download failed"
    exit 1
fi

# Validate ZIP file
if ! unzip -t "$ZIP_FILENAME" &>/dev/null; then
    echo "❌ Error: Invalid ZIP file"
    rm -f "$ZIP_FILENAME"
    exit 1
fi

echo "✅ Download complete: $ZIP_FILENAME ($(du -h "$ZIP_FILENAME" | cut -f1))"
echo ""

# Extract
echo "📦 Extracting..."
mkdir -p "$EXTRACT_DIR"
unzip -q "$ZIP_FILENAME" -d "$EXTRACT_DIR"

# Verify extraction result
if [ ! -d "$EXTRACT_DIR" ]; then
    echo "❌ Extraction failed"
    exit 1
fi

echo "✅ Extraction complete: $EXTRACT_DIR/"
echo ""

# Show contents
echo "📁 Extracted files:"
ls -lh "$EXTRACT_DIR/"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 All Complete!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Key files:"
echo "  📄 $EXTRACT_DIR/full.md - Markdown document"
echo "  🖼️  $EXTRACT_DIR/images/ - Extracted images"
```

### scripts/online_file_step1_submit_task.sh

```shell
#!/bin/bash
# MinerU Online File Parsing Step 1: Submit Parsing Task (Secure Version)
# Usage: ./online_file_step1_submit_task.sh <pdf_url> [language] [layout_model]

set -e

# Security functions
escape_json() {
    local str="$1"
    str="${str//\\/\\\\}"
    str="${str//\"/\\\"}"
    str="${str//$'\n'/\\n}"
    str="${str//$'\r'/\\r}"
    echo "$str"
}

validate_url() {
    local url="$1"
    # Validate URL format - must be http(s) and end with .pdf
    if [[ ! "$url" =~ ^https?://[a-zA-Z0-9.-]+/.*\.pdf$ ]]; then
        echo "❌ Error: Invalid URL format. Must be http(s)://.../...pdf"
        exit 1
    fi
    echo "$url"
}

# Support MINERU_TOKEN or MINERU_API_KEY environment variables
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ Error: Please set MINERU_TOKEN or MINERU_API_KEY environment variable"
    exit 1
fi

PDF_URL="${1:-}"
if [ -z "$PDF_URL" ]; then
    echo "❌ Error: Please provide PDF URL address"
    echo "Usage: $0 <pdf_url> [language] [layout_model]"
    echo ""
    echo "Examples:"
    echo "  $0 \"https://arxiv.org/pdf/2410.17247.pdf\""
    echo "  $0 \"https://example.com/doc.pdf\" en"
    exit 1
fi

# Validate and sanitize URL
PDF_URL=$(validate_url "$PDF_URL")
SAFE_URL=$(escape_json "$PDF_URL")

LANGUAGE="${2:-ch}"
LAYOUT_MODEL="${3:-doclayout_yolo}"

# Validate language parameter
if [[ ! "$LANGUAGE" =~ ^(ch|en|auto)$ ]]; then
    echo "❌ Error: Language must be 'ch', 'en', or 'auto'"
    exit 1
fi

# Validate layout model parameter
if [[ ! "$LAYOUT_MODEL" =~ ^(doclayout_yolo|layoutlmv3)$ ]]; then
    echo "❌ Error: Layout model must be 'doclayout_yolo' or 'layoutlmv3'"
    exit 1
fi

echo "=== Step 1: Submit Parsing Task ==="
echo "PDF URL: ${PDF_URL:0:60}..."
echo "Language: $LANGUAGE"
echo "Layout Model: $LAYOUT_MODEL"

# Build secure JSON using jq if available
if command -v jq &> /dev/null; then
    JSON_PAYLOAD=$(jq -n \
        --arg url "$SAFE_URL" \
        --arg lang "$LANGUAGE" \
        --arg model "$LAYOUT_MODEL" \
        '{
            url: $url,
            enable_formula: true,
            language: $lang,
            enable_table: true,
            layout_model: $model
        }')
else
    # Fallback to manual construction (escaped)
    JSON_PAYLOAD="{
        \"url\": \"$SAFE_URL\",
        \"enable_formula\": true,
        \"language\": \"$LANGUAGE\",
        \"enable_table\": true,
        \"layout_model\": \"$LAYOUT_MODEL\"
    }"
fi

RESPONSE=$(curl -s -X POST "${MINERU_BASE_URL}/extract/task" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer ${MINERU_TOKEN}" \
    -d "$JSON_PAYLOAD")

echo ""
echo "Response:"
echo "$RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$RESPONSE"

# Secure response parsing
if command -v jq &> /dev/null; then
    CODE=$(echo "$RESPONSE" | jq -r '.code // 1')
    TASK_ID=$(echo "$RESPONSE" | jq -r '.data.task_id // empty')
else
    CODE=$(echo "$RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    TASK_ID=$(echo "$RESPONSE" | grep -o '"task_id":"[^"]*"' | head -1 | cut -d'"' -f4)
fi

if [ "$CODE" != "0" ] || [ -z "$TASK_ID" ]; then
    echo ""
    echo "❌ Failed to submit task"
    exit 1
fi

echo ""
echo "✅ Task submitted successfully"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "TASK_ID=$TASK_ID"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 Next Step: Execute Step 2 to poll results"
echo "   ./online_file_step2_poll_result.sh \"$TASK_ID\""
```

### scripts/online_file_step2_poll_result.sh

```shell
#!/bin/bash
# MinerU Online File Parsing Step 2: Poll Extraction Results and Download (Secure Version)
# Usage: ./online_file_step2_poll_result.sh <task_id> [output_directory] [max_retries] [retry_interval_seconds]

set -e

# Security functions
validate_dirname() {
    local dir="$1"
    # Prevent directory traversal - disallow .. and absolute paths
    if [[ "$dir" == *".."* ]] || [[ "$dir" == /* ]]; then
        echo "❌ Error: Invalid directory name. Cannot contain '..' or start with '/'"
        exit 1
    fi
    # Limit length
    if [ ${#dir} -gt 255 ]; then
        echo "❌ Error: Directory name too long (max 255 chars)"
        exit 1
    fi
    echo "$dir"
}

# Support MINERU_TOKEN or MINERU_API_KEY environment variables
MINERU_TOKEN="${MINERU_TOKEN:-${MINERU_API_KEY:-}}"
MINERU_BASE_URL="${MINERU_BASE_URL:-https://mineru.net/api/v4}"

if [ -z "$MINERU_TOKEN" ]; then
    echo "❌ Error: Please set MINERU_TOKEN or MINERU_API_KEY environment variable"
    exit 1
fi

TASK_ID="${1:-}"
if [ -z "$TASK_ID" ]; then
    echo "❌ Error: Please provide task_id"
    echo "Usage: $0 <task_id> [output_directory] [max_retries] [retry_interval_seconds]"
    echo ""
    echo "Example:"
    echo "  $0 xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    exit 1
fi

OUTPUT_DIR="${2:-online_result}"
MAX_RETRIES="${3:-60}"
RETRY_INTERVAL="${4:-5}"

# Validate directory name
OUTPUT_DIR=$(validate_dirname "$OUTPUT_DIR")

echo "=== Step 2: Poll Extraction Results ==="
echo "Task ID: $TASK_ID"
echo "Output Directory: $OUTPUT_DIR"
echo "Max Retries: $MAX_RETRIES"
echo "Retry Interval: $RETRY_INTERVAL seconds"
echo ""
echo "Waiting 5 seconds for system to start processing..."
sleep 5

for ((attempt=1; attempt<=MAX_RETRIES; attempt++)); do
    echo ""
    echo "[Attempt $attempt/$MAX_RETRIES] $(date '+%H:%M:%S') Querying..."
    
    RESPONSE=$(curl -s -X GET "${MINERU_BASE_URL}/extract/task/${TASK_ID}" \
        -H "Content-Type: application/json" \
        -H "Authorization: Bearer ${MINERU_TOKEN}")
    
    # Check code
    if command -v jq &> /dev/null; then
        CODE=$(echo "$RESPONSE" | jq -r '.code // 1')
    else
        CODE=$(echo "$RESPONSE" | grep -o '"code":[0-9]*' | head -1 | cut -d':' -f2)
    fi
    
    if [ "$CODE" != "0" ]; then
        echo "⚠️  API Error: $RESPONSE"
        sleep $RETRY_INTERVAL
        continue
    fi
    
    # Parse state
    if command -v jq &> /dev/null; then
        STATE=$(echo "$RESPONSE" | jq -r '.data.state // empty')
    else
        STATE=$(echo "$RESPONSE" | grep -o '"state":"[^"]*"' | head -1 | cut -d'"' -f4)
    fi
    
    echo "Status: $STATE"
    
    case "$STATE" in
        "done")
            echo ""
            echo "✅ Extraction Complete!"
            
            if command -v jq &> /dev/null; then
                ZIP_URL=$(echo "$RESPONSE" | jq -r '.data.full_zip_url // empty')
            else
                ZIP_URL=$(echo "$RESPONSE" | grep -o '"full_zip_url":"[^"]*"' | head -1 | cut -d'"' -f4)
            fi
            
            # Validate ZIP URL
            if [[ ! "$ZIP_URL" =~ ^https://cdn-mineru\.openxlab\.org\.cn/ ]]; then
                echo "❌ Error: Invalid ZIP URL from API"
                exit 1
            fi
            
            echo ""
            echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            echo "FULL_ZIP_URL=$ZIP_URL"
            echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            echo ""
            
            # Download and extract
            echo "=== Download and Extract Results ==="
            mkdir -p "$OUTPUT_DIR"
            
            ZIP_NAME="result.zip"
            echo "📥 Downloading..."
            curl -L -o "${OUTPUT_DIR}/${ZIP_NAME}" "$ZIP_URL"
            
            # Validate ZIP
            if ! unzip -t "${OUTPUT_DIR}/${ZIP_NAME}" &>/dev/null; then
                echo "❌ Error: Invalid ZIP file downloaded"
                exit 1
            fi
            
            echo "📦 Extracting..."
            unzip -q "${OUTPUT_DIR}/${ZIP_NAME}" -d "${OUTPUT_DIR}/extracted"
            
            echo ""
            echo "✅ Complete! Results saved to: $OUTPUT_DIR/extracted/"
            echo ""
            echo "Key files:"
            echo "  📄 $OUTPUT_DIR/extracted/full.md - Markdown document"
            echo "  🖼️  $OUTPUT_DIR/extracted/images/ - Extracted images"
            exit 0
            ;;
        "failed")
            if command -v jq &> /dev/null; then
                ERR_MSG=$(echo "$RESPONSE" | jq -r '.data.err_msg // "Unknown error"')
            else
                ERR_MSG=$(echo "$RESPONSE" | grep -o '"err_msg":"[^"]*"' | head -1 | cut -d'"' -f4)
            fi
            echo ""
            echo "❌ Extraction Failed: $ERR_MSG"
            exit 1
            ;;
        "running"|"pending")
            echo "Processing... Waiting ${RETRY_INTERVAL} seconds"
            sleep $RETRY_INTERVAL
            ;;
        *)
            echo "Unknown status, continuing to wait..."
            sleep $RETRY_INTERVAL
            ;;
    esac
done

echo ""
echo "❌ Polling timeout, waited $((MAX_RETRIES * RETRY_INTERVAL)) seconds"
exit 1
```

