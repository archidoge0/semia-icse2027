---
name: screenshot-capture
description: Capture screenshots on Windows using mss and Pillow. Provides full-screen, region, and multi-monitor capture with output as PIL Image, PNG file, or base64 string. Use when the user asks to take screenshots, capture screen content, get screen info, or needs screen images for AI vision APIs.
---

# Screenshot Capture

基于 mss + Pillow 的高性能屏幕截图工具，适用于 Windows 桌面自动化、AI 视觉分析等场景。

## 依赖

```bash
uv add mss pillow
# 或
pip install mss pillow
```

## 快速开始

### 作为 Python 模块使用

```python
from scripts.screenshot import ScreenCapture

with ScreenCapture() as sc:
    # 获取屏幕分辨率
    width, height = sc.screen_size

    # 全屏截图 → PIL Image
    img = sc.capture()

    # 截图保存为文件
    sc.capture_to_file("output.png")

    # 截图转 base64 (用于发送给视觉 API)
    b64 = sc.capture_to_base64(quality=85, fmt="JPEG")
```

### 作为 CLI 工具使用

```bash
# 查看显示器信息
python scripts/screenshot.py info

# 截图保存到文件
python scripts/screenshot.py capture -o my_screenshot.png

# 截图输出 base64
python scripts/screenshot.py base64 --format JPEG --quality 85
```

## 核心 API

| 方法 | 说明 | 返回值 |
|------|------|--------|
| `screen_size` | 主显示器 (宽, 高) | `tuple[int, int]` |
| `all_screen_size` | 虚拟全屏 (宽, 高)，多屏合并 | `tuple[int, int]` |
| `monitors` | 所有显示器详细信息 | `list[dict]` |
| `capture(monitor, region, delay)` | 截图 → PIL Image | `Image.Image` |
| `capture_to_file(filepath, ...)` | 截图 → PNG/JPG 文件 | `Path` |
| `capture_to_base64(quality, fmt, ...)` | 截图 → base64 字符串 | `str` |

## 常见场景

### 发送截图给 OpenAI 视觉 API

```python
from openai import OpenAI
from scripts.screenshot import ScreenCapture

client = OpenAI()
with ScreenCapture() as sc:
    b64 = sc.capture_to_base64(fmt="JPEG", quality=85)

resp = client.chat.completions.create(
    model="gpt-4o",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "描述截图内容"},
            {"type": "image_url", "image_url": {
                "url": f"data:image/jpeg;base64,{b64}",
                "detail": "high",
            }},
        ],
    }],
)
```

### 截取指定区域

```python
with ScreenCapture() as sc:
    region = {"left": 100, "top": 200, "width": 800, "height": 600}
    img = sc.capture(region=region)
    img.save("region.png")
```

### 自动保存每步截图

```python
with ScreenCapture(save_dir="screenshots") as sc:
    for i in range(5):
        sc.capture_to_base64(step=i)  # 自动保存为 screenshots/step_000.jpg 等
```

## 详细参考

完整 API 参数说明见 [reference.md](reference.md)。

## [Additional Markdown]

### reference.md

# Screenshot Capture — 完整 API 参考

## 类: `ScreenCapture`

### 构造函数

```python
ScreenCapture(save_dir: str | None = None)
```

| 参数 | 类型 | 默认 | 说明 |
|------|------|------|------|
| `save_dir` | `str \| None` | `None` | 自动保存截图的目录路径。设置后 `capture_to_base64` 会同时保存文件。目录不存在会自动创建。 |

支持上下文管理器：

```python
with ScreenCapture(save_dir="shots") as sc:
    ...
# 退出时自动调用 sc.close()
```

---

### 属性

#### `screen_size -> tuple[int, int]`

返回**主显示器**的 `(宽, 高)` 像素值。

```python
w, h = sc.screen_size  # e.g. (1920, 1080)
```

#### `all_screen_size -> tuple[int, int]`

返回**虚拟全屏**的 `(宽, 高)`。多显示器时是所有屏幕合并后的尺寸。

```python
w, h = sc.all_screen_size  # e.g. (3840, 1080) 双屏
```

#### `monitors -> list[dict]`

返回所有显示器的详细信息列表。

- 索引 `0`: 虚拟全屏 (所有屏幕合并)
- 索引 `1`: 主显示器
- 索引 `2+`: 其他显示器

每个 dict 包含: `left`, `top`, `width`, `height`

---

### 方法

#### `capture(...) -> Image.Image`

截取屏幕内容，返回 PIL Image 对象。

```python
capture(
    monitor: int = 1,
    region: dict | None = None,
    delay: float = 0.0,
) -> Image.Image
```

| 参数 | 类型 | 默认 | 说明 |
|------|------|------|------|
| `monitor` | `int` | `1` | 显示器编号。`0`=所有屏幕合并, `1`=主显示器 |
| `region` | `dict \| None` | `None` | 自定义截取区域，格式: `{"left": x, "top": y, "width": w, "height": h}`。设置后 `monitor` 被忽略 |
| `delay` | `float` | `0.0` | 截图前等待的秒数 |

---

#### `capture_to_file(...) -> Path`

截图并保存为图片文件。

```python
capture_to_file(
    filepath: str | Path = "screenshot.png",
    monitor: int = 1,
    region: dict | None = None,
    delay: float = 0.0,
) -> Path
```

| 参数 | 类型 | 默认 | 说明 |
|------|------|------|------|
| `filepath` | `str \| Path` | `"screenshot.png"` | 输出文件路径，格式由扩展名决定 (`.png`, `.jpg` 等) |
| 其他参数 | — | — | 同 `capture()` |

返回实际保存的 `Path` 对象。

---

#### `capture_to_base64(...) -> str`

截图并返回 base64 编码的字符串，适合直接嵌入 API 请求。

```python
capture_to_base64(
    monitor: int = 1,
    region: dict | None = None,
    delay: float = 0.0,
    quality: int = 85,
    fmt: str = "JPEG",
    step: int = 0,
) -> str
```

| 参数 | 类型 | 默认 | 说明 |
|------|------|------|------|
| `quality` | `int` | `85` | JPEG 压缩质量 (1-100)，仅 `fmt="JPEG"` 时生效 |
| `fmt` | `str` | `"JPEG"` | 编码格式: `"JPEG"` 或 `"PNG"` |
| `step` | `int` | `0` | 步骤编号，用于 `save_dir` 自动保存时的文件命名 (`step_000.jpg`) |
| 其他参数 | — | — | 同 `capture()` |

**Tips**: JPEG 体积小速度快，适合发送给 API；PNG 无损但体积大。

---

#### `close()`

释放 mss 资源。使用 `with` 语句时自动调用。

---

## CLI 命令

脚本可直接作为命令行工具运行:

```bash
python scripts/screenshot.py <command> [options]
```

### `info`

输出所有显示器信息（JSON 格式）。

```bash
python scripts/screenshot.py info
```

输出示例:

```json
{
  "monitors": [
    {"left": 0, "top": 0, "width": 3840, "height": 1080},
    {"left": 0, "top": 0, "width": 1920, "height": 1080},
    {"left": 1920, "top": 0, "width": 1920, "height": 1080}
  ],
  "primary_size": [1920, 1080],
  "virtual_size": [3840, 1080]
}
```

### `capture`

截图并保存到文件。

```bash
python scripts/screenshot.py capture [options]
```

| 选项 | 默认 | 说明 |
|------|------|------|
| `-o, --output` | `screenshot.png` | 输出文件路径 |
| `-m, --monitor` | `1` | 显示器编号 |
| `-d, --delay` | `0.0` | 截图前延迟(秒) |
| `--region` | — | JSON 格式的区域: `'{"left":0,"top":0,"width":800,"height":600}'` |

### `base64`

截图并输出 base64 字符串到 stdout。

```bash
python scripts/screenshot.py base64 [options]
```

| 选项 | 默认 | 说明 |
|------|------|------|
| `-m, --monitor` | `1` | 显示器编号 |
| `-d, --delay` | `0.0` | 截图前延迟(秒) |
| `-q, --quality` | `85` | JPEG 质量 |
| `-f, --format` | `JPEG` | 输出格式: `JPEG` 或 `PNG` |

---

## 性能说明

- mss 使用操作系统原生 API 截图，比 Pillow 的 `ImageGrab` 快 **2-5 倍**
- 典型截图耗时: 1920×1080 约 **15-30ms**
- JPEG base64 输出大小: 约 **100-300KB** (quality=85)
- PNG base64 输出大小: 约 **1-3MB**


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sunrddd-a11y",
  "slug": "screenshot-skill",
  "displayName": "Screenshot Skill",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771680721354,
    "commit": "https://github.com/openclaw/skills/commit/b596c05a3067b374e2941c6515f8d2100fc619e2"
  },
  "history": []
}
```

### scripts/screenshot.py

```python
"""高性能屏幕截图工具 — 基于 mss + Pillow

功能:
  - 全屏截图 / 指定区域截图 / 指定显示器截图
  - 输出格式: PIL Image / PNG 文件 / base64 字符串(JPEG)
  - 自动获取屏幕分辨率信息

依赖: pip install mss pillow  (或 uv add mss pillow)
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import sys
import time
from pathlib import Path
from typing import Optional

import mss
from PIL import Image


class ScreenCapture:
    """使用 mss 进行高性能屏幕截图"""

    def __init__(self, save_dir: str | None = None):
        self._sct = mss.mss()
        self._save_dir: Path | None = None
        if save_dir:
            self._save_dir = Path(save_dir)
            self._save_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # 屏幕信息
    # ------------------------------------------------------------------

    @property
    def monitors(self) -> list[dict]:
        """返回所有显示器信息列表。索引 0 是虚拟全屏, 1 开始是物理显示器"""
        return self._sct.monitors

    @property
    def screen_size(self) -> tuple[int, int]:
        """返回主显示器的 (宽, 高)"""
        mon = self._sct.monitors[1]
        return mon["width"], mon["height"]

    @property
    def all_screen_size(self) -> tuple[int, int]:
        """返回虚拟全屏的 (宽, 高) (多显示器合并)"""
        mon = self._sct.monitors[0]
        return mon["width"], mon["height"]

    # ------------------------------------------------------------------
    # 截图核心
    # ------------------------------------------------------------------

    def capture(
        self,
        monitor: int = 1,
        region: Optional[dict] = None,
        delay: float = 0.0,
    ) -> Image.Image:
        """截取屏幕并返回 PIL Image。

        Args:
            monitor: 显示器编号, 1=主显示器, 0=全部合并
            region: 自定义区域 {"left": x, "top": y, "width": w, "height": h}
            delay: 截图前等待秒数
        """
        if delay > 0:
            time.sleep(delay)
        area = region if region else self._sct.monitors[monitor]
        raw = self._sct.grab(area)
        return Image.frombytes("RGB", raw.size, raw.bgra, "raw", "BGRX")

    def capture_to_file(
        self,
        filepath: str | Path = "screenshot.png",
        monitor: int = 1,
        region: Optional[dict] = None,
        delay: float = 0.0,
    ) -> Path:
        """截图并保存为文件, 返回文件路径"""
        img = self.capture(monitor=monitor, region=region, delay=delay)
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        img.save(str(filepath))
        return filepath

    def capture_to_base64(
        self,
        monitor: int = 1,
        region: Optional[dict] = None,
        delay: float = 0.0,
        quality: int = 85,
        fmt: str = "JPEG",
        step: int = 0,
    ) -> str:
        """截图并返回 base64 编码字符串, 适合发送给 API。

        Args:
            monitor: 显示器编号
            region: 自定义区域
            delay: 截图前等待秒数
            quality: JPEG 压缩质量 (1-100)
            fmt: 图片格式, "JPEG" 或 "PNG"
            step: 步骤编号, 用于自动保存文件命名
        """
        img = self.capture(monitor=monitor, region=region, delay=delay)

        if self._save_dir is not None:
            ext = "jpg" if fmt.upper() == "JPEG" else "png"
            save_path = self._save_dir / f"step_{step:03d}.{ext}"
            img.save(str(save_path))

        buf = io.BytesIO()
        save_kwargs = {"format": fmt}
        if fmt.upper() == "JPEG":
            save_kwargs["quality"] = quality
        img.save(buf, **save_kwargs)
        return base64.b64encode(buf.getvalue()).decode("utf-8")

    def close(self):
        self._sct.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()


# ------------------------------------------------------------------
# CLI 入口
# ------------------------------------------------------------------

_REGION_KEYS = {"left", "top", "width", "height"}


def _parse_region(raw: str) -> dict:
    """解析并验证 --region 参数，只允许包含 left/top/width/height 四个整数键。"""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise SystemExit(f"--region JSON 解析失败: {e}")

    if not isinstance(data, dict):
        raise SystemExit(f"--region 必须是 JSON 对象, 收到: {type(data).__name__}")

    if set(data.keys()) != _REGION_KEYS:
        missing = _REGION_KEYS - set(data.keys())
        extra = set(data.keys()) - _REGION_KEYS
        parts = []
        if missing:
            parts.append(f"缺少: {missing}")
        if extra:
            parts.append(f"多余: {extra}")
        raise SystemExit(f"--region 必须恰好包含 {_REGION_KEYS}。{'; '.join(parts)}")

    for key in _REGION_KEYS:
        if not isinstance(data[key], int):
            raise SystemExit(f"--region 中 '{key}' 必须是整数, 收到: {data[key]!r}")
        if data[key] < 0:
            raise SystemExit(f"--region 中 '{key}' 不能为负数, 收到: {data[key]}")

    if data["width"] == 0 or data["height"] == 0:
        raise SystemExit("--region 中 width 和 height 必须大于 0")

    return data


def main():
    parser = argparse.ArgumentParser(description="Screen capture tool")
    sub = parser.add_subparsers(dest="command", required=True)

    # ---- info ----
    sub.add_parser("info", help="Print monitor information as JSON")

    # ---- capture ----
    cap = sub.add_parser("capture", help="Take a screenshot")
    cap.add_argument("-o", "--output", default="screenshot.png", help="Output file path")
    cap.add_argument("-m", "--monitor", type=int, default=1, help="Monitor index (0=all, 1=primary)")
    cap.add_argument("-d", "--delay", type=float, default=0.0, help="Delay before capture (seconds)")
    cap.add_argument("--region", type=str, default=None,
                     help='Region as JSON: {"left":0,"top":0,"width":800,"height":600}')

    # ---- base64 ----
    b64 = sub.add_parser("base64", help="Capture and output base64 string")
    b64.add_argument("-m", "--monitor", type=int, default=1)
    b64.add_argument("-d", "--delay", type=float, default=0.0)
    b64.add_argument("-q", "--quality", type=int, default=85)
    b64.add_argument("-f", "--format", choices=["JPEG", "PNG"], default="JPEG")

    args = parser.parse_args()

    with ScreenCapture() as sc:
        if args.command == "info":
            info = {
                "monitors": sc.monitors,
                "primary_size": list(sc.screen_size),
                "virtual_size": list(sc.all_screen_size),
            }
            print(json.dumps(info, indent=2))

        elif args.command == "capture":
            region = _parse_region(args.region) if args.region else None
            path = sc.capture_to_file(
                filepath=args.output, monitor=args.monitor,
                region=region, delay=args.delay,
            )
            print(f"Saved: {path} ({path.stat().st_size} bytes)")

        elif args.command == "base64":
            b64_str = sc.capture_to_base64(
                monitor=args.monitor, delay=args.delay,
                quality=args.quality, fmt=args.format,
            )
            print(b64_str)


if __name__ == "__main__":
    main()
```

