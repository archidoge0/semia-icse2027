---
name: figma
description: Interact with the Figma REST API to read files, export layers/components as images, and retrieve comments. Use when the user needs information from Figma designs or wants to export assets for development. Triggers include "read figma file", "export figma layer", or "check figma comments".
metadata:
  openclaw:
    emoji: 📐
    requires:
      env:
        - FIGMA_TOKEN
---

# Figma Skill

This skill allows the agent to interact with Figma files via the REST API.

## Setup

Requires a Figma Personal Access Token (PAT).
Environment Variable: `FIGMA_TOKEN`

## Procedures

### 1. Read File Structure
To understand the contents of a Figma file (pages, frames, layers):
`python scripts/figma_tool.py get-file <file_key>`

### 2. Export Images
To export specific layers/components as images:
`python scripts/figma_tool.py export <file_key> --ids <id1>,<id2> --format <png|jpg|svg|pdf> --scale <1|2|3|4>`

### 3. Check Comments
To list recent comments on a file:
`python scripts/figma_tool.py get-comments <file_key>`

## References
- [Figma API Documentation](https://www.figma.com/developers/api)

## [Additional Markdown]

### README.md

# Figma Skill for OpenClaw

A specialized AgentSkill for [OpenClaw](https://github.com/openclaw/openclaw) that enables agents to interact with the Figma REST API. This skill allows the agent to navigate team structures, read design data, export assets, and track discussions.

## Features

- **Identity Verification**: Retrieve authenticated user information.
- **Team Navigation**: List projects within a team and files within a project.
- **File Inspection**: Fetch full document JSON trees to analyze pages, frames, and layers.
- **Asset Export**: Export specific layers or components as PNG, JPG, SVG, or PDF at custom scales.
- **Collaboration Tracking**: Retrieve recent comments from any design file.

## Setup

### Prerequisites
1. A **Figma Personal Access Token (PAT)**. You can generate one in your Figma account settings.
2. Python 3 installed on the host machine.

### Configuration
The skill **requires** the Figma token to be available in the environment:
```bash
export FIGMA_TOKEN="your_figma_pat_here"
```

**⚠️ Security Note:** The `FIGMA_TOKEN` is a sensitive API credential. The skill uses it to authenticate with the Figma API and download images from URLs returned by Figma. Ensure:
- Only install this skill from trusted sources
- Do not share your `FIGMA_TOKEN` with untrusted users
- The token should be treated like a password

## Usage

The core functionality is provided by `scripts/figma_tool.py`.

### 1. Get Current User Info
```bash
python scripts/figma_tool.py get-me
```

### 2. List Projects in a Team
```bash
python scripts/figma_tool.py get-team-projects <team_id>
```

### 3. List Files in a Project
```bash
python scripts/figma_tool.py get-project-files <project_id>
```

### 4. Read File Content
```bash
python scripts/figma_tool.py get-file <file_key>
```

### 5. Get File Comments
```bash
python scripts/figma_tool.py get-comments <file_key>
```

### 6. Export Layers
```bash
python scripts/figma_tool.py export <file_key> --ids <layer_id1,layer_id2> --format png --scale 2.0
```

## Important Behavioral Notes

**File Writing:** When exporting layers or components, the skill writes image files to the current working directory with names like `figma_export_<layer_id>.<format>`. Users should be aware of:
- Where exported files will be written
- That file exports will follow image URLs provided by the Figma API
- Regular cleanup of exported files to avoid disk clutter

**API Scope:** This skill communicates only with the official Figma API (`api.figma.com`). It does not:
- Read unrelated files from your system
- Write data to arbitrary endpoints
- Modify Figma files (read-only operations)
- Request additional credentials or environment variables

## Integration with OpenClaw

This repository follows the AgentSkill structure. When integrated into an OpenClaw instance, the agent can automatically trigger these tools based on natural language requests such as:
- "Check if there are any new comments on the CherishCRM design."
- "Export the login button from the Figma file `uxkr...` as an SVG."
- "List all files in my team project."

## License
MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kai-tw",
  "slug": "kai-tw-figma",
  "displayName": "Figma",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771077535180,
    "commit": "https://github.com/openclaw/skills/commit/df567073fd12cae46ac746a274a9e9dd85233008"
  },
  "history": [
    {
      "version": "0.0.1",
      "publishedAt": 1771063002379,
      "commit": "https://github.com/openclaw/skills/commit/6610931c98815a556f4967c3e754b42b771e83d8"
    }
  ]
}
```

### scripts/figma_tool.py

```python
import os
import json
import argparse
import urllib.request
import urllib.parse

class FigmaClient:
    def __init__(self, token):
        self.token = token

    def _request(self, endpoint, params=None):
        url = f"https://api.figma.com/v1/{endpoint}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        
        req = urllib.request.Request(url)
        req.add_header("X-Figma-Token", self.token)
        
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode())

    def get_me(self):
        return self._request("me")

    def get_team_projects(self, team_id):
        return self._request(f"teams/{team_id}/projects")

    def get_project_files(self, team_id, project_id):
        return self._request(f"teams/{team_id}/projects/{project_id}/files")

    def get_file(self, file_key):
        return self._request(f"files/{file_key}")

    def get_comments(self, file_key):
        return self._request(f"files/{file_key}/comments")

    def get_image(self, file_key, ids, format="png", scale=1.0):
        params = {
            "ids": ids,
            "format": format,
            "scale": scale
        }
        return self._request(f"images/{file_key}", params)

def main():
    parser = argparse.ArgumentParser(description="Figma API Tool")
    parser.add_argument("action", choices=["get-file", "get-comments", "export", "get-me", "get-team-projects", "get-project-files"])
    parser.add_argument("id", nargs="?", help="The file key, team ID, or project ID")
    parser.add_argument("id2", nargs="?", help="The project ID (for get-project-files)")
    parser.add_argument("--ids", help="Comma-separated layer IDs for export")
    parser.add_argument("--format", default="png", choices=["png", "jpg", "svg", "pdf"])
    parser.add_argument("--scale", type=float, default=1.0)
    
    args = parser.parse_args()
    
    token = os.getenv("FIGMA_TOKEN")
    if not token:
        print("Error: FIGMA_TOKEN environment variable not set.")
        return

    client = FigmaClient(token)
    
    try:
        if args.action == "get-file":
            if not args.id:
                print("Error: file_key is required.")
                return
            result = client.get_file(args.id)
            print(json.dumps(result, indent=2))
        elif args.action == "get-comments":
            if not args.id:
                print("Error: file_key is required.")
                return
            result = client.get_comments(args.id)
            print(json.dumps(result, indent=2))
        elif args.action == "get-me":
            result = client.get_me()
            print(json.dumps(result, indent=2))
        elif args.action == "get-team-projects":
            if not args.id:
                print("Error: team_id is required.")
                return
            result = client.get_team_projects(args.id)
            print(json.dumps(result, indent=2))
        elif args.action == "get-project-files":
            if not args.id or not args.id2:
                print("Error: team_id and project_id are required.")
                return
            result = client.get_project_files(args.id, args.id2)
            print(json.dumps(result, indent=2))
        elif args.action == "export":
            if not args.id:
                print("Error: file_key is required.")
                return
            if not args.ids:
                print("Error: --ids is required.")
                return
            
            # 1. Get Image URL
            images_data = client.get_image(args.id, args.ids, args.format, args.scale)
            # print(f"DEBUG: {json.dumps(images_data)}") 
            if "err" in images_data and images_data["err"]:
                print(f"Error getting image URL: {images_data['err']}")
                return

            images = images_data.get("images", {})
            
            # 2. Download Images
            for layer_id, image_url in images.items():
                if not image_url:
                    print(f"No image URL for layer {layer_id}")
                    continue
                
                print(f"Downloading {layer_id} from {image_url}...")
                
                # Sanitize layer_id for filename
                safe_id = layer_id.replace(":", "_")
                filename = f"figma_export_{safe_id}.{args.format}"
                
                try:
                    with urllib.request.urlopen(image_url) as response:
                        with open(filename, "wb") as f:
                            f.write(response.read())
                    print(f"Saved to {filename}")
                except Exception as e:
                    print(f"Failed to download {image_url}: {e}")

    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
```

