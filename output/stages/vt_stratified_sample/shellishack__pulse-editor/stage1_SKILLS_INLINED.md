---
name: Pulse Editor Vibe Dev Flow
description: Generate and build Pulse Apps using the Vibe Dev Flow API. Use this skill when the user wants to create, update, or generate code for Pulse Editor applications.
---

## Overview

This skill enables you to interact with the Pulse Editor Vibe Dev Flow API to generate, build, and publish Pulse Apps using cloud-based AI coding agents. The API uses Server-Sent Events (SSE) streaming to provide real-time progress updates.

## Why Use This Skill

This skill provides significant advantages for AI agents:

- **No Local Code Generation Required**: Instead of generating code locally on the user's machine, agents can offload code generation to Pulse Editor's cloud-based vibe coding service. This eliminates the need for local build tools, dependencies, or development environments.

- **Built-in Version Control**: Every app generation is automatically versioned. Agents can update existing apps by specifying `appId` and `version`, making it easy to iterate on applications without manual version management.

- **Instant Deployment**: Apps are automatically built and published immediately after generation. No separate build or deploy steps needed—users get a live, working app URL as soon as generation completes.

- **Parallel App Generation**: Agents can generate multiple apps simultaneously by making concurrent API calls. This is ideal for scenarios where an agent needs to scaffold several microservices, create multiple related applications, or batch-generate apps for different purposes—all at the same time.

- **Stateless & Scalable**: Since all code generation happens in the cloud, agents remain lightweight and can scale horizontally without worrying about local resource constraints.

## Important: Long-Running Task

**This API call is a long-running operation.** The Vibe Dev Flow performs multiple steps including workspace creation, AI code generation, building, and publishing. 

- **Expected duration**: Typically 2-5 minutes, but complex apps may take longer
- **Timeout threshold**: Do NOT time out the request unless it exceeds **10 minutes**
- **SSE streaming**: The connection stays open throughout the process. **Even if no SSE messages are received for a period, the request is NOT stalled or stuck as long as the connection remains open.** Wait for the stream to end or the 10-minute timeout.
- **Token efficiency**: Agents should use `"streamUpdatePolicy": "artifactOnly"` in the request body to receive only the final artifact output, significantly reducing input tokens. But it won't count as being stuck if no messages are received for a while.

## When to Use This Skill

Use this skill when the user wants to:

- Create a new Pulse App from a description or prompt
- Update an existing Pulse App with new features
- Generate code for a Pulse Editor application
- Build and publish a Pulse App

## API Authentication

The Pulse Editor API requires an API key for authentication. Users can obtain their API key by:

1. Signing up or logging in at https://pulse-editor.com/
2. Going to the **developer** section under account settings
3. Requesting beta access at https://pulse-editor.com/beta (if needed)
4. Creating and copying the API key from the developer section

The API key should be passed in the `Authorization` header as a Bearer token:

```
Authorization: Bearer your_api_key_here
```

## API Endpoint

**POST** `https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate`

### Request Headers

| Header          | Required | Description                            |
| --------------- | -------- | -------------------------------------- |
| `Authorization` | Yes      | Bearer token with Pulse Editor API key |
| `Content-Type`  | Yes      | `application/json`                     |
| `Accept`        | Yes      | `text/event-stream`                    |

### Request Body Parameters

| Parameter | Type   | Required | Description                                                                                | Example                                       |
| --------- | ------ | -------- | ------------------------------------------------------------------------------------------ | --------------------------------------------- |
| `prompt`  | string | Yes      | The user prompt instructing the Vibe coding agent                                          | `"Create a todo app with auth and dark mode"` |
| `appName` | string | No       | Friendly display name for the app                                                          | `"My Todo App"`                               |
| `appId`   | string | No       | Unique identifier of an existing app to update. If not provided, a new app will be created | `"my_app_x7k9q2"`                             |
| `version` | string | No       | Version identifier of an existing app. If not provided, defaults to latest version         | `"0.0.1"`                                     |
| `streamUpdatePolicy` | string | No | Set to `"artifactOnly"` to receive only the final artifact output (recommended for agents to save tokens) | `"artifactOnly"` |

### Response

The response is a Server-Sent Events (SSE) stream. Each event contains a JSON-encoded message. Messages are separated by `\n\n`.

Each SSE message is formatted as:

```
data: <JSON>
```

followed by a blank line.

#### Message Types

There are two message types:

**Creation Message** - A new message in the stream:

```json
{
  "messageId": "msg_abc123",
  "type": "creation",
  "data": {
    "type": "text" | "toolCall" | "toolResult" | "artifactOutput",
    "result": "string content",
    "error": "error message if any"
  },
  "isFinal": false
}
```

**Update Message** - Delta update to an existing message:

```json
{
  "messageId": "msg_abc123",
  "type": "update",
  "delta": {
    "result": "additional content to append",
    "error": "additional error to append"
  },
  "isFinal": true
}
```

#### Data Types

| Type              | Description                            |
| ----------------- | -------------------------------------- |
| `text`            | Text output from the agent             |
| `toolCall`       | Tool invocation by the agent           |
| `toolResult`     | Result from a tool execution           |
| `artifactOutput` | Final artifact with published app info |

#### Artifact Output Format

When the generation completes, an `artifactOutput` message contains:

```json
{
  "publishedAppLink": "https://pulse-editor.com/app/...",
  "sourceCodeArchiveLink": "https://...",
  "appId": "my_app_x7k9q2",
  "version": "0.0.1"
}
```

### Response Status Codes

| Code | Description                                  |
| ---- | -------------------------------------------- |
| 200  | Streaming SSE with progress and final result |
| 400  | Bad request - invalid parameters             |
| 401  | Unauthorized - invalid or missing API key    |
| 500  | Server error                                 |

## Example Usage

### cURL Example

```bash
curl -L 'https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate' \
  -H 'Content-Type: application/json' \
  -H 'Accept: text/event-stream' \
  -H 'Authorization: Bearer your_api_key_here' \
  -d '{
    "prompt": "Create a todo app with auth and dark mode",
    "appName": "My Todo App"
  }'
```

### Python Example

```python
import requests
import json

url = "https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate"

headers = {
    "Authorization": "Bearer your_api_key_here",
    "Content-Type": "application/json",
    "Accept": "text/event-stream"
}

payload = {
    "prompt": "Create a todo app with auth and dark mode",
    "appName": "My Todo App"
}

response = requests.post(url, json=payload, headers=headers, stream=True)

messages = {}  # Track messages by messageId
buffer = ""

for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
    buffer += chunk

    # SSE messages end with \n\n
    while "\n\n" in buffer:
        part, buffer = buffer.split("\n\n", 1)

        if not part.startswith("data:"):
            continue

        data = json.loads(part.replace("data: ", "", 1))

        if data["type"] == "creation":
            messages[data["messageId"]] = data
            print(f"New: {data['data'].get('result', '')}")

        elif data["type"] == "update":
            msg = messages.get(data["messageId"])
            if msg:
                msg["data"]["result"] = (msg["data"].get("result") or "") + (data["delta"].get("result") or "")
                msg["isFinal"] = data["isFinal"]

        # Check for artifact output
        if data.get("data", {}).get("type") == "artifactOutput" and data.get("isFinal"):
            result = json.loads(messages[data["messageId"]]["data"]["result"])
            print(f"Published: {result.get('publishedAppLink')}")
```

### JavaScript/Node.js Example

```javascript
const response = await fetch(
  "https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate",
  {
    method: "POST",
    headers: {
      Authorization: "Bearer your_api_key_here",
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      prompt: "Create a todo app with auth and dark mode",
      appName: "My Todo App",
    }),
  },
);

const reader = response.body.getReader();
const decoder = new TextDecoder();
let buffer = "";
const messages = new Map();

while (true) {
  const { done, value } = await reader.read();
  if (done) break;

  buffer += decoder.decode(value, { stream: true });

  // SSE messages end with \n\n
  const parts = buffer.split("\n\n");
  buffer = parts.pop(); // Keep incomplete part in buffer

  for (const part of parts) {
    if (!part.startsWith("data:")) continue;

    const json = part.replace(/^data:\s*/, "");
    const message = JSON.parse(json);

    if (message.type === "creation") {
      messages.set(message.messageId, message);
    } else if (message.type === "update") {
      const msg = messages.get(message.messageId);
      if (msg) {
        msg.data.result =
          (msg.data.result ?? "") + (message.delta.result ?? "");
        msg.data.error = (msg.data.error ?? "") + (message.delta.error ?? "");
        msg.isFinal = message.isFinal;
      }
    }

    // Check for final artifact output
    const msg = messages.get(message.messageId);
    if (msg?.data.type === "artifactOutput" && msg.isFinal) {
      const result = JSON.parse(msg.data.result);
      console.log("Published:", result.publishedAppLink);
    }
  }
}
```

### Updating an Existing App

To update an existing app, include the `appId` and optionally the `version`:

```bash
curl -L 'https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate' \
  -H 'Content-Type: application/json' \
  -H 'Accept: text/event-stream' \
  -H 'Authorization: Bearer your_api_key_here' \
  -d '{
    "prompt": "Add a calendar view to display tasks by date",
    "appName": "My Todo App",
    "appId": "my_app_x7k9q2",
    "version": "0.0.1"
  }'
```

### Updating an Existing App

To update an existing app, include the `appId` and optionally the `version`:

```bash
curl -L 'https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate' \
  -H 'Content-Type: application/json' \
  -H 'Accept: text/event-stream' \
  -H 'Authorization: Bearer your_api_key_here' \
  -d '{
    "prompt": "Add a calendar view to display tasks by date",
    "appName": "My Todo App",
    "appId": "my_app_x7k9q2",
    "version": "0.0.1"
  }'
```

## Best Practices

1. **Clear Prompts**: Provide detailed, specific prompts describing what you want the app to do
2. **Handle SSE Properly**: Process the streaming response in real-time for progress updates
3. **Error Handling**: Implement proper error handling for 400, 401, and 500 responses
4. **API Key Security**: Never hardcode API keys; use environment variables or secure storage
5. **Versioning**: When updating apps, specify the version to ensure you're building on the correct base

## Troubleshooting

| Issue            | Solution                                            |
| ---------------- | --------------------------------------------------- |
| 401 Unauthorized | Verify your API key is correct and has beta access  |
| No SSE events    | Ensure `Accept: text/event-stream` header is set    |
| App not updating | Verify the `appId` exists and you have access to it |

## Included Examples

This skill includes a ready-to-run Python example in the `examples/` folder:

- **`examples/generate_app.py`** - Complete Python script demonstrating SSE streaming with the Vibe Dev Flow API
- **`examples/generate_app.js`** - Complete Node.js script demonstrating SSE streaming with the Vibe Dev Flow API

To run the example Python script:

```bash
# Set your API key
export PULSE_EDITOR_API_KEY=your_api_key_here  # Linux/Mac
set PULSE_EDITOR_API_KEY=your_api_key_here     # Windows

# Install dependencies
pip install requests

# Run the script
python examples/generate_app.py
```

To run the example Node.js script:

```bash
# Set your API key
export PULSE_EDITOR_API_KEY=your_api_key_here  # Linux/Mac
set PULSE_EDITOR_API_KEY=your_api_key_here     # Windows
# Install dependencies
npm install node-fetch
# Run the script
node examples/generate_app.js
```

## Resources

- [Pulse Editor Documentation](https://docs.pulse-editor.com/)
- [API Reference](https://docs.pulse-editor.com/api-reference)
- [Get API Key](https://docs.pulse-editor.com/api-reference/get-pulse-editor-api-key)
- [Discord Community](https://discord.com/invite/s6J54HFxQp)
- [GitHub](https://github.com/ClayPulse/pulse-editor)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "shellishack",
  "slug": "pulse-editor",
  "displayName": "Pulse Editor Vibe Coding APIs",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1769899190631,
    "commit": "https://github.com/clawdbot/skills/commit/e0903b25f281953b906f8c87dacf6e64caf9e0da"
  },
  "history": []
}
```

### examples/generate_app.py

```python
#!/usr/bin/env python3
"""
Pulse Editor Vibe Dev Flow API Example

This script demonstrates how to use the Vibe Dev Flow API to generate
a new Pulse App with real-time SSE streaming progress updates.

Usage:
    python generate_app.py

Requirements:
    pip install requests

Environment Variables:
    PULSE_EDITOR_API_KEY - Your Pulse Editor API key
"""

import os
import json
import requests
from typing import Optional
from dataclasses import dataclass, field


@dataclass
class AgentTaskMessage:
    """Represents a message from the Vibe Dev Flow SSE stream."""
    message_id: str
    msg_type: str  # "creation" or "update"
    data_type: str = ""  # "text", "toolCall", "toolResult", "artifactOutput"
    result: str = ""
    error: str = ""
    is_final: bool = False


class MessageTracker:
    """Tracks and updates messages from the SSE stream."""
    
    def __init__(self):
        self.messages: dict[str, AgentTaskMessage] = {}
    
    def handle_message(self, data: dict) -> Optional[AgentTaskMessage]:
        """
        Handle an SSE message (creation or update).
        
        Returns the updated/created message.
        """
        msg_type = data.get("type")
        message_id = data.get("messageId")
        
        if msg_type == "creation":
            # New message
            msg = AgentTaskMessage(
                message_id=message_id,
                msg_type="creation",
                data_type=data.get("data", {}).get("type", ""),
                result=data.get("data", {}).get("result") or "",
                error=data.get("data", {}).get("error") or "",
                is_final=data.get("isFinal", False)
            )
            self.messages[message_id] = msg
            return msg
        
        elif msg_type == "update":
            # Update existing message with delta
            msg = self.messages.get(message_id)
            if msg:
                delta = data.get("delta", {})
                msg.result += delta.get("result") or ""
                msg.error += delta.get("error") or ""
                msg.is_final = data.get("isFinal", False)
                return msg
        
        return None
    
    def get_artifactOutput(self) -> Optional[dict]:
        """
        Find and parse the artifact output message.
        
        Returns parsed artifact data with publishedAppLink, appId, etc.
        """
        for msg in self.messages.values():
            if msg.data_type == "artifactOutput" and msg.is_final and msg.result:
                try:
                    return json.loads(msg.result)
                except json.JSONDecodeError:
                    pass
        return None


def generate_pulse_app(
    prompt: str,
    api_key: str,
    app_name: Optional[str] = None,
    app_id: Optional[str] = None,
    version: Optional[str] = None
) -> Optional[dict]:
    """
    Generate a Pulse App using the Vibe Dev Flow API.
    
    Args:
        prompt: The user prompt instructing the Vibe coding agent
        api_key: Pulse Editor API key
        app_name: Optional friendly display name for the app
        app_id: Optional ID of existing app to update
        version: Optional version to base the update on
    
    Returns:
        Dict with publishedAppLink, sourceCodeArchiveLink, appId, version
        or None if generation failed.
    """
    url = "https://pulse-editor.com/api/server-function/vibe_dev_flow/latest/generate-code/v2/generate"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    
    payload = {"prompt": prompt}
    
    # Add optional parameters if provided
    if app_name:
        payload["appName"] = app_name
    if app_id:
        payload["appId"] = app_id
    if version:
        payload["version"] = version
    
    print(f"🚀 Starting Vibe Dev Flow")
    if app_name:
        print(f"📱 App: {app_name}")
    print(f"📝 Prompt: {prompt}")
    print("-" * 50)
    
    tracker = MessageTracker()
    buffer = ""
    
    try:
        # Make streaming request
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            stream=True,
            timeout=300  # 5 minute timeout for long generations
        )
        
        # Check for errors
        if response.status_code == 401:
            print("❌ Error: Unauthorized. Check your API key.")
            return None
        elif response.status_code == 400:
            print(f"❌ Error: Bad request. {response.text}")
            return None
        elif response.status_code != 200:
            print(f"❌ Error: HTTP {response.status_code}")
            return None
        
        # Process SSE stream with proper buffering
        for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
            if chunk:
                buffer += chunk
                
                # SSE messages are separated by \n\n
                while "\n\n" in buffer:
                    part, buffer = buffer.split("\n\n", 1)
                    
                    if not part.startswith("data:"):
                        continue
                    
                    # Remove "data: " prefix
                    json_str = part.replace("data: ", "", 1).replace("data:", "", 1)
                    
                    try:
                        data = json.loads(json_str)
                        msg = tracker.handle_message(data)
                        if msg:
                            display_message(msg, data.get("type") == "creation")
                    except json.JSONDecodeError as e:
                        print(f"⚠️ Parse error: {e}")
        
        print("-" * 50)
        
        # Get final artifact output
        artifact = tracker.get_artifactOutput()
        if artifact:
            print("✅ Generation complete!")
            if artifact.get("publishedAppLink"):
                print(f"🔗 Published: {artifact['publishedAppLink']}")
            if artifact.get("sourceCodeArchiveLink"):
                print(f"📦 Source: {artifact['sourceCodeArchiveLink']}")
            print(f"🆔 App ID: {artifact.get('appId')}")
            if artifact.get("version"):
                print(f"📌 Version: {artifact['version']}")
            return artifact
        else:
            print("⚠️ Generation completed but no artifact output found")
            return None
        
    except requests.exceptions.Timeout:
        print("❌ Error: Request timed out")
        return None
    except requests.exceptions.ConnectionError:
        print("❌ Error: Connection failed")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None


def display_message(msg: AgentTaskMessage, is_new: bool) -> None:
    """Display a message based on its type."""
    
    if msg.data_type == "text":
        if is_new and msg.result:
            # Only show first part of new text messages
            preview = msg.result[:100] + "..." if len(msg.result) > 100 else msg.result
            print(f"💬 {preview}")
    
    elif msg.data_type == "toolCall":
        if is_new:
            print(f"🔧 Tool call started...")
    
    elif msg.data_type == "toolResult":
        if msg.is_final:
            status = "✅" if not msg.error else "❌"
            print(f"{status} Tool completed")
    
    elif msg.data_type == "artifactOutput":
        if is_new:
            print(f"📦 Building artifact...")
    
    if msg.error and msg.is_final:
        print(f"❌ Error: {msg.error}")


def main():
    # Get API key from environment variable
    api_key = os.environ.get("PULSE_EDITOR_API_KEY")
    
    if not api_key:
        print("❌ Error: PULSE_EDITOR_API_KEY environment variable not set")
        print("\nTo set it:")
        print("  Windows:  set PULSE_EDITOR_API_KEY=your_api_key_here")
        print("  Linux/Mac: export PULSE_EDITOR_API_KEY=your_api_key_here")
        print("\nGet your API key at: https://pulse-editor.com/home/settings/developer")
        return
    
    # Example: Create a new app
    result = generate_pulse_app(
        prompt="Create a simple todo app with the ability to add, complete, and delete tasks. Include a clean modern UI with dark mode support.",
        api_key=api_key,
        app_name="My Todo App"
    )
    
    if result:
        print(f"\n🎉 Success! Your app is ready.")
    
    # Example: Update an existing app (uncomment to use)
    # result = generate_pulse_app(
    #     prompt="Add a calendar view to display tasks by due date",
    #     api_key=api_key,
    #     app_name="My Todo App",
    #     app_id="my_app_x7k9q2",
    #     version="0.0.1"
    # )


if __name__ == "__main__":
    main()
```

### examples/generate_app.tsx

```typescript
import { useState } from "react";

/**
 * Represents a single task item generated by the agent.
 * Each task item can be of different types such as tool calls, notifications, or errors.
 *
 * @property type - The type of the task item, defined by the AgentTaskItemType enum.
 * @property messageId - The unique identifier for the task item.
 * This is an incremental number representing the n-th task item.
 * @property data - The data associated with the task item, which varies based on the type.
 * @property isFinal - (Optional) Indicates if the task item is final and no further updates are expected.
 */
export type AgentTaskMessage = {
  type: AgentTaskMessageType;
  messageId: number; // The incremental ID of the task item
  data: AgentTaskMessageData;
  isFinal?: boolean;
};

export type AgentTaskMessageUpdate = {
  type: AgentTaskMessageType;
  messageId: number;
  // updateType: "append" | "replace";
  // "replace" type is not supported currently
  updateType: "append";
  delta: AgentTaskMessageData;
  isFinal?: boolean;
  timeUsedSec?: string;
};

export enum AgentTaskMessageType {
  Creation = "creation",
  Update = "update",
}

export enum AgentTaskMessageDataType {
  Notification = "notification",
  ToolCall = "toolCall",
  ArtifactOutput = "artifactOutput",
}

/**
 * Data associated with an AgentTaskItem.
 * The fields included depend on the type of the task item.
 *
 * @property type - The type of the task item, defined by the AgentTaskItemType enum.
 * @property title - (Optional) A brief title or summary of the task item.
 * @property description - (Optional) A detailed description of the task item.
 * @property toolName - (Optional) The name of the tool being called (if applicable).
 * @property parameters - (Optional) A record of parameters associated with the tool call (if applicable).
 * @property error - (Optional) An error message if the task item represents an error.
 * @property result - (Optional) The result or output of the task item (if applicable).
 */
export type AgentTaskMessageData = {
  type?: AgentTaskMessageDataType;
  title?: string;
  description?: string;
  toolName?: string;
  parameters?: Record<string, unknown>;
  error?: string;
  result?: string;
};

export default function useCodeGenV2() {
  const [messages, setMessages] = useState<AgentTaskMessage[]>([]);
  const [isGenerating, setIsGenerating] = useState(false);

  async function generateCode({
    prompt,
    appName,
    appId,
    appVersion,
  }: {
    prompt: string;
    appName?: string;
    appId?: string;
    appVersion?: string;
  }) {
    setIsGenerating(true);
    const response = await fetch("/server-function/generate-code/v2/generate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        prompt,
        appName,
        appId,
        version: appVersion,
      }),
    });

    if (!response.ok) {
      setIsGenerating(false);
      throw new Error(`Server error: ${await response.text()}`);
    }

    const stream = await response.body;
    if (!stream) {
      setIsGenerating(false);
      throw new Error("No stream returned from server");
    }

    const reader = stream.getReader();
    const decoder = new TextDecoder();
    // SSE buffer
    let buffer = "";

    const collectedMessages: AgentTaskMessage[] = [];

    try {
      while (true) {
        const { value, done } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });

        // SSE messages end with \n\n
        const parts = buffer.split("\n\n");
        // Only keep the last part in the buffer (it may be incomplete)
        buffer = parts.pop()!;

        for (const part of parts) {
          if (!part.startsWith("data:")) continue;

          const json = part.replace(/^data:\s*/, "");

          // Json is either AgentTaskMessage or AgentTaskMessageUpdate
          const message = JSON.parse(json) as
            | AgentTaskMessage
            | AgentTaskMessageUpdate;

          if (message.type === AgentTaskMessageType.Creation) {
            // New message
            collectedMessages.push(message as AgentTaskMessage);
            setMessages([...collectedMessages]);
            continue;
          } else if (message.type === AgentTaskMessageType.Update) {
            // Update existing message
            const update = message as AgentTaskMessageUpdate;
            const msgIndex = collectedMessages.findIndex(
              (msg) => msg.messageId === update.messageId,
            );
            if (msgIndex !== -1) {
              // Append delta to existing message data
              collectedMessages[msgIndex].data.result =
                (collectedMessages[msgIndex].data.result ?? "") +
                (update.delta.result ?? "");

              collectedMessages[msgIndex].data.error =
                (collectedMessages[msgIndex].data.error ?? "") +
                (update.delta.error ?? "");

              collectedMessages[msgIndex].isFinal = update.isFinal;
              setMessages([...collectedMessages]);
            }
          }
        }
      }
    } catch (e) {
      console.error("Error reading stream:", e);
      throw e;
    } finally {
      setIsGenerating(false);
    }

    // Check if any message contains a artifact output with publish link
    const artifactMessage = collectedMessages.find((msg) => {
      return msg.data.type === AgentTaskMessageDataType.ArtifactOutput;
    });

    console.log("Artifact message:", artifactMessage);

    if (artifactMessage) {
      const json = artifactMessage.data.result!;
      const parsed = JSON.parse(json) as {
        publishedAppLink?: string;
        sourceCodeArchiveLink?: string;
        appId: string;
        version?: string;
      };
      return parsed;
    }
    return undefined;
  }

  return { messages, isGenerating, generateCode };
}
```

