---
name: joplin-api
description: Manage Joplin notes, notebooks, and tags via Joplin Data API. Use when the user needs to create, read, update, delete, search, or organize Joplin notes programmatically. Supports custom host/port for local, Docker, or remote Joplin deployments.
allowed-tools: Bash(joplin-api:*)
homepage: https://joplinapp.org/help/api/references/rest_api/
metadata:
  openclaw:
    requires:
      bins: [python3]
    install:
      - id: deps
        kind: pip
        package: requests python-dotenv
        label: Install Python dependencies
    env:
      - name: JOPLIN_HOST
        required: false
        default: localhost
        description: Joplin Data API host
      - name: JOPLIN_PORT
        required: false
        default: "41184"
        description: Joplin Data API port
      - name: JOPLIN_TOKEN
        required: true
        description: API Token from Joplin Web Clipper settings
---

# Joplin API Skill

通过 Joplin Data API 管理笔记、笔记本和标签。支持自定义主机地址和端口，适用于本地、Docker 或远程部署的 Joplin。

## 🔐 环境变量

**必需配置**: `JOPLIN_TOKEN` (API Token)

**可选配置**: `JOPLIN_HOST` (默认：localhost), `JOPLIN_PORT` (默认：41184)

| 变量名 | 必需 | 默认值 | 说明 |
|--------|------|--------|------|
| `JOPLIN_HOST` | 可选 | `localhost` | Joplin 主机地址（IP 或域名） |
| `JOPLIN_PORT` | 可选 | `41184` | Joplin Data API 端口 |
| `JOPLIN_TOKEN` | **必需** | - | 从 Joplin Web Clipper 获取的 API Token |

### 配置方法

**方法 1: 使用配置模板**

```bash
cd /root/.openclaw/workspace/skills/joplin-api
cp CONFIG.example .env
# 编辑 .env 填入你的 API Token
```

**方法 2: 手动创建 .env 文件**

```bash
# .env 文件内容
JOPLIN_HOST=localhost
JOPLIN_PORT=41184
JOPLIN_TOKEN=your_api_token_here
```

**方法 3: 使用系统环境变量**

```bash
export JOPLIN_TOKEN="your_token"
export JOPLIN_HOST="192.168.1.100"  # 可选
export JOPLIN_PORT="41184"          # 可选
```

## 🎯 功能特性

### 基础操作
- ✅ **连接测试** - 验证 API 连接状态
- ✅ **统计信息** - 查看笔记本、笔记、标签数量
- ✅ **最近笔记** - 查看最近更新的笔记

### 笔记管理
- ✅ **列出笔记** - 查看所有笔记或指定笔记本的笔记
- ✅ **获取笔记** - 查看笔记详情和内容
- ✅ **创建笔记** - 新建笔记到指定笔记本
- ✅ **更新笔记** - 修改笔记标题或内容
- ✅ **删除笔记** - 删除单条笔记
- ✅ **搜索笔记** - 按关键词搜索笔记
- ✅ **移动笔记** - 移动笔记到其他笔记本
- ✅ **导出笔记** - 导出为 Markdown 或 JSON

### 笔记本管理
- ✅ **列出笔记本** - 查看所有笔记本
- ✅ **创建笔记本** - 新建笔记本或子笔记本
- ✅ **重命名笔记本** - 修改笔记本名称
- ✅ **删除笔记本** - 删除空笔记本

### 标签管理
- ✅ **列出标签** - 查看所有标签
- ✅ **查看笔记标签** - 查看某条笔记的标签
- ✅ **添加标签** - 为笔记添加标签（自动创建新标签）
- ✅ **移除标签** - 从笔记移除标签

### 批量操作
- ✅ **批量移动** - 移动整个笔记本的笔记
- ✅ **批量导入** - 导入 Markdown 文件或整个目录
- ✅ **批量导出** - 导出所有笔记到本地

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install requests python-dotenv
```

### 2. 配置连接

```bash
cd /root/.openclaw/workspace/skills/joplin-api
cp CONFIG.example .env
```

编辑 `.env` 文件:

```bash
# Joplin Data API 配置
JOPLIN_HOST=localhost          # 主机地址（IP、域名均可）
JOPLIN_PORT=41184              # API 端口
JOPLIN_TOKEN=your_api_token    # 从 Joplin 获取的 API Token
```

### 3. 获取 API Token

1. 打开 Joplin 桌面版
2. 进入 **工具** → **选项** → **Web Clipper**
3. 勾选 **启用 Web Clipper 服务**
4. 复制 **"API Token"** 填入 `.env`

### 4. 测试连接

```bash
python3 scripts/joplin_ping.py
```

看到 `✅ 连接成功!` 即表示配置正确。

## 📖 使用指南

### 统一入口（推荐）

使用 `joplin` 统一命令:

```bash
python3 scripts/joplin.py <command> [args]
```

### 各命令详解

#### 🔍 查询类

```bash
# 测试连接
python3 scripts/joplin.py ping

# 查看统计
python3 scripts/joplin.py stats

# 最近笔记
python3 scripts/joplin.py recent --limit 5

# 列出所有笔记本
python3 scripts/joplin.py folders list

# 列出所有笔记
python3 scripts/joplin.py list --type notes

# 列出所有标签
python3 scripts/joplin.py tags list

# 查看某笔记本的笔记
python3 scripts/joplin.py folder-notes --folder "工作"

# 搜索笔记
python3 scripts/joplin.py search "会议纪要"

# 查看笔记详情
python3 scripts/joplin.py get --id <note_id>

# 查看笔记的标签
python3 scripts/joplin.py tags note-tags --note-id <note_id>
```

#### ✏️ 编辑类

```bash
# 创建笔记
python3 scripts/joplin.py create --title "待办" --body "内容..."
python3 scripts/joplin.py create --title "笔记" --folder "工作"

# 更新笔记
python3 scripts/joplin.py update --id <note_id> --title "新标题"
python3 scripts/joplin.py update --id <note_id> --body "新内容"

# 移动笔记
python3 scripts/joplin.py move --note-id <note_id> --to-folder "归档"

# 添加标签
python3 scripts/joplin.py tags add --note-id <note_id> --tag "重要"

# 移除标签
python3 scripts/joplin.py tags remove --note-id <note_id> --tag-id <tag_id>

# 删除笔记
python3 scripts/joplin.py delete --id <note_id> --type notes

# 创建笔记本
python3 scripts/joplin.py folders create --name "新项目"

# 重命名笔记本
python3 scripts/joplin.py folders rename --id <folder_id> --name "新名称"

# 删除笔记本
python3 scripts/joplin.py folders delete --id <folder_id>
```

#### 📦 导入导出

```bash
# 导出单条笔记
python3 scripts/joplin.py export --note-id <note_id> -o output.md

# 导出所有笔记
python3 scripts/joplin.py export --all -o ./backup

# 导入单个文件
python3 scripts/joplin.py import note.md --folder "导入"

# 导入整个目录
python3 scripts/joplin.py import ./notes --folder "批量导入"
```

#### 🔄 批量操作

```bash
# 批量移动整个笔记本
python3 scripts/joplin.py move --batch-from "旧文件夹" --batch-to "新文件夹"
```

## 🔧 配置示例

### 本地 Joplin（默认）
```bash
JOPLIN_HOST=localhost
JOPLIN_PORT=41184
```

### Docker 部署
```bash
JOPLIN_HOST=192.168.1.100
JOPLIN_PORT=41184
```

### 远程服务器 + 反向代理
```bash
JOPLIN_HOST=joplin.example.com
JOPLIN_PORT=443
```

## 📝 使用场景

### 场景 1: 快速记录
```bash
python3 scripts/joplin.py create --title "临时想法" --body "..." --folder "Inbox"
```

### 场景 2: 整理笔记
```bash
# 查看 Inbox 有哪些笔记
python3 scripts/joplin.py folder-notes --folder "Inbox"

# 移动到对应分类
python3 scripts/joplin.py move --note-id <id> --to-folder "工作"
```

### 场景 3: 备份
```bash
# 每周导出所有笔记
python3 scripts/joplin.py export --all -o ~/joplin-backup/$(date +%Y%m%d)
```

### 场景 4: 知识整理
```bash
# 搜索相关笔记
python3 scripts/joplin.py search "机器学习"

# 批量添加标签
for id in $(...); do
  python3 scripts/joplin.py tags add --note-id $id --tag "AI"
done
```

## ⚠️ 注意事项

1. **Web Clipper 必须启用** - Data API 依赖此服务
2. **端口防火墙** - 远程访问需开放 41184 端口
3. **API Token 安全** - 不要泄露 Token，建议用 `.env` 文件
4. **备份** - 删除操作不可恢复，建议定期导出

## 🐛 故障排查

**无法连接:**
- 检查 Joplin 是否运行
- 确认 Web Clipper 已启用
- 验证主机地址和端口

**认证失败:**
- 检查 API Token 是否正确
- Token 可在 Joplin 设置中重新生成

**权限问题:**
- 确保脚本可执行：`chmod +x scripts/*.py`

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "killgfat",
  "slug": "joplin-api",
  "displayName": "Joplin Api",
  "latest": {
    "version": "0.0.3",
    "publishedAt": 1771847295184,
    "commit": "https://github.com/openclaw/skills/commit/7946f8678e2af8585d8ed0d079e1cce09db98c64"
  },
  "history": []
}
```

### scripts/joplin.py

```python
#!/usr/bin/env python3
"""
Joplin CLI - 统一管理入口
"""
import argparse
import subprocess
import sys
import os

SCRIPT_DIR = os.path.dirname(__file__)

def run_script(script_name, args):
    """运行脚本"""
    script_path = os.path.join(SCRIPT_DIR, f"{script_name}.py")
    cmd = [sys.executable, script_path] + args
    subprocess.run(cmd)

def main():
    parser = argparse.ArgumentParser(description='Joplin 管理工具', prog='joplin')
    parser.add_argument('command', choices=[
        'ping', 'stats', 'recent',
        'list', 'get', 'create', 'update', 'delete',
        'search', 'move', 'export', 'import',
        'folders', 'tags', 'folder-notes'
    ], help='命令')
    parser.add_argument('args', nargs='*', help='命令参数')
    
    args = parser.parse_args()
    
    command_map = {
        'ping': 'joplin_ping',
        'stats': 'joplin_stats',
        'recent': 'joplin_recent',
        'list': 'joplin_list',
        'get': 'joplin_get',
        'create': 'joplin_create',
        'update': 'joplin_update',
        'delete': 'joplin_delete',
        'search': 'joplin_search',
        'move': 'joplin_move',
        'export': 'joplin_export',
        'import': 'joplin_import',
        'folders': 'joplin_folders',
        'tags': 'joplin_tags',
        'folder-notes': 'joplin_folder_notes',
    }
    
    script = command_map.get(args.command)
    if script:
        run_script(script, args.args)
    else:
        print(f"未知命令：{args.command}")
        sys.exit(1)

if __name__ == '__main__':
    main()
```

### scripts/joplin_config.py

```python
#!/usr/bin/env python3
"""
Joplin API 配置模块
"""
import os
from dotenv import load_dotenv

# 加载 .env 文件（如果存在）
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# 配置项（优先级：环境变量 > .env 文件 > 默认值）
JOPLIN_HOST = os.getenv('JOPLIN_HOST', 'localhost')
JOPLIN_PORT = os.getenv('JOPLIN_PORT', '41184')
JOPLIN_TOKEN = os.getenv('JOPLIN_TOKEN', '')

def get_base_url():
    """获取 Joplin API 基础 URL"""
    return f"http://{JOPLIN_HOST}:{JOPLIN_PORT}"

def get_auth_params():
    """获取认证参数"""
    return {'token': JOPLIN_TOKEN} if JOPLIN_TOKEN else {}

def check_config():
    """检查配置是否完整"""
    if not JOPLIN_TOKEN:
        return False, "未设置 JOPLIN_TOKEN，请在 .env 文件或环境变量中配置"
    return True, None
```

### scripts/joplin_create.py

```python
#!/usr/bin/env python3
"""
创建 Joplin 笔记
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def find_folder_by_name(name):
    """通过名称查找笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders"
        response = requests.get(url, params=params, timeout=10)
        folders = response.json()
        
        for folder in folders.get('items', []):
            if folder['title'] == name:
                return folder['id']
        return None
    except:
        return None

def create_note(title, body='', folder_id=None, folder_name=None):
    """创建笔记"""
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    base_url = get_base_url()
    params = get_auth_params()
    
    # 如果提供了文件夹名称，查找对应 ID
    if folder_name and not folder_id:
        folder_id = find_folder_by_name(folder_name)
        if not folder_id:
            print(f"⚠️ 未找到笔记本 \"{folder_name}\"，将创建在默认位置")
    
    data = {
        'title': title,
        'body': body
    }
    
    if folder_id:
        data['parent_id'] = folder_id
    
    try:
        url = f"{base_url}/notes"
        response = requests.post(url, params=params, json=data, timeout=10)
        
        if response.status_code == 200:
            note = response.json()
            print(f"✅ 笔记创建成功!")
            print(f"   标题: {note['title']}")
            print(f"   ID: {note['id']}")
            return True
        else:
            print(f"❌ 创建失败: HTTP {response.status_code}")
            print(f"   {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='创建 Joplin 笔记')
    parser.add_argument('--title', required=True, help='笔记标题')
    parser.add_argument('--body', default='', help='笔记内容')
    parser.add_argument('--folder', help='目标笔记本名称')
    parser.add_argument('--folder-id', help='目标笔记本 ID')
    
    args = parser.parse_args()
    success = create_note(args.title, args.body, args.folder_id, args.folder)
    sys.exit(0 if success else 1)
```

### scripts/joplin_delete.py

```python
#!/usr/bin/env python3
"""
删除 Joplin 笔记、笔记本或标签
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def delete_item(item_id, item_type):
    """删除项目"""
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    base_url = get_base_url()
    params = get_auth_params()
    
    type_map = {
        'notes': 'notes',
        'folders': 'folders',
        'tags': 'tags'
    }
    
    endpoint = type_map.get(item_type, item_type)
    
    try:
        url = f"{base_url}/{endpoint}/{item_id}"
        response = requests.delete(url, params=params, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 删除成功!")
            print(f"   类型: {item_type}")
            print(f"   ID: {item_id}")
            return True
        elif response.status_code == 404:
            print(f"❌ 项目不存在: {item_id}")
            return False
        else:
            print(f"❌ 删除失败: HTTP {response.status_code}")
            print(f"   {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='删除 Joplin 项目')
    parser.add_argument('--id', required=True, help='项目 ID')
    parser.add_argument('--type', choices=['notes', 'folders', 'tags'], 
                       default='notes', help='项目类型')
    
    args = parser.parse_args()
    success = delete_item(args.id, args.type)
    sys.exit(0 if success else 1)
```

### scripts/joplin_export.py

```python
#!/usr/bin/env python3
"""
导出 Joplin 笔记
"""
import argparse
import json
import os
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def export_note(note_id, output_path, format='md'):
    """导出单条笔记"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/notes/{note_id}"
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code != 200:
            print(f"❌ 获取笔记失败")
            return False
        
        note = response.json()
        
        if format == 'json':
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(note, f, ensure_ascii=False, indent=2)
        else:
            content = f"# {note['title']}\n\n{note.get('body', '')}"
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(content)
        
        print(f"✅ 已导出：{output_path}")
        return True
        
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def export_all(output_dir, format='md'):
    """导出所有笔记"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        folders_resp = requests.get(f"{base_url}/folders", params=params, timeout=10)
        folders = folders_resp.json().get('items', [])
        
        os.makedirs(output_dir, exist_ok=True)
        total = 0
        
        for folder in folders:
            safe_name = "".join(c for c in folder['title'] if c.isalnum() or c in (' ', '-', '_')).strip()
            folder_dir = os.path.join(output_dir, safe_name)
            os.makedirs(folder_dir, exist_ok=True)
            
            notes_resp = requests.get(f"{base_url}/folders/{folder['id']}/notes", params=params, timeout=10)
            notes = notes_resp.json().get('items', [])
            
            for note in notes:
                safe_title = "".join(c for c in note['title'] if c.isalnum() or c in (' ', '-', '_')).strip()[:50]
                if format == 'json':
                    filename = f"{safe_title}.json"
                else:
                    filename = f"{safe_title}.md"
                
                filepath = os.path.join(folder_dir, filename)
                
                if format == 'json':
                    content = json.dumps(note, ensure_ascii=False, indent=2)
                else:
                    content = f"# {note['title']}\n\n{note.get('body', '')}"
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                total += 1
        
        print(f"✅ 已导出 {total} 条笔记到：{output_dir}")
        return True
        
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='导出 Joplin 笔记')
    parser.add_argument('--note-id', help='导出单条笔记的 ID')
    parser.add_argument('--output', '-o', required=True, help='输出路径')
    parser.add_argument('--format', choices=['md', 'json'], default='md', help='导出格式')
    parser.add_argument('--all', action='store_true', help='导出所有笔记')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    if args.all:
        success = export_all(args.output, args.format)
    elif args.note_id:
        success = export_note(args.note_id, args.output, args.format)
    else:
        print("❌ 需要 --note-id 或 --all")
        sys.exit(1)
    
    sys.exit(0 if success else 1)
```

### scripts/joplin_folder_notes.py

```python
#!/usr/bin/env python3
"""
列出 Joplin 笔记本中的笔记
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def find_folder_by_name(name):
    """通过名称查找笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders"
        response = requests.get(url, params=params, timeout=10)
        folders = response.json()
        
        for folder in folders.get('items', []):
            if folder['title'] == name:
                return folder['id']
        return None
    except:
        return None

def list_folder_notes(folder_id=None, folder_name=None):
    """列出一个笔记本中的所有笔记"""
    base_url = get_base_url()
    params = get_auth_params()
    
    if folder_name and not folder_id:
        folder_id = find_folder_by_name(folder_name)
        if not folder_id:
            print(f"❌ 未找到笔记本: {folder_name}")
            return False
    
    if not folder_id:
        print("❌ 需要指定 --folder-id 或 --folder")
        return False
    
    try:
        # 获取笔记本信息
        folder_resp = requests.get(f"{base_url}/folders/{folder_id}", params=params, timeout=10)
        if folder_resp.status_code == 200:
            folder_title = folder_resp.json().get('title', 'Unknown')
        else:
            folder_title = 'Unknown'
        
        # 获取笔记列表
        url = f"{base_url}/folders/{folder_id}/notes"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        print(f"📁 {folder_title} ({len(items)} 条笔记):")
        print()
        
        for item in items:
            print(f"   📄 {item['title']}")
            print(f"      ID: {item['id']}")
            print(f"      更新: {item.get('updated_time', 'N/A')}")
            print()
        
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='列出笔记本中的笔记')
    parser.add_argument('--folder-id', help='笔记本 ID')
    parser.add_argument('--folder', help='笔记本名称')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    success = list_folder_notes(args.folder_id, args.folder)
    sys.exit(0 if success else 1)
```

### scripts/joplin_folders.py

```python
#!/usr/bin/env python3
"""
管理 Joplin 笔记本（文件夹）
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def list_folders():
    """列出所有笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        print(f"📁 共 {len(items)} 个笔记本:")
        for item in items:
            print(f"   📘 {item['title']} (ID: {item['id']})")
        return True
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def create_folder(name, parent_id=None):
    """创建笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    data = {'title': name}
    if parent_id:
        data['parent_id'] = parent_id
    
    try:
        url = f"{base_url}/folders"
        response = requests.post(url, params=params, json=data, timeout=10)
        
        if response.status_code == 200:
            folder = response.json()
            print(f"✅ 已创建笔记本: {folder['title']}")
            print(f"   ID: {folder['id']}")
            return True
        else:
            print(f"❌ 创建失败：{response.text}")
            return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def rename_folder(folder_id, new_name):
    """重命名笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders/{folder_id}"
        response = requests.put(url, params=params, json={'title': new_name}, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 已重命名：{new_name}")
            return True
        else:
            print(f"❌ 重命名失败：{response.text}")
            return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def delete_folder(folder_id):
    """删除笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders/{folder_id}"
        response = requests.delete(url, params=params, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 已删除笔记本")
            return True
        else:
            print(f"❌ 删除失败：{response.text}")
            return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='管理 Joplin 笔记本')
    parser.add_argument('action', choices=['list', 'create', 'rename', 'delete'],
                       help='操作类型')
    parser.add_argument('--name', help='笔记本名称')
    parser.add_argument('--id', help='笔记本 ID')
    parser.add_argument('--parent-id', help='父笔记本 ID（用于创建子笔记本）')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    if args.action == 'list':
        success = list_folders()
    elif args.action == 'create':
        if not args.name:
            print("❌ 需要 --name")
            sys.exit(1)
        success = create_folder(args.name, args.parent_id)
    elif args.action == 'rename':
        if not args.id or not args.name:
            print("❌ 需要 --id 和 --name")
            sys.exit(1)
        success = rename_folder(args.id, args.name)
    elif args.action == 'delete':
        if not args.id:
            print("❌ 需要 --id")
            sys.exit(1)
        success = delete_folder(args.id)
    
    sys.exit(0 if success else 1)
```

### scripts/joplin_get.py

```python
#!/usr/bin/env python3
"""
获取 Joplin 笔记详情
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def get_note(note_id):
    """获取笔记详情"""
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/notes/{note_id}"
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            note = response.json()
            print(f"📄 {note['title']}")
            print(f"   ID: {note['id']}")
            print(f"   创建时间: {note.get('created_time', 'N/A')}")
            print(f"   更新时间: {note.get('updated_time', 'N/A')}")
            print()
            print("📝 内容:")
            print("-" * 50)
            print(note.get('body', '(空)'))
            return True
        elif response.status_code == 404:
            print(f"❌ 笔记不存在: {note_id}")
            return False
        else:
            print(f"❌ 获取失败: HTTP {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='获取 Joplin 笔记')
    parser.add_argument('--id', required=True, help='笔记 ID')
    
    args = parser.parse_args()
    success = get_note(args.id)
    sys.exit(0 if success else 1)
```

### scripts/joplin_import.py

```python
#!/usr/bin/env python3
"""
导入 Markdown 文件到 Joplin
"""
import argparse
import os
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def find_folder_by_name(name):
    """通过名称查找笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders"
        response = requests.get(url, params=params, timeout=10)
        folders = response.json()
        
        for folder in folders.get('items', []):
            if folder['title'] == name:
                return folder['id']
        return None
    except:
        return None

def create_folder(name):
    """创建笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders"
        response = requests.post(url, params=params, json={'title': name}, timeout=10)
        if response.status_code == 200:
            return response.json()['id']
        return None
    except:
        return None

def import_file(file_path, folder_id=None, folder_name=None):
    """导入单个文件"""
    base_url = get_base_url()
    params = get_auth_params()
    
    if folder_name and not folder_id:
        folder_id = find_folder_by_name(folder_name)
        if not folder_id:
            folder_id = create_folder(folder_name)
            print(f"✅ 创建笔记本：{folder_name}")
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        filename = os.path.basename(file_path)
        title = os.path.splitext(filename)[0]
        
        lines = content.split('\n')
        if lines and lines[0].startswith('# '):
            title = lines[0][2:].strip()
            content = '\n'.join(lines[1:]).strip()
        
        data = {'title': title, 'body': content}
        if folder_id:
            data['parent_id'] = folder_id
        
        url = f"{base_url}/notes"
        response = requests.post(url, params=params, json=data, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 已导入：{title}")
            return True
        else:
            print(f"❌ 导入失败：{filename}")
            return False
            
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def import_directory(dir_path, folder_name=None):
    """导入整个目录"""
    imported = 0
    failed = 0
    
    for root, dirs, files in os.walk(dir_path):
        rel_path = os.path.relpath(root, dir_path)
        if rel_path == '.':
            current_folder = folder_name
        else:
            current_folder = folder_name or rel_path.replace(os.sep, '/')
        
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                if import_file(file_path, folder_name=current_folder):
                    imported += 1
                else:
                    failed += 1
    
    print(f"\n📊 导入完成：{imported} 成功，{failed} 失败")
    return failed == 0

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='导入 Markdown 到 Joplin')
    parser.add_argument('path', help='文件或目录路径')
    parser.add_argument('--folder', help='目标笔记本名称')
    parser.add_argument('--folder-id', help='目标笔记本 ID')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    if os.path.isfile(args.path):
        success = import_file(args.path, args.folder_id, args.folder)
    elif os.path.isdir(args.path):
        success = import_directory(args.path, args.folder)
    else:
        print(f"❌ 路径不存在：{args.path}")
        sys.exit(1)
    
    sys.exit(0 if success else 1)
```

### scripts/joplin_list.py

```python
#!/usr/bin/env python3
"""
列出 Joplin 内容（笔记、笔记本、标签）
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def list_items(item_type, limit=50):
    """列出指定类型的项目"""
    base_url = get_base_url()
    params = get_auth_params()
    params['limit'] = limit
    
    type_map = {
        'notes': ('📄', 'notes'),
        'folders': ('📘', 'folders'),
        'tags': ('🏷️', 'tags')
    }
    
    if item_type not in type_map:
        print(f"❌ 未知类型：{item_type}")
        return False
    
    emoji, endpoint = type_map[item_type]
    
    try:
        url = f"{base_url}/{endpoint}"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        type_names = {
            'notes': '笔记',
            'folders': '笔记本',
            'tags': '标签'
        }
        
        print(f"{emoji} 共 {len(items)} 个{type_names[item_type]}:")
        print()
        
        for item in items:
            print(f"{emoji} {item['title']}")
            print(f"   ID: {item['id']}")
            if item_type == 'notes' and item.get('updated_time'):
                from datetime import datetime
                try:
                    dt = datetime.fromtimestamp(item['updated_time'] / 1000)
                    print(f"   更新：{dt.strftime('%Y-%m-%d %H:%M')}")
                except:
                    pass
            print()
        
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='列出 Joplin 内容')
    parser.add_argument('--type', choices=['notes', 'folders', 'tags'],
                       required=True, help='项目类型')
    parser.add_argument('--limit', type=int, default=50, help='最大数量')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    success = list_items(args.type, args.limit)
    sys.exit(0 if success else 1)
```

### scripts/joplin_move.py

```python
#!/usr/bin/env python3
"""
移动 Joplin 笔记到指定笔记本
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def find_folder_by_name(name):
    """通过名称查找笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/folders"
        response = requests.get(url, params=params, timeout=10)
        folders = response.json()
        
        for folder in folders.get('items', []):
            if folder['title'] == name:
                return folder['id']
        return None
    except:
        return None

def move_note(note_id, folder_id):
    """移动笔记到指定笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/notes/{note_id}"
        data = {'parent_id': folder_id}
        response = requests.put(url, params=params, json=data, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 笔记已移动")
            return True
        else:
            print(f"❌ 移动失败: {response.text}")
            return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

def move_notes_by_folder(source_folder_name, target_folder_name):
    """批量移动一个笔记本的所有笔记到另一个笔记本"""
    base_url = get_base_url()
    params = get_auth_params()
    
    source_id = find_folder_by_name(source_folder_name)
    target_id = find_folder_by_name(target_folder_name)
    
    if not source_id:
        print(f"❌ 未找到源笔记本: {source_folder_name}")
        return False
    if not target_id:
        print(f"❌ 未找到目标笔记本: {target_folder_name}")
        return False
    
    # 获取源笔记本的所有笔记
    url = f"{base_url}/folders/{source_id}/notes"
    response = requests.get(url, params=params, timeout=10)
    notes = response.json().get('items', [])
    
    print(f"📦 将移动 {len(notes)} 条笔记...")
    
    success_count = 0
    for note in notes:
        if move_note(note['id'], target_id):
            success_count += 1
            print(f"   ✓ {note['title']}")
    
    print(f"\n✅ 成功移动 {success_count}/{len(notes)} 条笔记")
    return success_count == len(notes)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='移动 Joplin 笔记')
    parser.add_argument('--note-id', help='要移动的笔记 ID')
    parser.add_argument('--to-folder-id', help='目标笔记本 ID')
    parser.add_argument('--to-folder', help='目标笔记本名称')
    parser.add_argument('--batch-from', help='批量移动: 源笔记本名称')
    parser.add_argument('--batch-to', help='批量移动: 目标笔记本名称')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    if args.batch_from and args.batch_to:
        success = move_notes_by_folder(args.batch_from, args.batch_to)
    elif args.note_id:
        folder_id = args.to_folder_id
        if args.to_folder and not folder_id:
            folder_id = find_folder_by_name(args.to_folder)
            if not folder_id:
                print(f"❌ 未找到笔记本: {args.to_folder}")
                sys.exit(1)
        
        if not folder_id:
            print("❌ 需要指定 --to-folder-id 或 --to-folder")
            sys.exit(1)
        
        success = move_note(args.note_id, folder_id)
    else:
        print("❌ 需要 --note-id 或 --batch-from/--batch-to")
        sys.exit(1)
    
    sys.exit(0 if success else 1)
```

### scripts/joplin_ping.py

```python
#!/usr/bin/env python3
"""
测试 Joplin Data API 连接
"""
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def ping():
    """测试 API 连接"""
    ok, msg = check_config()
    if not ok:
        print(f"❌ 配置错误: {msg}")
        print(f"\n当前配置:")
        print(f"  主机: {get_base_url()}")
        sys.exit(1)
    
    try:
        url = f"{get_base_url()}/ping"
        response = requests.get(url, params=get_auth_params(), timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 连接成功!")
            print(f"   服务器: {get_base_url()}")
            print(f"   响应: {response.text}")
            return True
        else:
            print(f"❌ 连接失败: HTTP {response.status_code}")
            print(f"   响应: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {get_base_url()}")
        print("   请检查：")
        print("   1. Joplin Web Clipper 是否已启用")
        print("   2. 主机地址和端口是否正确")
        print("   3. 防火墙是否允许连接")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    success = ping()
    sys.exit(0 if success else 1)
```

### scripts/joplin_recent.py

```python
#!/usr/bin/env python3
"""
列出最近的 Joplin 笔记
"""
import argparse
import sys
from datetime import datetime
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def list_recent(limit=10):
    """列出最近更新的笔记"""
    base_url = get_base_url()
    params = get_auth_params()
    params['order_by'] = 'updated_time'
    params['order_dir'] = 'DESC'
    params['limit'] = limit
    
    try:
        url = f"{base_url}/notes"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        print(f"🕐 最近更新的 {len(items)} 条笔记:")
        print()
        
        for item in items:
            updated = item.get('updated_time', '')
            if updated:
                # 转换时间格式
                try:
                    dt = datetime.fromtimestamp(updated / 1000)
                    time_str = dt.strftime('%Y-%m-%d %H:%M')
                except:
                    time_str = updated
            else:
                time_str = 'N/A'
            
            print(f"📄 {item['title']}")
            print(f"   更新：{time_str}")
            print()
        
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='列出最近的 Joplin 笔记')
    parser.add_argument('--limit', type=int, default=10, help='显示数量')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    success = list_recent(args.limit)
    sys.exit(0 if success else 1)
```

### scripts/joplin_search.py

```python
#!/usr/bin/env python3
"""
搜索 Joplin 笔记
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def search_notes(query, limit=20):
    """搜索笔记"""
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    base_url = get_base_url()
    params = get_auth_params()
    params['query'] = query
    params['type'] = 'note'
    params['limit'] = limit
    
    try:
        url = f"{base_url}/search"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        print(f"🔍 搜索 \"{query}\" 找到 {len(items)} 条结果:")
        print()
        
        for item in items:
            print(f"📄 {item['title']}")
            print(f"   ID: {item['id']}")
            if item.get('body'):
                preview = item['body'].replace('\n', ' ')[:150]
                print(f"   预览: {preview}...")
            print()
            
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='搜索 Joplin 笔记')
    parser.add_argument('query', help='搜索关键词')
    parser.add_argument('--limit', type=int, default=20, help='最大结果数')
    
    args = parser.parse_args()
    success = search_notes(args.query, args.limit)
    sys.exit(0 if success else 1)
```

### scripts/joplin_stats.py

```python
#!/usr/bin/env python3
"""
Joplin 统计信息
"""
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def get_stats():
    """获取统计信息"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        # 获取笔记本数量
        folders_resp = requests.get(f"{base_url}/folders", params=params, timeout=10)
        folders = folders_resp.json().get('items', [])
        
        # 获取笔记总数
        notes_resp = requests.get(f"{base_url}/notes", params={**params, 'fields': 'id'}, timeout=10)
        notes_count = len(notes_resp.json().get('items', []))
        
        # 获取标签数量
        tags_resp = requests.get(f"{base_url}/tags", params=params, timeout=10)
        tags = tags_resp.json().get('items', [])
        
        print("📊 Joplin 统计信息")
        print("=" * 40)
        print(f"📁 笔记本：{len(folders)} 个")
        print(f"📄 笔记：{notes_count} 条")
        print(f"🏷️ 标签：{len(tags)} 个")
        print()
        
        # 每个笔记本的笔记数
        print("📈 笔记本详情:")
        for folder in folders:
            notes_in_folder = requests.get(
                f"{base_url}/folders/{folder['id']}/notes",
                params={**params, 'fields': 'id'},
                timeout=10
            ).json().get('items', [])
            
            print(f"   📘 {folder['title']}: {len(notes_in_folder)} 条")
        
        return True
        
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

if __name__ == '__main__':
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    success = get_stats()
    sys.exit(0 if success else 1)
```

### scripts/joplin_tags.py

```python
#!/usr/bin/env python3
"""
管理 Joplin 标签
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def list_tags():
    """列出所有标签"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/tags"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        print(f"🏷️ 共 {len(items)} 个标签:")
        for item in items:
            print(f"   • {item['title']} (ID: {item['id']})")
        return True
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def list_note_tags(note_id):
    """列出笔记的标签"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/notes/{note_id}/tags"
        response = requests.get(url, params=params, timeout=10)
        items = response.json().get('items', [])
        
        if items:
            print(f"🏷️ 该笔记的标签:")
            for item in items:
                print(f"   • {item['title']}")
        else:
            print("📄 该笔记暂无标签")
        return True
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def add_tag(note_id, tag_title):
    """为笔记添加标签"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/tags"
        response = requests.get(url, params=params, timeout=10)
        tags = response.json().get('items', [])
        
        tag_id = None
        for tag in tags:
            if tag['title'] == tag_title:
                tag_id = tag['id']
                break
        
        if not tag_id:
            response = requests.post(url, params=params, json={'title': tag_title}, timeout=10)
            if response.status_code == 200:
                tag_id = response.json()['id']
                print(f"✅ 创建新标签：{tag_title}")
            else:
                print(f"❌ 创建标签失败")
                return False
        
        url = f"{base_url}/tags/{tag_id}/notes"
        response = requests.post(url, params=params, json={'id': note_id}, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 已为笔记添加标签：{tag_title}")
            return True
        else:
            print(f"❌ 添加标签失败：{response.text}")
            return False
            
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

def remove_tag(note_id, tag_id):
    """从笔记移除标签"""
    base_url = get_base_url()
    params = get_auth_params()
    
    try:
        url = f"{base_url}/tags/{tag_id}/notes/{note_id}"
        response = requests.delete(url, params=params, timeout=10)
        
        if response.status_code == 200:
            print(f"✅ 已移除标签")
            return True
        else:
            print(f"❌ 移除失败")
            return False
    except Exception as e:
        print(f"❌ 错误：{e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='管理 Joplin 标签')
    parser.add_argument('action', choices=['list', 'add', 'remove', 'note-tags'],
                       help='操作类型')
    parser.add_argument('--note-id', help='笔记 ID')
    parser.add_argument('--tag', help='标签名称（用于 add）')
    parser.add_argument('--tag-id', help='标签 ID（用于 remove）')
    
    args = parser.parse_args()
    
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    if args.action == 'list':
        success = list_tags()
    elif args.action == 'note-tags':
        if not args.note_id:
            print("❌ 需要 --note-id")
            sys.exit(1)
        success = list_note_tags(args.note_id)
    elif args.action == 'add':
        if not args.note_id or not args.tag:
            print("❌ 需要 --note-id 和 --tag")
            sys.exit(1)
        success = add_tag(args.note_id, args.tag)
    elif args.action == 'remove':
        if not args.note_id or not args.tag_id:
            print("❌ 需要 --note-id 和 --tag-id")
            sys.exit(1)
        success = remove_tag(args.note_id, args.tag_id)
    
    sys.exit(0 if success else 1)
```

### scripts/joplin_update.py

```python
#!/usr/bin/env python3
"""
更新 Joplin 笔记
"""
import argparse
import sys
import requests
from joplin_config import get_base_url, get_auth_params, check_config

def update_note(note_id, title=None, body=None):
    """更新笔记"""
    ok, msg = check_config()
    if not ok:
        print(f"❌ {msg}")
        sys.exit(1)
    
    base_url = get_base_url()
    params = get_auth_params()
    
    data = {}
    if title is not None:
        data['title'] = title
    if body is not None:
        data['body'] = body
    
    if not data:
        print("⚠️ 未提供更新内容")
        return False
    
    try:
        url = f"{base_url}/notes/{note_id}"
        response = requests.put(url, params=params, json=data, timeout=10)
        
        if response.status_code == 200:
            note = response.json()
            print(f"✅ 笔记更新成功!")
            print(f"   标题: {note['title']}")
            print(f"   ID: {note['id']}")
            return True
        elif response.status_code == 404:
            print(f"❌ 笔记不存在: {note_id}")
            return False
        else:
            print(f"❌ 更新失败: HTTP {response.status_code}")
            print(f"   {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print(f"❌ 无法连接到 {base_url}")
        return False
    except Exception as e:
        print(f"❌ 错误: {e}")
        return False

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='更新 Joplin 笔记')
    parser.add_argument('--id', required=True, help='笔记 ID')
    parser.add_argument('--title', help='新标题')
    parser.add_argument('--body', help='新内容')
    
    args = parser.parse_args()
    success = update_note(args.id, args.title, args.body)
    sys.exit(0 if success else 1)
```

