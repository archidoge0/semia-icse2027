# SKILL.md 元数据格式示例

---
name: openclaw-deploy
description: Build and deploy OpenClaw as Docker images or portable packages
author: zfanmy-梦月儿
version: 1.0.1
homepage: 
license: MIT
keywords:
  - openclaw
  - deploy
  - docker
  - portable
  - backup
  - migration
requires:
  bins:
    - node
    - npm
    - tar
---

# OpenClaw Deploy

Build and deploy OpenClaw as Docker images or portable packages.

## Features

- 🐳 Build Docker images (clean/full versions)
- 📦 Create portable packages for deployment
- 🚀 Deploy to remote servers with one command
- 💾 Backup and restore configurations

## Quick Start

### Build Portable Packages

```bash
# Build both clean and full versions
./scripts/build-portable.sh

# Export for deployment
./scripts/export-portable.sh
```

### Deploy to Remote Server

```bash
# Deploy clean version
./export/deploy.sh user@remote-server clean /opt/openclaw

# Deploy full version
./export/deploy.sh user@remote-server full /opt/openclaw
```

## Directory Structure

```
openclaw-deploy/
├── portable/clean/          # Clean version (no personal data)
├── portable/full/           # Full version (with config)
├── export/                  # Deployment packages
│   ├── openclaw-clean-portable.tar.gz
│   ├── openclaw-full-portable.tar.gz
│   └── deploy.sh
└── scripts/
    ├── build-portable.sh
    ├── export-portable.sh
    └── deploy.sh
```

## Usage on Target Server

```bash
# Install Node.js
./install-node.sh

# Start OpenClaw
cd clean && ./start.sh   # or cd full && ./start.sh

# Access WebUI
open http://localhost:18789
```

## Requirements

- Node.js 22.x
- Docker (optional, for Docker builds)
- curl, rsync (for deployment)

## Configuration

### Environment Variables

You can customize paths using environment variables:

```bash
# OpenClaw installation directory (default: auto-detect)
export OPENCLAW_INSTALL_DIR=/path/to/openclaw

# OpenClaw config directory (default: ~/.openclaw)
export OPENCLAW_CONFIG_DIR=/path/to/.openclaw

# Output directory (default: ./openclaw-portable-output)
export OUTPUT_DIR=/path/to/output
```

### Example with Custom Paths

```bash
export OPENCLAW_INSTALL_DIR=/opt/openclaw
export OPENCLAW_CONFIG_DIR=/opt/config/.openclaw
export OUTPUT_DIR=/tmp/openclaw-packages

./scripts/build-portable.sh
```

## Changelog

### v1.0.1
- Fixed hardcoded paths
- Added environment variable support
- Improved error handling and dependency checks
- Added path validation

### v1.0.0
- Initial release

## Author

zfanmy-梦月儿

## [Additional Markdown]

### README.md

# OpenClaw Docker 部署方案

包含两个版本的 OpenClaw Docker 镜像：

## 📁 目录结构

```
/home/zfanmy/openclaw_docker/
├── base/                  # 基础镜像 Dockerfile
│   └── Dockerfile
├── clean/                 # 纯净版（无个人数据）
│   ├── Dockerfile
│   └── config/
│       └── openclaw.json  # 最小化配置
├── full/                  # 完整版（含 DreamMoon 配置）
│   └── Dockerfile
├── scripts/               # 构建和运行脚本
│   ├── build.sh          # 构建镜像
│   ├── start.sh          # 启动容器
│   ├── stop.sh           # 停止容器
│   ├── export.sh         # 导出镜像
│   └── import.sh         # 导入镜像
├── docker-compose.yml    # Docker Compose 配置
└── export/               # 导出的部署包（构建后生成）
```

## 🚀 快速开始

### 1. 构建镜像

```bash
cd /home/zfanmy/openclaw_docker/scripts

# 构建所有镜像
./build.sh all

# 或单独构建
./build.sh clean   # 仅纯净版
./build.sh full    # 仅完整版
```

### 2. 启动服务

**使用脚本启动：**
```bash
# 启动纯净版（端口 18789）
./start.sh clean

# 启动完整版（端口 18789）
./start.sh full

# 指定端口
./start.sh clean 8080
```

**使用 Docker Compose：**
```bash
cd /home/zfanmy/openclaw_docker

# 启动纯净版
docker-compose up -d openclaw-clean

# 启动完整版（端口 18790）
docker-compose up -d openclaw-full

# 启动全部
docker-compose up -d
```

### 3. 停止服务

```bash
./stop.sh all      # 停止所有
./stop.sh clean    # 仅停止纯净版
./stop.sh full     # 仅停止完整版
```

## 📦 部署到其他服务器

### 导出镜像
```bash
./export.sh
```

导出的文件在 `/home/zfanmy/openclaw_docker/export/`

### 传输到目标服务器
```bash
scp -r /home/zfanmy/openclaw_docker/export/* user@remote-server:/opt/openclaw/
```

### 在目标服务器上导入并运行
```bash
ssh user@remote-server
cd /opt/openclaw
./import.sh
./start.sh clean   # 或 full
```

## 🔧 版本说明

| 版本 | 说明 | 使用场景 |
|------|------|----------|
| **clean** | 纯净版，无个人配置和历史对话 | 新环境部署、共享使用 |
| **full** | 完整版，含 DreamMoon 配置和对话记录 | 迁移现有服务、备份恢复 |

## 📝 配置说明

- **clean 版本**：使用 `clean/config/openclaw.json` 中的最小化配置，需自行配置 API Key 和渠道
- **full 版本**：包含当前所有配置（飞书、网关 token 等），可直接使用

## 🔗 访问地址

启动后访问：
- 本地: http://localhost:18789
- 局域网: http://<服务器IP>:18789

### templates/README.md

# OpenClaw 便携版 v1.0.1

OpenClaw 便携部署包，支持自定义路径配置。

## 版本说明

- **纯净版 (clean)**: 无个人配置，需自行设置
- **完整版 (full)**: 包含完整配置

## 快速开始

### 1. 检查环境
```bash
./check-env.sh
```

### 2. 安装 Node.js（如需要）
```bash
./install-node.sh
```

### 3. 启动服务

**纯净版：**
```bash
cd clean
./start.sh
```

**完整版：**
```bash
cd full
./start.sh
```

## 自定义路径

如需自定义路径，设置环境变量后重新构建：

```bash
export OPENCLAW_INSTALL_DIR=/path/to/openclaw
export OPENCLAW_CONFIG_DIR=/path/to/.openclaw
export OUTPUT_DIR=/path/to/output
./scripts/build-portable.sh
```

## 故障排除

### Node.js 未找到
运行 `./install-node.sh` 安装 Node.js 22.x

### 权限不足
```bash
chmod +x */start.sh install-*.sh check-*.sh
```

## 作者

zfanmy-梦月儿

## 版本

v1.0.1 - 修复硬编码路径，支持环境变量配置


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "zfanmy",
  "slug": "openclaw-deploy",
  "displayName": "Openclaw Deploy",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1771301255757,
    "commit": "https://github.com/openclaw/skills/commit/ce404e8d03b3fec3b95a70fddd9d71b4e1933fe5"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1770486725356,
      "commit": "https://github.com/openclaw/skills/commit/f757116a10532194900e449483eff5aec060e335"
    },
    {
      "version": "1.0.2",
      "publishedAt": 1770141921589,
      "commit": "https://github.com/clawdbot/skills/commit/043157f10368bf40ec7cc3b17f21ca11fb4893b4"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770137704117,
      "commit": "https://github.com/clawdbot/skills/commit/2e8b22e0a3c27284a63789080637ec89e4015bca"
    }
  ]
}
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  openclaw-clean:
    image: openclaw:clean
    container_name: openclaw-clean
    restart: unless-stopped
    ports:
      - "${CLEAN_PORT:-18789}:18789"
    environment:
      - NODE_ENV=production
    networks:
      - openclaw-net

  openclaw-full:
    image: openclaw:full
    container_name: openclaw-full
    restart: unless-stopped
    ports:
      - "${FULL_PORT:-18790}:18789"
    environment:
      - NODE_ENV=production
    volumes:
      - openclaw-workspace:/root/.openclaw/workspace
    networks:
      - openclaw-net

volumes:
  openclaw-workspace:

networks:
  openclaw-net:
    driver: bridge
```

### scripts/build-portable.sh

```shell
#!/bin/bash
# OpenClaw Portable Package Builder v1.0.1
# 支持自定义路径配置

set -e

VERSION="1.0.1"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TEMPLATE_DIR="${SCRIPT_DIR}/../templates"

# 默认配置（可通过环境变量覆盖）
: "${OPENCLAW_INSTALL_DIR:=/home/$(whoami)/.nvm/versions/node/v22.22.0/lib/node_modules/openclaw}"
: "${OPENCLAW_CONFIG_DIR:=/home/$(whoami)/.openclaw}"
: "${OUTPUT_DIR:=$(pwd)/openclaw-portable-output}"
: "${CLEAN_CONFIG_FILE:=${SCRIPT_DIR}/../clean/config/openclaw.json}"

echo "=========================================="
echo "OpenClaw Portable Package Builder v${VERSION}"
echo "=========================================="

# 检查模板目录
if [ ! -d "$TEMPLATE_DIR" ]; then
    echo "❌ 模板目录不存在: $TEMPLATE_DIR"
    exit 1
fi

# 检查依赖
echo ""
echo "🔍 检查依赖..."
if ! command -v cp >/dev/null 2>&1 || ! command -v mkdir >/dev/null 2>&1; then
    echo "❌ 缺少必要工具 (cp, mkdir)"
    exit 1
fi
echo "  ✅ 依赖检查通过"

# 检查源文件
echo ""
echo "📁 检查源文件..."
if [ ! -d "$OPENCLAW_INSTALL_DIR" ]; then
    echo "  ❌ OpenClaw 安装目录不存在: $OPENCLAW_INSTALL_DIR"
    echo "     可通过环境变量设置:"
    echo "     export OPENCLAW_INSTALL_DIR=/path/to/openclaw"
    exit 1
fi
echo "  ✅ OpenClaw 安装目录: $OPENCLAW_INSTALL_DIR"

if [ ! -d "$OPENCLAW_CONFIG_DIR" ]; then
    echo "  ⚠️  配置目录不存在: $OPENCLAW_CONFIG_DIR"
else
    echo "  ✅ 配置目录: $OPENCLAW_CONFIG_DIR"
fi

# 显示配置
echo ""
echo "⚙️  当前配置:"
echo "    OpenClaw 安装: $OPENCLAW_INSTALL_DIR"
echo "    配置目录: $OPENCLAW_CONFIG_DIR"
echo "    输出目录: $OUTPUT_DIR"

# 准备目录
echo ""
echo "🗂️  准备输出目录..."
rm -rf "$OUTPUT_DIR"
mkdir -p "$OUTPUT_DIR/clean/openclaw/app"
mkdir -p "$OUTPUT_DIR/clean/openclaw/.openclaw"
mkdir -p "$OUTPUT_DIR/full/openclaw/app"
mkdir -p "$OUTPUT_DIR/full/openclaw/.openclaw"
echo "  ✅ 目录创建完成"

# 构建纯净版
echo ""
echo "📦 构建纯净版..."
cp -r "$OPENCLAW_INSTALL_DIR"/* "$OUTPUT_DIR/clean/openclaw/app/"
echo "  ✅ 复制 OpenClaw 应用"

if [ -f "$CLEAN_CONFIG_FILE" ]; then
    cp "$CLEAN_CONFIG_FILE" "$OUTPUT_DIR/clean/openclaw/.openclaw/"
    echo "  ✅ 复制纯净版配置"
else
    echo "  ⚠️  使用默认配置"
fi

cp "$TEMPLATE_DIR/start-clean.sh" "$OUTPUT_DIR/clean/start.sh"
chmod +x "$OUTPUT_DIR/clean/start.sh"
echo "  ✅ 创建启动脚本"

# 构建完整版
echo ""
echo "📦 构建完整版..."
cp -r "$OPENCLAW_INSTALL_DIR"/* "$OUTPUT_DIR/full/openclaw/app/"
echo "  ✅ 复制 OpenClaw 应用"

if [ -d "$OPENCLAW_CONFIG_DIR" ]; then
    cp -r "$OPENCLAW_CONFIG_DIR"/* "$OUTPUT_DIR/full/openclaw/.openclaw/" 2>/dev/null || true
    echo "  ✅ 复制完整配置"
else
    echo "  ⚠️  配置目录不存在，跳过"
fi

cp "$TEMPLATE_DIR/start-full.sh" "$OUTPUT_DIR/full/start.sh"
chmod +x "$OUTPUT_DIR/full/start.sh"
echo "  ✅ 创建启动脚本"

# 复制辅助文件
echo ""
echo "📄 创建辅助文件..."
cp "$TEMPLATE_DIR/install-node.sh" "$OUTPUT_DIR/" 2>/dev/null || echo "  ⚠️  install-node.sh 模板不存在"
cp "$TEMPLATE_DIR/check-env.sh" "$OUTPUT_DIR/" 2>/dev/null || echo "  ⚠️  check-env.sh 模板不存在"
cp "$TEMPLATE_DIR/README.md" "$OUTPUT_DIR/" 2>/dev/null || echo "  ⚠️  README.md 模板不存在"
echo "  ✅ 辅助文件创建完成"

# 显示结果
echo ""
echo "=========================================="
echo "✅ 构建完成！"
echo "=========================================="
echo ""
echo "📁 输出目录: $OUTPUT_DIR"
echo ""
echo "文件列表:"
ls -la "$OUTPUT_DIR/" 2>/dev/null || echo "  (目录为空)"
echo ""
echo "目录大小:"
du -sh "$OUTPUT_DIR/clean" "$OUTPUT_DIR/full" 2>/dev/null || true
```

### scripts/export-portable.sh

```shell
#!/bin/bash
# Export portable packages for deployment - 优化版

set -e

# 可通过环境变量自定义路径
: "${PORTABLE_DIR:=$(cd "$(dirname "${BASH_SOURCE[0]}")/../portable" && pwd)}"
: "${OUTPUT_DIR:=$(cd "$(dirname "${BASH_SOURCE[0]}")/../export" && pwd)}"

echo "=========================================="
echo "Exporting OpenClaw Portable Packages"
echo "=========================================="

# 检查源目录
if [ ! -d "$PORTABLE_DIR" ]; then
    echo "❌ 错误: 便携版目录不存在: $PORTABLE_DIR"
    echo "   请先运行 build-portable.sh"
    exit 1
fi

mkdir -p "$OUTPUT_DIR"

# Create clean package
echo ""
echo "📦 Packaging clean version..."
if [ -d "$PORTABLE_DIR/clean" ]; then
    tar -czf "$OUTPUT_DIR/openclaw-clean-portable.tar.gz" -C "$PORTABLE_DIR" clean/
    echo "✅ Clean: openclaw-clean-portable.tar.gz ($(du -h $OUTPUT_DIR/openclaw-clean-portable.tar.gz | cut -f1))"
else
    echo "⚠️  Clean version not found, skipping"
fi

# Create full package
echo ""
echo "📦 Packaging full version..."
if [ -d "$PORTABLE_DIR/full" ]; then
    tar -czf "$OUTPUT_DIR/openclaw-full-portable.tar.gz" -C "$PORTABLE_DIR" full/
    echo "✅ Full: openclaw-full-portable.tar.gz ($(du -h $OUTPUT_DIR/openclaw-full-portable.tar.gz | cut -f1))"
else
    echo "⚠️  Full version not found, skipping"
fi

# Create deployment script
cat > "$OUTPUT_DIR/deploy.sh" <>>> "$OUTPUT_DIR/README.md" << 'EOF'
# OpenClaw 部署包

## 文件说明

- `openclaw-clean-portable.tar.gz` - 纯净版
- `openclaw-full-portable.tar.gz` - 完整版含配置
- `install-node.sh` - Node.js 安装脚本
- `deploy.sh` - 远程部署脚本

## 部署步骤

### 1. 在目标服务器安装 Node.js
```bash
./install-node.sh
```

### 2. 解压并启动
```bash
# 纯净版
tar -xzf openclaw-clean-portable.tar.gz
cd clean
./start.sh

# 完整版
tar -xzf openclaw-full-portable.tar.gz
cd full
./start.sh
```

### 3. 或使用部署脚本
```bash
./deploy.sh user@remote-server clean /opt/openclaw
./deploy.sh user@remote-server full /opt/openclaw
```

## 访问服务
- WebUI: http://localhost:18789

## 版本信息
- 版本: v1.0.1
- 作者: zfanmy-梦月儿
EOF

echo ""
echo "=========================================="
echo "Export completed!"
echo ""
echo "Files in: $OUTPUT_DIR"
ls -lh "$OUTPUT_DIR" 2>/dev/null || echo "No files exported"
echo ""
echo "Deploy example:"
echo "  cd $OUTPUT_DIR"
echo "  ./deploy.sh user@remote clean /opt/openclaw"
echo "=========================================="
```

### scripts/import.sh

```shell
#!/bin/bash
# Import OpenClaw Docker Images
# Usage: ./import.sh

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=========================================="
echo "Importing OpenClaw Docker Images"
echo "=========================================="

if [ -f "$SCRIPT_DIR/openclaw-clean.tar.gz" ]; then
    echo ""
    echo "📦 Importing openclaw:clean..."
    gunzip -c "$SCRIPT_DIR/openclaw-clean.tar.gz" | docker load
    echo "✅ Imported: openclaw:clean"
fi

if [ -f "$SCRIPT_DIR/openclaw-full.tar.gz" ]; then
    echo ""
    echo "📦 Importing openclaw:full..."
    gunzip -c "$SCRIPT_DIR/openclaw-full.tar.gz" | docker load
    echo "✅ Imported: openclaw:full"
fi

echo ""
echo "=========================================="
echo "Import completed!"
echo ""
echo "Run './start.sh clean' or './start.sh full' to start"
echo "=========================================="
```

### scripts/start.sh

```shell
#!/bin/bash
# Start OpenClaw Docker Container
# Usage: ./start.sh [clean|full] [port]

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VERSION="${2:-clean}"
PORT="${3:-18789}"

if [ -z "$VERSION" ] || [[ ! "$VERSION" =~ ^(clean|full)$ ]]; then
    echo "Usage: $0 [clean|full] [port]"
    echo ""
    echo "Options:"
    echo "  clean  - Start clean version (no personal data)"
    echo "  full   - Start full version (with DreamMoon config & history)"
    echo ""
    echo "Example:"
    echo "  $0 clean      # Start clean version on port 18789"
    echo "  $0 full 8080  # Start full version on port 8080"
    exit 1
fi

CONTAINER_NAME="openclaw-$VERSION"

echo "=========================================="
echo "Starting OpenClaw $VERSION version"
echo "Port: $PORT"
echo "=========================================="

# Stop existing container if running
if docker ps -a --format '{{.Names}}' | grep -q "^$CONTAINER_NAME$"; then
    echo "🛑 Stopping existing container: $CONTAINER_NAME"
    docker stop "$CONTAINER_NAME" 2>/dev/null || true
    docker rm "$CONTAINER_NAME" 2>/dev/null || true
fi

# Prepare volume mounts
if [ "$VERSION" == "full" ]; then
    # For full version, mount workspace for persistence
    mkdir -p /home/zfanmy/openclaw_data/workspace
    VOLUME_MOUNTS="-v /home/zfanmy/openclaw_data/workspace:/root/.openclaw/workspace"
else
    VOLUME_MOUNTS=""
fi

# Run container
docker run -d \
    --name "$CONTAINER_NAME" \
    --restart unless-stopped \
    -p "$PORT:18789" \
    -e NODE_ENV=production \
    $VOLUME_MOUNTS \
    "openclaw:$VERSION"

echo ""
echo "✅ Container started: $CONTAINER_NAME"
echo ""
echo "Access URLs:"
echo "  - WebUI: http://localhost:$PORT"
echo "  - LAN:   http://$(hostname -I | awk '{print $1}'):$PORT"
echo ""
echo "Logs: docker logs -f $CONTAINER_NAME"
echo "Stop: docker stop $CONTAINER_NAME"
echo "=========================================="
```

### scripts/stop.sh

```shell
#!/bin/bash
# Stop OpenClaw Docker Container
# Usage: ./stop.sh [clean|full|all]

set -e

VERSION="${1:-all}"

stop_container() {
    local name="$1"
    if docker ps -a --format '{{.Names}}' | grep -q "^$name$"; then
        echo "🛑 Stopping: $name"
        docker stop "$name" 2>/dev/null || true
        docker rm "$name" 2>/dev/null || true
        echo "✅ $name stopped"
    else
        echo "ℹ️  $name not running"
    fi
}

echo "=========================================="
echo "Stopping OpenClaw Containers"
echo "=========================================="

case "$VERSION" in
    clean)
        stop_container "openclaw-clean"
        ;;
    full)
        stop_container "openclaw-full"
        ;;
    all)
        stop_container "openclaw-clean"
        stop_container "openclaw-full"
        ;;
    *)
        echo "Usage: $0 [clean|full|all]"
        exit 1
        ;;
esac

echo "=========================================="
```

### templates/check-env.sh

```shell
#!/bin/bash
# 环境检查脚本

echo "=========================================="
echo "OpenClaw 环境检查"
echo "=========================================="

# 检查 Node.js
if command -v node >/dev/null 2>&1; then
    echo "✅ Node.js: $(node --version)"
else
    echo "❌ Node.js 未安装"
    exit 1
fi

# 检查 OpenClaw
if command -v openclaw >/dev/null 2>&1; then
    echo "✅ OpenClaw: $(openclaw --version)"
else
    echo "⚠️  OpenClaw 可能未安装（便携版可忽略）"
fi

echo ""
echo "目录结构:"
ls -la ./clean/ ./full/ 2>/dev/null || echo "  未找到 clean/full 目录"

echo ""
echo "✅ 检查完成"
```

### templates/install-node.sh

```shell
#!/bin/bash
# Node.js 安装脚本

echo "=========================================="
echo "Node.js 22.22.0 安装"
echo "=========================================="

# 检查是否已安装
if command -v node >/dev/null 2>&1; then
    echo "✅ Node.js 已安装: $(node --version)"
    exit 0
fi

# 安装 NVM
if ! command -v nvm >/dev/null 2>&1; then
    echo "📦 安装 NVM..."
    curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.0/install.sh | bash
    export NVM_DIR="$HOME/.nvm"
    [ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
fi

# 安装 Node.js
echo "📦 安装 Node.js 22.22.0..."
nvm install 22.22.0
nvm use 22.22.0

node --version
npm --version

echo "✅ Node.js 安装完成！"
```

### templates/start-clean.sh

```shell
#!/bin/bash
# OpenClaw Clean Version Startup Script

SCRIPT="$(cd "$(dirname "$0")" && pwd)/openclaw"

# 查找 Node.js
if command -v node >/dev/null 2>&1; then
    NODE_CMD="node"
elif [ -x "$SCRIPT/../node/bin/node" ]; then
    NODE_CMD="$SCRIPT/../node/bin/node"
elif [ -x "$HOME/.nvm/versions/node/v22.22.0/bin/node" ]; then
    NODE_CMD="$HOME/.nvm/versions/node/v22.22.0/bin/node"
else
    echo "❌ 错误: 未找到 Node.js"
    echo "   请先安装 Node.js 22.x: ./install-node.sh"
    exit 1
fi

# 检查应用
if [ ! -f "$SCRIPT/app/openclaw.mjs" ]; then
    echo "❌ 错误: OpenClaw 应用文件不存在"
    exit 1
fi

mkdir -p "$SCRIPT/.openclaw/workspace"
export OPENCLAW_CONFIG="$SCRIPT/.openclaw/openclaw.json"

echo "🚀 启动 OpenClaw (纯净版)..."
echo "   配置文件: $OPENCLAW_CONFIG"
echo "   Node.js: $NODE_CMD"
echo ""
exec "$NODE_CMD" "$SCRIPT/app/openclaw.mjs" gateway start "$@"
```

### templates/start-full.sh

```shell
#!/bin/bash
# OpenClaw Full Version Startup Script

SCRIPT="$(cd "$(dirname "$0")" && pwd)/openclaw"

# 查找 Node.js
if command -v node >/dev/null 2>&1; then
    NODE_CMD="node"
elif [ -x "$SCRIPT/../node/bin/node" ]; then
    NODE_CMD="$SCRIPT/../node/bin/node"
elif [ -x "$HOME/.nvm/versions/node/v22.22.0/bin/node" ]; then
    NODE_CMD="$HOME/.nvm/versions/node/v22.22.0/bin/node"
else
    echo "❌ 错误: 未找到 Node.js"
    echo "   请先安装 Node.js 22.x: ./install-node.sh"
    exit 1
fi

# 检查应用
if [ ! -f "$SCRIPT/app/openclaw.mjs" ]; then
    echo "❌ 错误: OpenClaw 应用文件不存在"
    exit 1
fi

export OPENCLAW_CONFIG="$SCRIPT/.openclaw/openclaw.json"

echo "🚀 启动 OpenClaw (完整版)..."
echo "   配置文件: $OPENCLAW_CONFIG"
echo "   Node.js: $NODE_CMD"
echo ""
exec "$NODE_CMD" "$SCRIPT/app/openclaw.mjs" gateway start "$@"
```

