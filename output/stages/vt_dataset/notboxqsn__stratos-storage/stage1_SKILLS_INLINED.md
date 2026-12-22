---
name: stratos-storage
description: >
  Upload and download files to/from Stratos Decentralized Storage (SDS) network.
  Use when the user wants to store files on Stratos, retrieve files from Stratos,
  upload to decentralized storage, or download from SDS.
version: 1.0.0
metadata:
  openclaw:
    requires:
      env: [STRATOS_SPFS_GATEWAY, STRATOS_NODE_DIR]
      bins: [curl]
    primaryEnv: STRATOS_SPFS_GATEWAY
---

# Stratos Decentralized Storage

## When to use
- User wants to upload a file to Stratos SDS network
- User wants to download a file from Stratos SDS using file hash or share link
- User mentions "Stratos", "SDS", "SPFS", or "decentralized storage upload/download"

## Steps

### Upload a file
1. Verify ppd or SPFS gateway is available
2. Run the upload script: `bash $SKILL_DIR/scripts/upload.sh <file_path>`
3. Return the file hash (CID) to the user

### Download a file
1. Verify ppd or SPFS gateway is available
2. Run the download script: `bash $SKILL_DIR/scripts/download.sh <file_hash_or_cid> <output_path>`
3. Confirm download success

## Examples

Upload: "Upload /tmp/report.pdf to Stratos"
→ Run: bash scripts/upload.sh /tmp/report.pdf
→ Output: File uploaded. CID: Qm...xxx

Download: "Download file Qm...xxx from Stratos to ~/Downloads/"
→ Run: bash scripts/download.sh Qm...xxx ~/Downloads/report.pdf
→ Output: File downloaded to ~/Downloads/report.pdf

## Constraints
- Always confirm file path with user before uploading
- Never overwrite existing files without user confirmation
- Verify SDS node is running before operations
- Large files may take significant time; inform user of progress

## [Additional Markdown]

### docs/setup-guide-en.md

# Stratos SDS Resource Node Setup Guide

## Prerequisites

- ppd v0.12.11 installed (verify with `ppd version`)
- Go 1.19+
- Stable network connection
- STOS tokens (for node activation)

## 1. Initialize the Node

```bash
mkdir -p ~/rsnode && cd ~/rsnode
ppd config -w -p
```

Interactive prompts:

| Prompt | Description |
|--------|-------------|
| Wallet nickname | A name for your wallet, e.g. `main1` |
| Password | Wallet password (enter twice to confirm) |
| BIP39 mnemonic | Press Enter to generate a new wallet; paste 24 words to recover an existing one |
| HD-path | Press Enter for default `m/44'/606'/0'/0/0` |
| P2P key password | Password for the P2P key |
| P2P generation method | Select `1) From the wallet` |

**Important: Back up your 24-word mnemonic phrase. It cannot be recovered if lost.**

## 2. Configuration Reference

The configuration file is located at `~/rsnode/config/config.toml`.

### [version]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `app_ver` | `12` | Application version number |
| `min_app_ver` | `11` | Minimum compatible version; connections from lower versions are rejected |
| `show` | `"v0.12.11"` | Version display string |

### [blockchain]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `chain_id` | `"stratos-1"` | Chain ID; `stratos-1` for mainnet |
| `gas_adjustment` | `1.5` | Gas estimation multiplier |
| `insecure` | `false` | Whether to use unencrypted connection |
| `grpc_server` | `"grpc.thestratos.org:443"` | Chain gRPC endpoint |

### [home]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `accounts_path` | `"./accounts"` | Directory for wallet and P2P key files |
| `download_path` | `"./download"` | Directory for downloaded files |
| `peers_path` | `"./peers"` | Directory for peer list |
| `storage_path` | `"./storage"` | Directory for stored files |

### [keys]

| Parameter | Description |
|-----------|-------------|
| `p2p_address` | P2P address (`stsds` prefix), auto-generated during init |
| `p2p_password` | P2P key password |
| `wallet_address` | Wallet address (`st` prefix), auto-generated during init |
| `wallet_password` | Wallet password |
| `beneficiary_address` | Address for receiving mining rewards; defaults to `wallet_address` |

### [node]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `debug` | `false` | Enable debug logging |
| `max_disk_usage` | `7629394` | Maximum disk usage in MB; adjust based on available disk space |

### [node.connectivity] (Key Section)

| Parameter | Default | Description |
|-----------|---------|-------------|
| `internal` | `false` | Whether the node is on an internal network. Set to `true` for local testing |
| `network_address` | `""` | **Required.** External IP address. Use `127.0.0.1` for local testing |
| `network_port` | `"18081"` | Main communication port; must be open to the internet |
| `metrics_port` | `"18152"` | Prometheus metrics port |
| `rpc_port` | `"18252"` | JSON-RPC API port |
| `rpc_namespaces` | `"user,owner"` | RPC namespaces to enable |

### [node.connectivity.seed_meta_node]

| Parameter | Description |
|-----------|-------------|
| `p2p_address` | Initial meta node P2P address |
| `p2p_public_key` | Initial meta node public key |
| `network_address` | Initial meta node network address |

> Defaults point to official meta nodes. Usually no changes needed.

### [streaming]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `internal_port` | `"18452"` | SPFS internal HTTP port (used by the OpenClaw plugin) |
| `rest_port` | `"18552"` | REST API port |

### [traffic]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `log_interval` | `10` | Traffic logging interval in seconds |
| `max_connections` | `1000` | Maximum concurrent connections |
| `max_download_rate` | `0` | Download rate limit (0 = unlimited) |
| `max_upload_rate` | `0` | Upload rate limit (0 = unlimited) |

### [monitor]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `tls` | `false` | Enable TLS |
| `cert_file_path` | `""` | TLS certificate path |
| `key_file_path` | `""` | TLS private key path |
| `port` | `"18352"` | Monitor WebSocket port |
| `allowed_origins` | `"localhost"` | IPs allowed to connect to monitor |

### [web_server]

| Parameter | Default | Description |
|-----------|---------|-------------|
| `path` | `"./web"` | Web server files directory |
| `port` | `"18652"` | Web server port |
| `token_on_startup` | `false` | Auto-enter monitor token on startup |

## 3. Essential Configuration Changes

After initialization, edit the config file:

```bash
vim ~/rsnode/config/config.toml
```

**Must change:**

```toml
[node.connectivity]
# For local testing
internal = true
network_address = '127.0.0.1'

# For a public node, use your external IP
# internal = false
# network_address = 'YOUR_PUBLIC_IP'
```

**Recommended:**

```toml
[node]
# Adjust based on available disk (in MB), example for 500GB
max_disk_usage = 512000
```

## 4. Start the Node

```bash
# Recommended: use tmux to keep it running in background
tmux new -s rsnode
cd ~/rsnode
ppd start
```

## 5. Activate the Node

Open ppd terminal in a separate session:

```bash
cd ~/rsnode
ppd terminal
```

Run the following commands in order:

```
# 1. Register to meta node
rp

# 2. Stake and activate (minimum 1600 STOS)
activate 1600stos 0.01stos

# 3. Start mining
startmining
```

> Ensure your wallet has sufficient STOS tokens before activation.

## 6. Port Summary

| Port | Purpose |
|------|---------|
| 18081 | Main communication (must be open) |
| 18152 | Prometheus metrics |
| 18252 | JSON-RPC API |
| 18352 | Monitor WebSocket |
| 18452 | SPFS HTTP API (used by OpenClaw plugin) |
| 18552 | REST API |
| 18652 | Web management UI |

## 7. FAQ

**Q: How do I check my wallet address?**
Run `wallets` in ppd terminal.

**Q: Node can't connect?**
Verify port 18081 is open in your firewall and `network_address` is correct.

**Q: OpenClaw plugin connection failed?**
Confirm the `streaming.internal_port` (default 18452) is accessible, and check `STRATOS_SPFS_GATEWAY` in `skill.json`.

### docs/setup-guide-zh.md

# Stratos SDS Resource Node 配置指南

## 前提条件

- ppd v0.12.11 已安装（`ppd version` 验证）
- Go 1.19+
- 稳定的网络连接
- STOS 代币（用于节点激活）

## 一、初始化节点

```bash
mkdir -p ~/rsnode && cd ~/rsnode
ppd config -w -p
```

交互过程说明：

| 提示 | 说明 |
|------|------|
| Wallet nickname | 钱包昵称，如 `main1` |
| Password | 钱包密码（输入两次确认） |
| BIP39 mnemonic | 直接回车 = 生成新钱包；粘贴 24 词 = 恢复已有钱包 |
| HD-path | 回车使用默认值 `m/44'/606'/0'/0/0` |
| P2P key password | P2P 密钥密码 |
| P2P generation method | 选 `1) From the wallet` |

**重要：请务必备份 24 个助记词，丢失后无法恢复钱包。**

## 二、配置文件详解

配置文件位于 `~/rsnode/config/config.toml`。

### [version] 版本信息

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `app_ver` | `12` | 应用版本号 |
| `min_app_ver` | `11` | 最低兼容版本，低于此版本的节点连接将被拒绝 |
| `show` | `"v0.12.11"` | 版本显示字符串 |

### [blockchain] 区块链连接

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `chain_id` | `"stratos-1"` | 链 ID，主网为 `stratos-1` |
| `gas_adjustment` | `1.5` | Gas 估算倍数 |
| `insecure` | `false` | 是否使用非加密连接 |
| `grpc_server` | `"grpc.thestratos.org:443"` | 链的 gRPC 端点 |

### [home] 路径配置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `accounts_path` | `"./accounts"` | 钱包和 P2P 密钥文件目录 |
| `download_path` | `"./download"` | 下载文件存放目录 |
| `peers_path` | `"./peers"` | 节点对等列表目录 |
| `storage_path` | `"./storage"` | 文件存储目录 |

### [keys] 密钥配置

| 参数 | 说明 |
|------|------|
| `p2p_address` | P2P 地址（`stsds` 前缀），初始化时自动生成 |
| `p2p_password` | P2P 密钥密码 |
| `wallet_address` | 钱包地址（`st` 前缀），初始化时自动生成 |
| `wallet_password` | 钱包密码 |
| `beneficiary_address` | 挖矿收益接收地址，默认与 `wallet_address` 相同 |

### [node] 节点设置

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `debug` | `false` | 是否启用调试日志 |
| `max_disk_usage` | `7629394` | 最大磁盘使用量（MB），根据实际磁盘空间调整 |

### [node.connectivity] 网络连接（需要重点配置）

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `internal` | `false` | 是否运行在内网。本地测试设为 `true` |
| `network_address` | `""` | **必填**，节点的外网 IP 地址。内网测试用 `127.0.0.1` |
| `network_port` | `"18081"` | 主通信端口，必须对外开放 |
| `metrics_port` | `"18152"` | Prometheus 指标端口 |
| `rpc_port` | `"18252"` | JSON-RPC API 端口 |
| `rpc_namespaces` | `"user,owner"` | RPC 启用的命名空间 |

### [node.connectivity.seed_meta_node] 种子节点

| 参数 | 说明 |
|------|------|
| `p2p_address` | 初始 Meta 节点的 P2P 地址 |
| `p2p_public_key` | 初始 Meta 节点的公钥 |
| `network_address` | 初始 Meta 节点的网络地址 |

> 默认值指向官方 Meta 节点，一般不需要修改。

### [streaming] 流媒体/SPFS 端口

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `internal_port` | `"18452"` | SPFS 内部 HTTP 服务端口（即 OpenClaw 插件使用的 API 端口） |
| `rest_port` | `"18552"` | REST API 端口 |

### [traffic] 流量控制

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `log_interval` | `10` | 流量日志记录间隔（秒） |
| `max_connections` | `1000` | 最大并发连接数 |
| `max_download_rate` | `0` | 下载速率限制（0 = 不限） |
| `max_upload_rate` | `0` | 上传速率限制（0 = 不限） |

### [monitor] 监控面板

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `tls` | `false` | 是否启用 TLS |
| `cert_file_path` | `""` | TLS 证书路径 |
| `key_file_path` | `""` | TLS 私钥路径 |
| `port` | `"18352"` | 监控 WebSocket 端口 |
| `allowed_origins` | `"localhost"` | 允许连接监控的 IP 列表 |

### [web_server] Web 管理界面

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `path` | `"./web"` | Web 文件目录 |
| `port` | `"18652"` | Web 服务端口 |
| `token_on_startup` | `false` | 启动时自动输入监控 Token |

## 三、关键配置修改

初始化完成后，根据实际情况修改以下参数：

```bash
vim ~/rsnode/config/config.toml
```

**必须修改：**

```toml
[node.connectivity]
# 如果是本地测试
internal = true
network_address = '127.0.0.1'

# 如果是公网节点，填写外网 IP
# internal = false
# network_address = 'YOUR_PUBLIC_IP'
```

**建议修改：**

```toml
[node]
# 根据磁盘空间调整（单位 MB），以下为 500GB
max_disk_usage = 512000
```

## 四、启动节点

```bash
# 推荐使用 tmux 保持后台运行
tmux new -s rsnode
cd ~/rsnode
ppd start
```

## 五、激活节点

在另一个终端打开 ppd 交互界面：

```bash
cd ~/rsnode
ppd terminal
```

依次执行：

```
# 1. 注册到 Meta 节点
rp

# 2. 质押激活（最低 1600 STOS）
activate 1600stos 0.01stos

# 3. 开始挖矿
startmining
```

> 激活前需要确保钱包内有足够的 STOS 代币。可通过交易所购买或向他人获取。

## 六、端口汇总

| 端口 | 用途 |
|------|------|
| 18081 | 主通信端口（必须开放） |
| 18152 | Prometheus 指标 |
| 18252 | JSON-RPC API |
| 18352 | 监控 WebSocket |
| 18452 | SPFS HTTP API（OpenClaw 插件使用） |
| 18552 | REST API |
| 18652 | Web 管理界面 |

## 七、常见问题

**Q: 如何查看钱包地址？**
在 ppd terminal 中执行 `wallets` 命令。

**Q: 节点无法连接？**
检查防火墙是否放行了 18081 端口，`network_address` 是否正确。

**Q: OpenClaw 插件连接失败？**
确认 `streaming.internal_port`（默认 18452）端口可访问，并检查 `skill.json` 中 `STRATOS_SPFS_GATEWAY` 配置。


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "notboxqsn",
  "slug": "stratos-storage",
  "displayName": "stratos-storage",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770949141028,
    "commit": "https://github.com/openclaw/skills/commit/fb115e819c03388018ef1775dc76d27b0b614443"
  },
  "history": []
}
```

### scripts/download.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Stratos SDS Download Script
# Usage: download.sh <file_hash_or_cid> <output_path>

SPFS_GATEWAY="${STRATOS_SPFS_GATEWAY:-http://localhost:18452}"
NODE_DIR="${STRATOS_NODE_DIR:-$HOME/rsnode}"

if [ $# -lt 2 ]; then
    echo "ERROR: Missing arguments"
    echo "Usage: download.sh <file_hash_or_cid> <output_path>"
    exit 1
fi

FILE_HASH="$1"
OUTPUT_PATH="$2"

# Resolve ~ in path
OUTPUT_PATH="${OUTPUT_PATH/#\~/$HOME}"

# Check if output file already exists
if [ -e "$OUTPUT_PATH" ]; then
    echo "ERROR: Output path already exists: $OUTPUT_PATH"
    echo "Please choose a different output path or confirm overwrite."
    exit 1
fi

# Ensure output directory exists
OUTPUT_DIR=$(dirname "$OUTPUT_PATH")
if [ ! -d "$OUTPUT_DIR" ]; then
    mkdir -p "$OUTPUT_DIR"
    echo "Created output directory: $OUTPUT_DIR"
fi

echo "Downloading: $FILE_HASH"
echo "Destination: $OUTPUT_PATH"

# Try SPFS HTTP API first
try_spfs_download() {
    local http_code
    http_code=$(curl -s -w "%{http_code}" -X POST \
        "${SPFS_GATEWAY}/api/v0/get?arg=${FILE_HASH}" \
        -o "$OUTPUT_PATH" 2>/dev/null)

    if [ "$http_code" = "200" ] && [ -f "$OUTPUT_PATH" ] && [ -s "$OUTPUT_PATH" ]; then
        local file_size
        file_size=$(stat -f%z "$OUTPUT_PATH" 2>/dev/null || stat -c%s "$OUTPUT_PATH" 2>/dev/null || echo "unknown")
        echo "SUCCESS: File downloaded via SPFS API"
        echo "Size: $file_size bytes"
        echo "Saved to: $OUTPUT_PATH"
        return 0
    else
        # Clean up partial download
        rm -f "$OUTPUT_PATH"
        return 1
    fi
}

# Fallback to ppd CLI
try_ppd_download() {
    if ! command -v ppd &>/dev/null; then
        echo "ERROR: ppd command not found in PATH"
        return 1
    fi

    local node_dir
    node_dir="${NODE_DIR/#\~/$HOME}"

    if [ ! -d "$node_dir" ]; then
        echo "ERROR: Node directory not found: $node_dir"
        return 1
    fi

    local output
    output=$(cd "$node_dir" && ppd terminal get "$FILE_HASH" "$OUTPUT_PATH" 2>&1)
    local exit_code=$?

    if [ $exit_code -eq 0 ] && [ -f "$OUTPUT_PATH" ]; then
        local file_size
        file_size=$(stat -f%z "$OUTPUT_PATH" 2>/dev/null || stat -c%s "$OUTPUT_PATH" 2>/dev/null || echo "unknown")
        echo "SUCCESS: File downloaded via ppd CLI"
        echo "Size: $file_size bytes"
        echo "Saved to: $OUTPUT_PATH"
        echo "$output"
        return 0
    else
        echo "ERROR: ppd download failed (exit code: $exit_code)"
        echo "$output"
        rm -f "$OUTPUT_PATH"
        return 1
    fi
}

# Try SPFS first, fall back to ppd
echo "Attempting SPFS API download..."
if try_spfs_download; then
    exit 0
fi

echo "SPFS API unavailable, falling back to ppd CLI..."
if try_ppd_download; then
    exit 0
fi

echo "ERROR: Both SPFS API and ppd CLI failed. Please check that your Stratos SDS node is running."
exit 1
```

### scripts/upload.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Stratos SDS Upload Script
# Usage: upload.sh <file_path>

SPFS_GATEWAY="${STRATOS_SPFS_GATEWAY:-http://localhost:18452}"
NODE_DIR="${STRATOS_NODE_DIR:-$HOME/rsnode}"

if [ $# -lt 1 ]; then
    echo "ERROR: Missing file path argument"
    echo "Usage: upload.sh <file_path>"
    exit 1
fi

FILE_PATH="$1"

# Resolve ~ in path
FILE_PATH="${FILE_PATH/#\~/$HOME}"

if [ ! -f "$FILE_PATH" ]; then
    echo "ERROR: File not found: $FILE_PATH"
    exit 1
fi

FILE_SIZE=$(stat -f%z "$FILE_PATH" 2>/dev/null || stat -c%s "$FILE_PATH" 2>/dev/null || echo "unknown")
FILE_NAME=$(basename "$FILE_PATH")
echo "Uploading: $FILE_NAME ($FILE_SIZE bytes)"

# Try SPFS HTTP API first
try_spfs_upload() {
    local response
    response=$(curl -s -w "\n%{http_code}" -X POST \
        -F "file=@${FILE_PATH}" \
        "${SPFS_GATEWAY}/api/v0/add" 2>/dev/null)

    local http_code
    http_code=$(echo "$response" | tail -1)
    local body
    body=$(echo "$response" | sed '$d')

    if [ "$http_code" = "200" ]; then
        local cid
        cid=$(echo "$body" | grep -o '"Hash":"[^"]*"' | head -1 | cut -d'"' -f4)
        if [ -n "$cid" ]; then
            echo "SUCCESS: File uploaded via SPFS API"
            echo "CID: $cid"
            return 0
        fi
    fi
    return 1
}

# Fallback to ppd CLI
try_ppd_upload() {
    if ! command -v ppd &>/dev/null; then
        echo "ERROR: ppd command not found in PATH"
        return 1
    fi

    local node_dir
    node_dir="${NODE_DIR/#\~/$HOME}"

    if [ ! -d "$node_dir" ]; then
        echo "ERROR: Node directory not found: $node_dir"
        return 1
    fi

    local output
    output=$(cd "$node_dir" && ppd terminal put "$FILE_PATH" 2>&1)
    local exit_code=$?

    if [ $exit_code -eq 0 ]; then
        echo "SUCCESS: File uploaded via ppd CLI"
        echo "$output"
        # Try to extract file hash from ppd output
        local hash
        hash=$(echo "$output" | grep -oE '[a-fA-F0-9]{64}|Qm[a-zA-Z0-9]{44,}' | head -1)
        if [ -n "$hash" ]; then
            echo "CID: $hash"
        fi
        return 0
    else
        echo "ERROR: ppd upload failed (exit code: $exit_code)"
        echo "$output"
        return 1
    fi
}

# Try SPFS first, fall back to ppd
echo "Attempting SPFS API upload..."
if try_spfs_upload; then
    exit 0
fi

echo "SPFS API unavailable, falling back to ppd CLI..."
if try_ppd_upload; then
    exit 0
fi

echo "ERROR: Both SPFS API and ppd CLI failed. Please check that your Stratos SDS node is running."
exit 1
```

### skill.json

```json
{
  "name": "stratos-storage",
  "description": "Upload and download files to Stratos Decentralized Storage",
  "env": {
    "STRATOS_SPFS_GATEWAY": "http://localhost:18452",
    "STRATOS_RPC_PORT": "18252",
    "STRATOS_NODE_DIR": "~/rsnode"
  },
  "dependencies": ["curl"],
  "install": {
    "darwin": { "command": "brew install curl" },
    "linux": { "command": "apt-get install -y curl" }
  }
}
```

