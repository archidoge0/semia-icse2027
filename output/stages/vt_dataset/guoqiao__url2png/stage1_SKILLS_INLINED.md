---
name: url2png
description: Convert URL to PNG suitable for mobile reading.
metadata: {"openclaw":{"always":true,"emoji":"🦞","homepage":"https://clawhub.ai/guoqiao/url2png","os":["darwin","linux"],"requires":{"bins":["uv"]}}}
triggers:
- "/url2png <url>"
- "Save this url as image ..."
- "Take long screenshot for this url"
---

# URL to PNG

Given a url for a webpage, convert it to png suitable for mobile view.

See [examples](https://github.com/guoqiao/skills/tree/main/url2png/examples)


## Requirements

- `uv`

## Installation

```bash
bash ${baseDir}/install.sh
```

The script will:

- install `shot-scraper` as uv tool
- install `chromium` browser module for shot-scraper/playwright

## Usage

```bash
# save to ~/Pictures with proper name by default
bash url2png.sh <url>
# specify output png path
bash url2png.sh <url> path/to/png
```

## Agent Instructions

1. Execute the `url2png.sh` script.
2. Locate the generated PNG file (default in `~/Pictures` if not specified).
3. Send the file to the user. **Crucial:** To avoid compression or dimension limits (especially on Telegram), send the image as a **document/file** (or ZIP it), do not send as a photo.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "guoqiao",
  "slug": "url2png",
  "displayName": "URL to PNG",
  "latest": {
    "version": "0.0.2",
    "publishedAt": 1770776797814,
    "commit": "https://github.com/openclaw/skills/commit/91cd1dff88a1a29eaf4dd7ac1d4b150ec427a1fa"
  },
  "history": [
    {
      "version": "0.0.1",
      "publishedAt": 1770773988865,
      "commit": "https://github.com/openclaw/skills/commit/5e347ab029b6557c6db8d62db388447191678f36"
    }
  ]
}
```

### install.sh

```shell
#!/bin/bash

# this will install shot-scraper as uv tool, and then use shot-scraper to install chromium for playwright and itself
uvx shot-scraper install --browser chromium
```

### url2png.sh

```shell
#!/usr/bin/env bash

url="${1:-https://simonwillison.net/2026/Feb/10/showboat-and-rodney}"
outdir=${2:-~/Pictures}
mkdir -p ${outdir}
# cd into outdir, let shot-scraper save with proper name
cd ${outdir}

# take long screenshot for iPhone by default
uvx shot-scraper shot "${url}" \
    --browser chromium \
    --width 390 \
    --retina \
    --wait 10000 \
    --timeout 30000
```

