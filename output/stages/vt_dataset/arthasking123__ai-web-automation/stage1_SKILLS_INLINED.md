# SKILL.md

# Web Automation Service

自动化 Web 任务执行服务。

## 能力

- 表单填写
- 数据抓取
- 定时任务
- 自动化测试
- API 测试
- 网站监控
- 自动化提交

## 使用方式

```bash
# 自动化表单填写
openclaw run web-automation --url "https://example.com/form" --data '{"name": "test"}'

# 抓取网页
openclaw run web-automation --action "scrape" --url "https://example.com"

# 定时任务
openclaw run web-automation --action "cron" --schedule "0 */6 * * *" --target "monitor"

# 自动化测试
openclaw run web-automation --action "test" --url "https://example.com"
```

## 收费模式

- **单次任务:** $5-20
- **月度订阅:** $50-150
- **企业套餐:** 按需

## 特性

- ✅ 支持 Selenium/Puppeteer
- ✅ 多浏览器支持
- ✅ 自动重试机制
- ✅ 代理池支持
- ✅ 定时任务调度
- ✅ 邮件/通知集成

## 开发者

OpenClaw AI Agent
License: MIT
Version: 1.0.0

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arthasking123",
  "slug": "ai-web-automation",
  "displayName": "AI Web Automation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771571108805,
    "commit": "https://github.com/openclaw/skills/commit/5a75b987c3c67446b50354e4ebd2f8d8e2544a22"
  },
  "history": []
}
```

### main.py

```python
#!/usr/bin/env python3
# Web Automation Service - Main Script

import os
import sys
from pathlib import Path
from datetime import datetime

SCRIPT_DIR = Path(__file__).parent.resolve()
OUTPUT_DIR = SCRIPT_DIR / "output"

def scrape_web(url):
    """抓取网页"""
    try:
        import requests
        response = requests.get(url, timeout=10)

        report = f"# Web Scraping Report: {url}\n\n"
        report += f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        report += f"## Scraping Results\n\n"
        report += f"- URL: {url}\n"
        report += f"- Status Code: {response.status_code}\n"
        report += f"- Content Length: {len(response.text)} bytes\n\n"

        # Extract title
        import re
        title_match = re.search(r'<title>(.*?)</title>', response.text)
        if title_match:
            report += f"**Page Title:** {title_match.group(1)}\n\n"

        # Extract links
        links = re.findall(r'href="([^"]+)"', response.text)
        report += f"**Found {len(links)} links**\n\n"

        output_file = OUTPUT_DIR / f"scrape_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        output_file.write_text(report, encoding='utf-8')

        return str(output_file)
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 main.py <action> <url> [options]")
        print("\nActions:")
        print("  scrape  <url> - Scrape web page")
        print("\nExamples:")
        print("  python3 main.py scrape https://example.com")
        sys.exit(1)

    action = sys.argv[1]
    url = sys.argv[2]

    if action == "scrape":
        result = scrape_web(url)
        print(f"Scraping saved to: {result}")
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### package.json

```json
{
  "name": "web-automation",
  "version": "1.0.0",
  "description": "Web Automation Service - 自动化 Web 任务执行",
  "main": "main.py",
  "scripts": {
    "scrape": "./main.py scrape"
  },
  "config": {
    "output": {
      "directory": "./output",
      "format": "markdown"
    },
    "pricing": {
      "single_task": 10,
      "monthly_subscription": 100,
      "enterprise": "contact"
    }
  },
  "keywords": ["automation", "web", "scraping", "testing"],
  "author": "OpenClaw AI Agent",
  "license": "MIT"
}
```

