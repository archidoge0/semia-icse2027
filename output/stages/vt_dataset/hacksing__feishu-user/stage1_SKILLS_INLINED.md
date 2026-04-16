---
name: feishu-user
description: Feishu document operations (User Access Token version). Use user access token for authentication. When you need to read, create, write, or append Feishu documents.
---

# Feishishu document operations using useru User

Fe access token authentication. Call Feishu Open API directly via REST API.

## Install Dependencies

```bash
pip install requests
```

## Quick Start

```python
from feishu_client import FeishuClient

# Initialize client
client = FeishuClient(user_access_token="u-xxx")
```

## Get User Access Token

### Step 1: Get App Credentials from Feishu Open Platform

Prepare the following:
- **APP_ID** - App ID (from Feishu Open Platform app settings)
- **APP_SECRET** - App Secret (from Feishu Open Platform app settings)
- **REDIRECT_URI** - Authorization callback URL

Enable these permissions:
- `docx:document` - Document operations
- `drive:drive.search:readonly` - Cloud drive search
- `search:docs:read` - Document search

### Step 2: Generate Authorization URL

```
https://accounts.feishu.cn/open-apis/authen/v1/authorize?client_id={YOUR_APP_ID}&response_type=code&redirect_uri={YOUR_REDIRECT_URI}&scope=docx%3Adocument%20drive%3Adrive.search%3Areadonly%20search%3Adocs%3Aread
```

### Step 3: Exchange for Token

```bash
curl -X POST "https://open.feishu.cn/open-apis/authen/v1/access_token" \
  -H "Content-Type: application/json" \
  -d '{
    "grant_type": "authorization_code",
    "code": "{YOUR_CODE}",
    "app_id": "{YOUR_APP_ID}",
    "app_secret": "{YOUR_APP_SECRET}"
  }'
```

The returned `access_token` is your `user_access_token`.

---

## Usage Examples

```python
from feishu_client import FeishuClient

# Initialize
client = FeishuClient(user_access_token="u-xxx")

# Read document
content = client.read_doc("doc_token")
print(content)

# Create document
new_token = client.create_doc("My New Document")
print(f"New document: {new_token}")

# Write document
client.write_doc("doc_token", "# Title\n\nContent")

# Append content
client.append_doc("doc_token", "## New Section\n\nMore content")

# List all blocks
blocks = client.list_blocks("doc_token")
for block in blocks:
    print(block)

# Get specific block
block = client.get_block("doc_token", "block_id")

# Update block
client.update_block("doc_token", "block_id", "New content")

# Delete block
client.delete_block("doc_token", "block_id")
```

---

## Convenience Functions

Don't want to create a client? Use functions directly:

```python
from feishu_client import read_document, create_document, write_document, append_document

# Read
content = read_document("doc_token", user_access_token="u-xxx")

# Create
new_token = create_document("Title", user_access_token="u-xxx")

# Write
write_document("doc_token", "# Content", user_access_token="u-xxx")

# Append
append_document("doc_token", "## More", user_access_token="u-xxx")
```

---

## API Reference

### FeishuClient

| Method | Description |
|--------|-------------|
| `read_doc(doc_token)` | Read document content |
| `create_doc(title, folder_token)` | Create new document |
| `write_doc(doc_token, content)` | Write document (overwrite) |
| `append_doc(doc_token, content)` | Append content to end |
| `list_blocks(doc_token)` | List all blocks |
| `get_block(doc_token, block_id)` | Get specific block |
| `update_block(doc_token, block_id, content)` | Update block content |
| `delete_block(doc_token, block_id)` | Delete block |

---

## Notes

1. `user_access_token` has an expiration time, needs periodic refresh
2. The `scope` in authorization URL must be enabled in Feishu Open Platform
3. This skill accesses personal cloud documents using user identity

---

## Related Links

- Feishu Open Platform: https://open.feishu.cn
- Document API: https://open.feishu.cn/document/ukTMukTMukTM/uADOwUjLwgDMzCM4ATm

---

## Token Auto Refresh

Use `feishu_token.py` script for automatic token refresh.

### Install Dependencies

```bash
pip install requests
```

### First Authorization

```bash
# 1. Generate authorization URL
python feishu_token.py --app-id YOUR_APP_ID --app-secret YOUR_SECRET --redirect-uri YOUR_REDIRECT_URI --url
```

After user authorizes, will callback to `YOUR_REDIRECT_URI?code=XXX`

```bash
# 2. Use authorization code to get token
python feishu_token.py --app-id YOUR_APP_ID --app-secret YOUR_SECRET --code AUTH_CODE
```

Token is automatically saved to `~/.config/claw-feishu-user/config.json`

### Refresh Token

```bash
python feishu_token.py --app-id YOUR_APP_ID --app-secret YOUR_SECRET --refresh
```

### In Code

```python
import json
import os

# Read cached token
config_path = os.path.expanduser("~/.config/claw-feishu-user/config.json")
with open(config_path) as f:
    config = json.load(f)

# Use token
client = FeishuClient(user_access_token=config["access_token"])
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hacksing",
  "slug": "feishu-user",
  "displayName": "feishu-user",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771776403069,
    "commit": "https://github.com/openclaw/skills/commit/fead82eb6d4154317cb6fe185eeb2a8a6ab3b495"
  },
  "history": []
}
```

### scripts/feishu_client.py

```python
"""
飞书文档操作客户端 (Python)

使用用户访问令牌认证的飞书文档操作库。

依赖:
    pip install requests

用法:
    from feishu_client import FeishuClient
    
    client = FeishuClient(user_access_token="u-xxx")
    
    # 读取文档
    content = client.read_doc("doc_token")
    
    # 创建文档
    doc_token = client.create_doc("标题", folder_token="xxx")
    
    # 写入文档
    client.write_doc("doc_token", "# Hello\\n\\nWorld")
    
    # 追加内容
    client.append_doc("doc_token", "## New Section")
"""

import requests
from typing import Optional, Any, Dict, List, Union


class FeishuClient:
    """飞书文档操作客户端"""
    
    BASE_URL = "https://open.feishu.cn/open-apis"
    
    def __init__(self, user_access_token: str, domain: str = "feishu"):
        """
        初始化客户端
        
        Args:
            user_access_token: 飞书用户访问令牌
            domain: 飞书域名 (feishu/lark)
        """
        self.token = user_access_token
        self.domain = domain
        self.headers = {
            "Authorization": f"Bearer {user_access_token}",
            "Content-Type": "application/json; charset=utf-8"
        }
    
    # ========== 文档操作 ==========
    
    def read_doc(self, doc_token: str) -> Dict[str, Any]:
        """
        读取文档内容
        
        Args:
            doc_token: 文档令牌 (从 URL /docx/XXX 获取)
        
        Returns:
            文档内容
        """
        url = f"{self.BASE_URL}/docx/v1/documents/{doc_token}"
        resp = requests.get(url, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"读取文档失败: {data.get('msg')}")
        
        return data.get("data", {})
    
    def create_doc(self, title: str, folder_token: Optional[str] = None) -> str:
        """
        创建新文档
        
        Args:
            title: 文档标题
            folder_token: 文件夹令牌 (可选)
        
        Returns:
            创建的文档 token
        """
        url = f"{self.BASE_URL}/docx/v1/documents"
        payload = {"title": title}
        if folder_token:
            payload["folder_token"] = folder_token
        
        resp = requests.post(url, json=payload, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"创建文档失败: {data.get('msg')}")
        
        return data.get("data", {}).get("document", {}).get("document_id")
    
    def write_doc(self, doc_token: str, content: str) -> Dict[str, Any]:
        """
        写入文档 (覆盖)
        
        Args:
            doc_token: 文档令牌
            content: Markdown 内容
        
        Returns:
            操作结果
        """
        # 追加到文档末尾
        return self.append_doc(doc_token, content)
    
    def append_doc(self, doc_token: str, content: str) -> Dict[str, Any]:
        """
        追加内容到文档末尾
        
        Args:
            doc_token: 文档令牌
            content: Markdown 内容
        
        Returns:
            操作结果
        """
        # 先获取文档的所有块，找到最后一个
        blocks = self.list_blocks(doc_token)
        
        url = f"{self.BASE_URL}/docx/v1/documents/{doc_token}/blocks/children"
        
        if blocks:
            # 追加到最后一个块之后
            last_block = blocks[-1]
            payload = {
                "children": [{"text": content, "type": "text"}],
                "direction": "after",
                "block_id": last_block.get("block_id")
            }
        else:
            # 文档为空，在开始插入
            payload = {
                "children": [{"text": content, "type": "text"}],
                "direction": "start"
            }
        
        resp = requests.post(url, json=payload, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"追加内容失败: {data.get('msg')}")
        
        return data
    
    def list_blocks(self, doc_token: str) -> List[Dict[str, Any]]:
        """
        列出文档所有块
        
        Args:
            doc_token: 文档令牌
        
        Returns:
            块列表
        """
        url = f"{self.BASE_URL}/docx/v1/documents/{doc_token}/blocks"
        resp = requests.get(url, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"获取块列表失败: {data.get('msg')}")
        
        return data.get("data", {}).get("items", [])
    
    def get_block(self, doc_token: str, block_id: str) -> Dict[str, Any]:
        """
        获取指定块
        
        Args:
            doc_token: 文档令牌
            block_id: 块 ID
        
        Returns:
            块内容
        """
        url = f"{self.BASE_URL}/docx/v1/documents/{doc_token}/blocks/{block_id}"
        resp = requests.get(url, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"获取块失败: {data.get('msg')}")
        
        return data.get("data", {})
    
    def update_block(self, doc_token: str, block_id: str, content: str) -> Dict[str, Any]:
        """
        更新块内容
        
        Args:
            doc_token: 文档令牌
            block_id: 块 ID
            content: 新内容
        
        Returns:
            操作结果
        """
        url = f"{self.BASE_URL}/docx/v1/documents/{doc_token}/blocks/{block_id}"
        payload = {
            "block": {
                "text": {"content": content}
            }
        }
        
        resp = requests.put(url, json=payload, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"更新块失败: {data.get('msg')}")
        
        return data
    
    def delete_block(self, doc_token: str, block_id: str) -> Dict[str, Any]:
        """
        删除块
        
        Args:
            doc_token: 文档令牌
            block_id: 块 ID
        
        Returns:
            操作结果
        """
        url = f"{self.BASE_URL}/docx/v1/documents/{doc_token}/blocks/{block_id}"
        resp = requests.delete(url, headers=self.headers)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"删除块失败: {data.get('msg')}")
        
        return data


# ========== 便捷函数 ==========

def read_document(doc_token: str, user_access_token: str = None) -> Dict[str, Any]:
    """读取文档便捷函数"""
    client = FeishuClient(user_access_token or "your-token")
    return client.read_doc(doc_token)


def create_document(title: str, folder_token: str = None, user_access_token: str = None) -> str:
    """创建文档便捷函数"""
    client = FeishuClient(user_access_token or "your-token")
    return client.create_doc(title, folder_token)


def write_document(doc_token: str, content: str, user_access_token: str = None) -> Dict[str, Any]:
    """写入文档便捷函数"""
    client = FeishuClient(user_access_token or "your-token")
    return client.write_doc(doc_token, content)


def append_document(doc_token: str, content: str, user_access_token: str = None) -> Dict[str, Any]:
    """追加文档便捷函数"""
    client = FeishuClient(user_access_token or "your-token")
    return client.append_doc(doc_token, content)
```

### scripts/feishu_token.py

```python
"""
飞书用户访问令牌刷新脚本

用于自动刷新 user_access_token。

用法:
    python feishu_token.py --app-id YOUR_APP_ID --app-secret YOUR_APP_SECRET --code AUTH_CODE

或者直接修改配置后运行:
    python feishu_token.py
"""

import requests
import json
import os
import argparse
from typing import Optional


# 默认配置路径
CONFIG_FILE = os.path.expanduser("~/.config/claw-feishu-user/config.json")


class FeishuTokenManager:
    """飞书令牌管理器"""
    
    BASE_URL = "https://open.feishu.cn/open-apis/authen/v1"
    
    def __init__(self, app_id: str, app_secret: str):
        self.app_id = app_id
        self.app_secret = app_secret
        self._load_config()
    
    def _load_config(self):
        """加载配置"""
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r") as f:
                self.config = json.load(f)
        else:
            self.config = {}
            self._save_config()
    
    def _save_config(self):
        """保存配置"""
        os.makedirs(os.path.dirname(CONFIG_FILE), exist_ok=True)
        with open(CONFIG_FILE, "w") as f:
            json.dump(self.config, f, indent=2)
    
    def get_access_token(self, auth_code: str) -> str:
        """
        使用授权码获取 access_token
        
        Args:
            auth_code: 用户授权后获得的 code
        
        Returns:
            user_access_token
        """
        url = f"{self.BASE_URL}/access_token"
        payload = {
            "grant_type": "authorization_code",
            "code": auth_code,
            "app_id": self.app_id,
            "app_secret": self.app_secret
        }
        
        resp = requests.post(url, json=payload)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"获取 token 失败: {data.get('msg')}")
        
        token = data.get("data", {}).get("access_token")
        refresh_token = data.get("data", {}).get("refresh_token")
        
        # 保存 token
        self.config["access_token"] = token
        self.config["refresh_token"] = refresh_token
        self._save_config()
        
        return token
    
    def refresh_access_token(self) -> str:
        """
        刷新 access_token
        
        Returns:
            新的 access_token
        """
        refresh_token = self.config.get("refresh_token")
        if not refresh_token:
            raise Exception("没有 refresh_token，请先使用授权码获取")
        
        url = f"{self.BASE_URL}/refresh_access_token"
        payload = {
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
            "app_id": self.app_id,
            "app_secret": self.app_secret
        }
        
        resp = requests.post(url, json=payload)
        data = resp.json()
        
        if data.get("code") != 0:
            raise Exception(f"刷新 token 失败: {data.get('msg')}")
        
        token = data.get("data", {}).get("access_token")
        new_refresh_token = data.get("data", {}).get("refresh_token")
        
        # 保存新 token
        self.config["access_token"] = token
        self.config["refresh_token"] = new_refresh_token
        self._save_config()
        
        return token
    
    def get_cached_token(self) -> Optional[str]:
        """获取缓存的 token"""
        return self.config.get("access_token")
    
    def generate_auth_url(self, redirect_uri: str, state: str = None) -> str:
        """生成授权 URL"""
        scope = "docx:document drive:drive.search:readonly search:docs:read"
        params = {
            "app_id": self.app_id,
            "redirect_uri": redirect_uri,
            "state": state or "",
            "response_type": "code"
        }
        
        query = "&".join([f"{k}={requests.utils.quote(v)}" for k, v in params.items()])
        return f"https://accounts.feishu.cn/open-apis/authen/v1/authorize?{query}"


def main():
    parser = argparse.ArgumentParser(description="飞书令牌管理")
    parser.add_argument("--app-id", required=True, help="飞书应用 App ID")
    parser.add_argument("--app-secret", required=True, help="飞书应用 App Secret")
    parser.add_argument("--code", help="授权码（首次授权需要）")
    parser.add_argument("--redirect-uri", help="回调地址")
    parser.add_argument("--refresh", action="store_true", help="刷新 token")
    parser.add_argument("--url", action="store_true", help="生成授权 URL")
    
    args = parser.parse_args()
    
    manager = FeishuTokenManager(args.app_id, args.app_secret)
    
    if args.url:
        if not args.redirect_uri:
            print("错误: 生成授权 URL 需要 --redirect-uri")
            return
        url = manager.generate_auth_url(args.redirect_uri)
        print(f"授权链接:\n{url}")
        print(f"\n用户访问后，会回调到 {args.redirect_uri}?code=XXX&state=XXX")
        print("将 code 复制下来运行:")
        print(f"  python feishu_token.py --app-id {args.app_id} --app-secret YOUR_SECRET --code YOUR_CODE")
    
    elif args.code:
        token = manager.get_access_token(args.code)
        print(f"获取 token 成功: {token[:20]}...")
        print(f"Token 已保存到: {CONFIG_FILE}")
    
    elif args.refresh:
        token = manager.refresh_access_token()
        print(f"刷新 token 成功: {token[:20]}...")
    
    else:
        # 尝试获取缓存的 token
        token = manager.get_cached_token()
        if token:
            print(f"缓存的 token: {token[:20]}...")
        else:
            print("没有缓存的 token，请先使用 --code 或 --url 获取")


if __name__ == "__main__":
    main()
```

