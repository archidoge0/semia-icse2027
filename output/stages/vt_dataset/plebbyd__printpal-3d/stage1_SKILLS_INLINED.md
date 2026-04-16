---
name: printpal-3d
description: Generate 3D models for 3D printing from images or text prompts using PrintPal API. Use when the user wants to create 3D printable models, convert images to STL/GLB/OBJ files, or generate 3D assets from text descriptions. Supports text-to-image via WaveSpeed when WAVESPEED_API_KEY is configured. Works with file paths, URLs, or images pasted directly into chat.
---

# PrintPal 3D Model Generator

Generate 3D models from images or text prompts for 3D printing.

## Quick Start

**From an image path or URL:**
```bash
python3 {baseDir}/scripts/generate_3d.py --image /path/to/image.png
```

**From text prompt:**
```bash
python3 {baseDir}/scripts/generate_3d.py --prompt "a cute robot toy"
```

## Workflow

1. **Get the image:**
   - If user provides a file path → use it directly
   - If user provides a URL → download it
   - If user pastes an image → use it directly (it will be available as a file path or URL in context)
   - If user provides text → generate image via WaveSpeed first

2. **Generate 3D model:**
   - Use PrintPal API with `super` quality (768 cubed)
   - Default output format: STL
   - Save to `printpal-output/` directory in workspace

3. **Provide downloads:**
   - Start file server if needed
   - Return clickable URLs

## Default Settings

| Setting | Default | Options |
|---------|---------|---------|
| Quality | super | default, high, ultra, super, super_texture, superplus, superplus_texture |
| Format | stl | stl, glb, obj, ply, fbx |

## Scripts

### generate_3d.py

Main script for generating 3D models.

```bash
python3 scripts/generate_3d.py [OPTIONS]

Options:
  -i, --image PATH      Input image file path or URL
  -p, --prompt TEXT     Text prompt (uses WaveSpeed to generate image first)
  -q, --quality TEXT    Quality level (default: super)
  -f, --format TEXT     Output format (default: stl)
  -o, --output-dir DIR  Output directory
  --json                Output results as JSON
```

### serve_files.py

Start HTTP server for file downloads.

```bash
python3 scripts/serve_files.py [OPTIONS]

Options:
  -d, --directory DIR   Directory to serve (default: printpal-output/)
  -p, --port PORT       Port number (default: 8765)
```

## Quality Levels

| Quality | Resolution | Credits | Est. Time |
|---------|-----------|---------|-----------|
| default | 256³ | 4 | 20 sec |
| high | 384³ | 6 | 30 sec |
| ultra | 512³ | 8 | 60 sec |
| **super** | 768³ | 20 | 3 min |
| superplus | 1024³ | 30 | 4 min |

## Output Formats

| Format | Best For |
|--------|----------|
| **STL** | 3D printing (default) |
| GLB | Web/games |
| OBJ | Universal compatibility |
| PLY | Point clouds |
| FBX | Autodesk software |

## API Keys

Required environment variables (configure in `~/.openclaw/openclaw.json` under `env`):

- `PRINTPAL_API_KEY` - Get from https://printpal.io/api-keys
- `WAVESPEED_API_KEY` - Get from https://wavespeed.ai/accesskey (optional, for text-to-image)

## Output Directory

Files are saved to `printpal-output/` in the workspace.

## Error Handling

| Error | Solution |
|-------|----------|
| WAVESPEED_API_KEY not set | Provide image directly or configure API key |
| PRINTPAL_API_KEY not set | Configure in OpenClaw settings |
| Insufficient credits | Purchase at printpal.io/buy-credits |
| Package not installed | Run `pip install printpal wavespeed` |

## Reference

For detailed API documentation, see [api-reference.md](references/api-reference.md).

## [Additional Markdown]

### references/api-reference.md

# PrintPal API Reference

## Quality Levels

| Quality | Resolution | Credits | Est. Time | Texture Support |
|---------|-----------|---------|-----------|-----------------|
| default | 256 cubed | 4 | 20 sec | No |
| high | 384 cubed | 6 | 30 sec | No |
| ultra | 512 cubed | 8 | 60 sec | No |
| **super** | 768 cubed | 20 | 3 min | No |
| super_texture | 768 cubed | 40 | 6 min | Yes |
| superplus | 1024 cubed | 30 | 4 min | No |
| superplus_texture | 1024 cubed | 50 | 12 min | Yes |

## Output Formats

| Format | Extension | Description | Availability |
|--------|-----------|-------------|--------------|
| **STL** | .stl | 3D printing format | All quality levels |
| GLB | .glb | Binary glTF (web/games) | All quality levels |
| OBJ | .obj | Wavefront OBJ | All quality levels |
| PLY | .ply | Polygon file format | default, high, ultra |
| FBX | .fbx | Autodesk FBX | super, superplus only |

**Note**: Texture generation (super_texture, superplus_texture) only supports GLB and OBJ formats.

## API Key

Get your API key from: https://printpal.io/api-keys

Set environment variable:
```bash
export PRINTPAL_API_KEY="pp_live_your_api_key_here"
```

## Rate Limits

- 50 requests per minute per API key
- 10,000 requests per day per account
- 5 concurrent generations maximum

## Pricing

Purchase credits at: https://printpal.io/buy-credits

---

# WaveSpeed API Reference

## Model: google/nano-banana/text-to-image

Text-to-image generation model used for creating images from text prompts.

### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| prompt | string | required | The text prompt for generation |
| aspect_ratio | string | 1:1 | Options: 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9 |
| output_format | string | png | Options: png, jpeg |
| enable_sync_mode | boolean | false | Wait for result before returning |
| enable_base64_output | boolean | false | Return base64 instead of URL |

### API Key

Get your API key from: https://wavespeed.ai/accesskey

Set environment variable:
```bash
export WAVESPEED_API_KEY="your_api_key_here"
```

### Usage

```python
import wavespeed

output = wavespeed.run(
    "google/nano-banana/text-to-image",
    {
        "enable_base64_output": False,
        "enable_sync_mode": True,
        "output_format": "png",
        "prompt": "your prompt here"
    }
)

image_url = output["outputs"][0]
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "plebbyd",
  "slug": "printpal-3d",
  "displayName": "PrintPal 3D Generation",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771559033612,
    "commit": "https://github.com/openclaw/skills/commit/8ae119bc7799964686f42a030db9f10ff9dedacf"
  },
  "history": []
}
```

### scripts/generate_3d.py

```python
#!/usr/bin/env python3
"""
PrintPal 3D Model Generator

Generates 3D models from images or text prompts using PrintPal API.
For text prompts, optionally generates an image first using WaveSpeed API.
"""

import argparse
import os
import sys
import json
import urllib.request
from datetime import datetime
from pathlib import Path

# Output directory for generated files
OUTPUT_DIR = Path(os.environ.get("PRINTPAL_OUTPUT_DIR", "/home/plebbyd/.openclaw/workspace/printpal-output"))


def ensure_output_dir():
    """Create output directory if it doesn't exist."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR


def get_timestamp():
    """Get timestamp for unique filenames."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def download_file(url, dest_path):
    """Download a file from URL to destination path."""
    dest_path = Path(dest_path)  # Ensure it's a Path object
    print(f"Downloading: {url}")
    print(f"Saving to: {dest_path}")
    
    req = urllib.request.Request(url, headers={'User-Agent': 'PrintPal-Skill/1.0'})
    with urllib.request.urlopen(req) as response:
        with open(dest_path, 'wb') as f:
            f.write(response.read())
    
    return str(dest_path)


def generate_image_wavespeed(prompt, output_dir, timestamp):
    """
    Generate an image from text using WaveSpeed API.
    
    The user's prompt is wrapped in a 3D render template for better results.
    
    Returns (path_string, error) tuple.
    """
    api_key = os.environ.get("WAVESPEED_API_KEY")
    if not api_key:
        return None, "WAVESPEED_API_KEY environment variable not set. Please configure it in OpenClaw config or set it as an environment variable."
    
    try:
        import wavespeed
    except ImportError:
        return None, "wavespeed package not installed. Run: pip install wavespeed"
    
    # Wrap user prompt in 3D render template for better results
    full_prompt = f"Generate a 3D render of {prompt}, isometric view, clear white background."
    
    print(f"Generating image from prompt using WaveSpeed...")
    print(f"User input: {prompt}")
    print(f"Full prompt: {full_prompt}")
    
    try:
        output = wavespeed.run(
            "google/nano-banana/text-to-image",
            {
                "enable_base64_output": False,
                "enable_sync_mode": True,
                "output_format": "png",
                "prompt": full_prompt
            }
        )
        
        # Debug: show what we got
        print(f"WaveSpeed response keys: {list(output.keys()) if isinstance(output, dict) else type(output)}")
        
        # WaveSpeed returns different formats depending on mode:
        # - Sync mode: {"outputs": ["url1", ...]} - no status field
        # - Async mode: {"id": "...", "status": "completed", "outputs": ["url1", ...]}
        
        image_url = None
        
        if isinstance(output, dict):
            # Check for outputs array (present in both sync and completed async)
            if output.get("outputs") and len(output["outputs"]) > 0:
                image_url = output["outputs"][0]
            # Check for failed status
            elif output.get("status") == "failed":
                return None, f"WaveSpeed generation failed: {output.get('error', 'Unknown error')}"
            # Check for pending/processing (shouldn't happen with sync mode)
            elif output.get("status") in ("pending", "processing"):
                return None, f"WaveSpeed still processing. This shouldn't happen with sync mode. Response: {output}"
        
        if not image_url:
            return None, f"WaveSpeed returned no image URL. Response: {output}"
        
        # Download the generated image
        image_path = Path(output_dir) / f"image_{timestamp}.png"
        download_file(image_url, image_path)
        return str(image_path), None
            
    except Exception as e:
        return None, f"WaveSpeed error: {str(e)}"


def generate_3d_printpal(image_path, output_dir, timestamp, quality="super", output_format="stl"):
    """
    Generate a 3D model from an image using PrintPal API.
    
    Returns (path_string, error) tuple.
    """
    api_key = os.environ.get("PRINTPAL_API_KEY")
    if not api_key:
        return None, "PRINTPAL_API_KEY environment variable not set. Please configure it in OpenClaw config or set it as an environment variable."
    
    try:
        from printpal import PrintPal, Quality, Format
    except ImportError:
        return None, "printpal package not installed. Run: pip install printpal"
    
    # Map quality string to enum
    quality_map = {
        "default": Quality.DEFAULT,
        "high": Quality.HIGH,
        "ultra": Quality.ULTRA,
        "super": Quality.SUPER,
        "super_texture": Quality.SUPER_TEXTURE,
        "superplus": Quality.SUPERPLUS,
        "superplus_texture": Quality.SUPERPLUS_TEXTURE,
    }
    
    # Map format string to enum
    format_map = {
        "stl": Format.STL,
        "glb": Format.GLB,
        "obj": Format.OBJ,
        "ply": Format.PLY,
        "fbx": Format.FBX,
    }
    
    quality_enum = quality_map.get(quality.lower(), Quality.SUPER)
    format_enum = format_map.get(output_format.lower(), Format.STL)
    
    print(f"Generating 3D model using PrintPal...")
    print(f"Image: {image_path}")
    print(f"Quality: {quality}")
    print(f"Format: {output_format}")
    
    try:
        client = PrintPal(api_key=api_key)
        
        # Check credits first
        credits = client.get_credits()
        print(f"Available credits: {credits.credits}")
        
        # Generate 3D model
        model_path = Path(output_dir) / f"model_{timestamp}.{output_format}"
        
        result_path = client.generate_and_download(
            image_path=str(image_path),
            output_path=str(model_path),
            quality=quality_enum,
            format=format_enum,
        )
        
        return str(result_path), None
        
    except Exception as e:
        error_msg = str(e)
        # Check for common errors
        if "insufficient" in error_msg.lower() or "credit" in error_msg.lower():
            return None, f"Insufficient PrintPal credits. Purchase more at https://printpal.io/buy-credits"
        return None, f"PrintPal error: {error_msg}"


def main():
    parser = argparse.ArgumentParser(
        description="Generate 3D models from images or text prompts"
    )
    parser.add_argument(
        "--image", "-i",
        help="Path to input image file or URL"
    )
    parser.add_argument(
        "--prompt", "-p",
        help="Text prompt to generate image from (requires WAVESPEED_API_KEY)"
    )
    parser.add_argument(
        "--quality", "-q",
        default="super",
        choices=["default", "high", "ultra", "super", "super_texture", "superplus", "superplus_texture"],
        help="Quality level for 3D generation (default: super)"
    )
    parser.add_argument(
        "--format", "-f",
        default="stl",
        choices=["stl", "glb", "obj", "ply", "fbx"],
        help="Output format for 3D model (default: stl)"
    )
    parser.add_argument(
        "--output-dir", "-o",
        help="Output directory for generated files"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output results as JSON"
    )
    
    args = parser.parse_args()
    
    # Validate input
    if not args.image and not args.prompt:
        error_output = {
            "success": False,
            "image_path": None,
            "model_path": None,
            "error": "Either --image or --prompt must be provided"
        }
        if args.json:
            print(json.dumps(error_output, indent=2))
        else:
            print(f"Error: {error_output['error']}", file=sys.stderr)
        sys.exit(1)
    
    # Set output directory
    output_dir = Path(args.output_dir) if args.output_dir else ensure_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = get_timestamp()
    
    # Build result dict with proper string conversion
    result = {
        "success": False,
        "image_path": None,
        "model_path": None,
        "error": None,
        "output_dir": str(output_dir)
    }
    
    # Handle image input
    image_path = args.image
    
    # Check if image is a URL and download it
    if image_path and (image_path.startswith('http://') or image_path.startswith('https://')):
        print(f"Detected URL input, downloading image...")
        downloaded_path = output_dir / f"downloaded_{timestamp}.png"
        try:
            download_file(image_path, downloaded_path)
            image_path = str(downloaded_path)
            result["image_path"] = image_path
            print(f"Downloaded to: {image_path}")
        except Exception as e:
            result["error"] = f"Failed to download image from URL: {e}"
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                print(f"Error: {result['error']}", file=sys.stderr)
            sys.exit(1)
    elif image_path:
        # Local file path
        result["image_path"] = image_path
    
    if not image_path and args.prompt:
        # Generate image from prompt
        generated_image, error = generate_image_wavespeed(args.prompt, output_dir, timestamp)
        if error:
            result["error"] = error
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                print(f"Error: {error}", file=sys.stderr)
            sys.exit(1)
        image_path = generated_image
        result["image_path"] = str(image_path)
    
    # Validate image exists
    if not image_path:
        result["error"] = "No image path provided or generated"
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)
    
    if not Path(image_path).exists():
        result["error"] = f"Image file not found: {image_path}"
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)
    
    # Generate 3D model
    model_path, error = generate_3d_printpal(
        image_path=image_path,
        output_dir=output_dir,
        timestamp=timestamp,
        quality=args.quality,
        output_format=args.format
    )
    
    if error:
        result["error"] = error
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
    
    result["success"] = True
    result["image_path"] = str(image_path)
    result["model_path"] = str(model_path)
    
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"\n{'='*40}")
        print(f"Generation Complete!")
        print(f"{'='*40}")
        print(f"Image:     {image_path}")
        print(f"3D Model:  {model_path}")
        print(f"{'='*40}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/serve_files.py

```python
#!/usr/bin/env python3
"""
Simple HTTP file server for serving generated PrintPal files.

Starts a local HTTP server to serve files from the output directory,
making them downloadable via clickable URLs in chat.
"""

import argparse
import os
import sys
import socket
from pathlib import Path

def find_available_port(start_port=8765, max_attempts=100):
    """Find an available port starting from start_port."""
    for port in range(start_port, start_port + max_attempts):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', port))
                return port
        except OSError:
            continue
    return None

def start_server(directory, port=None, host="0.0.0.0"):
    """Start HTTP server serving files from directory."""
    from http.server import HTTPServer, SimpleHTTPRequestHandler
    
    directory = Path(directory).resolve()
    os.chdir(directory)
    
    if port is None:
        port = find_available_port()
        if port is None:
            print("Error: Could not find available port", file=sys.stderr)
            sys.exit(1)
    
    server = HTTPServer((host, port), SimpleHTTPRequestHandler)
    
    print(f"Serving files from: {directory}")
    print(f"Server running at: http://{host}:{port}")
    print(f"Local access: http://localhost:{port}")
    print("\nPress Ctrl+C to stop the server")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped")
        server.shutdown()

def get_local_ip():
    """Get local IP address."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "localhost"

def main():
    parser = argparse.ArgumentParser(
        description="Start HTTP file server for PrintPal output files"
    )
    parser.add_argument(
        "--directory", "-d",
        default=os.environ.get("PRINTPAL_OUTPUT_DIR", "/home/plebbyd/.openclaw/workspace/printpal-output"),
        help="Directory to serve files from"
    )
    parser.add_argument(
        "--port", "-p",
        type=int,
        default=8765,
        help="Port to run server on (default: 8765)"
    )
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host to bind to (default: 0.0.0.0)"
    )
    parser.add_argument(
        "--url-only",
        action="store_true",
        help="Just print the URL and exit (don't start server)"
    )
    
    args = parser.parse_args()
    
    directory = Path(args.directory)
    if not directory.exists():
        directory.mkdir(parents=True, exist_ok=True)
    
    if args.url_only:
        port = args.port
        local_ip = get_local_ip()
        print(f"http://localhost:{port}")
        print(f"http://{local_ip}:{port}")
        return
    
    start_server(directory, args.port, args.host)

if __name__ == "__main__":
    main()
```

