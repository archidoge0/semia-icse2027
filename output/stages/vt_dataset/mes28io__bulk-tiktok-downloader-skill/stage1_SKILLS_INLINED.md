---
name: bulk-tiktok-downloader
description: Bulk download TikTok videos from a text file of URLs using yt-dlp. Use when a user asks to download many TikTok videos at once, process a URL list file, or save TikTok videos to a specific folder from local terminal.
---

# bulk TikTok downloader

Use this skill to run a local bulk TikTok downloader safely and reproducibly.

## Safety + legality

- Download only content you are authorized to download.
- Respect platform Terms of Service, local copyright rules, and user privacy.
- Do not bypass paywalls or private/protected content.

## Inputs

- URL list file (one URL per line)
- Optional output directory

Lines starting with `#` are comments and ignored.

## Setup

From workspace root:

```bash
python3 -m pip install --user -r skills/bulk-tiktok-downloader/scripts/requirements.txt
```

## Run

Default (uses `urls.txt` next to script and `downloads/` output):

```bash
python3 skills/bulk-tiktok-downloader/scripts/downloader.py
```

Custom URL file:

```bash
python3 skills/bulk-tiktok-downloader/scripts/downloader.py my_urls.txt
```

Custom URL file + output directory:

```bash
python3 skills/bulk-tiktok-downloader/scripts/downloader.py my_urls.txt my_downloads
```

## Recommended workflow

1. Validate URL list file exists and is non-empty.
2. Run downloader.
3. Report successful vs failed counts.
4. Surface failed URLs and likely reason (private/deleted/region restricted/rate limit).

## Troubleshooting

- `No module named yt_dlp` → install requirements.
- `File not found` → verify URL file path.
- Frequent failures/rate limit → reduce batch size and retry later.

## Upstream reference

See:
- `skills/bulk-tiktok-downloader/references/upstream-readme.md`

## [Additional Markdown]

### README.md

# bulk-tiktok-downloader-skill

OpenClaw skill for bulk TikTok video downloads using yt-dlp.

## Includes
- `SKILL.md`
- `scripts/downloader.py`
- `scripts/requirements.txt`
- `references/upstream-readme.md`

## Quick run
```bash
python3 -m pip install --user -r scripts/requirements.txt
python3 scripts/downloader.py urls.txt downloads
```

### references/upstream-readme.md

# TikTok Bulk Video Downloader

A simple Python script to download multiple TikTok videos at once from a list of URLs.

## Features

- Download multiple TikTok videos in one go
- Read URLs from a text file (one URL per line)
- Automatic folder creation for downloads
- Progress tracking and error handling
- Downloads best quality available

## Requirements

- Python 3.7 or higher
- yt-dlp library

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

Or install yt-dlp directly:
```bash
pip install yt-dlp
```

## Usage

### Basic Usage

1. Add your TikTok video URLs to `urls.txt` (one URL per line)
2. Run the script:
```bash
python downloader.py
```

Videos will be downloaded to the `downloads/` folder.

### Custom URLs File

You can use a different file for URLs:
```bash
python downloader.py my_urls.txt
```

### Custom Output Folder

Specify both the URLs file and output folder:
```bash
python downloader.py urls.txt my_videos
```

## URLs File Format

Create a text file with TikTok URLs, one per line:

```
https://www.tiktok.com/@username/video/1234567890123456789
https://vm.tiktok.com/ZMabcdefg/
https://www.tiktok.com/@user2/video/9876543210987654321

# Lines starting with # are ignored (comments)
# Both full URLs and short vm.tiktok.com links work
```

## Example

```bash
# 1. Add URLs to urls.txt
echo "https://www.tiktok.com/@username/video/1234567890123456789" >> urls.txt

# 2. Run the downloader
python downloader.py

# Output:
# ==================================================
# TikTok Bulk Video Downloader
# ==================================================
# Found 1 URL(s) to download
# Saving videos to: /path/to/downloads/
#
# [1/1] Downloading: https://www.tiktok.com/@username/video/1234567890123456789
# ✓ Successfully downloaded
#
# ==================================================
# Download complete!
# Successful: 1/1
# ==================================================
```

## Troubleshooting

### "No module named 'yt_dlp'"
Install the required dependency:
```bash
pip install yt-dlp
```

### "File 'urls.txt' not found"
Create a `urls.txt` file in the same directory as the script and add your URLs.

### Download fails for specific videos
Some videos may be private, deleted, or region-restricted. The script will continue with remaining URLs and show a summary of failed downloads.

## Notes

- The script downloads the best quality version available
- Video files are saved as: `{video_title}_{video_id}.mp4`
- Failed downloads are reported at the end
- TikTok may rate-limit requests if downloading many videos quickly

## License

Free to use for personal projects.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mes28io",
  "slug": "bulk-tiktok-downloader-skill",
  "displayName": "Bulk Tiktok Downloader",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771805391625,
    "commit": "https://github.com/openclaw/skills/commit/4d34bd1c4a17ec251d9e9922cf23d963af835deb"
  },
  "history": []
}
```

### scripts/downloader.py

```python
#!/usr/bin/env python3
"""
TikTok Bulk Video Downloader
Downloads TikTok videos from a list of URLs in a text file.
"""

import os
import sys
import yt_dlp
from pathlib import Path


def download_tiktok_videos(urls_file, output_folder="downloads"):
    """
    Download TikTok videos from URLs listed in a text file.

    Args:
        urls_file: Path to text file containing TikTok URLs (one per line)
        output_folder: Folder where videos will be saved
    """
    # Create output folder if it doesn't exist
    Path(output_folder).mkdir(parents=True, exist_ok=True)

    # Read URLs from file
    try:
        with open(urls_file, 'r') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
    except FileNotFoundError:
        print(f"Error: File '{urls_file}' not found!")
        print("Please create a text file with TikTok URLs (one per line)")
        sys.exit(1)

    if not urls:
        print(f"No URLs found in '{urls_file}'")
        print("Add TikTok URLs to the file (one per line) and try again")
        sys.exit(1)

    print(f"Found {len(urls)} URL(s) to download")
    print(f"Saving videos to: {os.path.abspath(output_folder)}/\n")

    # yt-dlp options
    ydl_opts = {
        'outtmpl': f'{output_folder}/%(title)s_%(id)s.%(ext)s',
        'format': 'best',
        'quiet': False,
        'no_warnings': False,
        'extract_flat': False,
    }

    # Download each video
    success_count = 0
    failed_urls = []

    for idx, url in enumerate(urls, 1):
        print(f"[{idx}/{len(urls)}] Downloading: {url}")
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            success_count += 1
            print(f"✓ Successfully downloaded\n")
        except Exception as e:
            print(f"✗ Failed to download: {e}\n")
            failed_urls.append(url)

    # Summary
    print("=" * 50)
    print(f"Download complete!")
    print(f"Successful: {success_count}/{len(urls)}")
    if failed_urls:
        print(f"Failed: {len(failed_urls)}")
        print("\nFailed URLs:")
        for url in failed_urls:
            print(f"  - {url}")
    print("=" * 50)


def main():
    """Main function to run the downloader."""
    # Default file name
    urls_file = "urls.txt"
    output_folder = "downloads"

    # Check if custom file was provided as argument
    if len(sys.argv) > 1:
        urls_file = sys.argv[1]

    # Check if custom output folder was provided
    if len(sys.argv) > 2:
        output_folder = sys.argv[2]

    print("=" * 50)
    print("TikTok Bulk Video Downloader")
    print("=" * 50)

    download_tiktok_videos(urls_file, output_folder)


if __name__ == "__main__":
    main()
```

### scripts/requirements.txt

```text
yt-dlp>=2024.1.1
```

