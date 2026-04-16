---
name: splitwise
description: Create and manage expenses on Splitwise. Use this skill when the user wants to log a new expense, split a bill, or check their Splitwise balance.
homepage: https://github.com/richieforeman/openclaw-splitwise-skill
metadata:
  clawdbot:
    emoji: "💸"
    requires:
      env: ["SPLITWISE_API_KEY"]
    primaryEnv: "SPLITWISE_API_KEY"
    files: ["scripts/*"]
---

# Splitwise Skill

This skill allows an agent to interact with the Splitwise API to automate shared expenses.

## Requirements

- `SPLITWISE_API_KEY`: A Long-lived User Token obtained from the [Splitwise Developer Console](https://secure.splitwise.com/apps).

## External Endpoints

| URL | Purpose | Data Sent |
|-----|---------|-----------|
| `https://secure.splitwise.com/api/v3.0/create_expense` | Create a new expense | Cost, description, user IDs, shares, and group ID. |

## Security & Privacy

- **Data Outbound**: This skill sends expense details (cost, description, user IDs) to the Splitwise API.
- **Credentials**: Your `SPLITWISE_API_KEY` is sent in the `Authorization` header to Splitwise. It never leaves the machine except to communicate with the official Splitwise API.
- **Input**: User input for cost and description is handled safely by the Python `urllib.request` and `argparse` libraries.

## Usage

### Logging an Expense
The primary script handles creating a 50/50 split between two users.

```bash
python3 {baseDir}/scripts/add_expense.py \
  --cost "10.00" \
  --desc "Lunch" \
  --payer_id "12345" \
  --other_id "67890" \
  --via "whisker"
```

### Parameters
- `--cost`: Total amount (e.g., "45.00")
- `--desc`: Brief description of the expense.
- `--payer_id`: The Splitwise User ID of the person who paid.
- `--other_id`: The Splitwise User ID of the person being split with.
- `--group_id`: (Optional) The ID of a specific Splitwise group.
- `--via`: (Optional) Appends "(via name)" to the description.

## Setup for Agents
1. Create a Splitwise App at `https://secure.splitwise.com/apps`.
2. Generate a "Long-lived User Token".
3. Store it as `SPLITWISE_API_KEY`.
4. Use the API to find your User IDs and Group IDs.

## Model Invocation Note
This skill is designed for autonomous invocation by AI models. The model will automatically determine when to call these tools based on user requests (e.g., "split the $20 lunch with Nancy").

## Trust Statement
By using this skill, data is sent to Splitwise. Only install this skill if you trust Splitwise with your expense data.

## [Additional Markdown]

### README.md

# OpenClaw Splitwise Skill

[![ClawHub](https://img.shields.io/badge/ClawHub-Published-blue)](https://clawhub.com)

Create and manage expenses on Splitwise directly from your OpenClaw agent.

## Installation

```bash
clawhub install splitwise
```

## Configuration

Set the following environment variable:

- `SPLITWISE_API_KEY`: Your Splitwise Long-lived User Token.

## Usage

Ask your agent to:
- "Split the $50 grocery bill with Nancy"
- "Log a $15 expense for 'Coffee' with Bob"
- "Add a $100 dinner to our House group"

## Features

- **Automated 50/50 Splits**: Automatically calculates shares for two users.
- **Group Support**: Log expenses to specific Splitwise groups.
- **Secure**: Uses Python scripts for safe API interaction.

### references/api.md

# Splitwise API Reference

## Authentication
The Splitwise API uses OAuth2. For simple scripts, a Long-lived User Token can be generated in the [Splitwise Developer Console](https://secure.splitwise.com/apps).

Base URL: `https://secure.splitwise.com/api/v3.0/`

## Endpoints

### Create Expense
`POST /create_expense`

Required Parameters:
- `cost`: The total amount of the expense.
- `description`: A short description of the expense.
- `group_id` (optional): The group to add the expense to.
- `users__0__user_id`: The ID of the person who paid.
- `users__0__paid_share`: The amount the person paid.
- `users__0__owed_share`: The amount the person owes.
- `users__1__user_id`: The ID of the other person.
- `users__1__paid_share`: 0
- `users__1__owed_share`: The amount they owe.

Example for a 50/50 split of $10:
- `cost`: 10
- `users__0__user_id`: (Payer ID)
- `users__0__paid_share`: 10
- `users__0__owed_share`: 5
- `users__1__user_id`: (Other ID)
- `users__1__paid_share`: 0
- `users__1__owed_share`: 5

### Get Current User
`GET /get_current_user`
Useful for finding your own `user_id`.

### Get Groups
`GET /get_groups`
Useful for finding `group_id`s.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "richieforeman",
  "slug": "splitwise",
  "displayName": "Splitwise",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771539704314,
    "commit": "https://github.com/openclaw/skills/commit/b1fe403656f19aef1749535f0cbc8976409625f6"
  },
  "history": []
}
```

### scripts/add_expense.py

```python
import sys
import os
import json
import urllib.request
import argparse

# SECURITY MANIFEST:
#   Environment variables accessed: SPLITWISE_API_KEY (only)
#   External endpoints called: https://secure.splitwise.com/ (only)
#   Local files read: none
#   Local files written: none

def main():
    parser = argparse.ArgumentParser(description="Add an expense to Splitwise")
    parser.add_argument("--cost", required=True, help="Total cost")
    parser.add_argument("--desc", required=True, help="Description")
    parser.add_argument("--payer_id", required=True, help="User ID of the payer")
    parser.add_argument("--other_id", required=True, help="User ID of the other person")
    parser.add_argument("--group_id", help="Optional group ID")
    parser.add_argument("--via", help="Custom 'via' suffix (e.g., 'whisker')")
    
    args = parser.parse_args()
    
    token = os.environ.get("SPLITWISE_API_KEY")
    if not token:
        print("ERROR: SPLITWISE_API_KEY environment variable not set.")
        sys.exit(1)
        
    url = "https://secure.splitwise.com/api/v3.0/create_expense"
    
    # Simple 50/50 split logic
    cost_float = float(args.cost)
    share = cost_float / 2
    
    # Append (via ...) to the description if provided
    description = args.desc
    if args.via:
        description = f"{description} (via {args.via})"
    
    data = {
        "cost": args.cost,
        "description": description,
        "currency_code": "USD",
        "users__0__user_id": args.payer_id,
        "users__0__paid_share": args.cost,
        "users__0__owed_share": str(share),
        "users__1__user_id": args.other_id,
        "users__1__paid_share": "0",
        "users__1__owed_share": str(share)
    }
    
    if args.group_id:
        data["group_id"] = args.group_id

    encoded_data = urllib.parse.urlencode(data).encode("utf-8")
    
    req = urllib.request.Request(url, data=encoded_data, method="POST")
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("User-Agent", "OpenClawAgent/1.0")
    
    try:
        with urllib.request.urlopen(req) as res:
            response_data = json.load(res)
            print(json.dumps(response_data, indent=2))
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

