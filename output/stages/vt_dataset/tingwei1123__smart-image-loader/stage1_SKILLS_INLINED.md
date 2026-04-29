---
name: smart-image-loader
description: Smart image loader that handles both URLs and local files, automatically downloads URLs to temporary locations, and displays images using the read tool. Use when a user wants to view or display an image, whether it's a web URL or a file in the workspace.
---

# Smart Image Loader

## Quick Start

When a user asks to display an image:

1. **Check if input is a URL or local path**
   - URLs start with `http://` or `https://`
   - Local paths are file paths in the workspace

2. **For URLs:**
   - Download the image to a temporary location using the Python script
   - Use `read` tool to display the image
   - Clean up the temporary file afterward

3. **For local files:**
   - Verify the file exists (relative to workspace or absolute path)
   - Use `read` tool directly to display the image

## Usage Examples

**User says:** "Show me this image: https://example.com/photo.jpg"

1. Run: `python3 scripts/smart_image_loader.py https://example.com/photo.jpg`
2. Script downloads to temp: `/tmp/dir/photo.jpg`
3. Use `read` tool on: `/tmp/dir/photo.jpg`
4. Clean up: Delete the temp file

**User says:** "Display ./images/logo.png"

1. Run: `python3 scripts/smart_image_loader.py ./images/logo.png`
2. Script verifies file exists
3. Use `read` tool on: `/home/node/clawd/images/logo.png` (absolute path)

## Script Usage

```bash
python3 scripts/smart_image_loader.py <image_path_or_url>
```

### Arguments

| Argument | Description |
|----------|-------------|
| `image_path_or_url` | Either a local file path (relative or absolute) or a URL |

### Output Format

The script returns a JSON-like output with:
- `Status`: SUCCESS or FAILED
- `Type`: url or local
- `File Path`: Local path for the `read` tool
- `Message`: Status description
- `Cleanup Needed`: true if temp file should be deleted

### Examples

```bash
# URL example
python3 scripts/smart_image_loader.py https://example.com/image.jpg
# Output: Downloads to /tmp/xyz/image.jpg, use read tool on that path

# Local file example (relative)
python3 scripts/smart_image_loader.py ./photos/vacation.jpg
# Output: File found at /home/node/clawd/photos/vacation.jpg

# Local file example (absolute)
python3 scripts/smart_image_loader.py /home/node/clawd/downloads/graphic.png
# Output: File found at /home/node/clawd/downloads/graphic.png
```

## Workflow Decision Tree

```
User asks to display an image
         |
         v
    Is it a URL? (http:// or https://)
         |
    +----+---------------------------+
    |                                 |
   YES                               NO
    |                                 |
    v                                 v
Download to temp              Does file exist?
    |                                 |
    v                          +-----+-----+
Use read tool                 |           |
    |                        YES          NO
    v                              |
Cleanup temp file              v
                           Use read tool
                               |
                               v
                          Done (no cleanup)
```

## Cleanup Guidelines

- **URL downloads**: Always clean up temporary files after displaying
- **Local files**: No cleanup needed (files remain in workspace)
- Use `exec` with `rm <file_path>` for cleanup

## Image Formats Supported

- JPEG (.jpg, .jpeg)
- PNG (.png)
- GIF (.gif)
- WebP (.webp)
- BMP (.bmp)

## Error Handling

| Scenario | Action |
|----------|--------|
| URL download fails | Report error to user |
| Local file not found | Report error to user |
| Invalid input | Show usage instructions |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tingwei1123",
  "slug": "smart-image-loader",
  "displayName": "smart-image-loader",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770108948185,
    "commit": "https://github.com/clawdbot/skills/commit/785394f997a13c8465050cfc7b49c81b58ab3b9f"
  },
  "history": []
}
```

### scripts/smart_image_loader.py

```python
#!/usr/bin/env python3
"""
Smart Image Loader - Handles both URLs and local files for image display.

Usage:
    python smart_image_loader.py <image_path_or_url>
    
    <image_path_or_url>: Either a local file path or a URL (http:// or https://)
"""

import os
import sys
import tempfile
import urllib.request
import urllib.error
from pathlib import Path


def is_url(input_str: str) -> bool:
    """Check if the input is a URL."""
    return input_str.startswith('http://') or input_str.startswith('https://')


def download_image(url: str, temp_dir: str) -> str:
    """
    Download an image from a URL to a temporary location.
    
    Args:
        url: The image URL to download
        temp_dir: Temporary directory to save the image
        
    Returns:
        Path to the downloaded file
        
    Raises:
        urllib.error.URLError: If the download fails
    """
    filename = url.split('/')[-1]
    if not filename:
        filename = 'downloaded_image'
    
    # Add extension if missing
    if not any(filename.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp']):
        filename += '.jpg'
    
    filepath = os.path.join(temp_dir, filename)
    
    try:
        urllib.request.urlretrieve(url, filepath)
    except Exception:
        # Fallback to URLLib request with headers
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            with open(filepath, 'wb') as out_file:
                out_file.write(response.read())
    
    return filepath


def cleanup_file(filepath: str) -> None:
    """Remove a temporary file if it exists."""
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
    except OSError:
        pass  # Ignore cleanup errors


def smart_load_image(input_str: str, cleanup: bool = True) -> dict:
    """
    Smart image loading - handles both URLs and local files.
    
    Args:
        input_str: Either a local file path or a URL
        cleanup: Whether to clean up temporary files after loading (default: True)
        
    Returns:
        dict with keys:
        - 'success': bool
        - 'type': 'url' or 'local'
        - 'file_path': str (local path that can be used with read tool)
        - 'message': str (status message)
        - 'cleanup_needed': bool (True if temp file needs cleanup)
    """
    if is_url(input_str):
        # Download URL to temporary location
        temp_dir = tempfile.mkdtemp()
        try:
            file_path = download_image(input_str, temp_dir)
            return {
                'success': True,
                'type': 'url',
                'file_path': file_path,
                'message': f'Downloaded image from URL: {input_str}',
                'cleanup_needed': True
            }
        except urllib.error.URLError as e:
            cleanup_file(os.path.join(temp_dir, '*'))  # Cleanup temp dir
            return {
                'success': False,
                'type': 'url',
                'file_path': None,
                'message': f'Failed to download image: {e}',
                'cleanup_needed': False
            }
        except Exception as e:
            return {
                'success': False,
                'type': 'url',
                'file_path': None,
                'message': f'Error downloading image: {e}',
                'cleanup_needed': False
            }
    else:
        # Check if local file exists
        file_path = input_str
        if not os.path.isabs(file_path):
            file_path = os.path.join(os.getcwd(), file_path)
        
        if os.path.exists(file_path):
            return {
                'success': True,
                'type': 'local',
                'file_path': file_path,
                'message': f'Local file found: {file_path}',
                'cleanup_needed': False
            }
        else:
            return {
                'success': False,
                'type': 'local',
                'file_path': None,
                'message': f'Local file not found: {file_path}',
                'cleanup_needed': False
            }


def main():
    if len(sys.argv) < 2:
        print("Usage: python smart_image_loader.py <image_path_or_url>")
        print("\nExamples:")
        print("  python smart_image_loader.py https://example.com/image.jpg")
        print("  python smart_image_loader.py ./local/image.png")
        print("  python smart_image_loader.py /absolute/path/to/image.gif")
        sys.exit(1)
    
    input_str = sys.argv[1]
    result = smart_load_image(input_str)
    
    print(f"Status: {'SUCCESS' if result['success'] else 'FAILED'}")
    print(f"Type: {result['type']}")
    print(f"File Path: {result['file_path']}")
    print(f"Message: {result['message']}")
    print(f"Cleanup Needed: {result['cleanup_needed']}")
    
    # Exit with appropriate code
    sys.exit(0 if result['success'] else 1)


if __name__ == '__main__':
    main()
```

