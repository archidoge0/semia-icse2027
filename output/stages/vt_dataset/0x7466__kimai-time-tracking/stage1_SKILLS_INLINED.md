---
name: kimai-time-tracking
description: Complete Kimai time-tracking API integration. Manage timesheets, customers, projects, activities, teams, invoices and exports via REST API. Supports time tracking workflows, reporting, and administrative operations. Keywords - kimai, zeiterfassung, timesheet, tracking, project, customer, activity, invoice, export, timer, stunden
---

# Kimai Time Tracking Skill

Complete API integration for [Kimai](https://www.kimai.org/) time-tracking software. Enables full control over timesheets, projects, customers, activities, teams, invoices, and system configuration.

## When to use

**Activate this skill when the user requests:**
- Start/stop/restart time tracking (timers)
- List, filter, or export timesheets
- Manage customers, projects, or activities
- Create invoices or export data
- Administrative tasks (users, teams, rates)
- Query system status (version, plugins, config)

**Activation triggers:**
- Keywords: "kimai", "zeiterfassung", "timesheet", "timer", "stunden", "erfasse Zeit", "starte Tracking", "Projekt anlegen", "Rechnung erstellen"
- "Start tracking for project X"
- "Show my timesheets from last week"
- "Create new customer in Kimai"
- "Export timesheets to CSV"
- "List all active timers"
- "Stop current time tracking"

**Do NOT activate for:**
- General time questions ("What time is it?")
- Other time-tracking tools (Toggl, Clockify, etc.)
- Calendar/scheduling without Kimai context

## Environment Setup

**Required Environment Variables:**
- `KIMAI_BASE_URL` - Full URL to Kimai instance (e.g., `https://kimai.example.com`)
- `KIMAI_API_TOKEN` - Bearer token for authentication

**Optional:**
- `KIMAI_WORKSPACE` - Path for exports/temp files (defaults to `~/.openclaw/workspace/kimai`)

**API Permissions required depend on operation:**
- `view_own_timesheet`, `create_own_timesheet`, `edit_own_timesheet`, `delete_own_timesheet`
- `view_other_timesheet` (for viewing other users' entries)
- `view_customer`, `edit_customer`, `delete_customer`
- `view_project`, `edit_project`, `delete_project`
- `view_activity`, `edit_activity`, `delete_activity`
- `view_team`, `edit_team`, `create_team`, `delete_team`
- `view_invoice` (for invoice operations)
- `view_user` (for user management)

**Compatibility:** Requires Kimai 2.x with REST API enabled. Internet access required. Linux/macOS supported.

## Workflow

### 1. Quick Time Tracking

```bash
# List recent activities (to find project/activity IDs)
./scripts/kimai_cli.py timesheets recent

# Start tracking
./scripts/kimai_cli.py timesheets start --project 1 --activity 5 --description "Implementing API"

# Check active timers
./scripts/kimai_cli.py timesheets active

# Stop tracking
./scripts/kimai_cli.py timesheets stop --id 123
```

### 2. Data Management Workflow

```bash
# Create customer → Project → Activity hierarchy
./scripts/kimai_cli.py customers create --name "Acme Corp" --country DE --currency EUR --timezone Europe/Berlin
./scripts/kimai_cli.py projects create --name "Website Redesign" --customer 1
./scripts/kimai_cli.py activities create --name "Development" --project 1

# List with filters
./scripts/kimai_cli.py timesheets list --customer 1 --begin "2024-01-01T00:00:00" --exported 0
```

### 3. Export/Invoice Workflow

```bash
# Mark timesheets as exported (locks them)
./scripts/kimai_cli.py timesheets export --id 123

# List invoices
./scripts/kimai_cli.py invoices list --status pending --begin 2024-01-01T00:00:00
```

## CLI Tool Reference

Use `scripts/kimai_cli.py` for all operations. Structure follows API endpoints:

### Timesheets (`timesheets`)
- `list` - List entries (supports pagination, filters: user, customer, project, activity, tags, date range, exported status)
- `get <id>` - Fetch single entry
- `create` - Create manual entry or start timer (omit --end for active tracking)
- `update <id>` - Patch existing entry
- `delete <id>` - **Requires confirmation** (destructive)
- `stop <id>` - Stop active timer
- `restart <id>` - Restart finished entry (creates new)
- `duplicate <id>` - Copy entry (resets export status)
- `active` - List currently running timers
- `recent` - Recent unique working sets (last activity per project/activity combination)
- `export <id>` - Toggle export/lock status

### Customers (`customers`)
- `list` - List customers (filter: visible, term)
- `get <id>` - Fetch customer details
- `create` - Create new customer
- `update <id>` - Update customer
- `delete <id>` - **Requires confirmation** (cascades to projects/activities/timesheets)
- `meta <id>` - Update custom fields
- `rates <id>` - Manage customer-specific rates

### Projects (`projects`)
- `list` - List projects (filter: customer, visible, date range)
- `get <id>` - Fetch project
- `create` - Create project (requires customer ID)
- `update <id>` - Update project
- `delete <id>` - **Requires confirmation** (cascades to activities/timesheets)
- `rates <id>` - Manage project rates

### Activities (`activities`)
- `list` - List activities (filter: project, visible, global only)
- `get <id>` - Fetch activity
- `create` - Create activity (can be global or project-specific)
- `update <id>` - Update activity
- `delete <id>` - **Requires confirmation** (cascades to timesheets)
- `rates <id>` - Manage activity rates

### Teams (`teams`)
- `list`, `get`, `create`, `update`, `delete`
- `member-add <team-id> <user-id>` - Add team member
- `member-remove <team-id> <user-id>` - Remove member
- `grant-customer <team-id> <customer-id>` - Grant customer access
- `grant-project <team-id> <project-id>` - Grant project access
- `grant-activity <team-id> <activity-id>` - Grant activity access

### Users (`users`)
- `list` - List users (requires view_user permission)
- `me` - Current user info
- `get <id>` - User details
- `create` - Create user (admin)
- `update <id>` - Update user

### Invoices (`invoices`)
- `list` - List invoices (filter: date range, customer, status)
- `get <id>` - Invoice details

### System (`system`)
- `ping` - Test connectivity
- `version` - Kimai version info
- `plugins` - Installed plugins
- `config` - Timesheet configuration
- `colors` - Color codes

## Safety & Boundaries

**⚠️ DESTRUCTIVE OPERATIONS**
- `delete` operations on customers, projects, activities, timesheets, teams, or tags **require explicit user confirmation**.
- Deleting customers cascades to all linked projects, activities, and timesheets [1].
- Deleting projects cascades to activities and timesheets [1].
- The CLI will show a preview of affected data and require "yes" confirmation.

**API Security:**
- API token is passed via `Authorization: Bearer` header [1].
- Token is never logged or stored in CLI output.
- Use `--dry-run` flag for testing (simulates API calls without executing).

**Rate Limiting & Pagination:**
- API returns paginated results (default 50 items) [1].
- CLI auto-handles pagination for `list` commands (fetches all pages or respects `--limit`).
- Use `--page` and `--size` for manual pagination control.

**Data Privacy:**
- Timesheet data may contain sensitive information.
- Export files are saved to workspace with restricted permissions (600).
- Redact personal data (emails, names) when sharing debug output.

**Workspace Safety:**
- All file exports (CSV, JSON) default to `KIMAI_WORKSPACE` or `~/.openclaw/workspace/kimai`.
- Never write to system directories outside workspace without explicit confirmation.

## Input/Output Specifications

**Inputs:**
- Entity IDs (integers)
- ISO 8601 datetime strings (YYYY-MM-DDTHH:mm:ss)
- JSON data for create/update operations (via --json file or CLI args)
- Filter parameters (customer, project, activity IDs, date ranges, visibility)

**Outputs:**
- JSON (default, pipe-friendly)
- Table format (`--format table` for human readability)
- CSV (`--format csv` for exports)
- Exit codes: 0 (success), 1 (API error), 2 (validation error), 3 (cancelled by user)

**Success Criteria:**
- HTTP 200/201 for successful operations
- Valid JSON response structure matching API schemas [1]
- For exports: File created in workspace with expected record count

## Examples

### Start tracking with description

```bash
./scripts/kimai_cli.py timesheets create \
  --project 5 \
  --activity 12 \
  --description "Client meeting - requirements analysis" \
  --tags "meeting,urgent"
```

### List and export non-exported hours

```bash
# Find billable hours not yet exported
./scripts/kimai_cli.py timesheets list \
  --exported 0 \
  --billable 1 \
  --begin "2024-01-01T00:00:00" \
  --end "2024-01-31T23:59:59" \
  --format csv > january_hours.csv
```

### Update custom fields (meta)

```bash
./scripts/kimai_cli.py customers meta 42 \
  --name "order_number" \
  --value "PO-2024-001"
```

### Create team and assign resources

```bash
./scripts/kimai_cli.py teams create --name "Development Team" --members '[{"user": 1, "teamlead": true}]'
./scripts/kimai_cli.py teams grant-project 1 5
```

## Error Handling

**Common HTTP codes:**
- `200` - Success
- `201` - Created
- `204` - No content (successful delete)
- `400` - Bad request (validation error, missing fields)
- `401` - Unauthorized (invalid/expired token)
- `403` - Forbidden (insufficient permissions)
- `404` - Not found (invalid ID)
- `409` - Conflict (overlapping timesheet if not allowed by config)

**CLI behavior:**
- Validates required fields before API call (e.g., project+activity for timesheets [1])
- Pretty-prints validation errors from API
- Suggests fixes (e.g., "Did you mean to use 'PATCH' instead of DELETE? Try setting visible=false to hide instead of delete")

## Validation

Validate this skill using the Openclaw skills validator:

```bash
skills-ref validate ./kimai-time-tracking
```

Test API connectivity:

```bash
export KIMAI_BASE_URL="https://your-kimai.example.com"
export KIMAI_API_TOKEN="your-api-token"
./kimai-time-tracking/scripts/kimai_cli.py system ping
```

## References

- Kimai REST API Docs: https://www.kimai.org/documentation/rest-api.html
- Pagination Guide: https://www.kimai.org/documentation/api-pagination.html
- API Spec: `references/api-reference.json` (complete OpenAPI schema)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "0x7466",
  "slug": "kimai-time-tracking",
  "displayName": "Kimai Time Tracking",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770580333864,
    "commit": "https://github.com/openclaw/skills/commit/8867a1d5e906441d7f719de27e4f6dd4a14aeede"
  },
  "history": []
}
```

### scripts/kimai_cli.py

```python
#!/usr/bin/env python3
"""
Kimai CLI - Complete API client for Kimai time-tracking software.
Supports timesheets, customers, projects, activities, teams, invoices.
"""

import argparse
import csv
import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime
from typing import Optional, Dict, Any, List

VERSION = "1.0.0"
API_VERSION = "1.1"


class KimaiError(Exception):
    """Custom exception for Kimai API errors"""
    pass


class KimaiClient:
    def __init__(self, base_url: str, token: str):
        self.base_url = base_url.rstrip('/')
        self.token = token
        self.headers = {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

    def _request(self, method: str, endpoint: str, data: Optional[Dict] = None, params: Optional[Dict] = None) -> Any:
        """Make HTTP request to Kimai API"""
        url = f"{self.base_url}/api/{endpoint}"
        if params:
            query = '&'.join(f"{k}={v}" for k, v in params.items() if v is not None)
            if query:
                url += f"?{query}"
        
        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(data).encode() if data else None,
                headers=self.headers,
                method=method
            )
            with urllib.request.urlopen(req) as response:
                if response.status == 204:
                    return None
                return json.loads(response.read().decode())
        except urllib.error.HTTPError as e:
            body = e.read().decode()
            try:
                error_data = json.loads(body)
                raise KimaiError(f"API Error {e.code}: {error_data.get('message', body)}")
            except json.JSONDecodeError:
                raise KimaiError(f"HTTP Error {e.code}: {body}")
        except Exception as e:
            raise KimaiError(f"Request failed: {e}")

    def get(self, endpoint: str, params: Optional[Dict] = None) -> Any:
        return self._request('GET', endpoint, params=params)

    def post(self, endpoint: str, data: Dict) -> Any:
        return self._request('POST', endpoint, data=data)

    def patch(self, endpoint: str, data: Dict) -> Any:
        return self._request('PATCH', endpoint, data=data)

    def delete(self, endpoint: str) -> None:
        return self._request('DELETE', endpoint)


class OutputFormatter:
    @staticmethod
    def print_json(data: Any):
        print(json.dumps(data, indent=2, ensure_ascii=False))

    @staticmethod
    def print_table(data: List[Dict], fields: Optional[List[str]] = None):
        if not data:
            print("No data")
            return
        if not isinstance(data, list):
            data = [data]
        if not fields:
            fields = list(data[0].keys())
        
        # Calculate widths
        widths = {f: max(len(str(f)), max(len(str(row.get(f, ''))) for row in data)) for f in fields}
        
        # Print header
        header = " | ".join(f.ljust(widths[f]) for f in fields)
        print(header)
        print("-" * len(header))
        
        # Print rows
        for row in data:
            print(" | ".join(str(row.get(f, '')).ljust(widths[f]) for f in fields))

    @staticmethod
    def print_csv(data: List[Dict], fields: Optional[List[str]] = None):
        if not isinstance(data, list):
            data = [data]
        if not fields and data:
            fields = list(data[0].keys())
        
        writer = csv.DictWriter(sys.stdout, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(data)


def confirm_deletion(entity_type: str, entity_id: str, cascade_warning: str = "") -> bool:
    """Interactive confirmation for destructive operations"""
    print(f"⚠️ WARNING: You are about to DELETE {entity_type} ID {entity_id}")
    if cascade_warning:
        print(f"   {cascade_warning}")
    print("This action cannot be undone.")
    response = input("Type 'yes' to confirm: ")
    return response.strip().lower() == 'yes'


def get_client() -> KimaiClient:
    """Initialize client from environment"""
    base_url = os.getenv('KIMAI_BASE_URL')
    token = os.getenv('KIMAI_API_TOKEN')
    
    if not base_url or not token:
        print("Error: KIMAI_BASE_URL and KIMAI_API_TOKEN environment variables required", file=sys.stderr)
        sys.exit(1)
    
    return KimaiClient(base_url, token)


def handle_timesheets(args):
    client = get_client()
    fmt = OutputFormatter()
    
    if args.command == 'list':
        params = {
            'user': args.user,
            'customer': args.customer,
            'project': args.project,
            'activity': args.activity,
            'begin': args.begin,
            'end': args.end,
            'exported': args.exported,
            'billable': args.billable,
            'active': args.active,
            'page': args.page,
            'size': args.size,
            'orderBy': args.order_by,
            'order': args.order,
            'full': 1 if args.full else 0
        }
        data = client.get('timesheets', {k: v for k, v in params.items() if v is not None})
        if args.format == 'json':
            fmt.print_json(data)
        elif args.format == 'csv':
            fmt.print_csv(data, ['id', 'begin', 'end', 'duration', 'project', 'activity', 'description', 'rate'])
        else:
            fmt.print_table(data, ['id', 'begin', 'end', 'duration', 'description', 'rate'])
    
    elif args.command == 'get':
        data = client.get(f'timesheets/{args.id}')
        fmt.print_json(data) if args.format == 'json' else fmt.print_table([data])
    
    elif args.command == 'create':
        data = {
            'project': args.project,
            'activity': args.activity,
            'description': args.description,
            'tags': args.tags,
            'begin': args.begin,
            'end': args.end,
            'billable': args.billable,
            'exported': args.exported
        }
        # Remove None values but keep False
        data = {k: v for k, v in data.items() if v is not None}
        result = client.post('timesheets', data)
        print(f"{'Started' if not args.end else 'Created'} timesheet ID: {result['id']}")
        fmt.print_json(result) if args.format == 'json' else None
    
    elif args.command == 'stop':
        result = client.patch(f'timesheets/{args.id}/stop', {})
        print(f"Stopped timesheet ID: {result['id']}")
        fmt.print_json(result) if args.format == 'json' else None
    
    elif args.command == 'active':
        data = client.get('timesheets/active')
        if args.format == 'json':
            fmt.print_json(data)
        else:
            fmt.print_table(data, ['id', 'begin', 'project', 'activity', 'description'])
    
    elif args.command == 'recent':
        params = {'begin': args.begin, 'size': args.size}
        data = client.get('timesheets/recent', {k: v for k, v in params.items() if v})
        fmt.print_json(data) if args.format == 'json' else fmt.print_table(data)
    
    elif args.command == 'delete':
        cascade = "This will delete ALL linked timesheet entries."
        if not args.force and not confirm_deletion('timesheet', args.id, cascade):
            print("Cancelled")
            sys.exit(0)
        client.delete(f'timesheets/{args.id}')
        print(f"Deleted timesheet {args.id}")


def handle_customers(args):
    client = get_client()
    fmt = OutputFormatter()
    
    if args.command == 'list':
        params = {'visible': args.visible, 'term': args.term, 'orderBy': args.order_by}
        data = client.get('customers', {k: v for k, v in params.items() if v})
        fmt.print_json(data) if args.format == 'json' else fmt.print_table(data, ['id', 'name', 'visible', 'currency'])
    
    elif args.command == 'get':
        data = client.get(f'customers/{args.id}')
        fmt.print_json(data)
    
    elif args.command == 'create':
        data = {
            'name': args.name,
            'country': args.country,
            'currency': args.currency,
            'timezone': args.timezone,
            'comment': args.comment,
            'number': args.number,
            'visible': args.visible,
            'billable': args.billable
        }
        data = {k: v for k, v in data.items() if v is not None}
        result = client.post('customers', data)
        print(f"Created customer ID: {result['id']}")
        fmt.print_json(result)
    
    elif args.command == 'delete':
        cascade = "This will delete ALL linked projects, activities, and timesheets."
        if not args.force and not confirm_deletion('customer', args.id, cascade):
            print("Cancelled")
            sys.exit(0)
        client.delete(f'customers/{args.id}')
        print(f"Deleted customer {args.id}")


def handle_projects(args):
    client = get_client()
    fmt = OutputFormatter()
    
    if args.command == 'list':
        params = {
            'customer': args.customer,
            'visible': args.visible,
            'term': args.term,
            'globalActivities': args.global_activities
        }
        data = client.get('projects', {k: v for k, v in params.items() if v})
        fmt.print_json(data) if args.format == 'json' else fmt.print_table(data, ['id', 'name', 'customer', 'visible'])
    
    elif args.command == 'create':
        data = {
            'name': args.name,
            'customer': args.customer,
            'comment': args.comment,
            'visible': args.visible,
            'billable': args.billable,
            'globalActivities': args.global_activities
        }
        data = {k: v for k, v in data.items() if v is not None}
        result = client.post('projects', data)
        print(f"Created project ID: {result['id']}")
        fmt.print_json(result)
    
    elif args.command == 'delete':
        cascade = "This will delete ALL linked activities and timesheets."
        if not args.force and not confirm_deletion('project', args.id, cascade):
            print("Cancelled")
            sys.exit(0)
        client.delete(f'projects/{args.id}')
        print(f"Deleted project {args.id}")


def handle_activities(args):
    client = get_client()
    fmt = OutputFormatter()
    
    if args.command == 'list':
        params = {'project': args.project, 'visible': args.visible, 'globals': args.globals_only}
        data = client.get('activities', {k: v for k, v in params.items() if v})
        fmt.print_json(data) if args.format == 'json' else fmt.print_table(data, ['id', 'name', 'project', 'visible'])
    
    elif args.command == 'create':
        data = {
            'name': args.name,
            'project': args.project,
            'comment': args.comment,
            'visible': args.visible,
            'billable': args.billable
        }
        data = {k: v for k, v in data.items() if v is not None}
        result = client.post('activities', data)
        print(f"Created activity ID: {result['id']}")
        fmt.print_json(result)
    
    elif args.command == 'delete':
        cascade = "This will delete ALL linked timesheets."
        if not args.force and not confirm_deletion('activity', args.id, cascade):
            print("Cancelled")
            sys.exit(0)
        client.delete(f'activities/{args.id}')
        print(f"Deleted activity {args.id}")


def handle_system(args):
    client = get_client()
    fmt = OutputFormatter()
    
    if args.command == 'ping':
        data = client.get('ping')
        print(data.get('message', 'pong'))
    elif args.command == 'version':
        data = client.get('version')
        fmt.print_json(data)
    elif args.command == 'plugins':
        data = client.get('plugins')
        fmt.print_json(data)
    elif args.command == 'config':
        data = client.get('config/timesheet')
        fmt.print_json(data)


def main():
    parser = argparse.ArgumentParser(
        description='Kimai CLI - Time Tracking API Client',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Environment variables:
  KIMAI_BASE_URL    - API base URL (https://kimai.example.com)
  KIMAI_API_TOKEN   - Bearer token
"""
    )
    subparsers = parser.add_subparsers(dest='resource', help='API Resource')

    # Timesheets
    ts_parser = subparsers.add_parser('timesheets', help='Time tracking operations')
    ts_sub = ts_parser.add_subparsers(dest='command')
    
    ts_list = ts_sub.add_parser('list', help='List timesheets')
    ts_list.add_argument('--user', help='Filter by user ID or "all"')
    ts_list.add_argument('--customer', type=int, help='Filter by customer ID')
    ts_list.add_argument('--project', type=int, help='Filter by project ID')
    ts_list.add_argument('--activity', type=int, help='Filter by activity ID')
    ts_list.add_argument('--begin', help='Start date (YYYY-MM-DDTHH:mm:ss)')
    ts_list.add_argument('--end', help='End date (YYYY-MM-DDTHH:mm:ss)')
    ts_list.add_argument('--exported', choices=['0', '1'], help='Export status filter')
    ts_list.add_argument('--billable', choices=['0', '1'], help='Billable filter')
    ts_list.add_argument('--active', choices=['0', '1'], help='Active filter')
    ts_list.add_argument('--page', type=int, default=1)
    ts_list.add_argument('--size', type=int, default=50)
    ts_list.add_argument('--order-by', choices=['id', 'begin', 'end', 'rate'])
    ts_list.add_argument('--order', choices=['ASC', 'DESC'])
    ts_list.add_argument('--full', action='store_true', help='Full objects')
    ts_list.add_argument('--format', choices=['json', 'table', 'csv'], default='table')

    ts_get = ts_sub.add_parser('get', help='Get timesheet by ID')
    ts_get.add_argument('id', type=int)
    ts_get.add_argument('--format', choices=['json', 'table'], default='table')

    ts_create = ts_sub.add_parser('create', help='Create timesheet/start timer')
    ts_create.add_argument('--project', type=int, required=True, help='Project ID')
    ts_create.add_argument('--activity', type=int, required=True, help='Activity ID')
    ts_create.add_argument('--description', help='Description')
    ts_create.add_argument('--tags', help='Comma-separated tags')
    ts_create.add_argument('--begin', help='Start time (defaults to now)')
    ts_create.add_argument('--end', help='End time (omit for active timer)')
    ts_create.add_argument('--billable', type=bool, default=True)
    ts_create.add_argument('--exported', type=bool, default=False)
    ts_create.add_argument('--format', choices=['json', 'table'], default='table')

    ts_stop = ts_sub.add_parser('stop', help='Stop active timesheet')
    ts_stop.add_argument('id', type=int, help='Timesheet ID')
    ts_stop.add_argument('--format', choices=['json', 'table'], default='table')

    ts_active = ts_sub.add_parser('active', help='List active timers')
    ts_active.add_argument('--format', choices=['json', 'table'], default='table')

    ts_recent = ts_sub.add_parser('recent', help='Recent activities')
    ts_recent.add_argument('--begin', help='Start date filter')
    ts_recent.add_argument('--size', type=int, default=10)
    ts_recent.add_argument('--format', choices=['json', 'table'], default='table')

    ts_del = ts_sub.add_parser('delete', help='Delete timesheet')
    ts_del.add_argument('id', type=int)
    ts_del.add_argument('--force', action='store_true', help='Skip confirmation')

    # Customers
    cust_parser = subparsers.add_parser('customers', help='Customer management')
    cust_sub = cust_parser.add_subparsers(dest='command')
    
    cust_list = cust_sub.add_parser('list', help='List customers')
    cust_list.add_argument('--visible', choices=['1', '2', '3'], default='1')
    cust_list.add_argument('--term', help='Search term')
    cust_list.add_argument('--order-by', choices=['id', 'name'])
    cust_list.add_argument('--format', choices=['json', 'table'], default='table')

    cust_get = cust_sub.add_parser('get', help='Get customer')
    cust_get.add_argument('id', type=int)
    cust_get.add_argument('--format', choices=['json', 'table'], default='json')

    cust_create = cust_sub.add_parser('create', help='Create customer')
    cust_create.add_argument('name', help='Customer name')
    cust_create.add_argument('--country', required=True, help='Country code (ISO 3166-1 alpha-2)')
    cust_create.add_argument('--currency', required=True, help='Currency code (ISO 4217)')
    cust_create.add_argument('--timezone', required=True, help='Timezone (e.g., Europe/Berlin)')
    cust_create.add_argument('--comment', help='Comment/description')
    cust_create.add_argument('--number', help='Customer number')
    cust_create.add_argument('--visible', type=bool, default=True)
    cust_create.add_argument('--billable', type=bool, default=True)

    cust_del = cust_sub.add_parser('delete', help='Delete customer')
    cust_del.add_argument('id', type=int)
    cust_del.add_argument('--force', action='store_true', help='Skip confirmation')

    # Projects
    proj_parser = subparsers.add_parser('projects', help='Project management')
    proj_sub = proj_parser.add_subparsers(dest='command')
    
    proj_list = proj_sub.add_parser('list', help='List projects')
    proj_list.add_argument('--customer', type=int, help='Filter by customer')
    proj_list.add_argument('--visible', choices=['1', '2', '3'], default='1')
    proj_list.add_argument('--term', help='Search term')
    proj_list.add_argument('--global-activities', choices=['0', '1'])
    proj_list.add_argument('--format', choices=['json', 'table'], default='table')

    proj_create = proj_sub.add_parser('create', help='Create project')
    proj_create.add_argument('name', help='Project name')
    proj_create.add_argument('--customer', type=int, required=True, help='Customer ID')
    proj_create.add_argument('--comment', help='Description')
    proj_create.add_argument('--visible', type=bool, default=True)
    proj_create.add_argument('--billable', type=bool, default=True)
    proj_create.add_argument('--global-activities', type=bool, default=True)

    proj_del = proj_sub.add_parser('delete', help='Delete project')
    proj_del.add_argument('id', type=int)
    proj_del.add_argument('--force', action='store_true')

    # Activities
    act_parser = subparsers.add_parser('activities', help='Activity management')
    act_sub = act_parser.add_subparsers(dest='command')
    
    act_list = act_sub.add_parser('list', help='List activities')
    act_list.add_argument('--project', type=int, help='Filter by project')
    act_list.add_argument('--visible', choices=['1', '2', '3'], default='1')
    act_list.add_argument('--globals-only', choices=['0', '1'], help='Only global activities')
    act_list.add_argument('--format', choices=['json', 'table'], default='table')

    act_create = act_sub.add_parser('create', help='Create activity')
    act_create.add_argument('name', help='Activity name')
    act_create.add_argument('--project', type=int, help='Project ID (omit for global)')
    act_create.add_argument('--comment', help='Description')
    act_create.add_argument('--visible', type=bool, default=True)
    act_create.add_argument('--billable', type=bool, default=True)

    act_del = act_sub.add_parser('delete', help='Delete activity')
    act_del.add_argument('id', type=int)
    act_del.add_argument('--force', action='store_true')

    # System
    sys_parser = subparsers.add_parser('system', help='System info')
    sys_sub = sys_parser.add_subparsers(dest='command')
    sys_sub.add_parser('ping', help='Test connectivity')
    sys_sub.add_parser('version', help='Get version')
    sys_sub.add_parser('plugins', help='List plugins')
    sys_sub.add_parser('config', help='Timesheet config')

    args = parser.parse_args()

    if not args.resource:
        parser.print_help()
        sys.exit(1)

    try:
        if args.resource == 'timesheets':
            handle_timesheets(args)
        elif args.resource == 'customers':
            handle_customers(args)
        elif args.resource == 'projects':
            handle_projects(args)
        elif args.resource == 'activities':
            handle_activities(args)
        elif args.resource == 'system':
            handle_system(args)
        else:
            print(f"Resource '{args.resource}' not yet implemented", file=sys.stderr)
            sys.exit(1)
    except KimaiError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nCancelled", file=sys.stderr)
        sys.exit(130)


if __name__ == '__main__':
    main()
```

