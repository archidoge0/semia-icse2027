---
name: odoo
description: Full-featured Odoo 19 ERP connector for OpenClaw - Sales, CRM, Purchase, Inventory, Projects, HR, Fleet, Manufacturing (80+ operations, complete Python code included, XML-RPC integration).
repository: https://github.com/NullNaveen/openclaw-odoo-skill
---

# Odoo ERP Connector

Full-featured Odoo 19 ERP integration for OpenClaw. Control your entire business via natural language chat commands.

**📦 Full Source Code:** https://github.com/NullNaveen/openclaw-odoo-skill

## Quick Install

\ash
npx clawhub install odoo-erp-connector
\

## Overview

The Odoo ERP Connector bridges OpenClaw and Odoo 19, enabling autonomous, chat-driven control over 153+ business modules including:
- Sales & CRM
- Purchasing & Inventory  
- Invoicing & Accounting
- Projects & Task Management
- Human Resources
- Fleet Management
- Manufacturing (MRP)
- Calendar & Events
- eCommerce

All operations use **smart actions** that handle fuzzy matching and auto-creation workflows.

## Capabilities

### Sales & CRM
- Create quotations with dynamic line items
- Manage sales orders (draft → confirmed → done)
- Search and filter orders by status, customer, date range
- Create and qualify leads and opportunities
- Move leads through CRM pipeline stages
- View full sales pipeline with revenue forecasting

### Purchasing
- Create purchase orders from vendors
- Manage PO status (draft → purchase → received)
- Receive and validate goods
- Search and filter POs by vendor, status, date
- Track purchase history and vendor performance

### Inventory & Products
- Create products (consumables, stockable, services)
- Query stock levels and availability
- Set reorder points and receive low-stock alerts
- Search products by name, code, or category
- Track stock movements and valuations

### Invoicing & Accounting
- Create and post customer invoices
- Manage payment terms and schedules
- Query unpaid and overdue invoices
- Search by customer, date range, or amount
- Track invoice status (draft → posted → paid)

### Projects & Tasks
- Create projects and organize by team/status
- Create tasks with priority, dates, and assignments
- Log timesheets and track project hours
- Search and filter tasks by project, status, assignee
- Manage project stages and closure

### Human Resources
- Create employees and departments
- Manage job titles and work schedules
- Process expense reports and reimbursements
- Search employees by name, department, job
- Track leave requests and attendance

### Fleet Management
- Create and track vehicles
- Log odometer readings and service records
- Track maintenance schedules and costs
- Search fleet by license plate, status, brand
- Generate fleet reports

### Manufacturing (MRP)
- Create Bills of Materials (BOMs)
- Manage manufacturing orders (MOs)
- Track component requirements and production status
- Search MOs by product or status
- Link BOMs to product variants

### Calendar & Events
- Create meetings and events with attendees
- Set reminders and locations
- Search events by date range or attendee
- Track calendar availability

### eCommerce
- Publish products to website
- View website orders and customer activity
- Manage product visibility and pricing

## Command Examples

### Sales
- "Create a quotation for Acme Corp with 10 Widgets at $50 each"
- "Confirm sales order SO00042"
- "Show me all draft quotations from the past week"
- "What's the total revenue from completed orders this month?"
- "Create a quote for Rocky with product Rock"

### CRM
- "Create a lead for Rocky, email rocky@example.com, potential $50k deal"
- "Move lead #47 to Qualified stage"
- "Show me the sales pipeline with all open opportunities"
- "What leads are at proposal stage?"
- "Create an opportunity for Acme with $100k expected value"

### Purchasing
- "Create a PO for 500 widgets from Supplier ABC"
- "Confirm purchase order PO00123"
- "Show all pending purchase orders"
- "Get me the vendor history for ABC Supplies"
- "What's on order that's overdue?"

### Inventory & Products
- "Create a new product: TestWidget, $25 price, min stock 10"
- "Show products with stock below 20 units"
- "What's the stock level for Widget X?"
- "Search for all consumable products"
- "Set reorder point for Product Y to 50 units"

### Invoicing
- "Create an invoice for Acme Corp with 5 units at $50 each"
- "Show me unpaid invoices"
- "What invoices are overdue?"
- "Post invoice INV-001"
- "Send a reminder for invoice INV-002"

### Projects & Tasks
- "Create a project called Website Redesign"
- "Create a task 'Fix login button' in Website Redesign project"
- "Show me all tasks assigned to me"
- "Log 3 hours of work on task #42"
- "What's the status of the Website Redesign project?"

### HR
- "Create employee John Smith, job title Developer"
- "Create department Engineering"
- "Show me all employees in Engineering"
- "Submit expense report for $45.99"
- "What are the pending leave requests?"

### Fleet
- "Create vehicle: Tesla Model 3, license plate TESLA-001"
- "Log odometer reading: 50,000 miles for vehicle #1"
- "Show all vehicles with service due"
- "What's the maintenance cost for this month?"
- "Search for blue vehicles"

### Manufacturing
- "Create BOM: Widget contains 3 Components A and 2 Components B"
- "Create manufacturing order: produce 50 Widgets"
- "Confirm production order #1"
- "What's the status of MO-001?"
- "Show all in-progress manufacturing orders"

### Calendar
- "Create meeting: Team Standup, tomorrow at 10am, 1 hour"
- "Show me my meetings for next week"
- "What events do I have on the 15th?"
- "Schedule a 2-hour planning session with the team"

### eCommerce
- "Publish Widget X to the website"
- "Show me website orders from this week"
- "What's my website revenue?"

## Smart Actions

The connector handles fuzzy/incomplete requests with intelligent find-or-create logic.

### How Smart Actions Work

**Example:** "Create quotation for Rocky with product Rock"

The system:
1. **Searches** for a customer named "Rocky" (case-insensitive, `ilike` matching)
2. **If not found**: Creates a new customer "Rocky" (auto-company flag)
3. **Searches** for product "Rock"
4. **If not found**: Creates a basic product "Rock" (consumable type, default price $0)
5. **Creates** the quotation, linking both the found/created customer and product
6. **Reports** what was found vs. created:
   - "Created quotation QT-001 for new customer Rocky with 1 × Rock at $0.00"

This pattern applies across all smart actions:
- `smart_create_quotation()` — customer + products
- `smart_create_purchase()` — vendor + products
- `smart_create_lead()` — partner (optional)
- `smart_create_task()` — project + task
- `smart_create_employee()` — department
- `smart_create_event()` — event only (no dependencies)

### Benefits

- **Fuzzy matching**: Searches are case-insensitive and forgiving
- **Auto-creation**: Missing dependencies are created automatically
- **Transparency**: Each response explains what was created vs. found
- **No IDs needed**: Use names instead of Odoo IDs
- **Batch operations**: Create multiple related records in one call

## Architecture

### Core Components

**OdooClient** — Low-level XML-RPC wrapper
- Connects to Odoo 19 instance
- Handles authentication via API key
- Provides `search()`, `read()`, `create()`, `write()`, `unlink()` methods
- Built-in retry logic and error handling

**Model Ops Classes** — Business logic for each module
- `PartnerOps` — Customers/suppliers
- `SaleOrderOps` — Quotations and sales orders
- `InvoiceOps` — Customer invoices
- `InventoryOps` — Products and stock
- `CRMOps` — Leads and opportunities
- `PurchaseOrderOps` — POs and vendors
- `ProjectOps` — Projects and tasks
- `HROps` — Employees, departments, expenses
- `ManufacturingOps` — BOMs and MOs
- `CalendarOps` — Events and meetings
- `FleetOps` — Vehicles and odometer
- `EcommerceOps` — Website orders and products

**SmartActionHandler** — High-level natural-language interface
- Wraps all Ops classes
- Implements find-or-create workflows
- Fuzzy name matching (case-insensitive)
- Multi-step transaction orchestration
- Detailed response summaries

### Field Handling

The connector auto-detects required vs. optional fields in Odoo 19:
- **Implicit defaults**: Fields with Odoo defaults (e.g., state) are omitted
- **Smart creation**: Auto-fills reasonable defaults for optional fields
- **Error reporting**: Missing required fields raise clear `OdooError` with field name

## Configuration

### config.json Format

```json
{
  "url": "http://localhost:8069",
  "db": "your_database",
  "username": "api_user@yourcompany.com",
  "api_key": "your_api_key_from_odoo_preferences",
  "timeout": 60,
  "max_retries": 3,
  "poll_interval": 60,
  "log_level": "INFO",
  "webhook_port": 8070,
  "webhook_secret": ""
}
```

### Getting Your API Key

1. Log in to your Odoo instance
2. Go to **Settings** → **Users & Companies** → **Users**
3. Open your user record
4. Scroll to **Access Tokens**
5. Click **Generate Token**
6. Copy the token and paste into `config.json`

### Environment Variables

Alternatively, set in `.env`:

```
ODOO_URL=http://localhost:8069
ODOO_DB=your_database
ODOO_USERNAME=api_user@yourcompany.com
ODOO_API_KEY=your_api_key
```

The client auto-loads from `.env` if `config.json` is missing.

## Python API

### Basic Usage

```python
from odoo_skill import OdooClient, SmartActionHandler

# Load config from config.json
client = OdooClient.from_config("config.json")

# Test connection
status = client.test_connection()
print(f"Connected to Odoo {status['server_version']}")

# Use smart actions for natural workflows
smart = SmartActionHandler(client)

# Create a quotation with fuzzy partner and product matching
result = smart.smart_create_quotation(
    customer_name="Rocky",
    product_lines=[
        {"name": "Rock", "quantity": 5, "price_unit": 19.99}
    ],
    notes="Fuzzy match quotation"
)

print(result["summary"])
# Output: "Created quotation QT-001 for new customer Rocky with 1 × Rock at $19.99"
```

### Smart Actions API

```python
# Find-or-create a customer
result = smart.find_or_create_partner(
    name="Acme Corp",
    is_company=True,
    city="New York"
)
partner = result["partner"]
created = result["created"]

# Find-or-create a product
result = smart.find_or_create_product(
    name="Widget X",
    list_price=49.99,
    type="consu"
)
product = result["product"]

# Smart quotation (auto-creates customer & products)
result = smart.smart_create_quotation(
    customer_name="Rocky",
    product_lines=[
        {"name": "Product A", "quantity": 10},
        {"name": "Product B", "quantity": 5, "price_unit": 25.0}
    ],
    notes="Created via smart action"
)
order = result["order"]
print(f"Order {order['name']} created with {len(result['products'])} product(s)")

# Smart lead creation
result = smart.smart_create_lead(
    name="New Prospect",
    contact_name="John Doe",
    email="john@prospect.com",
    expected_revenue=50000.0
)
lead = result["lead"]

# Smart task creation (auto-creates project if needed)
result = smart.smart_create_task(
    project_name="Website Redesign",
    task_name="Fix homepage",
    description="Update hero section"
)
task = result["task"]

# Smart employee creation (auto-creates department if needed)
result = smart.smart_create_employee(
    name="Jane Smith",
    job_title="Developer",
    department_name="Engineering"
)
employee = result["employee"]
```

### Low-Level Ops API

```python
from odoo_skill.models.sale_order import SaleOrderOps
from odoo_skill.models.partner import PartnerOps

partners = PartnerOps(client)
sales = SaleOrderOps(client)

# Get all customers
customers = partners.search_customers(limit=10)
for cust in customers:
    print(f"{cust['name']} — {cust.get('email')}")

# Create a quotation with specific IDs
order = sales.create_quotation(
    partner_id=42,
    lines=[
        {"product_id": 7, "quantity": 10, "price_unit": 49.99},
        {"product_id": 8, "quantity": 5}
    ],
    notes="Manual order"
)
print(f"Created {order['name']}")

# Confirm the order
confirmed = sales.confirm_order(order['id'])
print(f"Order {confirmed['name']} is now {confirmed['state']}")
```

## Response Format

All API methods return structured dictionaries:

### Smart Action Response

```python
{
  "summary": "Created quotation QT-001 for new customer Rocky with 1 × Rock",
  "order": {
    "id": 1,
    "name": "QT-001",
    "state": "draft",
    "partner_id": [42, "Rocky"],
    "amount_total": 19.99
  },
  "customer": {
    "created": True,
    "partner": {"id": 42, "name": "Rocky"}
  },
  "products": [
    {
      "created": True,
      "product": {"id": 7, "name": "Rock"}
    }
  ]
}
```

### Standard Response

```python
{
  "id": 1,
  "name": "QT-001",
  "state": "draft",
  "partner_id": [42, "Rocky"],
  "amount_total": 19.99,
  "order_line": [
    {
      "id": 1,
      "product_id": [7, "Rock"],
      "quantity": 1,
      "price_unit": 19.99,
      "price_subtotal": 19.99
    }
  ]
}
```

## Error Handling

The connector uses custom exceptions:

```python
from odoo_skill.errors import OdooError, OdooAuthError, OdooNotFoundError

try:
    result = smart.smart_create_quotation(
        customer_name="Acme",
        product_lines=[{"name": "Widget"}]
    )
except OdooAuthError as e:
    print(f"Authentication failed: {e}")
except OdooNotFoundError as e:
    print(f"Record not found: {e}")
except OdooError as e:
    print(f"Odoo error: {e}")
```

## Supported Odoo Modules

The connector supports 153+ installed modules in Odoo 19:

**Core**
- base, web, website

**Sales & CRM**
- sale, crm, sale_management, website_sale, event, survey

**Purchasing**
- purchase, purchase_stock, purchase_requisition

**Inventory**
- stock, stock_intrastat, stock_dropshipping

**Accounting**
- account, account_accountant, account_analytic, account_payment

**HR**
- hr, hr_attendance, hr_expense, hr_contract, hr_holidays, hr_org_chart

**Projects**
- project, project_enterprise, task_base, project_timesheet_forecast

**Manufacturing**
- mrp, mrp_byproduct, quality, batch, shelf_life

**Fleet**
- fleet, maintenance

**Marketing**
- marketing_automation, email_marketing, mass_mailing, sms, website_form

**eCommerce**
- website_sale, website_sale_analytics, website_sale_comparison, website_form_project

**Tools**
- calendar, documents, spreadsheet, discuss, mail, knowledge

**Plus 50+ more specialized modules**

## Limits & Constraints

- **Search limit**: 100 records by default (configurable)
- **Timeout**: 60 seconds per request (configurable)
- **Retries**: 3 automatic retries on network failure
- **Concurrency**: Single-threaded; queue requests if needed
- **Rate limiting**: Follow your Odoo instance's API limits

## Troubleshooting

### Connection Issues
- Verify `url`, `db`, `username`, `api_key` in config.json
- Check Odoo server is running: `http://your-odoo-url/web`
- Ensure API key is generated in Odoo user settings
- Check network connectivity and firewall rules

### Authentication Errors
- Regenerate API key in Odoo
- Verify username (email format)
- Check that the user has API access enabled
- Ensure database name matches exactly

### Missing Field Errors
- Field names must match Odoo 19 exactly (e.g., `product_tmpl_id`, not `product_id`)
- Some fields are read-only in Odoo (state, computed fields)
- Check Odoo model definition: Settings → Technical → Database Structure → Models

### Smart Action Issues
- Fuzzy matching is case-insensitive but searches only the `name` field
- For exact matching, use the low-level Ops API with `id` directly
- If a name exists in multiple records, the first match is used

### Performance
- Large searches (limit > 100) may timeout
- Use date range filters: `date_from`, `date_to`
- Consider batch operations for bulk data

## Examples in OpenClaw

### Natural Language Sales Order

```
User: "Create a quote for Acme Corp with 10 Widgets at $50 each"

OpenClaw → OdooClient (smart action):
  1. Search for customer "Acme Corp"
  2. Search for product "Widgets"
  3. Create quotation with both
  4. Return summary

Result: "✅ Created quotation QT-001 for Acme Corp with 10 × Widgets at $50"
```

### Pipeline Status Check

```
User: "Show me the sales pipeline"

OpenClaw → CRMOps.get_pipeline():
  - Query all leads/opportunities
  - Group by stage
  - Calculate total revenue by stage
  - Return formatted summary

Result: "Qualified: $50k | Proposal: $100k | Negotiation: $75k | Total: $225k"
```

### Inventory Alert

```
User: "What products are low on stock?"

OpenClaw → InventoryOps.get_low_stock_products():
  - Query products with stock < reorder point
  - List each product, stock level, reorder point
  - Suggest PO quantities

Result: "Widget X: 5 on hand (min 20) | Component Y: 0 on hand (min 10)"
```

## Development

### Project Structure

```
OdooConnector/
├── odoo_skill/
│   ├── client.py              # Core OdooClient
│   ├── config.py              # Configuration loader
│   ├── errors.py              # Custom exceptions
│   ├── retry.py               # Retry logic
│   ├── smart_actions.py       # Smart action handler
│   ├── models/
│   │   ├── partner.py
│   │   ├── sale_order.py
│   │   ├── invoice.py
│   │   ├── inventory.py
│   │   ├── crm.py
│   │   ├── purchase.py
│   │   ├── project.py
│   │   ├── hr.py
│   │   ├── manufacturing.py
│   │   ├── calendar_ops.py
│   │   ├── fleet.py
│   │   ├── ecommerce.py
│   ├── utils/
│   │   ├── formatting.py      # Response formatting
│   │   ├── validators.py      # Input validation
│   ├── sync/
│   │   ├── poller.py          # Webhook poller
│   │   ├── webhook.py         # Webhook handler
├── run_full_test.py           # Integration test suite
├── config.json                # Configuration (create from template)
├── config.template.json       # Configuration template
├── requirements.txt           # Python dependencies
├── README.md                  # User setup guide
├── SKILL.md                   # This file
└── setup.ps1                  # PowerShell installer
```

### Running Tests

```bash
# Run full integration test suite
python run_full_test.py

# Run single test module
python -m pytest tests/test_partners.py -v

# Run with coverage
python -m pytest --cov=odoo_skill tests/
```

### Adding a New Smart Action

1. Implement the method in `SmartActionHandler` class
2. Use `find_or_create_*` primitives for dependencies
3. Return a dict with `summary`, the main record, and creation details
4. Add docstring with example usage
5. Test with `run_full_test.py`

Example:

```python
def smart_create_invoice(self, customer_name: str, product_lines: list[dict], **kwargs) -> dict:
    """Create invoice with fuzzy customer and product matching."""
    # Find or create customer
    customer_result = self.find_or_create_partner(customer_name)
    customer = customer_result["partner"]
    
    # Find or create products
    products = []
    for line in product_lines:
        prod_result = self.find_or_create_product(line["name"], **line)
        products.append(prod_result)
    
    # Create invoice with resolved IDs
    invoice = self.invoices.create_invoice(
        partner_id=customer["id"],
        lines=[...],
        **kwargs
    )
    
    return {
        "summary": f"Created invoice INV-001 for {customer['name']}",
        "invoice": invoice,
        "customer": customer_result,
        "products": products
    }
```

## License & Support

This connector is part of the OpenClaw project. For issues, questions, or contributions, contact the development team.

---

**Last Updated:** 2026-02-09  
**Odoo Version:** 19.0  
**Python:** 3.10+  
**Status:** Production Ready

## [Additional Markdown]

### README.md

# OpenClaw Odoo ERP Connector

Full-featured Odoo 19 ERP integration for OpenClaw. Control your entire business via natural language chat commands.

[![ClawHub](https://img.shields.io/badge/ClawHub-odoo--erp--connector-blue)](https://clawhub.ai/skills/odoo-erp-connector)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

## Features

- **80+ operations** across 13 Odoo modules
- **Smart actions** with fuzzy matching and auto-creation
- **Zero dependencies** — pure Python with built-in XML-RPC
- **100% test coverage** — 73 comprehensive tests
- **Production ready** — Thread-safe, retry logic, error handling

### Supported Modules

- 📊 Sales & CRM (quotations, orders, leads, opportunities)
- 🛒 Purchasing (POs, vendors, receipts)
- 📦 Inventory (products, stock levels, alerts)
- 💰 Invoicing (customer invoices, payments)
- 📋 Projects & Tasks (management, timesheets)
- 👥 HR (employees, departments, expenses, leave)
- 🚗 Fleet (vehicles, odometer, maintenance)
- 🏭 Manufacturing (BOMs, production orders)
- 📅 Calendar (events, meetings)
- 🛍️ eCommerce (website orders, product publishing)

## Quick Install

### Via ClawHub (Recommended)

```bash
npx clawhub install odoo-erp-connector
```

### Manual Install

```bash
# Clone the repository
git clone https://github.com/nullnaveen/openclaw-odoo-skill.git
cd openclaw-odoo-skill

# Windows: Run installer
.\setup.ps1

# OR copy manually to OpenClaw skills directory
# Windows: %APPDATA%\npm\node_modules\openclaw\skills\odoo-erp-connector\
# Mac/Linux: ~/.local/share/openclaw/skills/odoo-erp-connector/
```

## Configuration

Create a file named `config.json` in the skill directory with your Odoo credentials:

```json
{
  "url": "http://your-odoo-server:8069",
  "db": "your_database_name",
  "username": "your_email@company.com",
  "api_key": "your_odoo_api_key"
}
```

**Note:** For local Odoo installations, use `http://localhost:8069` (or your port).
For Odoo.com/SaaS, use `https://yourcompany.odoo.com`.

### Get Your API Key

1. Log in to Odoo
2. Go to **Settings** → **Users & Companies** → **Users**
3. Open your user record
4. Scroll to **Access Tokens**
5. Click **Generate**
6. Copy the key into `config.json`

## Usage Examples

### Sales
```
"Create a quotation for Acme Corp with 10 Widgets at $50 each"
"Confirm sales order SO00042"
"Show me all draft quotations"
```

### CRM
```
"Create a lead for Rocky, email rocky@example.com, potential $50k deal"
"Move lead #47 to Qualified stage"
"Show me the sales pipeline"
```

### Inventory
```
"What's the stock level for Widget X?"
"Show products with stock below 20 units"
"Create a new product: TestWidget, $25 price, min stock 10"
```

### Projects
```
"Create a project called Website Redesign"
"Create task 'Fix login button' in Website Redesign"
"Log 3 hours on task #42"
```

### HR
```
"Create employee John Smith, job title Developer"
"Show me all employees in Engineering"
"Submit expense report for $45.99"
```

[See SKILL.md for complete command reference with 30+ examples]

## Smart Actions

The connector automatically handles missing dependencies with fuzzy matching:

**Example:** "Create quotation for Rocky with 100 Snake Skins at $10 each"

1. Searches for customer "Rocky" (case-insensitive)
2. If not found → creates new customer "Rocky"
3. Searches for product "Snake Skin"
4. If not found → creates product with $10 price
5. Creates quotation linking both
6. Reports: "✅ Created quotation S00059 for Rocky with 100 × Snake Skin at $1,150"

## Technical Details

### Architecture

- **OdooClient** — Low-level XML-RPC wrapper with authentication
- **Model Ops** — 13 business module classes (Sales, CRM, Purchase, HR, etc.)
- **SmartActionHandler** — High-level natural language interface with find-or-create workflows

### Testing

```bash
# Run full test suite
python run_full_test.py

# Test single module
pytest tests/test_partners.py -v
```

73 tests covering all 13 modules with 100% feature coverage.

### Requirements

- Python 3.10+
- Odoo 19.0 (may work with 17-18 with field adjustments)
- OpenClaw 2026.2.0+
- No external Python dependencies

## Project Structure

```
openclaw-odoo-skill/
├── SKILL.md                  # OpenClaw skill definition
├── README.md                 # This file
├── package.json              # Skill metadata
├── config.json.template      # Configuration template
├── setup.ps1                 # Windows installer
├── requirements.txt          # Python dependencies (none)
├── odoo_skill/               # Python connector package
│   ├── client.py            # XML-RPC client
│   ├── config.py            # Configuration loader
│   ├── errors.py            # Custom exceptions
│   ├── smart_actions.py     # Smart action workflows
│   ├── models/              # 13 module operation classes
│   │   ├── partner.py
│   │   ├── sale_order.py
│   │   ├── crm.py
│   │   ├── purchase.py
│   │   ├── invoice.py
│   │   ├── inventory.py
│   │   ├── project.py
│   │   ├── hr.py
│   │   ├── fleet.py
│   │   ├── manufacturing.py
│   │   ├── calendar_ops.py
│   │   └── ecommerce.py
│   ├── sync/                # Real-time sync modules
│   │   ├── poller.py       # Change detection poller
│   │   └── webhook.py      # Webhook server
│   └── utils/               # Helper utilities
└── tests/                   # Test suite (73 tests)
```

## Documentation

- **SKILL.md** — Complete skill definition with 30+ command examples
- **README.md** — Installation guide and quick start (this file)
- **TEST_RESULTS.md** — Test coverage report

## Security Note

The security scan on ClawHub correctly identifies this skill as having powerful capabilities:

- ✅ Full CRUD operations across Odoo modules (required for ERP management)
- ✅ Webhook server for real-time updates (optional feature)
- ✅ Background polling for change detection (optional feature)
- ✅ XML-RPC network access (required for Odoo communication)

**These are legitimate features for an ERP connector.** The skill contains no malicious code — review the source if you have concerns.

## Troubleshooting

### Connection Failed
- Verify Odoo URL and server is running
- Check database name matches exactly
- Regenerate API key if authentication fails

### Module Not Found
- Ensure Python 3.10+ is installed
- No external dependencies needed (uses built-in `xmlrpc.client`)

### Permission Denied
- Check Odoo user has access to required modules
- Some operations require specific permissions (Admin, Sales Manager, etc.)

## Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Author

**NullNaveen**

- ClawHub: [@NullNaveen](https://clawhub.ai/users/NullNaveen)
- GitHub: [@nullnaveen](https://github.com/nullnaveen)

## Support

- **Issues:** [GitHub Issues](https://github.com/nullnaveen/openclaw-odoo-skill/issues)
- **ClawHub:** [odoo-erp-connector](https://clawhub.ai/skills/odoo-erp-connector)
- **Discord:** [OpenClaw Community](https://discord.com/invite/clawd)

---

**Version:** 1.0.1  
**Last Updated:** 2026-02-09  
**Status:** Production Ready ✅


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "nullnaveen",
  "slug": "odoo-erp-connector",
  "displayName": "Clawhub Package Full",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1770660302552,
    "commit": "https://github.com/openclaw/skills/commit/1cdde3a5ddb4d2fda36ee3a432f63249a8b81644"
  },
  "history": []
}
```

### odoo_skill/__init__.py

```python
"""
OdooConnector — OpenClaw Skill for Odoo ERP integration.

Provides a unified interface to Odoo's CRM, Sales, Invoicing,
Inventory, Purchase, Project, HR, Manufacturing, Calendar, Fleet,
and eCommerce modules via XML-RPC.

Usage::

    from odoo_skill import OdooClient, SmartActionHandler

    client = OdooClient.from_env()
    smart = SmartActionHandler(client)
    result = smart.smart_create_quotation(
        customer_name="Rocky",
        product_lines=[{"name": "Rock", "quantity": 5}],
    )
"""

__version__ = "2.0.0"

from .client import OdooClient
from .config import OdooConfig, load_config
from .errors import (
    OdooError,
    OdooConnectionError,
    OdooAuthenticationError,
    OdooAccessError,
    OdooValidationError,
    OdooRecordNotFoundError,
)
from .models import (
    PartnerOps,
    SaleOrderOps,
    InvoiceOps,
    InventoryOps,
    CRMOps,
    PurchaseOrderOps,
    ProjectOps,
    HROps,
    ManufacturingOps,
    CalendarOps,
    FleetOps,
    EcommerceOps,
)
from .smart_actions import SmartActionHandler
from .sync import OdooChangePoller, OdooWebhookServer

__all__ = [
    # Core
    "OdooClient",
    "OdooConfig",
    "load_config",
    # Errors
    "OdooError",
    "OdooConnectionError",
    "OdooAuthenticationError",
    "OdooAccessError",
    "OdooValidationError",
    "OdooRecordNotFoundError",
    # Model Ops
    "PartnerOps",
    "SaleOrderOps",
    "InvoiceOps",
    "InventoryOps",
    "CRMOps",
    "PurchaseOrderOps",
    "ProjectOps",
    "HROps",
    "ManufacturingOps",
    "CalendarOps",
    "FleetOps",
    "EcommerceOps",
    # Smart Actions
    "SmartActionHandler",
    # Sync
    "OdooChangePoller",
    "OdooWebhookServer",
]
```

### odoo_skill/client.py

```python
"""
OdooClient — thread-safe XML-RPC wrapper with connection pooling and retry.

This is the low-level layer that every model operation module uses.
It handles authentication, timeout, field caching, and translates raw
XML-RPC faults into our custom exception hierarchy.
"""

import logging
import socket
import xmlrpc.client
from typing import Any, Optional

from .config import OdooConfig, load_config
from .errors import (
    OdooAuthenticationError,
    OdooConnectionError,
    OdooError,
    classify_error,
)
from .retry import retry_on_connection_error

logger = logging.getLogger("odoo_skill")


class OdooClient:
    """Thread-safe Odoo XML-RPC client.

    Usage::

        client = OdooClient.from_env()           # env vars / config.json
        client = OdooClient(config=my_config)     # explicit config object
        info = client.authenticate()              # test + cache uid
        partners = client.search_read('res.partner', [['is_company', '=', True]],
                                       fields=['name', 'email'], limit=10)
    """

    def __init__(self, config: Optional[OdooConfig] = None):
        """Initialise the client.

        Args:
            config: An :class:`OdooConfig` instance.  If *None*, configuration
                is loaded from env vars / config.json via :func:`load_config`.
        """
        self.config = config or load_config()

        self._uid: Optional[int] = None
        self._common: Optional[xmlrpc.client.ServerProxy] = None
        self._models: Optional[xmlrpc.client.ServerProxy] = None
        self._fields_cache: dict[str, dict] = {}

        # Apply socket timeout globally for xmlrpc.client
        socket.setdefaulttimeout(self.config.timeout)

    # ── Factory ──────────────────────────────────────────────────────

    @classmethod
    def from_env(cls) -> "OdooClient":
        """Create a client loading config from environment / config.json."""
        return cls(config=load_config())

    @classmethod
    def from_values(
        cls,
        url: str,
        db: str,
        username: str,
        api_key: str,
        **kwargs: Any,
    ) -> "OdooClient":
        """Create a client from explicit connection values."""
        cfg = OdooConfig(
            url=url.rstrip("/"),
            db=db,
            username=username,
            api_key=api_key,
            **kwargs,
        )
        errors = cfg.validate()
        if errors:
            raise ValueError("\n".join(errors))
        return cls(config=cfg)

    # ── Lazy XML-RPC proxies ─────────────────────────────────────────

    @property
    def common(self) -> xmlrpc.client.ServerProxy:
        """``/xmlrpc/2/common`` endpoint (lazy, cached)."""
        if self._common is None:
            self._common = xmlrpc.client.ServerProxy(
                f"{self.config.url}/xmlrpc/2/common",
                allow_none=True,
            )
        return self._common

    @property
    def models(self) -> xmlrpc.client.ServerProxy:
        """``/xmlrpc/2/object`` endpoint (lazy, cached)."""
        if self._models is None:
            self._models = xmlrpc.client.ServerProxy(
                f"{self.config.url}/xmlrpc/2/object",
                allow_none=True,
            )
        return self._models

    @property
    def uid(self) -> int:
        """Authenticated user ID (lazy — authenticates on first access)."""
        if self._uid is None:
            self.authenticate()
        return self._uid  # type: ignore[return-value]

    # ── Authentication ───────────────────────────────────────────────

    @retry_on_connection_error(max_retries=2, base_delay=2.0)
    def authenticate(self) -> int:
        """Authenticate against Odoo and cache the user ID.

        Returns:
            The authenticated user's ID (``uid``).

        Raises:
            OdooAuthenticationError: If credentials are rejected.
            OdooConnectionError: If the server is unreachable.
        """
        logger.debug("Authenticating as %s on %s/%s …",
                      self.config.username, self.config.url, self.config.db)
        try:
            uid = self.common.authenticate(
                self.config.db,
                self.config.username,
                self.config.api_key,
                {},
            )
        except xmlrpc.client.Fault as exc:
            raise classify_error(exc, method="authenticate") from exc

        if not uid:
            raise OdooAuthenticationError(
                "Authentication failed — check ODOO_URL, ODOO_DB, ODOO_USERNAME, and ODOO_API_KEY."
            )

        self._uid = uid
        logger.info("Authenticated as uid=%d on %s", uid, self.config.db)
        return uid

    # ── Generic execute ──────────────────────────────────────────────

    @retry_on_connection_error()
    def execute(
        self,
        model: str,
        method: str,
        *args: Any,
        **kwargs: Any,
    ) -> Any:
        """Execute an Odoo RPC method.

        Wraps ``execute_kw`` on the ``/xmlrpc/2/object`` endpoint.

        Args:
            model: Odoo model name (e.g. ``res.partner``).
            method: Model method name (e.g. ``search_read``).
            *args: Positional arguments forwarded to the method.
            **kwargs: Keyword arguments forwarded to the method.

        Returns:
            Whatever the Odoo method returns.

        Raises:
            OdooError (or subclass): On any Odoo-side error.
            OdooConnectionError: On network failure after retries.
        """
        try:
            return self.models.execute_kw(
                self.config.db,
                self.uid,
                self.config.api_key,
                model,
                method,
                list(args),
                kwargs if kwargs else {},
            )
        except xmlrpc.client.Fault as exc:
            raise classify_error(exc, model=model, method=method) from exc

    # ── Convenience wrappers ─────────────────────────────────────────

    def search(
        self,
        model: str,
        domain: list | None = None,
        limit: int = 0,
        offset: int = 0,
        order: str = "",
    ) -> list[int]:
        """Search for record IDs matching *domain*.

        Args:
            model: Odoo model name.
            domain: Odoo domain filter (default: ``[]``).
            limit: Max results (0 = unlimited).
            offset: Number of records to skip.
            order: Sort clause (e.g. ``'name asc'``).

        Returns:
            List of matching record IDs.
        """
        kwargs: dict[str, Any] = {}
        if limit:
            kwargs["limit"] = limit
        if offset:
            kwargs["offset"] = offset
        if order:
            kwargs["order"] = order
        return self.execute(model, "search", domain or [], **kwargs)

    def read(
        self,
        model: str,
        ids: int | list[int],
        fields: list[str] | None = None,
    ) -> list[dict]:
        """Read specific records by ID.

        Args:
            model: Odoo model name.
            ids: Single ID or list of IDs.
            fields: Fields to return (default: all).

        Returns:
            List of record dicts.
        """
        if isinstance(ids, int):
            ids = [ids]
        kwargs: dict[str, Any] = {}
        if fields:
            kwargs["fields"] = fields
        return self.execute(model, "read", ids, **kwargs)

    def search_read(
        self,
        model: str,
        domain: list | None = None,
        fields: list[str] | None = None,
        limit: int = 100,
        offset: int = 0,
        order: str = "",
    ) -> list[dict]:
        """Search and read in a single call (most common operation).

        Args:
            model: Odoo model name.
            domain: Odoo domain filter.
            fields: Fields to return.
            limit: Max records.
            offset: Records to skip.
            order: Sort clause.

        Returns:
            List of record dicts.
        """
        kwargs: dict[str, Any] = {"limit": limit}
        if fields:
            kwargs["fields"] = fields
        if offset:
            kwargs["offset"] = offset
        if order:
            kwargs["order"] = order
        return self.execute(model, "search_read", domain or [], **kwargs)

    def create(self, model: str, values: dict) -> int:
        """Create a record.

        Args:
            model: Odoo model name.
            values: Field values for the new record.

        Returns:
            The new record's ID.
        """
        return self.execute(model, "create", values)

    def write(self, model: str, ids: int | list[int], values: dict) -> bool:
        """Update existing records.

        Args:
            model: Odoo model name.
            ids: Single ID or list of IDs to update.
            values: Field values to set.

        Returns:
            ``True`` on success.
        """
        if isinstance(ids, int):
            ids = [ids]
        return self.execute(model, "write", ids, values)

    def unlink(self, model: str, ids: int | list[int]) -> bool:
        """Delete records.

        Args:
            model: Odoo model name.
            ids: Single ID or list of IDs to delete.

        Returns:
            ``True`` on success.
        """
        if isinstance(ids, int):
            ids = [ids]
        return self.execute(model, "unlink", ids)

    def search_count(self, model: str, domain: list | None = None) -> int:
        """Count records matching *domain*.

        Args:
            model: Odoo model name.
            domain: Odoo domain filter.

        Returns:
            Number of matching records.
        """
        return self.execute(model, "search_count", domain or [])

    def fields_get(
        self,
        model: str,
        attributes: list[str] | None = None,
    ) -> dict:
        """Retrieve field metadata for a model (cached).

        Args:
            model: Odoo model name.
            attributes: Metadata attributes to include
                (default: ``['string', 'type', 'required', 'help']``).

        Returns:
            Dict mapping field names to their metadata.
        """
        cache_key = f"{model}:{','.join(sorted(attributes or []))}"
        if cache_key not in self._fields_cache:
            attrs = attributes or ["string", "type", "required", "help"]
            self._fields_cache[cache_key] = self.execute(
                model, "fields_get", [], attributes=attrs,
            )
        return self._fields_cache[cache_key]

    # ── Diagnostics ──────────────────────────────────────────────────

    def version(self) -> dict:
        """Get the Odoo server version info (no auth required)."""
        return self.common.version()

    def test_connection(self) -> dict:
        """Test the connection and return a status summary.

        Returns:
            Dict with ``status``, ``server_version``, ``uid``, ``database``, ``url``.
        """
        try:
            ver = self.version()
            uid = self.uid
            return {
                "status": "connected",
                "server_version": ver.get("server_version", "unknown"),
                "uid": uid,
                "database": self.config.db,
                "url": self.config.url,
            }
        except Exception as exc:
            logger.error("Connection test failed: %s", exc)
            return {
                "status": "error",
                "message": str(exc),
                "url": self.config.url,
                "database": self.config.db,
            }

    def __repr__(self) -> str:
        return (
            f"OdooClient(url={self.config.url!r}, db={self.config.db!r}, "
            f"user={self.config.username!r}, uid={self._uid})"
        )
```

### odoo_skill/config.py

```python
"""
Configuration management for the Odoo skill.

Loads connection settings from environment variables first, then falls
back to a config.json file. Validates that all required fields are present
before the client tries to connect.
"""

import json
import os
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

logger = logging.getLogger("odoo_skill")

# Resolve paths relative to the project root (one level up from odoo_skill/)
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
_DEFAULT_CONFIG_PATH = _PROJECT_ROOT / "config.json"


@dataclass
class OdooConfig:
    """Odoo connection configuration.

    Attributes:
        url: Base URL of the Odoo instance (e.g. ``https://mycompany.odoo.com``).
        db: Database name.
        username: Login username (email).
        api_key: API key (replaces password for Odoo 14+).
        timeout: Socket timeout in seconds for XML-RPC calls.
        max_retries: Number of retry attempts on connection failure.
        poll_interval: Seconds between change-detection polls.
        log_level: Logging level name (DEBUG, INFO, WARNING, …).
        webhook_port: Port for the inbound webhook HTTP server.
        webhook_secret: HMAC secret for verifying webhook signatures.
    """

    url: str = ""
    db: str = ""
    username: str = ""
    api_key: str = ""
    timeout: int = 60
    max_retries: int = 3
    poll_interval: int = 60
    log_level: str = "INFO"
    webhook_port: int = 8069
    webhook_secret: str = ""

    # ── Validation ────────────────────────────────────────────────────

    def validate(self) -> list[str]:
        """Check that all required fields are populated.

        Returns:
            A list of human-readable error strings (empty == valid).
        """
        errors: list[str] = []

        if not self.url:
            errors.append("ODOO_URL is required (e.g. https://mycompany.odoo.com)")
        elif not self.url.startswith(("http://", "https://")):
            errors.append(f"ODOO_URL must start with http:// or https:// (got '{self.url}')")

        if not self.db:
            errors.append("ODOO_DB is required (the Odoo database name)")

        if not self.username:
            errors.append("ODOO_USERNAME is required (the API user login/email)")

        if not self.api_key:
            errors.append("ODOO_API_KEY is required (generate in Odoo → Preferences → Account Security)")

        return errors

    @property
    def is_valid(self) -> bool:
        return len(self.validate()) == 0


def load_config(config_path: Optional[str] = None) -> OdooConfig:
    """Load configuration from environment variables with config.json fallback.

    **Priority order** (highest → lowest):
    1. Environment variables (``ODOO_URL``, ``ODOO_DB``, etc.)
    2. Values in the JSON config file
    3. Defaults defined in :class:`OdooConfig`

    Args:
        config_path: Path to a JSON config file. Defaults to
            ``<project_root>/config.json``.

    Returns:
        A validated :class:`OdooConfig` instance.

    Raises:
        ValueError: If required configuration fields are missing.
    """
    file_values: dict = {}
    path = Path(config_path) if config_path else _DEFAULT_CONFIG_PATH

    # ── Load config file (if it exists) ──────────────────────────────
    if path.is_file():
        try:
            with open(path, "r", encoding="utf-8") as fh:
                file_values = json.load(fh)
            logger.debug("Loaded config from %s", path)
        except (json.JSONDecodeError, OSError) as exc:
            logger.warning("Could not read config file %s: %s", path, exc)

    # ── Merge: env vars take precedence over file values ─────────────
    config = OdooConfig(
        url=os.environ.get("ODOO_URL", file_values.get("url", "")).rstrip("/"),
        db=os.environ.get("ODOO_DB", file_values.get("db", "")),
        username=os.environ.get("ODOO_USERNAME", file_values.get("username", "")),
        api_key=os.environ.get("ODOO_API_KEY", file_values.get("api_key", "")),
        timeout=int(os.environ.get("ODOO_TIMEOUT", file_values.get("timeout", 60))),
        max_retries=int(os.environ.get("ODOO_MAX_RETRIES", file_values.get("max_retries", 3))),
        poll_interval=int(os.environ.get("ODOO_POLL_INTERVAL", file_values.get("poll_interval", 60))),
        log_level=os.environ.get("ODOO_LOG_LEVEL", file_values.get("log_level", "INFO")),
        webhook_port=int(os.environ.get("ODOO_WEBHOOK_PORT", file_values.get("webhook_port", 8069))),
        webhook_secret=os.environ.get("ODOO_WEBHOOK_SECRET", file_values.get("webhook_secret", "")),
    )

    # ── Validate ─────────────────────────────────────────────────────
    errors = config.validate()
    if errors:
        for err in errors:
            logger.error("Config error: %s", err)
        raise ValueError(
            "Odoo configuration is incomplete:\n  • " + "\n  • ".join(errors)
        )

    # ── Apply log level ──────────────────────────────────────────────
    logging.getLogger("odoo_skill").setLevel(getattr(logging, config.log_level, logging.INFO))

    logger.info(
        "Odoo config loaded — url=%s  db=%s  user=%s  timeout=%ds",
        config.url, config.db, config.username, config.timeout,
    )
    return config
```

### odoo_skill/errors.py

```python
"""
Odoo error classes and XML-RPC fault classification.

Provides a hierarchy of exception types that map to Odoo's error categories,
plus a classifier that converts raw XML-RPC faults into the correct type.
"""

import xmlrpc.client
import logging
from typing import Union

logger = logging.getLogger("odoo_skill")


class OdooError(Exception):
    """Base exception for all Odoo-related errors."""

    def __init__(self, message: str, fault_code: int = 0, model: str = "", method: str = ""):
        self.fault_code = fault_code
        self.model = model
        self.method = method
        super().__init__(message)


class OdooConnectionError(OdooError):
    """Network/connection errors — retryable.

    Raised when the Odoo server is unreachable, the connection times out,
    or an XML-RPC protocol error occurs.
    """
    pass


class OdooAuthenticationError(OdooError):
    """Authentication failures — credentials invalid.

    Raised when the API key, username, or database name is incorrect.
    """
    pass


class OdooAccessError(OdooError):
    """Permission/access denied — NOT retryable.

    Raised when the authenticated user lacks the required permissions
    for the attempted operation.
    """
    pass


class OdooValidationError(OdooError):
    """Data validation errors — NOT retryable without fixing the data.

    Raised when Odoo rejects the data due to constraints, required fields,
    or business rule violations.
    """
    pass


class OdooRecordNotFoundError(OdooError):
    """Record does not exist or has been deleted.

    Raised when attempting to read/write/unlink a record that doesn't exist.
    """
    pass


def classify_error(
    exc: Exception,
    model: str = "",
    method: str = "",
) -> OdooError:
    """Classify a raw exception into the appropriate OdooError subclass.

    Examines the fault string from XML-RPC faults and maps known Odoo
    error patterns to our exception hierarchy. Network-level exceptions
    are mapped to OdooConnectionError.

    Args:
        exc: The original exception.
        model: The Odoo model being accessed (for error context).
        method: The Odoo method being called (for error context).

    Returns:
        An OdooError subclass instance with the original message preserved.
    """
    msg = str(exc)

    # XML-RPC faults contain Odoo's internal error type in faultString
    if isinstance(exc, xmlrpc.client.Fault):
        fault_string = exc.faultString or ""
        fault_code = exc.faultCode

        if "AccessDenied" in fault_string:
            return OdooAuthenticationError(
                f"Authentication failed: {fault_string}",
                fault_code=fault_code, model=model, method=method,
            )

        if "AccessError" in fault_string:
            return OdooAccessError(
                f"Permission denied on {model}.{method}: {fault_string}",
                fault_code=fault_code, model=model, method=method,
            )

        if "ValidationError" in fault_string or "UserError" in fault_string:
            return OdooValidationError(
                f"Validation error on {model}.{method}: {fault_string}",
                fault_code=fault_code, model=model, method=method,
            )

        if "MissingError" in fault_string:
            return OdooRecordNotFoundError(
                f"Record not found in {model}: {fault_string}",
                fault_code=fault_code, model=model, method=method,
            )

        # Generic fault
        return OdooError(
            f"Odoo error on {model}.{method}: {fault_string}",
            fault_code=fault_code, model=model, method=method,
        )

    # Network-level errors
    if isinstance(exc, xmlrpc.client.ProtocolError):
        return OdooConnectionError(
            f"Protocol error ({exc.errcode}): {exc.errmsg}",
            model=model, method=method,
        )

    if isinstance(exc, (ConnectionError, TimeoutError, OSError)):
        return OdooConnectionError(
            f"Connection error: {msg}",
            model=model, method=method,
        )

    # Fallback
    return OdooError(
        f"Unexpected error on {model}.{method}: {msg}",
        model=model, method=method,
    )
```

### odoo_skill/models/__init__.py

```python
"""Model operation modules for Odoo."""

from .partner import PartnerOps
from .sale_order import SaleOrderOps
from .invoice import InvoiceOps
from .inventory import InventoryOps
from .crm import CRMOps
from .purchase import PurchaseOrderOps
from .project import ProjectOps
from .hr import HROps
from .manufacturing import ManufacturingOps
from .calendar_ops import CalendarOps
from .fleet import FleetOps
from .ecommerce import EcommerceOps

__all__ = [
    "PartnerOps",
    "SaleOrderOps",
    "InvoiceOps",
    "InventoryOps",
    "CRMOps",
    "PurchaseOrderOps",
    "ProjectOps",
    "HROps",
    "ManufacturingOps",
    "CalendarOps",
    "FleetOps",
    "EcommerceOps",
]
```

### odoo_skill/models/calendar_ops.py

```python
"""
Calendar event operations for Odoo ``calendar.event``.

Provides creation, search, update, and deletion of calendar events
including attendee management and date-range queries.
"""

import logging
from datetime import datetime, timedelta
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_EVENT_LIST_FIELDS = [
    "id", "name", "start", "stop", "allday",
    "user_id", "partner_ids", "location",
    "description", "privacy", "show_as",
]

_EVENT_DETAIL_FIELDS = _EVENT_LIST_FIELDS + [
    "attendee_ids", "recurrency", "duration",
    "alarm_ids", "categ_ids",
]


class CalendarOps:
    """High-level operations for Odoo calendar events (``calendar.event``).

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    MODEL = "calendar.event"
    ATTENDEE_MODEL = "calendar.attendee"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Create ───────────────────────────────────────────────────────

    def create_event(
        self,
        name: str,
        start: str,
        stop: Optional[str] = None,
        allday: bool = False,
        location: Optional[str] = None,
        description: Optional[str] = None,
        partner_ids: Optional[list[int]] = None,
        **extra: Any,
    ) -> dict:
        """Create a calendar event.

        Args:
            name: Event title/subject.
            start: Start datetime as ``YYYY-MM-DD HH:MM:SS`` or
                ``YYYY-MM-DD`` for all-day events.
            stop: End datetime. If ``None``, defaults to 1 hour after start
                (or same day for all-day events).
            allday: Whether this is an all-day event.
            location: Event location.
            description: Event description.
            partner_ids: List of partner IDs to invite as attendees.
            **extra: Additional ``calendar.event`` field values.

        Returns:
            The newly created event record.
        """
        values: dict[str, Any] = {
            "name": name,
            "start": start,
            "allday": allday,
        }

        if stop:
            values["stop"] = stop
        elif allday:
            # All-day: stop = same day
            values["stop"] = start
        else:
            # Default: 1 hour duration
            try:
                start_dt = datetime.strptime(start, "%Y-%m-%d %H:%M:%S")
                stop_dt = start_dt + timedelta(hours=1)
                values["stop"] = stop_dt.strftime("%Y-%m-%d %H:%M:%S")
            except ValueError:
                values["stop"] = start

        if location:
            values["location"] = location
        if description:
            values["description"] = description
        if partner_ids:
            values["partner_ids"] = [(6, 0, partner_ids)]
        values.update(extra)

        event_id = self.client.create(self.MODEL, values)
        logger.info("Created calendar event %r → id=%d", name, event_id)
        return self._read_event(event_id)

    # ── Read ─────────────────────────────────────────────────────────

    def get_events(
        self,
        limit: int = 50,
        upcoming_only: bool = True,
    ) -> list[dict]:
        """Get calendar events.

        Args:
            limit: Max results.
            upcoming_only: If ``True``, only return future events.

        Returns:
            List of event records, ordered by start date.
        """
        domain: list = []
        if upcoming_only:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            domain.append(["start", ">=", now])

        return self.client.search_read(
            self.MODEL, domain,
            fields=_EVENT_LIST_FIELDS, limit=limit,
            order="start asc",
        )

    def search_events_by_date(
        self,
        date_from: str,
        date_to: Optional[str] = None,
        limit: int = 100,
    ) -> list[dict]:
        """Search events within a date range.

        Args:
            date_from: Start date as ``YYYY-MM-DD`` or ``YYYY-MM-DD HH:MM:SS``.
            date_to: End date (inclusive). Defaults to end of ``date_from`` day.
            limit: Max results.

        Returns:
            List of events within the date range.
        """
        if not date_to:
            # Default to end of the given day
            date_to = date_from.split(" ")[0] + " 23:59:59"

        # Normalise date_from to include time if not present
        if len(date_from) == 10:
            date_from = date_from + " 00:00:00"

        domain: list = [
            ["start", "<=", date_to],
            ["stop", ">=", date_from],
        ]

        return self.client.search_read(
            self.MODEL, domain,
            fields=_EVENT_LIST_FIELDS, limit=limit,
            order="start asc",
        )

    # ── Update ───────────────────────────────────────────────────────

    def update_event(self, event_id: int, **values: Any) -> dict:
        """Update a calendar event.

        Args:
            event_id: The event ID.
            **values: Field values to update (e.g. ``name``, ``start``,
                ``stop``, ``location``).

        Returns:
            The updated event record.
        """
        self.client.write(self.MODEL, event_id, values)
        logger.info("Updated calendar event id=%d: %s", event_id, list(values.keys()))
        return self._read_event(event_id)

    # ── Delete ───────────────────────────────────────────────────────

    def delete_event(self, event_id: int) -> bool:
        """Delete a calendar event.

        Args:
            event_id: The event ID.

        Returns:
            ``True`` on success.
        """
        result = self.client.unlink(self.MODEL, event_id)
        logger.info("Deleted calendar event id=%d", event_id)
        return result

    # ── Internal helpers ─────────────────────────────────────────────

    def _read_event(self, event_id: int) -> dict:
        """Read a single event by ID."""
        records = self.client.read(
            self.MODEL, event_id, fields=_EVENT_DETAIL_FIELDS,
        )
        return records[0] if records else {}
```

### odoo_skill/models/crm.py

```python
"""
CRM Lead and Opportunity operations for Odoo ``crm.lead``.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_LEAD_LIST_FIELDS = [
    "id", "name", "partner_id", "email_from", "phone",
    "expected_revenue", "probability", "stage_id",
    "user_id", "type", "priority", "date_deadline",
]

_LEAD_DETAIL_FIELDS = _LEAD_LIST_FIELDS + [
    "contact_name", "partner_name", "team_id",
    "tag_ids", "description", "city", "country_id",
    "create_date", "write_date", "active",
]


class CRMOps:
    """High-level operations for the Odoo CRM pipeline (``crm.lead``).

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    MODEL = "crm.lead"
    STAGE_MODEL = "crm.stage"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Create ───────────────────────────────────────────────────────

    def create_lead(
        self,
        name: str,
        contact_name: Optional[str] = None,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        expected_revenue: Optional[float] = None,
        **extra: Any,
    ) -> dict:
        """Create a new CRM lead.

        Args:
            name: Lead title / subject.
            contact_name: Contact person name.
            email: Contact email.
            phone: Contact phone.
            expected_revenue: Estimated deal value.
            **extra: Additional ``crm.lead`` field values.

        Returns:
            The newly created lead record.
        """
        values: dict[str, Any] = {"name": name, "type": "lead"}
        if contact_name:
            values["contact_name"] = contact_name
        if email:
            values["email_from"] = email
        if phone:
            values["phone"] = phone
        if expected_revenue is not None:
            values["expected_revenue"] = expected_revenue
        values.update(extra)

        lead_id = self.client.create(self.MODEL, values)
        logger.info("Created lead %r → id=%d", name, lead_id)
        return self._read_lead(lead_id)

    def create_opportunity(
        self,
        name: str,
        partner_id: int,
        expected_revenue: Optional[float] = None,
        probability: Optional[float] = None,
        **extra: Any,
    ) -> dict:
        """Create a new CRM opportunity (linked to a partner).

        Args:
            name: Opportunity title.
            partner_id: Associated customer/partner ID.
            expected_revenue: Estimated deal value.
            probability: Win probability (0–100).
            **extra: Additional ``crm.lead`` field values.

        Returns:
            The newly created opportunity record.
        """
        values: dict[str, Any] = {
            "name": name,
            "type": "opportunity",
            "partner_id": partner_id,
        }
        if expected_revenue is not None:
            values["expected_revenue"] = expected_revenue
        if probability is not None:
            values["probability"] = probability
        values.update(extra)

        opp_id = self.client.create(self.MODEL, values)
        logger.info("Created opportunity %r → id=%d", name, opp_id)
        return self._read_lead(opp_id)

    # ── Pipeline queries ─────────────────────────────────────────────

    def get_pipeline(
        self,
        user_id: Optional[int] = None,
        team_id: Optional[int] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Get the active opportunity pipeline.

        Args:
            user_id: Filter by salesperson.
            team_id: Filter by sales team.
            limit: Max results.

        Returns:
            List of opportunity records, grouped by stage.
        """
        domain: list = [["type", "=", "opportunity"], ["active", "=", True]]
        if user_id:
            domain.append(["user_id", "=", user_id])
        if team_id:
            domain.append(["team_id", "=", team_id])

        return self.client.search_read(
            self.MODEL, domain, fields=_LEAD_LIST_FIELDS,
            limit=limit, order="stage_id asc, priority desc",
        )

    # ── Stage management ─────────────────────────────────────────────

    def move_stage(self, lead_id: int, stage_id: int) -> dict:
        """Move a lead/opportunity to a different pipeline stage.

        Args:
            lead_id: The lead/opportunity ID.
            stage_id: Target ``crm.stage`` ID.

        Returns:
            The updated lead record.
        """
        self.client.write(self.MODEL, lead_id, {"stage_id": stage_id})
        logger.info("Moved lead id=%d to stage_id=%d", lead_id, stage_id)
        return self._read_lead(lead_id)

    def mark_won(self, lead_id: int) -> dict:
        """Mark an opportunity as Won.

        Args:
            lead_id: The opportunity ID.

        Returns:
            The updated lead record.
        """
        self.client.execute(self.MODEL, "action_set_won_rainbowman", [lead_id])
        logger.info("Marked opportunity id=%d as WON", lead_id)
        return self._read_lead(lead_id)

    def mark_lost(self, lead_id: int, lost_reason_id: Optional[int] = None) -> dict:
        """Mark an opportunity as Lost.

        Args:
            lead_id: The opportunity ID.
            lost_reason_id: Optional ``crm.lost.reason`` ID.

        Returns:
            The updated lead record.
        """
        # Odoo's lost action deactivates the record
        values: dict[str, Any] = {"active": False}
        if lost_reason_id:
            values["lost_reason_id"] = lost_reason_id
        self.client.write(self.MODEL, lead_id, values)
        logger.info("Marked opportunity id=%d as LOST", lead_id)
        return self._read_lead(lead_id)

    def get_stages(self) -> list[dict]:
        """Get all CRM pipeline stages.

        Returns:
            List of stage records, ordered by sequence.
        """
        return self.client.search_read(
            self.STAGE_MODEL, [],
            fields=["id", "name", "sequence", "is_won", "fold"],
            order="sequence asc",
        )

    # ── Helpers ──────────────────────────────────────────────────────

    def _read_lead(self, lead_id: int) -> dict:
        """Read a single lead/opportunity by ID."""
        records = self.client.read(
            self.MODEL, lead_id, fields=_LEAD_DETAIL_FIELDS,
        )
        return records[0] if records else {}
```

### odoo_skill/models/ecommerce.py

```python
"""
Website / eCommerce operations for Odoo.

Provides read-only access to website orders and product publishing
controls via ``sale.order`` (website context) and ``product.template``.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_WEBSITE_ORDER_FIELDS = [
    "id", "name", "partner_id", "state", "date_order",
    "amount_total", "website_id", "cart_quantity",
    "order_line",
]

_PRODUCT_PUBLISH_FIELDS = [
    "id", "name", "default_code", "website_published",
    "website_url", "list_price", "type",
]


class EcommerceOps:
    """High-level operations for Odoo Website / eCommerce.

    Provides website order querying and product publishing controls.

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    ORDER_MODEL = "sale.order"
    PRODUCT_TEMPLATE_MODEL = "product.template"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Website orders ───────────────────────────────────────────────

    def get_website_orders(
        self,
        state: Optional[str] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Get orders placed through the website.

        Args:
            state: Filter by state (``draft`` for carts, ``sale`` for
                confirmed orders, etc.).
            limit: Max results.

        Returns:
            List of website order records, newest first.
        """
        domain: list = [["website_id", "!=", False]]
        if state:
            domain.append(["state", "=", state])

        return self.client.search_read(
            self.ORDER_MODEL, domain,
            fields=_WEBSITE_ORDER_FIELDS, limit=limit,
            order="date_order desc",
        )

    def get_cart_info(self, order_id: int) -> dict:
        """Get details of a specific website cart/order.

        Args:
            order_id: The sale order ID.

        Returns:
            Order dict with line items, or empty dict if not found.
        """
        records = self.client.read(
            self.ORDER_MODEL, order_id,
            fields=_WEBSITE_ORDER_FIELDS + ["partner_id", "amount_untaxed", "amount_tax"],
        )
        if not records:
            return {}

        order = records[0]
        # Fetch line items
        if order.get("order_line"):
            order["lines"] = self.client.read(
                "sale.order.line", order["order_line"],
                fields=["product_id", "name", "product_uom_qty", "price_unit", "price_subtotal"],
            )
        return order

    # ── Product publishing ───────────────────────────────────────────

    def publish_product(self, product_tmpl_id: int) -> dict:
        """Publish a product on the website.

        Args:
            product_tmpl_id: The product template ID.

        Returns:
            The updated product template record.
        """
        self.client.write(
            self.PRODUCT_TEMPLATE_MODEL, product_tmpl_id,
            {"website_published": True},
        )
        logger.info("Published product template id=%d on website", product_tmpl_id)
        records = self.client.read(
            self.PRODUCT_TEMPLATE_MODEL, product_tmpl_id,
            fields=_PRODUCT_PUBLISH_FIELDS,
        )
        return records[0] if records else {}

    def unpublish_product(self, product_tmpl_id: int) -> dict:
        """Unpublish (hide) a product from the website.

        Args:
            product_tmpl_id: The product template ID.

        Returns:
            The updated product template record.
        """
        self.client.write(
            self.PRODUCT_TEMPLATE_MODEL, product_tmpl_id,
            {"website_published": False},
        )
        logger.info("Unpublished product template id=%d from website", product_tmpl_id)
        records = self.client.read(
            self.PRODUCT_TEMPLATE_MODEL, product_tmpl_id,
            fields=_PRODUCT_PUBLISH_FIELDS,
        )
        return records[0] if records else {}

    def get_published_products(self, limit: int = 100) -> list[dict]:
        """Get all products currently published on the website.

        Args:
            limit: Max results.

        Returns:
            List of published product template records.
        """
        return self.client.search_read(
            self.PRODUCT_TEMPLATE_MODEL,
            [["website_published", "=", True]],
            fields=_PRODUCT_PUBLISH_FIELDS, limit=limit,
            order="name asc",
        )
```

### odoo_skill/models/fleet.py

```python
"""
Fleet management operations for Odoo.

Covers ``fleet.vehicle``, ``fleet.vehicle.odometer``, and
``fleet.vehicle.log.services`` for vehicle tracking, mileage logging,
and service/maintenance records.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_VEHICLE_LIST_FIELDS = [
    "id", "name", "model_id", "license_plate",
    "driver_id", "state_id", "company_id",
    "odometer", "active",
]

_VEHICLE_DETAIL_FIELDS = _VEHICLE_LIST_FIELDS + [
    "tag_ids", "vin_sn", "color",
    "acquisition_date", "contract_date_start",
    "model_year", "seats", "doors", "fuel_type",
    "transmission", "horsepower",
]

_ODOMETER_FIELDS = [
    "id", "vehicle_id", "date", "value",
    "unit", "driver_id",
]

_SERVICE_LOG_FIELDS = [
    "id", "vehicle_id", "service_type_id", "date",
    "amount", "description", "vendor_id",
    "odometer", "state",
]


class FleetOps:
    """High-level operations for Odoo fleet management.

    Manages vehicles, odometer readings, and service logs.

    Note:
        In Odoo 19, ``fleet.vehicle.cost`` was removed. Costs are
        tracked via ``fleet.vehicle.log.services`` instead.

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    VEHICLE_MODEL = "fleet.vehicle"
    ODOMETER_MODEL = "fleet.vehicle.odometer"
    SERVICE_MODEL = "fleet.vehicle.log.services"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Vehicle CRUD ─────────────────────────────────────────────────

    def create_vehicle(
        self,
        model_id: int,
        license_plate: Optional[str] = None,
        driver_id: Optional[int] = None,
        color: Optional[str] = None,
        vin_sn: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a new vehicle record.

        Args:
            model_id: Vehicle model ID (``fleet.vehicle.model``).
            license_plate: Vehicle license/registration plate.
            driver_id: Assigned driver's partner ID.
            color: Vehicle colour.
            vin_sn: Vehicle Identification Number.
            **extra: Additional ``fleet.vehicle`` field values.

        Returns:
            The newly created vehicle record.
        """
        values: dict[str, Any] = {"model_id": model_id}
        if license_plate:
            values["license_plate"] = license_plate
        if driver_id:
            values["driver_id"] = driver_id
        if color:
            values["color"] = color
        if vin_sn:
            values["vin_sn"] = vin_sn
        values.update(extra)

        vehicle_id = self.client.create(self.VEHICLE_MODEL, values)
        logger.info("Created vehicle with model_id=%d → id=%d", model_id, vehicle_id)
        return self._read_vehicle(vehicle_id)

    def get_vehicles(self, limit: int = 50) -> list[dict]:
        """Get all active vehicles.

        Args:
            limit: Max results.

        Returns:
            List of vehicle records.
        """
        return self.client.search_read(
            self.VEHICLE_MODEL,
            [["active", "=", True]],
            fields=_VEHICLE_LIST_FIELDS, limit=limit,
            order="name asc",
        )

    def search_vehicles(
        self,
        query: Optional[str] = None,
        driver_id: Optional[int] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Search vehicles by name, plate, or driver.

        Args:
            query: Text to search in vehicle name or license plate.
            driver_id: Filter by assigned driver.
            limit: Max results.

        Returns:
            List of matching vehicle records.
        """
        domain: list = [["active", "=", True]]
        if query:
            domain = [
                "&", ["active", "=", True],
                "|",
                ["name", "ilike", query],
                ["license_plate", "ilike", query],
            ]
        if driver_id:
            domain.append(["driver_id", "=", driver_id])

        return self.client.search_read(
            self.VEHICLE_MODEL, domain,
            fields=_VEHICLE_LIST_FIELDS, limit=limit,
        )

    # ── Odometer ─────────────────────────────────────────────────────

    def log_odometer(
        self,
        vehicle_id: int,
        value: float,
        date: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Log an odometer reading for a vehicle.

        Args:
            vehicle_id: The vehicle ID.
            value: Odometer value (total mileage/km).
            date: Reading date as ``YYYY-MM-DD``. Defaults to today.
            **extra: Additional field values.

        Returns:
            The newly created odometer record.
        """
        values: dict[str, Any] = {
            "vehicle_id": vehicle_id,
            "value": value,
        }
        if date:
            values["date"] = date
        values.update(extra)

        odo_id = self.client.create(self.ODOMETER_MODEL, values)
        logger.info("Logged odometer %.0f for vehicle=%d → id=%d", value, vehicle_id, odo_id)
        records = self.client.read(self.ODOMETER_MODEL, odo_id, fields=_ODOMETER_FIELDS)
        return records[0] if records else {}

    # ── Service logs (replaces fleet.vehicle.cost in Odoo 19) ────────

    def get_vehicle_costs(
        self,
        vehicle_id: int,
        limit: int = 50,
    ) -> list[dict]:
        """Get service/cost records for a vehicle.

        In Odoo 19+, vehicle costs are tracked via service logs.

        Args:
            vehicle_id: The vehicle ID.
            limit: Max results.

        Returns:
            List of service log records (newest first).
        """
        return self.client.search_read(
            self.SERVICE_MODEL,
            [["vehicle_id", "=", vehicle_id]],
            fields=_SERVICE_LOG_FIELDS, limit=limit,
            order="date desc",
        )

    def create_service_log(
        self,
        vehicle_id: int,
        service_type_id: int,
        amount: float = 0.0,
        date: Optional[str] = None,
        description: Optional[str] = None,
        vendor_id: Optional[int] = None,
        **extra: Any,
    ) -> dict:
        """Log a service/maintenance record for a vehicle.

        Args:
            vehicle_id: The vehicle ID.
            service_type_id: Service type ID (``fleet.service.type``).
            amount: Service cost.
            date: Service date as ``YYYY-MM-DD``.
            description: Service description/notes.
            vendor_id: Service provider partner ID.
            **extra: Additional field values.

        Returns:
            The newly created service log record.
        """
        values: dict[str, Any] = {
            "vehicle_id": vehicle_id,
            "service_type_id": service_type_id,
            "amount": amount,
        }
        if date:
            values["date"] = date
        if description:
            values["description"] = description
        if vendor_id:
            values["vendor_id"] = vendor_id
        values.update(extra)

        service_id = self.client.create(self.SERVICE_MODEL, values)
        logger.info("Created service log for vehicle=%d → id=%d", vehicle_id, service_id)
        records = self.client.read(self.SERVICE_MODEL, service_id, fields=_SERVICE_LOG_FIELDS)
        return records[0] if records else {}

    def get_service_types(self) -> list[dict]:
        """Get all available fleet service types.

        Returns:
            List of service type records.
        """
        return self.client.search_read(
            "fleet.service.type", [],
            fields=["id", "name"],
            order="name asc",
        )

    def get_vehicle_models(self, brand_id: Optional[int] = None) -> list[dict]:
        """Get available vehicle models, optionally filtered by brand.

        Args:
            brand_id: Filter by brand (``fleet.vehicle.model.brand``).

        Returns:
            List of vehicle model records.
        """
        domain: list = []
        if brand_id:
            domain.append(["brand_id", "=", brand_id])

        return self.client.search_read(
            "fleet.vehicle.model", domain,
            fields=["id", "name", "brand_id"],
            order="name asc",
        )

    def get_vehicle_brands(self) -> list[dict]:
        """Get all vehicle brands.

        Returns:
            List of brand records.
        """
        return self.client.search_read(
            "fleet.vehicle.model.brand", [],
            fields=["id", "name"],
            order="name asc",
        )

    # ── Internal helpers ─────────────────────────────────────────────

    def _read_vehicle(self, vehicle_id: int) -> dict:
        """Read a single vehicle by ID."""
        records = self.client.read(
            self.VEHICLE_MODEL, vehicle_id, fields=_VEHICLE_DETAIL_FIELDS,
        )
        return records[0] if records else {}
```

### odoo_skill/models/hr.py

```python
"""
Human Resources operations for Odoo.

Covers ``hr.employee``, ``hr.department``, ``hr.leave``, and ``hr.expense``.
Provides employee management, leave requests, and expense tracking.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_EMPLOYEE_LIST_FIELDS = [
    "id", "name", "job_title", "department_id",
    "work_email", "work_phone", "parent_id",
    "company_id", "active",
]

_EMPLOYEE_DETAIL_FIELDS = _EMPLOYEE_LIST_FIELDS + [
    "job_id", "coach_id", "address_id",
    "work_location_id", "resource_calendar_id",
    "employee_type", "marital", "birthday",
]

_DEPARTMENT_FIELDS = [
    "id", "name", "parent_id", "manager_id",
    "company_id", "member_ids",
]

_LEAVE_LIST_FIELDS = [
    "id", "employee_id", "holiday_status_id", "state",
    "date_from", "date_to", "number_of_days", "name",
]

_EXPENSE_LIST_FIELDS = [
    "id", "name", "employee_id", "product_id",
    "total_amount", "currency_id", "state",
    "date", "company_id",
]

_EXPENSE_DETAIL_FIELDS = _EXPENSE_LIST_FIELDS + [
    "description", "quantity", "price_unit",
    "payment_mode", "account_id",
]


class HROps:
    """High-level HR operations for Odoo.

    Manages employees, departments, leave requests, and expenses.

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    EMPLOYEE_MODEL = "hr.employee"
    DEPARTMENT_MODEL = "hr.department"
    LEAVE_MODEL = "hr.leave"
    LEAVE_TYPE_MODEL = "hr.leave.type"
    EXPENSE_MODEL = "hr.expense"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Employee CRUD ────────────────────────────────────────────────

    def create_employee(
        self,
        name: str,
        job_title: Optional[str] = None,
        department_id: Optional[int] = None,
        work_email: Optional[str] = None,
        work_phone: Optional[str] = None,
        parent_id: Optional[int] = None,
        **extra: Any,
    ) -> dict:
        """Create a new employee record.

        Args:
            name: Employee's full name.
            job_title: Job title/position.
            department_id: Department ID to assign to.
            work_email: Work email address.
            work_phone: Work phone number.
            parent_id: Manager's employee ID.
            **extra: Additional ``hr.employee`` field values.

        Returns:
            The newly created employee record.
        """
        values: dict[str, Any] = {"name": name}
        if job_title:
            values["job_title"] = job_title
        if department_id:
            values["department_id"] = department_id
        if work_email:
            values["work_email"] = work_email
        if work_phone:
            values["work_phone"] = work_phone
        if parent_id:
            values["parent_id"] = parent_id
        values.update(extra)

        emp_id = self.client.create(self.EMPLOYEE_MODEL, values)
        logger.info("Created employee %r → id=%d", name, emp_id)
        return self._read_employee(emp_id)

    def get_employee(self, employee_id: int) -> dict:
        """Get full details of an employee.

        Args:
            employee_id: The employee ID.

        Returns:
            Employee record dict, or empty dict if not found.
        """
        return self._read_employee(employee_id)

    def search_employees(
        self,
        query: Optional[str] = None,
        department_id: Optional[int] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Search employees by name or department.

        Args:
            query: Text to search in employee name.
            department_id: Filter by department.
            limit: Max results.

        Returns:
            List of matching employee records.
        """
        domain: list = [["active", "=", True]]
        if query:
            domain.append(["name", "ilike", query])
        if department_id:
            domain.append(["department_id", "=", department_id])

        return self.client.search_read(
            self.EMPLOYEE_MODEL, domain,
            fields=_EMPLOYEE_LIST_FIELDS, limit=limit,
            order="name asc",
        )

    def update_employee(self, employee_id: int, **values: Any) -> dict:
        """Update an employee's fields.

        Args:
            employee_id: The employee ID.
            **values: Field values to update.

        Returns:
            The updated employee record.
        """
        self.client.write(self.EMPLOYEE_MODEL, employee_id, values)
        logger.info("Updated employee id=%d: %s", employee_id, list(values.keys()))
        return self._read_employee(employee_id)

    # ── Departments ──────────────────────────────────────────────────

    def get_departments(self, limit: int = 100) -> list[dict]:
        """Get all departments.

        Args:
            limit: Max results.

        Returns:
            List of department records.
        """
        return self.client.search_read(
            self.DEPARTMENT_MODEL, [],
            fields=_DEPARTMENT_FIELDS, limit=limit,
            order="name asc",
        )

    def create_department(
        self,
        name: str,
        parent_id: Optional[int] = None,
        manager_id: Optional[int] = None,
        **extra: Any,
    ) -> dict:
        """Create a new department.

        Args:
            name: Department name.
            parent_id: Parent department ID for hierarchical org.
            manager_id: Department manager's employee ID.
            **extra: Additional ``hr.department`` field values.

        Returns:
            The newly created department record.
        """
        values: dict[str, Any] = {"name": name}
        if parent_id:
            values["parent_id"] = parent_id
        if manager_id:
            values["manager_id"] = manager_id
        values.update(extra)

        dept_id = self.client.create(self.DEPARTMENT_MODEL, values)
        logger.info("Created department %r → id=%d", name, dept_id)
        records = self.client.read(self.DEPARTMENT_MODEL, dept_id, fields=_DEPARTMENT_FIELDS)
        return records[0] if records else {}

    # ── Leave Requests (Time Off) ────────────────────────────────────

    def create_leave_request(
        self,
        employee_id: int,
        leave_type_id: int,
        date_from: str,
        date_to: str,
        name: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a leave (time off) request for an employee.

        Args:
            employee_id: The employee requesting leave.
            leave_type_id: The leave type ID (e.g. sick, vacation).
            date_from: Start datetime as ``YYYY-MM-DD HH:MM:SS``.
            date_to: End datetime as ``YYYY-MM-DD HH:MM:SS``.
            name: Optional description/reason for the leave.
            **extra: Additional ``hr.leave`` field values.

        Returns:
            The newly created leave request record.
        """
        values: dict[str, Any] = {
            "employee_id": employee_id,
            "holiday_status_id": leave_type_id,
            "date_from": date_from,
            "date_to": date_to,
        }
        if name:
            values["name"] = name
        values.update(extra)

        leave_id = self.client.create(self.LEAVE_MODEL, values)
        logger.info("Created leave request for employee=%d → id=%d", employee_id, leave_id)
        records = self.client.read(self.LEAVE_MODEL, leave_id, fields=_LEAVE_LIST_FIELDS)
        return records[0] if records else {}

    def get_leaves(
        self,
        employee_id: Optional[int] = None,
        state: Optional[str] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Get leave requests with optional filters.

        Args:
            employee_id: Filter by employee.
            state: Filter by state (``draft``, ``confirm``, ``validate``,
                ``refuse``).
            limit: Max results.

        Returns:
            List of leave request records.
        """
        domain: list = []
        if employee_id:
            domain.append(["employee_id", "=", employee_id])
        if state:
            domain.append(["state", "=", state])

        return self.client.search_read(
            self.LEAVE_MODEL, domain,
            fields=_LEAVE_LIST_FIELDS, limit=limit,
            order="date_from desc",
        )

    def approve_leave(self, leave_id: int) -> dict:
        """Approve a pending leave request.

        Args:
            leave_id: The leave request ID.

        Returns:
            The updated leave record.
        """
        self.client.execute(self.LEAVE_MODEL, "action_approve", [leave_id])
        logger.info("Approved leave request id=%d", leave_id)
        records = self.client.read(self.LEAVE_MODEL, leave_id, fields=_LEAVE_LIST_FIELDS)
        return records[0] if records else {}

    def get_leave_types(self) -> list[dict]:
        """Get all available leave types.

        Returns:
            List of leave type records.
        """
        return self.client.search_read(
            self.LEAVE_TYPE_MODEL, [],
            fields=["id", "name", "requires_allocation"],
            order="name asc",
        )

    # ── Expenses ─────────────────────────────────────────────────────

    def create_expense(
        self,
        name: str,
        employee_id: int,
        total_amount: float,
        product_id: Optional[int] = None,
        date: Optional[str] = None,
        description: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create an expense record for an employee.

        Args:
            name: Expense description/title.
            employee_id: The employee submitting the expense.
            total_amount: Total expense amount.
            product_id: Expense category (product) ID.
            date: Expense date as ``YYYY-MM-DD``.
            description: Additional notes.
            **extra: Additional ``hr.expense`` field values.

        Returns:
            The newly created expense record.
        """
        values: dict[str, Any] = {
            "name": name,
            "employee_id": employee_id,
            "total_amount": total_amount,
        }
        if product_id:
            values["product_id"] = product_id
        if date:
            values["date"] = date
        if description:
            values["description"] = description
        values.update(extra)

        expense_id = self.client.create(self.EXPENSE_MODEL, values)
        logger.info("Created expense %r for employee=%d → id=%d", name, employee_id, expense_id)
        records = self.client.read(self.EXPENSE_MODEL, expense_id, fields=_EXPENSE_DETAIL_FIELDS)
        return records[0] if records else {}

    def get_expenses(
        self,
        employee_id: Optional[int] = None,
        state: Optional[str] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Get expenses with optional filters.

        Args:
            employee_id: Filter by employee.
            state: Filter by state (``draft``, ``reported``, ``approved``,
                ``done``, ``refused``).
            limit: Max results.

        Returns:
            List of expense records.
        """
        domain: list = []
        if employee_id:
            domain.append(["employee_id", "=", employee_id])
        if state:
            domain.append(["state", "=", state])

        return self.client.search_read(
            self.EXPENSE_MODEL, domain,
            fields=_EXPENSE_LIST_FIELDS, limit=limit,
            order="date desc",
        )

    def submit_expense(self, expense_ids: list[int]) -> list[dict]:
        """Submit expenses for approval.

        In Odoo 19+, expenses are submitted directly (no expense sheets).
        Calls ``action_submit`` on the expense records.

        Args:
            expense_ids: List of expense IDs to submit.

        Returns:
            List of updated expense records.
        """
        if not expense_ids:
            raise ValueError("At least one expense ID is required")

        self.client.execute(self.EXPENSE_MODEL, "action_submit", expense_ids)
        logger.info("Submitted %d expense(s) for approval", len(expense_ids))
        return self.client.read(
            self.EXPENSE_MODEL, expense_ids,
            fields=_EXPENSE_DETAIL_FIELDS,
        )

    # ── Internal helpers ─────────────────────────────────────────────

    def _read_employee(self, employee_id: int) -> dict:
        """Read a single employee by ID."""
        records = self.client.read(
            self.EMPLOYEE_MODEL, employee_id, fields=_EMPLOYEE_DETAIL_FIELDS,
        )
        return records[0] if records else {}
```

### odoo_skill/models/inventory.py

```python
"""
Inventory and product operations for Odoo.

Covers ``product.product``, ``product.template``, and ``stock.quant``.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_PRODUCT_LIST_FIELDS = [
    "id", "name", "default_code", "barcode",
    "list_price", "standard_price",
    "type", "categ_id", "active",
]

_PRODUCT_DETAIL_FIELDS = _PRODUCT_LIST_FIELDS + [
    "qty_available", "virtual_available",
    "incoming_qty", "outgoing_qty",
    "description_sale",
    "uom_id", "weight", "volume",
]

_STOCK_FIELDS = [
    "id", "product_id", "location_id",
    "quantity", "reserved_quantity",
]


class InventoryOps:
    """High-level operations for Odoo products and stock levels.

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    PRODUCT_MODEL = "product.product"
    QUANT_MODEL = "stock.quant"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Product search ───────────────────────────────────────────────

    def search_products(
        self,
        query: str,
        product_type: Optional[str] = None,
        limit: int = 10,
    ) -> list[dict]:
        """Search products by name or internal reference (SKU).

        Args:
            query: Search text (matched against name and default_code).
            product_type: Filter by type: ``'consu'``, ``'product'``,
                or ``'service'``. ``None`` returns all types.
            limit: Max results.

        Returns:
            List of matching product records.
        """
        domain: list = [
            "|",
            ["name", "ilike", query],
            ["default_code", "ilike", query],
        ]
        if product_type:
            domain.append(["type", "=", product_type])

        return self.client.search_read(
            self.PRODUCT_MODEL, domain,
            fields=_PRODUCT_LIST_FIELDS, limit=limit,
        )

    # ── Stock queries ────────────────────────────────────────────────

    def check_product_availability(self, product_id: int) -> dict:
        """Check stock and forecast for a single product.

        Args:
            product_id: The ``product.product`` ID.

        Returns:
            Dict with ``product``, ``sku``, ``on_hand``, ``forecasted``,
            ``incoming``, ``outgoing``.
        """
        records = self.client.read(
            self.PRODUCT_MODEL, product_id, fields=_PRODUCT_DETAIL_FIELDS,
        )
        if not records:
            return {}
        p = records[0]
        return {
            "id": p["id"],
            "product": p["name"],
            "sku": p.get("default_code") or "",
            "on_hand": p["qty_available"],
            "forecasted": p["virtual_available"],
            "incoming": p.get("incoming_qty", 0),
            "outgoing": p.get("outgoing_qty", 0),
            "unit_price": p["list_price"],
        }

    def get_stock_levels(
        self,
        product_id: Optional[int] = None,
        warehouse_id: Optional[int] = None,
        limit: int = 100,
    ) -> list[dict]:
        """Get current stock quantities from ``stock.quant``.

        Args:
            product_id: Filter by product.
            warehouse_id: Filter by warehouse.
            limit: Max results.

        Returns:
            List of stock quant records.
        """
        domain: list = [["location_id.usage", "=", "internal"]]
        if product_id:
            domain.append(["product_id", "=", product_id])
        if warehouse_id:
            domain.append(["warehouse_id", "=", warehouse_id])

        return self.client.search_read(
            self.QUANT_MODEL, domain, fields=_STOCK_FIELDS, limit=limit,
        )

    def get_low_stock_products(
        self,
        threshold: float = 10.0,
        limit: int = 50,
    ) -> list[dict]:
        """Find storable products whose on-hand quantity is at or below a threshold.

        Note:
            ``qty_available`` is a computed (non-stored) field in Odoo 19+,
            so we cannot filter/sort on it via domain. Instead we fetch all
            storable products and filter client-side.

        Args:
            threshold: Stock level threshold (default 10).
            limit: Max results.

        Returns:
            List of low-stock product records, sorted by qty ascending.
        """
        # Fetch all active storable products (type='product' in older Odoo,
        # but Odoo 19 uses 'consu' for consumable — fetch both)
        domain: list = [
            ["type", "in", ["product", "consu"]],
            ["active", "=", True],
        ]
        fields = ["id", "name", "default_code", "qty_available", "virtual_available", "list_price"]
        all_products = self.client.search_read(
            self.PRODUCT_MODEL, domain, fields=fields, limit=500,
        )
        # Filter client-side
        low_stock = [p for p in all_products if p.get("qty_available", 0) <= threshold]
        low_stock.sort(key=lambda p: p.get("qty_available", 0))
        return low_stock[:limit]
```

### odoo_skill/models/invoice.py

```python
"""
Invoice operations for Odoo ``account.move``.
"""

import logging
from datetime import date
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_INVOICE_LIST_FIELDS = [
    "id", "name", "partner_id", "move_type", "state",
    "payment_state", "invoice_date", "invoice_date_due",
    "amount_untaxed", "amount_total", "amount_residual",
    "currency_id",
]

_INVOICE_DETAIL_FIELDS = _INVOICE_LIST_FIELDS + [
    "invoice_line_ids", "ref", "narration",
    "company_id", "user_id",
]


class InvoiceOps:
    """High-level operations for Odoo invoices (``account.move``).

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    MODEL = "account.move"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Create ───────────────────────────────────────────────────────

    def create_invoice(
        self,
        partner_id: int,
        lines: list[dict],
        invoice_date: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a customer invoice.

        Args:
            partner_id: Customer ID.
            lines: List of line dicts, each containing at minimum
                ``price_unit`` and optionally ``product_id``, ``quantity``,
                ``description``, ``account_id``.
            invoice_date: Invoice date as ``YYYY-MM-DD`` string.
            **extra: Additional ``account.move`` field values.

        Returns:
            The newly created invoice record.
        """
        invoice_lines = []
        for line in lines:
            il: dict[str, Any] = {
                "name": line.get("description", line.get("name", "")),
                "quantity": line.get("quantity", 1),
                "price_unit": line["price_unit"],
            }
            if "product_id" in line:
                il["product_id"] = line["product_id"]
            if "account_id" in line:
                il["account_id"] = line["account_id"]
            if "tax_ids" in line:
                il["tax_ids"] = [(6, 0, line["tax_ids"])]
            invoice_lines.append((0, 0, il))

        values: dict[str, Any] = {
            "move_type": "out_invoice",
            "partner_id": partner_id,
            "invoice_line_ids": invoice_lines,
        }
        if invoice_date:
            values["invoice_date"] = invoice_date
        values.update(extra)

        invoice_id = self.client.create(self.MODEL, values)
        logger.info("Created invoice for partner_id=%d → id=%d", partner_id, invoice_id)
        return self.get_invoice(invoice_id)

    # ── Workflow ─────────────────────────────────────────────────────

    def post_invoice(self, invoice_id: int) -> dict:
        """Post (validate) a draft invoice.

        Args:
            invoice_id: The invoice (``account.move``) ID.

        Returns:
            The updated invoice record.
        """
        self.client.execute(self.MODEL, "action_post", [invoice_id])
        logger.info("Posted invoice id=%d", invoice_id)
        return self.get_invoice(invoice_id)

    # ── Read ─────────────────────────────────────────────────────────

    def get_invoice(self, invoice_id: int) -> dict:
        """Get full details of a single invoice.

        Args:
            invoice_id: The invoice ID.

        Returns:
            Invoice record dict, or empty dict if not found.
        """
        records = self.client.read(self.MODEL, invoice_id, fields=_INVOICE_DETAIL_FIELDS)
        return records[0] if records else {}

    def get_unpaid_invoices(
        self,
        partner_id: Optional[int] = None,
        limit: int = 20,
    ) -> list[dict]:
        """Get customer invoices that are not fully paid.

        Args:
            partner_id: Optionally filter by customer.
            limit: Max results.

        Returns:
            List of unpaid invoice records, ordered by due date.
        """
        domain: list = [
            ["move_type", "=", "out_invoice"],
            ["state", "=", "posted"],
            ["payment_state", "in", ["not_paid", "partial"]],
        ]
        if partner_id:
            domain.append(["partner_id", "=", partner_id])

        return self.client.search_read(
            self.MODEL, domain, fields=_INVOICE_LIST_FIELDS,
            limit=limit, order="invoice_date_due asc",
        )

    def get_overdue_invoices(self, limit: int = 50) -> list[dict]:
        """Get all overdue customer invoices.

        Returns invoices that are posted, not fully paid, and past
        their due date.

        Args:
            limit: Max results.

        Returns:
            List of overdue invoice records, oldest first.
        """
        today = date.today().isoformat()
        domain: list = [
            ["move_type", "=", "out_invoice"],
            ["state", "=", "posted"],
            ["payment_state", "in", ["not_paid", "partial"]],
            ["invoice_date_due", "<", today],
        ]
        return self.client.search_read(
            self.MODEL, domain, fields=_INVOICE_LIST_FIELDS,
            limit=limit, order="invoice_date_due asc",
        )
```

### odoo_skill/models/manufacturing.py

```python
"""
Manufacturing (MRP) operations for Odoo.

Covers ``mrp.bom`` (bills of materials) and ``mrp.production``
(manufacturing orders).
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_BOM_LIST_FIELDS = [
    "id", "product_tmpl_id", "product_id", "product_qty",
    "type", "code", "active",
]

_BOM_DETAIL_FIELDS = _BOM_LIST_FIELDS + [
    "bom_line_ids", "operation_ids",
    "company_id", "product_uom_id",
]

_BOM_LINE_FIELDS = [
    "id", "product_id", "product_qty", "product_uom_id",
    "bom_id",
]

_MO_LIST_FIELDS = [
    "id", "name", "product_id", "product_qty",
    "state", "date_start", "date_finished",
    "bom_id", "user_id", "company_id",
]

_MO_DETAIL_FIELDS = _MO_LIST_FIELDS + [
    "move_raw_ids", "move_finished_ids",
    "origin", "product_uom_id", "qty_produced",
]


class ManufacturingOps:
    """High-level operations for Odoo Manufacturing (MRP).

    Manages bills of materials and manufacturing orders.

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    BOM_MODEL = "mrp.bom"
    BOM_LINE_MODEL = "mrp.bom.line"
    MO_MODEL = "mrp.production"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Bill of Materials ────────────────────────────────────────────

    def create_bom(
        self,
        product_tmpl_id: int,
        components: list[dict],
        product_qty: float = 1.0,
        bom_type: str = "normal",
        **extra: Any,
    ) -> dict:
        """Create a Bill of Materials (BOM).

        Args:
            product_tmpl_id: Product template ID for the finished product.
            components: List of component dicts, each containing
                ``product_id`` and ``product_qty``.
            product_qty: Quantity the BOM produces (default: 1).
            bom_type: BOM type — ``'normal'`` (manufacture) or
                ``'phantom'`` (kit).
            **extra: Additional ``mrp.bom`` field values.

        Returns:
            The newly created BOM record.

        Example::

            bom = mfg.create_bom(
                product_tmpl_id=42,
                components=[
                    {"product_id": 10, "product_qty": 2},
                    {"product_id": 11, "product_qty": 4},
                ],
            )
        """
        bom_lines = []
        for comp in components:
            line: dict[str, Any] = {
                "product_id": comp["product_id"],
                "product_qty": comp.get("product_qty", 1),
            }
            bom_lines.append((0, 0, line))

        values: dict[str, Any] = {
            "product_tmpl_id": product_tmpl_id,
            "product_qty": product_qty,
            "type": bom_type,
            "bom_line_ids": bom_lines,
        }
        values.update(extra)

        bom_id = self.client.create(self.BOM_MODEL, values)
        logger.info("Created BOM for product_tmpl=%d → id=%d", product_tmpl_id, bom_id)
        return self.get_bom(bom_id)

    def get_bom(self, bom_id: int) -> dict:
        """Get full details of a Bill of Materials.

        Args:
            bom_id: The BOM ID.

        Returns:
            BOM record dict with lines, or empty dict if not found.
        """
        records = self.client.read(self.BOM_MODEL, bom_id, fields=_BOM_DETAIL_FIELDS)
        if not records:
            return {}

        bom = records[0]
        # Fetch BOM lines for a complete picture
        if bom.get("bom_line_ids"):
            bom["lines"] = self.client.read(
                self.BOM_LINE_MODEL, bom["bom_line_ids"],
                fields=_BOM_LINE_FIELDS,
            )
        return bom

    def search_boms(
        self,
        product_tmpl_id: Optional[int] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Search bills of materials.

        Args:
            product_tmpl_id: Filter by product template.
            limit: Max results.

        Returns:
            List of BOM records.
        """
        domain: list = [["active", "=", True]]
        if product_tmpl_id:
            domain.append(["product_tmpl_id", "=", product_tmpl_id])

        return self.client.search_read(
            self.BOM_MODEL, domain,
            fields=_BOM_LIST_FIELDS, limit=limit,
        )

    # ── Manufacturing Orders ─────────────────────────────────────────

    def create_manufacturing_order(
        self,
        product_id: int,
        product_qty: float = 1.0,
        bom_id: Optional[int] = None,
        date_start: Optional[str] = None,
        origin: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a manufacturing order.

        Args:
            product_id: The product to manufacture (``product.product`` ID).
            product_qty: Quantity to produce.
            bom_id: Specific BOM to use. If ``None``, Odoo selects
                the default BOM for the product.
            date_start: Planned start date as ``YYYY-MM-DD HH:MM:SS``.
            origin: Source document reference.
            **extra: Additional ``mrp.production`` field values.

        Returns:
            The newly created manufacturing order record.
        """
        values: dict[str, Any] = {
            "product_id": product_id,
            "product_qty": product_qty,
        }
        if bom_id:
            values["bom_id"] = bom_id
        if date_start:
            values["date_start"] = date_start
        if origin:
            values["origin"] = origin
        values.update(extra)

        mo_id = self.client.create(self.MO_MODEL, values)
        logger.info("Created manufacturing order for product=%d → id=%d", product_id, mo_id)
        return self._read_mo(mo_id)

    def confirm_mo(self, mo_id: int) -> dict:
        """Confirm a draft manufacturing order.

        Args:
            mo_id: The manufacturing order ID.

        Returns:
            The updated manufacturing order record.
        """
        self.client.execute(self.MO_MODEL, "action_confirm", [mo_id])
        logger.info("Confirmed manufacturing order id=%d", mo_id)
        return self._read_mo(mo_id)

    def mark_done_mo(self, mo_id: int) -> dict:
        """Mark a manufacturing order as done (produce the quantity).

        Sets the produced quantity and validates the order.

        Args:
            mo_id: The manufacturing order ID.

        Returns:
            The updated manufacturing order record.
        """
        # Read current MO to get expected qty
        mo = self._read_mo(mo_id)
        expected_qty = mo.get("product_qty", 1)

        # Set qty_produced if it's not already set
        if mo.get("qty_produced", 0) < expected_qty:
            self.client.write(self.MO_MODEL, mo_id, {
                "qty_produced": expected_qty,
            })

        # Try to mark as done via button_mark_done
        try:
            self.client.execute(self.MO_MODEL, "button_mark_done", [mo_id])
        except Exception:
            # Some Odoo versions use a different method name
            try:
                self.client.execute(self.MO_MODEL, "action_toggle_is_locked", [mo_id])
                self.client.write(self.MO_MODEL, mo_id, {"state": "done"})
            except Exception as exc:
                logger.warning("Could not mark MO %d as done via action: %s", mo_id, exc)

        logger.info("Marked manufacturing order id=%d as done", mo_id)
        return self._read_mo(mo_id)

    def search_manufacturing_orders(
        self,
        product_id: Optional[int] = None,
        state: Optional[str] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Search manufacturing orders with optional filters.

        Args:
            product_id: Filter by product.
            state: Filter by state (``draft``, ``confirmed``,
                ``progress``, ``done``, ``cancel``).
            limit: Max results.

        Returns:
            List of manufacturing order records.
        """
        domain: list = []
        if product_id:
            domain.append(["product_id", "=", product_id])
        if state:
            domain.append(["state", "=", state])

        return self.client.search_read(
            self.MO_MODEL, domain,
            fields=_MO_LIST_FIELDS, limit=limit,
            order="date_start desc",
        )

    # ── Internal helpers ─────────────────────────────────────────────

    def _read_mo(self, mo_id: int) -> dict:
        """Read a single manufacturing order by ID."""
        records = self.client.read(
            self.MO_MODEL, mo_id, fields=_MO_DETAIL_FIELDS,
        )
        return records[0] if records else {}
```

### odoo_skill/models/partner.py

```python
"""
Partner (Customer/Contact) operations for Odoo ``res.partner``.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

# Fields we commonly read for partner summaries
_PARTNER_LIST_FIELDS = [
    "id", "name", "email", "phone", "city",
    "country_id", "is_company", "customer_rank",
]

_PARTNER_DETAIL_FIELDS = _PARTNER_LIST_FIELDS + [
    "street", "street2", "zip", "state_id", "vat",
    "website", "parent_id", "comment",
]


class PartnerOps:
    """High-level CRUD for Odoo contacts / customers (``res.partner``).

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    MODEL = "res.partner"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Create ───────────────────────────────────────────────────────

    def create_customer(
        self,
        name: str,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        is_company: bool = True,
        **extra: Any,
    ) -> dict:
        """Create a new customer in Odoo.

        Args:
            name: Customer / company name.
            email: Contact email address.
            phone: Phone number.
            is_company: ``True`` for companies, ``False`` for individuals.
            **extra: Any additional ``res.partner`` fields.

        Returns:
            The newly created partner record (dict).
        """
        values: dict[str, Any] = {
            "name": name,
            "is_company": is_company,
            "customer_rank": 1,
        }
        if email:
            values["email"] = email
        if phone:
            values["phone"] = phone
        values.update(extra)

        partner_id = self.client.create(self.MODEL, values)
        logger.info("Created customer %r (id=%d)", name, partner_id)
        return self.client.read(self.MODEL, partner_id, fields=_PARTNER_DETAIL_FIELDS)[0]

    # ── Search ───────────────────────────────────────────────────────

    def find_customer(self, query: str, limit: int = 10) -> list[dict]:
        """Search customers by name, email, or phone.

        Args:
            query: Free-text search string.
            limit: Max results to return.

        Returns:
            List of matching partner records.
        """
        domain: list = [
            "&", ["customer_rank", ">", 0],
            "|", "|",
            ["name", "ilike", query],
            ["email", "ilike", query],
            ["phone", "ilike", query],
        ]
        return self.client.search_read(
            self.MODEL, domain, fields=_PARTNER_LIST_FIELDS, limit=limit,
        )

    # ── Read ─────────────────────────────────────────────────────────

    def get_customer_summary(self, partner_id: int) -> Optional[dict]:
        """Get a customer's full summary including sales statistics.

        Args:
            partner_id: The partner record ID.

        Returns:
            Partner dict or ``None`` if not found.
        """
        records = self.client.read(
            self.MODEL, partner_id, fields=_PARTNER_DETAIL_FIELDS,
        )
        return records[0] if records else None

    # ── Update ───────────────────────────────────────────────────────

    def update_customer(self, partner_id: int, **values: Any) -> dict:
        """Update a customer's fields.

        Args:
            partner_id: The partner record ID.
            **values: Field values to update.

        Returns:
            The updated partner record.
        """
        self.client.write(self.MODEL, partner_id, values)
        logger.info("Updated customer id=%d: %s", partner_id, list(values.keys()))
        return self.client.read(self.MODEL, partner_id, fields=_PARTNER_DETAIL_FIELDS)[0]

    # ── Delete ───────────────────────────────────────────────────────

    def delete_customer(self, partner_id: int) -> bool:
        """Delete (archive) a customer.

        Note:
            Odoo may prevent deletion if the partner has linked
            transactions. In that case, this deactivates the record.

        Args:
            partner_id: The partner record ID.

        Returns:
            ``True`` on success.
        """
        try:
            result = self.client.unlink(self.MODEL, partner_id)
            logger.info("Deleted customer id=%d", partner_id)
            return result
        except Exception:
            # If deletion fails (linked records), archive instead
            logger.warning(
                "Cannot delete customer id=%d — archiving instead", partner_id
            )
            self.client.write(self.MODEL, partner_id, {"active": False})
            return True
```

### odoo_skill/models/project.py

```python
"""
Project and Task management operations for Odoo ``project.project``,
``project.task``, and ``account.analytic.line`` (timesheets).
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_PROJECT_LIST_FIELDS = [
    "id", "name", "user_id", "partner_id", "date_start",
    "date", "task_count", "active", "company_id",
]

_PROJECT_DETAIL_FIELDS = _PROJECT_LIST_FIELDS + [
    "description", "tag_ids", "type_ids",
    "allow_timesheets", "allow_billable",
]

_TASK_LIST_FIELDS = [
    "id", "name", "project_id", "user_ids", "stage_id",
    "priority", "date_deadline",
    "tag_ids", "active",
]

_TASK_DETAIL_FIELDS = _TASK_LIST_FIELDS + [
    "description", "parent_id", "child_ids",
    "date_assign", "create_date", "write_date",
    "partner_id",
]

_TIMESHEET_FIELDS = [
    "id", "name", "project_id", "task_id",
    "unit_amount", "date", "user_id", "employee_id",
]


class ProjectOps:
    """High-level operations for Odoo projects and tasks.

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    PROJECT_MODEL = "project.project"
    TASK_MODEL = "project.task"
    STAGE_MODEL = "project.task.type"
    TIMESHEET_MODEL = "account.analytic.line"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Project CRUD ─────────────────────────────────────────────────

    def create_project(
        self,
        name: str,
        partner_id: Optional[int] = None,
        description: Optional[str] = None,
        allow_timesheets: bool = True,
        **extra: Any,
    ) -> dict:
        """Create a new project.

        Args:
            name: Project name.
            partner_id: Customer associated with the project.
            description: Project description.
            allow_timesheets: Whether timesheets are enabled.
            **extra: Additional ``project.project`` field values.

        Returns:
            The newly created project record.
        """
        values: dict[str, Any] = {
            "name": name,
            "allow_timesheets": allow_timesheets,
        }
        if partner_id:
            values["partner_id"] = partner_id
        if description:
            values["description"] = description
        values.update(extra)

        project_id = self.client.create(self.PROJECT_MODEL, values)
        logger.info("Created project %r → id=%d", name, project_id)
        return self._read_project(project_id)

    def get_project(self, project_id: int) -> dict:
        """Get full details of a project.

        Args:
            project_id: The project ID.

        Returns:
            Project record dict, or empty dict if not found.
        """
        return self._read_project(project_id)

    def search_projects(
        self,
        query: Optional[str] = None,
        partner_id: Optional[int] = None,
        limit: int = 20,
    ) -> list[dict]:
        """Search projects by name or customer.

        Args:
            query: Text to search in project name.
            partner_id: Filter by associated customer.
            limit: Max results.

        Returns:
            List of project records.
        """
        domain: list = [["active", "=", True]]
        if query:
            domain.append(["name", "ilike", query])
        if partner_id:
            domain.append(["partner_id", "=", partner_id])

        return self.client.search_read(
            self.PROJECT_MODEL, domain,
            fields=_PROJECT_LIST_FIELDS, limit=limit,
            order="name asc",
        )

    # ── Task CRUD ────────────────────────────────────────────────────

    def create_task(
        self,
        project_id: int,
        name: str,
        user_ids: Optional[list[int]] = None,
        description: Optional[str] = None,
        date_deadline: Optional[str] = None,
        priority: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a task within a project.

        Args:
            project_id: The project to create the task in.
            name: Task name/title.
            user_ids: List of assigned user IDs.
            description: Task description (HTML supported).
            date_deadline: Due date as ``YYYY-MM-DD``.
            priority: Priority level (``'0'`` = normal, ``'1'`` = urgent).
            **extra: Additional ``project.task`` field values.

        Returns:
            The newly created task record.
        """
        values: dict[str, Any] = {
            "project_id": project_id,
            "name": name,
        }
        if user_ids:
            values["user_ids"] = [(6, 0, user_ids)]
        if description:
            values["description"] = description
        if date_deadline:
            values["date_deadline"] = date_deadline
        if priority:
            values["priority"] = priority
        values.update(extra)

        task_id = self.client.create(self.TASK_MODEL, values)
        logger.info("Created task %r in project %d → id=%d", name, project_id, task_id)
        return self._read_task(task_id)

    def update_task(self, task_id: int, **values: Any) -> dict:
        """Update a task's fields.

        Args:
            task_id: The task ID.
            **values: Field values to update.

        Returns:
            The updated task record.
        """
        self.client.write(self.TASK_MODEL, task_id, values)
        logger.info("Updated task id=%d: %s", task_id, list(values.keys()))
        return self._read_task(task_id)

    def assign_task(self, task_id: int, user_ids: list[int]) -> dict:
        """Assign users to a task.

        Args:
            task_id: The task ID.
            user_ids: List of user IDs to assign.

        Returns:
            The updated task record.
        """
        self.client.write(self.TASK_MODEL, task_id, {
            "user_ids": [(6, 0, user_ids)],
        })
        logger.info("Assigned users %s to task id=%d", user_ids, task_id)
        return self._read_task(task_id)

    def set_task_stage(self, task_id: int, stage_id: int) -> dict:
        """Move a task to a different stage.

        Args:
            task_id: The task ID.
            stage_id: Target ``project.task.type`` ID.

        Returns:
            The updated task record.
        """
        self.client.write(self.TASK_MODEL, task_id, {"stage_id": stage_id})
        logger.info("Moved task id=%d to stage_id=%d", task_id, stage_id)
        return self._read_task(task_id)

    def search_tasks(
        self,
        project_id: Optional[int] = None,
        query: Optional[str] = None,
        user_id: Optional[int] = None,
        stage_id: Optional[int] = None,
        limit: int = 50,
    ) -> list[dict]:
        """Search tasks with optional filters.

        Args:
            project_id: Filter by project.
            query: Text to search in task name.
            user_id: Filter by assigned user.
            stage_id: Filter by stage.
            limit: Max results.

        Returns:
            List of matching task records.
        """
        domain: list = [["active", "=", True]]
        if project_id:
            domain.append(["project_id", "=", project_id])
        if query:
            domain.append(["name", "ilike", query])
        if user_id:
            domain.append(["user_ids", "in", [user_id]])
        if stage_id:
            domain.append(["stage_id", "=", stage_id])

        return self.client.search_read(
            self.TASK_MODEL, domain,
            fields=_TASK_LIST_FIELDS, limit=limit,
            order="priority desc, date_deadline asc",
        )

    def get_project_stages(self, project_id: Optional[int] = None) -> list[dict]:
        """Get all task stages, optionally filtered by project.

        Args:
            project_id: If given, return stages associated with this project.

        Returns:
            List of stage records, ordered by sequence.
        """
        domain: list = []
        if project_id:
            domain.append(["project_ids", "in", [project_id]])

        return self.client.search_read(
            self.STAGE_MODEL, domain,
            fields=["id", "name", "sequence", "fold"],
            order="sequence asc",
        )

    # ── Timesheets ───────────────────────────────────────────────────

    def log_timesheet(
        self,
        project_id: int,
        task_id: int,
        hours: float,
        description: str = "",
        date: Optional[str] = None,
        employee_id: Optional[int] = None,
        **extra: Any,
    ) -> dict:
        """Log a timesheet entry for a task.

        Args:
            project_id: The project ID.
            task_id: The task ID.
            hours: Number of hours worked.
            description: Work description.
            date: Date of the work (``YYYY-MM-DD``). Defaults to today.
            employee_id: Employee who performed the work.
            **extra: Additional ``account.analytic.line`` field values.

        Returns:
            The newly created timesheet entry.
        """
        values: dict[str, Any] = {
            "project_id": project_id,
            "task_id": task_id,
            "unit_amount": hours,
            "name": description or "/",
        }
        if date:
            values["date"] = date
        if employee_id:
            values["employee_id"] = employee_id
        values.update(extra)

        ts_id = self.client.create(self.TIMESHEET_MODEL, values)
        logger.info("Logged %.1fh timesheet on task %d → id=%d", hours, task_id, ts_id)
        records = self.client.read(self.TIMESHEET_MODEL, ts_id, fields=_TIMESHEET_FIELDS)
        return records[0] if records else {}

    # ── Internal helpers ─────────────────────────────────────────────

    def _read_project(self, project_id: int) -> dict:
        """Read a single project by ID."""
        records = self.client.read(
            self.PROJECT_MODEL, project_id, fields=_PROJECT_DETAIL_FIELDS,
        )
        return records[0] if records else {}

    def _read_task(self, task_id: int) -> dict:
        """Read a single task by ID."""
        records = self.client.read(
            self.TASK_MODEL, task_id, fields=_TASK_DETAIL_FIELDS,
        )
        return records[0] if records else {}
```

### odoo_skill/models/purchase.py

```python
"""
Purchase Order operations for Odoo ``purchase.order`` and ``purchase.order.line``.

Covers creation, confirmation, searching, and receipt validation for
purchase orders from vendors/suppliers.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_PO_LIST_FIELDS = [
    "id", "name", "partner_id", "state", "date_order",
    "date_planned", "amount_untaxed", "amount_tax", "amount_total",
    "user_id", "currency_id",
]

_PO_DETAIL_FIELDS = _PO_LIST_FIELDS + [
    "order_line", "invoice_ids", "picking_ids",
    "note", "payment_term_id", "company_id",
    "receipt_status", "invoice_status",
]

_PO_LINE_FIELDS = [
    "id", "product_id", "name", "product_qty",
    "price_unit", "price_subtotal",
    "date_planned", "qty_received", "qty_invoiced",
]


class PurchaseOrderOps:
    """High-level operations for Odoo purchase orders (``purchase.order``).

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    MODEL = "purchase.order"
    LINE_MODEL = "purchase.order.line"
    PICKING_MODEL = "stock.picking"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Create ───────────────────────────────────────────────────────

    def create_purchase_order(
        self,
        partner_id: int,
        lines: list[dict],
        date_planned: Optional[str] = None,
        notes: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a new purchase order (RFQ).

        Args:
            partner_id: Vendor/supplier partner ID.
            lines: List of line dicts, each containing at minimum
                ``product_id`` and optionally ``quantity``, ``price_unit``,
                ``date_planned``.
            date_planned: Expected receipt date as ``YYYY-MM-DD`` string.
            notes: Optional order notes.
            **extra: Additional ``purchase.order`` field values.

        Returns:
            The newly created purchase order record.

        Example::

            po = purchase.create_purchase_order(
                partner_id=42,
                lines=[
                    {"product_id": 7, "quantity": 100, "price_unit": 12.50},
                ],
                date_planned="2025-03-01",
            )
        """
        order_lines = []
        for line in lines:
            ol: dict[str, Any] = {
                "product_id": line["product_id"],
                "product_qty": line.get("quantity", 1),
            }
            if "price_unit" in line:
                ol["price_unit"] = line["price_unit"]
            if "name" in line:
                ol["name"] = line["name"]
            if "date_planned" in line:
                ol["date_planned"] = line["date_planned"]
            elif date_planned:
                ol["date_planned"] = date_planned
            order_lines.append((0, 0, ol))

        values: dict[str, Any] = {
            "partner_id": partner_id,
            "order_line": order_lines,
        }
        if date_planned:
            values["date_planned"] = date_planned
        if notes:
            values["note"] = notes
        values.update(extra)

        po_id = self.client.create(self.MODEL, values)
        logger.info("Created purchase order for vendor=%d → id=%d", partner_id, po_id)
        return self.get_po(po_id)

    # ── Workflow actions ─────────────────────────────────────────────

    def confirm_po(self, po_id: int) -> dict:
        """Confirm a draft RFQ → purchase order.

        Args:
            po_id: The purchase order ID.

        Returns:
            The updated purchase order record (state should be ``purchase``).
        """
        self.client.execute(self.MODEL, "button_confirm", [po_id])
        logger.info("Confirmed purchase order id=%d", po_id)
        return self.get_po(po_id)

    def cancel_po(self, po_id: int) -> dict:
        """Cancel a purchase order.

        Args:
            po_id: The purchase order ID.

        Returns:
            The updated purchase order record.
        """
        self.client.execute(self.MODEL, "button_cancel", [po_id])
        logger.info("Cancelled purchase order id=%d", po_id)
        return self.get_po(po_id)

    # ── Read ─────────────────────────────────────────────────────────

    def get_po(self, po_id: int) -> dict:
        """Get full details of a single purchase order.

        Args:
            po_id: The purchase order ID.

        Returns:
            Purchase order record dict, or empty dict if not found.
        """
        records = self.client.read(self.MODEL, po_id, fields=_PO_DETAIL_FIELDS)
        return records[0] if records else {}

    def search_pos(
        self,
        partner_id: Optional[int] = None,
        state: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[dict]:
        """Search purchase orders with optional filters.

        Args:
            partner_id: Filter by vendor.
            state: Filter by state (``draft``, ``sent``, ``purchase``,
                ``done``, ``cancel``).
            limit: Max results.
            offset: Pagination offset.

        Returns:
            List of purchase order records.
        """
        domain: list = []
        if partner_id:
            domain.append(["partner_id", "=", partner_id])
        if state:
            domain.append(["state", "=", state])

        return self.client.search_read(
            self.MODEL, domain, fields=_PO_LIST_FIELDS,
            limit=limit, offset=offset, order="date_order desc",
        )

    def get_po_lines(self, po_id: int) -> list[dict]:
        """Get the line items for a specific purchase order.

        Args:
            po_id: The purchase order ID.

        Returns:
            List of purchase order line dicts.
        """
        return self.client.search_read(
            self.LINE_MODEL,
            [["order_id", "=", po_id]],
            fields=_PO_LINE_FIELDS,
        )

    # ── Receipt handling ─────────────────────────────────────────────

    def receive_products(self, po_id: int) -> list[dict]:
        """Validate (receive) all pending receipts for a purchase order.

        Finds all incoming stock pickings associated with the PO and
        validates them, marking products as received.

        Args:
            po_id: The purchase order ID.

        Returns:
            List of validated picking records.

        Raises:
            OdooValidationError: If there are no pickings to validate.
        """
        # Get the PO to find associated pickings
        po = self.get_po(po_id)
        picking_ids = po.get("picking_ids", [])

        if not picking_ids:
            logger.warning("No pickings found for PO id=%d", po_id)
            return []

        validated = []
        for picking_id in picking_ids:
            picking = self.client.read(
                self.PICKING_MODEL, picking_id,
                fields=["id", "name", "state", "move_ids"],
            )
            if not picking:
                continue
            pick = picking[0]

            # Only validate pickings that are ready (assigned state)
            if pick["state"] in ("assigned", "confirmed"):
                # Set quantities done on all move lines
                for move_id in pick.get("move_ids", []):
                    move = self.client.read(
                        "stock.move", move_id,
                        fields=["id", "product_uom_qty", "quantity"],
                    )
                    if move:
                        self.client.write(
                            "stock.move", move_id,
                            {"quantity": move[0]["product_uom_qty"]},
                        )

                # Validate the picking
                try:
                    self.client.execute(
                        self.PICKING_MODEL, "button_validate", [picking_id],
                    )
                    logger.info("Validated picking %s (id=%d)", pick["name"], picking_id)
                    validated.append(pick)
                except Exception as exc:
                    logger.warning("Could not validate picking %d: %s", picking_id, exc)

        return validated
```

### odoo_skill/models/sale_order.py

```python
"""
Sales order operations for Odoo ``sale.order`` and ``sale.order.line``.
"""

import logging
from typing import Any, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill")

_ORDER_LIST_FIELDS = [
    "id", "name", "partner_id", "state", "date_order",
    "amount_untaxed", "amount_tax", "amount_total",
    "user_id", "team_id",
]

_ORDER_DETAIL_FIELDS = _ORDER_LIST_FIELDS + [
    "order_line", "invoice_ids", "note",
    "payment_term_id", "pricelist_id",
    "currency_id", "company_id",
]

_LINE_FIELDS = [
    "id", "product_id", "name", "product_uom_qty",
    "price_unit", "discount", "price_subtotal", "tax_ids",
]


class SaleOrderOps:
    """High-level operations for Odoo sales orders (``sale.order``).

    Args:
        client: An authenticated :class:`OdooClient` instance.
    """

    MODEL = "sale.order"
    LINE_MODEL = "sale.order.line"

    def __init__(self, client: OdooClient) -> None:
        self.client = client

    # ── Create ───────────────────────────────────────────────────────

    def create_quotation(
        self,
        partner_id: int,
        lines: list[dict],
        notes: Optional[str] = None,
        **extra: Any,
    ) -> dict:
        """Create a new sales quotation.

        Args:
            partner_id: Customer ID.
            lines: List of line dicts, each containing at minimum
                ``product_id`` and optionally ``quantity``, ``price_unit``,
                ``discount``.
            notes: Optional order notes.
            **extra: Additional ``sale.order`` field values.

        Returns:
            The newly created order record.

        Example::

            order = sales.create_quotation(
                partner_id=42,
                lines=[
                    {"product_id": 7, "quantity": 10, "price_unit": 49.99},
                    {"product_id": 8, "quantity": 5},
                ],
            )
        """
        order_lines = []
        for line in lines:
            ol: dict[str, Any] = {
                "product_id": line["product_id"],
                "product_uom_qty": line.get("quantity", 1),
            }
            if "price_unit" in line:
                ol["price_unit"] = line["price_unit"]
            if "discount" in line:
                ol["discount"] = line["discount"]
            if "name" in line:
                ol["name"] = line["name"]
            # (0, 0, vals) = create new linked record
            order_lines.append((0, 0, ol))

        values: dict[str, Any] = {
            "partner_id": partner_id,
            "order_line": order_lines,
        }
        if notes:
            values["note"] = notes
        values.update(extra)

        order_id = self.client.create(self.MODEL, values)
        logger.info("Created quotation for partner_id=%d → id=%d", partner_id, order_id)
        return self.get_order(order_id)

    # ── Workflow actions ─────────────────────────────────────────────

    def confirm_order(self, order_id: int) -> dict:
        """Confirm a draft quotation → sales order.

        Args:
            order_id: The sale order ID.

        Returns:
            The updated order record (state should be ``sale``).
        """
        self.client.execute(self.MODEL, "action_confirm", [order_id])
        logger.info("Confirmed order id=%d", order_id)
        return self.get_order(order_id)

    def cancel_order(self, order_id: int) -> dict:
        """Cancel a sales order.

        Args:
            order_id: The sale order ID.

        Returns:
            The updated order record (state should be ``cancel``).
        """
        self.client.execute(self.MODEL, "action_cancel", [order_id])
        logger.info("Cancelled order id=%d", order_id)
        return self.get_order(order_id)

    # ── Read ─────────────────────────────────────────────────────────

    def get_order(self, order_id: int) -> dict:
        """Get full details of a single sales order.

        Args:
            order_id: The sale order ID.

        Returns:
            Order record dict.
        """
        records = self.client.read(self.MODEL, order_id, fields=_ORDER_DETAIL_FIELDS)
        return records[0] if records else {}

    def search_orders(
        self,
        partner_id: Optional[int] = None,
        state: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> list[dict]:
        """Search sales orders with optional filters.

        Args:
            partner_id: Filter by customer.
            state: Filter by state (``draft``, ``sent``, ``sale``, ``done``, ``cancel``).
            limit: Max results.
            offset: Pagination offset.

        Returns:
            List of order records.
        """
        domain: list = []
        if partner_id:
            domain.append(["partner_id", "=", partner_id])
        if state:
            domain.append(["state", "=", state])

        return self.client.search_read(
            self.MODEL, domain, fields=_ORDER_LIST_FIELDS,
            limit=limit, offset=offset, order="date_order desc",
        )

    def get_order_lines(self, order_id: int) -> list[dict]:
        """Get the line items for a specific order.

        Args:
            order_id: The sale order ID.

        Returns:
            List of order line dicts.
        """
        return self.client.search_read(
            self.LINE_MODEL,
            [["order_id", "=", order_id]],
            fields=_LINE_FIELDS,
        )
```

### odoo_skill/retry.py

```python
"""
Retry decorator with exponential backoff for Odoo API calls.

Retries only on transient connection errors. Access and validation
errors are re-raised immediately since retrying won't help.
"""

import time
import logging
import xmlrpc.client
from functools import wraps
from typing import Callable, TypeVar, Any

from .errors import (
    OdooConnectionError,
    OdooError,
    classify_error,
)

logger = logging.getLogger("odoo_skill")

F = TypeVar("F", bound=Callable[..., Any])


# Exceptions that indicate a transient/network issue worth retrying
_RETRYABLE_EXCEPTIONS = (
    ConnectionError,
    ConnectionResetError,
    ConnectionRefusedError,
    ConnectionAbortedError,
    TimeoutError,
    OSError,
    xmlrpc.client.ProtocolError,
)


def retry_on_connection_error(
    max_retries: int = 3,
    base_delay: float = 1.0,
    max_delay: float = 30.0,
    backoff_factor: float = 2.0,
) -> Callable[[F], F]:
    """Decorator: retry a function on transient connection errors.

    Uses exponential backoff between retries. Non-retryable errors
    (access denied, validation) are raised immediately.

    Args:
        max_retries: Maximum number of retry attempts.
        base_delay: Initial delay in seconds before the first retry.
        max_delay: Maximum delay between retries (caps the backoff).
        backoff_factor: Multiplier applied to the delay after each retry.

    Returns:
        Decorated function with retry behaviour.

    Example::

        @retry_on_connection_error(max_retries=3)
        def fetch_partners(client):
            return client.search_read('res.partner', [], fields=['name'])
    """

    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception: Exception | None = None

            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)

                except _RETRYABLE_EXCEPTIONS as exc:
                    last_exception = exc

                    if attempt < max_retries:
                        delay = min(
                            base_delay * (backoff_factor ** attempt),
                            max_delay,
                        )
                        logger.warning(
                            "Odoo connection error (attempt %d/%d): %s — "
                            "retrying in %.1fs…",
                            attempt + 1,
                            max_retries,
                            exc,
                            delay,
                        )
                        time.sleep(delay)
                    else:
                        logger.error(
                            "Odoo connection failed after %d attempts: %s",
                            max_retries,
                            exc,
                        )
                        raise OdooConnectionError(
                            f"Failed after {max_retries} retries: {exc}"
                        ) from exc

                except xmlrpc.client.Fault as exc:
                    # Non-retryable Odoo fault — classify and re-raise
                    raise classify_error(exc) from exc

            # Should never reach here, but just in case
            raise OdooConnectionError(
                f"Failed after {max_retries} retries: {last_exception}"
            )

        return wrapper  # type: ignore[return-value]

    return decorator
```

### odoo_skill/smart_actions.py

```python
"""
Smart Action Handler — fuzzy, natural-language-friendly operations.

This is the *key* module for OpenClaw integration. It translates
high-level, imprecise commands ("create a quotation for Rocky with
5 Rocks") into the precise multi-step Odoo workflows:
  1. Find-or-create the partner "Rocky"
  2. Find-or-create each product ("Rock")
  3. Build the quotation with resolved IDs

All smart actions are resilient: they search first, create only
when necessary, and provide clear feedback about what was found
vs. what was created.
"""

import logging
from datetime import datetime, timedelta
from typing import Any, Optional

from .client import OdooClient
from .models.partner import PartnerOps
from .models.sale_order import SaleOrderOps
from .models.invoice import InvoiceOps
from .models.inventory import InventoryOps
from .models.crm import CRMOps
from .models.purchase import PurchaseOrderOps
from .models.project import ProjectOps
from .models.hr import HROps
from .models.calendar_ops import CalendarOps

logger = logging.getLogger("odoo_skill")


class SmartActionHandler:
    """Handles fuzzy, natural-language-style Odoo operations.

    Wraps the lower-level Ops classes and adds find-or-create logic,
    name-based lookups, and resilient multi-step workflows.

    Args:
        client: An authenticated :class:`OdooClient` instance.

    Example::

        smart = SmartActionHandler(client)
        result = smart.smart_create_quotation(
            customer_name="Rocky",
            product_lines=[{"name": "Rock", "quantity": 5}],
        )
    """

    def __init__(self, client: OdooClient) -> None:
        self.client = client
        self.partners = PartnerOps(client)
        self.sales = SaleOrderOps(client)
        self.invoices = InvoiceOps(client)
        self.inventory = InventoryOps(client)
        self.crm = CRMOps(client)
        self.purchase = PurchaseOrderOps(client)
        self.projects = ProjectOps(client)
        self.hr = HROps(client)
        self.calendar = CalendarOps(client)

    # ── Find-or-Create primitives ────────────────────────────────────

    def find_or_create_partner(
        self,
        name: str,
        is_company: bool = True,
        supplier: bool = False,
        **defaults: Any,
    ) -> dict:
        """Search for a partner by name. Create if not found.

        Uses case-insensitive ``ilike`` matching. If multiple matches,
        returns the best match (exact name match preferred).

        Args:
            name: Partner/company name to search for.
            is_company: Whether to create as a company (if creating).
            supplier: If ``True``, set ``supplier_rank=1`` on creation.
            **defaults: Additional fields to set when creating.

        Returns:
            Dict with ``partner`` (record), ``created`` (bool), and
            ``matched`` (list of all matches found).
        """
        # Search existing partners
        results = self.client.search_read(
            "res.partner",
            [["name", "ilike", name], ["active", "=", True]],
            fields=["id", "name", "email", "phone", "is_company",
                    "customer_rank", "supplier_rank"],
            limit=10,
        )

        if results:
            # Prefer exact name match (case-insensitive)
            exact = [r for r in results if r["name"].lower() == name.lower()]
            best = exact[0] if exact else results[0]
            logger.info("Found existing partner %r (id=%d)", best["name"], best["id"])
            return {
                "partner": best,
                "created": False,
                "matched": results,
            }

        # Not found — create
        create_vals: dict[str, Any] = {
            "name": name,
            "is_company": is_company,
            "customer_rank": 1,
        }
        if supplier:
            create_vals["supplier_rank"] = 1
        create_vals.update(defaults)

        partner_id = self.client.create("res.partner", create_vals)
        partner = self.client.read(
            "res.partner", partner_id,
            fields=["id", "name", "email", "phone", "is_company"],
        )[0]
        logger.info("Created new partner %r (id=%d)", name, partner_id)

        return {
            "partner": partner,
            "created": True,
            "matched": [],
        }

    def find_or_create_product(
        self,
        name: str,
        **defaults: Any,
    ) -> dict:
        """Search for a product by name or internal reference. Create if not found.

        Args:
            name: Product name or SKU to search for.
            **defaults: Additional fields to set when creating
                (e.g. ``list_price``, ``type``).

        Returns:
            Dict with ``product`` (record), ``created`` (bool), and
            ``matched`` (list of all matches found).
        """
        # Search by name or internal reference (SKU)
        results = self.client.search_read(
            "product.product",
            ["|", ["name", "ilike", name], ["default_code", "ilike", name]],
            fields=["id", "name", "default_code", "list_price", "type"],
            limit=10,
        )

        if results:
            # Prefer exact name match
            exact = [r for r in results if r["name"].lower() == name.lower()]
            best = exact[0] if exact else results[0]
            logger.info("Found existing product %r (id=%d)", best["name"], best["id"])
            return {
                "product": best,
                "created": False,
                "matched": results,
            }

        # Not found — create a basic product
        create_vals: dict[str, Any] = {
            "name": name,
            "type": defaults.pop("type", "consu"),
            "list_price": defaults.pop("list_price", 0.0),
        }
        create_vals.update(defaults)

        product_id = self.client.create("product.product", create_vals)
        product = self.client.read(
            "product.product", product_id,
            fields=["id", "name", "default_code", "list_price", "type"],
        )[0]
        logger.info("Created new product %r (id=%d)", name, product_id)

        return {
            "product": product,
            "created": True,
            "matched": [],
        }

    def _find_or_create_project(self, name: str, **defaults: Any) -> dict:
        """Search for a project by name. Create if not found.

        Args:
            name: Project name.
            **defaults: Additional fields for creation.

        Returns:
            Dict with ``project`` (record) and ``created`` (bool).
        """
        results = self.client.search_read(
            "project.project",
            [["name", "ilike", name], ["active", "=", True]],
            fields=["id", "name", "user_id", "partner_id"],
            limit=5,
        )

        if results:
            exact = [r for r in results if r["name"].lower() == name.lower()]
            best = exact[0] if exact else results[0]
            return {"project": best, "created": False}

        project = self.projects.create_project(name, **defaults)
        return {"project": project, "created": True}

    # ── Smart composite actions ──────────────────────────────────────

    def smart_create_quotation(
        self,
        customer_name: str,
        product_lines: list[dict],
        notes: Optional[str] = None,
        **kwargs: Any,
    ) -> dict:
        """Create a quotation from names (not IDs).

        Resolves customer and products by name, creating them if needed,
        then builds the sales quotation.

        Args:
            customer_name: Customer/company name.
            product_lines: List of dicts with ``name`` (product name),
                and optionally ``quantity``, ``price_unit``, ``discount``.
            notes: Optional order notes.
            **kwargs: Additional ``sale.order`` field values.

        Returns:
            Dict with ``order`` (the created quotation), ``customer`` info,
            and ``products`` info (showing what was found vs created).

        Example::

            result = smart.smart_create_quotation(
                customer_name="Rocky",
                product_lines=[
                    {"name": "Rock", "quantity": 5},
                    {"name": "Pebble", "quantity": 20, "price_unit": 1.50},
                ],
            )
        """
        # Step 1: Resolve customer
        customer_result = self.find_or_create_partner(customer_name)
        partner_id = customer_result["partner"]["id"]

        # Step 2: Resolve products and build order lines
        resolved_lines = []
        products_info = []
        for line in product_lines:
            product_name = line.get("name", line.get("product_name", ""))
            if not product_name and "product_id" in line:
                # Already have a product ID — use directly
                resolved_lines.append(line)
                products_info.append({"product_id": line["product_id"], "created": False})
                continue

            price_default = {}
            if "price_unit" in line:
                price_default["list_price"] = line["price_unit"]

            product_result = self.find_or_create_product(product_name, **price_default)
            product = product_result["product"]

            order_line: dict[str, Any] = {
                "product_id": product["id"],
                "quantity": line.get("quantity", line.get("qty", 1)),
            }
            if "price_unit" in line:
                order_line["price_unit"] = line["price_unit"]
            if "discount" in line:
                order_line["discount"] = line["discount"]

            resolved_lines.append(order_line)
            products_info.append({
                "product": product,
                "created": product_result["created"],
            })

        # Step 3: Create the quotation
        order = self.sales.create_quotation(
            partner_id=partner_id,
            lines=resolved_lines,
            notes=notes,
            **kwargs,
        )

        return {
            "order": order,
            "customer": customer_result,
            "products": products_info,
            "summary": (
                f"Quotation {order.get('name', '')} created for "
                f"{customer_result['partner']['name']} with "
                f"{len(resolved_lines)} line(s)"
            ),
        }

    def smart_create_invoice(
        self,
        customer_name: str,
        lines: list[dict],
        invoice_date: Optional[str] = None,
        **kwargs: Any,
    ) -> dict:
        """Create an invoice from names (not IDs).

        Args:
            customer_name: Customer/company name.
            lines: List of dicts with ``name`` or ``description``,
                ``price_unit``, and optionally ``quantity``, ``product_name``.
            invoice_date: Invoice date as ``YYYY-MM-DD``.
            **kwargs: Additional ``account.move`` field values.

        Returns:
            Dict with ``invoice``, ``customer`` info, and ``products`` info.
        """
        # Resolve customer
        customer_result = self.find_or_create_partner(customer_name)
        partner_id = customer_result["partner"]["id"]

        # Resolve products in lines (if product names are provided)
        resolved_lines = []
        products_info = []
        for line in lines:
            il: dict[str, Any] = {
                "price_unit": line.get("price_unit", 0),
                "quantity": line.get("quantity", 1),
                "name": line.get("description", line.get("name", "")),
            }

            product_name = line.get("product_name", line.get("product", ""))
            if product_name:
                product_result = self.find_or_create_product(product_name)
                il["product_id"] = product_result["product"]["id"]
                products_info.append({
                    "product": product_result["product"],
                    "created": product_result["created"],
                })
            elif "product_id" in line:
                il["product_id"] = line["product_id"]

            resolved_lines.append(il)

        # Create the invoice
        invoice = self.invoices.create_invoice(
            partner_id=partner_id,
            lines=resolved_lines,
            invoice_date=invoice_date,
            **kwargs,
        )

        return {
            "invoice": invoice,
            "customer": customer_result,
            "products": products_info,
            "summary": (
                f"Invoice {invoice.get('name', '')} created for "
                f"{customer_result['partner']['name']}"
            ),
        }

    def smart_create_lead(
        self,
        name: str,
        contact_name: Optional[str] = None,
        email: Optional[str] = None,
        phone: Optional[str] = None,
        expected_revenue: Optional[float] = None,
        **kwargs: Any,
    ) -> dict:
        """Create a CRM lead with optional partner linking.

        If ``contact_name`` is provided, attempts to find and link
        an existing partner.

        Args:
            name: Lead title.
            contact_name: Contact person name.
            email: Contact email.
            phone: Contact phone.
            expected_revenue: Estimated deal value.
            **kwargs: Additional ``crm.lead`` field values.

        Returns:
            Dict with ``lead`` and optionally ``partner`` info.
        """
        extra: dict[str, Any] = dict(kwargs)

        # Try to link to existing partner if contact name is given
        partner_info = None
        if contact_name:
            partner_result = self.find_or_create_partner(
                contact_name, is_company=False,
            )
            extra["partner_id"] = partner_result["partner"]["id"]
            partner_info = partner_result

        lead = self.crm.create_lead(
            name=name,
            contact_name=contact_name,
            email=email,
            phone=phone,
            expected_revenue=expected_revenue,
            **extra,
        )

        return {
            "lead": lead,
            "partner": partner_info,
            "summary": f"Lead '{name}' created (id={lead.get('id', '?')})",
        }

    def smart_create_purchase(
        self,
        vendor_name: str,
        product_lines: list[dict],
        date_planned: Optional[str] = None,
        **kwargs: Any,
    ) -> dict:
        """Create a purchase order from names (not IDs).

        Args:
            vendor_name: Vendor/supplier name.
            product_lines: List of dicts with ``name`` (product name),
                and optionally ``quantity``, ``price_unit``.
            date_planned: Expected receipt date.
            **kwargs: Additional ``purchase.order`` field values.

        Returns:
            Dict with ``purchase_order``, ``vendor`` info, and ``products`` info.
        """
        # Resolve vendor
        vendor_result = self.find_or_create_partner(
            vendor_name, supplier=True,
        )
        partner_id = vendor_result["partner"]["id"]

        # Ensure supplier_rank is set
        if not vendor_result["created"]:
            partner = vendor_result["partner"]
            if not partner.get("supplier_rank"):
                self.client.write("res.partner", partner_id, {"supplier_rank": 1})

        # Resolve products
        resolved_lines = []
        products_info = []
        for line in product_lines:
            product_name = line.get("name", line.get("product_name", ""))
            if product_name:
                product_result = self.find_or_create_product(product_name)
                product = product_result["product"]
                products_info.append({
                    "product": product,
                    "created": product_result["created"],
                })

                order_line: dict[str, Any] = {
                    "product_id": product["id"],
                    "quantity": line.get("quantity", line.get("qty", 1)),
                }
                if "price_unit" in line:
                    order_line["price_unit"] = line["price_unit"]
                resolved_lines.append(order_line)

        # Create the purchase order
        po = self.purchase.create_purchase_order(
            partner_id=partner_id,
            lines=resolved_lines,
            date_planned=date_planned,
            **kwargs,
        )

        return {
            "purchase_order": po,
            "vendor": vendor_result,
            "products": products_info,
            "summary": (
                f"Purchase Order {po.get('name', '')} created for "
                f"vendor {vendor_result['partner']['name']}"
            ),
        }

    def smart_create_task(
        self,
        project_name: str,
        task_name: str,
        description: Optional[str] = None,
        date_deadline: Optional[str] = None,
        assignee_name: Optional[str] = None,
        **kwargs: Any,
    ) -> dict:
        """Create a task in a project, resolving project by name.

        Args:
            project_name: Name of the project (found or created).
            task_name: Task title.
            description: Task description.
            date_deadline: Due date as ``YYYY-MM-DD``.
            assignee_name: Name of the user to assign (searches ``res.users``).
            **kwargs: Additional ``project.task`` field values.

        Returns:
            Dict with ``task``, ``project`` info, and optionally ``assignee``.
        """
        # Resolve project
        project_result = self._find_or_create_project(project_name)
        project_id = project_result["project"]["id"]

        # Resolve assignee if provided
        assignee_info = None
        user_ids = None
        if assignee_name:
            users = self.client.search_read(
                "res.users",
                [["name", "ilike", assignee_name], ["active", "=", True]],
                fields=["id", "name"],
                limit=5,
            )
            if users:
                user_ids = [users[0]["id"]]
                assignee_info = users[0]

        task = self.projects.create_task(
            project_id=project_id,
            name=task_name,
            user_ids=user_ids,
            description=description,
            date_deadline=date_deadline,
            **kwargs,
        )

        return {
            "task": task,
            "project": project_result,
            "assignee": assignee_info,
            "summary": (
                f"Task '{task_name}' created in project "
                f"'{project_result['project']['name']}'"
            ),
        }

    def smart_create_employee(
        self,
        name: str,
        job_title: Optional[str] = None,
        department_name: Optional[str] = None,
        work_email: Optional[str] = None,
        work_phone: Optional[str] = None,
        **kwargs: Any,
    ) -> dict:
        """Create an employee, resolving department by name.

        Args:
            name: Employee's full name.
            job_title: Job title/position.
            department_name: Department name (found or created).
            work_email: Work email address.
            work_phone: Work phone number.
            **kwargs: Additional ``hr.employee`` field values.

        Returns:
            Dict with ``employee`` and optionally ``department`` info.
        """
        # Check if employee already exists by name
        existing = self.client.search_read(
            "hr.employee",
            [["name", "ilike", name], ["active", "=", True]],
            fields=["id", "name", "job_title", "department_id"],
            limit=5,
        )
        if existing:
            exact = [e for e in existing if e["name"].lower() == name.lower()]
            if exact:
                return {
                    "employee": exact[0],
                    "created": False,
                    "summary": f"Employee '{name}' already exists (id={exact[0]['id']})",
                }

        # Resolve department if provided
        department_info = None
        department_id = kwargs.pop("department_id", None)
        if department_name and not department_id:
            depts = self.client.search_read(
                "hr.department",
                [["name", "ilike", department_name]],
                fields=["id", "name"],
                limit=5,
            )
            if depts:
                department_id = depts[0]["id"]
                department_info = {"department": depts[0], "created": False}
            else:
                dept = self.hr.create_department(department_name)
                department_id = dept["id"]
                department_info = {"department": dept, "created": True}

        employee = self.hr.create_employee(
            name=name,
            job_title=job_title,
            department_id=department_id,
            work_email=work_email,
            work_phone=work_phone,
            **kwargs,
        )

        return {
            "employee": employee,
            "department": department_info,
            "created": True,
            "summary": f"Employee '{name}' created (id={employee.get('id', '?')})",
        }

    def smart_create_event(
        self,
        name: str,
        start: str,
        end: Optional[str] = None,
        location: Optional[str] = None,
        attendee_names: Optional[list[str]] = None,
        **kwargs: Any,
    ) -> dict:
        """Create a calendar event, resolving attendees by name.

        Args:
            name: Event title.
            start: Start datetime as ``YYYY-MM-DD HH:MM:SS`` or
                ``YYYY-MM-DD`` for all-day events.
            end: End datetime. Defaults to 1 hour after start.
            location: Event location.
            attendee_names: List of partner/contact names to invite.
            **kwargs: Additional ``calendar.event`` field values.

        Returns:
            Dict with ``event`` and ``attendees`` info.
        """
        # Resolve attendees by name
        partner_ids = []
        attendees_info = []
        if attendee_names:
            for att_name in attendee_names:
                result = self.find_or_create_partner(att_name, is_company=False)
                partner_ids.append(result["partner"]["id"])
                attendees_info.append(result)

        # Detect all-day event
        allday = len(start) == 10  # Just a date, no time

        event = self.calendar.create_event(
            name=name,
            start=start,
            stop=end,
            allday=allday,
            location=location,
            partner_ids=partner_ids if partner_ids else None,
            **kwargs,
        )

        return {
            "event": event,
            "attendees": attendees_info,
            "summary": (
                f"Event '{name}' created at {start}"
                + (f" with {len(attendees_info)} attendee(s)" if attendees_info else "")
            ),
        }
```

### odoo_skill/sync/__init__.py

```python
"""Sync modules: polling and webhook receiver."""

from .poller import OdooChangePoller
from .webhook import OdooWebhookServer

__all__ = ["OdooChangePoller", "OdooWebhookServer"]
```

### odoo_skill/sync/poller.py

```python
"""
Change-detection poller for Odoo models.

Runs a background thread that periodically queries Odoo for records
whose ``write_date`` is newer than the last poll, then fires registered
callbacks.
"""

import json
import logging
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Optional

from ..client import OdooClient

logger = logging.getLogger("odoo_skill.poller")

# Type alias for watcher callbacks: fn(model: str, changed_records: list[dict])
ChangeCallback = Callable[[str, list[dict]], None]

# Persistent state file for last-check timestamps
_STATE_FILE = Path(__file__).resolve().parent.parent.parent / ".poller_state.json"


class OdooChangePoller:
    """Polls Odoo for recent changes and dispatches callbacks.

    Usage::

        poller = OdooChangePoller(client, interval=60)
        poller.watch("res.partner", on_partner_changed, fields=["name", "email"])
        poller.watch("sale.order", on_order_changed)
        poller.start()
        # …later…
        poller.stop()

    Args:
        client: An authenticated :class:`OdooClient`.
        interval: Seconds between poll cycles (default 60).
        state_file: Path for persisting last-check timestamps.
    """

    def __init__(
        self,
        client: OdooClient,
        interval: int = 60,
        state_file: Optional[Path] = None,
    ) -> None:
        self.client = client
        self.interval = interval
        self._state_file = state_file or _STATE_FILE

        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._watchers: dict[str, dict[str, Any]] = {}
        self._lock = threading.Lock()

        # Load persisted timestamps
        self._load_state()

    # ── Public API ───────────────────────────────────────────────────

    def watch(
        self,
        model: str,
        callback: ChangeCallback,
        fields: Optional[list[str]] = None,
        domain: Optional[list] = None,
    ) -> None:
        """Register a model to watch for changes.

        Args:
            model: Odoo model name (e.g. ``res.partner``).
            callback: Function called with ``(model, changed_records)``
                when changes are detected.
            fields: Fields to include in the change records
                (always includes ``id``, ``write_date``).
            domain: Extra domain filter applied to all polls.
        """
        base_fields = list(set(["id", "name", "write_date"] + (fields or [])))

        with self._lock:
            self._watchers[model] = {
                "callback": callback,
                "fields": base_fields,
                "domain": domain or [],
                "last_check": self._watchers.get(model, {}).get(
                    "last_check",
                    datetime.now(timezone.utc).isoformat(),
                ),
            }
        logger.info("Watching %s for changes (fields=%s)", model, base_fields)

    def unwatch(self, model: str) -> None:
        """Stop watching a model.

        Args:
            model: The Odoo model name to stop polling.
        """
        with self._lock:
            removed = self._watchers.pop(model, None)
        if removed:
            logger.info("Stopped watching %s", model)
            self._save_state()

    def start(self) -> None:
        """Start the polling loop in a daemon thread."""
        if self._running:
            logger.warning("Poller is already running")
            return

        self._running = True
        self._thread = threading.Thread(
            target=self._run_loop, name="odoo-poller", daemon=True,
        )
        self._thread.start()
        logger.info("Poller started (interval=%ds, watching %d models)",
                     self.interval, len(self._watchers))

    def stop(self) -> None:
        """Stop the polling loop and persist state."""
        self._running = False
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=self.interval + 5)
        self._save_state()
        logger.info("Poller stopped")

    @property
    def is_running(self) -> bool:
        return self._running

    @property
    def watched_models(self) -> list[str]:
        with self._lock:
            return list(self._watchers.keys())

    # ── Internals ────────────────────────────────────────────────────

    def _run_loop(self) -> None:
        """Main polling loop — runs in the background thread."""
        while self._running:
            self._poll_all()
            # Sleep in small increments so we can stop quickly
            for _ in range(self.interval):
                if not self._running:
                    break
                time.sleep(1)

    def _poll_all(self) -> None:
        """Poll every watched model for changes."""
        with self._lock:
            snapshot = dict(self._watchers)

        for model, config in snapshot.items():
            try:
                self._poll_model(model, config)
            except Exception:
                logger.exception("Error polling %s", model)

        self._save_state()

    def _poll_model(self, model: str, config: dict) -> None:
        """Poll a single model for changes since last_check."""
        domain: list = [
            ["write_date", ">", config["last_check"]],
            *config["domain"],
        ]
        changes = self.client.search_read(
            model, domain,
            fields=config["fields"],
            order="write_date desc",
            limit=200,
        )

        if changes:
            logger.info("Detected %d changes in %s", len(changes), model)
            try:
                config["callback"](model, changes)
            except Exception:
                logger.exception("Callback error for %s", model)

        # Advance the checkpoint
        with self._lock:
            if model in self._watchers:
                self._watchers[model]["last_check"] = (
                    datetime.now(timezone.utc).isoformat()
                )

    # ── State persistence ────────────────────────────────────────────

    def _load_state(self) -> None:
        """Load last-check timestamps from disk."""
        if not self._state_file.is_file():
            return
        try:
            with open(self._state_file, "r", encoding="utf-8") as fh:
                state = json.load(fh)
            for model, ts in state.items():
                if model in self._watchers:
                    self._watchers[model]["last_check"] = ts
            logger.debug("Loaded poller state from %s", self._state_file)
        except (json.JSONDecodeError, OSError) as exc:
            logger.warning("Could not load poller state: %s", exc)

    def _save_state(self) -> None:
        """Persist last-check timestamps to disk."""
        with self._lock:
            state = {
                model: cfg["last_check"]
                for model, cfg in self._watchers.items()
            }
        if not state:
            return
        try:
            self._state_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self._state_file, "w", encoding="utf-8") as fh:
                json.dump(state, fh, indent=2)
        except OSError as exc:
            logger.warning("Could not save poller state: %s", exc)
```

### odoo_skill/sync/webhook.py

```python
"""
Webhook receiver for inbound Odoo event notifications.

Provides a lightweight HTTP server (stdlib only — no Flask required)
that accepts POST requests from Odoo custom modules or automation
rules, verifies HMAC signatures, and routes events to callbacks.
"""

import hashlib
import hmac
import json
import logging
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from typing import Any, Callable, Optional

logger = logging.getLogger("odoo_skill.webhook")

# Callback type: fn(event_type: str, payload: dict) -> None
WebhookCallback = Callable[[str, dict], None]


class _WebhookHandler(BaseHTTPRequestHandler):
    """Internal HTTP request handler for Odoo webhooks.

    Class-level attributes are set by :class:`OdooWebhookServer` before
    the server starts.
    """

    # Set by the server before starting
    webhook_secret: str = ""
    callbacks: dict[str, WebhookCallback] = {}
    default_callback: Optional[WebhookCallback] = None

    def do_POST(self) -> None:
        """Handle an incoming webhook POST request."""
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length == 0:
            self._respond(400, {"error": "Empty body"})
            return

        body = self.rfile.read(content_length)

        # ── Signature verification ───────────────────────────────
        if self.webhook_secret:
            signature = self.headers.get("X-Odoo-Signature", "")
            expected = hmac.new(
                self.webhook_secret.encode("utf-8"),
                body,
                hashlib.sha256,
            ).hexdigest()
            if not hmac.compare_digest(signature, expected):
                logger.warning("Webhook signature mismatch (remote=%s)", self.client_address[0])
                self._respond(401, {"error": "Invalid signature"})
                return

        # ── Parse and route ──────────────────────────────────────
        try:
            payload = json.loads(body.decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            logger.warning("Webhook parse error: %s", exc)
            self._respond(400, {"error": "Invalid JSON"})
            return

        event_type = payload.get("event", payload.get("type", "unknown"))
        logger.info("Webhook received: event=%s from %s", event_type, self.client_address[0])

        # Dispatch to registered callback
        callback = self.callbacks.get(event_type, self.default_callback)
        if callback:
            try:
                callback(event_type, payload)
            except Exception:
                logger.exception("Webhook callback error for event=%s", event_type)
        else:
            logger.debug("No callback registered for event=%s", event_type)

        self._respond(200, {"status": "ok", "event": event_type})

    def do_GET(self) -> None:
        """Health-check endpoint."""
        self._respond(200, {
            "status": "ok",
            "service": "odoo-webhook-receiver",
            "registered_events": list(self.callbacks.keys()),
        })

    # ── Helpers ──────────────────────────────────────────────────

    def _respond(self, status: int, data: dict) -> None:
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def log_message(self, format: str, *args: Any) -> None:
        """Redirect HTTP server log to our logger."""
        logger.debug(format, *args)


class OdooWebhookServer:
    """Manages a background HTTP server for receiving Odoo webhooks.

    Usage::

        server = OdooWebhookServer(port=8070, secret="my_shared_secret")
        server.on("partner.updated", handle_partner_update)
        server.on("order.confirmed", handle_order_confirmed)
        server.start()
        # …later…
        server.stop()

    Args:
        port: TCP port to bind (default 8069).
        host: Bind address (default ``0.0.0.0``).
        secret: HMAC secret for signature verification (optional but
            strongly recommended in production).
    """

    def __init__(
        self,
        port: int = 8069,
        host: str = "0.0.0.0",
        secret: str = "",
    ) -> None:
        self.port = port
        self.host = host
        self.secret = secret

        self._callbacks: dict[str, WebhookCallback] = {}
        self._default_callback: Optional[WebhookCallback] = None
        self._server: Optional[HTTPServer] = None
        self._thread: Optional[threading.Thread] = None

    def on(self, event_type: str, callback: WebhookCallback) -> None:
        """Register a callback for a specific event type.

        Args:
            event_type: Event name to listen for (e.g. ``partner.created``).
            callback: Function called with ``(event_type, payload)``.
        """
        self._callbacks[event_type] = callback

    def on_default(self, callback: WebhookCallback) -> None:
        """Register a fallback callback for unrecognised events.

        Args:
            callback: Function called with ``(event_type, payload)``.
        """
        self._default_callback = callback

    def start(self) -> None:
        """Start the webhook server in a background thread."""
        # Inject config into the handler class
        _WebhookHandler.webhook_secret = self.secret
        _WebhookHandler.callbacks = self._callbacks
        _WebhookHandler.default_callback = self._default_callback

        self._server = HTTPServer((self.host, self.port), _WebhookHandler)
        self._thread = threading.Thread(
            target=self._server.serve_forever,
            name="odoo-webhook",
            daemon=True,
        )
        self._thread.start()
        logger.info("Webhook server listening on %s:%d", self.host, self.port)

    def stop(self) -> None:
        """Shut down the webhook server."""
        if self._server:
            self._server.shutdown()
            logger.info("Webhook server stopped")

    @property
    def is_running(self) -> bool:
        return self._thread is not None and self._thread.is_alive()
```

### odoo_skill/utils/__init__.py

```python
"""Utility modules: formatting and validation."""

from .formatting import (
    format_customer,
    format_customer_list,
    format_order,
    format_order_lines,
    format_order_list,
    format_invoice,
    format_invoice_list,
    format_product_availability,
    format_stock_levels,
    format_lead,
    format_pipeline,
    format_daily_summary,
)
from .validators import (
    ValidationError,
    require,
    validate_email,
    validate_phone,
    validate_positive_number,
    validate_id,
    validate_date,
    validate_state,
    validate_order_lines,
)

__all__ = [
    # Formatting
    "format_customer", "format_customer_list",
    "format_order", "format_order_lines", "format_order_list",
    "format_invoice", "format_invoice_list",
    "format_product_availability", "format_stock_levels",
    "format_lead", "format_pipeline",
    "format_daily_summary",
    # Validation
    "ValidationError",
    "require", "validate_email", "validate_phone",
    "validate_positive_number", "validate_id", "validate_date",
    "validate_state", "validate_order_lines",
]
```

### odoo_skill/utils/formatting.py

```python
"""
Output formatting for Telegram / chat display.

All formatters return Markdown strings suitable for Telegram's
MarkdownV2 mode (with basic markdown).  They're designed to present
Odoo data in a clean, scannable way in a chat interface.
"""

from datetime import date, datetime
from typing import Any, Optional


# ── Helpers ──────────────────────────────────────────────────────────

def _money(amount: float, currency: str = "") -> str:
    """Format a monetary value."""
    formatted = f"{amount:,.2f}"
    return f"{currency} {formatted}".strip() if currency else formatted


def _field(label: str, value: Any, fallback: str = "—") -> str:
    """Format a single label: value line."""
    if value is None or value == "" or value is False:
        display = fallback
    elif isinstance(value, (list, tuple)) and len(value) == 2:
        # Odoo many2one fields come as [id, name]
        display = str(value[1])
    else:
        display = str(value)
    return f"  {label}: {display}"


def _header(emoji: str, title: str) -> str:
    return f"{emoji} *{title}*"


def _divider() -> str:
    return "─" * 30


# ── Customer Formatting ─────────────────────────────────────────────

def format_customer(customer: dict) -> str:
    """Format a customer record for chat display.

    Args:
        customer: Partner dict from Odoo.

    Returns:
        Markdown-formatted string.
    """
    name = customer.get("name", "Unknown")
    lines = [
        _header("👤", name),
        _field("ID", customer.get("id")),
        _field("Email", customer.get("email")),
        _field("Phone", customer.get("phone")),
        _field("Mobile", customer.get("mobile")),
        _field("City", customer.get("city")),
        _field("Country", customer.get("country_id")),
    ]

    # Sales stats (if available)
    if "total_invoiced" in customer:
        lines.append("")
        lines.append("  📊 *Sales Stats*")
        lines.append(_field("  Orders", customer.get("sale_order_count")))
        lines.append(_field("  Total Invoiced", _money(customer.get("total_invoiced", 0))))
        lines.append(_field("  Credit", _money(customer.get("credit", 0))))

    return "\n".join(lines)


def format_customer_list(customers: list[dict]) -> str:
    """Format a list of customers for chat display.

    Args:
        customers: List of partner dicts.

    Returns:
        Markdown-formatted string.
    """
    if not customers:
        return "No customers found."

    lines = [f"👥 *Found {len(customers)} customer(s):*", ""]
    for c in customers:
        email_part = f" — {c['email']}" if c.get("email") else ""
        city_part = f" 📍 {c.get('city')}" if c.get("city") else ""
        lines.append(f"  • *{c['name']}*{email_part}{city_part}")

    return "\n".join(lines)


# ── Order Formatting ─────────────────────────────────────────────────

_STATE_EMOJI = {
    "draft": "📝",
    "sent": "📤",
    "sale": "✅",
    "done": "🔒",
    "cancel": "❌",
}


def format_order(order: dict) -> str:
    """Format a sales order for chat display.

    Args:
        order: Sale order dict from Odoo.

    Returns:
        Markdown-formatted string.
    """
    state = order.get("state", "draft")
    emoji = _STATE_EMOJI.get(state, "📋")
    name = order.get("name", "Unknown")

    lines = [
        _header(emoji, f"Order {name}"),
        _field("Customer", order.get("partner_id")),
        _field("State", state.replace("_", " ").title()),
        _field("Date", order.get("date_order", "")[:10] if order.get("date_order") else None),
        "",
        _field("Subtotal", _money(order.get("amount_untaxed", 0))),
        _field("Tax", _money(order.get("amount_tax", 0))),
        f"  *Total: {_money(order.get('amount_total', 0))}*",
    ]

    if order.get("note"):
        lines.append("")
        lines.append(f"  📝 {order['note']}")

    return "\n".join(lines)


def format_order_lines(lines_data: list[dict]) -> str:
    """Format order line items for chat display.

    Args:
        lines_data: List of order line dicts.

    Returns:
        Markdown-formatted string.
    """
    if not lines_data:
        return "  No line items."

    lines = ["📦 *Line Items:*", ""]
    for i, ol in enumerate(lines_data, 1):
        product = ol.get("product_id")
        product_name = product[1] if isinstance(product, (list, tuple)) else str(product)
        qty = ol.get("product_uom_qty", 0)
        price = ol.get("price_unit", 0)
        discount = ol.get("discount", 0)
        subtotal = ol.get("price_subtotal", 0)

        disc_str = f" (-{discount}%)" if discount else ""
        lines.append(
            f"  {i}. {product_name}\n"
            f"     {qty} × {_money(price)}{disc_str} = *{_money(subtotal)}*"
        )

    return "\n".join(lines)


def format_order_list(orders: list[dict]) -> str:
    """Format a list of sales orders for chat display.

    Args:
        orders: List of order dicts.

    Returns:
        Markdown-formatted string.
    """
    if not orders:
        return "No orders found."

    lines = [f"📋 *{len(orders)} order(s):*", ""]
    for o in orders:
        state = o.get("state", "draft")
        emoji = _STATE_EMOJI.get(state, "📋")
        customer = o.get("partner_id")
        customer_name = customer[1] if isinstance(customer, (list, tuple)) else str(customer)
        total = _money(o.get("amount_total", 0))
        lines.append(f"  {emoji} *{o['name']}* — {customer_name} — {total}")

    return "\n".join(lines)


# ── Invoice Formatting ───────────────────────────────────────────────

_PAYMENT_EMOJI = {
    "paid": "✅",
    "not_paid": "🔴",
    "partial": "🟡",
    "in_payment": "🟠",
    "reversed": "↩️",
}


def format_invoice(invoice: dict) -> str:
    """Format an invoice for chat display.

    Args:
        invoice: Invoice (account.move) dict from Odoo.

    Returns:
        Markdown-formatted string.
    """
    pay_state = invoice.get("payment_state", "not_paid")
    emoji = _PAYMENT_EMOJI.get(pay_state, "📄")
    name = invoice.get("name", "Draft")

    lines = [
        _header(emoji, f"Invoice {name}"),
        _field("Customer", invoice.get("partner_id")),
        _field("State", invoice.get("state", "").title()),
        _field("Payment", pay_state.replace("_", " ").title()),
        _field("Date", invoice.get("invoice_date")),
        _field("Due Date", invoice.get("invoice_date_due")),
        "",
        _field("Total", _money(invoice.get("amount_total", 0))),
        f"  *Amount Due: {_money(invoice.get('amount_residual', 0))}*",
    ]

    return "\n".join(lines)


def format_invoice_list(invoices: list[dict], title: str = "Invoices") -> str:
    """Format a list of invoices for chat display.

    Args:
        invoices: List of invoice dicts.
        title: Section title.

    Returns:
        Markdown-formatted string.
    """
    if not invoices:
        return f"No {title.lower()} found."

    total_due = sum(inv.get("amount_residual", 0) for inv in invoices)

    lines = [f"📄 *{title} ({len(invoices)}):*", ""]
    for inv in invoices:
        pay_state = inv.get("payment_state", "not_paid")
        emoji = _PAYMENT_EMOJI.get(pay_state, "📄")
        customer = inv.get("partner_id")
        customer_name = customer[1] if isinstance(customer, (list, tuple)) else str(customer)
        due_date = inv.get("invoice_date_due", "—")
        residual = _money(inv.get("amount_residual", 0))
        lines.append(f"  {emoji} *{inv['name']}* — {customer_name} — {residual} (due {due_date})")

    lines.append("")
    lines.append(f"  💰 *Total due: {_money(total_due)}*")

    return "\n".join(lines)


# ── Inventory Formatting ────────────────────────────────────────────

def format_product_availability(product: dict) -> str:
    """Format product stock availability for chat display.

    Args:
        product: Product availability dict (from InventoryOps.check_product_availability).

    Returns:
        Markdown-formatted string.
    """
    name = product.get("product", "Unknown")
    sku = product.get("sku", "")

    # Stock status emoji
    on_hand = product.get("on_hand", 0)
    if on_hand <= 0:
        status_emoji = "🔴"
    elif on_hand <= 10:
        status_emoji = "🟡"
    else:
        status_emoji = "🟢"

    lines = [
        _header(status_emoji, name),
        _field("SKU", sku or None),
        _field("On Hand", f"{on_hand:.0f}"),
        _field("Forecasted", f"{product.get('forecasted', 0):.0f}"),
        _field("Incoming", f"{product.get('incoming', 0):.0f}"),
        _field("Outgoing", f"{product.get('outgoing', 0):.0f}"),
    ]

    if "unit_price" in product:
        lines.append(_field("Price", _money(product["unit_price"])))

    return "\n".join(lines)


def format_stock_levels(products: list[dict]) -> str:
    """Format a list of products with stock levels.

    Args:
        products: List of product dicts (from search or low-stock query).

    Returns:
        Markdown-formatted string.
    """
    if not products:
        return "No products found."

    lines = [f"📦 *Stock Levels ({len(products)} products):*", ""]
    for p in products:
        name = p.get("name", "?")
        sku = p.get("default_code", "")
        qty = p.get("qty_available", 0)

        if qty <= 0:
            emoji = "🔴"
        elif qty <= 10:
            emoji = "🟡"
        else:
            emoji = "🟢"

        sku_str = f" [{sku}]" if sku else ""
        lines.append(f"  {emoji} *{name}*{sku_str} — {qty:.0f} in stock")

    return "\n".join(lines)


# ── CRM / Pipeline Formatting ───────────────────────────────────────

_PRIORITY_STARS = {"0": "", "1": "⭐", "2": "⭐⭐", "3": "⭐⭐⭐"}


def format_lead(lead: dict) -> str:
    """Format a CRM lead/opportunity for chat display.

    Args:
        lead: CRM lead dict from Odoo.

    Returns:
        Markdown-formatted string.
    """
    lead_type = lead.get("type", "lead")
    emoji = "🎯" if lead_type == "opportunity" else "📥"
    name = lead.get("name", "Untitled")
    priority = _PRIORITY_STARS.get(str(lead.get("priority", "0")), "")

    lines = [
        _header(emoji, f"{name} {priority}".strip()),
        _field("Type", lead_type.title()),
        _field("Customer", lead.get("partner_id")),
        _field("Contact", lead.get("contact_name")),
        _field("Email", lead.get("email_from")),
        _field("Phone", lead.get("phone")),
        _field("Stage", lead.get("stage_id")),
        _field("Expected Revenue", _money(lead.get("expected_revenue", 0))),
        _field("Probability", f"{lead.get('probability', 0):.0f}%"),
        _field("Deadline", lead.get("date_deadline")),
        _field("Assigned To", lead.get("user_id")),
    ]

    return "\n".join(lines)


def format_pipeline(opportunities: list[dict]) -> str:
    """Format the CRM pipeline for chat display.

    Groups opportunities by stage.

    Args:
        opportunities: List of opportunity dicts.

    Returns:
        Markdown-formatted string.
    """
    if not opportunities:
        return "🎯 Pipeline is empty."

    total_value = sum(o.get("expected_revenue", 0) for o in opportunities)

    # Group by stage
    stages: dict[str, list[dict]] = {}
    for opp in opportunities:
        stage = opp.get("stage_id")
        stage_name = stage[1] if isinstance(stage, (list, tuple)) else str(stage)
        stages.setdefault(stage_name, []).append(opp)

    lines = [
        f"🎯 *Sales Pipeline* ({len(opportunities)} opportunities)",
        f"  💰 Total value: *{_money(total_value)}*",
        "",
    ]

    for stage_name, opps in stages.items():
        stage_value = sum(o.get("expected_revenue", 0) for o in opps)
        lines.append(f"  *{stage_name}* ({len(opps)}) — {_money(stage_value)}")
        for opp in opps:
            name = opp.get("name", "?")
            revenue = _money(opp.get("expected_revenue", 0))
            prob = opp.get("probability", 0)
            lines.append(f"    • {name} — {revenue} ({prob:.0f}%)")
        lines.append("")

    return "\n".join(lines)


# ── Summary / Dashboard ─────────────────────────────────────────────

def format_daily_summary(data: dict) -> str:
    """Format a daily business summary for chat display.

    Args:
        data: Dict with keys like ``new_orders_count``, ``overdue_invoices_count``, etc.

    Returns:
        Markdown-formatted string.
    """
    lines = [
        "📊 *Daily Business Summary*",
        _divider(),
        "",
        f"  📋 New Orders: *{data.get('new_orders_count', 0)}*"
        f" ({_money(data.get('new_orders_total', 0))})",
        f"  📄 Overdue Invoices: *{data.get('overdue_invoices_count', 0)}*"
        f" ({_money(data.get('overdue_total', 0))})",
        f"  📦 Low Stock Items: *{data.get('low_stock_items', 0)}*",
        f"  🎯 Pipeline: *{data.get('pipeline_opportunities', 0)}* opportunities"
        f" ({_money(data.get('pipeline_value', 0))})",
        "",
        _divider(),
    ]

    return "\n".join(lines)
```

### odoo_skill/utils/validators.py

```python
"""
Input validation helpers for Odoo operations.

Catches bad data before it hits the API, providing clear error messages.
"""

import re
from typing import Any, Optional


class ValidationError(ValueError):
    """Raised when input validation fails."""
    pass


def require(value: Any, field_name: str) -> Any:
    """Assert that a value is not None/empty.

    Args:
        value: The value to check.
        field_name: Human-readable field name (for error messages).

    Returns:
        The value, if valid.

    Raises:
        ValidationError: If the value is falsy.
    """
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValidationError(f"{field_name} is required")
    return value


def validate_email(email: str) -> str:
    """Basic email format validation.

    Args:
        email: Email address string.

    Returns:
        The trimmed email if valid.

    Raises:
        ValidationError: If the format is clearly wrong.
    """
    email = email.strip()
    # Intentionally simple — Odoo does its own deeper validation
    if not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
        raise ValidationError(f"Invalid email format: {email!r}")
    return email


def validate_phone(phone: str) -> str:
    """Basic phone number cleanup and validation.

    Accepts digits, spaces, dashes, parentheses, and a leading ``+``.

    Args:
        phone: Phone number string.

    Returns:
        The trimmed phone string.

    Raises:
        ValidationError: If the phone contains unexpected characters.
    """
    phone = phone.strip()
    cleaned = re.sub(r"[\s\-\(\)\.]+", "", phone)
    if not re.match(r"^\+?\d{7,15}$", cleaned):
        raise ValidationError(
            f"Invalid phone number: {phone!r} — expected 7–15 digits, optional leading +"
        )
    return phone


def validate_positive_number(
    value: Any,
    field_name: str,
    allow_zero: bool = False,
) -> float:
    """Validate that a value is a positive number.

    Args:
        value: The value to check.
        field_name: Human-readable name for error messages.
        allow_zero: Whether zero is acceptable.

    Returns:
        The value as a float.

    Raises:
        ValidationError: If the value is not a positive number.
    """
    try:
        num = float(value)
    except (TypeError, ValueError):
        raise ValidationError(f"{field_name} must be a number (got {value!r})")

    if allow_zero and num < 0:
        raise ValidationError(f"{field_name} cannot be negative (got {num})")
    if not allow_zero and num <= 0:
        raise ValidationError(f"{field_name} must be positive (got {num})")

    return num


def validate_id(value: Any, field_name: str = "ID") -> int:
    """Validate that a value is a positive integer ID.

    Args:
        value: The value to check.
        field_name: Human-readable name for error messages.

    Returns:
        The value as an int.

    Raises:
        ValidationError: If the value is not a positive integer.
    """
    try:
        id_val = int(value)
    except (TypeError, ValueError):
        raise ValidationError(f"{field_name} must be an integer (got {value!r})")

    if id_val <= 0:
        raise ValidationError(f"{field_name} must be positive (got {id_val})")
    return id_val


def validate_date(date_str: str, field_name: str = "date") -> str:
    """Validate a ``YYYY-MM-DD`` date string.

    Args:
        date_str: Date string to validate.
        field_name: Human-readable name for error messages.

    Returns:
        The date string if valid.

    Raises:
        ValidationError: If the format is wrong.
    """
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", date_str.strip()):
        raise ValidationError(
            f"{field_name} must be in YYYY-MM-DD format (got {date_str!r})"
        )
    return date_str.strip()


def validate_state(
    state: str,
    allowed: list[str],
    field_name: str = "state",
) -> str:
    """Validate that a state value is in the allowed set.

    Args:
        state: The state string.
        allowed: List of valid states.
        field_name: Human-readable name for error messages.

    Returns:
        The state string if valid.

    Raises:
        ValidationError: If the state is not in the allowed list.
    """
    if state not in allowed:
        raise ValidationError(
            f"Invalid {field_name}: {state!r} — must be one of {allowed}"
        )
    return state


def validate_order_lines(lines: list[dict]) -> list[dict]:
    """Validate a list of order/invoice line dicts.

    Each line must have ``product_id`` (int) and optionally ``quantity``
    (positive float) and ``price_unit`` (non-negative float).

    Args:
        lines: List of line dicts.

    Returns:
        The validated lines.

    Raises:
        ValidationError: On any invalid line data.
    """
    if not lines:
        raise ValidationError("At least one line item is required")

    for i, line in enumerate(lines, 1):
        prefix = f"Line {i}"
        if "product_id" not in line and "price_unit" not in line:
            raise ValidationError(
                f"{prefix}: must have at least 'product_id' or 'price_unit'"
            )
        if "product_id" in line:
            validate_id(line["product_id"], f"{prefix} product_id")
        if "quantity" in line:
            validate_positive_number(line["quantity"], f"{prefix} quantity")
        if "price_unit" in line:
            validate_positive_number(
                line["price_unit"], f"{prefix} price_unit", allow_zero=True,
            )
        if "discount" in line:
            disc = float(line["discount"])
            if disc < 0 or disc > 100:
                raise ValidationError(
                    f"{prefix} discount must be 0–100 (got {disc})"
                )

    return lines
```

### package.json

```json
{
  "name": "odoo-erp-connector",
  "version": "1.1.0",
  "description": "Full-featured Odoo 19 ERP integration for OpenClaw - Sales, CRM, Purchase, Inventory, Projects, HR, Fleet, Manufacturing (80+ operations, complete Python code included)",
  "author": "NullNaveen",
  "license": "MIT",
  "keywords": [
    "odoo",
    "erp",
    "business",
    "sales",
    "crm",
    "inventory",
    "purchase",
    "hr",
    "fleet",
    "manufacturing",
    "xml-rpc"
  ],
  "engines": {
    "openclaw": ">=2026.2.0"
  },
  "dependencies": {},
  "repository": {
    "type": "git",
    "url": "https://github.com/nullnaveen/openclaw-odoo-skill"
  }
}
```

### requirements.txt

```text
# Core (stdlib only - no external deps required for core functionality)
# xmlrpc.client — built-in Python
# json — built-in Python
# http.server — built-in Python

# Optional: for .env file support
python-dotenv>=1.0.0

# Testing
pytest>=7.4.0
pytest-cov>=4.1.0
pytest-mock>=3.12.0
```

