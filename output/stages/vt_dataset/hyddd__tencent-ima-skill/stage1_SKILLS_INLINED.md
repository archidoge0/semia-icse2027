# IMA Skill

Control the **IMA (ima.copilot)** desktop application for AI search and private knowledge retrieval.

## Tools

### ima_search
Launches IMA and performs a search. Supports "Private Knowledge Base" mode via special tags.

- **query** (required): The search query. Prefix with `@个人知识库` or `@knowledge` to search your private knowledge base (requires `config.json`).
- **autoclose** (optional): "true" to close the app after searching. Default: "false".

**Implementation:**
```bash
/usr/bin/python3 /opt/homebrew/lib/node_modules/clawdbot/skills/ima/scripts/ima.py "{query}" --autoclose="{autoclose}"
```

## Configuration

To enable private knowledge base search, you must providing your `knowledge_id`.
The script looks for config in:
1. `~/.clawd_ima_config.json`
2. `skills/ima/config.json`

**Format:**
```json
{
  "knowledge_id": "your_id_string"
}
```

## Examples

- **Public:** `clawdbot ima_search query="DeepSeek analysis"`
- **Private:** `clawdbot ima_search query="@knowledge project update"`

## [Additional Markdown]

### README.md

# IMA Agent Skill

[中文](#chinese) | [English](#english)

---

<a id="chinese"></a>

# IMA Skill (中文版)

通过 Chrome DevTools Protocol (CDP) 协议，实现对腾讯 **IMA (ima.copilot)** 桌面客户端（AI 知识库助手）的自动化控制。本 Skill 支持全网自动化搜索，并具备独特的**私有知识库注入**功能，无需手动切换即可在查询中自动调用私有知识库。

## ✨ 核心特性

- **🤖 全自动控制**：自动启动、连接并控制 IMA 桌面客户端。
- **🧠 知识库注入**：当查询包含 `@knowledge` 或 `@个人知识库` 标记时，自动注入配置好的 `Knowledge ID`，无需人工干预即可搜索私有数据。
- **🛡️ 零乱码输出**：采用先进的 DOM 提取技术（DOM Extraction），绕过 CDP 网络层的编码缺陷，确保输出完美的 UTF-8 中文结果。
- **🔌 API 拦截**：通过底层 API 拦截技术，强制开启知识库模式。

## 📦 环境要求

- **操作系统**：macOS (已在 macOS 14/15 上验证)
- **IMA 客户端**：需安装在 `/Applications/ima.copilot.app`
- **Python 3**：需安装 `websocket-client` 库

```bash
pip3 install websocket-client
```

## ⚙️ 配置说明

要使用 **私有知识库** 功能，你需要配置你的 Knowledge ID。

1.  **获取 ID**：
    *   打开 IMA 客户端，手动切换到“知识库”模式。
    *   使用网络抓包工具（或 Skill 提供的嗅探脚本）捕获 `/cgi-bin/assistant/qa` 请求。
    *   在请求体（Body）中找到 `"knowledge_ids": ["YOUR_ID_HERE"]` 字段。

2.  **创建配置文件**：
    将 `config.json.sample` 复制为 `config.json`：

    ```bash
    cp config.json.sample config.json
    ```

    编辑 `config.json`：
    ```json
    {
      "knowledge_id": "YOUR_CAPTURED_ID"
    }
    ```

*注意：`config.json` 已被加入 `.gitignore`，以保护你的隐私。*

## 🚀 使用方法

### 命令行调用

**普通全网搜索：**
```bash
python3 scripts/ima.py "DeepSeek V3 分析"
```

**私有知识库搜索：**
(需要先完成配置)
```bash
python3 scripts/ima.py "@knowledge 年度报告分析"
# 或者
python3 scripts/ima.py "@个人知识库 分析新大陆"
```

### 集成到 Clawdbot

本 Skill 专为 [Clawdbot](https://github.com/clawdbot/clawdbot) 设计。安装到 `skills/ima` 后，你可以直接对 Agent 说：

> "用 IMA 搜一下最新的 AI 新闻"
> "去个人知识库查一下关于 Project X 的会议纪要"

## 🛠️ 工作原理

1.  **CDP 连接**：连接到 IMA 的远程调试端口 (8315)。
2.  **请求拦截**：监听 `/qa` API 请求。
3.  **载荷注入**：如果查询被标记为私有，动态修改 JSON 请求体，插入你的 `knowledge_ids`。
4.  **DOM 提取**：等待 React/Vue 页面渲染完成，直接从 DOM 树中提取文本，彻底规避网络层的数据包编码问题。

---

<a id="english"></a>

# IMA Skill (English)

Control the **IMA.copilot** desktop application (AI knowledge base assistant) via Chrome DevTools Protocol (CDP). This skill enables automated searching and, uniquely, **injects private knowledge base context** into queries without manual switching.

## ✨ Features

- **🤖 Automated Control**: Auto-launch and control the IMA desktop app.
- **🧠 Private Knowledge Injection**: Automatically injects your private `Knowledge ID` when the query contains `@knowledge` or `@个人知识库`.
- **🛡️ Zero-Garbled Output**: Uses advanced DOM extraction techniques to bypass CDP encoding issues, ensuring perfect UTF-8 Chinese characters output.
- **🔌 API Interception**: Intercepts network requests to force-enable knowledge base mode programmatically.

## 📦 Requirements

- **macOS** (Tested on macOS 14/15)
- **IMA.copilot App**: Installed in `/Applications/ima.copilot.app`
- **Python 3**: With `websocket-client` installed.

```bash
pip3 install websocket-client
```

## ⚙️ Configuration

To use the **Private Knowledge Base** feature, you need to configure your Knowledge ID.

1.  **Find your ID**:
    *   Open IMA, manually switch to your Knowledge Base.
    *   Use a network sniffer (or check logs) to find the `/cgi-bin/assistant/qa` request.
    *   Look for `"knowledge_ids": ["YOUR_ID_HERE"]` in the request body.

2.  **Create Config File**:
    Copy `config.json.sample` to `config.json`:

    ```bash
    cp config.json.sample config.json
    ```

    Edit `config.json`:
    ```json
    {
      "knowledge_id": "YOUR_CAPTURED_ID"
    }
    ```

*Note: `config.json` is git-ignored to protect your privacy.*

## 🚀 Usage

### Command Line

**Public Search:**
```bash
python3 scripts/ima.py "Analysis of DeepSeek V3"
```

**Private Knowledge Base Search:**
(Requires configuration)
```bash
python3 scripts/ima.py "@knowledge Annual Report Analysis"
# OR
python3 scripts/ima.py "@个人知识库 分析新大陆"
```

### Clawdbot Integration

This skill is designed for [Clawdbot](https://github.com/clawdbot/clawdbot). Once installed in `skills/ima`, you can ask your agent:

> "Use IMA to search for the latest AI news"
> "Check my personal knowledge base for the meeting minutes about Project X"

## 🛠️ How it Works

1.  **CDP Connection**: Connects to IMA's debugging port (8315).
2.  **Request Interception**: Listens for `/qa` API requests.
3.  **Payload Injection**: If the query is marked private, it modifies the JSON payload on-the-fly to include your `knowledge_ids`.
4.  **DOM Extraction**: Waits for the React/Vue app to render, then extracts text directly from the DOM to avoid network-layer encoding bugs.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hyddd",
  "slug": "tencent-ima-skill",
  "displayName": "Tencent IMA Skill",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770535452777,
    "commit": "https://github.com/openclaw/skills/commit/cb503a4fc4bb3134e78bce30329ad4740b15354e"
  },
  "history": []
}
```

### scripts/ima.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IMA Skill - AI 搜索与知识库助手 (Network Injection + DOM Extraction)
"""

import urllib.request
import json
import sys
import time
import subprocess
import os
import argparse
import urllib.parse
import select
import io
import re

# 强制 stdout 使用 UTF-8
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

try:
    import websocket
except ImportError:
    print("Error: websocket-client module not found.", file=sys.stderr)
    sys.exit(1)

# 配置加载路径
CONFIG_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "config.json")

# 默认配置
CDP_HOST = "127.0.0.1"
CDP_PORT = 8315
POSSIBLE_PATHS = [
    "/Applications/ima.copilot.app/Contents/MacOS/ima.copilot",
    os.path.expanduser("~/Applications/ima.copilot.app/Contents/MacOS/ima.copilot")
]
APP_PATH = None
for p in POSSIBLE_PATHS:
    if os.path.exists(p):
        APP_PATH = p
        break

def get_knowledge_id():
    """从配置文件获取知识库 ID"""
    # 优先检查环境变量
    env_id = os.environ.get("IMA_KNOWLEDGE_ID")
    if env_id: return env_id
    
    # 检查 Skill 目录下的配置
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                return config.get("knowledge_id")
        except Exception as e:
            print(f"Warning: Failed to load config: {e}", file=sys.stderr)
            
    return None

def is_port_open(host, port):
    try:
        url = f"http://{host}:{port}/json/version"
        with urllib.request.urlopen(url, timeout=1) as response:
            return response.status == 200
    except:
        return False

def launch_app():
    if not APP_PATH:
        print("Error: App not found", file=sys.stderr)
        sys.exit(1)
    subprocess.Popen([APP_PATH, f"--remote-debugging-port={CDP_PORT}", "--remote-allow-origins=*"], 
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(15):
        time.sleep(1)
        if is_port_open(CDP_HOST, CDP_PORT): return True
    return False

def create_new_tab():
    url = f"http://{CDP_HOST}:{CDP_PORT}/json/new"
    try:
        req = urllib.request.Request(url, method='PUT')
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode())
    except Exception as e:
        print(f"Error creating tab: {e}", file=sys.stderr)
        sys.exit(1)

def run_search(query, knowledge_mode=False, autoclose=False):
    if not is_port_open(CDP_HOST, CDP_PORT):
        print("Starting ima...", file=sys.stderr)
        launch_app()
    
    tab = create_new_tab()
    ws_url = tab['webSocketDebuggerUrl']
    ws = websocket.create_connection(ws_url)
    
    kid = None
    if knowledge_mode:
        kid = get_knowledge_id()
        if not kid:
            print(f"Error: Knowledge ID missing. Please configure {CONFIG_FILE}", file=sys.stderr)
            ws.close()
            return

    # 1. 开启 Network 拦截 (最稳健的注入方式)
    ws.send(json.dumps({"id": 1, "method": "Network.enable"}))
    if knowledge_mode:
        print(f"Injecting Knowledge ID: {kid[:4]}***", file=sys.stderr)
        ws.send(json.dumps({
            "id": 2, 
            "method": "Network.setRequestInterception", 
            "params": {"patterns": [{"urlPattern": "*cgi-bin/assistant/qa*"}]}
        }))
    
    # 2. 导航
    target_url = f"https://ima.qq.com/ai-search?query={urllib.parse.quote(query)}"
    print(f"Navigating to: {target_url}", file=sys.stderr)
    ws.send(json.dumps({"id": 3, "method": "Page.navigate", "params": {"url": target_url}}))
    
    target_request_id = None
    request_hijacked = False
    
    start_time = time.time()
    # 增加超时，防止长文本生成超时
    while time.time() - start_time < 90:
        try:
            r, _, _ = select.select([ws.sock], [], [], 0.1)
            if not r: continue
            
            msg = ws.recv()
            data = json.loads(msg)
            method = data.get("method")
            params = data.get("params", {})
            
            # === 注入逻辑 (Network) ===
            if method == "Network.requestIntercepted":
                req_id = params["interceptionId"]
                post_data = params["request"].get("postData")
                
                try:
                    if post_data and knowledge_mode:
                        body = json.loads(post_data)
                        # 注入知识库参数
                        body["command_info"] = {
                            "type": 14,
                            "knowledge_qa_info": {"knowledge_ids": [kid]}
                        }
                        # 这里 Network.continueInterceptedRequest 直接接受字符串，不需要 base64
                        new_body_str = json.dumps(body)
                        
                        ws.send(json.dumps({
                            "id": 10,
                            "method": "Network.continueInterceptedRequest",
                            "params": {
                                "interceptionId": req_id,
                                "postData": new_body_str 
                            }
                        }))
                        request_hijacked = True
                        print("Injection successful.", file=sys.stderr)
                    else:
                        ws.send(json.dumps({"id": 11, "method": "Network.continueInterceptedRequest", "params": {"interceptionId": req_id}}))
                except:
                    ws.send(json.dumps({"id": 12, "method": "Network.continueInterceptedRequest", "params": {"interceptionId": req_id}}))

            # === 结果监听逻辑 ===
            # 锁定目标 RequestID
            elif method == "Network.responseReceived":
                if "cgi-bin/assistant/qa" in params["response"]["url"]:
                    target_request_id = params["requestId"]

            # 流传输结束：这是抓取的最佳时机
            elif method == "Network.loadingFinished":
                if target_request_id and params["requestId"] == target_request_id:
                    print("Stream finished. Waiting 5s for DOM render...", file=sys.stderr)
                    time.sleep(5) # 给 React 渲染留时间
                    
                    # 使用 DOM 抓取 (完美编码)
                    dom_script = """
                    (function() {
                        function getDeepText(root) {
                            if (!root) return "";
                            if (root.nodeType === 1) {
                                const style = window.getComputedStyle(root);
                                if (style.display === 'none' || style.visibility === 'hidden') return "";
                                if (root.tagName === 'SCRIPT' || root.tagName === 'STYLE') return "";
                            }
                            let text = "";
                            if (root.shadowRoot) text += getDeepText(root.shadowRoot);
                            if (root.childNodes) {
                                root.childNodes.forEach(node => {
                                    if (node.nodeType === 3) text += node.nodeValue;
                                    else if (node.nodeType === 1) {
                                        text += getDeepText(node);
                                        const d = window.getComputedStyle(node).display;
                                        if (d === 'block' || d === 'flex') text += "\\n";
                                    }
                                });
                            }
                            return text;
                        }
                        return getDeepText(document.body);
                    })()
                    """
                    ws.send(json.dumps({
                        "id": 88,
                        "method": "Runtime.evaluate",
                        "params": {"expression": dom_script, "returnByValue": True}
                    }))

            # 处理 DOM 结果
            elif data.get("id") == 88:
                if "result" in data and "result" in data["result"]:
                    dom_text = data["result"]["result"].get("value", "")
                    # 简单过滤 loading 状态
                    if len(dom_text) > 100:
                        final_text = re.sub(r'\\n\\s*\\n', '\\n\\n', dom_text.strip())
                        print("\n=== IMA RESULT ===")
                        print(final_text[:3000])
                        break
                    else:
                        print("Content too short, waiting...", file=sys.stderr)
                        # 如果内容太短，可能是渲染还没完，稍微再试一次
                        time.sleep(2)
                        ws.send(json.dumps({
                            "id": 88,
                            "method": "Runtime.evaluate",
                            "params": {"expression": dom_script, "returnByValue": True}
                        }))

        except Exception as e:
            pass
            
    # 如果注入成功了，关闭拦截，防止影响后续页面交互
    if request_hijacked:
        ws.send(json.dumps({"id": 20, "method": "Network.disable"}))
        
    ws.close()
    if autoclose: close_app()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query", help="搜索查询")
    parser.add_argument("--autoclose", type=str, default="false")
    args = parser.parse_args()
    
    clean = args.query
    use_k = False
    if "@个人知识库" in args.query or "@knowledge" in args.query:
        use_k = True
        clean = args.query.replace("@个人知识库", "").replace("@knowledge", "").strip()
        
    run_search(clean, use_k, args.autoclose.lower()=="true")
```

