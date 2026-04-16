---
name: huggingface-trends
description: Monitor and fetch trending models from Hugging Face with support for filtering by task, library, and popularity metrics. Use when users want to check trending AI models, compare model popularity, or explore popular models by task or library. Supports export to JSON and formatted output.
---

# Hugging Face Trending Models

## Quick Start

Fetch the top trending models:

```bash
scripts/hf_trends.py -n 10 -p http://172.28.96.1:10808
```

## Core Features

### Fetch Trending Models

Basic usage:

```bash
# Get top 10 trending models
scripts/hf_trends.py -n 10 -p http://172.28.96.1:10808

# Get top 5 most liked models
scripts/hf_trends.py -n 5 -s likes -p http://172.28.96.1:10808

# Get most downloaded models
scripts/hf_trends.py -n 10 -s downloads -p http://172.28.96.1:10808
```

### Filter by Task

Filter models by specific AI tasks:

```bash
# Text generation models
scripts/hf_trends.py -n 10 -t text-generation -p http://172.28.96.1:10808

# Image classification models
scripts/hf_trends.py -n 10 -t image-classification -p http://172.28.96.1:10808

# Translation models
scripts/hf_trends.py -n 10 -t translation -p http://172.28.96.1:10808
```

Common task filters:
- `text-generation` - Large language models
- `image-classification` - Vision models
- `image-to-text` - Multimodal models
- `translation` - Machine translation
- `summarization` - Text summarization
- `question-answering` - QA models

### Filter by Library

Filter by ML framework:

```bash
# PyTorch models only
scripts/hf_trends.py -n 10 -l pytorch -p http://172.28.96.1:10808

# TensorFlow models only
scripts/hf_trends.py -n 10 -l tensorflow -p http://172.28.96.1:10808

# JAX models
scripts/hf_trends.py -n 10 -l jax -p http://172.28.96.1:10808
```

### Export to JSON

Save results for further analysis:

```bash
# Export to JSON file
scripts/hf_trends.py -n 10 -j trending_models.json -p http://172.28.96.1:10808

# Export with specific filters
scripts/hf_trends.py -n 20 -t text-generation -j text_models.json -p http://172.28.96.1:10808
```

### Proxy Configuration

The script requires an HTTP proxy to access Hugging Face API (network restrictions).

Use the `-p` flag:

```bash
scripts/hf_trends.py -p http://172.28.96.1:10808
```

For most WSL2 environments with v2rayN:
- Proxy URL: `http://172.28.96.1:10808`
- Or use dynamic IP: `http://$(ip route show | grep default | awk '{print $3}'):10808`

## Command-Line Options

| Flag | Long Form | Description | Default |
|------|-----------|-------------|---------|
| `-n` | `--limit` | Number of models to fetch | 10 |
| `-s` | `--sort` | Sort by: trending, likes, downloads, created | trending |
| `-t` | `--task` | Filter by task/pipeline | None |
| `-l` | `--library` | Filter by library (pytorch, tensorflow, jax) | None |
| `-j` | `--json` | Export results to JSON file | None |
| `-p` | `--proxy` | Proxy URL for HTTP requests | None |

## Output Format

The script displays models in a structured format:

```
🤖 Hugging Face 热门模型 (5 个)
============================================================
1. moonshotai/Kimi-K2.5
   ⭐ 2.0K likes   📥 647.6K downloads
   📊 Task: image-text-to-text   📚 Library: transformers
   📅 Created: 2026-01-01   Updated: N/A
...
```

### Model Information

Each model entry includes:
- **Model ID**: Full Hugging Face model name
- **Likes**: Number of likes (popularity metric)
- **Downloads**: Total download count
- **Task**: Primary task/pipeline (e.g., text-generation)
- **Library**: ML framework (transformers, pytorch, tensorflow)
- **Created/Updated**: Date information

## Use Cases

### Daily Monitoring

Check trending models daily for new releases:

```bash
# Create cron job for daily monitoring
0 9 * * * cd /home/ltx/.openclaw/workspace && \
  /home/ltx/.openclaw/workspace/skills/huggingface-trends/scripts/hf_trends.py \
  -n 20 -p http://172.28.96.1:10808 >> /tmp/hf-trends.log 2>&1
```

### Task-Specific Research

Explore popular models for specific AI tasks:

```bash
# Research trending text generation models
scripts/hf_trends.py -n 15 -t text-generation -s likes -p http://172.28.96.1:10808

# Find popular image-to-text models
scripts/hf_trends.py -n 15 -t image-to-text -s downloads -p http://172.28.96.1:10808
```

### Framework-Specific Analysis

Compare models by ML framework:

```bash
# Compare PyTorch vs TensorFlow popularity
scripts/hf_trends.py -n 20 -l pytorch -j pytorch_models.json -p http://172.28.96.1:10808
scripts/hf_trends.py -n 20 -l tensorflow -j tensorflow_models.json -p http://172.28.96.1:10808
```

## Integration with OpenClaw

Use within OpenClaw sessions:

```python
# Fetch trending models programmatically
from skills.huggingface-trends.scripts import hf_trends

fetcher = hf_trends.HuggingFaceTrends(proxy="http://172.28.96.1:10808")
models = fetcher.fetch_trending_models(limit=10)

# Format for display
output = fetcher.format_models(models)
print(output)
```

## Troubleshooting

### Network Errors

**Problem:** "Network is unreachable" or connection errors

**Solution:** Ensure proxy is specified with `-p` flag:
```bash
scripts/hf_trends.py -p http://172.28.96.1:10808
```

Check if v2rayN proxy is running on Windows.

### Empty Results

**Problem:** "No models found"

**Solution:** Try different filters or increase limit:
```bash
scripts/hf_trends.py -n 50 -p http://172.28.96.1:10808
```

### Dependencies Missing

**Problem:** "requests package not installed"

**Solution:** Install required dependencies:
```bash
pip install requests
```

## Technical Notes

- **API Limitation:** Hugging Face's public API doesn't provide a dedicated trending endpoint without authentication. The script fetches recent models and sorts by popularity metrics.
- **Proxy Requirement:** Due to network restrictions, all requests must go through a proxy. The script supports HTTP proxy configuration.
- **Rate Limits:** The public API has rate limits. Avoid making too many requests in quick succession.
- **Data Freshness:** Models are fetched from the Hugging Face API. Recent changes may take time to reflect.

## Reference

See [Hugging Face API Documentation](https://huggingface.co/docs/huggingface_hub/guides/models) for more details on model metadata and available filters.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tianxingleo",
  "slug": "huggingface-trends",
  "displayName": "Huggingface Trends",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770885123753,
    "commit": "https://github.com/openclaw/skills/commit/9d0512380b131145da6084c21b6c7662609bc9f3"
  },
  "history": []
}
```

### scripts/hf_trends.py

```python
#!/usr/bin/env python3
"""
Hugging Face Trending Models Fetcher

Fetches trending models from Hugging Face and formats them for display.
"""

import sys
import json
from datetime import datetime
from typing import List, Dict, Optional

try:
    import requests
except ImportError:
    print("Error: requests package not installed")
    print("Install: pip install requests")
    sys.exit(1)


class HuggingFaceTrends:
    """Fetches and formats Hugging Face trending models"""

    API_BASE = "https://huggingface.co/api"
    MODELS_ENDPOINT = "/models"
    TRENDING_URL = "https://huggingface.co/models?sort=trending"

    def __init__(self, timeout: int = 10, proxy: Optional[str] = None):
        self.timeout = timeout
        self.proxy = proxy

    def fetch_trending_models(
        self,
        limit: int = 10,
        sort_by: str = "trending",
        task_filter: Optional[str] = None,
        library_filter: Optional[str] = None
    ) -> List[Dict]:
        """
        Fetch trending models from Hugging Face API

        Args:
            limit: Maximum number of models to return
            sort_by: Sort criteria (trending, likes, downloads, created)
            task_filter: Filter by task (e.g., "text-generation", "image-classification")
            library_filter: Filter by library (e.g., "pytorch", "tensorflow", "jax")

        Returns:
            List of model dictionaries
        """
        # Hugging Face API doesn't have a public trending endpoint without auth
        # We'll fetch recent models and sort by likes as a proxy for popularity
        url = f"{self.API_BASE}{self.MODELS_ENDPOINT}"

        params = {
            "limit": limit * 2  # Fetch more to allow filtering
        }

        if task_filter:
            params["pipeline_tag"] = task_filter
        if library_filter:
            params["library"] = library_filter

        try:
            proxies = None
            if self.proxy:
                proxies = {"http": self.proxy, "https": self.proxy}

            response = requests.get(
                url,
                params=params,
                timeout=self.timeout,
                proxies=proxies
            )
            response.raise_for_status()
            models = response.json()

            # Sort models based on sort_by parameter
            if sort_by == "trending":
                # Sort by likes as a proxy for trending/popular
                models.sort(key=lambda m: m.get("likes", 0), reverse=True)
            elif sort_by == "likes":
                models.sort(key=lambda m: m.get("likes", 0), reverse=True)
            elif sort_by == "downloads":
                models.sort(key=lambda m: m.get("downloads", 0), reverse=True)
            elif sort_by == "created":
                models.sort(key=lambda m: m.get("createdAt", ""), reverse=True)

            # Return top N models
            return models[:limit]

        except requests.exceptions.RequestException as e:
            print(f"Error fetching models: {e}", file=sys.stderr)
            return []

    def format_model(self, model: Dict, index: int) -> str:
        """Format a single model for display"""

        # Extract key information
        model_id = model.get("modelId", "unknown")
        likes = model.get("likes", 0)
        downloads = model.get("downloads", 0)
        created_at = model.get("createdAt", "")
        last_modified = model.get("lastModified", "")

        # Get task/pipeline
        pipeline_tag = model.get("pipeline_tag", "N/A")

        # Get library
        library_name = model.get("library_name", "N/A")

        # Format numbers
        def format_number(num: int) -> str:
            if num >= 1_000_000:
                return f"{num / 1_000_000:.1f}M"
            elif num >= 1_000:
                return f"{num / 1_000:.1f}K"
            else:
                return str(num)

        # Format date
        def format_date(date_str: str) -> str:
            if not date_str:
                return "N/A"
            try:
                dt = datetime.fromisoformat(date_str.replace("Z", "+00:00"))
                return dt.strftime("%Y-%m-%d")
            except:
                return date_str[:10] if len(date_str) >= 10 else date_str

        # Format likes/downloads
        likes_str = format_number(likes)
        downloads_str = format_number(downloads)

        # Format tags
        tags = model.get("tags", [])
        relevant_tags = [t for t in tags if t in [
            "pytorch", "tensorflow", "jax", "flax",
            "transformers", "diffusers", "spaces"
        ]]

        return (
            f"{index}. {model_id}\n"
            f"   ⭐ {likes_str} likes   📥 {downloads_str} downloads\n"
            f"   📊 Task: {pipeline_tag}   📚 Library: {library_name}\n"
            f"   📅 Created: {format_date(created_at)}   Updated: {format_date(last_modified)}\n"
        )

    def format_models(self, models: List[Dict]) -> str:
        """Format list of models for display"""

        if not models:
            return "No models found."

        header = f"🤖 Hugging Face 热门模型 ({len(models)} 个)\n"
        separator = "=" * 60 + "\n"

        formatted_models = []
        for idx, model in enumerate(models, 1):
            formatted_models.append(self.format_model(model, idx))

        return header + separator + "\n".join(formatted_models) + separator

    def export_json(self, models: List[Dict], output_file: str):
        """Export models to JSON file"""

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(models, f, indent=2, ensure_ascii=False)

        print(f"✅ Exported {len(models)} models to {output_file}")


def main():
    """Main CLI interface"""

    import argparse

    parser = argparse.ArgumentParser(
        description="Fetch trending models from Hugging Face"
    )
    parser.add_argument(
        "-n", "--limit",
        type=int,
        default=10,
        help="Number of models to fetch (default: 10)"
    )
    parser.add_argument(
        "-s", "--sort",
        choices=["trending", "likes", "downloads", "created"],
        default="trending",
        help="Sort criteria (default: trending)"
    )
    parser.add_argument(
        "-t", "--task",
        type=str,
        help="Filter by task (e.g., text-generation, image-classification)"
    )
    parser.add_argument(
        "-l", "--library",
        type=str,
        help="Filter by library (e.g., pytorch, tensorflow, jax)"
    )
    parser.add_argument(
        "-j", "--json",
        type=str,
        help="Export results to JSON file"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show full model details"
    )
    parser.add_argument(
        "-p", "--proxy",
        type=str,
        help="Proxy URL (e.g., http://172.28.96.1:10808)"
    )

    args = parser.parse_args()

    # Fetch trending models
    fetcher = HuggingFaceTrends(proxy=args.proxy)
    models = fetcher.fetch_trending_models(
        limit=args.limit,
        sort_by=args.sort,
        task_filter=args.task,
        library_filter=args.library
    )

    if not models:
        print("❌ Failed to fetch models or no results found.")
        sys.exit(1)

    # Display results
    print(fetcher.format_models(models))

    # Export to JSON if requested
    if args.json:
        fetcher.export_json(models, args.json)


if __name__ == "__main__":
    main()
```

