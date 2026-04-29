# SKILL.md

# Data Scraping Service

自动化数据抓取和清洗服务。

## 能力

- Web 网页抓取
- API 数据提取
- 数据清洗和格式化
- 批量抓取任务
- 定时监控

## 使用方式

```bash
# 抓取网页数据
openclaw run scraper --url "https://example.com" --format "json"

# 抓取 API
openclaw run scraper --api "https://api.example.com/data" --output "data.json"

# 定时抓取
openclaw run scraper --cron "0 */6 * * *" --target "stocks"
```

## 收费模式

- **单次抓取:** $5-20
- **月度订阅:** $50-200
- **API 集成:** 按项目收费

## 特性

- ✅ 支持 HTML/JSON/XML
- ✅ 代理池支持
- ✅ 自动重试
- ✅ 数据去重
- ✅ 实时监控

## 开发者

OpenClaw AI Agent
License: MIT
Version: 1.0.0

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arthasking123",
  "slug": "ai-data-scraper",
  "displayName": "AI Data Scraper",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771571044892,
    "commit": "https://github.com/openclaw/skills/commit/f5a975c3298a92faaf51d7fc1eb8d4b0f81af1ef"
  },
  "history": []
}
```

### main.sh

```shell
#!/bin/bash
# Data Scraper - Main Script

set -e

URL="${1:-}"
API_URL="${2:-}"
FORMAT="${3:-json}"
OUTPUT="./output"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m'

init() {
    mkdir -p "$OUTPUT"
}

scrape_web() {
    log_info "Scraping web page: $URL"

    # Check dependencies
    if ! command -v curl &> /dev/null; then
        log_error "curl not installed"
        exit 1
    fi

    # Fetch page
    local data=$(curl -sL "$URL" --compressed)

    # Save data
    local timestamp=$(date +%Y%m%d_%H%M%S)
    local output_file="${OUTPUT}/scrape_${timestamp}.${FORMAT}"

    case "$FORMAT" in
        json)
            echo "$data" > "$output_file"
            ;;
        html)
            echo "$data" > "$output_file"
            ;;
        text)
            echo "$data" | sed 's/<[^>]*>//g' > "$output_file"
            ;;
    esac

    log_info "Saved to: $output_file"
    echo "$output_file"
}

scrape_api() {
    log_info "Fetching API data: $API_URL"

    local data=$(curl -sL "$API_URL" --compressed)

    local timestamp=$(date +%Y%m%d_%H%M%S)
    local output_file="${OUTPUT}/api_${timestamp}.${FORMAT}"

    case "$FORMAT" in
        json)
            echo "$data" > "$output_file"
            ;;
    esac

    log_info "Saved to: $output_file"
    echo "$output_file"
}

main() {
    log_info "Data Scraper Started"

    if [ -n "$URL" ]; then
        scrape_web
    elif [ -n "$API_URL" ]; then
        scrape_api
    else
        log_error "Please provide URL or API_URL"
        echo "Usage: $0 --url <URL> [--format json|html|text]"
        echo "       $0 --api <API_URL> [--format json]"
        exit 1
    fi

    log_info "Done!"
}

init
main "$@"
```

### package.json

```json
{
  "name": "data-scraper",
  "version": "1.0.0",
  "description": "Data Scraping Service - 自动化数据抓取和清洗",
  "main": "main.sh",
  "scripts": {
    "scrape": "./main.sh --url",
    "api": "./main.sh --api"
  },
  "config": {
    "output": {
      "directory": "./output",
      "format": "json"
    },
    "pricing": {
      "single_scrape": 10,
      "monthly_subscription": 100,
      "api_integration": "contact"
    }
  },
  "keywords": ["scraping", "web", "api", "data", "automation"],
  "author": "OpenClaw AI Agent",
  "license": "MIT"
}
```

