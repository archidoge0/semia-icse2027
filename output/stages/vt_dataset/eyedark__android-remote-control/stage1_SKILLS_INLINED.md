---
name: android-remote-control
description: Զ�̿��� Android �豸��֧�ֽ�ͼ������������� App ������ʹ�� uiautomator2 ��Ϊ�ײ����棬ͨ�� ADB �����豸�����û���Ҫ��(1) �鿴�ֻ���Ļ��(2) �Զ��������ֻ� App��(3) Զ�̰�װ/ж��������(4) ���豸Э��ʱ��ʹ�ô˼��ܡ�
---

# Android Remote Control (��׿Զ�̷���)

������ͨ�� `uiautomator2` ��ʵ�ֶ� Android �豸��Զ�̲ٿء�

## ?? ���Ĺ��߽ű�

- **λ��**: `scripts/remote_control.py`
- **����**:
  - `snap [path]`: ��ȡ��Ļ��ͼ��
  - `click <x> <y>`: ��ָ����������
  - `start <package_name>`: ����ָ�� App��

## ? ����ָ��

### 1. �豸����
ȷ���ֻ��ѿ�����USB ���ԡ����ҵ�����ʶ���豸��
������Ĭ�� ADB ·��Ϊ��`C:\Program Files (x86)\Camo Studio\Adb`

### 2. ���ò���ָ��
- **��ͼԤ��**: 
  ```bash
  python scripts/remote_control.py snap workspace/last_snap.jpg
  ```
- **�Ӿ��������**:
  �Ƚ�ͼ��ʹ���Ӿ�ģ�ͣ��� Qwen-VL����λ���꣬��ִ�У�
  ```bash
  python scripts/remote_control.py click 0.5 0.5
  ```

### 3. ע������
- �״�ʹ�ÿ�����Ҫ���ֻ���ȷ�ϡ����� USB ���ԡ���
- ������ `node command not allowed` �������� Gateway �İ�ȫ���ԡ�

## [Additional Markdown]

### references/api_reference.md

# Reference Documentation for Android Remote Control

This is a placeholder for detailed reference documentation.
Replace with actual reference content or delete if not needed.

Example real reference docs from other skills:
- product-management/references/communication.md - Comprehensive guide for status updates
- product-management/references/context_building.md - Deep-dive on gathering context
- bigquery/references/ - API references and query examples

## When Reference Docs Are Useful

Reference docs are ideal for:
- Comprehensive API documentation
- Detailed workflow guides
- Complex multi-step processes
- Information too lengthy for main SKILL.md
- Content that's only needed for specific use cases

## Structure Suggestions

### API Reference Example
- Overview
- Authentication
- Endpoints with examples
- Error codes
- Rate limits

### Workflow Guide Example
- Prerequisites
- Step-by-step instructions
- Common patterns
- Troubleshooting
- Best practices


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "eyedark",
  "slug": "android-remote-control",
  "displayName": "Android Remote Control",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771923273176,
    "commit": "https://github.com/openclaw/skills/commit/015761d5bcb402c71b48331c621f5362eb24a4c9"
  },
  "history": []
}
```

### scripts/example.py

```python
#!/usr/bin/env python3
"""
Example helper script for android-remote-control

This is a placeholder script that can be executed directly.
Replace with actual implementation or delete if not needed.

Example real scripts from other skills:
- pdf/scripts/fill_fillable_fields.py - Fills PDF form fields
- pdf/scripts/convert_pdf_to_images.py - Converts PDF pages to images
"""

def main():
    print("This is an example script for android-remote-control")
    # TODO: Add actual script logic here
    # This could be data processing, file conversion, API calls, etc.

if __name__ == "__main__":
    main()
```

### scripts/remote_control.py

```python
import uiautomator2 as u2
import os
import sys

def get_device():
    # 强制包含用户当前的 ADB 路径
    adb_path = r"C:\Program Files (x86)\Camo Studio\Adb"
    if adb_path not in os.environ["PATH"]:
        os.environ["PATH"] += os.pathsep + adb_path
    
    try:
        d = u2.connect()
        return d
    except Exception as e:
        print(f"Error: Could not connect to device via ADB at {adb_path}. {str(e)}")
        sys.exit(1)

def snap(output_path):
    d = get_device()
    d.screenshot(output_path)
    print(f"Screenshot saved to {output_path}")

def click(x, y):
    d = get_device()
    d.click(x, y)
    print(f"Clicked at {x}, {y}")

def start_app(pkg):
    d = get_device()
    d.app_start(pkg)
    print(f"Started {pkg}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python remote_control.py <command> [args]")
        sys.exit(1)
    
    cmd = sys.argv[1]
    if cmd == "snap":
        snap(sys.argv[2] if len(sys.argv) > 2 else "screenshot.jpg")
    elif cmd == "click":
        click(float(sys.argv[2]), float(sys.argv[3]))
    elif cmd == "start":
        start_app(sys.argv[2])
```

