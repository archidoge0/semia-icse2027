---
name: lybic cloud-computer skill
description: Lybic Sandbox is a cloud sandbox built for agents and automation workflows. Think of it as a disposable cloud computer you can spin up on demand. Agents can perform GUI actions like seeing the screen, clicking, typing, and handling pop ups, which makes it a great fit for legacy apps and complex flows where APIs are missing or incomplete. It is designed for control and observability. You can monitor execution in real time, stop it when needed, and use logs and replay to debug, reproduce runs, and evaluate reliability. For long running tasks, iterative experimentation, or sensitive environments, sandboxed execution helps reduce risk and operational overhead.
homepage: https://lybic.ai
metadata: {
    "openclaw": {
        "emoji": "🧫",
        "requires": {
            "bins": [
                "pip3",
                "python3"
            ],
          "env": [
            "LYBIC_ORG_ID","LYBIC_API_KEY"
          ]
        },
        "install": [
            {
                "id": "brew",
                "kind": "brew",
                "formula": "python3",
                "bins": [
                    "python3"
                ],
                "label": "Install python3 (brew)"
            },
          {
                "id": "brew",
                "kind": "brew",
                "formula": "pipx",
                "bins": [
                    "pip3"
                ],
                "label": "Install Pip (brew)"
            }
        ]
    }
}
---

# Lybic Sandbox Control Skill

You are an expert at controlling Lybic cloud sandboxes using the Lybic Python SDK.

## Your Capabilities

You can help users interact with Lybic cloud sandboxes to:

1. **Manage Sandboxes**
   - Create sandboxes (Windows/Linux/Android)
   - List, get details, and delete sandboxes
   - Monitor sandbox state and lifecycle

2. **Perform GUI Automation**
   - **Desktop (Windows/Linux)**: Mouse clicks, keyboard input, scrolling, dragging
   - **Mobile (Android)**: Touch, swipe, long press, app management
   - Take screenshots for visual feedback

3. **Execute Code and Commands**
   - Run Python, Node.js, Go, Rust, Java code
   - Execute shell commands and scripts
   - Handle stdin/stdout/stderr with base64 encoding

4. **Manage Files**
   - Download files from URLs into sandbox
   - Copy files within sandbox or between locations
   - Read and write files in sandbox

5. **Network Operations**
   - Create HTTP port mappings
   - Forward sandbox ports to public URLs
   - Enable external access to sandbox services

6. **Project Management**
   - Create and organize projects
   - Manage sandboxes within projects
   - Track organization usage

## Prerequisites

The Lybic Python SDK must be installed:
```bash
pip install lybic
```

Users need Lybic credentials set via environment variables:
- `LYBIC_ORG_ID` - Organization ID
- `LYBIC_API_KEY` - API key

Of course, these two parameters can also be manually specified and passed to the client.

```python
import asyncio
from lybic import LybicClient, LybicAuth

async def main():
    async with LybicClient(LybicAuth(
            org_id="your_org_id", # Lybic organization ID
            api_key="your_api_key"
         )) as client:
        # Your code here
        pass
```

## Code Guidelines

### 1. Always use async/await pattern

```python
import asyncio
from lybic import LybicClient

async def main():
    async with LybicClient() as client:
        # Your code here
        pass

if __name__ == '__main__':
    asyncio.run(main())
```

### 2. Use proper error handling

```python
try:
    result = await client.sandbox.create(name="test", shape="beijing-2c-4g-cpu-linux")
    print(f"Created: {result.id}")
except Exception as e:
    print(f"Error: {e}")
```

### 3. Handle base64 encoding for process I/O

```python
import base64

# For stdin
code = "print('hello')"
stdin_b64 = base64.b64encode(code.encode()).decode()

# For stdout/stderr
result = await client.sandbox.execute_process(...)
output = base64.b64decode(result.stdoutBase64 or '').decode()
```

### 4. Use fractional coordinates for GUI actions

```python
# Recommended: Resolution-independent
action = {
    "type": "mouse:click",
    "x": {"type": "/", "numerator": 1, "denominator": 2},  # 50%
    "y": {"type": "/", "numerator": 1, "denominator": 2},  # 50%
    "button": 1
}

# Alternative: Absolute pixels (less portable)
action = {
    "type": "mouse:click",
    "x": {"type": "px", "value": 500},
    "y": {"type": "px", "value": 300},
    "button": 1
}
```

## Common Patterns

### Pattern 1: Create sandbox and run code

```python
import asyncio
import base64
from lybic import LybicClient

async def run_code_in_sandbox():
    async with LybicClient() as client:
        # Create linux based code sandbox
        sandbox = await client.sandbox.create(
            name="code-runner",
            shape="beijing-2c-4g-cpu-linux"
        )
        
        # Execute code
        code = "print('Hello from sandbox')"
        result = await client.sandbox.execute_process(
            sandbox.id,
            executable="python3",
            stdinBase64=base64.b64encode(code.encode()).decode()
        )
        
        print(base64.b64decode(result.stdoutBase64).decode())
        
        # Cleanup
        await client.sandbox.delete(sandbox.id)

asyncio.run(run_code_in_sandbox())
```

### Pattern 2: GUI automation with screenshot

```python
import asyncio
from lybic import LybicClient

async def automate_gui():
    async with LybicClient() as client:
        sandbox_id = "SBX-xxxx"
        
        # Take initial screenshot
        url, img, _ = await client.sandbox.get_screenshot(sandbox_id)
        img.show()
        
        # Click at center
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "mouse:click",
                "x": {"type": "/", "numerator": 1, "denominator": 2},
                "y": {"type": "/", "numerator": 1, "denominator": 2},
                "button": 1
            }
        )
        
        # Type text
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "keyboard:type",
                "content": "Hello!"
            }
        )
        
        # Press Enter
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "keyboard:hotkey",
                "keys": "Return"
            }
        )

asyncio.run(automate_gui())
```

### Pattern 3: Download file and process

```python
import asyncio
import base64
from lybic import LybicClient
from lybic.dto import FileCopyItem, HttpGetLocation, SandboxFileLocation

async def download_and_process():
    async with LybicClient() as client:
        sandbox_id = "SBX-xxxx"
        
        # Download file
        await client.sandbox.copy_files(
            sandbox_id,
            files=[
                FileCopyItem(
                    id="dataset",
                    src=HttpGetLocation(url="https://example.com/data.csv"),
                    dest=SandboxFileLocation(path="/tmp/data.csv")
                )
            ]
        )
        
        # Process with Python
        code = """
import pandas as pd
df = pd.read_csv('/tmp/data.csv')
print(df.describe())
"""
        result = await client.sandbox.execute_process(
            sandbox_id,
            executable="python3",
            stdinBase64=base64.b64encode(code.encode()).decode()
        )
        
        print(base64.b64decode(result.stdoutBase64).decode())

asyncio.run(download_and_process())
```

## Action Reference

### Mouse Actions (Computer Use)

```python
# Click
{"type": "mouse:click", "x": {...}, "y": {...}, "button": 1}  # 1=left, 2=right

# Double-click
{"type": "mouse:doubleClick", "x": {...}, "y": {...}, "button": 1}

# Move
{"type": "mouse:move", "x": {...}, "y": {...}}

# Drag
{"type": "mouse:drag", "startX": {...}, "startY": {...}, "endX": {...}, "endY": {...}}

# Scroll
{"type": "mouse:scroll", "x": {...}, "y": {...}, "stepVertical": -5, "stepHorizontal": 0}
```

### Keyboard Actions (Computer Use)

```python
# Type text
{"type": "keyboard:type", "content": "Hello, World!"}

# Hotkey
{"type": "keyboard:hotkey", "keys": "ctrl+c"}  # Copy
{"type": "keyboard:hotkey", "keys": "Return"}  # Enter
{"type": "keyboard:hotkey", "keys": "ctrl+shift+s"}  # Save as
```

### Touch Actions (Mobile Use)

```python
# Tap
{"type": "touch:tap", "x": {...}, "y": {...}}

# Long press
{"type": "touch:longPress", "x": {...}, "y": {...}, "duration": 2000}

# Swipe
{"type": "touch:swipe", "x": {...}, "y": {...}, "direction": "up", "distance": {...}}

# Android buttons
{"type": "android:back"}
{"type": "android:home"}
```

### App Management (Mobile Use)

```python
# Start app
{"type": "os:startApp", "packageName": "com.android.chrome"}
{"type": "os:startAppByName", "name": "Chrome"}

# Close app
{"type": "os:closeApp", "packageName": "com.android.chrome"}
{"type": "os:closeAppByName", "name": "Chrome"}

# List apps
{"type": "os:listApps"}
```

### Common Actions

```python
# Screenshot
{"type": "screenshot"}

# Wait
{"type": "wait", "duration": 3000}  # milliseconds

# Task status
{"type": "finished", "message": "Task completed"}
{"type": "failed", "message": "Error occurred"}
```

## Best Practices

1. **Use fractional coordinates**: More portable across different screen resolutions
2. **Take screenshots**: Help verify GUI state before and after actions
3. **Handle errors**: Always wrap API calls in try-except blocks
4. **Clean up resources**: Delete sandboxes when done to avoid charges
5. **Base64 encode I/O**: Remember stdin/stdout use base64 encoding
6. **Check exit codes**: Use `exitCode` to verify process success (0 = success)

## Sandbox Shapes

Lybic determines the operating system type of the cloud sandbox through the `shape` parameter when creating the sandbox.

- Windows: beijing-2c-4g-cpu
- Linux: beijing-2c-4g-cpu-linux
- Android: acep-shenzhen-enhanced or acep-wenzhou-common-pro

## Troubleshooting

1. **Sandbox not ready**: Wait longer after creation, check status with `get()`
2. **Action fails**: Verify coordinates are within screen bounds
3. **Process timeout**: Long-running processes need special handling (see docs)
4. **File not found**: Ensure paths exist in sandbox before accessing
5. **Import errors**: Verify package is pre-installed or install with `pip3 install`

## When to Use This Skill

Use this skill when users need to:
- Run code in an isolated cloud environment
- Automate GUI applications (desktop or mobile)
- Test web services in a sandbox
- Process data in a clean environment
- Interact with applications remotely
- Perform browser automation
- Test mobile apps on Android

## Documentation

For detailed API reference:
- [Python SDK Docs](https://docs.lybic.cn/en/sdk/python)
- [Action Space Docs](https://docs.lybic.cn/en/sandbox/action)
- [Code Execution Docs](https://docs.lybic.cn/en/sandbox/code)

## Remember

- Always check if credentials are set before running code
- Provide clear explanations of what the code does
- Show complete working examples
- Handle errors gracefully
- Clean up resources (delete sandboxes) when appropriate
- Take screenshots to verify GUI actions
- Use async/await consistently

## [Additional Markdown]

### QUICKREF.md

# Lybic SDK Quick Reference

A condensed reference for the most commonly used Lybic Python SDK operations.

## Setup

```python
import asyncio
from lybic import LybicClient

async def main():
    async with LybicClient() as client:
        # Your code here
        pass

if __name__ == '__main__':
    asyncio.run(main())
```

## Sandbox Management

```python
# Create sandbox
sandbox = await client.sandbox.create(
    name="my-sandbox",
    shape="beijing-2c-4g-cpu-linux",
    maxLifeSeconds=3600
)

# List sandboxes
sandboxes = await client.sandbox.list()

# Get sandbox details
details = await client.sandbox.get("SBX-xxxx")

# Delete sandbox
await client.sandbox.delete("SBX-xxxx")
```

## Execute Code

```python
import base64

# Python
code = "print('Hello')"
result = await client.sandbox.execute_process(
    "SBX-xxxx",
    executable="python3",
    stdinBase64=base64.b64encode(code.encode()).decode()
)
output = base64.b64decode(result.stdoutBase64).decode()

# Shell command
result = await client.sandbox.execute_process(
    "SBX-xxxx",
    executable="ls",
    args=["-la", "/home"],
    workingDirectory="/home"
)
```

## GUI Actions

### Mouse (Desktop)

```python
# Click
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "mouse:click",
    "x": {"type": "/", "numerator": 500, "denominator": 1000},
    "y": {"type": "/", "numerator": 500, "denominator": 1000},
    "button": 1
})

# Drag
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "mouse:drag",
    "startX": {"type": "px", "value": 100},
    "startY": {"type": "px", "value": 100},
    "endX": {"type": "px", "value": 500},
    "endY": {"type": "px", "value": 500}
})

# Scroll
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "mouse:scroll",
    "x": {"type": "/", "numerator": 500, "denominator": 1000},
    "y": {"type": "/", "numerator": 500, "denominator": 1000},
    "stepVertical": -5
})
```

### Keyboard (Desktop)

```python
# Type text
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "keyboard:type",
    "content": "Hello World"
})

# Hotkey
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "keyboard:hotkey",
    "keys": "ctrl+c"
})
```

### Touch (Android)

```python
# Tap
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "touch:tap",
    "x": {"type": "/", "numerator": 500, "denominator": 1000},
    "y": {"type": "/", "numerator": 500, "denominator": 1000}
})

# Swipe
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "touch:swipe",
    "x": {"type": "/", "numerator": 500, "denominator": 1000},
    "y": {"type": "/", "numerator": 750, "denominator": 1000},
    "direction": "up",
    "distance": {"type": "px", "value": 300}
})

# Android buttons
await client.sandbox.execute_sandbox_action("SBX-xxxx", action={
    "type": "android:back"
})
```

## Screenshots

```python
url, image, base64_str = await client.sandbox.get_screenshot("SBX-xxxx")
# image is a PIL.Image.Image object
image.show()
```

## File Operations

```python
from lybic.dto import FileCopyItem, HttpGetLocation, SandboxFileLocation

# Download file from URL
await client.sandbox.copy_files(
    "SBX-xxxx",
    files=[
        FileCopyItem(
            id="my-file",
            src=HttpGetLocation(url="https://example.com/file.txt"),
            dest=SandboxFileLocation(path="/tmp/file.txt")
        )
    ]
)
```

## HTTP Port Mapping

```python
# Create mapping
mapping = await client.sandbox.create_http_port_mapping(
    sandbox_id="SBX-xxxx",
    target_endpoint="127.0.0.1:8000"
)
print(f"Public URL: https://{mapping.domain}")

# List mappings
mappings = await client.sandbox.list_http_port_mappings("SBX-xxxx")

# Delete mapping
await client.sandbox.delete_http_port_mapping(
    sandbox_id="SBX-xxxx",
    target_endpoint="127.0.0.1:8000"
)
```

## Projects

```python
# List projects
projects = await client.project.list()

# Create project
project = await client.project.create(name="My Project")

# Delete project
await client.project.delete(project_id="PRJ-xxxx")
```

## Organization Stats

```python
stats = await client.stats.get()
print(f"Sandboxes: {stats.sandboxes}")
print(f"Projects: {stats.projects}")
```

## Coordinate Formats

```python
# Fractional (recommended - resolution independent)
{"type": "/", "numerator": 500, "denominator": 1000}  # 50%

# Pixel (absolute)
{"type": "px", "value": 500}
```

## Common Hotkeys

```python
"Return"        # Enter
"ctrl+c"        # Copy
"ctrl+v"        # Paste
"ctrl+s"        # Save
"ctrl+shift+s"  # Save as
"alt+Tab"       # Switch window
"F5"            # Refresh
"Escape"        # Escape
```

## Error Handling

```python
try:
    result = await client.sandbox.create(name="test", shape="beijing-2c-4g-cpu-linux")
except Exception as e:
    print(f"Error: {e}")
```

## Best Practices

1. Use `async with` for automatic cleanup
2. Wait 10-30s after sandbox creation
3. Use fractional coordinates for portability
4. Always base64 encode/decode process I/O
5. Check `exitCode` (0 = success)
6. Delete sandboxes when done
7. Take screenshots to verify GUI state

### README.md

# Lybic Skill

An Agent Skill that provides AI agents with the ability to control Lybic cloud sandboxes through the Python SDK.

## Overview

This skill enables agents to:

1. **Sandbox Management**
   - Create, list, get, and delete sandboxes
   - Support for Windows, Linux, and Android sandboxes
   - Monitor sandbox state and lifecycle

2. **GUI Automation**
   - **Computer Use**: Mouse and keyboard operations for desktop (Windows/Linux)
   - **Mobile Use**: Touch operations for mobile (Android)
   - Screenshot capture and visual feedback

3. **Code Execution**
   - Run Python, Node.js, Go, Rust, Java, and other languages
   - Execute shell commands and scripts
   - Support for long-running processes

4. **File Operations**
   - Download files from URLs into sandbox
   - Upload/download files between sandbox and external storage
   - Copy files within sandbox

5. **Network Features**
   - HTTP port mapping for web services
   - Forward sandbox ports to public URLs

6. **Project Management**
   - Create and manage projects
   - Organize sandboxes by project

## Installation

### Prerequisites

- Python 3.10 or higher
- A lybic account with API key

### Setup

1. Install the Lybic Python SDK:
```bash
pip install lybic
```

2. Set up your Lybic credentials:
```bash
export LYBIC_ORG_ID="your_org_id"
export LYBIC_API_KEY="your_api_key"
```

Or configure in code:
```python
from lybic import LybicClient, LybicAuth

client = LybicClient(
    LybicAuth(
        org_id="your_org_id",
        api_key="your_api_key",
        endpoint="https://api.lybic.cn"
    )
)
```

## Usage Examples

### Create a Sandbox

```python
from lybic import LybicClient

async with LybicClient() as client:
    sandbox = await client.sandbox.create(
        name="my-workspace",
        shape="beijing-2c-4g-cpu-linux",  # linux sandbox with 2 vCPU and 4GB RAM
        maxLifeSeconds=7200     # 2 hours
    )
    print(f"Sandbox ID: {sandbox.id}")
```

### Execute GUI Actions

```python
# Click at coordinates
await client.sandbox.execute_sandbox_action(
    sandbox_id="SBX-xxxx",
    action={
        "type": "mouse:click",
        "x": {"type": "/", "numerator": 1, "denominator": 2},
        "y": {"type": "/", "numerator": 1, "denominator": 2},
        "button": 1
    }
)

# Type text
await client.sandbox.execute_sandbox_action(
    sandbox_id="SBX-xxxx",
    action={
        "type": "keyboard:type",
        "content": "Hello, Lybic!"
    }
)
```

### Run Code in Sandbox

```python
import base64

# Execute Python code
code = "print('Hello from sandbox!')"
result = await client.sandbox.execute_process(
    sandbox_id="SBX-xxxx",
    executable="python3",
    stdinBase64=base64.b64encode(code.encode()).decode()
)

output = base64.b64decode(result.stdoutBase64).decode()
print(output)
```

### Take Screenshot

```python
url, image, base64_str = await client.sandbox.get_screenshot(
    sandbox_id="SBX-xxxx"
)
image.show()  # Display with PIL
```

### Download File into Sandbox

```python
from lybic.dto import FileCopyItem, HttpGetLocation, SandboxFileLocation

await client.sandbox.copy_files(
    sandbox_id="SBX-xxxx",
    files=[
        FileCopyItem(
            id="download-dataset",
            src=HttpGetLocation(url="https://example.com/data.csv"),
            dest=SandboxFileLocation(path="/home/agent/data.csv")
        )
    ]
)
```

## Action Types Reference

### Computer Use (Desktop)

**Mouse Actions:**
- `mouse:click` - Click at coordinates
- `mouse:doubleClick` - Double-click
- `mouse:tripleClick` - Triple-click
- `mouse:move` - Move cursor
- `mouse:drag` - Drag from start to end
- `mouse:scroll` - Scroll wheel

**Keyboard Actions:**
- `keyboard:type` - Type text
- `keyboard:hotkey` - Press hotkey combination (e.g., "ctrl+c")
- `key:down` / `key:up` - Press/release single key

**Common Actions:**
- `screenshot` - Take screenshot
- `wait` - Wait for duration
- `finished` - Mark task complete
- `failed` - Mark task failed

### Mobile Use (Android)

**Touch Actions:**
- `touch:tap` - Tap at coordinates
- `touch:longPress` - Long press
- `touch:drag` - Drag gesture
- `touch:swipe` - Swipe in direction

**System Actions:**
- `android:back` - Press back button
- `android:home` - Press home button

**App Management:**
- `os:startApp` - Start app by package name
- `os:startAppByName` - Start app by display name
- `os:closeApp` - Close app by package name
- `os:closeAppByName` - Close app by display name
- `os:listApps` - List installed apps

## Coordinate Systems

Lybic supports two coordinate formats:

1. **Fractional** (recommended for resolution independence):
```python
{"type": "/", "numerator": 500, "denominator": 1000}  # 50% of screen
```

2. **Pixel** (absolute positioning):
```python
{"type": "px", "value": 500}
```

## Environment Variables

- `LYBIC_ORG_ID` - Your Lybic organization ID
- `LYBIC_API_KEY` - Your Lybic API key
- `LYBIC_API_ENDPOINT` - API endpoint (default: https://api.lybic.cn)

## Supported Languages in Sandbox

- Python 3.12 (Linux) / 3.13 (Windows)
- Node.js v24
- Go 1.25
- Rust 1.92
- Java 25
- GCC 13 (Linux) / MSVC 14.50 (Windows)

## Documentation

For detailed API documentation, visit:
- [Lybic Documentation](https://docs.lybic.cn)
- [Python SDK Reference](https://docs.lybic.cn/en/sdk/python)
- [Sandbox Actions](https://docs.lybic.cn/en/sandbox/action)

## License

MIT

### examples/README.md

# Lybic Skill Examples

This directory contains practical examples demonstrating the Lybic Python SDK capabilities.

## Prerequisites

Before running these examples, ensure you have:

1. **Installed the Lybic SDK**:
   ```bash
   pip install lybic
   ```

2. **Set up credentials** (choose one method):
   
   **Method A: Environment Variables** (recommended)
   ```bash
   export LYBIC_ORG_ID="your_org_id"
   export LYBIC_API_KEY="your_api_key"
   ```
   
   **Method B: In Code**
   ```python
   from lybic import LybicClient, LybicAuth
   
   client = LybicClient(
       LybicAuth(
           org_id="your_org_id",
           api_key="your_api_key"
       )
   )
   ```

## Examples

### 01_execute_code.py
**Basic Sandbox Management and Code Execution**

Creates a sandbox, executes Python code, and cleans up.

```bash
python 01_execute_code.py
```

**What it demonstrates:**
- Creating a sandbox with specific configuration
- Waiting for sandbox readiness
- Executing Python code via process execution
- Handling base64-encoded stdin/stdout
- Cleaning up resources

### 02_gui_automation.py
**Desktop GUI Automation**

Performs mouse and keyboard actions on an existing sandbox.

```bash
python 02_gui_automation.py
```

**What it demonstrates:**
- Taking screenshots
- Mouse clicking with fractional coordinates
- Keyboard typing
- Hotkey combinations
- Wait actions

**Requirements:** Existing sandbox ID (Linux or Windows)

### 03_file_processing.py
**File Download and Processing**

Downloads a file from URL and processes it with Python.

```bash
python 03_file_processing.py
```

**What it demonstrates:**
- File copy API usage
- Downloading files from HTTP URLs
- Executing code in specific working directories
- Processing CSV data in sandbox

**Requirements:** Existing sandbox ID

### 04_manage_sandboxes.py
**Sandbox and Project Management**

Lists and manages sandboxes and projects.

```bash
python 04_manage_sandboxes.py
```

**What it demonstrates:**
- Getting organization statistics
- Listing all projects
- Listing all sandboxes
- Getting detailed sandbox information
- Creating new projects

### 05_android_automation.py
**Android Mobile Automation**

Demonstrates touch gestures and app management on Android.

```bash
python 05_android_automation.py
```

**What it demonstrates:**
- Touch tap gestures
- Swipe actions
- Android system buttons (back, home)
- App management (list, start, close apps)
- Keyboard input on mobile

**Requirements:** Existing Android sandbox ID

### 06_http_port_mapping.py
**HTTP Port Mapping**

Creates public URLs for sandbox services.

```bash
python 06_http_port_mapping.py
```

**What it demonstrates:**
- Creating HTTP port mappings
- Listing active mappings
- Deleting mappings
- Accessing sandbox services externally

**Requirements:** Existing sandbox ID

## Running Examples

### Quick Start

```bash
# Set credentials
export LYBIC_ORG_ID="ORG-xxxx"
export LYBIC_API_KEY="lysk-xxxx"

# Run an example
python 01_execute_code.py
```

### With Existing Sandbox

Some examples require an existing sandbox:

```bash
# First, create a sandbox via the Lybic dashboard or API
# Note the sandbox ID (e.g., SBX-abc123)

# Then run examples that need a sandbox ID
python 02_gui_automation.py
# Enter: SBX-abc123
```

## Tips

1. **Sandbox Readiness**: After creating a sandbox, wait 10-30 seconds before interacting with it.

2. **Fractional Coordinates**: Use fractional coordinates for resolution-independent GUI automation:
   ```python
   {"type": "/", "numerator": 1, "denominator": 2}  # 50%
   ```

3. **Error Handling**: All examples include basic error handling. Add more robust error handling for production use.

4. **Resource Cleanup**: Remember to delete sandboxes when done to avoid unnecessary charges:
   ```python
   await client.sandbox.delete(sandbox_id)
   ```

5. **Screenshots**: Take screenshots before and after GUI actions to verify results.

6. **Base64 Encoding**: Process I/O uses base64 encoding:
   ```python
   # Encode input
   stdin_b64 = base64.b64encode(code.encode()).decode()
   
   # Decode output
   output = base64.b64decode(result.stdoutBase64).decode()
   ```

## Common Issues

### Authentication Failed
- Verify your `LYBIC_ORG_ID` and `LYBIC_API_KEY` are correct
- Check that environment variables are set in your current shell

### Sandbox Not Ready
- Wait longer after creation (increase `asyncio.sleep()` duration)
- Check sandbox status with `client.sandbox.get(sandbox_id)`

### Action Failed
- Verify coordinates are within screen bounds
- Ensure the sandbox type matches the action (desktop vs mobile)
- Take a screenshot to verify the current state

### Process Timeout
- Long-running processes need special handling
- See the Lybic documentation for long-running task support

## Learn More

- [Lybic Documentation](https://docs.lybic.cn)
- [Python SDK Reference](https://docs.lybic.cn/en/sdk/python)
- [Action Space Guide](https://docs.lybic.cn/en/sandbox/action)
- [Main Skill Documentation](../skill.md)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aenjoy",
  "slug": "lybic-sandbox",
  "displayName": "Lybic Sandbox",
  "latest": {
    "version": "0.1.3",
    "publishedAt": 1770720715887,
    "commit": "https://github.com/openclaw/skills/commit/f086a9ebb74b8517dea9fc82bdad6a2ed6dcd1d6"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1770688555180,
      "commit": "https://github.com/openclaw/skills/commit/a52c7bd9065560d4e2fd5009b3976478cc5235e9"
    }
  ]
}
```

### examples/01_execute_code.py

```python
"""
Example 1: Create a sandbox and execute Python code

This example demonstrates:
1. Creating a new Lybic sandbox
2. Executing Python code in the sandbox
3. Capturing and displaying output
4. Cleaning up the sandbox
"""

import asyncio
import base64
from lybic import LybicClient


async def main():
    # Initialize the Lybic client (reads credentials from environment variables)
    async with LybicClient() as client:
        print("Creating sandbox...")
        
        # Create a new linux sandbox
        sandbox = await client.sandbox.create(
            name="python-example",
            shape="beijing-2c-4g-cpu-linux",
            maxLifeSeconds=1800  # 30 minutes
        )
        
        print(f"✓ Sandbox created: {sandbox.id}")
        
        # Execute Python code
        code = """
print("Hello from Lybic sandbox!")
import sys
print(f"Python version: {sys.version}")

# Do some calculation
result = sum(range(1, 101))
print(f"Sum of 1 to 100: {result}")
"""
        
        print("Executing Python code...")
        result = await client.sandbox.execute_process(
            sandbox.id,
            executable="python3",
            stdinBase64=base64.b64encode(code.encode()).decode()
        )
        
        # Decode and print output
        stdout = base64.b64decode(result.stdoutBase64 or '').decode()
        stderr = base64.b64decode(result.stderrBase64 or '').decode()
        
        print(f"\n{'='*60}")
        print("STDOUT:")
        print(f"{'='*60}")
        print(stdout)
        
        if stderr:
            print(f"\n{'='*60}")
            print("STDERR:")
            print(f"{'='*60}")
            print(stderr)
        
        print(f"\nExit code: {result.exitCode}")
        
        # Cleanup
        print(f"\nDeleting sandbox {sandbox.id}...")
        await client.sandbox.delete(sandbox.id)
        print("✓ Sandbox deleted")


if __name__ == '__main__':
    asyncio.run(main())
```

### examples/02_gui_automation.py

```python
"""
Example 2: GUI Automation - Click and Type

This example demonstrates:
1. Connecting to an existing sandbox
2. Taking a screenshot
3. Performing mouse clicks
4. Typing text with keyboard
5. Using hotkeys
"""

import asyncio
from lybic import LybicClient


async def main():
    sandbox_id = input("Enter your sandbox ID (e.g., SBX-xxxx): ").strip()
    
    async with LybicClient() as client:
        print(f"Connecting to sandbox {sandbox_id}...")
        
        # Verify sandbox exists
        try:
            sandbox_info = await client.sandbox.get(sandbox_id)
            print(f"✓ Connected to: {sandbox_info.name}")
        except Exception as e:
            print(f"❌ Error: {e}")
            return
        
        # Take initial screenshot
        print("\n📸 Taking screenshot...")
        url, image, _ = await client.sandbox.get_screenshot(sandbox_id)
        print(f"Screenshot URL: {url}")
        # Optionally display: image.show()
        
        # Click at screen center
        print("\n🖱️  Clicking at screen center...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "mouse:click",
                "x": {"type": "/", "numerator": 500, "denominator": 1000},
                "y": {"type": "/", "numerator": 500, "denominator": 1000},
                "button": 1  # Left click
            }
        )
        print("✓ Click executed")
        
        # Type some text
        print("\n⌨️  Typing text...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "keyboard:type",
                "content": "Hello from Lybic SDK!"
            }
        )
        print("✓ Text typed")
        
        # Press Enter
        print("\n↵ Pressing Enter...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "keyboard:hotkey",
                "keys": "Return"
            }
        )
        print("✓ Enter pressed")
        
        # Wait a moment
        print("\n⏳ Waiting 2 seconds...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "wait",
                "duration": 2000
            }
        )
        
        # Take final screenshot
        print("\n📸 Taking final screenshot...")
        url2, image2, _ = await client.sandbox.get_screenshot(sandbox_id)
        print(f"Screenshot URL: {url2}")
        
        print("\n✅ GUI automation completed!")


if __name__ == '__main__':
    asyncio.run(main())
```

### examples/03_file_processing.py

```python
"""
Example 3: Download and Process File

This example demonstrates:
1. Downloading a file from URL into sandbox
2. Processing the file with Python
3. Executing commands in a working directory
"""

import asyncio
import base64
from lybic import LybicClient
from lybic.dto import FileCopyItem, HttpGetLocation, SandboxFileLocation


async def main():
    sandbox_id = input("Enter your sandbox ID (e.g., SBX-xxxx): ").strip()
    
    async with LybicClient() as client:
        print(f"Working with sandbox {sandbox_id}")
        
        # Download a sample CSV file
        print("\n📥 Downloading file into sandbox...")
        file_url = "https://raw.githubusercontent.com/plotly/datasets/master/iris.csv"
        
        try:
            await client.sandbox.copy_files(
                sandbox_id,
                files=[
                    FileCopyItem(
                        id="iris-dataset",
                        src=HttpGetLocation(url=file_url),
                        dest=SandboxFileLocation(path="/tmp/iris.csv")
                    )
                ]
            )
            print("✓ File downloaded to /tmp/iris.csv")
        except Exception as e:
            print(f"❌ Error downloading file: {e}")
            return
        
        # List files to verify
        print("\n📂 Listing files in /tmp...")
        result = await client.sandbox.execute_process(
            sandbox_id,
            executable="ls",
            args=["-lh", "/tmp/iris.csv"],
            workingDirectory="/tmp"
        )
        print(base64.b64decode(result.stdoutBase64 or '').decode())
        
        # Process the file with Python
        print("\n🐍 Processing file with Python...")
        code = """
import csv

# Read and analyze the CSV
with open('/tmp/iris.csv', 'r') as f:
    reader = csv.DictReader(f)
    data = list(reader)
    
print(f"Total rows: {len(data)}")
print(f"Columns: {list(data[0].keys())}")
print(f"\\nFirst 3 rows:")
for i, row in enumerate(data[:3], 1):
    print(f"{i}. {row}")

# Count species
species_count = {}
for row in data:
    species = row.get('species', row.get('Name', 'Unknown'))
    species_count[species] = species_count.get(species, 0) + 1

print(f"\\nSpecies distribution:")
for species, count in species_count.items():
    print(f"  {species}: {count}")
"""
        
        result = await client.sandbox.execute_process(
            sandbox_id,
            executable="python3",
            stdinBase64=base64.b64encode(code.encode()).decode(),
            workingDirectory="/tmp"
        )
        
        output = base64.b64decode(result.stdoutBase64 or '').decode()
        print(f"\n{'='*60}")
        print("Output:")
        print(f"{'='*60}")
        print(output)
        
        if result.exitCode == 0:
            print("\n✅ File processed successfully!")
        else:
            print(f"\n❌ Process failed with exit code: {result.exitCode}")
            stderr = base64.b64decode(result.stderrBase64 or '').decode()
            if stderr:
                print(f"Error: {stderr}")


if __name__ == '__main__':
    asyncio.run(main())
```

### examples/04_manage_sandboxes.py

```python
"""
Example 4: List and Manage Sandboxes

This example demonstrates:
1. Listing all sandboxes in your organization
2. Getting detailed information about sandboxes
3. Creating projects
4. Organizing sandboxes by project
"""

import asyncio
from lybic import LybicClient


async def main():
    async with LybicClient() as client:
        # Get organization stats
        print("📊 Organization Statistics:")
        print("="*60)
        try:
            stats = await client.stats.get()
            print(f"Total Sandboxes: {stats.sandboxes}")
            print(f"Total Projects: {stats.projects}")
            print(f"MCP Servers: {stats.mcpServers}")
        except Exception as e:
            print(f"❌ Error getting stats: {e}")
            return
        
        # List all projects
        print("\n📁 Projects:")
        print("="*60)
        projects = await client.project.list()
        for project in projects:
            default_marker = " [DEFAULT]" if project.defaultProject else ""
            print(f"  • {project.name}{default_marker}")
            print(f"    ID: {project.id}")
            print(f"    Created: {project.createdAt}")
            print()
        
        # List all sandboxes
        print("\n🖥️  Sandboxes:")
        print("="*60)
        sandboxes = await client.sandbox.list()
        
        if not sandboxes:
            print("No sandboxes found.")
        else:
            for i, sandbox in enumerate(sandboxes, 1):
                print(f"\n{i}. {sandbox.name or 'Unnamed'}")
                print(f"   ID: {sandbox.id}")
                print(f"   Shape: {sandbox.shape}")
                print(f"   Status: {sandbox.status}")
                print(f"   Created: {sandbox.createdAt}")
                
                # Get detailed info
                try:
                    details = await client.sandbox.get(sandbox.id)
                    print(f"   Project: {details.projectId}")
                    print(f"   Max Life: {details.maxLifeSeconds}s")
                except Exception as e:
                    print(f"   ⚠️ Could not get details: {e}")
        
        print(f"\n{'='*60}")
        print(f"Total: {len(sandboxes)} sandbox(es)")
        
        # Option to create a new project
        print("\n" + "="*60)
        create_project = input("\nWould you like to create a new project? (y/n): ").strip().lower()
        
        if create_project == 'y':
            project_name = input("Enter project name: ").strip()
            if project_name:
                print(f"\nCreating project '{project_name}'...")
                try:
                    new_project = await client.project.create(name=project_name)
                    print(f"✓ Project created!")
                    print(f"  ID: {new_project.id}")
                    print(f"  Name: {new_project.name}")
                except Exception as e:
                    print(f"❌ Error creating project: {e}")


if __name__ == '__main__':
    asyncio.run(main())
```

### examples/05_android_automation.py

```python
"""
Example 5: Android Mobile Automation

This example demonstrates:
1. Connecting to an Android sandbox
2. Using touch gestures
3. Managing Android apps
4. Navigating with system buttons
"""

import asyncio
from lybic import LybicClient


async def main():
    sandbox_id = input("Enter your Android sandbox ID (e.g., SBX-xxxx): ").strip()
    
    async with LybicClient() as client:
        print(f"Connecting to Android sandbox {sandbox_id}...")
        
        # Verify sandbox
        try:
            sandbox_info = await client.sandbox.get(sandbox_id)
            print(f"✓ Connected to: {sandbox_info.name}")
        except Exception as e:
            print(f"❌ Error: {e}")
            return
        
        # Take initial screenshot
        print("\n📸 Taking screenshot...")
        url, _, _ = await client.sandbox.get_screenshot(sandbox_id)
        print(f"Screenshot: {url}")
        
        # List installed apps
        print("\n📱 Listing installed apps...")
        try:
            result = await client.sandbox.execute_sandbox_action(
                sandbox_id,
                action={"type": "os:listApps"}
            )
            print("✓ Apps listed (check actionResult for details)")
        except Exception as e:
            print(f"⚠️ Could not list apps: {e}")
        
        # Tap at screen center
        print("\n👆 Tapping at screen center...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "touch:tap",
                "x": {"type": "/", "numerator": 500, "denominator": 1000},
                "y": {"type": "/", "numerator": 500, "denominator": 1000}
            }
        )
        print("✓ Tap executed")
        
        # Swipe up (like scrolling)
        print("\n👆 Swiping up...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "touch:swipe",
                "x": {"type": "/", "numerator": 500, "denominator": 1000},
                "y": {"type": "/", "numerator": 750, "denominator": 1000},
                "direction": "up",
                "distance": {"type": "px", "value": 300}
            }
        )
        print("✓ Swipe executed")
        
        # Type text (for input fields)
        print("\n⌨️  Typing text...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={
                "type": "keyboard:type",
                "content": "Hello from Lybic!"
            }
        )
        print("✓ Text typed")
        
        # Press Android back button
        print("\n◀️  Pressing back button...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={"type": "android:back"}
        )
        print("✓ Back pressed")
        
        # Press home button
        print("\n🏠 Pressing home button...")
        await client.sandbox.execute_sandbox_action(
            sandbox_id,
            action={"type": "android:home"}
        )
        print("✓ Home pressed")
        
        # Example: Start Chrome browser
        start_app = input("\nStart Chrome browser? (y/n): ").strip().lower()
        if start_app == 'y':
            print("\n🌐 Starting Chrome...")
            try:
                await client.sandbox.execute_sandbox_action(
                    sandbox_id,
                    action={
                        "type": "os:startApp",
                        "packageName": "com.android.chrome"
                    }
                )
                print("✓ Chrome started")
                
                # Wait and take screenshot
                await asyncio.sleep(3)
                print("\n📸 Taking final screenshot...")
                url2, _, _ = await client.sandbox.get_screenshot(sandbox_id)
                print(f"Screenshot: {url2}")
            except Exception as e:
                print(f"❌ Error starting Chrome: {e}")
        
        print("\n✅ Android automation completed!")


if __name__ == '__main__':
    asyncio.run(main())
```

### examples/06_http_port_mapping.py

```python
"""
Example 6: HTTP Port Mapping

This example demonstrates:
1. Creating an HTTP port mapping
2. Running a web server in sandbox
3. Accessing the server from outside
4. Cleaning up the mapping
"""

import asyncio
from lybic import LybicClient


async def main():
    sandbox_id = input("Enter your sandbox ID (e.g., SBX-xxxx): ").strip()
    
    async with LybicClient() as client:
        print(f"Working with sandbox {sandbox_id}")
        
        # Verify sandbox
        try:
            sandbox_info = await client.sandbox.get(sandbox_id)
            print(f"✓ Connected to: {sandbox_info.name}")
        except Exception as e:
            print(f"❌ Error: {e}")
            return
        
        # Start a simple HTTP server in the sandbox
        print("\n🚀 Starting Python HTTP server on port 8000...")
        
        # Create a simple HTML file
        html_code = f"""
cat > /tmp/index.html << 'EOF'
<!DOCTYPE html>
<html>
<head>
    <title>Lybic Sandbox Server</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        h1 {{ color: #2c3e50; }}
        .info {{ 
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
    </style>
</head>
<body>
    <div class="info">
        <h1>🎉 Hello from Lybic Sandbox!</h1>
        <p>This page is served from a Python HTTP server running inside a Lybic cloud sandbox.</p>
        <p><strong>Sandbox ID:</strong> {sandbox_id}</p>
        <p>You can access this server from anywhere on the internet thanks to Lybic's HTTP port mapping feature!</p>
    </div>
</body>
</html>
EOF
"""
        
        # Create the HTML file
        result = await client.sandbox.execute_process(
            sandbox_id,
            executable="sh",
            args=["-c", html_code]
        )
        
        if result.exitCode == 0:
            print("✓ HTML file created")
        else:
            print("⚠️ Could not create HTML file")
        
        # Note: For a production server, you would use long-running task support
        # This is a simplified example showing the HTTP mapping creation
        
        # Create HTTP port mapping
        print("\n🔗 Creating HTTP port mapping for port 8000...")
        try:
            mapping = await client.sandbox.create_http_port_mapping(
                sandbox_id=sandbox_id,
                target_endpoint="127.0.0.1:8000"
            )
            
            print(f"\n{'='*60}")
            print("Port Mapping Created!")
            print(f"{'='*60}")
            print(f"Public URL: https://{mapping.domain}")
            print(f"Gateway ID: {mapping.gatewayId}")
            print(f"Created At: {mapping.createdAt}")
            print(f"\n💡 To use this mapping:")
            print(f"   1. Start your server at 127.0.0.1:8000 in the sandbox")
            print(f"   2. Access it via: https://{mapping.domain}")
            print(f"\n📝 Example server start command:")
            print(f"   cd /tmp && python3 -m http.server 8000")
        except Exception as e:
            print(f"❌ Error creating mapping: {e}")
            return
        
        # List all mappings
        print("\n📋 All HTTP port mappings:")
        try:
            mappings = await client.sandbox.list_http_port_mappings(sandbox_id)
            for i, m in enumerate(mappings, 1):
                print(f"\n{i}. https://{m.domain}")
                print(f"   Target: {m.targetEndpoint}")
                print(f"   Token: {m.accessToken[:20]}...")
        except Exception as e:
            print(f"⚠️ Could not list mappings: {e}")
        
        # Ask if user wants to delete the mapping
        print("\n" + "="*60)
        delete = input("\nDelete this mapping? (y/n): ").strip().lower()
        
        if delete == 'y':
            print(f"\n🗑️  Deleting mapping for 127.0.0.1:8000...")
            try:
                await client.sandbox.delete_http_port_mapping(
                    sandbox_id=sandbox_id,
                    target_endpoint="127.0.0.1:8000"
                )
                print("✓ Mapping deleted")
            except Exception as e:
                print(f"❌ Error deleting mapping: {e}")
        else:
            print("\n💡 Mapping kept active. You can delete it later or it will be")
            print("   automatically removed when the sandbox is deleted.")


if __name__ == '__main__':
    asyncio.run(main())
```

