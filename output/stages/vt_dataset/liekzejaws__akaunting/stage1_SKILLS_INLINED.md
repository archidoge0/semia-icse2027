---
name: akaunting
description: Interact with Akaunting open-source accounting software via REST API. Use for creating invoices, tracking income/expenses, managing accounts, and bookkeeping automation. Triggers on accounting, bookkeeping, invoicing, expenses, income tracking, or Akaunting mentions.
---

# Akaunting Skill

CLI and API integration for Akaunting, a free open-source accounting platform.

## Quick Start

```bash
# Test connection
akaunting ping

# List data
akaunting accounts
akaunting categories  
akaunting transactions

# Create transactions
akaunting income --amount 100 --category Sales --description "Payment received"
akaunting expense --amount 50 --category Other --description "Office supplies"
```

## Setup

### 1. Deploy Akaunting

```bash
# Use the provided docker-compose
cp skills/akaunting/assets/docker-compose.yml ~/akaunting/
cd ~/akaunting && docker compose up -d
```

Access web UI at `http://YOUR_IP:8080` and complete the setup wizard.

### 2. Apply Required Fix

**Critical:** Akaunting has a bug where module event listeners don't auto-register. Run:

```bash
python3 skills/akaunting/scripts/fix_event_listener.py
```

Or manually add to `/var/www/html/app/Providers/Event.php` in the `$listen` array:

```php
'App\Events\Module\PaymentMethodShowing' => [
    'Modules\OfflinePayments\Listeners\ShowAsPaymentMethod',
],
```

### 3. Configure Credentials

```bash
mkdir -p ~/.config/akaunting
cat > ~/.config/akaunting/config.json << EOF
{
  "url": "http://YOUR_IP:8080",
  "email": "your@email.com",
  "password": "your-password"
}
EOF
```

Or set environment variables: `AKAUNTING_URL`, `AKAUNTING_EMAIL`, `AKAUNTING_PASSWORD`

## CLI Commands

| Command | Description |
|---------|-------------|
| `akaunting ping` | Test API connection |
| `akaunting accounts` | List bank accounts |
| `akaunting categories [--type income\|expense]` | List categories |
| `akaunting transactions [--type income\|expense]` | List transactions |
| `akaunting items` | List products/services |
| `akaunting income --amount X --category Y` | Create income |
| `akaunting expense --amount X --category Y` | Create expense |
| `akaunting item --name X --price Y` | Create item |

Add `--json` to any command for JSON output.

## API Reference

See `references/api.md` for full endpoint documentation.

### Key Endpoints

- `GET /api/ping` - Health check
- `GET/POST /api/accounts` - Bank accounts
- `GET/POST /api/categories` - Income/expense categories
- `GET/POST /api/transactions` - Income/expense records
- `GET/POST /api/items` - Products/services

Authentication: HTTP Basic Auth with user email/password. User needs `read-api` permission (Admin role has this by default).

## Troubleshooting

**"Payment method is invalid" error:**
The event listener fix wasn't applied. Run `fix_event_listener.py`.

**401 Unauthorized:**
Check credentials in config.json. User must have API access permission.

**403 Forbidden on contacts/documents:**
User needs additional permissions for these endpoints.

## [Additional Markdown]

### references/api.md

# Akaunting API Reference

## Authentication

HTTP Basic Auth with user email and password.

```bash
curl -u "email:password" http://localhost:8080/api/ping
```

User must have `read-api` permission. Admin role has this by default.

## Endpoints

### Ping
```
GET /api/ping
```
Returns `{"status": "ok", "timestamp": "..."}` if authenticated.

### Accounts
```
GET /api/accounts              # List all accounts
GET /api/accounts/{id}         # Get single account
POST /api/accounts             # Create account
PUT /api/accounts/{id}         # Update account
DELETE /api/accounts/{id}      # Delete account
```

**Create account:**
```json
{
  "name": "Checking",
  "type": "bank",
  "number": "001",
  "currency_code": "USD",
  "opening_balance": 0
}
```

### Categories
```
GET /api/categories            # List all categories
POST /api/categories           # Create category
```

**Create category:**
```json
{
  "name": "Consulting",
  "type": "income",
  "color": "#6da252"
}
```
Types: `income`, `expense`, `item`, `other`

### Transactions
```
GET /api/transactions          # List all transactions
GET /api/transactions?search=type:income   # Filter by type
POST /api/transactions         # Create transaction
```

**Create income:**
```json
{
  "type": "income",
  "number": "INC-0001",
  "account_id": 1,
  "category_id": 3,
  "amount": 100.00,
  "currency_code": "USD",
  "currency_rate": 1.0,
  "paid_at": "2026-02-07",
  "payment_method": "offline-payments.cash.1",
  "description": "Payment received"
}
```

**Create expense:**
```json
{
  "type": "expense",
  "number": "EXP-0001",
  "account_id": 1,
  "category_id": 4,
  "amount": 50.00,
  "currency_code": "USD",
  "currency_rate": 1.0,
  "paid_at": "2026-02-07",
  "payment_method": "offline-payments.cash.1",
  "description": "Office supplies"
}
```

**Payment methods:**
- `offline-payments.cash.1` - Cash
- `offline-payments.bank_transfer.2` - Bank Transfer

### Items
```
GET /api/items                 # List all items
POST /api/items                # Create item
```

**Create item:**
```json
{
  "name": "Consulting Hour",
  "sale_price": 150.00,
  "purchase_price": 0,
  "category_id": 5,
  "enabled": true
}
```

### Other Endpoints

| Endpoint | Description | Notes |
|----------|-------------|-------|
| `/api/contacts` | Customers/Vendors | Requires extra permissions |
| `/api/documents` | Invoices/Bills | Requires extra permissions |
| `/api/currencies` | Currency list | |
| `/api/taxes` | Tax rates | |
| `/api/transfers` | Account transfers | |
| `/api/reports` | Financial reports | |

## Response Format

All responses are JSON with pagination:

```json
{
  "data": [...],
  "links": {
    "first": "...",
    "last": "...",
    "prev": null,
    "next": null
  },
  "meta": {
    "current_page": 1,
    "per_page": 25,
    "total": 5
  }
}
```

## Error Responses

```json
{
  "message": "Error description",
  "errors": {
    "field": ["Validation error"]
  },
  "status_code": 422
}
```

Common status codes:
- `401` - Invalid credentials
- `403` - Missing permissions
- `422` - Validation error
- `500` - Server error


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "liekzejaws",
  "slug": "akaunting",
  "displayName": "Akaunting",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770866276433,
    "commit": "https://github.com/openclaw/skills/commit/614a622c00935a34bba521204b1eafeacfaf75a7"
  },
  "history": []
}
```

### assets/docker-compose.yml

```yaml
version: '3.8'

services:
  akaunting:
    image: akaunting/akaunting:latest
    container_name: akaunting
    restart: unless-stopped
    ports:
      - "8080:80"
    environment:
      - LOCALE=en-US
      - DB_HOST=akaunting-db
      - DB_PORT=3306
      - DB_DATABASE=akaunting
      - DB_USERNAME=akaunting
      - DB_PASSWORD=akaunting_secure_password
      - DB_PREFIX=ak_
      - COMPANY_NAME=My Company
      - COMPANY_EMAIL=admin@example.com
      - ADMIN_EMAIL=admin@example.com
      - ADMIN_PASSWORD=changeme123
    volumes:
      - akaunting-data:/var/www/html/storage
    depends_on:
      - akaunting-db

  akaunting-db:
    image: mariadb:10.6
    container_name: akaunting-db
    restart: unless-stopped
    environment:
      - MYSQL_ROOT_PASSWORD=root_secure_password
      - MYSQL_DATABASE=akaunting
      - MYSQL_USER=akaunting
      - MYSQL_PASSWORD=akaunting_secure_password
    volumes:
      - akaunting-db-data:/var/lib/mysql

volumes:
  akaunting-data:
  akaunting-db-data:
```

### scripts/akaunting.py

```python
#!/usr/bin/env python3
"""
Akaunting CLI - Interact with Akaunting accounting software via REST API.
"""

import argparse
import json
import os
import sys
from pathlib import Path
import requests
from requests.auth import HTTPBasicAuth

# Config file location
CONFIG_PATH = Path.home() / ".config" / "akaunting" / "config.json"


def load_config():
    """Load configuration from file or environment."""
    config = {
        "url": os.environ.get("AKAUNTING_URL"),
        "email": os.environ.get("AKAUNTING_EMAIL"),
        "password": os.environ.get("AKAUNTING_PASSWORD"),
    }
    
    # Try loading from config file if env vars not set
    if not all(config.values()) and CONFIG_PATH.exists():
        with open(CONFIG_PATH) as f:
            file_config = json.load(f)
            config.update({k: v for k, v in file_config.items() if v})
    
    return config


def api_request(method, endpoint, config, data=None, params=None):
    """Make an API request to Akaunting."""
    url = f"{config['url'].rstrip('/')}/api/{endpoint.lstrip('/')}"
    auth = HTTPBasicAuth(config["email"], config["password"])
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    
    try:
        response = requests.request(
            method=method,
            url=url,
            auth=auth,
            headers=headers,
            json=data,
            params=params,
            timeout=30
        )
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


def cmd_ping(args, config):
    """Test API connection."""
    result = api_request("GET", "ping", config)
    if result.get("status") == "ok":
        print("✓ Connected to Akaunting")
        print(f"  Timestamp: {result.get('timestamp')}")
    else:
        print("✗ Connection failed")
        print(f"  Error: {result}")
    return result


def cmd_accounts(args, config):
    """List bank accounts."""
    result = api_request("GET", "accounts", config)
    
    if "data" in result:
        accounts = result["data"]
        if not accounts:
            print("No accounts found.")
            return result
            
        print(f"{'ID':<5} {'Name':<20} {'Type':<10} {'Balance':<15}")
        print("-" * 50)
        for acc in accounts:
            print(f"{acc['id']:<5} {acc['name']:<20} {acc['type']:<10} {acc['current_balance_formatted']:<15}")
    else:
        print(f"Error: {result}")
    
    return result


def cmd_categories(args, config):
    """List categories."""
    params = {}
    if args.type:
        params["search"] = f"type:{args.type}"
    
    result = api_request("GET", "categories", config, params=params)
    
    if "data" in result:
        categories = result["data"]
        if not categories:
            print("No categories found.")
            return result
            
        print(f"{'ID':<5} {'Name':<20} {'Type':<10}")
        print("-" * 35)
        for cat in categories:
            print(f"{cat['id']:<5} {cat['name']:<20} {cat['type']:<10}")
    else:
        print(f"Error: {result}")
    
    return result


def cmd_transactions(args, config):
    """List transactions."""
    params = {}
    if args.type:
        params["search"] = f"type:{args.type}"
    
    result = api_request("GET", "transactions", config, params=params)
    
    if "data" in result:
        txns = result["data"]
        if not txns:
            print("No transactions found.")
            return result
            
        print(f"{'ID':<5} {'Date':<12} {'Type':<8} {'Amount':<12} {'Description':<30}")
        print("-" * 70)
        for txn in txns:
            desc = (txn.get('description') or '')[:30]
            print(f"{txn['id']:<5} {txn['paid_at'][:10]:<12} {txn['type']:<8} {txn.get('amount_formatted', txn['amount']):<12} {desc:<30}")
    else:
        print(f"Error: {result}")
    
    return result


def cmd_items(args, config):
    """List items (products/services)."""
    result = api_request("GET", "items", config)
    
    if "data" in result:
        items = result["data"]
        if not items:
            print("No items found.")
            return result
            
        print(f"{'ID':<5} {'Name':<30} {'Price':<12}")
        print("-" * 50)
        for item in items:
            print(f"{item['id']:<5} {item['name']:<30} {item.get('sale_price_formatted', item.get('sale_price', 'N/A')):<12}")
    else:
        print(f"Error: {result}")
    
    return result


def cmd_income(args, config):
    """Create income transaction."""
    # Get category ID
    categories = api_request("GET", "categories", config, params={"search": f"name:{args.category}"})
    cat_id = None
    if "data" in categories and categories["data"]:
        cat_id = categories["data"][0]["id"]
    else:
        # Try getting all and finding by name
        categories = api_request("GET", "categories", config)
        if "data" in categories:
            for cat in categories["data"]:
                if cat["name"].lower() == args.category.lower() and cat["type"] in ["income", "other"]:
                    cat_id = cat["id"]
                    break
    
    if not cat_id:
        print(f"Error: Category '{args.category}' not found")
        return {"error": "Category not found"}
    
    # Get first account
    accounts = api_request("GET", "accounts", config)
    if "data" not in accounts or not accounts["data"]:
        print("Error: No accounts found")
        return {"error": "No accounts"}
    
    account_id = args.account or accounts["data"][0]["id"]
    
    # Count existing transactions for number
    txns = api_request("GET", "transactions", config)
    next_num = len(txns.get("data", [])) + 1
    
    data = {
        "type": "income",
        "number": f"INC-{next_num:04d}",
        "account_id": account_id,
        "category_id": cat_id,
        "amount": args.amount,
        "currency_code": "USD",
        "currency_rate": 1.0,
        "paid_at": args.date or "2026-02-07",
        "payment_method": "offline-payments.cash.1",
        "description": args.description or ""
    }
    
    result = api_request("POST", "transactions", config, data=data)
    
    if "data" in result:
        print(f"✓ Created income transaction #{result['data']['id']}")
        print(f"  Amount: ${args.amount}")
        print(f"  Category: {args.category}")
    else:
        print(f"Error creating transaction: {result}")
    
    return result


def cmd_expense(args, config):
    """Create expense transaction."""
    # Similar to income but type=expense
    categories = api_request("GET", "categories", config)
    cat_id = None
    if "data" in categories:
        for cat in categories["data"]:
            if cat["name"].lower() == args.category.lower() and cat["type"] in ["expense", "other"]:
                cat_id = cat["id"]
                break
    
    if not cat_id:
        print(f"Error: Category '{args.category}' not found")
        return {"error": "Category not found"}
    
    accounts = api_request("GET", "accounts", config)
    if "data" not in accounts or not accounts["data"]:
        print("Error: No accounts found")
        return {"error": "No accounts"}
    
    account_id = args.account or accounts["data"][0]["id"]
    
    txns = api_request("GET", "transactions", config)
    next_num = len(txns.get("data", [])) + 1
    
    data = {
        "type": "expense",
        "number": f"EXP-{next_num:04d}",
        "account_id": account_id,
        "category_id": cat_id,
        "amount": args.amount,
        "currency_code": "USD",
        "currency_rate": 1.0,
        "paid_at": args.date or "2026-02-07",
        "payment_method": "offline-payments.cash.1",
        "description": args.description or ""
    }
    
    result = api_request("POST", "transactions", config, data=data)
    
    if "data" in result:
        print(f"✓ Created expense transaction #{result['data']['id']}")
        print(f"  Amount: ${args.amount}")
        print(f"  Category: {args.category}")
    else:
        print(f"Error creating transaction: {result}")
    
    return result


def cmd_item(args, config):
    """Create an item (product/service)."""
    data = {
        "name": args.name,
        "sale_price": args.price,
        "purchase_price": args.cost or 0,
        "category_id": 5,  # General category
        "enabled": True
    }
    
    result = api_request("POST", "items", config, data=data)
    
    if "data" in result:
        print(f"✓ Created item #{result['data']['id']}: {args.name}")
        print(f"  Sale price: ${args.price}")
    else:
        print(f"Error creating item: {result}")
    
    return result


def main():
    parser = argparse.ArgumentParser(description="Akaunting CLI")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # ping
    subparsers.add_parser("ping", help="Test API connection")
    
    # accounts
    subparsers.add_parser("accounts", help="List accounts")
    
    # categories
    cat_parser = subparsers.add_parser("categories", help="List categories")
    cat_parser.add_argument("--type", choices=["income", "expense", "item", "other"])
    
    # transactions
    txn_parser = subparsers.add_parser("transactions", help="List transactions")
    txn_parser.add_argument("--type", choices=["income", "expense"])
    
    # items
    subparsers.add_parser("items", help="List items")
    
    # income
    inc_parser = subparsers.add_parser("income", help="Create income transaction")
    inc_parser.add_argument("--amount", type=float, required=True)
    inc_parser.add_argument("--category", default="Sales")
    inc_parser.add_argument("--description", default="")
    inc_parser.add_argument("--date", help="YYYY-MM-DD format")
    inc_parser.add_argument("--account", type=int, help="Account ID")
    
    # expense
    exp_parser = subparsers.add_parser("expense", help="Create expense transaction")
    exp_parser.add_argument("--amount", type=float, required=True)
    exp_parser.add_argument("--category", default="Other")
    exp_parser.add_argument("--description", default="")
    exp_parser.add_argument("--date", help="YYYY-MM-DD format")
    exp_parser.add_argument("--account", type=int, help="Account ID")
    
    # item
    item_parser = subparsers.add_parser("item", help="Create item")
    item_parser.add_argument("--name", required=True)
    item_parser.add_argument("--price", type=float, required=True)
    item_parser.add_argument("--cost", type=float, help="Purchase cost")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    config = load_config()
    
    if not all([config.get("url"), config.get("email"), config.get("password")]):
        print("Error: Missing configuration. Set AKAUNTING_URL, AKAUNTING_EMAIL, AKAUNTING_PASSWORD")
        print("       Or create ~/.config/akaunting/config.json")
        sys.exit(1)
    
    commands = {
        "ping": cmd_ping,
        "accounts": cmd_accounts,
        "categories": cmd_categories,
        "transactions": cmd_transactions,
        "items": cmd_items,
        "income": cmd_income,
        "expense": cmd_expense,
        "item": cmd_item,
    }
    
    result = commands[args.command](args, config)
    
    if args.json:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/fix_event_listener.py

```python
#!/usr/bin/env python3
"""
Fix Akaunting's broken event listener auto-discovery.

Akaunting's OfflinePayments module uses Laravel's event auto-discovery,
but it doesn't work properly. This script manually registers the listener.

Run after fresh Akaunting install or if you get "payment method is invalid" errors.
"""

import subprocess
import sys

CONTAINER_NAME = "akaunting"
EVENT_FILE = "/var/www/html/app/Providers/Event.php"

LISTENER_ENTRY = """        'App\\Events\\Module\\PaymentMethodShowing' => [
            'Modules\\OfflinePayments\\Listeners\\ShowAsPaymentMethod',
        ],"""

def run_docker(cmd: str) -> tuple[int, str]:
    """Run command in Docker container."""
    result = subprocess.run(
        ["docker", "exec", CONTAINER_NAME, "bash", "-c", cmd],
        capture_output=True,
        text=True
    )
    return result.returncode, result.stdout + result.stderr

def check_container():
    """Verify Akaunting container is running."""
    code, output = run_docker("echo ok")
    if code != 0:
        print(f"❌ Container '{CONTAINER_NAME}' not running or accessible")
        print(f"   Start with: docker compose up -d")
        sys.exit(1)
    print(f"✓ Container '{CONTAINER_NAME}' is running")

def check_already_fixed():
    """Check if fix was already applied."""
    code, output = run_docker(f"grep -q 'PaymentMethodShowing' {EVENT_FILE}")
    return code == 0

def apply_fix():
    """Apply the event listener fix."""
    # Create the sed command to insert after "$listen = ["
    sed_cmd = f"""sed -i "/protected \\$listen = \\[/a\\{LISTENER_ENTRY.replace(chr(10), chr(92) + 'n')}" {EVENT_FILE}"""
    
    # Simpler approach: use PHP to patch the file
    php_patch = f'''
$file = "{EVENT_FILE}";
$content = file_get_contents($file);

$listener = "        'App\\\\Events\\\\Module\\\\PaymentMethodShowing' => [
            'Modules\\\\OfflinePayments\\\\Listeners\\\\ShowAsPaymentMethod',
        ],";

// Insert after protected $listen = [
$content = preg_replace(
    '/(protected \\$listen = \\[)/',
    "$1\\n" . $listener,
    $content
);

file_put_contents($file, $content);
echo "Patched!";
'''
    
    code, output = run_docker(f"php -r '{php_patch}'")
    if code != 0 or "Patched!" not in output:
        print(f"❌ Failed to apply fix")
        print(f"   Error: {output}")
        return False
    return True

def clear_caches():
    """Clear Laravel caches."""
    commands = [
        "php artisan event:clear",
        "php artisan cache:clear",
        "php artisan config:clear"
    ]
    for cmd in commands:
        code, output = run_docker(f"cd /var/www/html && {cmd}")
        if code != 0:
            print(f"   Warning: {cmd} failed")

def main():
    print("Akaunting Event Listener Fix")
    print("=" * 40)
    
    check_container()
    
    if check_already_fixed():
        print("✓ Fix already applied")
        return
    
    print("Applying fix...")
    if apply_fix():
        print("✓ Event listener registered")
        
        print("Clearing caches...")
        clear_caches()
        print("✓ Caches cleared")
        
        print("\n✅ Fix complete! Transactions should work now.")
    else:
        print("\n❌ Fix failed. Apply manually:")
        print(f"   Edit {EVENT_FILE}")
        print("   Add to $listen array:")
        print(LISTENER_ENTRY)

if __name__ == "__main__":
    main()
```

