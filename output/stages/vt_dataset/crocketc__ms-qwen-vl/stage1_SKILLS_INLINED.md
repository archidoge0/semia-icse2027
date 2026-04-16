---
name: ms-qwen-vl
description: 调用魔搭社区（ModelScope）Qwen3-VL 多模态 API 进行视觉解析。使用 OpenAI SDK 兼容方式调用，支持图片内容描述、OCR 文字提取、视觉问答、对象检测等功能。用户提到"魔搭"、"ModelScope"、"Qwen-VL"、"多模态视觉"、"解析图片"等关键词时应触发。
---

# MS-Qwen-VL Skill

基于 ModelScope Qwen3-VL 系列模型的多模态视觉识别技能，使用 OpenAI SDK 兼容方式调用。

## 功能特点

- **OpenAI SDK 兼容**：使用标准 OpenAI SDK 调用 API
- **多种任务支持**：图像描述、OCR、视觉问答、目标检测、图表解析
- **双模型模式**：默认快速模型（30B）+ 精细高精度模型（235B）
- **灵活输入**：支持本地图片和 URL

## 安装与配置

```bash
# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp .env.example .env
```

编辑 `.env` 文件，填入从 https://modelscope.cn/my/myaccesstoken 获取的 API Key：

```
MODELSCOPE_API_KEY=your_api_key_here
```

## Claude Code 使用方式

### 重要：处理本地图片

当用户提供本地图片路径时（如桌面截图），**必须使用 Python 脚本处理**：

```bash
python scripts/ms_qwen_vl.py "<图片路径>" --task <任务类型>
```

脚本会自动将本地文件转换为 ModelScope API 需要的 base64 格式。

### 处理 URL 图片

当用户提供网络 URL 时，同样使用上述命令，脚本会自动识别：

```bash
python scripts/ms_qwen_vl.py "<URL>" --task <任务类型>
```

### Claude Code 对话示例

**场景 1：分析桌面截图**
```
用户: 请帮我描述这张图片 C:\Users\...\Desktop\screenshot.png
助手: [执行] python scripts/ms_qwen_vl.py "C:\Users\...\Desktop\screenshot.png"
```

**场景 2：OCR 识别本地图片**
```
用户: 识别这张图中的文字: D:\Documents\invoice.jpg
助手: [执行] python scripts/ms_qwen_vl.py "D:\Documents\invoice.jpg" --task ocr
```

**场景 3：分析网络图片**
```
用户: 分析这张图片 https://example.com/photo.jpg
助手: [执行] python scripts/ms_qwen_vl.py "https://example.com/photo.jpg" --task describe
```

**场景 4：视觉问答**
```
用户: 这张图里有几个人？C:\Users\...\Desktop\photo.png
助手: [执行] python scripts/ms_qwen_vl.py "C:\Users\...\Desktop\photo.png" --task ask --question "图片里有几个人？"
```

### 任务类型对照

| 用户需求 | --task 参数 |
|---------|-------------|
| 描述图片内容 | describe |
| 识别文字/OCR | ocr |
| 回答关于图片的问题 | ask（需要 --question） |
| 检测物体 | detect |
| 解析图表 | chart |

## 快速使用

```bash
# 图像描述（默认）
python scripts/ms_qwen_vl.py image.jpg

# OCR 文字识别
python scripts/ms_qwen_vl.py image.jpg --task ocr

# 视觉问答
python scripts/ms_qwen_vl.py image.jpg --task ask --question "图片里有什么？"

# 使用精细模式（235B 模型）
python scripts/ms_qwen_vl.py image.jpg --task describe --precise
```

Python 代码调用：

```python
from scripts.ms_qwen_vl import analyze_image

result = analyze_image("image.jpg", task="ocr")
print(result)
```

## 任务类型

| 任务 | 参数 | 说明 |
|------|------|------|
| 图像描述 | `describe` | 详细描述图片内容（默认） |
| OCR 识别 | `ocr` | 识别图片中的文字 |
| 视觉问答 | `ask` | 回答关于图片的问题 |
| 目标检测 | `detect` | 检测图片中的物体 |
| 图表解析 | `chart` | 解析图表数据 |

## 环境变量

| 变量名 | 说明 |
|--------|------|
| `MODELSCOPE_API_KEY` | API 密钥（必需） |
| `MODELSCOPE_MODEL` | 默认模型（可选） |
| `MODELSCOPE_MODEL_PRECISE` | 精细模式模型（可选） |

## Resources

### scripts/

**ms_qwen_vl.py** - 核心解析脚本，提供 `analyze_image()` 统一接口

### references/

**api-guide.md** - OpenAI SDK 兼容调用方式详细说明
**models.md** - Qwen3-VL 系列模型及推荐使用场景

## [Additional Markdown]

### README.md

# MS-Qwen-VL

基于 ModelScope Qwen3-VL 多模态 API 的视觉识别技能，专为 Claude Code 设计。

## 功能特点

- **OpenAI SDK 兼容**：使用标准 OpenAI SDK 调用 API
- **多种任务支持**：图像描述、OCR、视觉问答、目标检测、图表解析
- **双模型模式**：
  - 快速模式：Qwen3-VL-30B（默认）
  - 精细模式：Qwen3-VL-235B
- **灵活输入**：支持本地图片和 URL

## 安装

```bash
# 安装依赖
pip install -r requirements.txt

# 配置 API Key
cp scripts/.env.example scripts/.env
```

编辑 `scripts/.env` 文件，填入从 https://modelscope.cn/my/myaccesstoken 获取的 API Key：

```bash
MODELSCOPE_API_KEY=your_api_key_here
```

## 使用方法

### 命令行

```bash
# 图像描述（默认）
python scripts/ms_qwen_vl.py image.jpg

# OCR 文字识别
python scripts/ms_qwen_vl.py image.jpg --task ocr

# 视觉问答
python scripts/ms_qwen_vl.py image.jpg --task ask --question "图片里有什么？"

# 目标检测
python scripts/ms_qwen_vl.py image.jpg --task detect

# 图表解析
python scripts/ms_qwen_vl.py image.jpg --task chart

# 使用精细模式（235B 模型）
python scripts/ms_qwen_vl.py image.jpg --task describe --precise

# 输出到文件
python scripts/ms_qwen_vl.py image.jpg --task ocr --output result.txt
```

### Python 代码

```python
from scripts.ms_qwen_vl import analyze_image

# 图像描述
result = analyze_image("image.jpg")
print(result)

# OCR 识别
result = analyze_image("image.jpg", task="ocr")
print(result)

# 视觉问答
result = analyze_image("image.jpg", task="ask", question="这是什么？")
print(result)

# 使用精细模式
result = analyze_image("image.jpg", task="describe", precise=True)
print(result)
```

## 任务类型

| 任务 | 参数 | 说明 |
|------|------|------|
| 图像描述 | `describe` | 详细描述图片内容（默认） |
| OCR 识别 | `ocr` | 识别图片中的文字 |
| 视觉问答 | `ask` | 回答关于图片的问题 |
| 目标检测 | `detect` | 检测图片中的物体 |
| 图表解析 | `chart` | 解析图表数据 |

## 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `MODELSCOPE_API_KEY` | API 密钥（必需） | - |
| `MODELSCOPE_MODEL` | 默认模型 | `Qwen/Qwen3-VL-30B-A3B-Instruct` |
| `MODELSCOPE_MODEL_PRECISE` | 精细模式模型 | `Qwen/Qwen3-VL-235B-A22B-Instruct` |

## 获取 API Key

访问 https://modelscope.cn/my/myaccesstoken 登录后获取 API Key。

## 文件结构

```
ms-qwen-vl/
├── SKILL.md              # Claude Code Skill 定义
├── README.md             # 项目说明
├── requirements.txt      # Python 依赖
├── .gitignore            # Git 忽略配置
├── scripts/
│   ├── .env.example      # 环境变量示例
│   └── ms_qwen_vl.py     # 核心解析脚本
└── references/
    ├── api-guide.md      # OpenAI SDK 兼容调用说明
    └── models.md         # Qwen3-VL 系列模型说明
```

## 依赖

- `openai` >= 1.0.0 - OpenAI SDK
- `Pillow` >= 9.0.0 - 图像处理
- `python-dotenv` >= 1.0.0 - 环境变量加载

## 许可证

MIT License

### references/api-guide.md

# ModelScope API 使用指南

使用 OpenAI SDK 兼容方式调用 ModelScope 多模态 API。

---

## API 基础信息

| 项目 | 值 |
|------|-----|
| 基础 URL | `https://api-inference.modelscope.cn/v1` |
| 认证方式 | API Key (Bearer Token) |
| API 格式 | OpenAI Chat Completions 兼容 |

---

## 快速开始

### 安装依赖

```bash
pip install openai>=1.0.0
```

### 初始化客户端

```python
from openai import OpenAI

client = OpenAI(
    api_key="your_api_key",
    base_url="https://api-inference.modelscope.cn/v1",
)
```

### 调用 API（URL 图片）

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3-VL-30B-A3B-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {"type": "image_url", "image_url": {"url": "https://example.com/image.jpg"}},
                {"type": "text", "text": "请描述这张图片的内容。"},
            ],
        }
    ],
)

print(response.choices[0].message.content)
```

---

## 本地图片处理

### 使用辅助函数（推荐）

```python
from scripts.ms_qwen_vl import get_image_content

# 获取图片 content（URL 或 base64）
image_content = get_image_content("image.jpg")

# 或直接使用 analyze_image 函数
from scripts.ms_qwen_vl import analyze_image
result = analyze_image("image.jpg", task="ocr")
```

### Base64 编码实现

```python
import base64
from io import BytesIO
from PIL import Image

def encode_image(image_path: str) -> str:
    """将图片编码为 base64 data URI"""
    with Image.open(image_path) as img:
        fmt = img.format or "png"
        mime_type = f"image/{fmt.lower()}"
        if img.mode not in ("RGB", "L"):
            img = img.convert("RGB")
        buffer = BytesIO()
        img.save(buffer, format=fmt)
        img_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
        return f"data:{mime_type};base64,{img_b64}"
```

---

## API 参数

### Chat Completions 参数

```python
response = client.chat.completions.create(
    model="Qwen/Qwen3-VL-30B-A3B-Instruct",  # 必需：模型名称
    messages=[...],                          # 必需：消息列表
    temperature=0.7,                         # 可选：温度 (0.1-1.0)
    max_tokens=2048,                         # 可选：最大输出 token 数
    top_p=0.8,                               # 可选：核采样
)
```

### 消息格式

```python
messages = [
    {
        "role": "user",
        "content": [
            {
                "type": "image_url",
                "image_url": {"url": "https://example.com/image.jpg"}  # 或 base64 data URI
            },
            {
                "type": "text",
                "text": "你的问题或指令"
            },
        ],
    }
]
```

---

## 推荐模型

| 模型 | 参数量 | 特点 |
|------|--------|------|
| `Qwen/Qwen3-VL-30B-A3B-Instruct` | 30B | 日常任务，速度快 |
| `Qwen/Qwen3-VL-235B-A22B-Instruct` | 235B | 高精度，复杂任务 |

更多模型请参考 [models.md](models.md)

---

## 常见问题

**Q: 如何获取 API Key？**
A: 访问 https://modelscope.cn/my/myaccesstoken

**Q: 支持哪些图片格式？**
A: 常见格式均支持：JPG、PNG、GIF、WEBP 等

**Q: 图片大小限制？**
A: 建议不超过 10MB

### references/models.md

# ModelScope 视觉模型列表

ModelScope 平台可用的 Qwen3-VL 多模态视觉模型。

---

## 推荐模型

| 模型 | 参数量 | 特点 | 适用场景 |
|------|--------|------|----------|
| `Qwen/Qwen3-VL-30B-A3B-Instruct` | 30B | 速度快，成本省 | 图像描述、普通 OCR、代码截图 |
| `Qwen/Qwen3-VL-235B-A22B-Instruct` | 235B | 精度高，能力强 | 手写文字、复杂图表、医学影像 |

---

## 模型详情

### Qwen3-VL-30B-A3B-Instruct（默认）

日常多模态任务的首选模型。

- **调用方式**：默认使用
- **优势**：响应快、成本省
- **场景**：图像描述、印刷体 OCR、简单问答

### Qwen3-VL-235B-A22B-Instruct（精细模式）

高精度复杂任务专用模型。

- **调用方式**：`--precise` 参数或设置环境变量
- **优势**：多模态理解能力强、精度高
- **场景**：手写识别、复杂图表、专业领域分析

---

## 使用示例

```bash
# 默认 30B 模型
python scripts/ms_qwen_vl.py image.jpg --task describe

# 使用 235B 精细模式
python scripts/ms_qwen_vl.py image.jpg --task describe --precise

# 自定义模型
python scripts/ms_qwen_vl.py image.jpg --model Qwen/Qwen3-VL-7B-Instruct
```

```python
from scripts.ms_qwen_vl import analyze_image

# 默认模型
result = analyze_image("image.jpg", task="describe")

# 精细模式
result = analyze_image("image.jpg", task="describe", precise=True)

# 自定义模型
result = analyze_image("image.jpg", model="Qwen/Qwen3-VL-7B-Instruct")
```

---

## 环境变量配置

可在 `.env` 文件中设置默认模型：

```bash
# 默认模型
MODELSCOPE_MODEL=Qwen/Qwen3-VL-30B-A3B-Instruct

# 精细模式模型
MODELSCOPE_MODEL_PRECISE=Qwen/Qwen3-VL-235B-A22B-Instruct
```

---

## 更多模型

访问 ModelScope 查看更多多模态模型：
https://modelscope.cn/models?task=image-to-text


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "crocketc",
  "slug": "ms-qwen-vl",
  "displayName": "Ms Qwen Vl",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770041886128,
    "commit": "https://github.com/clawdbot/skills/commit/8112c4b03cfd41e5cd9f9f26917ba42053abc464"
  },
  "history": []
}
```

### requirements.txt

```text
# ModelScope Vision 依赖包
# 安装方式: pip install -r requirements.txt

# OpenAI SDK (用于调用 ModelScope API)
openai>=1.0.0

# 图像处理库
Pillow>=9.0.0

# 环境变量加载
python-dotenv>=1.0.0
```

### scripts/ms_qwen_vl.py

```python
#!/usr/bin/env python3
"""
MS-Qwen-VL CLI
使用 OpenAI SDK 兼容方式调用 ModelScope Qwen3-VL 多模态 API

支持功能：
- 图像描述 (describe)
- OCR 文字识别 (ocr)
- 视觉问答 (ask)
- 目标检测 (detect)
- 图表解析 (chart)
"""

import argparse
import base64
import os
import sys
from pathlib import Path
from typing import Literal, Optional

import dotenv
from openai import OpenAI
from PIL import Image

# 加载环境变量
dotenv.load_dotenv(Path(__file__).parent / ".env")

# 默认配置
DEFAULT_API_KEY = os.getenv("MODELSCOPE_API_KEY", "")
DEFAULT_MODEL = os.getenv("MODELSCOPE_MODEL", "Qwen/Qwen3-VL-30B-A3B-Instruct")
DEFAULT_MODEL_PRECISE = os.getenv("MODELSCOPE_MODEL_PRECISE", "Qwen/Qwen3-VL-235B-A22B-Instruct")
API_BASE_URL = "https://api-inference.modelscope.cn/v1"

# 任务类型定义
TaskType = Literal["describe", "ocr", "ask", "detect", "chart"]


def encode_image_to_base64(image_path: str) -> str:
    """
    将本地图片编码为 base64 格式

    Args:
        image_path: 图片路径

    Returns:
        data URI 格式的字符串 (data:image/{type};base64,{data})
    """
    with Image.open(image_path) as img:
        # 获取图片格式
        fmt = img.format or "png"
        mime_type = f"image/{fmt.lower()}"

        # 转换为 RGB (处理 RGBA 等)
        if img.mode not in ("RGB", "L"):
            img = img.convert("RGB")

        # 编码为 base64
        import io
        buffer = io.BytesIO()
        img.save(buffer, format=fmt)
        img_bytes = buffer.getvalue()
        img_b64 = base64.b64encode(img_bytes).decode("utf-8")

        return f"data:{mime_type};base64,{img_b64}"


def get_image_content(image_path: str) -> str:
    """
    获取图片内容，URL 直接使用，本地文件编码为 base64

    Args:
        image_path: 图片路径或 URL

    Returns:
        URL 或 base64 data URI
    """
    if image_path.startswith(("http://", "https://")):
        return image_path
    return encode_image_to_base64(image_path)


def get_task_prompt(task: TaskType, question: Optional[str] = None) -> str:
    """
    根据任务类型生成对应的 prompt

    Args:
        task: 任务类型
        question: 用户自定义问题 (仅用于 ask 任务)

    Returns:
        任务 prompt
    """
    prompts = {
        "describe": "请详细描述这张图片的内容，包括主要元素、场景、颜色等。",
        "ocr": "请识别图片中的所有文字内容，保持原文格式和排版。",
        "detect": "请检测并描述图片中的所有物体，包括位置和数量。",
        "chart": "请分析这张图表，提取数据并说明图表的含义。",
    }

    if task == "ask":
        if not question:
            raise ValueError("--question 参数在 ask 任务中是必需的")
        return question

    return prompts.get(task, prompts["describe"])


def analyze_image(
    image_path: str,
    task: TaskType = "describe",
    question: Optional[str] = None,
    api_key: Optional[str] = None,
    model: Optional[str] = None,
    precise: bool = False,
) -> str:
    """
    调用 ModelScope API 分析图片

    Args:
        image_path: 图片路径或 URL
        task: 任务类型
        question: 自定义问题 (ask 任务需要)
        api_key: ModelScope API Key
        model: 指定模型
        precise: 是否使用精细模式模型

    Returns:
        分析结果文本
    """
    # 配置参数
    api_key = api_key or DEFAULT_API_KEY
    if not api_key:
        raise ValueError(
            "请设置 MODELSCOPE_API_KEY 环境变量或传入 --api-key 参数\n"
            "获取 API Key: https://modelscope.cn/my/myaccesstoken"
        )

    if model:
        model_name = model
    elif precise:
        model_name = DEFAULT_MODEL_PRECISE
    else:
        model_name = DEFAULT_MODEL

    # 获取图片内容
    image_content = get_image_content(image_path)

    # 获取任务 prompt
    prompt = get_task_prompt(task, question)

    # 创建 OpenAI 客户端
    client = OpenAI(
        api_key=api_key,
        base_url=API_BASE_URL,
    )

    # 调用 API
    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "image_url", "image_url": {"url": image_content}},
                    {"type": "text", "text": prompt},
                ],
            }
        ],
        temperature=0.7,
        max_tokens=2048,
    )

    # 返回结果
    return response.choices[0].message.content or ""


def main():
    parser = argparse.ArgumentParser(
        description="MS-Qwen-VL CLI - 使用 OpenAI SDK 调用 ModelScope Qwen3-VL 多模态 API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
任务类型:
  describe   图像描述 (默认)
  ocr        OCR 文字识别
  ask        视觉问答 (需要 --question 参数)
  detect     目标检测
  chart      图表解析

示例:
  # 图像描述
  python scripts/ms_qwen_vl.py image.jpg

  # OCR 识别
  python scripts/ms_qwen_vl.py image.jpg --task ocr

  # 视觉问答
  python scripts/ms_qwen_vl.py image.jpg --task ask --question "图片里有什么？"

  # 使用精细模式
  python scripts/ms_qwen_vl.py image.jpg --task describe --precise

  # 输出到文件
  python scripts/ms_qwen_vl.py image.jpg --task ocr --output result.txt
        """,
    )

    parser.add_argument(
        "image",
        help="图片路径或 URL",
    )

    parser.add_argument(
        "--task",
        "-t",
        choices=["describe", "ocr", "ask", "detect", "chart"],
        default="describe",
        help="任务类型 (默认: describe)",
    )

    parser.add_argument(
        "--question",
        "-q",
        help="自定义问题 (ask 任务必需)",
    )

    parser.add_argument(
        "--api-key",
        "-k",
        help="ModelScope API Key (也可通过 MODELSCOPE_API_KEY 环境变量设置)",
    )

    parser.add_argument(
        "--model",
        "-m",
        help="指定模型 (覆盖默认模型)",
    )

    parser.add_argument(
        "--precise",
        "-p",
        action="store_true",
        help="使用精细模式模型 (Qwen3-VL-235B)",
    )

    parser.add_argument(
        "--output",
        "-o",
        help="将结果保存到指定文件",
    )

    args = parser.parse_args()

    try:
        result = analyze_image(
            image_path=args.image,
            task=args.task,
            question=args.question,
            api_key=args.api_key,
            model=args.model,
            precise=args.precise,
        )

        if args.output:
            output_path = Path(args.output)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(result, encoding="utf-8")
            print(f"结果已保存到: {args.output}")
        else:
            print(result)

    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

