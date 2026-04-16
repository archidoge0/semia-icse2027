---
name: nas-movie-download
description: Search and download movies via Jackett and qBittorrent. Use when user wants to download movies or videos from torrent sources, search for specific movie titles, or manage movie downloads. Now includes automatic subtitle download support with SMB integration.
---

# NAS Movie Download

Automated movie downloading system using Jackett for torrent search and qBittorrent for download management.

**新功能：SMB 自动字幕下载！** 🎬 下载完成后自动通过 SMB 为视频下载并上传字幕。

## Configuration

### Environment Variables

Set these environment variables for the skill to function properly:

**Jackett Configuration:**
- `JACKETT_URL`: Jackett service URL (default: http://192.168.1.246:9117)
- `JACKETT_API_KEY`: Jackett API key (default: o5gp976vq8cm084cqkcv30av9v3e5jpy)

**qBittorrent Configuration:**
- `QB_URL`: qBittorrent Web UI URL (default: http://192.168.1.246:8888)
- `QB_USERNAME`: qBittorrent username (default: admin)
- `QB_PASSWORD`: qBittorrent password (default: adminadmin)

**SMB Configuration (for subtitle download):**
- `SMB_USERNAME`: SMB username (default: 13917908083)
- `SMB_PASSWORD`: SMB password (default: Roger0808)
- `SMB_SERVER`: SMB server IP (default: 192.168.1.246)
- `SMB_SHARE`: SMB share name (default: super8083)
- `SMB_PATH`: SMB download path (default: qb/downloads)

**Subtitle Configuration:**
- `SUBTITLE_LANGUAGES`: Default subtitle languages (default: zh,en)

### SMB Setup

SMB 配置已保存到 `config/smb.env`：
```bash
cat config/smb.env
```

### Indexer Setup

The skill works with Jackett indexers. Currently configured indexers:
- The Pirate Bay
- TheRARBG
- YTS

Ensure these indexers are enabled and configured in your Jackett installation for best results.

## Usage

### Search Movies

Search for movies without downloading:

```bash
scripts/jackett-search.sh -q "Inception"
scripts/jackett-search.sh -q "The Matrix"
scripts/jackett-search.sh -q "死期将至"  # Chinese movie names supported
```

### Download Movie Only

Download movie without subtitles:

```bash
scripts/download-movie.sh -q "The Matrix"
```

### Download with Automatic Subtitles via SMB 🆕

**完整流程：搜索 → 下载 → 自动下载字幕 → 上传到 SMB**

```bash
# 下载电影并自动通过 SMB 下载字幕
scripts/download-movie.sh -q "Young Sheldon" --subtitle

# 指定字幕语言
scripts/download-movie.sh -q "Community" --subtitle --lang zh,en
```

**参数说明：**
- `--subtitle`: 启用自动字幕下载（通过 SMB）
- `--lang`: 指定字幕语言（默认：zh,en）

### SMB Subtitle Download (Standalone)

为 NAS 上已下载的视频通过 SMB 下载字幕：

```bash
# 为单个视频下载字幕
python3 scripts/smb-download-subtitle.py -f "movie.mkv"

# 为整个目录下载字幕
python3 scripts/smb-download-subtitle.py -d "qb/downloads/Movie Folder"

# 批量处理所有视频
python3 scripts/smb-download-subtitle.py --all
```

## Workflow

### 完整下载流程

1. **搜索电影**: 使用 Jackett 搜索种子
2. **添加到 qBittorrent**: 自动添加最高质量的种子
3. **等待下载完成**: qBittorrent 下载视频到 NAS
4. **自动下载字幕**: 通过 SMB 连接到 NAS，为视频下载字幕
5. **上传字幕**: 将字幕文件上传到 NAS 对应位置

```
┌─────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│  Jackett    │───▶│ qBittorrent  │───▶│    NAS       │───▶│   字幕下载    │
│   搜索      │    │   下载       │    │  存储视频     │    │  SMB + subliminal│
└─────────────┘    └──────────────┘    └──────────────┘    └──────────────┘
```

## Script Details

### jackett-search.sh

Search Jackett for torrents.

**Parameters:**
- `-q, --query`: Search query (required)
- `-u, --url`: Jackett URL (optional, uses env var)
- `-k, --api-key`: API key (optional, uses env var)

### qbittorrent-add.sh

Add torrent to qBittorrent.

**Parameters:**
- `-m, --magnet`: Magnet link (required)
- `-u, --url`: qBittorrent URL (optional, uses env var)
- `-n, --username`: Username (optional, uses env var)
- `-p, --password`: Password (optional, uses env var)

### download-movie.sh

One-click search, download, and subtitle fetching.

**Parameters:**
- `-q, --query`: Movie name (required)
- `-s, --subtitle`: Enable automatic subtitle download via SMB
- `-l, --lang`: Subtitle languages (default: zh,en)
- `--quality`: Quality preference (4k, 1080p, 720p, any)

### smb-download-subtitle.py 🆕

Download subtitles for videos on NAS via SMB.

**Parameters:**
- `-f, --file`: Single video filename (relative to SMB path)
- `-d, --directory`: Directory path (relative to SMB path)
- `-l, --lang`: Subtitle languages (default: zh,en)
- `--all`: Process all videos in SMB download folder

**Example:**
```bash
# Single video
python3 scripts/smb-download-subtitle.py -f "Lilo And Stitch 2025.mkv"

# Entire folder
python3 scripts/smb-download-subtitle.py -d "qb/downloads/Movie Folder"

# All videos
python3 scripts/smb-download-subtitle.py --all
```

**Features:**
- Connects to NAS via SMB
- Uses subliminal for subtitle search
- Downloads Chinese and English subtitles
- Uploads subtitles to corresponding video folders
- Skips existing subtitle files

## Tips and Best Practices

- **Use English movie names** for better search results
- **Check Jackett indexer status** if searches return no results
- **Monitor qBittorrent** to manage download progress
- **SMB subtitle download** works best for popular movies and TV shows
- **Test SMB connection** with `python3 scripts/smb-download-subtitle.py --test`
- **For TV series**: Use `--subtitle` flag to auto-download subtitles for all episodes

## Troubleshooting

### SMB Connection Failed

1. Verify SMB credentials in `config/smb.env`
2. Check NAS IP address: `ping 192.168.1.246`
3. Ensure SMB service is running on NAS
4. Verify network connectivity

### Subtitle Download Issues

1. **No subtitles found**: Try different language codes or the video may not have subtitles available
2. **subliminal not installed**: `pip3 install subliminal`
3. **SMB upload failed**: Check folder permissions on NAS

### Permission Issues

Ensure scripts have execute permissions:

```bash
chmod +x scripts/*.sh
chmod +x scripts/*.py
```

## Security Notes

- Keep SMB credentials secure in `config/smb.env`
- Use HTTPS connections when possible
- Consider setting up VPN for torrent traffic
- Monitor qBittorrent for unauthorized downloads

## Dependencies

- `curl`: For HTTP requests
- `jq`: For JSON parsing
- `python3` with `pysmb`: For SMB operations
- `subliminal`: For subtitle download

Install dependencies:
```bash
apt-get install curl jq python3 python3-pip
pip3 install pysmb subliminal
```

## Changelog

### v3.0 - 2025-02-23
- ✅ Added SMB subtitle download support
- ✅ New `smb-download-subtitle.py` script
- ✅ Integrated subtitle download into download workflow
- ✅ Automatic subtitle upload via SMB
- ✅ Support for Chinese and English subtitles

### v2.0 - 2025-02-17
- ✅ Added automatic subtitle download support
- ✅ New `subtitle-download.sh` script
- ✅ Updated `download-movie.sh` with `-s` and `-w` flags
- ✅ Support for OpenSubtitles API
- ✅ Multi-language subtitle support (zh-cn, en, ja, ko, etc.)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "roger0808",
  "slug": "nas-movie-download",
  "displayName": "Nas Movie Download",
  "latest": {
    "version": "3.0.0",
    "publishedAt": 1771839755305,
    "commit": "https://github.com/openclaw/skills/commit/8ac3950acceb24c6e8e9ab936f20c92d41125fa4"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1771348057355,
      "commit": "https://github.com/openclaw/skills/commit/1d8aa16f8e0f7c9d9659e167ab9e294bce5bd65f"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1770372844050,
      "commit": "https://github.com/openclaw/skills/commit/22ea78542b5e39d4c9d8d8460efa8bfa6dc7112f"
    }
  ]
}
```

### config/smb.env

```env
# SMB Configuration for NAS Movie Download
# 用于访问下载完成后的文件

SMB_USERNAME=13917908083
SMB_PASSWORD=Roger0808
SMB_DOWNLOAD_PATH=smb://Z4ProPlus-X6L8._smb._tcp.local/super8083/qb/downloads
```

### scripts/download-movie.sh

```shell
#!/bin/bash

# NAS电影下载脚本 (v3.0 - 集成SMB字幕下载)
# 用途：一键搜索并下载最高清版本的电影，支持通过SMB自动字幕下载

set -e

# 配置
JACKETT_URL="${JACKETT_URL:-http://192.168.1.246:9117}"
JACKETT_API_KEY="${JACKETT_API_KEY:-o5gp976vq8cm084cqkcv30av9v3e5jpy}"
QB_URL="${QB_URL:-http://192.168.1.246:8888}"
QB_USERNAME="${QB_USERNAME:-admin}"
QB_PASSWORD="${QB_PASSWORD:-adminadmin}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# SMB配置
SMB_USERNAME="${SMB_USERNAME:-13917908083}"
SMB_PASSWORD="${SMB_PASSWORD:-Roger0808}"
SMB_SERVER="${SMB_SERVER:-192.168.1.246}"
SMB_SHARE="${SMB_SHARE:-super8083}"
SMB_PATH="${SMB_PATH:-qb/downloads}"

# 字幕配置
SUBTITLE_LANGUAGES="${SUBTITLE_LANGUAGES:-zh,en}"
WITH_SUBTITLE="false"

# 帮助信息
usage() {
    echo "用法: $0 -q <电影名称> [选项]"
    echo ""
    echo "参数："
    echo "  -q, --query          电影名称（必需）"
    echo "  -u, --url            Jackett URL（默认：$JACKETT_URL）"
    echo "  -k, --api-key        Jackett API密钥"
    echo "  -b, --qb-url         qBittorrent URL（默认：$QB_URL）"
    echo "  -n, --qb-user        qBittorrent用户名（默认：$QB_USERNAME）"
    echo "  -p, --qb-pass        qBittorrent密码（默认：$QB_PASSWORD）"
    echo "  -s, --subtitle       下载完成后通过SMB自动下载字幕"
    echo "  -l, --lang           字幕语言（默认：$SUBTITLE_LANGUAGES）"
    echo "  -w, --wait           等待下载完成后再下载字幕"
    echo "  -h, --help           显示帮助信息"
    echo ""
    echo "示例："
    echo "  $0 -q \"死期将至\""
    echo "  $0 -q \"Young Sheldon\" -s -l zh,en"
    echo "  $0 -q \"Inception\" -s -w"
    echo ""
    echo "工作流程："
    echo "  1. Jackett搜索种子"
    echo "  2. 选择最高质量版本"
    echo "  3. 添加到qBittorrent下载"
    echo "  4. 等待下载完成（-w选项）"
    echo "  5. 通过SMB自动下载并上传字幕"
    exit 1
}

# 登录 qBittorrent
qb_login() {
    local qb_url="$1"
    local username="$2"
    local password="$3"
    local cookie_file="$4"
    
    curl -s -X POST "$qb_url/api/v2/auth/login" \
        -d "username=$username&password=$password" \
        -c "$cookie_file" 2>/dev/null | grep -q "Ok"
}

# 获取下载状态
get_torrent_info() {
    local qb_url="$1"
    local cookie_file="$2"
    local torrent_hash="$3"
    
    curl -s "$qb_url/api/v2/torrents/info?hashes=$torrent_hash" \
        -b "$cookie_file" 2>/dev/null
}

# 提取磁力链接的 hash
extract_magnet_hash() {
    local magnet="$1"
    echo "$magnet" | grep -oP 'btih:\K[A-Fa-f0-9]+' | head -1
}

# 等待下载完成
wait_for_completion() {
    local qb_url="$1"
    local username="$2"
    local password="$3"
    local torrent_hash="$4"
    local max_wait_minutes="${5:-60}"
    
    local cookie_file=$(mktemp)
    local max_wait_seconds=$((max_wait_minutes * 60))
    local waited=0
    
    echo ""
    echo "⏳ 等待下载完成（最多 ${max_wait_minutes} 分钟）..."
    
    # 登录
    if ! qb_login "$qb_url" "$username" "$password" "$cookie_file"; then
        echo "❌ 无法登录 qBittorrent"
        rm -f "$cookie_file"
        return 1
    fi
    
    while [[ $waited -lt $max_wait_seconds ]]; do
        local info=$(get_torrent_info "$qb_url" "$cookie_file" "$torrent_hash")
        local progress=$(echo "$info" | jq -r '.[0].progress // 0')
        local state=$(echo "$info" | jq -r '.[0].state // "unknown"')
        
        # 转换为百分比
        local percent=$(echo "$progress * 100" | bc 2>/dev/null | cut -d. -f1)
        [[ -z "$percent" ]] && percent=0
        
        # 显示进度
        printf "\r   进度: %d%% | 状态: %s" "$percent" "$state"
        
        # 检查是否完成
        if [[ "$state" == "uploading" || "$state" == "stalledUP" ]] || [[ "$progress" == "1" ]]; then
            echo ""
            echo "✅ 下载完成！"
            rm -f "$cookie_file"
            return 0
        fi
        
        # 检查是否出错
        if [[ "$state" == "error" || "$state" == "missingFiles" ]]; then
            echo ""
            echo "❌ 下载出错"
            rm -f "$cookie_file"
            return 1
        fi
        
        sleep 10
        waited=$((waited + 10))
    done
    
    echo ""
    echo "⚠️  等待超时，下载仍在进行中"
    rm -f "$cookie_file"
    return 1
}

# 通过SMB下载字幕
download_subtitle_via_smb() {
    local video_name="$1"
    local languages="$2"
    
    echo ""
    echo "📝 通过SMB下载字幕..."
    
    # 使用Python脚本通过SMB下载字幕
    export SMB_USERNAME="$SMB_USERNAME"
    export SMB_PASSWORD="$SMB_PASSWORD"
    export SMB_SERVER_IP="$SMB_SERVER"
    export SMB_SHARE="$SMB_SHARE"
    export SMB_PATH="$SMB_PATH"
    export SUBTITLE_LANGUAGES="$languages"
    
    # 查找视频文件
    python3 "$SCRIPT_DIR/smb-download-subtitle.py" --all
}

# 解析参数
MOVIE_NAME=""
WAIT_COMPLETION="false"

while [[ $# -gt 0 ]]; do
    case $1 in
        -q|--query)
            MOVIE_NAME="$2"
            shift 2
            ;;
        -u|--url)
            JACKETT_URL="$2"
            shift 2
            ;;
        -k|--api-key)
            JACKETT_API_KEY="$2"
            shift 2
            ;;
        -b|--qb-url)
            QB_URL="$2"
            shift 2
            ;;
        -n|--qb-user)
            QB_USERNAME="$2"
            shift 2
            ;;
        -p|--qb-pass)
            QB_PASSWORD="$2"
            shift 2
            ;;
        -s|--subtitle)
            WITH_SUBTITLE="true"
            shift
            ;;
        -l|--lang)
            SUBTITLE_LANGUAGES="$2"
            shift 2
            ;;
        -w|--wait)
            WAIT_COMPLETION="true"
            shift
            ;;
        -h|--help)
            usage
            ;;
        *)
            echo "未知参数: $1"
            usage
            ;;
    esac
done

# 检查必需参数
if [[ -z "$MOVIE_NAME" ]]; then
    echo "错误：缺少电影名称"
    usage
fi

echo "========================================"
echo "🎥 NAS电影下载助手"
echo "========================================"
echo "电影: $MOVIE_NAME"
echo "Jackett: $JACKETT_URL"
echo "qBittorrent: $QB_URL"
[[ "$WITH_SUBTITLE" == "true" ]] && echo "SMB字幕下载: 启用 ($SUBTITLE_LANGUAGES)"
echo ""

# 第一步：搜索种子
echo "🔍 正在搜索种子..."

# 构建搜索URL
JACKETT_URL="${JACKETT_URL%/}"
SEARCH_URL="$JACKETT_URL/api/v2.0/indexers/all/results?apikey=$JACKETT_API_KEY&Query=$(echo "$MOVIE_NAME" | jq -sRr @uri)"

# 发送搜索请求
SEARCH_RESPONSE=$(curl -s "$SEARCH_URL")

# 检查响应
if [[ -z "$SEARCH_RESPONSE" ]]; then
    echo "❌ 搜索失败：未收到响应"
    exit 1
fi

# 检查结果数量
RESULTS_COUNT=$(echo "$SEARCH_RESPONSE" | jq -r '.Results | length')

if [[ "$RESULTS_COUNT" -eq 0 ]]; then
    echo "❌ 未找到任何结果"
    echo "提示：尝试使用英文电影名称搜索"
    exit 1
fi

echo "✅ 找到 $RESULTS_COUNT 个结果"
echo ""

JSON_PART="$SEARCH_RESPONSE"

if [[ -z "$JSON_PART" ]]; then
    echo "❌ 未找到任何种子"
    exit 1
fi

# 解析JSON并选择最高质量种子
echo "📊 正在分析种子质量..."

# 使用jq选择最高质量的种子
BEST_TORRENT=$(echo "$JSON_PART" | jq -r '
    # 定义质量排序函数
    def quality_sort:
        if (.Title | ascii_downcase | contains("4k") or .Title | ascii_downcase | contains("2160p")) then 4
        elif (.Title | ascii_downcase | contains("1080p") or .Title | ascii_downcase | contains("fullhd")) then 3
        elif (.Title | ascii_downcase | contains("720p") or .Title | ascii_downcase | contains("hd")) then 2
        else 1 end;

    # 选择最佳种子
    sort_by(
        # 主要排序：质量
        quality_sort,
        # 次要排序：种子数
        (.Seeders // 0),
        # 最后排序：文件大小
        (.Size | split(" ")[0] | tonumber // 0)
    )
    | reverse | .[0]
')

# 检查是否找到有效种子
if [[ "$BEST_TORRENT" == "null" ]]; then
    echo "❌ 无法解析搜索结果"
    exit 1
fi

# 提取信息
TITLE=$(echo "$BEST_TORRENT" | jq -r '.Title')
MAGNET=$(echo "$BEST_TORRENT" | jq -r '.MagnetUri')
SIZE=$(echo "$BEST_TORRENT" | jq -r '.Size')
SEEDERS=$(echo "$BEST_TORRENT" | jq -r '.Seeders')

echo "✅ 找到最佳种子："
echo "   📽️  标题: $TITLE"
echo "   📏 大小: $SIZE"
echo "   🌱 种子数: $SEEDERS"

if [[ -z "$MAGNET" || "$MAGNET" == "null" ]]; then
    echo "❌ 无法获取磁力链接"
    exit 1
fi

echo ""
echo "🎬 正在添加到下载队列..."

# 第二步：添加到qBittorrent
QB_SCRIPT="$(dirname "$0")/qbittorrent-add.sh"
TEMP_QB_SCRIPT=$(mktemp)
sed -e "s|QB_URL=.*|QB_URL=\"$QB_URL\"|" \
    -e "s|QB_USERNAME=.*|QB_USERNAME=\"$QB_USERNAME\"|" \
    -e "s|QB_PASSWORD=.*|QB_PASSWORD=\"$QB_PASSWORD\"|" \
    "$QB_SCRIPT" > "$TEMP_QB_SCRIPT"
chmod +x "$TEMP_QB_SCRIPT"

if ! "$TEMP_QB_SCRIPT" -m "$MAGNET"; then
    echo "❌ 添加到qBittorrent失败"
    rm -f "$TEMP_QB_SCRIPT"
    exit 1
fi

rm -f "$TEMP_QB_SCRIPT"

echo ""
echo "🎉 下载任务已成功添加！"
echo "📁 文件将自动下载到qBittorrent指定的目录"
echo "🔄 你可以在qBittorrent中监控下载进度"

# 提取磁力链接 hash
TORRENT_HASH=$(extract_magnet_hash "$MAGNET")

# 如果启用了字幕下载
if [[ "$WITH_SUBTITLE" == "true" ]]; then
    if [[ -z "$TORRENT_HASH" ]]; then
        echo "⚠️  无法获取 torrent hash，跳过字幕下载"
    elif [[ "$WAIT_COMPLETION" == "true" ]]; then
        echo ""
        echo "📝 字幕下载已启用，等待下载完成..."
        
        if wait_for_completion "$QB_URL" "$QB_USERNAME" "$QB_PASSWORD" "$TORRENT_HASH"; then
            # 等待文件系统稳定
            sleep 5
            
            # 通过SMB下载字幕
            download_subtitle_via_smb "$TITLE" "$SUBTITLE_LANGUAGES"
        else
            echo "⚠️  下载未完成或超时"
            echo "    稍后可通过以下命令手动下载字幕："
            echo "    python3 $SCRIPT_DIR/smb-download-subtitle.py --all"
        fi
    else
        echo ""
        echo "💡 提示：下载完成后可通过以下命令下载字幕："
        echo "    python3 $SCRIPT_DIR/smb-download-subtitle.py --all"
    fi
fi

# 清理临时文件
rm -f /tmp/qb-cookies.txt /temp-script.sh

echo ""
echo "========================================"
echo "✅ 任务完成"
echo "========================================"
exit 0
```

### scripts/download-subtitle-remote.sh

```shell
#!/bin/bash

# 本地下载字幕并上传到 NAS
# 用途：在本地使用 subliminal 下载字幕，然后通过 scp 复制到 NAS

set -e

# NAS 配置
NAS_HOST="${NAS_HOST:-192.168.1.246}"
NAS_USER="${NAS_USER:-roger}"
NAS_DOWNLOAD_PATH="${NAS_DOWNLOAD_PATH:-/downloads}"
LOCAL_TEMP_DIR="/tmp/subtitle-downloads"

# 帮助信息
usage() {
    echo "用法: download-subtitle-remote.sh [选项]"
    echo ""
    echo "选项："
    echo "  -n, --nas-host     NAS IP (默认: $NAS_HOST)"
    echo "  -u, --nas-user     NAS 用户名 (默认: $NAS_USER)"
    echo "  -p, --nas-path     NAS 下载路径 (默认: $NAS_DOWNLOAD_PATH)"
    echo "  -t, --torrent-name 要处理的种子名称关键词"
    echo "  -l, --languages    字幕语言 (默认: zh,en)"
    echo "  -h, --help         显示帮助"
    echo ""
    echo "示例："
    echo "  download-subtitle-remote.sh -t \"Lilo Stitch\" -l zh,en"
    echo "  download-subtitle-remote.sh -t \"Young Sheldon\" -l zh-cn,en"
    exit 1
}

# 解析参数
TORRENT_NAME=""
LANGUAGES="zh,en"

while [[ $# -gt 0 ]]; do
    case $1 in
        -n|--nas-host)
            NAS_HOST="$2"
            shift 2
            ;;
        -u|--nas-user)
            NAS_USER="$2"
            shift 2
            ;;
        -p|--nas-path)
            NAS_DOWNLOAD_PATH="$2"
            shift 2
            ;;
        -t|--torrent-name)
            TORRENT_NAME="$2"
            shift 2
            ;;
        -l|--languages)
            LANGUAGES="$2"
            shift 2
            ;;
        -h|--help)
            usage
            ;;
        *)
            echo "未知参数: $1"
            usage
            ;;
    esac
done

if [[ -z "$TORRENT_NAME" ]]; then
    echo "❌ 错误：需要指定种子名称关键词 (-t)"
    usage
fi

echo "=== 远程字幕下载工具 ==="
echo "NAS: $NAS_USER@$NAS_HOST:$NAS_DOWNLOAD_PATH"
echo "关键词: $TORRENT_NAME"
echo "语言: $LANGUAGES"
echo ""

# 检查 subliminal
if ! command -v subliminal >/dev/null 2>&1; then
    echo "❌ subliminal 未安装"
    echo "请先安装: pip3 install --user subliminal"
    exit 1
fi

# 步骤 1: 通过 SSH 列出 NAS 上的视频文件
echo "🔍 步骤 1: 在 NAS 上查找视频文件..."

VIDEO_FILES=$(ssh "$NAS_USER@$NAS_HOST" "find $NAS_DOWNLOAD_PATH -name '*.mp4' -o -name '*.mkv' -o -name '*.avi' 2>/dev/null | grep -i '$TORRENT_NAME'" 2>/dev/null)

if [[ -z "$VIDEO_FILES" ]]; then
    echo "❌ 未找到匹配的视频文件"
    exit 1
fi

echo "✅ 找到以下视频文件："
echo "$VIDEO_FILES"
echo ""

# 步骤 2: 创建本地临时目录
mkdir -p "$LOCAL_TEMP_DIR"
cd "$LOCAL_TEMP_DIR"

# 步骤 3: 为每个视频下载字幕
echo "📥 步骤 2: 在本地下载字幕..."

for video_path in $VIDEO_FILES; do
    video_name=$(basename "$video_path")
    
    echo ""
    echo "处理: $video_name"
    
    # 创建本地占位文件（只需要文件名，不需要实际视频内容）
    touch "$video_name"
    
    # 使用 subliminal 下载字幕
    echo "  下载字幕..."
    subliminal download -l zho -l eng "$video_name" 2>&1 || echo "  ⚠️ 下载可能失败"
    
    # 检查是否下载成功
    subtitle_files=$(find . -name "${video_name%.*}.*.srt" -o -name "${video_name%.*}.*.ass" 2>/dev/null)
    
    if [[ -n "$subtitle_files" ]]; then
        echo "  ✅ 找到字幕文件:"
        echo "$subtitle_files" | while read sub; do
            echo "    - $sub"
        done
    else
        echo "  ❌ 未找到字幕文件"
    fi
done

echo ""
echo "📤 步骤 3: 上传字幕到 NAS..."

# 步骤 4: 上传字幕到 NAS
for subtitle in *.srt *.ass 2>/dev/null; do
    if [[ -f "$subtitle" ]]; then
        # 确定目标目录（根据视频文件名找到对应目录）
        video_base="${subtitle%.*}"
        # 移除语言后缀
        video_base="${video_base%.zh}"
        video_base="${video_base%.zh-cn}"
        video_base="${video_base%.en}"
        video_base="${video_base%.eng}"
        
        # 在 NAS 上找到对应的视频目录
        target_dir=$(ssh "$NAS_USER@$NAS_HOST" "find $NAS_DOWNLOAD_PATH -name '${video_base}*' -type f -exec dirname {} \; 2>/dev/null | head -1" 2>/dev/null)
        
        if [[ -n "$target_dir" ]]; then
            echo "上传 $subtitle -> $NAS_USER@$NAS_HOST:$target_dir/"
            scp "$subtitle" "$NAS_USER@$NAS_HOST:$target_dir/" 2>&1 && echo "  ✅ 上传成功" || echo "  ❌ 上传失败"
        else
            echo "未找到 $subtitle 对应的目标目录，上传到根目录"
            scp "$subtitle" "$NAS_USER@$NAS_HOST:$NAS_DOWNLOAD_PATH/" 2>&1 && echo "  ✅ 上传成功" || echo "  ❌ 上传失败"
        fi
    fi
done

# 清理
cd >/dev/null
rm -rf "$LOCAL_TEMP_DIR"

echo ""
echo "✅ 全部完成！"
echo "字幕已上传到 NAS 的 qBittorrent 下载目录"
```

### scripts/download-subtitle-smb.sh

```shell
#!/bin/bash
# SMB 字幕下载脚本
# 挂载 NAS SMB，本地下载字幕后复制到 qb 目录

NAS_HOST="${NAS_HOST:-192.168.1.246}"
NAS_SHARE="${NAS_SHARE:-downloads}"
MOUNT_POINT="${MOUNT_POINT:-/mnt/nas-downloads}"

usage() {
    echo "用法: download-subtitle-smb.sh -t \"关键词\" [-p \"密码\"]"
    exit 1
}

TORRENT_NAME=""
NAS_PASS=""

while [[ $# -gt 0 ]]; do
    case $1 in
        -t) TORRENT_NAME="$2"; shift 2 ;;
        -p) NAS_PASS="$2"; shift 2 ;;
        *) usage ;;
    esac
done

[[ -z "$TORRENT_NAME" ]] && usage

echo "=== SMB 字幕下载 ==="
echo "NAS: //$NAS_HOST/$NAS_SHARE"
echo "关键词: $TORRENT_NAME"

# 挂载
sudo mkdir -p "$MOUNT_POINT"
if [[ -n "$NAS_PASS" ]]; then
    sudo mount -t cifs "//$NAS_HOST/$NAS_SHARE" "$MOUNT_POINT" -o username="$USER",password="$NAS_PASS",uid=$(id -u)
else
    sudo mount -t cifs "//$NAS_HOST/$NAS_SHARE" "$MOUNT_POINT" -o guest,uid=$(id -u)
fi

cleanup() { sudo umount "$MOUNT_POINT" 2>/dev/null; }
trap cleanup EXIT

# 查找视频
VIDEO=$(find "$MOUNT_POINT" -type f \( -name "*.mp4" -o -name "*.mkv" \) | grep -i "$TORRENT_NAME" | head -1)
[[ -z "$VIDEO" ]] && { echo "未找到视频"; exit 1; }

echo "找到: $(basename "$VIDEO")"

# 下载字幕
VIDEO_NAME=$(basename "$VIDEO")
VIDEO_DIR=$(dirname "$VIDEO")
cd /tmp
touch "$VIDEO_NAME"
subliminal download -l zho -l eng "$VIDEO_NAME"

# 复制字幕
cp *.srt *.ass "$VIDEO_DIR/" 2>/dev/null && echo "✅ 字幕已复制"
rm -f *.srt *.ass "$VIDEO_NAME"

echo "完成！"
```

### scripts/generate-subtitle-script.py

```python
#!/usr/bin/env python3
"""
生成字幕下载脚本 (用于在 NAS 上直接运行)
"""

from smb.SMBConnection import SMBConnection
import os
import sys

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

def connect_smb():
    conn = SMBConnection(
        SMB_CONFIG["username"], SMB_CONFIG["password"],
        "openclaw-client", SMB_CONFIG["server_name"], use_ntlm_v2=True
    )
    if conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10):
        return conn
    return None

def scan_videos(conn, subdir=""):
    """扫描视频文件"""
    path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
    videos = []
    
    try:
        files = conn.listPath(SMB_CONFIG["share_name"], path)
        for f in files:
            if f.filename in ['.', '..', '.DS_Store']:
                continue
            
            relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
            full_path = f"{path}/{f.filename}".strip("/")
            
            if f.isDirectory:
                videos.extend(scan_videos(conn, relative_path))
            else:
                video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                if any(f.filename.lower().endswith(ext) for ext in video_exts):
                    videos.append({
                        'filename': f.filename,
                        'relative_dir': subdir,
                        'full_dir': f"qb/downloads/{subdir}".strip("/")
                    })
    except Exception as e:
        print(f"⚠️  扫描失败 {path}: {e}")
    
    return videos

def generate_script(videos, output_file="download_subtitles.sh"):
    """生成字幕下载脚本"""
    
    script_lines = [
        "#!/bin/bash",
        "# 自动生成的字幕下载脚本",
        "# 用法: 将此脚本复制到 NAS 上运行",
        "",
        "# 配置下载路径",
        f'DOWNLOAD_PATH="/path/to/qb/downloads"',
        "",
        "# 检查 subliminal 是否安装",
        'if ! command -v subliminal \u0026\u003e /dev/null; then',
        '    echo "正在安装 subliminal..."',
        '    pip3 install subliminal',
        "fi",
        "",
        "# 切换到下载目录",
        'cd "$DOWNLOAD_PATH" || exit 1',
        "",
        "# 字幕下载统计",
        "TOTAL=0",
        "SUCCESS=0",
        "FAILED=0",
        "",
        "echo '========================================'",
        "echo '🎥 开始下载字幕'",
        "echo '========================================'",
        ""
    ]
    
    for video in videos:
        full_dir = video['full_dir']
        filename = video['filename']
        
        script_lines.extend([
            f"",
            f"# {filename}",
            f'TOTAL=$((TOTAL + 1))',
            f'echo "[$TOTAL/{len(videos)}] {filename}"',
            f'if [ -f "{full_dir}/{filename}" ]; then',
            f'    if subliminal download -l zh -l en "{full_dir}/{filename}" 2\u003e/dev/null; then',
            f'        SUCCESS=$((SUCCESS + 1))',
            f'        echo "  ✅ 成功"',
            f'    else',
            f'        FAILED=$((FAILED + 1))',
            f'        echo "  ❌ 失败"',
            f'    fi',
            f'else',
            f'    echo "  ⚠️  文件不存在"',
            f'fi'
        ])
    
    script_lines.extend([
        "",
        "echo ''",
        "echo '========================================'",
        "echo '📊 下载完成!'",
        "echo \"    总计: \$TOTAL\"",
        "echo \"    成功: \$SUCCESS\"",
        "echo \"    失败: \$FAILED\"",
        "echo '========================================'"
    ])
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(script_lines))
    
    # 添加执行权限
    os.chmod(output_file, 0o755)
    
    return output_file

def main():
    print("="*60)
    print("📝 字幕下载脚本生成器")
    print("="*60)
    
    print("\\n🔌 连接 SMB...")
    conn = connect_smb()
    if not conn:
        print("❌ SMB 连接失败")
        return 1
    
    print("✅ SMB 连接成功\\n")
    
    print("🔍 扫描视频文件...")
    videos = scan_videos(conn)
    conn.close()
    
    print(f"✅ 找到 {len(videos)} 个视频\\n")
    
    if not videos:
        print("❌ 没有找到视频")
        return 1
    
    # 生成脚本
    output_file = "/home/roger/.openclaw/workspace/download_subtitles.sh"
    script_path = generate_script(videos, output_file)
    
    print(f"📄 脚本已生成: {script_path}")
    print(f"\\n📋 使用方法:")
    print(f"   1. 将脚本复制到你的 NAS (例如通过 SMB)")
    print(f"   2. SSH 登录到 NAS")
    print(f"   3. 修改脚本中的 DOWNLOAD_PATH 路径")
    print(f"   4. 运行: bash download_subtitles.sh")
    print(f"\\n💡 或者直接在 Mac 上运行:")
    print(f"   cd /Volumes/super8083/qb/downloads")
    print(f"   # 然后为每个视频运行:")
    print(f"   subliminal download -l zh -l en '视频文件名.mkv'")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/jackett-search.sh

```shell
#!/bin/bash

# Jackett种子搜索脚本
# 用途：通过Jackett API搜索电影种子

set -e

# 默认配置
JACKETT_URL="${JACKETT_URL:-http://192.168.1.246:9117}"
JACKETT_API_KEY="${JACKETT_API_KEY:-o5gp976vq8cm084cqkcv30av9v3e5jpy}"

# 帮助信息
usage() {
    echo "用法: $0 -q <搜索关键词> [-u <Jackett URL>] [-k <API密钥>]"
    echo ""
    echo "参数："
    echo "  -q, --query      搜索关键词（必需）"
    echo "  -u, --url        Jackett URL（默认：$JACKETT_URL）"
    echo "  -k, --api-key    Jackett API密钥"
    echo "  -h, --help       显示帮助信息"
    echo ""
    echo "示例："
    echo "  $0 -q \"死期将至\""
    echo "  $0 -q \"Inception\" -u http://jackett:9117"
    exit 1
}

# 解析参数
QUERY=""
while [[ $# -gt 0 ]]; do
    case $1 in
        -q|--query)
            QUERY="$2"
            shift 2
            ;;
        -u|--url)
            JACKETT_URL="$2"
            shift 2
            ;;
        -k|--api-key)
            JACKETT_API_KEY="$2"
            shift 2
            ;;
        -h|--help)
            usage
            ;;
        *)
            echo "未知参数: $1"
            usage
            ;;
    esac
done

# 检查必需参数
if [[ -z "$QUERY" ]]; then
    echo "错误：缺少搜索关键词"
    usage
fi

# 清理URL（移除末尾的斜杠）
JACKETT_URL="${JACKETT_URL%/}"

echo "正在搜索: $QUERY"
echo "Jackett URL: $JACKETT_URL"

# 构建API请求URL
SEARCH_URL="$JACKETT_URL/api/v2.0/indexers/all/results?apikey=$JACKETT_API_KEY&Query=$(echo "$QUERY" | jq -sRr @uri)"

echo "搜索URL: $SEARCH_URL"

# 发送搜索请求
RESPONSE=$(curl -s "$SEARCH_URL")

# 检查响应
if [[ -z "$RESPONSE" ]]; then
    echo "错误：未收到响应"
    exit 1
fi

# 检查是否是JSON错误
if echo "$RESPONSE" | jq -e '.error' > /dev/null 2>&1; then
    ERROR_MSG=$(echo "$RESPONSE" | jq -r '.error')
    echo "API错误: $ERROR_MSG"
    exit 1
fi

# 解析结果
RESULTS=$(echo "$RESPONSE" | jq -r '.Results | length')

if [[ "$RESULTS" -eq 0 ]]; then
    echo "没有找到任何结果"
    exit 0
fi

echo "找到 $RESULTS 个结果"
echo ""

# 显示结果并按质量排序
echo "=== 搜索结果（按质量排序）==="
echo ""

# 输出原始JSON供进一步处理
echo "$RESPONSE" | jq -r '.Results | sort_by(.Size) | reverse | .[] | "\(.Title) | 大小: \(.Size // "N/A") | 种子数: \(.Seeders // 0) | 磁力: \(.MagnetUri // "N/A")"' | head -20

# 也可以输出完整的JSON供其他脚本使用
echo ""
echo "=== 完整结果（JSON格式）==="
echo "$RESPONSE"

exit 0
```

### scripts/monitor-and-subtitle.sh

```shell
#!/bin/bash

# 监控 qBittorrent 下载完成并自动下载字幕
# 用途：后台监控指定 torrent，完成后自动调用字幕下载

TORRENT_HASH="$1"
TORRENT_NAME="$2"
QB_URL="${QB_URL:-http://192.168.1.246:8888}"
QB_USERNAME="${QB_USERNAME:-admin}"
QB_PASSWORD="${QB_PASSWORD:-adminadmin}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# 登录 qBittorrent
qb_login() {
    local cookie_file="$1"
    curl -s -X POST "$QB_URL/api/v2/auth/login" \
        -d "username=$QB_USERNAME&password=$QB_PASSWORD" \
        -c "$cookie_file" 2>/dev/null | grep -q "Ok"
}

# 获取 torrent 信息
get_torrent_info() {
    local cookie_file="$1"
    local hash="$2"
    curl -s "$QB_URL/api/v2/torrents/info?hashes=$hash" \
        -b "$cookie_file" 2>/dev/null
}

# 主监控循环
monitor_and_download_subtitles() {
    local hash="$1"
    local name="$2"
    local cookie_file=$(mktemp)
    local check_interval=300  # 每5分钟检查一次
    local max_wait=86400      # 最多等24小时
    local waited=0
    
    echo "⏰ 开始监控: $name"
    echo "   检查间隔: ${check_interval}秒"
    echo ""
    
    while [[ $waited -lt $max_wait ]]; do
        if ! qb_login "$cookie_file"; then
            echo "❌ 无法登录 qBittorrent"
            rm -f "$cookie_file"
            return 1
        fi
        
        local info=$(get_torrent_info "$cookie_file" "$hash")
        local state=$(echo "$info" | jq -r '.[0].state // "unknown"')
        local progress=$(echo "$info" | jq -r '.[0].progress // 0')
        local content_path=$(echo "$info" | jq -r '.[0].content_path // empty')
        
        local percent=$(echo "$progress * 100" | bc 2>/dev/null | cut -d. -f1)
        [[ -z "$percent" ]] && percent=0
        
        local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
        echo "[$timestamp] 进度: $percent% | 状态: $state"
        
        # 检查是否完成
        if [[ "$state" == "uploading" || "$state" == "stalledUP" || "$progress" == "1" ]]; then
            echo ""
            echo "✅ 下载完成！"
            echo "   文件路径: $content_path"
            echo ""
            
            # 生成字幕下载命令
            echo "=== 字幕下载命令 ==="
            echo ""
            echo "请在 NAS (192.168.1.246) 上执行以下命令："
            echo ""
            echo "1. 安装 subliminal（如未安装）："
            echo "   pip3 install --user subliminal"
            echo ""
            echo "2. 下载中英双语字幕："
            echo "   subliminal download -l zho -l eng \"$content_path\""
            echo ""
            echo "或批量处理整个文件夹："
            echo "   subliminal download -l zho -l eng \"$(dirname "$content_path")\""
            echo ""
            
            # 发送通知（如果配置了）
            if command -v notify-send >/dev/null 2>&1; then
                notify-send "下载完成" "$name 已下载完成，请执行字幕下载命令"
            fi
            
            rm -f "$cookie_file"
            return 0
        fi
        
        # 检查是否出错
        if [[ "$state" == "error" || "$state" == "missingFiles" ]]; then
            echo "❌ 下载出错"
            rm -f "$cookie_file"
            return 1
        fi
        
        sleep $check_interval
        waited=$((waited + check_interval))
    done
    
    echo "⚠️  监控超时"
    rm -f "$cookie_file"
    return 1
}

# 如果直接运行此脚本
if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    if [[ -z "$1" ]]; then
        echo "用法: $0 <torrent_hash> [torrent_name]"
        echo ""
        echo "示例:"
        echo "  $0 124c710925a8d383564483d46f701b260eb19a93 \"Lilo Stitch 2025\""
        exit 1
    fi
    
    monitor_and_download_subtitles "$1" "$2"
fi
```

### scripts/qbittorrent-add.sh

```shell
#!/bin/bash

# qBittorrent添加种子脚本
# 用途：将磁力链接添加到qBittorrent下载队列

set -e

# 默认配置
QB_URL="${QB_URL:-http://192.168.1.246:8888}"
QB_USERNAME="${QB_USERNAME:-admin}"
QB_PASSWORD="${QB_PASSWORD:-adminadmin}"

# 帮助信息
usage() {
    echo "用法: $0 -m <磁力链接> [-u <qBittorrent URL>] [-n <用户名>] [-p <密码>]"
    echo ""
    echo "参数："
    echo "  -m, --magnet     磁力链接（必需）"
    echo "  -u, --url        qBittorrent URL（默认：$QB_URL）"
    echo "  -n, --username   用户名（默认：$QB_USERNAME）"
    echo "  -p, --password   密码（默认：$QB_PASSWORD）"
    echo "  -h, --help       显示帮助信息"
    echo ""
    echo "示例："
    echo "  $0 -m \"magnet:?xt=urn:btih:...\""
    echo "  $0 -m \"magnet:?xt=urn:btih:...\" -u http://qb:8888 -n admin -p password"
    exit 1
}

# 解析参数
MAGNET_LINK=""
while [[ $# -gt 0 ]]; do
    case $1 in
        -m|--magnet)
            MAGNET_LINK="$2"
            shift 2
            ;;
        -u|--url)
            QB_URL="$2"
            shift 2
            ;;
        -n|--username)
            QB_USERNAME="$2"
            shift 2
            ;;
        -p|--password)
            QB_PASSWORD="$2"
            shift 2
            ;;
        -h|--help)
            usage
            ;;
        *)
            echo "未知参数: $1"
            usage
            ;;
    esac
done

# 检查必需参数
if [[ -z "$MAGNET_LINK" ]]; then
    echo "错误：缺少磁力链接"
    usage
fi

# 清理URL（移除末尾的斜杠）
QB_URL="${QB_URL%/}"

echo "正在添加磁力链接到qBittorrent"
echo "qBittorrent URL: $QB_URL"
echo "用户名: $QB_USERNAME"

# 1. 登录获取会话
echo "正在登录..."
LOGIN_RESPONSE=$(curl -s -i --cookie-jar /tmp/qb-cookies.txt \
    --data "username=$QB_USERNAME&password=$QB_PASSWORD" \
    "$QB_URL/api/v2/auth/login")

# 检查登录是否成功
if ! echo "$LOGIN_RESPONSE" | grep -q "200 OK"; then
    echo "错误：登录失败"
    echo "响应：$LOGIN_RESPONSE"
    rm -f /tmp/qb-cookies.txt
    exit 1
fi

echo "登录成功"

# 2. 添加种子
echo "正在添加种子..."
ADD_RESPONSE=$(curl -s -i --cookie /tmp/qb-cookies.txt \
    --data-urlencode "urls=$MAGNET_LINK" \
    "$QB_URL/api/v2/torrents/add")

# 检查添加是否成功
if echo "$ADD_RESPONSE" | grep -q "200 OK"; then
    echo "✅ 种子添加成功"
else
    echo "❌ 种子添加失败"
    echo "响应：$ADD_RESPONSE"
    rm -f /tmp/qb-cookies.txt
    exit 1
fi

# 3. 清理
rm -f /tmp/qb-cookies.txt

# 4. 显示当前下载队列（可选）
echo ""
echo "当前下载队列："
QUEUE_RESPONSE=$(curl -s -c /tmp/qb-cookies.txt \
    --data "username=$QB_USERNAME&password=$QB_PASSWORD" \
    "$QB_URL/api/v2/auth/login" > /dev/null && \
    curl -s -b /tmp/qb-cookies.txt \
    "$QB_URL/api/v2/torrents/info" | \
    jq -r '.[] | "\(.name) | 进度: \((.progress * 100) | floor)% | 状态: \(.state)"' | head -5)

rm -f /tmp/qb-cookies.txt

echo "$QUEUE_RESPONSE"

exit 0
```

### scripts/smb-auto-subtitle-v2.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具 (文件名搜索模式)
工作流程：
1. 扫描 SMB 共享获取视频文件名
2. 在本地创建同名占位文件
3. 使用 subliminal 按文件名搜索字幕
4. 下载字幕到本地
5. 通过 SMB 上传字幕到对应位置
6. 清理临时文件
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import subprocess
import tempfile
import re
import time
from pathlib import Path
from io import BytesIO

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# 字幕语言设置
DEFAULT_LANGUAGES = ["zh", "en"]

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.temp_dir = tempfile.mkdtemp(prefix="smb_subtitles_")
        self.stats = {
            "total": 0,
            "skipped": 0,
            "downloaded": 0,
            "failed": 0
        }
        
    def connect(self):
        """连接 SMB 服务器"""
        self.conn = SMBConnection(
            SMB_CONFIG["username"],
            SMB_CONFIG["password"],
            "openclaw-client",
            SMB_CONFIG["server_name"],
            use_ntlm_v2=True
        )
        
        print(f"🔌 正在连接 SMB 服务器 {SMB_CONFIG['server_ip']}...")
        
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        
        if connected:
            print("✅ SMB 连接成功!\\n")
            return True
        else:
            print("❌ SMB 连接失败")
            return False
    
    def parse_video_info(self, filename):
        """解析视频文件名提取剧集信息"""
        # TV Show 模式: ShowName.S01E02.xxx
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        
        # 电影模式: Movie.Name.2023.xxx
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            return {
                'type': 'tv',
                'title': show_name,
                'season': season,
                'episode': episode,
                'query': f"{show_name} S{season:02d}E{episode:02d}"
            }
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            return {
                'type': 'movie',
                'title': movie_name,
                'year': year,
                'query': f"{movie_name} {year}"
            }
        else:
            title = os.path.splitext(filename)[0].replace('.', ' ')
            return {
                'type': 'unknown',
                'title': title,
                'query': title
            }
    
    def scan_videos(self, subdir=""):
        """递归扫描视频文件"""
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    self.scan_videos(relative_path)
                else:
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        video_info = self.parse_video_info(f.filename)
                        video_info.update({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        self.video_files.append(video_info)
                        
        except Exception as e:
            print(f"⚠️  扫描目录失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        """检查是否已存在字幕文件"""
        base_name = os.path.splitext(video_info['filename'])[0]
        subtitle_extensions = ['.srt', '.ass', '.vtt', '.sub']
        existing = []
        
        for ext in subtitle_extensions:
            for lang in ['zh', 'en', 'zh-cn']:
                sub_name = f"{base_name}.{lang}{ext}"
                sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
                full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
                
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                    existing.append(sub_name)
                except:
                    pass
            
            # 检查没有语言代码的字幕
            sub_name = f"{base_name}{ext}"
            sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
            full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
            
            try:
                self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                existing.append(sub_name)
            except:
                pass
        
        return existing
    
    def create_local_placeholder(self, video_info):
        """在本地创建同名占位文件"""
        # 创建对应的目录结构
        local_dir = os.path.join(self.temp_dir, video_info['relative_dir'])
        os.makedirs(local_dir, exist_ok=True)
        
        local_path = os.path.join(local_dir, video_info['filename'])
        
        # 创建一个小的占位文件（subiminal 需要实际文件存在）
        # 创建 1KB 的空文件
        with open(local_path, 'wb') as f:
            f.write(b'\x00' * 1024)
        
        return local_path
    
    def download_subtitles_with_subliminal(self, video_path):
        """使用 subliminal 按文件名搜索并下载字幕"""
        video_dir = os.path.dirname(video_path)
        video_name = os.path.basename(video_path)
        
        # 构建 subliminal 命令
        # --force: 强制下载，即使已有字幕
        # --verbose: 显示详细信息
        lang_args = []
        for lang in DEFAULT_LANGUAGES:
            lang_args.extend(['-l', lang])
        
        cmd = ['subliminal', 'download', '--force'] + lang_args + [video_path]
        
        print(f"   🔍 搜索字幕: subliminal download {' '.join(lang_args)} {video_name}")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60
            )
            
            # 检查字幕是否下载成功
            base_name = os.path.splitext(video_name)[0]
            downloaded = []
            
            # 检查各种可能的字幕文件名格式
            for ext in ['.srt', '.ass', '.vtt']:
                # 格式: video.zh.srt
                for lang in ['zh', 'en', 'zho', 'eng']:
                    sub_file = os.path.join(video_dir, f"{base_name}.{lang}{ext}")
                    if os.path.exists(sub_file):
                        downloaded.append(sub_file)
                
                # 格式: video.srt (没有语言代码)
                sub_file_simple = os.path.join(video_dir, f"{base_name}{ext}")
                if os.path.exists(sub_file_simple) and sub_file_simple not in downloaded:
                    downloaded.append(sub_file_simple)
            
            if downloaded:
                print(f"   ✅ 找到 {len(downloaded)} 个字幕")
            else:
                print(f"   ❌ 未找到字幕")
                if result.stderr:
                    print(f"   ℹ️  subliminal: {result.stderr[:200]}")
            
            return downloaded
            
        except subprocess.TimeoutExpired:
            print(f"   ⚠️  subliminal 超时")
            return []
        except Exception as e:
            print(f"   ⚠️  subliminal 错误: {e}")
            return []
    
    def upload_subtitle_to_smb(self, local_sub_path, video_info):
        """上传字幕到 SMB"""
        sub_filename = os.path.basename(local_sub_path)
        
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{sub_filename}".strip("/")
        
        try:
            with open(local_sub_path, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            return sub_filename
            
        except Exception as e:
            print(f"   ⚠️  上传失败: {e}")
            return None
    
    def process_video(self, video_info):
        """处理单个视频文件"""
        self.stats["total"] += 1
        current = self.stats["total"]
        total = len(self.video_files)
        
        print(f"\\n🎬 [{current}/{total}] {video_info['filename']}")
        print(f"   📺 识别: {video_info['query']}")
        
        # 检查现有字幕
        existing = self.check_existing_subtitles(video_info)
        if existing:
            print(f"   ⏭️  已存在字幕，跳过")
            self.stats["skipped"] += 1
            return True
        
        # 创建本地占位文件
        print(f"   📝 创建占位文件...")
        local_video = self.create_local_placeholder(video_info)
        
        # 使用 subliminal 下载字幕
        subtitle_files = self.download_subtitles_with_subliminal(local_video)
        
        if not subtitle_files:
            print(f"   ❌ 未找到字幕")
            self.stats["failed"] += 1
            # 清理
            os.remove(local_video)
            return False
        
        # 上传字幕到 SMB
        uploaded = []
        for sub_file in subtitle_files:
            result = self.upload_subtitle_to_smb(sub_file, video_info)
            if result:
                uploaded.append(result)
                print(f"   📤 上传: {result}")
        
        # 清理本地文件
        os.remove(local_video)
        for sub_file in subtitle_files:
            if os.path.exists(sub_file):
                os.remove(sub_file)
        
        if uploaded:
            print(f"   ✅ 成功上传 {len(uploaded)} 个字幕")
            self.stats["downloaded"] += 1
            return True
        else:
            print(f"   ❌ 字幕上传失败")
            self.stats["failed"] += 1
            return False
    
    def process_all(self):
        """处理所有视频文件"""
        print("="*60)
        print("🎥 SMB 字幕自动下载工具 (文件名搜索模式)")
        print("="*60)
        print(f"\\n📡 服务器: {SMB_CONFIG['server_ip']}")
        print(f"📁 共享: {SMB_CONFIG['share_name']}")
        print(f"📂 路径: {SMB_CONFIG['remote_path']}")
        print(f"🌐 字幕语言: {', '.join(DEFAULT_LANGUAGES)}")
        print(f"📁 临时目录: {self.temp_dir}")
        print()
        
        # 连接 SMB
        if not self.connect():
            return False
        
        # 扫描视频文件
        print("🔍 正在扫描视频文件...")
        self.scan_videos()
        
        print(f"\\n📊 找到 {len(self.video_files)} 个视频文件\\n")
        
        if not self.video_files:
            print("❌ 没有找到视频文件")
            self.conn.close()
            return False
        
        # 按剧集分组显示
        series_groups = {}
        for v in self.video_files:
            title = v.get('title', 'Unknown')
            if title not in series_groups:
                series_groups[title] = []
            series_groups[title].append(v)
        
        print("📋 发现的内容:")
        for title, videos in series_groups.items():
            if videos[0].get('type') == 'tv' and videos[0].get('season'):
                seasons = set(v.get('season') for v in videos if v.get('season'))
                print(f"   📺 {title} - {len(videos)} 集 (季: {', '.join(map(str, sorted(seasons)))})")
            else:
                print(f"   🎬 {title} - {len(videos)} 个文件")
        print()
        
        # 确认是否继续
        print(f"将为 {len(self.video_files)} 个视频下载字幕")
        print("开始处理...\\n")
        
        # 处理每个视频
        for video in self.video_files:
            self.process_video(video)
            # 添加小延迟避免请求过快
            time.sleep(0.5)
        
        # 显示统计
        print(f"\\n{'='*60}")
        print("📊 处理完成!")
        print(f"   总计: {self.stats['total']} 个视频")
        print(f"   ⏭️  跳过 (已有字幕): {self.stats['skipped']}")
        print(f"   ✅ 下载成功: {self.stats['downloaded']}")
        print(f"   ❌ 失败: {self.stats['failed']}")
        print(f"{'='*60}")
        
        # 清理临时目录
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
        self.conn.close()
        print("\\n🔌 SMB 连接已关闭")
        return True

def main():
    manager = SMBSubtitleManager()
    success = manager.process_all()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-auto-subtitle.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具
完整功能：
1. 扫描 SMB 共享中的视频文件
2. 使用 OpenSubtitles API 下载字幕
3. 将字幕上传到对应文件夹
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import json
import re
import tempfile
import requests
from pathlib import Path
from io import BytesIO

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# OpenSubtitles 配置
OPENSUBTITLES_API_KEY = "CBfNpndpF56j2TsGJuaicd8AAwx0rS2R"
OPENSUBTITLES_API = "https://api.opensubtitles.com/api/v1"
DEFAULT_LANGUAGES = ["zh-cn", "en"]

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.stats = {
            "total": 0,
            "skipped": 0,
            "downloaded": 0,
            "failed": 0
        }
        
    def connect(self):
        """连接 SMB 服务器"""
        self.conn = SMBConnection(
            SMB_CONFIG["username"],
            SMB_CONFIG["password"],
            "openclaw-client",
            SMB_CONFIG["server_name"],
            use_ntlm_v2=True
        )
        
        print(f"🔌 正在连接 SMB 服务器 {SMB_CONFIG['server_ip']}...")
        
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        
        if connected:
            print("✅ SMB 连接成功!\\n")
            return True
        else:
            print("❌ SMB 连接失败")
            return False
    
    def parse_video_info(self, filename):
        """解析视频文件名提取剧集信息"""
        # TV Show 模式: ShowName.S01E02.xxx
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        
        # 电影模式: Movie.Name.2023.xxx
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            return {
                'type': 'tv',
                'title': show_name,
                'season': season,
                'episode': episode,
                'query': f"{show_name} S{season:02d}E{episode:02d}"
            }
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            return {
                'type': 'movie',
                'title': movie_name,
                'year': year,
                'query': f"{movie_name} {year}"
            }
        else:
            # 默认使用文件名
            title = os.path.splitext(filename)[0].replace('.', ' ')
            return {
                'type': 'unknown',
                'title': title,
                'query': title
            }
    
    def scan_videos(self, subdir=""):
        """递归扫描视频文件"""
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    # 递归扫描子目录
                    self.scan_videos(relative_path)
                else:
                    # 检查是否是视频文件
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        video_info = self.parse_video_info(f.filename)
                        video_info.update({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        self.video_files.append(video_info)
                        
        except Exception as e:
            print(f"⚠️  扫描目录失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        """检查是否已存在字幕文件"""
        base_name = os.path.splitext(video_info['filename'])[0]
        subtitle_extensions = ['.srt', '.ass', '.vtt', '.sub']
        existing = []
        
        for ext in subtitle_extensions:
            for lang in ['zh-cn', 'zh', 'en']:
                sub_name = f"{base_name}.{lang}{ext}"
                sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
                full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
                
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                    existing.append(sub_name)
                except:
                    pass
        
        return existing
    
    def search_opensubtitles(self, video_info):
        """搜索 OpenSubtitles 字幕"""
        params = {
            'query': video_info['query']
        }
        
        if video_info.get('season'):
            params['season_number'] = video_info['season']
        if video_info.get('episode'):
            params['episode_number'] = video_info['episode']
        
        # 搜索所有语言
        params['languages'] = ','.join(DEFAULT_LANGUAGES)
        
        try:
            response = requests.get(
                f"{OPENSUBTITLES_API}/subtitles",
                params=params,
                headers={
                    'Api-Key': OPENSUBTITLES_API_KEY,
                    'Content-Type': 'application/json'
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"   ⚠️  API 错误: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"   ⚠️  搜索失败: {e}")
            return None
    
    def download_subtitle_file(self, file_id):
        """从 OpenSubtitles 下载字幕文件"""
        try:
            response = requests.post(
                f"{OPENSUBTITLES_API}/download",
                headers={
                    'Api-Key': OPENSUBTITLES_API_KEY,
                    'Content-Type': 'application/json'
                },
                json={'file_id': file_id},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                download_link = data.get('link')
                
                if download_link:
                    # 下载实际文件
                    file_response = requests.get(download_link, timeout=60)
                    if file_response.status_code == 200:
                        return file_response.content
            
            return None
            
        except Exception as e:
            print(f"   ⚠️  下载失败: {e}")
            return None
    
    def upload_subtitle_to_smb(self, subtitle_content, video_info, lang, file_ext):
        """上传字幕到 SMB"""
        base_name = os.path.splitext(video_info['filename'])[0]
        sub_filename = f"{base_name}.{lang}.{file_ext}"
        
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{sub_filename}".strip("/")
        
        try:
            # 使用 BytesIO 上传
            file_obj = BytesIO(subtitle_content)
            self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, file_obj)
            return True
            
        except Exception as e:
            print(f"   ⚠️  上传失败: {e}")
            return False
    
    def process_video(self, video_info):
        """处理单个视频文件"""
        print(f"\\n🎬 {video_info['filename']}")
        print(f"   📺 识别: {video_info['query']}")
        
        # 检查现有字幕
        existing = self.check_existing_subtitles(video_info)
        if existing:
            print(f"   ⏭️  已存在字幕: {', '.join(existing)}")
            self.stats["skipped"] += 1
            return True
        
        # 搜索字幕
        print(f"   🔍 搜索字幕...")
        search_result = self.search_opensubtitles(video_info)
        
        if not search_result or 'data' not in search_result:
            print(f"   ❌ 搜索失败或无结果")
            self.stats["failed"] += 1
            return False
        
        subtitles = search_result['data']
        if not subtitles:
            print(f"   ❌ 未找到字幕")
            self.stats["failed"] += 1
            return False
        
        print(f"   ✅ 找到 {len(subtitles)} 个字幕")
        
        # 按语言下载最佳字幕
        downloaded = []
        for lang in DEFAULT_LANGUAGES:
            # 查找该语言的最佳字幕（按评分排序）
            lang_subs = [
                s for s in subtitles 
                if s.get('attributes', {}).get('language') == lang
            ]
            
            if not lang_subs:
                continue
            
            # 按评分排序
            lang_subs.sort(
                key=lambda x: float(x.get('attributes', {}).get('ratings', 0) or 0),
                reverse=True
            )
            
            best_sub = lang_subs[0]
            file_id = best_sub.get('attributes', {}).get('files', [{}])[0].get('file_id')
            
            if not file_id:
                continue
            
            print(f"   📥 下载 {lang} 字幕...")
            
            subtitle_content = self.download_subtitle_file(file_id)
            if subtitle_content:
                file_ext = best_sub.get('attributes', {}).get('format', 'srt')
                
                if self.upload_subtitle_to_smb(subtitle_content, video_info, lang, file_ext):
                    print(f"   ✅ {lang} 字幕上传成功")
                    downloaded.append(lang)
                else:
                    print(f"   ❌ {lang} 字幕上传失败")
        
        if downloaded:
            self.stats["downloaded"] += 1
            return True
        else:
            self.stats["failed"] += 1
            return False
    
    def process_all(self):
        """处理所有视频文件"""
        print("="*60)
        print("🎥 SMB 字幕自动下载工具")
        print("="*60)
        print(f"\\n📡 服务器: {SMB_CONFIG['server_ip']}")
        print(f"📁 共享: {SMB_CONFIG['share_name']}")
        print(f"📂 路径: {SMB_CONFIG['remote_path']}")
        print(f"🌐 字幕语言: {', '.join(DEFAULT_LANGUAGES)}")
        print()
        
        # 连接 SMB
        if not self.connect():
            return False
        
        # 扫描视频文件
        print("🔍 正在扫描视频文件...")
        self.scan_videos()
        
        self.stats["total"] = len(self.video_files)
        print(f"\\n📊 找到 {self.stats['total']} 个视频文件\\n")
        
        if not self.video_files:
            print("❌ 没有找到视频文件")
            self.conn.close()
            return False
        
        # 按剧集分组显示
        series_groups = {}
        for v in self.video_files:
            title = v.get('title', 'Unknown')
            if title not in series_groups:
                series_groups[title] = []
            series_groups[title].append(v)
        
        print("📋 发现的内容:")
        for title, videos in series_groups.items():
            if videos[0].get('type') == 'tv' and videos[0].get('season'):
                seasons = set(v.get('season') for v in videos if v.get('season'))
                print(f"   📺 {title} - {len(videos)} 集 (季: {', '.join(map(str, sorted(seasons)))})")
            else:
                print(f"   🎬 {title} - {len(videos)} 个文件")
        print()
        
        # 处理每个视频
        for i, video in enumerate(self.video_files, 1):
            print(f"\\n[{i}/{self.stats['total']}]", end="")
            self.process_video(video)
        
        # 显示统计
        print(f"\\n{'='*60}")
        print("📊 处理完成!")
        print(f"   总计: {self.stats['total']} 个视频")
        print(f"   ⏭️  跳过 (已有字幕): {self.stats['skipped']}")
        print(f"   ✅ 下载成功: {self.stats['downloaded']}")
        print(f"   ❌ 失败: {self.stats['failed']}")
        print(f"{'='*60}")
        
        self.conn.close()
        print("\\n🔌 SMB 连接已关闭")
        return True

def main():
    manager = SMBSubtitleManager()
    success = manager.process_all()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-browser.py

```python
#!/usr/bin/env python3
"""
SMB Browser and Subtitle Downloader
用于浏览 SMB 共享文件夹并下载字幕
"""

import os
import sys
import subprocess
from pathlib import Path

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server": "Z4ProPlus-X6L8._smb._tcp.local",
    "share": "super8083",
    "path": "qb/downloads"
}

def install_smbprotocol():
    """安装 smbprotocol 库"""
    try:
        import smbprotocol
        return True
    except ImportError:
        print("正在安装 smbprotocol 库...")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "--user", "smbprotocol"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("安装成功!")
            return True
        else:
            print(f"安装失败: {result.stderr}")
            return False

def try_mount_cifs():
    """尝试使用 mount.cifs 挂载"""
    mount_point = os.path.expanduser("~/smb_downloads")
    os.makedirs(mount_point, exist_ok=True)
    
    # 构建挂载命令
    server = SMB_CONFIG["server"]
    share = SMB_CONFIG["share"]
    path = SMB_CONFIG["path"]
    username = SMB_CONFIG["username"]
    password = SMB_CONFIG["password"]
    
    mount_cmd = [
        "mount", "-t", "cifs",
        f"//{server}/{share}/{path}",
        mount_point,
        "-o", f"username={username},password={password},vers=3.0,uid={os.getuid()},gid={os.getgid()}"
    ]
    
    print(f"尝试挂载: {' '.join(mount_cmd)}")
    result = subprocess.run(mount_cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"挂载成功! 目录: {mount_point}")
        return mount_point
    else:
        print(f"挂载失败: {result.stderr}")
        return None

def list_smb_files():
    """列出 SMB 共享中的文件"""
    try:
        from smbprotocol.connection import Connection
        from smbprotocol.session import Session
        from smbprotocol.tree import TreeConnect
        from smbprotocol.open import Open, FilePipePrinterAccessMask, CreateDisposition, CreateOptions
        from smbprotocol.file_information import FileInformationClass
        
        server = SMB_CONFIG["server"]
        username = SMB_CONFIG["username"]
        password = SMB_CONFIG["password"]
        share = SMB_CONFIG["share"]
        path = SMB_CONFIG["path"]
        
        # 建立连接
        conn = Connection(server, server)
        conn.connect()
        
        # 创建会话
        session = Session(conn, username, password)
        session.connect()
        
        # 连接共享
        tree = TreeConnect(session, f"\\\\{server}\\{share}")
        tree.connect()
        
        # 打开目录
        dir_open = Open(tree, path)
        dir_open.create(
            desired_access=FilePipePrinterAccessMask.FILE_LIST_DIRECTORY,
            file_attributes=0,
            share_access=0,
            create_disposition=CreateDisposition.FILE_OPEN,
            create_options=CreateOptions.FILE_DIRECTORY_FILE
        )
        
        # 列出文件
        files = dir_open.query_directory(
            pattern="*",
            file_information_class=FileInformationClass.FILE_NAMES_INFORMATION
        )
        
        print("\\n文件列表:")
        for file_info in files:
            print(f"  - {file_info['file_name']}")
        
        dir_open.close()
        tree.disconnect()
        session.disconnect()
        conn.disconnect()
        
        return files
        
    except Exception as e:
        print(f"SMB 访问失败: {e}")
        return None

def main():
    print("=" * 50)
    print("SMB 字幕下载工具")
    print("=" * 50)
    
    # 方法1: 尝试 mount.cifs
    print("\\n方法1: 尝试挂载 SMB 共享...")
    mount_point = try_mount_cifs()
    
    if mount_point and os.path.exists(mount_point):
        print(f"\\n挂载成功! 列出文件:")
        subprocess.run(["ls", "-la", mount_point])
        return mount_point
    
    # 方法2: 使用 Python smbprotocol
    print("\\n方法2: 尝试使用 Python smbprotocol 库...")
    if install_smbprotocol():
        files = list_smb_files()
        if files:
            return files
    
    print("\\n所有方法都失败了。请检查:")
    print("1. SMB 服务是否运行")
    print("2. 用户名密码是否正确")
    print("3. 网络连接是否正常")
    return None

if __name__ == "__main__":
    result = main()
    if result:
        print(f"\\n成功访问 SMB 共享!")
    else:
        print(f"\\n无法访问 SMB 共享")
        sys.exit(1)
```

### scripts/smb-download-subtitle.py

```python
#!/usr/bin/env python3
"""
SMB 字幕下载脚本 - 为 NAS 上的视频下载字幕
Usage:
    python3 smb-download-subtitle.py -f "movie.mkv"
    python3 smb-download-subtitle.py -d "qb/downloads/Movie Folder"
    python3 smb-download-subtitle.py --all
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import argparse
import re
import tempfile
import subprocess
import shutil
from pathlib import Path

# SMB 配置（从环境变量读取，或使用默认值）
SMB_CONFIG = {
    "username": os.getenv('SMB_USERNAME', '13917908083'),
    "password": os.getenv('SMB_PASSWORD', 'Roger0808'),
    "server_name": os.getenv('SMB_SERVER_NAME', 'Z4ProPlus-X6L8'),
    "server_ip": os.getenv('SMB_SERVER_IP', '192.168.1.246'),
    "share_name": os.getenv('SMB_SHARE', 'super8083'),
    "remote_path": os.getenv('SMB_PATH', 'qb/downloads')
}

DEFAULT_LANGUAGES = os.getenv('SUBTITLE_LANGUAGES', 'zh,en').split(',')

def connect_smb():
    """连接 SMB 服务器"""
    conn = SMBConnection(
        SMB_CONFIG["username"], SMB_CONFIG["password"],
        "openclaw-client", SMB_CONFIG["server_name"], use_ntlm_v2=True
    )
    if conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10):
        return conn
    return None

def check_subliminal():
    """检查 subliminal 是否安装"""
    try:
        result = subprocess.run(['subliminal', '--version'], capture_output=True, text=True)
        return result.returncode == 0
    except:
        return False

def download_subtitle_for_video(conn, video_path, video_filename, languages=None):
    """为单个视频下载字幕"""
    if languages is None:
        languages = DEFAULT_LANGUAGES
    
    print(f"\\n🎬 {video_filename}")
    
    # 检查是否已有字幕
    base_name = os.path.splitext(video_filename)[0]
    for ext in ['.srt', '.ass', '.vtt']:
        for lang in ['.zh', '.en', '.chs', '']:
            sub_name = f"{base_name}{lang}{ext}" if lang else f"{base_name}{ext}"
            try:
                conn.getAttributes(SMB_CONFIG["share_name"], f"{video_path}/{sub_name}")
                print(f"   ⏭️  已存在字幕: {sub_name}")
                return True
            except:
                pass
    
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    local_video = os.path.join(temp_dir, video_filename)
    
    try:
        # 创建占位文件（只需要文件名用于 subliminal 搜索）
        with open(local_video, 'wb') as f:
            f.write(b'\\x00' * 1024)
        
        print("   🔍 搜索字幕...")
        
        # 构建 subliminal 命令
        cmd = ['subliminal', 'download', '--force']
        for lang in languages:
            cmd.extend(['-l', lang])
        cmd.append(local_video)
        
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        
        # 检查下载的字幕
        downloaded = []
        for ext in ['.srt', '.ass', '.vtt']:
            for lang in ['.zh', '.en', '.zho', '.eng']:
                sub_file = os.path.join(temp_dir, f"{base_name}{lang}{ext}")
                if os.path.exists(sub_file):
                    downloaded.append(sub_file)
            # 也可能没有语言代码
            sub_file = os.path.join(temp_dir, f"{base_name}{ext}")
            if os.path.exists(sub_file) and sub_file not in downloaded:
                downloaded.append(sub_file)
        
        if not downloaded:
            print("   ❌ 未找到字幕")
            return False
        
        print(f"   ✅ 下载了 {len(downloaded)} 个字幕")
        
        # 上传字幕到 SMB
        uploaded = 0
        for i, sub_file in enumerate(downloaded):
            sub_ext = os.path.splitext(sub_file)[1]
            if i == 0:
                final_name = f"{base_name}.zh{sub_ext}"
            else:
                final_name = f"{base_name}.en{sub_ext}"
            
            remote_sub_path = f"{video_path}/{final_name}"
            
            with open(sub_file, 'rb') as f:
                conn.storeFile(SMB_CONFIG["share_name"], remote_sub_path, f)
            
            print(f"   📤 上传: {final_name}")
            uploaded += 1
        
        return uploaded > 0
        
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

def scan_and_download(conn, subdir="", languages=None, stats=None):
    """扫描目录并下载字幕"""
    if stats is None:
        stats = {"total": 0, "skipped": 0, "downloaded": 0, "failed": 0}
    
    path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
    
    try:
        files = conn.listPath(SMB_CONFIG["share_name"], path)
        
        for f in files:
            if f.filename in ['.', '..', '.DS_Store']:
                continue
            
            relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
            full_remote_path = f"{path}/{f.filename}".strip("/")
            
            if f.isDirectory:
                # 递归扫描子目录
                scan_and_download(conn, relative_path, languages, stats)
            else:
                # 检查是否是视频文件
                video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                if any(f.filename.lower().endswith(ext) for ext in video_exts):
                    stats["total"] += 1
                    if download_subtitle_for_video(conn, path, f.filename, languages):
                        stats["downloaded"] += 1
                    else:
                        stats["failed"] += 1
                        
    except Exception as e:
        print(f"⚠️  扫描失败 {path}: {e}")
    
    return stats

def main():
    parser = argparse.ArgumentParser(description='SMB 字幕下载工具')
    parser.add_argument('-f', '--file', help='单个视频文件名（相对 SMB 路径）')
    parser.add_argument('-d', '--directory', help='目录路径（相对 SMB 路径）')
    parser.add_argument('--all', action='store_true', help='处理所有视频')
    parser.add_argument('-l', '--lang', default='zh,en', help='字幕语言（默认：zh,en）')
    parser.add_argument('--test', action='store_true', help='测试 SMB 连接')
    
    args = parser.parse_args()
    
    # 检查 subliminal
    if not check_subliminal():
        print("❌ subliminal 未安装，请先安装：pip3 install subliminal")
        return 1
    
    print("="*60)
    print("🎥 SMB 字幕下载工具")
    print("="*60)
    
    # 连接 SMB
    print("\\n🔌 连接 SMB...")
    conn = connect_smb()
    if not conn:
        print("❌ SMB 连接失败")
        return 1
    print("✅ SMB 连接成功\\n")
    
    if args.test:
        print("✅ SMB 连接测试通过")
        conn.close()
        return 0
    
    languages = args.lang.split(',')
    print(f"🌐 字幕语言: {', '.join(languages)}\\n")
    
    stats = {"total": 0, "skipped": 0, "downloaded": 0, "failed": 0}
    
    if args.file:
        # 单个文件
        video_path = os.path.dirname(f"{SMB_CONFIG['remote_path']}/{args.file}".strip("/"))
        video_filename = os.path.basename(args.file)
        stats["total"] = 1
        if download_subtitle_for_video(conn, video_path, video_filename, languages):
            stats["downloaded"] = 1
        else:
            stats["failed"] = 1
    
    elif args.directory:
        # 目录
        target_path = f"{SMB_CONFIG['remote_path']}/{args.directory}".strip("/")
        print(f"📁 扫描目录: {target_path}\\n")
        scan_and_download(conn, args.directory, languages, stats)
    
    elif args.all:
        # 全部
        print(f"📁 扫描全部视频...\\n")
        scan_and_download(conn, "", languages, stats)
    
    else:
        print("❌ 请指定 -f (文件), -d (目录), 或 --all (全部)")
        conn.close()
        return 1
    
    # 显示统计
    print(f"\\n{'='*60}")
    print("📊 完成统计:")
    print(f"   总计: {stats['total']}")
    print(f"   成功: {stats['downloaded']}")
    print(f"   失败: {stats['failed']}")
    print(f"{'='*60}")
    
    conn.close()
    print("\\n🔌 SMB 连接已关闭")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-list.py

```python
#!/usr/bin/env python3
"""
使用 pysmb 库浏览 SMB 共享并下载字幕
"""

from smb.SMBConnection import SMBConnection
import os
import sys

# SMB 配置
USERNAME = "13917908083"
PASSWORD = "Roger0808"
SERVER_NAME = "Z4ProPlus-X6L8"  # NetBIOS 名称
SERVER_IP = "192.168.1.246"  # 尝试 IP 地址
SHARE_NAME = "super8083"
REMOTE_PATH = "qb/downloads"

def connect_smb():
    """连接 SMB 服务器"""
    conn = SMBConnection(
        USERNAME,
        PASSWORD,
        "openclaw-client",  # 客户端名称
        SERVER_NAME,         # 服务器名称
        use_ntlm_v2=True
    )
    
    print(f"尝试连接到 {SERVER_IP}...")
    
    # 尝试连接
    try:
        connected = conn.connect(SERVER_IP, 445, timeout=10)
        if connected:
            print("✓ SMB 连接成功!")
            return conn
        else:
            print("✗ 连接失败")
            return None
    except Exception as e:
        print(f"✗ 连接错误: {e}")
        return None

def list_files(conn, path=""):
    """列出 SMB 共享中的文件"""
    try:
        full_path = f"{REMOTE_PATH}/{path}".strip("/")
        print(f"\\n浏览目录: {full_path}")
        
        files = conn.listPath(SHARE_NAME, full_path)
        
        video_files = []
        dirs = []
        
        print(f"{'='*60}")
        print(f"{'名称':<40} {'类型':<10} {'大小':<10}")
        print(f"{'='*60}")
        
        for f in files:
            if f.filename in ['.', '..']:
                continue
                
            is_dir = f.isDirectory
            size = f.file_size if not is_dir else "-"
            type_str = "📁 目录" if is_dir else "📄 文件"
            
            # 检查是否是视频文件
            video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
            is_video = any(f.filename.lower().endswith(ext) for ext in video_exts)
            
            if is_video:
                type_str = "🎬 视频"
                video_files.append((f.filename, full_path, f.file_size))
            elif is_dir:
                dirs.append(f.filename)
            
            size_str = f"{size:,} bytes" if isinstance(size, int) else size
            print(f"{f.filename[:38]:<40} {type_str:<10} {size_str:<10}")
        
        print(f"{'='*60}")
        print(f"\\n找到 {len(video_files)} 个视频文件, {len(dirs)} 个目录")
        
        return video_files, dirs
        
    except Exception as e:
        print(f"✗ 列出文件失败: {e}")
        return [], []

def download_subtitles_for_videos(video_files):
    """为视频文件下载字幕"""
    if not video_files:
        print("\\n没有找到视频文件")
        return
    
    print(f"\\n\\n{'='*60}")
    print("准备为以下视频下载字幕:")
    print(f"{'='*60}")
    
    for filename, path, size in video_files:
        print(f"  🎬 {filename}")
        # 这里可以调用字幕下载脚本
        # 暂时只列出文件名
    
    print(f"\\n找到 {len(video_files)} 个视频文件")
    return video_files

def main():
    print("="*60)
    print("SMB 视频浏览器 - 用于字幕下载")
    print("="*60)
    print(f"\\n服务器: {SERVER_NAME}")
    print(f"共享: {SHARE_NAME}")
    print(f"路径: {REMOTE_PATH}")
    print(f"用户: {USERNAME}")
    print()
    
    # 连接 SMB
    conn = connect_smb()
    if not conn:
        print("\\n尝试使用 IP 地址连接...")
        # 可以尝试获取 IP 地址
        return 1
    
    # 列出文件
    video_files, dirs = list_files(conn)
    
    # 递归浏览子目录
    all_videos = list(video_files)
    
    for d in dirs:
        sub_path = f"{d}"
        sub_videos, _ = list_files(conn, sub_path)
        all_videos.extend(sub_videos)
    
    # 准备字幕下载
    if all_videos:
        download_subtitles_for_videos(all_videos)
    
    conn.close()
    print("\\n✓ SMB 连接已关闭")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-subtitle-batch-v2.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具 (分批处理版)
使用射手网 API (assrt.net) 下载字幕
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import re
import time
import json
import tempfile
import requests
import zipfile
import io
from pathlib import Path

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# 字幕源配置
SUBTITLE_APIS = {
    "assrt": {
        "name": "射手网",
        "token": "",  # 可选：如果有 token 可以用
        "base_url": "https://api.assrt.net/v1"
    }
}

class AssrtSubtitleDownloader:
    """射手网字幕下载器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def search_subtitles(self, query, limit=5):
        """搜索字幕"""
        try:
            # 射手网搜索
            search_url = "https://assrt.net/sub/"
            params = {'searchword': query}
            
            print(f"   🔍 射手网搜索: {query}")
            response = self.session.get(search_url, params=params, timeout=15)
            
            if response.status_code != 200:
                print(f"   ⚠️  HTTP {response.status_code}")
                return []
            
            # 解析搜索结果
            results = []
            import re
            
            # 查找字幕详情链接
            pattern = r'href="(/sub/\d+/[^"]+)"[^>]*>([^<]+)</a>'
            matches = re.findall(pattern, response.text)
            
            for link, title in matches[:limit]:
                results.append({
                    'title': title.strip(),
                    'url': f"https://assrt.net{link}",
                    'link': link
                })
            
            return results
            
        except Exception as e:
            print(f"   ⚠️  搜索失败: {e}")
            return []
    
    def download_subtitle(self, detail_url):
        """下载字幕"""
        try:
            # 获取详情页
            response = self.session.get(detail_url, timeout=10)
            if response.status_code != 200:
                return None
            
            import re
            # 查找下载链接
            pattern = r'href="(/download/[^"]+)"'
            match = re.search(pattern, response.text)
            
            if not match:
                return None
            
            download_url = f"https://assrt.net{match.group(1)}"
            print(f"   📥 下载: {download_url[:50]}...")
            
            # 下载字幕
            dl_response = self.session.get(download_url, timeout=30)
            if dl_response.status_code == 200:
                return dl_response.content
            
            return None
            
        except Exception as e:
            print(f"   ⚠️  下载失败: {e}")
            return None

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.temp_dir = tempfile.mkdtemp(prefix="smb_subtitles_")
        self.stats = {"total": 0, "skipped": 0, "downloaded": 0, "failed": 0}
        self.downloader = AssrtSubtitleDownloader()
        
    def connect(self):
        self.conn = SMBConnection(
            SMB_CONFIG["username"], SMB_CONFIG["password"],
            "openclaw-client", SMB_CONFIG["server_name"], use_ntlm_v2=True
        )
        sys.stdout.write("🔌 连接 SMB...")
        sys.stdout.flush()
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        if connected:
            print(" ✅")
            return True
        else:
            print(" ❌")
            return False
    
    def parse_video_info(self, filename):
        """解析视频文件名"""
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        # 中文译名映射
        chinese_names = {
            'young sheldon': '小谢尔顿',
            'sheldon': '小谢尔顿',
        }
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            
            # 生成多个搜索关键词
            queries = [f"{show_name} S{season:02d}E{episode:02d}"]
            
            # 添加中文译名
            show_lower = show_name.lower()
            if show_lower in chinese_names:
                cn_name = chinese_names[show_lower]
                queries.append(f"{cn_name} S{season:02d}E{episode:02d}")
                queries.append(f"{cn_name} 第{season}季 第{episode}集")
            
            return {
                'type': 'tv',
                'title': show_name,
                'season': season,
                'episode': episode,
                'query': queries[0],
                'queries': queries
            }
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            return {
                'type': 'movie',
                'title': movie_name,
                'year': year,
                'query': f"{movie_name} {year}",
                'queries': [f"{movie_name} {year}"]
            }
        else:
            title = os.path.splitext(filename)[0].replace('.', ' ')
            return {'type': 'unknown', 'title': title, 'query': title, 'queries': [title]}
    
    def scan_videos(self, subdir=""):
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    self.scan_videos(relative_path)
                else:
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        video_info = self.parse_video_info(f.filename)
                        video_info.update({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        self.video_files.append(video_info)
        except Exception as e:
            print(f"⚠️ 扫描失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        base_name = os.path.splitext(video_info['filename'])[0]
        for ext in ['.srt', '.ass', '.vtt', '.ssa']:
            for suffix in ['.zh', '.zh-cn', '.en', '.chs', '']:
                sub_name = f"{base_name}{suffix}{ext}" if suffix else f"{base_name}{ext}"
                sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
                full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                    return True
                except:
                    pass
        return False
    
    def process_subtitle_data(self, data):
        """处理下载的字幕数据（解压等）"""
        files = []
        
        try:
            # 尝试解压 ZIP
            with zipfile.ZipFile(io.BytesIO(data)) as zf:
                for name in zf.namelist():
                    if name.endswith(('.srt', '.ass', '.ssa', '.vtt')):
                        local_path = os.path.join(self.temp_dir, os.path.basename(name))
                        with open(local_path, 'wb') as f:
                            f.write(zf.read(name))
                        files.append(local_path)
        except zipfile.BadZipFile:
            # 不是 ZIP，直接保存
            # 猜测文件类型
            if b'[Script Info]' in data[:200]:
                ext = '.ass'
            else:
                ext = '.srt'
            local_path = os.path.join(self.temp_dir, f"subtitle{ext}")
            with open(local_path, 'wb') as f:
                f.write(data)
            files.append(local_path)
        
        return files
    
    def download_subtitles(self, video_info):
        """下载字幕"""
        queries = video_info.get('queries', [video_info['query']])
        
        for query in queries:
            print(f"   🔍 搜索: {query}")
            
            results = self.downloader.search_subtitles(query)
            
            if results:
                print(f"   ✅ 找到 {len(results)} 个结果")
                
                # 尝试下载前3个结果
                all_files = []
                for result in results[:3]:
                    print(f"   📥 尝试下载: {result['title'][:40]}...")
                    data = self.downloader.download_subtitle(result['url'])
                    
                    if data:
                        files = self.process_subtitle_data(data)
                        all_files.extend(files)
                        break  # 成功后跳出
                    
                    time.sleep(0.5)
                
                if all_files:
                    return all_files
            
            time.sleep(1)
        
        return []
    
    def upload_subtitle(self, local_sub_path, video_info, index=0):
        sub_filename = os.path.basename(local_sub_path)
        video_base = os.path.splitext(video_info['filename'])[0]
        sub_ext = os.path.splitext(sub_filename)[1]
        
        if index == 0:
            final_name = f"{video_base}.zh{sub_ext}"
        else:
            final_name = f"{video_base}.zh.{index}{sub_ext}"
        
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{final_name}".strip("/")
        
        try:
            with open(local_sub_path, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            return final_name
        except Exception as e:
            print(f"   ⚠️ 上传失败: {e}")
            return None
    
    def process_video(self, video_info):
        self.stats["total"] += 1
        current = self.stats["total"]
        total = len(self.video_files)
        
        print(f"\n🎬 [{current}/{total}] {video_info['filename']}")
        print(f"   📺 识别: {video_info['query']}")
        
        if self.check_existing_subtitles(video_info):
            print("   ⏭️  已有字幕，跳过")
            self.stats["skipped"] += 1
            return True
        
        subtitle_files = self.download_subtitles(video_info)
        
        if not subtitle_files:
            print("   ❌ 未找到字幕")
            self.stats["failed"] += 1
            return False
        
        print(f"   ✅ 下载了 {len(subtitle_files)} 个字幕文件")
        
        uploaded = 0
        for i, sub_file in enumerate(subtitle_files):
            result = self.upload_subtitle(sub_file, video_info, i)
            if result:
                print(f"   📤 上传: {result}")
                uploaded += 1
            os.remove(sub_file)
        
        if uploaded > 0:
            print("   ✅ 完成")
            self.stats["downloaded"] += 1
            return True
        else:
            print("   ❌ 上传失败")
            self.stats["failed"] += 1
            return False
    
    def process_batch(self, start_idx=0, batch_size=10):
        end_idx = min(start_idx + batch_size, len(self.video_files))
        batch = self.video_files[start_idx:end_idx]
        
        print(f"\n📦 处理第 {start_idx+1}-{end_idx} 个视频 (共 {len(self.video_files)} 个)\n")
        
        for video in batch:
            self.process_video(video)
            time.sleep(1)  # 避免请求过快
        
        return end_idx < len(self.video_files)
    
    def run(self, start_idx=0, batch_size=10):
        print("="*60)
        print("🎥 SMB 字幕下载工具 (分批处理)")
        print("="*60)
        
        if not self.connect():
            return False
        
        print("🔍 扫描视频文件...")
        self.scan_videos()
        print(f"✅ 找到 {len(self.video_files)} 个视频\n")
        
        if not self.video_files:
            print("❌ 没有找到视频")
            self.conn.close()
            return False
        
        # 显示内容
        series_groups = {}
        for v in self.video_files:
            title = v.get('title', 'Unknown')
            if title not in series_groups:
                series_groups[title] = []
            series_groups[title].append(v)
        
        print("📋 发现的内容:")
        for title, videos in series_groups.items():
            if videos[0].get('type') == 'tv':
                seasons = set(v.get('season') for v in videos if v.get('season'))
                print(f"   📺 {title} - {len(videos)} 集")
            else:
                print(f"   🎬 {title}")
        print()
        
        # 确认处理
        print(f"将处理第 {start_idx+1}-{min(start_idx+batch_size, len(self.video_files))} 个视频")
        print("开始处理...\n")
        
        # 处理批次
        has_more = self.process_batch(start_idx, batch_size)
        
        print(f"\n{'='*60}")
        print("📊 当前统计:")
        print(f"   已处理: {self.stats['total']}")
        print(f"   跳过: {self.stats['skipped']}")
        print(f"   成功: {self.stats['downloaded']}")
        print(f"   失败: {self.stats['failed']}")
        if has_more:
            remaining = len(self.video_files) - self.stats['total']
            print(f"\n📦 还有 {remaining} 个视频待处理")
            print(f"   下次运行: python3 {sys.argv[0]} {self.stats['total']} {batch_size}")
        print(f"{'='*60}")
        
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
        self.conn.close()
        print("\n🔌 SMB 连接已关闭")
        return True

def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 5  # 默认每次5个
    
    manager = SMBSubtitleManager()
    return 0 if manager.run(start_idx, batch_size) else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-subtitle-batch.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具 (简化版 - 分批处理)
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import subprocess
import tempfile
import re
import time
from io import BytesIO

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

DEFAULT_LANGUAGES = ["zh", "en"]

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.temp_dir = tempfile.mkdtemp(prefix="smb_subtitles_")
        self.stats = {"total": 0, "skipped": 0, "downloaded": 0, "failed": 0}
        
    def connect(self):
        self.conn = SMBConnection(
            SMB_CONFIG["username"], SMB_CONFIG["password"],
            "openclaw-client", SMB_CONFIG["server_name"], use_ntlm_v2=True
        )
        sys.stdout.write("🔌 连接 SMB...")
        sys.stdout.flush()
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        if connected:
            print(" ✅")
            return True
        else:
            print(" ❌")
            return False
    
    def scan_videos(self, subdir=""):
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    self.scan_videos(relative_path)
                else:
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        self.video_files.append({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
        except Exception as e:
            print(f"⚠️ 扫描失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        base_name = os.path.splitext(video_info['filename'])[0]
        for ext in ['.srt', '.ass', '.vtt']:
            for lang in ['zh', 'en', 'zh-cn', '']:
                sub_name = f"{base_name}.{lang}{ext}" if lang else f"{base_name}{ext}"
                sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
                full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                    return True
                except:
                    pass
        return False
    
    def create_placeholder(self, video_info):
        local_dir = os.path.join(self.temp_dir, video_info['relative_dir'])
        os.makedirs(local_dir, exist_ok=True)
        local_path = os.path.join(local_dir, video_info['filename'])
        with open(local_path, 'wb') as f:
            f.write(b'\x00' * 1024)
        return local_path
    
    def download_subtitles(self, video_path):
        video_dir = os.path.dirname(video_path)
        video_name = os.path.basename(video_path)
        base_name = os.path.splitext(video_name)[0]
        
        cmd = ['subliminal', 'download', '--force', '-l', 'zh', '-l', 'en', video_path]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
            
            downloaded = []
            for ext in ['.srt', '.ass', '.vtt']:
                for lang in ['zh', 'en', 'zho', 'eng']:
                    sub_file = os.path.join(video_dir, f"{base_name}.{lang}{ext}")
                    if os.path.exists(sub_file):
                        downloaded.append(sub_file)
                sub_file_simple = os.path.join(video_dir, f"{base_name}{ext}")
                if os.path.exists(sub_file_simple) and sub_file_simple not in downloaded:
                    downloaded.append(sub_file_simple)
            return downloaded
        except:
            return []
    
    def upload_subtitle(self, local_sub_path, video_info):
        sub_filename = os.path.basename(local_sub_path)
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{sub_filename}".strip("/")
        try:
            with open(local_sub_path, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            return True
        except:
            return False
    
    def process_video(self, video_info):
        self.stats["total"] += 1
        print(f"\\n🎬 [{self.stats['total']}] {video_info['filename']}")
        
        if self.check_existing_subtitles(video_info):
            print("   ⏭️  已有字幕，跳过")
            self.stats["skipped"] += 1
            return True
        
        print("   📝 创建占位文件...")
        local_video = self.create_placeholder(video_info)
        
        print("   🔍 搜索字幕...")
        subtitle_files = self.download_subtitles(local_video)
        
        if not subtitle_files:
            print("   ❌ 未找到字幕")
            self.stats["failed"] += 1
            os.remove(local_video)
            return False
        
        print(f"   ✅ 找到 {len(subtitle_files)} 个字幕")
        
        uploaded = 0
        for sub_file in subtitle_files:
            if self.upload_subtitle(sub_file, video_info):
                print(f"   📤 上传: {os.path.basename(sub_file)}")
                uploaded += 1
            os.remove(sub_file)
        
        os.remove(local_video)
        
        if uploaded > 0:
            print(f"   ✅ 完成")
            self.stats["downloaded"] += 1
            return True
        else:
            print("   ❌ 上传失败")
            self.stats["failed"] += 1
            return False
    
    def process_batch(self, start_idx=0, batch_size=10):
        """处理一批视频"""
        end_idx = min(start_idx + batch_size, len(self.video_files))
        batch = self.video_files[start_idx:end_idx]
        
        print(f"\\n📦 处理第 {start_idx+1}-{end_idx} 个视频 (共 {len(self.video_files)} 个)")
        
        for video in batch:
            self.process_video(video)
            time.sleep(0.5)
        
        return end_idx < len(self.video_files)
    
    def run(self, start_idx=0, batch_size=10):
        print("="*60)
        print("🎥 SMB 字幕下载工具")
        print("="*60)
        
        if not self.connect():
            return False
        
        print("🔍 扫描视频文件...")
        self.scan_videos()
        print(f"✅ 找到 {len(self.video_files)} 个视频\\n")
        
        if not self.video_files:
            print("❌ 没有找到视频")
            self.conn.close()
            return False
        
        # 处理指定批次
        has_more = self.process_batch(start_idx, batch_size)
        
        # 显示统计
        print(f"\\n{'='*60}")
        print("📊 当前统计:")
        print(f"   已处理: {self.stats['total']}")
        print(f"   跳过: {self.stats['skipped']}")
        print(f"   成功: {self.stats['downloaded']}")
        print(f"   失败: {self.stats['failed']}")
        if has_more:
            print(f"\\n📦 还有 {len(self.video_files) - self.stats['total']} 个视频待处理")
            print(f"   下次运行: python3 {sys.argv[0]} {self.stats['total']}")
        print(f"{'='*60}")
        
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
        self.conn.close()
        print("\\n🔌 SMB 连接已关闭")
        return True

def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    
    manager = SMBSubtitleManager()
    return 0 if manager.run(start_idx, batch_size) else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-subtitle-chinese.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具 (中文字幕源)
支持字幕源:
- 字幕库 (Zimuku)
- SubHD
- 射手网 (通过伪射手 API)
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import re
import time
import json
import hashlib
import tempfile
import requests
from io import BytesIO
from pathlib import Path
from urllib.parse import quote

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# 字幕源配置
SUBTITLE_SOURCES = {
    "zimuku": {
        "name": "字幕库",
        "enabled": True,
        "search_url": "https://so.zimuku.org/search",
    },
    "subhd": {
        "name": "SubHD",
        "enabled": True,
        "base_url": "https://subhd.tv",
    }
}

class ChineseSubtitleDownloader:
    """中文字幕下载器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        # 禁用 SSL 验证（中文字幕网站证书经常有问题）
        self.session.verify = False
        # 禁用 SSL 警告
        import urllib3
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
    
    def search_zimuku(self, query):
        """搜索字幕库"""
        try:
            search_url = f"https://so.zimuku.org/search?q={quote(query)}"
            print(f"   🔍 搜索字幕库: {query}")
            
            response = self.session.get(search_url, timeout=10)
            if response.status_code != 200:
                return []
            
            # 解析搜索结果 (使用正则简单提取)
            import re
            results = []
            
            # 查找字幕链接
            pattern = r'href="(/detail/\d+\.html)"[^>]*>([^<]+)</a>'
            matches = re.findall(pattern, response.text)
            
            for match in matches[:5]:  # 只取前5个结果
                link, title = match
                results.append({
                    'source': 'zimuku',
                    'title': title.strip(),
                    'url': f"https://so.zimuku.org{link}",
                    'link': link
                })
            
            return results
            
        except Exception as e:
            print(f"   ⚠️  字幕库搜索失败: {e}")
            return []
    
    def download_zimuku_subtitle(self, detail_url):
        """从字幕库下载字幕"""
        try:
            response = self.session.get(detail_url, timeout=10)
            if response.status_code != 200:
                return None
            
            # 查找下载链接
            import re
            pattern = r'href="(/download/[^"]+)"'
            match = re.search(pattern, response.text)
            
            if match:
                download_url = f"https://so.zimuku.org{match.group(1)}"
                print(f"   📥 下载字幕: {download_url[:60]}...")
                
                dl_response = self.session.get(download_url, timeout=30)
                if dl_response.status_code == 200:
                    return dl_response.content
            
            return None
            
        except Exception as e:
            print(f"   ⚠️  下载失败: {e}")
            return None
    
    def search_subhd(self, query):
        """搜索 SubHD"""
        try:
            # SubHD 搜索需要特殊处理
            search_url = f"https://subhd.tv/search/{quote(query)}"
            print(f"   🔍 搜索 SubHD: {query}")
            
            response = self.session.get(search_url, timeout=10)
            if response.status_code != 200:
                return []
            
            results = []
            import re
            # 查找字幕链接
            pattern = r'href="(/a/\d+)"[^>]*>([^<]+)</a>'
            matches = re.findall(pattern, response.text)
            
            for match in matches[:5]:
                link, title = match
                results.append({
                    'source': 'subhd',
                    'title': title.strip(),
                    'url': f"https://subhd.tv{link}",
                    'link': link
                })
            
            return results
            
        except Exception as e:
            print(f"   ⚠️  SubHD 搜索失败: {e}")
            return []

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.temp_dir = tempfile.mkdtemp(prefix="smb_subtitles_")
        self.stats = {"total": 0, "skipped": 0, "downloaded": 0, "failed": 0}
        self.subtitle_downloader = ChineseSubtitleDownloader()
        
    def connect(self):
        self.conn = SMBConnection(
            SMB_CONFIG["username"], SMB_CONFIG["password"],
            "openclaw-client", SMB_CONFIG["server_name"], use_ntlm_v2=True
        )
        print("🔌 连接 SMB...", end=" ")
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        if connected:
            print("✅")
            return True
        else:
            print("❌")
            return False
    
    def parse_video_info(self, filename):
        """解析视频文件名"""
        # TV Show: ShowName.S01E02.xxx
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        # Movie: Movie.Name.2023.xxx
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        # 常见美剧中文译名映射
        chinese_names = {
            'young sheldon': ['小谢尔顿', '少年谢尔顿'],
            'sheldon': ['小谢尔顿', '少年谢尔顿'],
            'breaking bad': ['绝命毒师'],
            'game of thrones': ['权力的游戏'],
            'friends': ['老友记', '六人行'],
            'the big bang theory': ['生活大爆炸'],
            'stranger things': ['怪奇物语'],
        }
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            
            # 生成搜索查询
            queries = [f"{show_name} S{season:02d}E{episode:02d}"]
            
            # 添加中文译名搜索
            show_lower = show_name.lower()
            for eng_name, cn_names in chinese_names.items():
                if eng_name in show_lower:
                    for cn_name in cn_names:
                        queries.append(f"{cn_name} S{season:02d}E{episode:02d}")
                        queries.append(f"{cn_name} 第{season}季 第{episode}集")
            
            return {
                'type': 'tv',
                'title': show_name,
                'season': season,
                'episode': episode,
                'query': queries[0],
                'queries': queries
            }
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            return {
                'type': 'movie',
                'title': movie_name,
                'year': year,
                'query': f"{movie_name} {year}",
                'queries': [f"{movie_name} {year}"]
            }
        else:
            title = os.path.splitext(filename)[0].replace('.', ' ')
            return {'type': 'unknown', 'title': title, 'query': title, 'queries': [title]}
    
    def scan_videos(self, subdir=""):
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    self.scan_videos(relative_path)
                else:
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        video_info = self.parse_video_info(f.filename)
                        video_info.update({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        self.video_files.append(video_info)
        except Exception as e:
            print(f"⚠️ 扫描失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        base_name = os.path.splitext(video_info['filename'])[0]
        for ext in ['.srt', '.ass', '.vtt', '.ssa']:
            for suffix in ['.zh', '.zh-cn', '.en', '.chs', '']:
                sub_name = f"{base_name}{suffix}{ext}" if suffix else f"{base_name}{ext}"
                sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
                full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                    return True
                except:
                    pass
        return False
    
    def download_subtitles(self, video_info):
        """下载字幕"""
        queries = video_info.get('queries', [video_info['query']])
        
        for query in queries:
            print(f"   🔍 搜索: {query}")
            
            # 尝试字幕库
            results = self.subtitle_downloader.search_zimuku(query)
            
            if results:
                print(f"   ✅ 字幕库找到 {len(results)} 个结果")
                # 下载第一个结果
                subtitle_data = self.subtitle_downloader.download_zimuku_subtitle(results[0]['url'])
                if subtitle_data:
                    return self.process_downloaded_subtitle(subtitle_data, video_info)
            
            # 如果字幕库失败，尝试 SubHD
            results = self.subtitle_downloader.search_subhd(query)
            if results:
                print(f"   ✅ SubHD 找到 {len(results)} 个结果")
                # SubHD 下载逻辑...
                pass
            
            time.sleep(0.5)  # 避免请求过快
        
        return []
    
    def process_downloaded_subtitle(self, data, video_info):
        """处理下载的字幕数据"""
        import zipfile
        import io
        
        downloaded_files = []
        
        try:
            # 尝试解压 ZIP
            with zipfile.ZipFile(io.BytesIO(data)) as zf:
                for name in zf.namelist():
                    if name.endswith(('.srt', '.ass', '.ssa', '.vtt')):
                        # 提取字幕文件
                        local_path = os.path.join(self.temp_dir, os.path.basename(name))
                        with open(local_path, 'wb') as f:
                            f.write(zf.read(name))
                        downloaded_files.append(local_path)
        except zipfile.BadZipFile:
            # 如果不是 ZIP，直接保存
            local_path = os.path.join(self.temp_dir, "subtitle.srt")
            with open(local_path, 'wb') as f:
                f.write(data)
            downloaded_files.append(local_path)
        
        return downloaded_files
    
    def upload_subtitle(self, local_sub_path, video_info):
        """上传字幕到 SMB"""
        sub_filename = os.path.basename(local_sub_path)
        # 重命名为与视频匹配的名称
        video_base = os.path.splitext(video_info['filename'])[0]
        sub_ext = os.path.splitext(sub_filename)[1]
        final_name = f"{video_base}.zh{sub_ext}"
        
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{final_name}".strip("/")
        
        try:
            with open(local_sub_path, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            return final_name
        except Exception as e:
            print(f"   ⚠️ 上传失败: {e}")
            return None
    
    def process_video(self, video_info):
        self.stats["total"] += 1
        print(f"\\n🎬 [{self.stats['total']}/{len(self.video_files)}] {video_info['filename']}")
        print(f"   📺 识别: {video_info['query']}")
        
        if self.check_existing_subtitles(video_info):
            print("   ⏭️ 已有字幕，跳过")
            self.stats["skipped"] += 1
            return True
        
        subtitle_files = self.download_subtitles(video_info)
        
        if not subtitle_files:
            print("   ❌ 未找到字幕")
            self.stats["failed"] += 1
            return False
        
        print(f"   ✅ 下载了 {len(subtitle_files)} 个字幕文件")
        
        uploaded = 0
        for sub_file in subtitle_files:
            result = self.upload_subtitle(sub_file, video_info)
            if result:
                print(f"   📤 上传: {result}")
                uploaded += 1
            os.remove(sub_file)
        
        if uploaded > 0:
            print("   ✅ 完成")
            self.stats["downloaded"] += 1
            return True
        else:
            print("   ❌ 上传失败")
            self.stats["failed"] += 1
            return False
    
    def process_batch(self, start_idx=0, batch_size=10):
        end_idx = min(start_idx + batch_size, len(self.video_files))
        batch = self.video_files[start_idx:end_idx]
        
        print(f"\\n📦 处理第 {start_idx+1}-{end_idx} 个视频\\n")
        
        for video in batch:
            self.process_video(video)
            time.sleep(1)  # 避免请求过快
        
        return end_idx < len(self.video_files)
    
    def run(self, start_idx=0, batch_size=10):
        print("="*60)
        print("🎥 SMB 字幕下载工具 (中文字幕源)")
        print("="*60)
        
        if not self.connect():
            return False
        
        print("🔍 扫描视频文件...")
        self.scan_videos()
        print(f"✅ 找到 {len(self.video_files)} 个视频\\n")
        
        if not self.video_files:
            print("❌ 没有找到视频")
            self.conn.close()
            return False
        
        # 显示内容
        series_groups = {}
        for v in self.video_files:
            title = v.get('title', 'Unknown')
            if title not in series_groups:
                series_groups[title] = []
            series_groups[title].append(v)
        
        print("📋 发现的内容:")
        for title, videos in series_groups.items():
            if videos[0].get('type') == 'tv':
                seasons = set(v.get('season') for v in videos if v.get('season'))
                print(f"   📺 {title} - {len(videos)} 集")
            else:
                print(f"   🎬 {title}")
        print()
        
        # 处理批次
        has_more = self.process_batch(start_idx, batch_size)
        
        print(f"\\n{'='*60}")
        print("📊 统计:")
        print(f"   已处理: {self.stats['total']}")
        print(f"   跳过: {self.stats['skipped']}")
        print(f"   成功: {self.stats['downloaded']}")
        print(f"   失败: {self.stats['failed']}")
        if has_more:
            print(f"\\n📦 还有 {len(self.video_files) - self.stats['total']} 个视频")
            print(f"   继续: python3 {sys.argv[0]} {self.stats['total']}")
        print(f"{'='*60}")
        
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
        self.conn.close()
        print("\\n🔌 SMB 连接已关闭")
        return True

def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    
    manager = SMBSubtitleManager()
    return 0 if manager.run(start_idx, batch_size) else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-subtitle-downloader.py

```python
#!/usr/bin/env python3
"""
SMB 字幕下载与上传工具
功能：
1. 连接到 SMB 服务器浏览视频文件
2. 为每个视频下载字幕
3. 将字幕上传到 SMB 共享中对应的位置
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import subprocess
import json
from pathlib import Path

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# 字幕语言设置
SUBTITLE_LANGUAGES = "zh-cn,en"

class SMBSubtitleDownloader:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.downloaded_subtitles = []
        
    def connect(self):
        """连接 SMB 服务器"""
        self.conn = SMBConnection(
            SMB_CONFIG["username"],
            SMB_CONFIG["password"],
            "openclaw-client",
            SMB_CONFIG["server_name"],
            use_ntlm_v2=True
        )
        
        print(f"正在连接 SMB 服务器 {SMB_CONFIG['server_ip']}...")
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        
        if connected:
            print("✓ SMB 连接成功!\\n")
            return True
        else:
            print("✗ SMB 连接失败")
            return False
    
    def scan_videos(self, subdir=""):
        """递归扫描视频文件"""
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                
                full_path = f"{path}/{f.filename}".strip("/")
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                
                if f.isDirectory:
                    # 递归扫描子目录
                    self.scan_videos(relative_path)
                else:
                    # 检查是否是视频文件
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        self.video_files.append({
                            'filename': f.filename,
                            'remote_path': full_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        
        except Exception as e:
            print(f"扫描目录失败 {path}: {e}")
    
    def download_subtitle(self, video_info):
        """为单个视频下载字幕"""
        filename = video_info['filename']
        print(f"\\n处理: {filename}")
        
        # 创建本地临时目录
        temp_dir = "/tmp/smb_subtitles"
        os.makedirs(temp_dir, exist_ok=True)
        
        # 检查是否已有字幕文件
        base_name = os.path.splitext(filename)[0]
        subtitle_extensions = ['.srt', '.ass', '.vtt', '.sub']
        
        existing_subtitles = []
        for ext in subtitle_extensions:
            for lang in ['zh-cn', 'en', 'zh']:
                sub_name = f"{base_name}.{lang}{ext}"
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], 
                                          f"{video_info['remote_path']}/{sub_name}")
                    existing_subtitles.append(sub_name)
                except:
                    pass
        
        if existing_subtitles:
            print(f"  ⏭️  已存在字幕: {', '.join(existing_subtitles)}")
            return True
        
        # 使用 OpenSubtitles 下载字幕
        print(f"  🔍 正在搜索字幕...")
        
        # 解析视频信息
        # 从文件名提取剧集信息
        import re
        
        # TV Show 模式: ShowName.S01E02...
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        # 电影模式
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            print(f"  📺 识别为: {show_name} S{season:02d}E{episode:02d}")
            query = f"{show_name} S{season:02d}E{episode:02d}"
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            print(f"  🎬 识别为: {movie_name} ({year})")
            query = f"{movie_name} {year}"
        else:
            query = os.path.splitext(filename)[0].replace('.', ' ')
            print(f"  🎥 使用文件名搜索: {query}")
        
        # 这里可以调用 opensubtitles API 下载字幕
        # 由于需要 API 密钥，这里先创建一个占位符
        print(f"  ⚠️  字幕下载功能需要配置 OpenSubtitles API")
        print(f"     搜索关键词: {query}")
        
        return False
    
    def upload_subtitle(self, local_file, remote_dir, remote_filename):
        """上传字幕到 SMB"""
        try:
            remote_path = f"{SMB_CONFIG['remote_path']}/{remote_dir}/{remote_filename}".strip("/")
            
            with open(local_file, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            
            print(f"  ✓ 上传成功: {remote_filename}")
            return True
            
        except Exception as e:
            print(f"  ✗ 上传失败: {e}")
            return False
    
    def process_all(self):
        """处理所有视频文件"""
        print("="*60)
        print("SMB 字幕下载工具")
        print("="*60)
        print(f"\\n服务器: {SMB_CONFIG['server_ip']}")
        print(f"共享: {SMB_CONFIG['share_name']}")
        print(f"路径: {SMB_CONFIG['remote_path']}")
        print(f"字幕语言: {SUBTITLE_LANGUAGES}")
        print()
        
        # 连接 SMB
        if not self.connect():
            return False
        
        # 扫描视频文件
        print("正在扫描视频文件...")
        self.scan_videos()
        
        print(f"\\n找到 {len(self.video_files)} 个视频文件\\n")
        
        if not self.video_files:
            print("没有找到视频文件")
            self.conn.close()
            return False
        
        # 处理每个视频
        processed = 0
        skipped = 0
        failed = 0
        
        for video in self.video_files:
            result = self.download_subtitle(video)
            if result:
                processed += 1
            else:
                skipped += 1
        
        print(f"\\n{'='*60}")
        print("处理完成!")
        print(f"  总计: {len(self.video_files)} 个视频")
        print(f"  已有字幕: {skipped} 个")
        print(f"  待下载: {len(self.video_files) - processed - skipped} 个")
        print(f"{'='*60}")
        
        self.conn.close()
        return True

def main():
    downloader = SMBSubtitleDownloader()
    success = downloader.process_all()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-subtitle-shooter.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具 (使用伪射手 API)
伪射手 API: https://www.shooter.cn/api/ 的第三方镜像
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import re
import time
import json
import hashlib
import tempfile
import requests
from io import BytesIO
from pathlib import Path

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# 伪射手 API 配置
SHOOTER_API = "https://www.shooter.cn/api/subapi.php"

def calculate_file_hash(filepath):
    """计算射手网的文件哈希"""
    # 射手网哈希算法：文件前 4KB、中间 4KB、最后 4KB 的 MD5
    if not os.path.exists(filepath):
        return None
    
    size = os.path.getsize(filepath)
    if size < 8192:
        # 小文件：整个文件 MD5
        with open(filepath, 'rb') as f:
            return hashlib.md5(f.read()).hexdigest()
    
    hashes = []
    with open(filepath, 'rb') as f:
        # 前 4KB
        hashes.append(hashlib.md5(f.read(4096)).hexdigest())
        
        # 中间 4KB
        f.seek(size // 2)
        hashes.append(hashlib.md5(f.read(4096)).hexdigest())
        
        # 最后 4KB
        f.seek(-4096, 2)
        hashes.append(hashlib.md5(f.read(4096)).hexdigest())
    
    return ';'.join(hashes)

class ShooterSubtitleDownloader:
    """射手网字幕下载器"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def search_by_filename(self, filename, language='Chn'):
        """使用文件名搜索字幕"""
        try:
            # 射手网 API 参数
            params = {
                'filehash': '',
                'pathinfo': filename,
                'format': 'json',
                'lang': language
            }
            
            print(f"   🔍 搜索射手网: {filename[:50]}...")
            
            response = self.session.post(SHOOTER_API, data=params, timeout=30)
            
            if response.status_code != 200:
                print(f"   ⚠️  HTTP {response.status_code}")
                return []
            
            try:
                data = response.json()
            except:
                # 可能没有字幕，返回空
                return []
            
            if not data or not isinstance(data, list):
                return []
            
            subtitles = []
            for item in data:
                if 'Files' in item:
                    for file_info in item['Files']:
                        subtitles.append({
                            'ext': file_info.get('Ext', 'srt'),
                            'link': file_info.get('Link', ''),
                            'delay': file_info.get('Delay', 0)
                        })
            
            return subtitles
            
        except Exception as e:
            print(f"   ⚠️  搜索失败: {e}")
            return []
    
    def download_subtitle(self, link):
        """下载字幕文件"""
        try:
            response = self.session.get(link, timeout=30)
            if response.status_code == 200:
                return response.content
            return None
        except Exception as e:
            print(f"   ⚠️  下载失败: {e}")
            return None

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.temp_dir = tempfile.mkdtemp(prefix="smb_subtitles_")
        self.stats = {"total": 0, "skipped": 0, "downloaded": 0, "failed": 0}
        self.subtitle_downloader = ShooterSubtitleDownloader()
        
    def connect(self):
        self.conn = SMBConnection(
            SMB_CONFIG["username"], SMB_CONFIG["password"],
            "openclaw-client", SMB_CONFIG["server_name"], use_ntlm_v2=True
        )
        print("🔌 连接 SMB...", end=" ")
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        if connected:
            print("✅")
            return True
        else:
            print("❌")
            return False
    
    def parse_video_info(self, filename):
        """解析视频文件名"""
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            return {
                'type': 'tv',
                'title': show_name,
                'season': season,
                'episode': episode,
                'query': f"{show_name} S{season:02d}E{episode:02d}"
            }
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            return {
                'type': 'movie',
                'title': movie_name,
                'year': year,
                'query': f"{movie_name} {year}"
            }
        else:
            title = os.path.splitext(filename)[0].replace('.', ' ')
            return {'type': 'unknown', 'title': title, 'query': title}
    
    def scan_videos(self, subdir=""):
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    self.scan_videos(relative_path)
                else:
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        video_info = self.parse_video_info(f.filename)
                        video_info.update({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        self.video_files.append(video_info)
        except Exception as e:
            print(f"⚠️ 扫描失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        base_name = os.path.splitext(video_info['filename'])[0]
        for ext in ['.srt', '.ass', '.vtt', '.ssa']:
            for suffix in ['.zh', '.zh-cn', '.en', '.chs', '']:
                sub_name = f"{base_name}{suffix}{ext}" if suffix else f"{base_name}{ext}"
                sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
                full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
                try:
                    self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                    return True
                except:
                    pass
        return False
    
    def download_subtitles(self, video_info):
        """下载字幕"""
        filename = video_info['filename']
        
        # 尝试用文件名搜索
        subtitles = self.subtitle_downloader.search_by_filename(filename, 'Chn')
        
        if not subtitles:
            # 尝试用查询词搜索
            query = video_info['query']
            subtitles = self.subtitle_downloader.search_by_filename(query, 'Chn')
        
        if not subtitles:
            return []
        
        print(f"   ✅ 找到 {len(subtitles)} 个字幕")
        
        downloaded_files = []
        for i, sub in enumerate(subtitles):
            link = sub.get('link', '')
            ext = sub.get('ext', 'srt')
            
            if not link:
                continue
            
            print(f"   📥 下载字幕 {i+1}/{len(subtitles)}...")
            data = self.subtitle_downloader.download_subtitle(link)
            
            if data:
                # 保存到临时文件
                local_path = os.path.join(self.temp_dir, f"subtitle_{i}.{ext}")
                with open(local_path, 'wb') as f:
                    f.write(data)
                downloaded_files.append(local_path)
        
        return downloaded_files
    
    def upload_subtitle(self, local_sub_path, video_info, index=0):
        """上传字幕到 SMB"""
        sub_filename = os.path.basename(local_sub_path)
        video_base = os.path.splitext(video_info['filename'])[0]
        sub_ext = os.path.splitext(sub_filename)[1]
        
        if index == 0:
            final_name = f"{video_base}.zh{sub_ext}"
        else:
            final_name = f"{video_base}.zh.{index}{sub_ext}"
        
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{final_name}".strip("/")
        
        try:
            with open(local_sub_path, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            return final_name
        except Exception as e:
            print(f"   ⚠️ 上传失败: {e}")
            return None
    
    def process_video(self, video_info):
        self.stats["total"] += 1
        print(f"\\n🎬 [{self.stats['total']}/{len(self.video_files)}] {video_info['filename']}")
        print(f"   📺 识别: {video_info['query']}")
        
        if self.check_existing_subtitles(video_info):
            print("   ⏭️ 已有字幕，跳过")
            self.stats["skipped"] += 1
            return True
        
        subtitle_files = self.download_subtitles(video_info)
        
        if not subtitle_files:
            print("   ❌ 未找到字幕")
            self.stats["failed"] += 1
            return False
        
        uploaded = 0
        for i, sub_file in enumerate(subtitle_files):
            result = self.upload_subtitle(sub_file, video_info, i)
            if result:
                print(f"   📤 上传: {result}")
                uploaded += 1
            os.remove(sub_file)
        
        if uploaded > 0:
            print("   ✅ 完成")
            self.stats["downloaded"] += 1
            return True
        else:
            print("   ❌ 上传失败")
            self.stats["failed"] += 1
            return False
    
    def process_batch(self, start_idx=0, batch_size=10):
        end_idx = min(start_idx + batch_size, len(self.video_files))
        batch = self.video_files[start_idx:end_idx]
        
        print(f"\\n📦 处理第 {start_idx+1}-{end_idx} 个视频\\n")
        
        for video in batch:
            self.process_video(video)
            time.sleep(1)  # 避免请求过快
        
        return end_idx < len(self.video_files)
    
    def run(self, start_idx=0, batch_size=10):
        print("="*60)
        print("🎥 SMB 字幕下载工具 (射手网 API)")
        print("="*60)
        
        if not self.connect():
            return False
        
        print("🔍 扫描视频文件...")
        self.scan_videos()
        print(f"✅ 找到 {len(self.video_files)} 个视频\\n")
        
        if not self.video_files:
            print("❌ 没有找到视频")
            self.conn.close()
            return False
        
        # 显示内容
        series_groups = {}
        for v in self.video_files:
            title = v.get('title', 'Unknown')
            if title not in series_groups:
                series_groups[title] = []
            series_groups[title].append(v)
        
        print("📋 发现的内容:")
        for title, videos in series_groups.items():
            if videos[0].get('type') == 'tv':
                print(f"   📺 {title} - {len(videos)} 集")
            else:
                print(f"   🎬 {title}")
        print()
        
        # 处理批次
        has_more = self.process_batch(start_idx, batch_size)
        
        print(f"\\n{'='*60}")
        print("📊 统计:")
        print(f"   已处理: {self.stats['total']}")
        print(f"   跳过: {self.stats['skipped']}")
        print(f"   成功: {self.stats['downloaded']}")
        print(f"   失败: {self.stats['failed']}")
        if has_more:
            print(f"\\n📦 还有 {len(self.video_files) - self.stats['total']} 个视频")
            print(f"   继续: python3 {sys.argv[0]} {self.stats['total']}")
        print(f"{'='*60}")
        
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
        self.conn.close()
        print("\\n🔌 SMB 连接已关闭")
        return True

def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    
    manager = SMBSubtitleManager()
    return 0 if manager.run(start_idx, batch_size) else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/smb-subtitle-subliminal.py

```python
#!/usr/bin/env python3
"""
SMB 字幕自动下载与上传工具 (使用 subliminal)
完整功能：
1. 扫描 SMB 共享中的视频文件
2. 使用 subliminal 下载字幕
3. 将字幕上传到对应文件夹
"""

from smb.SMBConnection import SMBConnection
import os
import sys
import subprocess
import tempfile
import re
from pathlib import Path
from io import BytesIO

# SMB 配置
SMB_CONFIG = {
    "username": "13917908083",
    "password": "Roger0808",
    "server_name": "Z4ProPlus-X6L8",
    "server_ip": "192.168.1.246",
    "share_name": "super8083",
    "remote_path": "qb/downloads"
}

# 字幕语言设置
DEFAULT_LANGUAGES = ["zh", "en"]  # subliminal 使用 ISO 639-3 代码

class SMBSubtitleManager:
    def __init__(self):
        self.conn = None
        self.video_files = []
        self.temp_dir = tempfile.mkdtemp(prefix="smb_subtitles_")
        self.stats = {
            "total": 0,
            "skipped": 0,
            "downloaded": 0,
            "failed": 0
        }
        
    def connect(self):
        """连接 SMB 服务器"""
        self.conn = SMBConnection(
            SMB_CONFIG["username"],
            SMB_CONFIG["password"],
            "openclaw-client",
            SMB_CONFIG["server_name"],
            use_ntlm_v2=True
        )
        
        print(f"🔌 正在连接 SMB 服务器 {SMB_CONFIG['server_ip']}...")
        
        connected = self.conn.connect(SMB_CONFIG["server_ip"], 445, timeout=10)
        
        if connected:
            print("✅ SMB 连接成功!\\n")
            return True
        else:
            print("❌ SMB 连接失败")
            return False
    
    def parse_video_info(self, filename):
        """解析视频文件名提取剧集信息"""
        # TV Show 模式: ShowName.S01E02.xxx
        tv_match = re.search(r'([^.]+)\.S(\d+)E(\d+)', filename, re.IGNORECASE)
        
        # 电影模式: Movie.Name.2023.xxx
        movie_match = re.search(r'^(.+?)\s*(\d{4})', filename)
        
        if tv_match:
            show_name = tv_match.group(1).replace('.', ' ')
            season = int(tv_match.group(2))
            episode = int(tv_match.group(3))
            return {
                'type': 'tv',
                'title': show_name,
                'season': season,
                'episode': episode,
                'query': f"{show_name} S{season:02d}E{episode:02d}"
            }
        elif movie_match:
            movie_name = movie_match.group(1).replace('.', ' ').strip()
            year = movie_match.group(2)
            return {
                'type': 'movie',
                'title': movie_name,
                'year': year,
                'query': f"{movie_name} {year}"
            }
        else:
            title = os.path.splitext(filename)[0].replace('.', ' ')
            return {
                'type': 'unknown',
                'title': title,
                'query': title
            }
    
    def scan_videos(self, subdir=""):
        """递归扫描视频文件"""
        path = f"{SMB_CONFIG['remote_path']}/{subdir}".strip("/")
        
        try:
            files = self.conn.listPath(SMB_CONFIG["share_name"], path)
            
            for f in files:
                if f.filename in ['.', '..', '.DS_Store']:
                    continue
                
                relative_path = f"{subdir}/{f.filename}".strip("/") if subdir else f.filename
                full_remote_path = f"{path}/{f.filename}".strip("/")
                
                if f.isDirectory:
                    self.scan_videos(relative_path)
                else:
                    video_exts = ['.mkv', '.mp4', '.avi', '.mov', '.wmv', '.flv', '.webm']
                    if any(f.filename.lower().endswith(ext) for ext in video_exts):
                        video_info = self.parse_video_info(f.filename)
                        video_info.update({
                            'filename': f.filename,
                            'remote_path': full_remote_path,
                            'relative_dir': subdir,
                            'size': f.file_size
                        })
                        self.video_files.append(video_info)
                        
        except Exception as e:
            print(f"⚠️  扫描目录失败 {path}: {e}")
    
    def check_existing_subtitles(self, video_info):
        """检查是否已存在字幕文件"""
        base_name = os.path.splitext(video_info['filename'])[0]
        subtitle_extensions = ['.srt', '.ass', '.vtt', '.sub', '.zh.srt', '.en.srt']
        existing = []
        
        for ext in subtitle_extensions:
            sub_name = f"{base_name}{ext}"
            sub_path = f"{video_info['relative_dir']}/{sub_name}".strip("/")
            full_path = f"{SMB_CONFIG['remote_path']}/{sub_path}".strip("/")
            
            try:
                self.conn.getAttributes(SMB_CONFIG["share_name"], full_path)
                existing.append(sub_name)
            except:
                pass
        
        return existing
    
    def download_video_from_smb(self, video_info):
        """从 SMB 下载视频文件到本地临时目录"""
        local_path = os.path.join(self.temp_dir, video_info['filename'])
        
        try:
            with open(local_path, 'wb') as f:
                self.conn.retrieveFile(SMB_CONFIG["share_name"], video_info['remote_path'], f)
            return local_path
        except Exception as e:
            print(f"   ⚠️  下载视频失败: {e}")
            return None
    
    def download_subtitles_with_subliminal(self, video_path):
        """使用 subliminal 下载字幕"""
        video_dir = os.path.dirname(video_path)
        video_name = os.path.basename(video_path)
        
        # 构建 subliminal 命令 - 添加 --force 强制重新下载，--verbose 显示更多信息
        lang_args = []
        for lang in DEFAULT_LANGUAGES:
            lang_args.extend(['-l', lang])
        
        cmd = ['subliminal', 'download', '--force'] + lang_args + [video_path]
        
        print(f"   🛠️  执行: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=120
            )
            
            print(f"   📤 subliminal 输出: {result.stdout[:500] if result.stdout else '(无)'}")
            if result.stderr:
                print(f"   ⚠️  subliminal 错误: {result.stderr[:500]}")
            
            # 检查是否下载成功
            base_name = os.path.splitext(video_name)[0]
            downloaded = []
            
            # 检查各种可能的字幕文件名格式
            for ext in ['.srt', '.ass', '.vtt']:
                # 格式: video.zh.srt
                for lang in ['zh', 'en', 'zho', 'eng']:
                    sub_file = os.path.join(video_dir, f"{base_name}.{lang}{ext}")
                    if os.path.exists(sub_file):
                        downloaded.append(sub_file)
                
                # 格式: video.srt (没有语言代码)
                sub_file_simple = os.path.join(video_dir, f"{base_name}{ext}")
                if os.path.exists(sub_file_simple) and sub_file_simple not in downloaded:
                    downloaded.append(sub_file_simple)
            
            return downloaded
            
        except subprocess.TimeoutExpired:
            print(f"   ⚠️  subliminal 超时")
            return []
        except Exception as e:
            print(f"   ⚠️  subliminal 错误: {e}")
            return []
    
    def upload_subtitle_to_smb(self, local_sub_path, video_info):
        """上传字幕到 SMB"""
        sub_filename = os.path.basename(local_sub_path)
        
        # 确保字幕文件名匹配视频文件名
        video_base = os.path.splitext(video_info['filename'])[0]
        sub_ext = os.path.splitext(sub_filename)[1]
        
        # 检查是否包含语言代码
        if '.zh.' in sub_filename or '.en.' in sub_filename:
            final_sub_name = sub_filename
        else:
            # 默认添加中文标记
            final_sub_name = f"{video_base}.zh{sub_ext}"
        
        remote_path = f"{SMB_CONFIG['remote_path']}/{video_info['relative_dir']}/{final_sub_name}".strip("/")
        
        try:
            with open(local_sub_path, 'rb') as f:
                self.conn.storeFile(SMB_CONFIG["share_name"], remote_path, f)
            return final_sub_name
            
        except Exception as e:
            print(f"   ⚠️  上传失败: {e}")
            return None
    
    def process_video(self, video_info):
        """处理单个视频文件"""
        print(f"\\n🎬 [{self.stats['total']+1}/{len(self.video_files)}] {video_info['filename']}")
        print(f"   📺 识别: {video_info['query']}")
        
        # 检查现有字幕
        existing = self.check_existing_subtitles(video_info)
        if existing:
            print(f"   ⏭️  已存在字幕，跳过")
            self.stats["skipped"] += 1
            self.stats["total"] += 1
            return True
        
        # 下载视频到本地
        print(f"   📥 从 SMB 下载视频...")
        local_video = self.download_video_from_smb(video_info)
        
        if not local_video:
            print(f"   ❌ 视频下载失败")
            self.stats["failed"] += 1
            self.stats["total"] += 1
            return False
        
        print(f"   ✅ 视频下载完成")
        
        # 下载字幕
        print(f"   🔍 使用 subliminal 搜索字幕...")
        subtitle_files = self.download_subtitles_with_subliminal(local_video)
        
        if not subtitle_files:
            print(f"   ❌ 未找到字幕")
            self.stats["failed"] += 1
            self.stats["total"] += 1
            # 清理本地视频
            os.remove(local_video)
            return False
        
        print(f"   ✅ 找到 {len(subtitle_files)} 个字幕")
        
        # 上传字幕到 SMB
        uploaded = []
        for sub_file in subtitle_files:
            result = self.upload_subtitle_to_smb(sub_file, video_info)
            if result:
                uploaded.append(result)
                print(f"   📤 上传: {result}")
        
        # 清理本地文件
        os.remove(local_video)
        for sub_file in subtitle_files:
            if os.path.exists(sub_file):
                os.remove(sub_file)
        
        if uploaded:
            print(f"   ✅ 成功上传 {len(uploaded)} 个字幕")
            self.stats["downloaded"] += 1
            self.stats["total"] += 1
            return True
        else:
            print(f"   ❌ 字幕上传失败")
            self.stats["failed"] += 1
            self.stats["total"] += 1
            return False
    
    def process_all(self):
        """处理所有视频文件"""
        print("="*60)
        print("🎥 SMB 字幕自动下载工具 (subliminal)")
        print("="*60)
        print(f"\\n📡 服务器: {SMB_CONFIG['server_ip']}")
        print(f"📁 共享: {SMB_CONFIG['share_name']}")
        print(f"📂 路径: {SMB_CONFIG['remote_path']}")
        print(f"🌐 字幕语言: {', '.join(DEFAULT_LANGUAGES)}")
        print(f"📁 临时目录: {self.temp_dir}")
        print()
        
        # 连接 SMB
        if not self.connect():
            return False
        
        # 扫描视频文件
        print("🔍 正在扫描视频文件...")
        self.scan_videos()
        
        print(f"\\n📊 找到 {len(self.video_files)} 个视频文件\\n")
        
        if not self.video_files:
            print("❌ 没有找到视频文件")
            self.conn.close()
            return False
        
        # 按剧集分组显示
        series_groups = {}
        for v in self.video_files:
            title = v.get('title', 'Unknown')
            if title not in series_groups:
                series_groups[title] = []
            series_groups[title].append(v)
        
        print("📋 发现的内容:")
        for title, videos in series_groups.items():
            if videos[0].get('type') == 'tv' and videos[0].get('season'):
                seasons = set(v.get('season') for v in videos if v.get('season'))
                print(f"   📺 {title} - {len(videos)} 集 (季: {', '.join(map(str, sorted(seasons)))})")
            else:
                print(f"   🎬 {title} - {len(videos)} 个文件")
        print()
        
        # 确认是否继续
        print(f"将为 {len(self.video_files)} 个视频下载字幕")
        print("按 Ctrl+C 取消，或等待 5 秒继续...")
        import time
        try:
            time.sleep(5)
        except KeyboardInterrupt:
            print("\\n\\n已取消")
            self.conn.close()
            return False
        
        print("\\n开始处理...\\n")
        
        # 处理每个视频
        for video in self.video_files:
            self.process_video(video)
        
        # 显示统计
        print(f"\\n{'='*60}")
        print("📊 处理完成!")
        print(f"   总计: {self.stats['total']} 个视频")
        print(f"   ⏭️  跳过 (已有字幕): {self.stats['skipped']}")
        print(f"   ✅ 下载成功: {self.stats['downloaded']}")
        print(f"   ❌ 失败: {self.stats['failed']}")
        print(f"{'='*60}")
        
        # 清理临时目录
        import shutil
        shutil.rmtree(self.temp_dir, ignore_errors=True)
        
        self.conn.close()
        print("\\n🔌 SMB 连接已关闭")
        return True

def main():
    manager = SMBSubtitleManager()
    success = manager.process_all()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
```

### scripts/subtitle-download.sh

```shell
#!/bin/bash

# 字幕下载脚本（含备选方案）
# 用途：自动为视频文件下载匹配的字幕
# 支持：subliminal / subfinder / OpenSubtitles API

set -e

# 配置
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_DIR="$(dirname "$SCRIPT_DIR")/config"

# OpenSubtitles API 配置（可选）
OPENSUBTITLES_API_KEY="${OPENSUBTITLES_API_KEY:-}"
OPENSUBTITLES_API="https://api.opensubtitles.com/api/v1"

# 如果没有环境变量，尝试从配置文件读取
if [[ -z "$OPENSUBTITLES_API_KEY" && -f "$CONFIG_DIR/opensubtitles.key" ]]; then
    OPENSUBTITLES_API_KEY=$(cat "$CONFIG_DIR/opensubtitles.key" | tr -d '[:space:]')
fi

# 默认语言：中文简体 + 英文
DEFAULT_LANGUAGES="zh-cn,en"

# 帮助信息
usage() {
    echo "用法: subtitle-download.sh [选项]"
    echo ""
    echo "选项："
    echo "  -f, --file <文件>      单个视频文件路径"
    echo "  -d, --directory <目录> 批量处理目录下的所有视频"
    echo "  -l, --languages <语言> 字幕语言，逗号分隔 (默认: $DEFAULT_LANGUAGES)"
    echo "  -k, --api-key <key>    OpenSubtitles API Key（可选）"
    echo "  -r, --recursive        递归处理子目录"
    echo "  --subliminal           强制使用 subliminal（推荐，无需API）"
    echo "  --subfinder            强制使用 subfinder（备选）"
    echo "  -h, --help             显示帮助信息"
    echo ""
    echo "语言代码："
    echo "  zh       中文（自动简/繁）"
    echo "  zh-cn    中文简体"
    echo "  zh-tw    中文繁体"
    echo "  en       英文"
    echo "  ja       日文"
    echo "  ko       韩文"
    echo ""
    echo "示例："
    echo "  subtitle-download.sh -f \"/path/to/movie.mkv\""
    echo "  subtitle-download.sh -d \"/path/to/tv/show\" -l zh,en"
    echo "  subtitle-download.sh -f \"video.mkv\" --subliminal"
    exit 1
}

# 检查 subliminal 是否安装
check_subliminal() {
    command -v subliminal >/dev/null 2>&1
}

# 检查 subfinder 是否安装
check_subfinder() {
    command -v subfinder >/dev/null 2>&1
}

# 解析视频文件名，提取剧集信息
parse_video_filename() {
    local filename="$1"
    local basename=$(basename "$filename")
    
    # 初始化变量
    local series_name=""
    local season=""
    local episode=""
    local year=""
    
    # 尝试匹配 TV 剧集格式: Name.S01E05.xxx 或 Name.S01E05E06.xxx
    if [[ "$basename" =~ ([^.]+)[.\s_-]*[Ss]([0-9]+)[Ee]([0-9]+) ]]; then
        series_name="${BASH_REMATCH[1]}"
        season="${BASH_REMATCH[2]}"
        episode="${BASH_REMATCH[3]}"
    # 尝试匹配: Name.1x05.xxx
    elif [[ "$basename" =~ ([^.]+)[.\s_-]*([0-9]+)x([0-9]+) ]]; then
        series_name="${BASH_REMATCH[1]}"
        season="${BASH_REMATCH[2]}"
        episode="${BASH_REMATCH[3]}"
    # 尝试匹配电影格式: Movie.Name.2023.xxx
    elif [[ "$basename" =~ ([^.]+\.[^.]+)\.([0-9]{4}) ]]; then
        series_name="${BASH_REMATCH[1]}"
        year="${BASH_REMATCH[2]}"
    # 默认使用文件名（去掉扩展名）
    else
        series_name="${basename%.*}"
    fi
    
    # 清理剧名中的点，替换为空格
    series_name=$(echo "$series_name" | sed 's/\./ /g' | sed 's/_/ /g' | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')
    
    echo "$series_name|$season|$episode|$year"
}

# 转换语言代码到 subliminal 格式
convert_lang_to_subliminal() {
    local lang="$1"
    case "$lang" in
        zh|zh-cn|zh_cn) echo "zho" ;;
        zh-tw|zh_tw|zht) echo "zht" ;;
        en) echo "eng" ;;
        ja|jp) echo "jpn" ;;
        ko) echo "kor" ;;
        fr) echo "fra" ;;
        de) echo "deu" ;;
        es) echo "spa" ;;
        it) echo "ita" ;;
        ru) echo "rus" ;;
        *) echo "$lang" ;;
    esac
}

# 使用 subliminal 下载字幕
download_with_subliminal() {
    local video_file="$1"
    local languages="$2"
    
    echo "   🛠️  使用 subliminal 下载字幕..."
    
    # 转换语言代码
    local subliminal_langs=""
    IFS=',' read -ra LANG_ARRAY <<< "$languages"
    for lang in "${LANG_ARRAY[@]}"; do
        local subliminal_lang=$(convert_lang_to_subliminal "$lang")
        subliminal_langs="$subliminal_langs -l $subliminal_lang"
    done
    
    # 运行 subliminal
    if subliminal download $subliminal_langs "$video_file" 2>/dev/null; then
        echo "   ✅ 字幕下载成功"
        return 0
    else
        echo "   ❌ subliminal 下载失败"
        return 1
    fi
}

# 使用 subfinder 下载字幕
download_with_subfinder() {
    local video_file="$1"
    local languages="$2"
    
    echo "   🛠️  使用 subfinder 下载字幕..."
    
    # subfinder 使用 --help 查看参数
    # 基本用法: subfinder -v video.mkv
    if subfinder -v "$video_file" 2>/dev/null; then
        echo "   ✅ 字幕下载成功"
        return 0
    else
        echo "   ❌ subfinder 下载失败"
        return 1
    fi
}

# 搜索 OpenSubtitles
search_opensubtitles() {
    local query="$1"
    local season="$2"
    local episode="$3"
    local languages="$4"
    
    local search_url="$OPENSUBTITLES_API/subtitles"
    local params="query=$(echo "$query" | jq -sRr @uri)"
    
    if [[ -n "$season" ]]; then
        params="$params&season_number=$season"
    fi
    
    if [[ -n "$episode" ]]; then
        params="$params&episode_number=$episode"
    fi
    
    if [[ -n "$languages" ]]; then
        params="$params&languages=$languages"
    fi
    
    curl -s -X GET "$search_url?$params" \
        -H "Api-Key: $OPENSUBTITLES_API_KEY" \
        -H "Content-Type: application/json" 2>/dev/null
}

# 从 OpenSubtitles 下载
download_from_opensubtitles() {
    local file_id="$1"
    local output_path="$2"
    
    local download_response=$(curl -s -X POST "$OPENSUBTITLES_API/download" \
        -H "Api-Key: $OPENSUBTITLES_API_KEY" \
        -H "Content-Type: application/json" \
        -d "{\"file_id\": $file_id}" 2>/dev/null)
    
    local download_link=$(echo "$download_response" | jq -r '.link // empty')
    
    if [[ -z "$download_link" || "$download_link" == "null" ]]; then
        return 1
    fi
    
    curl -s -L "$download_link" -o "$output_path" 2>/dev/null
    [[ -f "$output_path" ]]
}

# 使用 OpenSubtitles API 下载字幕
download_with_opensubtitles() {
    local video_file="$1"
    local languages="$2"
    
    echo "   🛠️  使用 OpenSubtitles API 下载字幕..."
    
    # 解析文件名
    local parsed=$(parse_video_filename "$video_file")
    local series_name=$(echo "$parsed" | cut -d'|' -f1)
    local season=$(echo "$parsed" | cut -d'|' -f2)
    local episode=$(echo "$parsed" | cut -d'|' -f3)
    
    # 搜索字幕
    local search_result=$(search_opensubtitles "$series_name" "$season" "$episode" "$languages")
    
    if [[ -z "$search_result" ]] || echo "$search_result" | grep -q '"error"'; then
        echo "   ❌ OpenSubtitles API 错误或不可用"
        return 1
    fi
    
    local data_count=$(echo "$search_result" | jq -r '.data | length // 0')
    
    if [[ "$data_count" -eq 0 ]]; then
        echo "   ❌ 未找到字幕"
        return 1
    fi
    
    local video_dir=$(dirname "$video_file")
    local video_basename=$(basename "$video_file")
    local video_name="${video_basename%.*}"
    local success=false
    
    # 按语言下载
    IFS=',' read -ra LANG_ARRAY <<< "$languages"
    for lang in "${LANG_ARRAY[@]}"; do
        lang=$(echo "$lang" | tr -d '[:space:]')
        
        local best_subtitle=$(echo "$search_result" | jq -r --arg lang "$lang" '
            .data | 
            map(select(.attributes.language == $lang)) | 
            sort_by(.attributes.ratings | tonumber // 0) | 
            reverse | 
            .[0] // empty
        ')
        
        if [[ -z "$best_subtitle" || "$best_subtitle" == "null" ]]; then
            continue
        fi
        
        local file_id=$(echo "$best_subtitle" | jq -r '.attributes.files[0].file_id // empty')
        local sub_format=$(echo "$best_subtitle" | jq -r '.attributes.format // "srt"')
        
        if [[ -z "$file_id" ]]; then
            continue
        fi
        
        local output_file="$video_dir/$video_name.$lang.$sub_format"
        
        if [[ -f "$output_file" ]]; then
            echo "   ⏭️  $lang 字幕已存在，跳过"
            success=true
            continue
        fi
        
        if download_from_opensubtitles "$file_id" "$output_file"; then
            echo "   ✅ 已下载 $lang 字幕"
            success=true
        fi
    done
    
    $success
}

# 智能下载字幕（自动选择最佳工具）
download_subtitle_smart() {
    local video_file="$1"
    local languages="$2"
    local force_tool="$3"
    
    local success=false
    
    case "$force_tool" in
        subliminal)
            if check_subliminal; then
                download_with_subliminal "$video_file" "$languages" && success=true
            else
                echo "   ❌ subliminal 未安装"
            fi
            ;;
        subfinder)
            if check_subfinder; then
                download_with_subfinder "$video_file" "$languages" && success=true
            else
                echo "   ❌ subfinder 未安装"
            fi
            ;;
        opensubtitles)
            if [[ -n "$OPENSUBTITLES_API_KEY" ]]; then
                download_with_opensubtitles "$video_file" "$languages" && success=true
            else
                echo "   ❌ OpenSubtitles API Key 未配置"
            fi
            ;;
        *)
            # 自动选择工具
            # 优先使用 subliminal（效果最好）
            if check_subliminal; then
                if download_with_subliminal "$video_file" "$languages"; then
                    success=true
                fi
            fi
            
            # 如果失败，尝试 subfinder
            if ! $success && check_subfinder; then
                if download_with_subfinder "$video_file" "$languages"; then
                    success=true
                fi
            fi
            
            # 最后尝试 OpenSubtitles API
            if ! $success && [[ -n "$OPENSUBTITLES_API_KEY" ]]; then
                if download_with_opensubtitles "$video_file" "$languages"; then
                    success=true
                fi
            fi
            ;;
    esac
    
    $success
}

# 处理单个视频文件
process_video_file() {
    local video_file="$1"
    local languages="$2"
    local force_tool="$3"
    
    echo ""
    echo "📁 处理: $(basename "$video_file")"
    
    if [[ ! -f "$video_file" ]]; then
        echo "   ❌ 文件不存在"
        return 1
    fi
    
    # 解析文件名信息
    local parsed=$(parse_video_filename "$video_file")
    local series_name=$(echo "$parsed" | cut -d'|' -f1)
    local season=$(echo "$parsed" | cut -d'|' -f2)
    local episode=$(echo "$parsed" | cut -d'|' -f3)
    
    echo "   📺 识别: $series_name"
    [[ -n "$season" ]] && echo "   📅 季: $season"
    [[ -n "$episode" ]] && echo "   🎬 集: $episode"
    
    # 下载字幕
    if download_subtitle_smart "$video_file" "$languages" "$force_tool"; then
        return 0
    else
        echo "   ❌ 所有字幕源都失败"
        return 1
    fi
}

# 批量处理目录
process_directory() {
    local directory="$1"
    local languages="$2"
    local force_tool="$3"
    local recursive="$4"
    
    echo ""
    echo "📂 批量处理目录: $directory"
    
    if [[ ! -d "$directory" ]]; then
        echo "❌ 目录不存在"
        exit 1
    fi
    
    local find_depth=""
    [[ "$recursive" == "true" ]] || find_depth="-maxdepth 1"
    
    local video_extensions="mp4|mkv|avi|mov|wmv|flv|webm|m4v|ts"
    local count=0
    local success=0
    
    while IFS= read -r -d '' video_file; do
        if process_video_file "$video_file" "$languages" "$force_tool"; then
            ((success++))
        fi
        ((count++))
    done < <(find "$directory" $find_depth -type f -regextype posix-extended -iregex ".*\.($video_extensions)$" -print0 2>/dev/null)
    
    echo ""
    echo "✅ 完成！成功: $success / $count"
}

# 主程序
main() {
    local file=""
    local directory=""
    local languages="$DEFAULT_LANGUAGES"
    local api_key=""
    local force_tool=""
    local recursive="false"
    
    # 解析参数
    while [[ $# -gt 0 ]]; do
        case $1 in
            -f|--file)
                file="$2"
                shift 2
                ;;
            -d|--directory)
                directory="$2"
                shift 2
                ;;
            -l|--languages)
                languages="$2"
                shift 2
                ;;
            -k|--api-key)
                api_key="$2"
                shift 2
                ;;
            --subliminal)
                force_tool="subliminal"
                shift
                ;;
            --subfinder)
                force_tool="subfinder"
                shift
                ;;
            -r|--recursive)
                recursive="true"
                shift
                ;;
            -h|--help)
                usage
                ;;
            *)
                echo "未知参数: $1"
                usage
                ;;
        esac
    done
    
    # 使用命令行提供的 API Key
    if [[ -n "$api_key" ]]; then
        OPENSUBTITLES_API_KEY="$api_key"
    fi
    
    echo "=== 字幕下载助手 ==="
    echo "语言: $languages"
    
    # 显示可用工具
    echo ""
    echo "可用工具："
    check_subliminal && echo "  ✅ subliminal" || echo "  ❌ subliminal (未安装)"
    check_subfinder && echo "  ✅ subfinder" || echo "  ❌ subfinder (未安装)"
    [[ -n "$OPENSUBTITLES_API_KEY" ]] && echo "  ✅ OpenSubtitles API" || echo "  ❌ OpenSubtitles API (未配置)"
    
    # 执行处理
    if [[ -n "$file" ]]; then
        process_video_file "$file" "$languages" "$force_tool"
    elif [[ -n "$directory" ]]; then
        process_directory "$directory" "$languages" "$force_tool" "$recursive"
    else
        echo ""
        echo "❌ 错误：需要提供文件 (-f) 或目录 (-d)"
        usage
    fi
    
    echo ""
    echo "🎉 全部完成！"
    
    # 提示安装工具
    if ! check_subliminal && ! check_subfinder && [[ -z "$OPENSUBTITLES_API_KEY" ]]; then
        echo ""
        echo "💡 提示：安装字幕下载工具以获得更好体验："
        echo "    pip install subliminal"
        echo "  或"
        echo "    pip install subfinder"
    fi
}

# 运行主程序
main "$@"
```

### scripts/test-config.sh

```shell
#!/bin/bash

# NAS电影下载 - 配置测试脚本

set -e

echo "=== NAS电影下载配置测试 ==="
echo ""

# 默认配置
JACKETT_URL="${JACKETT_URL:-http://192.168.1.246:9117}"
JACKETT_API_KEY="${JACKETT_API_KEY:-o5gp976vq8cm084cqkcv30av9v3e5jpy}"
QB_URL="${QB_URL:-http://192.168.1.246:8888}"
QB_USERNAME="${QB_USERNAME:-admin}"
QB_PASSWORD="${QB_PASSWORD:-adminadmin}"

# 检查依赖工具
echo "🔧 检查依赖工具..."
if ! command -v curl &> /dev/null; then
    echo "❌ curl 未安装"
    exit 1
fi
echo "✅ curl 已安装"

if ! command -v jq &> /dev/null; then
    echo "❌ jq 未安装 (运行: apt-get install jq)"
    exit 1
fi
echo "✅ jq 已安装"

echo ""
echo "🌐 检查服务连接..."
echo ""

# 测试Jackett连接
echo "测试 Jackett 连接..."
echo "URL: $JACKETT_URL"

JACKETT_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$JACKETT_URL" 2>&1)

if [[ "$JACKETT_STATUS" -eq 200 || "$JACKETT_STATUS" -eq 301 || "$JACKETT_STATUS" -eq 302 ]]; then
    echo "✅ Jackett 可访问"

    # 检查API密钥
    TEST_URL="$JACKETT_URL/api/v2.0/indexers/all/results?apikey=$JACKETT_API_KEY&Query=test"
    API_TEST=$(curl -s "$TEST_URL" 2>&1)

    if echo "$API_TEST" | jq -e .Results > /dev/null 2>&1; then
        echo "✅ API密钥有效"

        # 检查索引器
        INDEXER_COUNT=$(echo "$API_TEST" | jq '.Indexers | length')
        RESULT_COUNT=$(echo "$API_TEST" | jq '.Results | length')

        echo "   已配置索引器数量: $INDEXER_COUNT"
        if [[ "$INDEXER_COUNT" -eq 0 ]]; then
            echo "⚠️  警告：没有配置索引器，需要在Jackett中添加"
        fi
    else
        echo "❌ API密钥无效或API返回错误"
        echo "   响应: $API_TEST"
    fi
else
    echo "❌ Jackett 无法访问 (HTTP $JACKETT_STATUS)"
fi

echo ""

# 测试qBittorrent连接
echo "测试 qBittorrent 连接..."
echo "URL: $QB_URL"

QB_STATUS=$(curl -s -o /dev/null -w "%{http_code}" "$QB_URL" 2>&1)

if [[ "$QB_STATUS" -eq 200 || "$QB_STATUS" -eq 403 || "$QB_STATUS" -eq 404 ]]; then
    echo "✅ qBittorrent 可访问"

    # 测试登录
    LOGIN_RESPONSE=$(curl -s -i -X POST \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "username=$QB_USERNAME&password=$QB_PASSWORD" \
        "$QB_URL/api/v2/auth/login" 2>&1)

    if echo "$LOGIN_RESPONSE" | grep -q "200 OK"; then
        echo "✅ qBittorrent 登录成功"
    else
        echo "❌ qBittorrent 登录失败"
        echo "   检查用户名和密码是否正确"
    fi
else
    echo "❌ qBittorrent 无法访问 (HTTP $QB_STATUS)"
fi

echo ""
echo "=== 测试完成 ==="
echo ""
echo "配置信息："
echo "Jackett URL: $JACKETT_URL"
echo "qBittorrent URL: $QB_URL"
echo ""
echo "如果服务无法访问，请检查："
echo "1. 服务是否正在运行"
echo "2. 网络连接是否正常"
echo "3. URL和端口是否正确"
echo "4. 防火墙是否阻止连接"
```

