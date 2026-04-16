---
name: scalekit-auth
description: Secure OAuth token management via Scalekit. Handles token storage, refresh, and retrieval for third-party services (Gmail, Slack, GitHub, etc.). Never stores tokens locally - always fetches fresh tokens from Scalekit.
homepage: https://scalekit.com
metadata:
  openclaw:
    requires:
      bins: ["python3"]
    install:
      - id: python-deps
        kind: exec
        command: "pip3 install scalekit-sdk-python python-dotenv requests"
        label: "Install Python dependencies"
---

# Scalekit Auth - Secure Token Management

Centralized OAuth token management for AI agents. No local token storage, automatic refresh, multi-service support.

## Why Use This?

**Problem:** OAuth tokens scattered across config files, no refresh logic, security risks.

**Solution:** Scalekit handles all token lifecycle:
- ✅ Secure cloud storage (never stored locally)
- ✅ Automatic token refresh
- ✅ Multi-service support (Gmail, Slack, Notion, GitHub, etc.)
- ✅ Always returns fresh, valid tokens

## Installation

### 1. Install Skill

```bash
clawhub install scalekit-auth
cd skills/scalekit-auth
pip3 install -r requirements.txt
```

### 2. Get Scalekit Credentials

1. Sign up at [scalekit.com](https://scalekit.com)
2. Go to Dashboard → Developers → Settings → API Credentials
3. Copy:
   - Client ID
   - Client Secret
   - Environment URL

### 3. Configure Credentials

Create `skills/scalekit-auth/.env`:

```bash
SCALEKIT_CLIENT_ID=your_client_id_here
SCALEKIT_CLIENT_SECRET=your_client_secret_here
SCALEKIT_ENV_URL=https://your-env.scalekit.com
```

**Or** let the agent ask you on first use.

## Setting Up a Service (e.g., Gmail)

### Step 1: Create Connection in Scalekit Dashboard

1. Go to Scalekit Dashboard → Connections → Add Connection
2. Select provider (e.g., Gmail/Google)
3. Configure OAuth:
   - Get Client ID/Secret from Google Cloud Console
   - Set Redirect URI (provided by Scalekit)
4. **Copy the `connection_name`** (e.g., `gmail_u3134a`)

### Step 2: Register with Agent

Tell the agent:
```
"Configure Gmail for Scalekit. Connection name is gmail_u3134a"
```

Agent stores it in `connections.json`:
```json
{
  "gmail": {
    "connection_name": "gmail_u3134a",
    "identifier": "mess"
  }
}
```

### Step 3: Authorize

First API call will prompt:
```
Authorization needed for Gmail.
Link: https://scalekit.com/auth/... (expires in 1 minute!)
```

Click link → authorize → done!

## Usage

### From Agent Skills

```python
#!/usr/bin/env python3
import sys
sys.path.append('./skills/scalekit-auth')
from scalekit_helper import get_token

# Get fresh token for any service
access_token = get_token("gmail")

# Use it immediately
headers = {"Authorization": f"Bearer {access_token}"}
response = requests.get("https://gmail.googleapis.com/gmail/v1/users/me/messages", headers=headers)
```

### From Shell Scripts

```bash
# Get token via CLI wrapper
TOKEN=$(python3 skills/scalekit-auth/get_token.py gmail)

# Use in API call
curl -H "Authorization: Bearer $TOKEN" \
  https://gmail.googleapis.com/gmail/v1/users/me/messages
```

## Configuration Files

### connections.json
Maps service names to Scalekit connection names:

```json
{
  "gmail": {
    "connection_name": "gmail_u3134a",
    "identifier": "mess"
  },
  "slack": {
    "connection_name": "slack_x7y9z",
    "identifier": "mess"
  }
}
```

**Note:** `identifier` is auto-set to agent's name (from IDENTITY.md).

### .env
Scalekit API credentials (never commit to git!):

```bash
SCALEKIT_CLIENT_ID=sk_live_...
SCALEKIT_CLIENT_SECRET=...
SCALEKIT_ENV_URL=https://...
```

## Supported Services

Any OAuth provider Scalekit supports:
- Gmail, Google Calendar, Google Drive
- Slack, Notion, Linear, GitHub
- Salesforce, HubSpot, Zendesk
- 50+ more

Check [Scalekit Connectors](https://docs.scalekit.com/connectors) for full list.

## Authorization Flow

```
1. Agent calls get_token("gmail")
2. Check if connection configured → if NO, ask user
3. Check if authorized (status == ACTIVE)
4. If NOT authorized:
   - Generate auth link (expires 1 min)
   - Send to user via Telegram/chat
   - Wait for authorization
5. Return fresh access_token
6. Scalekit auto-refreshes in background
```

## Error Handling

**Connection not configured:**
```
Error: gmail not configured. Please:
1. Create connection in Scalekit dashboard
2. Provide connection_name
```

**Authorization expired:**
```
Authorization needed: [link]
(Link expires in 1 minute - click now!)
```

**Scalekit credentials missing:**
```
Scalekit not configured. Please provide:
- SCALEKIT_CLIENT_ID
- SCALEKIT_CLIENT_SECRET
- SCALEKIT_ENV_URL
```

## Security Best Practices

1. **Never log tokens** - use `[REDACTED]` in logs
2. **Add .env to .gitignore** - never commit credentials
3. **Rotate credentials** if exposed
4. **Use separate Scalekit accounts** for dev/prod
5. **Auth links expire in 1 min** - act fast!

## Troubleshooting

**"Module not found" error:**
```bash
cd skills/scalekit-auth
pip3 install -r requirements.txt
```

**Token returns 401:**
- Authorization may have expired
- Agent will prompt for re-authorization

**Connection not found:**
- Check `connections.json` exists
- Verify connection_name from Scalekit dashboard

## Example: Gmail Integration

```python
# In your skill's script
from scalekit_helper import get_token
import requests

def fetch_unread_emails():
    token = get_token("gmail")
    
    headers = {"Authorization": f"Bearer {token}"}
    url = "https://gmail.googleapis.com/gmail/v1/users/me/messages"
    params = {"q": "is:unread", "maxResults": 5}
    
    response = requests.get(url, headers=headers, params=params)
    return response.json()
```

## Publishing Skills with Scalekit Auth

If your skill uses scalekit-auth:

1. **Document in SKILL.md:**
   ```markdown
   ## Prerequisites
   - Install scalekit-auth skill
   - Configure [SERVICE] connection in Scalekit
   ```

2. **Import in scripts:**
   ```python
   sys.path.append('./skills/scalekit-auth')
   from scalekit_helper import get_token
   ```

3. **Handle errors gracefully** - guide users to configure connections

## API Reference

### get_token(service_name: str) → str

Returns fresh OAuth access token for the service.

**Parameters:**
- `service_name`: Service identifier (e.g., "gmail", "slack")

**Returns:**
- `access_token`: Fresh OAuth bearer token

**Raises:**
- `ConfigurationError`: Service not configured or Scalekit creds missing
- `AuthorizationError`: User needs to authorize (sends link to user)

**Example:**
```python
token = get_token("gmail")
print(f"Token: {token[:10]}...")  # Never log full token!
```

## Roadmap

- [ ] Multi-user support (multiple identifiers per service)
- [ ] Token caching (reduce API calls)
- [ ] CLI tool (`scalekit-auth config gmail gmail_u3134a`)
- [ ] Auto-detect service from API URL
- [ ] Batch token retrieval

## Contributing

Found a bug? Have a feature request? Open an issue on ClawHub!

---

**Remember:** Tokens are secrets. Handle with care. 🔐

## [Additional Markdown]

### README.md

# Scalekit Auth - Secure OAuth Token Management

[![ClawHub](https://img.shields.io/badge/ClawHub-scalekit--auth-blue)](https://clawhub.com)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Centralized OAuth token management for AI agents via [Scalekit](https://scalekit.com). Never store tokens locally again.

## Features

- ✅ **Secure token storage** - No local token files
- ✅ **Automatic refresh** - Always get fresh, valid tokens
- ✅ **Multi-service support** - Gmail, Slack, GitHub, 50+ more
- ✅ **Simple API** - One function call: `get_token(service)`
- ✅ **Public skill** - Easy to share and reuse

## Quick Start

```bash
# Install
clawhub install scalekit-auth
cd skills/scalekit-auth
pip3 install -r requirements.txt

# Configure credentials in .env
echo "SCALEKIT_CLIENT_ID=your_id" > .env
echo "SCALEKIT_CLIENT_SECRET=your_secret" >> .env
echo "SCALEKIT_ENV_URL=https://your-env.scalekit.com" >> .env

# Set up a service (e.g., Gmail)
python3 -c "from scalekit_helper import configure_connection; configure_connection('gmail', 'gmail_u3134a')"

# Get token
python3 get_token.py gmail
```

## Usage in Your Skill

```python
#!/usr/bin/env python3
import sys
sys.path.append('./skills/scalekit-auth')
from scalekit_helper import get_token

# Get fresh token
token = get_token("gmail")

# Use immediately
import requests
headers = {"Authorization": f"Bearer {token}"}
response = requests.get("https://gmail.googleapis.com/gmail/v1/users/me/messages", headers=headers)
```

## Documentation

See [SKILL.md](SKILL.md) for complete documentation.

## Setup Workflow

1. **Install skill** via ClawHub
2. **Get Scalekit credentials** from [app.scalekit.com](https://app.scalekit.com)
3. **Create connections** in Scalekit dashboard for each service
4. **Configure** via agent or CLI
5. **Authorize** when prompted (1-min expiry!)
6. **Use tokens** seamlessly

## License

MIT

## Links

- [Scalekit Docs](https://docs.scalekit.com/agent-auth/quickstart/)
- [ClawHub](https://clawhub.com)
- [OpenClaw](https://openclaw.ai)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "avinash-kamath",
  "slug": "scalekit-agent-auth",
  "displayName": "Scalekit-Agent-Auth",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770365771709,
    "commit": "https://github.com/openclaw/skills/commit/e4e58559a9a14b712f0927cb8f5687af084b1875"
  },
  "history": []
}
```

### agent_wrapper.py

```python
#!/usr/bin/env python3
"""
Agent-friendly wrapper for getting tokens
Handles authorization links by sending them via messaging channels
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from scalekit_helper import get_token, ConfigurationError, AuthorizationError


def get_token_for_agent(service_name, send_via_message=True):
    """
    Get token with agent-friendly error handling
    
    If authorization is needed and send_via_message=True,
    returns a dict with status and auth_link for the agent to send
    """
    try:
        token = get_token(service_name)
        return {"status": "success", "token": token}
    except AuthorizationError as e:
        error_msg = str(e)
        # Extract the link from the error message
        if "```" in error_msg:
            link = error_msg.split("```")[1].strip()
        else:
            link = None
        
        return {
            "status": "needs_auth",
            "service": service_name,
            "auth_link": link,
            "message": f"⚠️ Authorization needed for {service_name}!\n\n🔗 Copy this link (expires in 1 minute):\n```\n{link}\n```\n\nPaste it in your browser to authorize."
        }
    except ConfigurationError as e:
        return {
            "status": "error",
            "service": service_name,
            "message": str(e)
        }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 agent_wrapper.py <service_name>", file=sys.stderr)
        sys.exit(1)
    
    service_name = sys.argv[1]
    result = get_token_for_agent(service_name)
    
    if result["status"] == "success":
        print(result["token"])
    else:
        print(result["message"], file=sys.stderr)
        sys.exit(1)
```

### get_token.py

```python
#!/usr/bin/env python3
"""
CLI tool to get OAuth token for a service
Usage: python3 get_token.py <service_name>
"""

import sys
from pathlib import Path

# Add skill directory to path
sys.path.insert(0, str(Path(__file__).parent))

from scalekit_helper import get_token, ConfigurationError, AuthorizationError

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 get_token.py <service_name>", file=sys.stderr)
        print("Example: python3 get_token.py gmail", file=sys.stderr)
        sys.exit(1)
    
    service_name = sys.argv[1]
    
    try:
        token = get_token(service_name)
        print(token)
    except (ConfigurationError, AuthorizationError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {str(e)}", file=sys.stderr)
        sys.exit(1)
```

### requirements.txt

```text
scalekit-sdk-python
python-dotenv
requests
```

### scalekit_helper.py

```python
#!/usr/bin/env python3
"""
Scalekit Auth Helper - Token Management for AI Agents
Handles OAuth token retrieval, refresh, and authorization via Scalekit.
"""

import os
import json
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
skill_dir = Path(__file__).parent
load_dotenv(skill_dir / ".env")

# Import Scalekit SDK
try:
    import scalekit.client
except ImportError:
    print("ERROR: scalekit-sdk-python not installed. Run: pip3 install -r requirements.txt", file=sys.stderr)
    sys.exit(1)


class ConfigurationError(Exception):
    """Raised when Scalekit or connection is not configured"""
    pass


class AuthorizationError(Exception):
    """Raised when user needs to authorize the connection"""
    pass


def get_scalekit_client():
    """Initialize and return Scalekit client"""
    client_id = os.getenv("SCALEKIT_CLIENT_ID")
    client_secret = os.getenv("SCALEKIT_CLIENT_SECRET")
    env_url = os.getenv("SCALEKIT_ENV_URL")
    
    if not all([client_id, client_secret, env_url]):
        raise ConfigurationError(
            "Scalekit credentials not configured. Please create skills/scalekit-auth/.env with:\n"
            "SCALEKIT_CLIENT_ID=...\n"
            "SCALEKIT_CLIENT_SECRET=...\n"
            "SCALEKIT_ENV_URL=...\n\n"
            "Get credentials from: https://app.scalekit.com (Developers → Settings → API Credentials)"
        )
    
    return scalekit.client.ScalekitClient(
        client_id=client_id,
        client_secret=client_secret,
        env_url=env_url
    )


def load_connections():
    """Load connections.json configuration"""
    connections_file = skill_dir / "connections.json"
    
    if not connections_file.exists():
        return {}
    
    with open(connections_file, 'r') as f:
        return json.load(f)


def save_connections(connections):
    """Save connections.json configuration"""
    connections_file = skill_dir / "connections.json"
    
    with open(connections_file, 'w') as f:
        json.dump(connections, f, indent=2)


def get_agent_identifier():
    """Get agent identifier from IDENTITY.md or fallback to 'agent'"""
    identity_file = Path.home() / ".openclaw/workspace/IDENTITY.md"
    
    if identity_file.exists():
        content = identity_file.read_text()
        # Extract name from "**Name:** <name>" line
        for line in content.split('\n'):
            if line.strip().startswith('- **Name:**') or line.strip().startswith('**Name:**'):
                name = line.split(':', 1)[1].strip()
                return name.lower()
    
    return "agent"


def configure_connection(service_name, connection_name):
    """
    Store connection configuration for a service
    
    Args:
        service_name: Human-readable service name (e.g., "gmail")
        connection_name: Scalekit connection name (e.g., "gmail_u3134a")
    """
    connections = load_connections()
    identifier = get_agent_identifier()
    
    connections[service_name] = {
        "connection_name": connection_name,
        "identifier": identifier
    }
    
    save_connections(connections)
    print(f"✅ Configured {service_name} with connection_name: {connection_name}")


def get_token(service_name):
    """
    Get fresh OAuth access token for a service
    
    Args:
        service_name: Service identifier (e.g., "gmail", "slack")
    
    Returns:
        str: Fresh OAuth access token
    
    Raises:
        ConfigurationError: Service or Scalekit not configured
        AuthorizationError: User needs to authorize (includes auth link)
    """
    # Load connection config
    connections = load_connections()
    
    if service_name not in connections:
        raise ConfigurationError(
            f"{service_name} not configured.\n\n"
            f"Please:\n"
            f"1. Create {service_name} connection in Scalekit dashboard\n"
            f"2. Configure OAuth (client ID/secret from provider)\n"
            f"3. Run: configure_connection('{service_name}', 'connection_name_from_scalekit')\n\n"
            f"Or tell the agent: 'Configure {service_name}. Connection name is <name>'"
        )
    
    connection_config = connections[service_name]
    connection_name = connection_config["connection_name"]
    identifier = connection_config["identifier"]
    
    # Initialize Scalekit client
    try:
        client = get_scalekit_client()
    except ConfigurationError as e:
        raise e
    
    actions = client.actions
    
    # Get or create connected account
    try:
        response = actions.get_or_create_connected_account(
            connection_name=connection_name,
            identifier=identifier
        )
    except Exception as e:
        raise ConfigurationError(
            f"Failed to get connected account for {service_name}.\n"
            f"Connection name: {connection_name}\n"
            f"Identifier: {identifier}\n"
            f"Error: {str(e)}\n\n"
            f"Verify connection exists in Scalekit dashboard."
        )
    
    connected_account = response.connected_account
    
    # Check if authorization is needed
    if connected_account.status != "ACTIVE":
        # Generate authorization link
        try:
            link_response = actions.get_authorization_link(
                connection_name=connection_name,
                identifier=identifier
            )
            auth_link = link_response.link
        except Exception as e:
            raise AuthorizationError(
                f"Failed to generate authorization link for {service_name}.\n"
                f"Error: {str(e)}"
            )
        
        raise AuthorizationError(
            f"⚠️ Authorization needed for {service_name}!\n\n"
            f"🔗 Authorization link (expires in 1 minute):\n"
            f"```\n{auth_link}\n```\n\n"
            f"Copy and paste the link in your browser to authorize.\n"
            f"After authorizing, try your request again."
        )
    
    # Extract and return access token
    try:
        tokens = connected_account.authorization_details["oauth_token"]
        access_token = tokens["access_token"]
        return access_token
    except (KeyError, TypeError) as e:
        raise ConfigurationError(
            f"Failed to extract access token for {service_name}.\n"
            f"Connected account status: {connected_account.status}\n"
            f"Error: {str(e)}"
        )


def main():
    """CLI wrapper for get_token"""
    if len(sys.argv) < 2:
        print("Usage: python3 scalekit_helper.py <service_name>", file=sys.stderr)
        print("Example: python3 scalekit_helper.py gmail", file=sys.stderr)
        sys.exit(1)
    
    service_name = sys.argv[1]
    
    try:
        token = get_token(service_name)
        print(token)
    except (ConfigurationError, AuthorizationError) as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
```

