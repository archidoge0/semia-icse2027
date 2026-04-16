---
name: avito
description: Manage Avito.ru account, items, and messenger via API. Use for listing items, checking balance, reading chats, and getting account info.
---

# Avito

This skill provides tools to interact with the Avito.ru API.

## Requirements

- `requests` library for Python.
- Avito Client ID and Client Secret.

## Setup

Set your credentials in your environment or provide them when prompted.

## Features

### Authentication

Get an access token using your client credentials.

```bash
python3 scripts/auth.py <client_id> <client_secret>
```

### Account Info

Get information about your account, including your `user_id`.

```bash
python3 scripts/get_self.py <token>
```

### Balance

Check your account balance.

```bash
python3 scripts/get_balance.py <token> <user_id>
```

### Items Management

List your current advertisements.

```bash
python3 scripts/list_items.py <token>
```

### Messenger

List chats in your account.

```bash
python3 scripts/list_chats.py <token> <user_id>
```

*Note: Messenger API access may require a specific Avito subscription.*

## TODO

- Implement item creation (POST /items).
- Implement item status updates (editing, deleting).
- Implement webhook registration.
- Implement messenger message sending and retrieval.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ruslanlanket",
  "slug": "avito",
  "displayName": "Avito.ru publish and chat",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769960855673,
    "commit": "https://github.com/clawdbot/skills/commit/e0332262b9056ac8d45ba57fb0aa124aef3d73c8"
  },
  "history": []
}
```

### scripts/auth.py

```python
import requests
import sys
import json

def get_token(client_id, client_secret):
    url = "https://api.avito.ru/token"
    data = {
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret
    }
    response = requests.post(url, data=data)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: auth.py <client_id> <client_secret>")
        sys.exit(1)
    
    token_data = get_token(sys.argv[1], sys.argv[2])
    print(json.dumps(token_data))
```

### scripts/get_balance.py

```python
import requests
import sys
import json

def get_balance(token, user_id):
    url = f"https://api.avito.ru/core/v1/accounts/{user_id}/balance"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: get_balance.py <token> <user_id>")
        sys.exit(1)
    
    balance = get_balance(sys.argv[1], sys.argv[2])
    print(json.dumps(balance))
```

### scripts/get_self.py

```python
import requests
import sys
import json

def get_self(token):
    url = "https://api.avito.ru/core/v1/accounts/self"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: get_self.py <token>")
        sys.exit(1)
    
    user = get_self(sys.argv[1])
    print(json.dumps(user))
```

### scripts/list_chats.py

```python
import requests
import sys
import json

def list_chats(token, user_id):
    url = f"https://api.avito.ru/messenger/v2/accounts/{user_id}/chats"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: list_chats.py <token> <user_id>")
        sys.exit(1)
    
    chats = list_chats(sys.argv[1], sys.argv[2])
    print(json.dumps(chats))
```

### scripts/list_items.py

```python
import requests
import sys
import json

def list_items(token):
    url = "https://api.avito.ru/core/v1/items"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: list_items.py <token>")
        sys.exit(1)
    
    items = list_items(sys.argv[1])
    print(json.dumps(items))
```

