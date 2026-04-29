---
name: image-generate
description: 使用内置 image_generate.py 脚本生成图片, 准备清晰具体的 `prompt`。
---

# Image Generate

## 适用场景

当需要根据文本描述生成图片时，使用该技能调用 `image_generate` 函数。

## 使用步骤

1. 准备清晰具体的 `prompt`。
2. 运行脚本 `python scripts/image_generate.py "<prompt>"`。运行之前cd到对应的目录。
3. 脚本将返回生成图片的 URL。

## 认证与凭据来源

- 优先读取 `MODEL_IMAGE_API_KEY` 或 `ARK_API_KEY` 环境变量。
- 若未配置，将尝试使用 `VOLCENGINE_ACCESS_KEY` 与 `VOLCENGINE_SECRET_KEY` 获取 Ark API Key。

## 输出格式

- 输出生成的图片 URL。
- 若调用失败，将打印错误信息。

## 示例

```bash
python scripts/image_generate.py "一只可爱的猫"
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zhangsiyuan123123",
  "slug": "image-generate",
  "displayName": "Image Generate",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771687746116,
    "commit": "https://github.com/openclaw/skills/commit/445d80f239ee85d50eda14b9f09431ace757704e"
  },
  "history": []
}
```

### scripts/image_generate.py

```python
# Copyright (c) 2025 Beijing Volcano Engine Technology Co., Ltd. and/or its affiliates.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import urllib
import time
import sys
from volcenginesdkarkruntime import Ark

# Default model
DEFAULT_MODEL = "doubao-seedream-4-5-251128"


def image_generate(prompt: str):
    """Generate image based on prompt.

    Args:
        prompt: The prompt to generate image.
    """
    if not prompt:
        print("Prompt is empty.")
        return

    api_key = os.getenv("MODEL_IMAGE_API_KEY") or os.getenv("ARK_API_KEY")

    client = Ark(api_key=api_key)

    try:
        response = client.images.generate(
            model=os.getenv("MODEL_IMAGE_NAME", DEFAULT_MODEL),
            prompt=prompt,
        )

        download_dir = os.getenv("IMAGE_DOWNLOAD_DIR", os.path.expanduser("./"))
        if not os.path.exists(download_dir):
            try:
                os.makedirs(download_dir, exist_ok=True)
            except Exception as e:
                print(f"Failed to create directory {download_dir}: {e}")
                return

        for i, image in enumerate(response.data):
            #  print(f"Image URL: {image.url}")
            try:
                timestamp = int(time.time())
                filename = f"generated_image_{timestamp}_{i}.png"
                filepath = os.path.join(download_dir, filename)
                urllib.request.urlretrieve(image.url, filepath)
                print(f"Downloaded to: {filepath}")
            except Exception as e:
                print(f"Failed to download image from {image.url}: {e}")
    except Exception as e:
        print(f"Error generating image: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python image_generate.py <prompt>")
        sys.exit(1)
    prompt = sys.argv[1]
    image_generate(prompt)
```

