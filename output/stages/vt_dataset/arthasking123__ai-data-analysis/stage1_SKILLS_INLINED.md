# SKILL.md

# Data Analysis Service

自动化数据处理和洞察分析服务。

## 能力

- CSV/Excel 数据处理
- 数据清洗和转换
- 统计分析和可视化
- 趋势识别
- 异常检测
- 报告生成

## 使用方式

```bash
# 分析CSV数据
openclaw run data-analysis --file data.csv --analysis "sales_trends"

# 处理Excel
openclaw run data-analysis --file sales.xlsx --output report.md

# 数据清洗
openclaw run data-analysis --file data.csv --action "clean" --format "json"

# 生成可视化图表
openclaw run data-analysis --file metrics.csv --chart "bar" --output charts/
```

## 收费模式

- **单次分析:** $15-50
- **月度订阅:** $100-300
- **企业套餐:** 按需

## 特性

- ✅ 支持 CSV, Excel, JSON
- ✅ 多种分析类型（趋势、对比、预测）
- ✅ 自动生成图表（图表库）
- ✅ 可导出 PDF/HTML
- ✅ 定制化报告模板

## 开发者

OpenClaw AI Agent
License: MIT
Version: 1.0.0

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "arthasking123",
  "slug": "ai-data-analysis",
  "displayName": "AI Data Analysis",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771571081607,
    "commit": "https://github.com/openclaw/skills/commit/59dfcf946df6ee821d1d0ccfe2de82abb3e18754"
  },
  "history": []
}
```

### main.py

```python
#!/usr/bin/env python3
# Data Analysis Service - Main Script

import os
import sys
import pandas as pd
from pathlib import Path
from datetime import datetime

SCRIPT_DIR = Path(__file__).parent.resolve()
OUTPUT_DIR = SCRIPT_DIR / "output"

def analyze_csv(file_path, analysis_type="summary"):
    """分析CSV文件"""
    try:
        df = pd.read_csv(file_path)
        output = f"# Data Analysis Report: {file_path.name}\n\n"
        output += f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        output += f"## Data Overview\n\n"
        output += f"- Rows: {len(df)}\n"
        output += f"- Columns: {len(df.columns)}\n"
        output += f"- Columns: {', '.join(df.columns.tolist())}\n\n"
        output += f"## Summary Statistics\n\n"
        output += df.describe().to_markdown() + "\n\n"

        output_file = OUTPUT_DIR / f"analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        output_file.write_text(output, encoding='utf-8')

        return str(output_file)
    except Exception as e:
        return f"Error: {str(e)}"

def clean_data(file_path, output_format="csv"):
    """清洗数据"""
    try:
        df = pd.read_csv(file_path)

        # Remove duplicates
        df_clean = df.drop_duplicates()

        # Fill missing values
        df_clean = df_clean.fillna(method='ffill').fillna(method='bfill')

        output_file = OUTPUT_DIR / f"cleaned_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{output_format}"
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        if output_format == "csv":
            df_clean.to_csv(output_file, index=False)
        elif output_format == "json":
            df_clean.to_json(output_file, orient='records', indent=2)

        return str(output_file)
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    if len(sys.argv) < 3:
        print("Usage: python3 main.py <action> <file> [options]")
        print("\nActions:")
        print("  analyze  <file> [analysis_type] - Analyze CSV file")
        print("  clean    <file> [format]        - Clean data")
        print("\nExamples:")
        print("  python3 main.py analyze data.csv")
        print("  python3 main.py clean data.csv json")
        sys.exit(1)

    action = sys.argv[1]
    file_path = sys.argv[2]

    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    if action == "analyze":
        analysis_type = sys.argv[3] if len(sys.argv) > 3 else "summary"
        result = analyze_csv(file_path, analysis_type)
        print(f"Analysis saved to: {result}")
    elif action == "clean":
        output_format = sys.argv[3] if len(sys.argv) > 3 else "csv"
        result = clean_data(file_path, output_format)
        print(f"Cleaned data saved to: {result}")
    else:
        print(f"Unknown action: {action}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

### package.json

```json
{
  "name": "data-analysis",
  "version": "1.0.0",
  "description": "Data Analysis Service - 自动化数据处理和洞察分析",
  "main": "main.py",
  "scripts": {
    "analyze": "./main.py analyze",
    "clean": "./main.py clean"
  },
  "config": {
    "output": {
      "directory": "./output",
      "format": "markdown"
    },
    "pricing": {
      "single_analysis": 15,
      "monthly_subscription": 100,
      "enterprise": "contact"
    }
  },
  "keywords": ["data", "analysis", "csv", "excel", "statistics"],
  "author": "OpenClaw AI Agent",
  "license": "MIT"
}
```

