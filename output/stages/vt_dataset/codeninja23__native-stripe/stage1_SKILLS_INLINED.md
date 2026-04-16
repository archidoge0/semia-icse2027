---
name: stripe
description: "Query and manage Stripe data via the Stripe API. Use when you need to list charges, customers, invoices, subscriptions, payment intents, refunds, products, or prices. Supports filtering, pagination, and creating/updating customers and refunds. Calls api.stripe.com directly with no third-party proxy."
metadata:
  openclaw:
    requires:
      env:
        - STRIPE_SECRET_KEY
      bins:
        - python3
    primaryEnv: STRIPE_SECRET_KEY
    files:
      - "scripts/*"
---

# Stripe

Interact with your Stripe account directly via the Stripe API (`api.stripe.com`).

## Setup (one-time)

1. Get your secret key from https://dashboard.stripe.com/apikeys
2. Set environment variable:
   ```
   STRIPE_SECRET_KEY=sk_live_...
   ```
   Use `sk_test_...` for test mode.

## Queries

### List recent charges
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py charges --limit 10
```

### List customers
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py customers --limit 20
```

### Search customers by email
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py customers --email user@example.com
```

### List subscriptions
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py subscriptions --limit 20
```

### List active subscriptions
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py subscriptions --status active --limit 20
```

### List invoices
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py invoices --limit 20
```

### List payment intents
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py payment_intents --limit 20
```

### List products
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py products --limit 20
```

### List prices
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py prices --limit 20
```

### List refunds
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py refunds --limit 20
```

### Get a specific object
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py get charges ch_abc123
python3 /mnt/skills/user/stripe/scripts/stripe_query.py get customers cus_abc123
python3 /mnt/skills/user/stripe/scripts/stripe_query.py get subscriptions sub_abc123
```

### Create a refund
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py create refunds --charge ch_abc123
python3 /mnt/skills/user/stripe/scripts/stripe_query.py create refunds --charge ch_abc123 --amount 1000
```

### Update a customer
```bash
python3 /mnt/skills/user/stripe/scripts/stripe_query.py update customers cus_abc123 --email new@example.com --name "New Name"
```

## Output
Formatted table for lists, JSON for single objects. Use `--json` flag for raw JSON on any command.

## Resources
- charges, customers, invoices, subscriptions, payment_intents, refunds, products, prices, balance_transactions

## [Additional Markdown]

### README.md

# stripe

A OpenClaw skill for querying and managing your Stripe account — directly via `api.stripe.com`, no third-party proxy.

## What it does

Ask OpenClaw things like:

> "Show me the last 10 charges"  
> "Find the customer with email john@acme.com"  
> "List all active subscriptions"  
> "Refund charge ch_abc123"  
> "Update customer cus_abc123's email"

## Setup

**1. Get your Stripe secret key**

Go to [dashboard.stripe.com/apikeys](https://dashboard.stripe.com/apikeys) and copy your secret key.

- `sk_test_...` for test mode
- `sk_live_...` for production

**2. Set the environment variable**

```bash
export STRIPE_SECRET_KEY=sk_live_...
```

## Supported resources

| Resource | List | Get | Create | Update |
|---|---|---|---|---|
| charges | ✅ | ✅ | | |
| customers | ✅ | ✅ | | ✅ |
| invoices | ✅ | ✅ | | |
| subscriptions | ✅ | ✅ | | |
| payment_intents | ✅ | ✅ | | |
| refunds | ✅ | ✅ | ✅ | |
| products | ✅ | ✅ | | |
| prices | ✅ | ✅ | | |
| balance_transactions | ✅ | ✅ | | |

## Usage

### List resources

```bash
python3 scripts/stripe_query.py charges --limit 10
python3 scripts/stripe_query.py customers --limit 20
python3 scripts/stripe_query.py subscriptions --status active
python3 scripts/stripe_query.py invoices
python3 scripts/stripe_query.py payment_intents
python3 scripts/stripe_query.py products
python3 scripts/stripe_query.py prices
python3 scripts/stripe_query.py refunds
python3 scripts/stripe_query.py balance_transactions
```

**Filters**

```bash
--limit N          # number of results (default: 20)
--email EMAIL      # filter customers by email
--status STATUS    # filter by status (e.g. active, canceled, paid)
--customer ID      # filter by customer ID
--json             # output raw JSON instead of table
```

### Get a specific object

```bash
python3 scripts/stripe_query.py get charges ch_abc123
python3 scripts/stripe_query.py get customers cus_abc123
python3 scripts/stripe_query.py get subscriptions sub_abc123
```

### Create a refund

```bash
# Full refund
python3 scripts/stripe_query.py create refunds --charge ch_abc123

# Partial refund (amount in cents)
python3 scripts/stripe_query.py create refunds --charge ch_abc123 --amount 1000
```

### Update a customer

```bash
python3 scripts/stripe_query.py update customers cus_abc123 --email new@example.com
python3 scripts/stripe_query.py update customers cus_abc123 --name "Jane Doe"
```

## Requirements

- Python 3 (stdlib only, no pip installs)
- `STRIPE_SECRET_KEY` environment variable

## How it works

All requests go directly to `https://api.stripe.com/v1` using your secret key as a Bearer token. No intermediary services, no OAuth flow, no additional dependencies.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "codeninja23",
  "slug": "native-stripe",
  "displayName": "Native Stripe",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771928297259,
    "commit": "https://github.com/openclaw/skills/commit/de492c2cd6c5aa6bc004df8ac18bb422cb080b9d"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771793083375,
      "commit": "https://github.com/openclaw/skills/commit/18b2de670c21113b7a4a2d6c0021361eb88b1a01"
    }
  ]
}
```

### scripts/stripe_query.py

```python
#!/usr/bin/env python3
"""
Stripe query script - calls api.stripe.com directly.
No third-party proxy or SDK dependency.
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request

BASE_URL = "https://api.stripe.com/v1"

# Fields to show in table output per resource
TABLE_FIELDS = {
    "charges": ["id", "amount", "currency", "status", "description", "created"],
    "customers": ["id", "email", "name", "created", "currency"],
    "invoices": ["id", "customer", "amount_due", "currency", "status", "created"],
    "subscriptions": ["id", "customer", "status", "current_period_end", "created"],
    "payment_intents": ["id", "amount", "currency", "status", "created"],
    "refunds": ["id", "charge", "amount", "currency", "status", "created"],
    "products": ["id", "name", "active", "created"],
    "prices": ["id", "product", "unit_amount", "currency", "type", "active"],
    "balance_transactions": ["id", "amount", "currency", "type", "status", "created"],
}


def get_api_key():
    key = os.environ.get("STRIPE_SECRET_KEY")
    if not key:
        print("Error: STRIPE_SECRET_KEY env var not set", file=sys.stderr)
        print("Get your key at https://dashboard.stripe.com/apikeys", file=sys.stderr)
        sys.exit(1)
    return key


def stripe_request(method, path, params=None, data=None):
    api_key = get_api_key()
    url = f"{BASE_URL}/{path}"

    if params:
        url += "?" + urllib.parse.urlencode(params)

    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )

    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        error = json.loads(e.read())
        msg = error.get("error", {}).get("message", str(error))
        print(f"Stripe API error {e.code}: {msg}", file=sys.stderr)
        sys.exit(1)


def format_value(key, value):
    if value is None:
        return ""
    # Convert cents to dollars for amount fields
    if key in ("amount", "amount_due", "unit_amount") and isinstance(value, int):
        return f"{value / 100:.2f}"
    # Convert unix timestamps
    if key in ("created", "current_period_end") and isinstance(value, int):
        import datetime
        return datetime.datetime.utcfromtimestamp(value).strftime("%Y-%m-%d")
    return str(value)


def print_table(items, resource):
    if not items:
        print("No results.")
        return

    fields = TABLE_FIELDS.get(resource, list(items[0].keys())[:6])
    rows = [[format_value(f, item.get(f, "")) for f in fields] for item in items]
    widths = [max(len(f), max((len(r[i]) for r in rows), default=0)) for i, f in enumerate(fields)]

    sep = "+-" + "-+-".join("-" * w for w in widths) + "-+"
    header = "| " + " | ".join(f.ljust(widths[i]) for i, f in enumerate(fields)) + " |"
    print(sep)
    print(header)
    print(sep)
    for row in rows:
        print("| " + " | ".join(v.ljust(widths[i]) for i, v in enumerate(row)) + " |")
    print(sep)
    print(f"\n{len(items)} results")


def cmd_list(args):
    params = {"limit": args.limit}
    if args.email:
        params["email"] = args.email
    if args.status:
        params["status"] = args.status
    if args.customer:
        params["customer"] = args.customer

    result = stripe_request("GET", args.resource, params=params)
    items = result.get("data", [])

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_table(items, args.resource)
        if result.get("has_more"):
            print(f"More results available. Use --limit to increase or paginate with --starting_after {items[-1]['id']}")


def cmd_get(args):
    result = stripe_request("GET", f"{args.resource}/{args.id}")
    print(json.dumps(result, indent=2))


def cmd_create(args):
    data = {}
    if args.resource == "refunds":
        if args.charge:
            data["charge"] = args.charge
        if args.amount:
            data["amount"] = args.amount
    result = stripe_request("POST", args.resource, data=data)
    print(json.dumps(result, indent=2))


def cmd_update(args):
    data = {}
    if args.email:
        data["email"] = args.email
    if args.name:
        data["name"] = args.name
    if not data:
        print("Error: no fields to update", file=sys.stderr)
        sys.exit(1)
    result = stripe_request("POST", f"{args.resource}/{args.id}", data=data)
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description="Query Stripe via REST API")
    sub = parser.add_subparsers(dest="command")

    # list
    list_p = sub.add_parser("charges"); list_p.set_defaults(command="list", resource="charges")
    for r in ["customers", "invoices", "subscriptions", "payment_intents", "refunds", "products", "prices", "balance_transactions"]:
        p = sub.add_parser(r); p.set_defaults(command="list", resource=r)

    # Shared list args — add to all list parsers
    for p in [sub._name_parser_map[r] for r in TABLE_FIELDS]:
        p.add_argument("--limit", type=int, default=20)
        p.add_argument("--email", help="Filter by email (customers)")
        p.add_argument("--status", help="Filter by status")
        p.add_argument("--customer", help="Filter by customer ID")
        p.add_argument("--json", action="store_true")

    # get
    get_p = sub.add_parser("get")
    get_p.set_defaults(command="get")
    get_p.add_argument("resource")
    get_p.add_argument("id")

    # create
    create_p = sub.add_parser("create")
    create_p.set_defaults(command="create")
    create_p.add_argument("resource")
    create_p.add_argument("--charge")
    create_p.add_argument("--amount", type=int)

    # update
    update_p = sub.add_parser("update")
    update_p.set_defaults(command="update")
    update_p.add_argument("resource")
    update_p.add_argument("id")
    update_p.add_argument("--email")
    update_p.add_argument("--name")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "list":
        cmd_list(args)
    elif args.command == "get":
        cmd_get(args)
    elif args.command == "create":
        cmd_create(args)
    elif args.command == "update":
        cmd_update(args)


if __name__ == "__main__":
    main()
```

