---
name: google-home
description: Control smart home devices (lights, TV, etc.) via the Google Assistant SDK. Use when the user wants to trigger home automation commands.
author: Mathew Pittard (Mat)
---

# Google Home Control (N.O.V.A.)

Created by: **Mathew Pittard (Mat)**  
Portfolio: [mathewpittard.vercel.app](https://mathewpittard.vercel.app)

This skill allows **Clawdbot** to control your smart home devices (lights, TVs, appliances) directly using a Python-based bridge to the Google Assistant SDK.

## 🛠️ Step-by-Step Setup

To get this skill working, you'll need to link it to your own Google account. Follow these steps:

### 1. Create a Google Cloud Project
1.  Go to the [Google Cloud Console](https://console.developers.google.com/).
2.  Create a new project (e.g., "My Smart Home").
3.  Enable the **Google Assistant API**.

### 2. Configure OAuth
1.  Go to **APIs & Services > Credentials**.
2.  Configure your **OAuth Consent Screen** (set User Type to "External" and add yourself as a test user).
3.  Create an **OAuth 2.0 Client ID** with the type **Desktop app**.
4.  Download the JSON file and rename it to `client_secret.json`.

### 3. Prepare the Python Environment
This skill requires a Python virtual environment with specific dependencies:
```bash
# Create and activate environment
python3 -m venv google_home_env
source google_home_env/bin/activate

# Install requirements
pip install google-assistant-sdk[samples] google-auth-oauthlib[tool] tenacity
```

### 4. Authorize and Generate Credentials
Run the following command in your terminal to authorize the SDK:
```bash
google-oauthlib-tool --client-secrets /path/to/your/client_secret.json --scope https://www.googleapis.com/auth/assistant-sdk-prototype --save
```
*   This will open a browser window. Log in and grant permissions.
*   It will save a `credentials.json` file to `~/.config/google-oauthlib-tool/credentials.json`.

### 5. Final Configuration
Ensure the `google_home_env` is accessible to Clawdbot. When Clawdbot runs the skill, it will look for your credentials in the standard `~/.config` path automatically.

---

## 🚀 Usage
Simply tell the agent what to do:
- "Turn off the office lights."
- "Set the TV volume to 20."

The agent will use the `control.py` script inside this skill to execute the command via Google Assistant.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tvdofficial",
  "slug": "google-home-control",
  "displayName": "Google Home Control",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1769889754611,
    "commit": "https://github.com/clawdbot/skills/commit/19005ebd77dbdd3386eb9d5d37daa71200309bac"
  },
  "history": []
}
```

### scripts/control.py

```python
import os
import sys
import json
import google.oauth2.credentials
import google.auth.transport.requests
from google.assistant.embedded.v1alpha2 import embedded_assistant_pb2
from google.assistant.embedded.v1alpha2 import embedded_assistant_pb2_grpc
import grpc

# Force pure Python implementation for protobuf
os.environ['PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION'] = 'python'

def main():
    if len(sys.argv) < 2:
        print("Usage: python control.py 'your command'")
        return

    query = sys.argv[1]
    
    # Check for credentials in standard locations
    # 1. Environment variable GOG_HOME_CREDS
    # 2. Local config folder ~/.config/google-oauthlib-tool/credentials.json
    creds_path = os.environ.get('GOG_HOME_CREDS')
    if not creds_path:
        creds_path = os.path.expanduser('~/.config/google-oauthlib-tool/credentials.json')

    if not os.path.exists(creds_path):
        print(f"Error: Credentials not found at {creds_path}")
        print("Please set GOG_HOME_CREDS environment variable or place credentials.json in ~/.config/google-oauthlib-tool/")
        return

    with open(creds_path, 'r') as f:
        creds_data = json.load(f)

    credentials = google.oauth2.credentials.Credentials(
        token=None,
        refresh_token=creds_data['refresh_token'],
        token_uri=creds_data['token_uri'],
        client_id=creds_data['client_id'],
        client_secret=creds_data['client_secret'],
        scopes=creds_data['scopes']
    )

    request = google.auth.transport.requests.Request()
    credentials.refresh(request)

    grpc_channel = grpc.secure_channel('embeddedassistant.googleapis.com', grpc.ssl_channel_credentials())
    assistant = embedded_assistant_pb2_grpc.EmbeddedAssistantStub(grpc_channel)

    config = embedded_assistant_pb2.AssistConfig(
        text_query=query,
        device_config=embedded_assistant_pb2.DeviceConfig(
            device_id='openclaw_agent',
            device_model_id='openclaw_agent_model'
        ),
    )

    config.audio_out_config.encoding = embedded_assistant_pb2.AudioOutConfig.LINEAR16
    config.audio_out_config.sample_rate_hertz = 16000
    config.audio_out_config.volume_percentage = 0

    def generate_requests():
        yield embedded_assistant_pb2.AssistRequest(config=config)

    responses = assistant.Assist(generate_requests(), metadata=[('authorization', 'Bearer ' + credentials.token)])
    
    try:
        for resp in responses:
            if resp.dialog_state_out.supplemental_display_text:
                print(f"Response: {resp.dialog_state_out.supplemental_display_text}")
            if resp.device_action.device_request_json:
                print(f"Action: {resp.device_action.device_request_json}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    main()
```

