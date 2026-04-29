# Abby Browser Skill

_基于 OpenClaw 内置浏览器工具封装_

---

## 解决的问题

让爸爸可以用自然语言控制浏览器，不需要记住复杂命令。

---

## 核心功能

| 功能 | 命令 | 示例 |
|------|------|------|
| 打开网页 | `open` | 打开 Google |
| 截图 | `screenshot` | 截取当前页面 |
| 点击 | `click` | 点击按钮 |
| 输入 | `type` | 输入文字 |
| 填表单 | `fill` | 填写表单 |
| 提取数据 | `snapshot` | 获取页面内容 |
| 等待 | `wait` | 等待加载 |
| 滚动 | `scroll` | 滚动页面 |

---

## 使用方法

### 在对话中

```
爸爸：帮我打开 Google
Abby：好的爸爸！让我打开 Google...
[执行 openclaw browser open https://google.com]
✅ 已打开 Google

爸爸：帮我截图
Abby：好的，截个图...
[执行 openclaw browser screenshot]
📸 截图已保存

爸爸：帮我点击登录按钮
Abby：好的...
[执行 openclaw browser click 12]
✅ 已点击
```

### 常用命令

```bash
# 打开网页
openclaw browser open https://example.com

# 截图
openclaw browser screenshot
openclaw browser screenshot --full-page

# 点击元素 (需要先 snapshot 获取 ref)
openclaw browser click 12
openclaw browser click 12 --double

# 输入文字
openclaw browser type 12 "hello world"

# 填写表单
openclaw browser fill --fields '[{"ref":"1","value":"xxx"}]'

# 获取页面快照
openclaw browser snapshot
openclaw browser snapshot --format aria

# 等待
openclaw browser wait --text "Done"
openclaw browser wait --selector ".content"

# 滚动
openclaw browser evaluate --fn 'window.scrollTo(0, document.body.scrollHeight)'
```

---

## 封装脚本

### scripts/open.py

打开网页的封装脚本。

### scripts/screenshot.py

截图的封装脚本。

### scripts/click.py

点击元素的封装脚本。

### scripts/form.py

表单填写的封装脚本。

### scripts/extract.py

数据提取的封装脚本。

---

## 重要概念

### 1. Element Reference (ref)

每次执行 `snapshot` 后，元素会有一个编号 (ref)：
```
<button ref="12">登录</button>
<input ref="23" />
```

点击 ref=12：`openclaw browser click 12`

### 2. Snapshot 格式

- `--format ai` (默认) - AI 理解
- `--format aria` - 辅助功能树

### 3. 等待加载

操作前最好等待：
```bash
openclaw browser wait --text "加载完成"
```

---

## 安全考虑

- ❌ 不自动执行危险操作
- ✅ 执行前确认
- ✅ 记录操作日志
- ✅ 异常处理

---

## 依赖

- OpenClaw browser 工具
- Chrome/Chromium 浏览器

---

## 相关文档

- [OpenClaw Browser Docs](https://docs.openclaw.ai/cli/browser)

---

_创建于 2026-02-15_

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "earnabitmore365",
  "slug": "abby-browser",
  "displayName": "Abby Browser",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771666747880,
    "commit": "https://github.com/openclaw/skills/commit/f68f2199ef521501dde8ae60d95ff2061e26144c"
  },
  "history": []
}
```

### scripts/__init__.py

```python
#!/usr/bin/env python3
"""
Abby Browser Scripts

浏览器操作封装脚本
"""

from .open import open_url
from .screenshot import screenshot
from .click import click
from .form import fill, type_text
from .extract import snapshot, extract_text

__all__ = [
    'open_url',
    'screenshot',
    'click',
    'fill',
    'type_text',
    'snapshot',
    'extract_text',
]
```

### scripts/click.py

```python
#!/usr/bin/env python3
"""
Abby Browser - 点击元素

封装 openclaw browser click 命令
"""

import subprocess
import sys


def click(ref: str, double: bool = False) -> dict:
    """
    点击元素
    
    Args:
        ref: 元素引用编号
        double: 是否双击
    
    Returns:
        dict: 结果 {'success': bool, 'message': str}
    """
    cmd = ['openclaw', 'browser', 'click', ref]
    
    if double:
        cmd.append('--double')
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            action = '双击' if double else '点击'
            return {
                'success': True,
                'message': f'✅ 已{action}元素 {ref}'
            }
        else:
            return {
                'success': False,
                'message': f'点击失败: {result.stderr}'
            }
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'message': '点击超时'
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}'
        }


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python click.py <ref> [--double]")
        sys.exit(1)
    
    ref = sys.argv[1]
    double = '--double' in sys.argv
    
    result = click(ref, double=double)
    
    if result['success']:
        print(f"✅ {result['message']}")
    else:
        print(f"❌ {result['message']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/extract.py

```python
#!/usr/bin/env python3
"""
Abby Browser - 数据提取

封装 openclaw browser snapshot 命令
"""

import subprocess
import sys
import json


def snapshot(format: str = 'ai', limit: int = 200) -> dict:
    """
    获取页面快照
    
    Args:
        format: 格式 ('ai' 或 'aria')
        limit: 最大字符数
    
    Returns:
        dict: 结果 {'success': bool, 'message': str, 'content': str}
    """
    cmd = ['openclaw', 'browser', 'snapshot']
    
    if format == 'aria':
        cmd.append('--format')
        cmd.append('aria')
    
    if limit:
        cmd.append('--limit')
        cmd.append(str(limit))
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'message': '✅ 页面快照已获取',
                'content': result.stdout
            }
        else:
            return {
                'success': False,
                'message': f'获取失败: {result.stderr}',
                'content': None
            }
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'message': '获取超时',
            'content': None
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}',
            'content': None
        }


def extract_text(selector: str = None) -> dict:
    """
    提取文本内容
    
    Args:
        selector: CSS 选择器
    
    Returns:
        dict: 结果
    """
    if selector:
        # 使用 evaluate 执行 JavaScript
        js = f'document.querySelector("{selector}").innerText'
        cmd = ['openclaw', 'browser', 'evaluate', '--fn', js]
    else:
        # 获取整个页面的文本
        cmd = ['openclaw', 'browser', 'evaluate', '--fn', 'document.body.innerText']
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'message': '✅ 文本已提取',
                'content': result.stdout.strip()
            }
        else:
            return {
                'success': False,
                'message': f'提取失败: {result.stderr}',
                'content': None
            }
    
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}',
            'content': None
        }


def main():
    """命令行入口"""
    action = sys.argv[1] if len(sys.argv) > 1 else 'snapshot'
    
    if action == 'snapshot':
        result = snapshot()
    elif action == 'text':
        selector = sys.argv[2] if len(sys.argv) > 2 else None
        result = extract_text(selector)
    else:
        print(f"未知操作: {action}")
        sys.exit(1)
    
    if result['success']:
        print(f"✅ {result['message']}")
        if result.get('content'):
            print(f"\n{result['content'][:500]}...")
    else:
        print(f"❌ {result['message']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/form.py

```python
#!/usr/bin/env python3
"""
Abby Browser - 表单填写

封装 openclaw browser fill 命令
"""

import subprocess
import sys
import json


def fill(fields: list, submit: bool = False) -> dict:
    """
    填写表单
    
    Args:
        fields: 字段列表 [{'ref': '1', 'value': 'xxx'}, ...]
        submit: 是否提交
    
    Returns:
        dict: 结果 {'success': bool, 'message': str}
    """
    # 构建字段 JSON
    fields_json = json.dumps(fields)
    
    cmd = ['openclaw', 'browser', 'fill', '--fields', fields_json]
    
    if submit:
        cmd.append('--submit')
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'message': f'✅ 已填写 {len(fields)} 个字段'
            }
        else:
            return {
                'success': False,
                'message': f'填写失败: {result.stderr}'
            }
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'message': '填写超时'
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}'
        }


def type_text(ref: str, text: str, submit: bool = False) -> dict:
    """
    输入文字
    
    Args:
        ref: 元素引用编号
        text: 要输入的文字
        submit: 是否提交
    
    Returns:
        dict: 结果 {'success': bool, 'message': str}
    """
    cmd = ['openclaw', 'browser', 'type', ref, text]
    
    if submit:
        cmd.append('--submit')
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'message': f'✅ 已输入: {text}'
            }
        else:
            return {
                'success': False,
                'message': f'输入失败: {result.stderr}'
            }
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'message': '输入超时'
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}'
        }


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法:")
        print("  python form.py fill '<json>'")
        print("  python form.py type <ref> <text>")
        sys.exit(1)
    
    action = sys.argv[1]
    
    if action == 'fill':
        if len(sys.argv) < 3:
            print("用法: python form.py fill '<json>'")
            sys.exit(1)
        
        fields = json.loads(sys.argv[2])
        result = fill(fields)
    
    elif action == 'type':
        if len(sys.argv) < 4:
            print("用法: python form.py type <ref> <text>")
            sys.exit(1)
        
        ref = sys.argv[2]
        text = sys.argv[3]
        result = type_text(ref, text)
    
    else:
        print(f"未知操作: {action}")
        sys.exit(1)
    
    if result['success']:
        print(f"✅ {result['message']}")
    else:
        print(f"❌ {result['message']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/open.py

```python
#!/usr/bin/env python3
"""
Abby Browser - 打开网页

封装 openclaw browser open 命令
"""

import subprocess
import sys
from typing import Optional


def open_url(url: str, new_tab: bool = True) -> dict:
    """
    打开网页
    
    Args:
        url: 网页URL
        new_tab: 是否在新标签页打开
    
    Returns:
        dict: 结果 {'success': bool, 'message': str}
    """
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    cmd = ['openclaw', 'browser']
    
    if new_tab:
        cmd.append('open')
    else:
        cmd.append('navigate')
    
    cmd.append(url)
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            return {
                'success': True,
                'message': f'已打开: {url}',
                'url': url
            }
        else:
            return {
                'success': False,
                'message': f'打开失败: {result.stderr}',
                'url': url
            }
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'message': '打开超时',
            'url': url
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}',
            'url': url
        }


def main():
    """命令行入口"""
    if len(sys.argv) < 2:
        print("用法: python open.py <URL>")
        sys.exit(1)
    
    url = sys.argv[1]
    result = open_url(url)
    
    if result['success']:
        print(f"✅ {result['message']}")
    else:
        print(f"❌ {result['message']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/screenshot.py

```python
#!/usr/bin/env python3
"""
Abby Browser - 截图

封装 openclaw browser screenshot 命令
"""

import subprocess
import sys
import os
from datetime import datetime
from pathlib import Path


def screenshot(full_page: bool = False, output_dir: str = None) -> dict:
    """
    截图
    
    Args:
        full_page: 是否截取整个页面
        output_dir: 输出目录
    
    Returns:
        dict: 结果 {'success': bool, 'message': str, 'path': str}
    """
    if output_dir is None:
        output_dir = os.path.expanduser('~/Downloads')
    
    # 生成文件名
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'abby_screenshot_{timestamp}.png'
    filepath = os.path.join(output_dir, filename)
    
    cmd = ['openclaw', 'browser', 'screenshot']
    
    if full_page:
        cmd.append('--full-page')
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            # 提取文件路径
            output = result.stdout.strip()
            if 'MEDIA:' in output:
                path = output.split('MEDIA:')[1].strip()
                return {
                    'success': True,
                    'message': f'📸 截图已保存',
                    'path': path
                }
            else:
                return {
                    'success': True,
                    'message': f'📸 截图完成',
                    'path': output
                }
        else:
            return {
                'success': False,
                'message': f'截图失败: {result.stderr}',
                'path': None
            }
    
    except subprocess.TimeoutExpired:
        return {
            'success': False,
            'message': '截图超时',
            'path': None
        }
    except Exception as e:
        return {
            'success': False,
            'message': f'错误: {str(e)}',
            'path': None
        }


def main():
    """命令行入口"""
    full_page = '--full-page' in sys.argv
    
    result = screenshot(full_page=full_page)
    
    if result['success']:
        print(f"✅ {result['message']}")
        if result['path']:
            print(f"   路径: {result['path']}")
    else:
        print(f"❌ {result['message']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
```

