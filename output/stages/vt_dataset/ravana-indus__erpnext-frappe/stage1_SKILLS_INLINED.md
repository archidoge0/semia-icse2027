# Business Claw Skills

High-level business workflows that combine multiple MCP tools into reusable, executable skills for ERPNext.

## Overview

Skills are pre-defined workflows stored as JSON files in [`definitions/`](definitions/). Each skill defines:
- **Triggers**: Natural language patterns that activate the skill
- **Tools**: MCP tools to execute in sequence
- **Input Schema**: Required and optional parameters
- **Workflow Steps**: Ordered execution plan with variable substitution
- **Guardrails**: Validation rules for safe execution
- **Output Template**: Formatted response message

## Available Skills

### CRM Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`create_customer`](definitions/create_customer.json) | Create a new customer with contact and address | crm |
| [`create_lead`](definitions/create_lead.json) | Register a new lead | crm |
| [`create_supplier`](definitions/create_supplier.json) | Add a new supplier | crm |

### Sales Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`create_sales_order`](definitions/create_sales_order.json) | Create a sales order | sales |
| [`create_quotation`](definitions/create_quotation.json) | Create a quotation | sales |
| [`create_invoice`](definitions/create_invoice.json) | Generate sales invoice | sales |
| [`complete_sales_workflow`](definitions/complete_sales_workflow.json) | Full Quotation → SO → Invoice → Payment | sales |

### Purchase Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`create_purchase_order`](definitions/create_purchase_order.json) | Create a purchase order | purchase |

### Inventory Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`create_item`](definitions/create_item.json) | Create new item in inventory | inventory |
| [`stock_entry`](definitions/stock_entry.json) | Record stock movements | inventory |

### Project Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`create_project`](definitions/create_project.json) | Create a new project | project |

### Financial Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`process_payment`](definitions/process_payment.json) | Record payment entry | payments |

### Utility Skills

| Skill | Description | Category |
|-------|-------------|----------|
| [`search_records`](definitions/search_records.json) | Search across DocTypes | utility |
| [`bulk_operation`](definitions/bulk_operation.json) | Bulk create/update/delete | utility |
| [`generic_task`](definitions/generic_task.json) | Flexible multi-step workflow | utility |

## Usage

### Loading Skills

```python
from bc_skills import get_available_skills, load_skill

# List all available skills
skills = get_available_skills()
print(skills)  # ['create_customer', 'create_sales_order', ...]

# Load a specific skill
skill = load_skill("create_customer")
```

### Executing Skills

```python
from bc_skills.loader import execute_skill

result = execute_skill(
    name="create_customer",
    context={
        "customer_name": "ACME Corp",
        "customer_type": "Company",
        "customer_group": "Commercial",
        "email": "contact@acme.com"
    },
    user="Administrator"
)

print(result)
```

### Trigger Examples

Skills respond to natural language triggers:

| Trigger Phrase | Skill |
|----------------|-------|
| "create customer" | create_customer |
| "add customer" | create_customer |
| "new customer" | create_customer |
| "complete sales workflow" | complete_sales_workflow |
| "full sales process" | complete_sales_workflow |
| "process order to payment" | complete_sales_workflow |
| "create sales order" | create_sales_order |
| "generate invoice" | create_invoice |

## Skill Definition Schema

```json
{
  "name": "skill_name",
  "version": "1.0.0",
  "description": "What the skill does",
  "author": "Business Claw Team",
  "category": "crm|sales|purchase|inventory|project|payments|utility",
  
  "triggers": [
    "trigger phrase 1",
    "trigger phrase 2"
  ],
  
  "tools": [
    {
      "name": "tool_name",
      "description": "What it does",
      "required": true
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "param_name": {
        "type": "string",
        "description": "Parameter description",
        "enum": ["option1", "option2"]
      }
    },
    "required": ["required_param"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "step_name",
        "tool": "tool_to_call",
        "arguments": {
          "doctype": "DocType",
          "data": {
            "field": "${variable}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "rule_name": true
  },
  
  "output_template": "Formatted output {{variable}}"
}
```

## Variable Substitution

Workflow steps support `${variable}` substitution from execution context:

```json
{
  "step": "create_order",
  "tool": "create_document",
  "arguments": {
    "doctype": "Sales Order",
    "data": {
      "customer": "${customer_id}",
      "items": "${items}"
    }
  }
}
```

## Creating Custom Skills

1. Create a JSON file in [`definitions/`](definitions/)
2. Define triggers, tools, input schema, and workflow
3. Use the `SkillLoader` to load and execute

Example custom skill structure:

```json
{
  "name": "my_custom_skill",
  "version": "1.0.0",
  "description": "My custom workflow",
  "category": "utility",
  "triggers": ["my trigger"],
  "tools": [
    {"name": "get_doctype_meta", "required": true},
    {"name": "create_document", "required": true}
  ],
  "input_schema": {
    "type": "object",
    "properties": {
      "param1": {"type": "string"}
    },
    "required": ["param1"]
  },
  "workflow": {
    "steps": [
      {
        "step": "step1",
        "tool": "get_doctype_meta",
        "arguments": {"doctype": "Item"}
      }
    ]
  },
  "output_template": "Result: {{result}}"
}
```

## Architecture

- [`loader.py`](loader.py) - `SkillLoader` class manages skill loading and execution
- [`definitions/`](definitions/) - JSON files containing skill definitions
- Skills use the `ToolRouter` to execute MCP tools in sequence
- Guardrails provide validation before skill execution

## Requirements

- Frappe/ERPNext environment
- `bc_mcp` module for tool routing
- JSON or YAML skill definitions

## License

MIT

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ravana-indus",
  "slug": "erpnext-frappe",
  "displayName": "Frappe MCP",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771306338594,
    "commit": "https://github.com/openclaw/skills/commit/575293e22db9a9062f3bad455123b187ef7c086f"
  },
  "history": []
}
```

### definitions/bulk_operation.json

```json
{
  "name": "bulk_operation",
  "version": "1.0.0",
  "description": "Handle bulk operations - bulk create, update, delete, import/export for any DocType",
  "author": "Business Claw Team",
  "category": "utility",
  
  "triggers": [
    "bulk create",
    "bulk update",
    "bulk delete",
    "bulk import",
    "batch import",
    "mass update",
    "import data",
    "export data",
    "bulk operation"
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "operation": {
        "type": "string",
        "enum": ["create", "update", "delete", "import", "export"],
        "description": "Type of bulk operation"
      },
      "doctype": {
        "type": "string",
        "description": "Target DocType"
      },
      "data": {
        "type": "array",
        "description": "Array of documents for create/update"
      },
      "updates": {
        "type": "array",
        "description": "Array of updates for bulk update (name + data)"
      },
      "filters": {
        "type": "object",
        "description": "Filters for export or delete"
      },
      "fields": {
        "type": "array",
        "description": "Fields to export"
      },
      "update_existing": {
        "type": "boolean",
        "description": "Update existing documents on import",
        "default": false
      }
    },
    "required": ["operation", "doctype"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "validate_operation",
        "tool": "get_doctype_meta",
        "arguments": { "doctype": "${doctype}" }
      },
      {
        "step": "execute_operation",
        "tool": "bulk_smart_create_documents",
        "condition": "operation == 'create' and data is provided",
        "arguments": {
          "doctype": "${doctype}",
          "data": "${data}"
        }
      },
      {
        "step": "execute_update",
        "tool": "bulk_update_documents",
        "condition": "operation == 'update' and updates is provided",
        "arguments": {
          "doctype": "${doctype}",
          "data": "${updates}"
        }
      },
      {
        "step": "execute_delete",
        "tool": "bulk_delete_documents",
        "condition": "operation == 'delete' and filters is provided",
        "arguments": {
          "doctype": "${doctype}",
          "filters": "${filters}"
        }
      },
      {
        "step": "execute_import",
        "tool": "smart_import_documents",
        "condition": "operation == 'import' and data is provided",
        "arguments": {
          "doctype": "${doctype}",
          "data": "${data}",
          "update_existing": "${update_existing}"
        }
      },
      {
        "step": "execute_export",
        "tool": "export_documents",
        "condition": "operation == 'export'",
        "arguments": {
          "doctype": "${doctype}",
          "filters": "${filters}",
          "fields": "${fields}"
        }
      }
    ]
  },
  
  "guardrails": {
    "max_batch_size": 1000,
    "require_confirmation_for_delete": true,
    "validate_data_first": true,
    "backup_before_delete": true
  },
  
  "output_template": "Bulk {{operation}} completed on {{doctype}}\nProcessed: {{count}} records\n{{#if errors}}Errors: {{errors}}{{/if}}"
}
```

### definitions/complete_sales_workflow.json

```json
{
  "name": "complete_sales_workflow",
  "version": "1.0.0",
  "description": "Execute a complete sales workflow: Quotation → Sales Order → Invoice → Payment",
  "author": "Business Claw Team",
  "category": "sales",
  
  "triggers": [
    "complete sales workflow",
    "full sales process",
    "end to end sales",
    "process order to payment"
  ],
  
  "tools": [
    {
      "name": "create_document",
      "description": "Create quotation",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit quotation",
      "required": false
    },
    {
      "name": "create_document",
      "description": "Create sales order from quotation",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit sales order",
      "required": false
    },
    {
      "name": "create_document",
      "description": "Create sales invoice",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit invoice",
      "required": false
    },
    {
      "name": "create_document",
      "description": "Record payment",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit payment",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "string",
        "description": "Customer ID"
      },
      "items": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "item_code": {"type": "string"},
            "qty": {"type": "number"},
            "rate": {"type": "number"}
          }
        },
        "description": "List of items"
      },
      "auto_submit": {
        "type": "boolean",
        "description": "Auto-submit all documents",
        "default": false
      }
    },
    "required": ["customer_id", "items"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "create_quotation",
        "tool": "create_document",
        "arguments": {
          "doctype": "Quotation",
          "data": {
            "quotation_to": "Customer",
            "party_name": "${customer_id}",
            "items": "${items}"
          }
        }
      },
      {
        "step": "create_sales_order",
        "tool": "create_document",
        "arguments": {
          "doctype": "Sales Order",
          "data": {
            "customer": "${customer_id}",
            "items": "${items}"
          }
        }
      },
      {
        "step": "create_invoice",
        "tool": "create_document",
        "arguments": {
          "doctype": "Sales Invoice",
          "data": {
            "customer": "${customer_id}",
            "items": "${items}"
          }
        }
      },
      {
        "step": "create_payment",
        "tool": "create_document",
        "arguments": {
          "doctype": "Payment Entry",
          "data": {
            "payment_type": "Receive",
            "party_type": "Customer",
            "party": "${customer_id}",
            "paid_amount": "${total}",
            "references": [
              {
                "reference_doctype": "Sales Invoice",
                "reference_name": "${invoice_name}",
                "allocated_amount": "${total}"
              }
            ]
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "max_amount": 1000000,
    "require_credit_check": true,
    "validate_stock": true
  },
  
  "output_template": "Completed Sales Workflow\nQuotation: {{quotation_name}}\nSales Order: {{sales_order_name}}\nInvoice: {{invoice_name}}\nPayment: {{payment_name}}\nTotal Value: {{grand_total}}"
}
```

### definitions/create_customer.json

```json
{
  "name": "create_customer",
  "version": "1.0.0",
  "description": "Create a new customer with contact and address information",
  "author": "Business Claw Team",
  "category": "crm",
  
  "triggers": [
    "create customer",
    "add customer",
    "new customer",
    "register customer"
  ],
  
  "tools": [
    {
      "name": "get_doctype_meta",
      "description": "Get Customer DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the customer",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create contact (optional)",
      "required": false
    },
    {
      "name": "create_document",
      "description": "Create address (optional)",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "customer_name": {
        "type": "string",
        "description": "Customer full name or company name"
      },
      "customer_type": {
        "type": "string",
        "enum": ["Company", "Individual"],
        "description": "Type of customer"
      },
      "customer_group": {
        "type": "string",
        "description": "Customer group (e.g., Commercial, Individual)"
      },
      "territory": {
        "type": "string",
        "description": "Territory"
      },
      "email": {
        "type": "string",
        "description": "Primary email address"
      },
      "phone": {
        "type": "string",
        "description": "Primary phone number"
      },
      "address_line1": {
        "type": "string",
        "description": "Address line 1"
      },
      "city": {
        "type": "string",
        "description": "City"
      },
      "state": {
        "type": "string",
        "description": "State/Province"
      },
      "pincode": {
        "type": "string",
        "description": "Postal code"
      },
      "country": {
        "type": "string",
        "description": "Country"
      }
    },
    "required": ["customer_name", "customer_type"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Customer"
        }
      },
      {
        "step": "create_customer",
        "tool": "create_document",
        "arguments": {
          "doctype": "Customer",
          "data": {
            "customer_name": "${customer_name}",
            "customer_type": "${customer_type}",
            "customer_group": "${customer_group}",
            "territory": "${territory}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "require_unique_email": true,
    "validate_phone_format": true
  },
  
  "output_template": "Created Customer {{name}}\nType: {{customer_type}}\nGroup: {{customer_group}}"
}
```

### definitions/create_invoice.json

```json
{
  "name": "create_invoice",
  "version": "1.0.0",
  "description": "Create a sales invoice from a sales order or directly",
  "author": "Business Claw Team",
  "category": "accounts",
  
  "triggers": [
    "create invoice",
    "create sales invoice",
    "bill customer",
    "generate invoice"
  ],
  
  "tools": [
    {
      "name": "get_document",
      "description": "Fetch sales order if provided",
      "required": false
    },
    {
      "name": "get_doctype_meta",
      "description": "Get Sales Invoice DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the invoice",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit the invoice",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "string",
        "description": "Customer ID"
      },
      "sales_order": {
        "type": "string",
        "description": "Sales Order to invoice from (optional)"
      },
      "items": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "item_code": {"type": "string"},
            "qty": {"type": "number"},
            "rate": {"type": "number"}
          }
        },
        "description": "List of items (if not using sales_order)"
      },
      "due_date": {
        "type": "string",
        "description": "Payment due date"
      },
      "transaction_date": {
        "type": "string",
        "description": "Invoice date"
      }
    },
    "required": ["customer_id"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Sales Invoice"
        }
      },
      {
        "step": "fetch_order",
        "tool": "get_document",
        "arguments": {
          "doctype": "Sales Order",
          "name": "${sales_order}"
        },
        "condition": "sales_order is provided"
      },
      {
        "step": "create_invoice",
        "tool": "create_document",
        "arguments": {
          "doctype": "Sales Invoice",
          "data": {
            "customer": "${customer_id}",
            "due_date": "${due_date}",
            "transaction_date": "${transaction_date}",
            "sales_order": "${sales_order}",
            "items": "${items}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "max_amount": 1000000,
    "require_customer_credit_check": true,
    "validate_tax_template": true
  },
  
  "output_template": "Created Sales Invoice {{name}}\nCustomer: {{customer}}\nTotal: {{grand_total}}\nDue: {{due_date}}"
}
```

### definitions/create_item.json

```json
{
  "name": "create_item",
  "version": "1.0.0",
  "description": "Create a new item/product with inventory and pricing details",
  "author": "Business Claw Team",
  "category": "inventory",
  
  "triggers": [
    "create item",
    "add item",
    "new product",
    "add product",
    "register item"
  ],
  
  "tools": [
    {
      "name": "get_doctype_meta",
      "description": "Get Item DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the item",
      "required": true
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "item_code": {
        "type": "string",
        "description": "Unique item code/SKU"
      },
      "item_name": {
        "type": "string",
        "description": "Item name"
      },
      "item_group": {
        "type": "string",
        "description": "Item group (e.g., Products, Raw Materials)"
      },
      "stock_uom": {
        "type": "string",
        "description": "Unit of measure (e.g., Nos, Kg, Box)"
      },
      "default_warehouse": {
        "type": "string",
        "description": "Default warehouse for stock"
      },
      "valuation_rate": {
        "type": "number",
        "description": "Standard valuation/cost rate"
      },
      "standard_rate": {
        "type": "number",
        "description": "Standard selling price"
      },
      "min_order_qty": {
        "type": "number",
        "description": "Minimum order quantity"
      },
      "is_stock_item": {
        "type": "boolean",
        "description": "Is this a stock item?",
        "default": true
      },
      "is_sales_item": {
        "type": "boolean",
        "description": "Can be sold?",
        "default": true
      },
      "is_purchase_item": {
        "type": "boolean",
        "description": "Can be purchased?",
        "default": true
      },
      "description": {
        "type": "string",
        "description": "Item description"
      }
    },
    "required": ["item_code", "item_name", "item_group"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Item"
        }
      },
      {
        "step": "create_item",
        "tool": "create_document",
        "arguments": {
          "doctype": "Item",
          "data": {
            "item_code": "${item_code}",
            "item_name": "${item_name}",
            "item_group": "${item_group}",
            "stock_uom": "${stock_uom}",
            "default_warehouse": "${default_warehouse}",
            "valuation_rate": "${valuation_rate}",
            "standard_rate": "${standard_rate}",
            "min_order_qty": "${min_order_qty}",
            "is_stock_item": "${is_stock_item}",
            "is_sales_item": "${is_sales_item}",
            "is_purchase_item": "${is_purchase_item}",
            "description": "${description}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "require_unique_code": true,
    "validate_uom": true
  },
  
  "output_template": "Created Item {{item_code}}\nName: {{item_name}}\nGroup: {{item_group}}\nRate: {{standard_rate}}"
}
```

### definitions/create_lead.json

```json
{
  "name": "create_lead",
  "version": "1.0.0",
  "description": "Create a new lead in the CRM system",
  "author": "Business Claw Team",
  "category": "crm",
  
  "triggers": [
    "create lead",
    "add lead",
    "new lead",
    "register lead"
  ],
  
  "tools": [
    {
      "name": "get_doctype_meta",
      "description": "Get Lead DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the lead",
      "required": true
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "lead_name": {
        "type": "string",
        "description": "Lead full name or company name"
      },
      "email_id": {
        "type": "string",
        "description": "Primary email"
      },
      "phone": {
        "type": "string",
        "description": "Phone number"
      },
      "mobile_no": {
        "type": "string",
        "description": "Mobile number"
      },
      "company_name": {
        "type": "string",
        "description": "Company name (if individual)"
      },
      "territory": {
        "type": "string",
        "description": "Territory"
      },
      "source": {
        "type": "string",
        "description": "Lead source (e.g., Website, Referral)"
      },
      "lead_owner": {
        "type": "string",
        "description": "Sales person responsible"
      },
      "notes": {
        "type": "string",
        "description": "Initial notes"
      }
    },
    "required": ["lead_name"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Lead"
        }
      },
      {
        "step": "create_lead",
        "tool": "create_document",
        "arguments": {
          "doctype": "Lead",
          "data": {
            "lead_name": "${lead_name}",
            "email_id": "${email_id}",
            "phone": "${phone}",
            "mobile_no": "${mobile_no}",
            "company_name": "${company_name}",
            "territory": "${territory}",
            "source": "${source}",
            "lead_owner": "${lead_owner}",
            "notes": "${notes}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "require_unique_email": true,
    "validate_phone_format": true
  },
  
  "output_template": "Created Lead {{name}}\nName: {{lead_name}}\nSource: {{source}}\nOwner: {{lead_owner}}"
}
```

### definitions/create_project.json

```json
{
  "name": "create_project",
  "version": "1.0.0",
  "description": "Create a new project for tracking work",
  "author": "Business Claw Team",
  "category": "projects",
  
  "triggers": [
    "create project",
    "new project",
    "add project",
    "start project"
  ],
  
  "tools": [
    {
      "name": "get_doctype_meta",
      "description": "Get Project DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the project",
      "required": true
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "project_name": {
        "type": "string",
        "description": "Project name"
      },
      "project_code": {
        "type": "string",
        "description": "Project code/ID"
      },
      "status": {
        "type": "string",
        "enum": ["Draft", "Open", "Completed", "Cancelled"],
        "description": "Project status",
        "default": "Open"
      },
      "customer": {
        "type": "string",
        "description": "Customer (if external project)"
      },
      "project_type": {
        "type": "string",
        "description": "Project type (Internal, External)"
      },
      "start_date": {
        "type": "string",
        "description": "Project start date"
      },
      "end_date": {
        "type": "string",
        "description": "Project end date"
      },
      "expected_hours": {
        "type": "number",
        "description": "Expected total hours"
      },
      "project_owner": {
        "type": "string",
        "description": "Project manager"
      },
      "description": {
        "type": "string",
        "description": "Project description"
      }
    },
    "required": ["project_name"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Project"
        }
      },
      {
        "step": "create_project",
        "tool": "create_document",
        "arguments": {
          "doctype": "Project",
          "data": {
            "project_name": "${project_name}",
            "project_code": "${project_code}",
            "status": "${status}",
            "customer": "${customer}",
            "project_type": "${project_type}",
            "start_date": "${start_date}",
            "end_date": "${end_date}",
            "expected_hours": "${expected_hours}",
            "project_owner": "${project_owner}",
            "description": "${description}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "require_dates": false
  },
  
  "output_template": "Created Project {{name}}\nName: {{project_name}}\nStatus: {{status}}\nCustomer: {{customer}}"
}
```

### definitions/create_purchase_order.json

```json
{
  "name": "create_purchase_order",
  "version": "1.0.0",
  "description": "Create a purchase order for purchasing items from a supplier",
  "author": "Business Claw Team",
  "category": "procurement",
  
  "triggers": [
    "create purchase order",
    "new purchase order",
    "order from supplier",
    "request purchase"
  ],
  
  "tools": [
    {
      "name": "get_document",
      "description": "Fetch supplier details",
      "required": true
    },
    {
      "name": "get_doctype_meta",
      "description": "Get Purchase Order DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the purchase order",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit the purchase order",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "supplier": {
        "type": "string",
        "description": "Supplier name"
      },
      "items": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "item_code": {"type": "string"},
            "qty": {"type": "number"},
            "rate": {"type": "number"},
            "warehouse": {"type": "string"}
          }
        },
        "description": "List of items to purchase"
      },
      "schedule_date": {
        "type": "string",
        "description": "Expected delivery date"
      },
      "transaction_date": {
        "type": "string",
        "description": "Order date"
      }
    },
    "required": ["supplier", "items"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "fetch_supplier",
        "tool": "get_document",
        "arguments": {
          "doctype": "Supplier",
          "name": "${supplier}"
        }
      },
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Purchase Order"
        }
      },
      {
        "step": "create_order",
        "tool": "create_document",
        "arguments": {
          "doctype": "Purchase Order",
          "data": {
            "supplier": "${supplier}",
            "schedule_date": "${schedule_date}",
            "transaction_date": "${transaction_date}",
            "items": "${items}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "max_amount": 500000,
    "require_supplier_approval": true
  },
  
  "output_template": "Created Purchase Order {{name}}\nSupplier: {{supplier}}\nTotal: {{grand_total}}\nExpected: {{schedule_date}}"
}
```

### definitions/create_quotation.json

```json
{
	"name": "create_quotation",
	"version": "1.0.0",
	"description": "Create a sales quotation for a customer with items",
	"author": "Business Claw Team",
	
	"tools": [
		{
			"name": "doc.get",
			"description": "Fetch customer details",
			"required": true
		},
		{
			"name": "meta.get_doctype",
			"description": "Get Quotation DocType schema",
			"required": true
		},
		{
			"name": "doc.create",
			"description": "Create the quotation",
			"required": true
		}
	],
	
	"input_schema": {
		"type": "object",
		"properties": {
			"customer_id": {
				"type": "string",
				"description": "Customer ID or name"
			},
			"items": {
				"type": "array",
				"items": {
					"type": "object",
					"properties": {
						"item_code": {"type": "string"},
						"qty": {"type": "number"},
						"rate": {"type": "number"}
					}
				},
				"description": "List of items to quote"
			},
			"valid_till": {
				"type": "string",
				"description": "Valid until date (optional)"
			},
			"notes": {
				"type": "string",
				"description": "Additional notes (optional)"
			}
		},
		"required": ["customer_id", "items"]
	},
	
	"workflow": {
		"steps": [
			{
				"step": "fetch_customer",
				"tool": "doc.get",
				"arguments": {
					"doctype": "Customer",
					"name": "${customer_id}"
				}
			},
			{
				"step": "get_schema",
				"tool": "meta.get_doctype",
				"arguments": {
					"doctype": "Quotation"
				}
			},
			{
				"step": "create_quotation",
				"tool": "doc.create",
				"arguments": {
					"doctype": "Quotation",
					"data": {
						"quotation_to": "Customer",
						"party_name": "${customer_id}",
						"items": "${items}",
						"valid_till": "${valid_till}",
						"notes": "${notes}"
					}
				}
			}
		]
	},
	
	"guardrails": {
		"max_amount": 100000,
		"require_customer_credit_check": true
	},
	
	"output_template": "Created Quotation {{name}} for {{customer_name}}\nTotal: {{grand_total}}\nValid until: {{valid_till}}"
}
```

### definitions/create_sales_order.json

```json
{
  "name": "create_sales_order",
  "version": "1.0.0",
  "description": "Create a sales order from a quotation or directly with items for a customer",
  "author": "Business Claw Team",
  "category": "sales",
  
  "triggers": [
    "create sales order",
    "new sales order",
    "convert quotation to order",
    "process customer order"
  ],
  
  "tools": [
    {
      "name": "get_document",
      "description": "Fetch customer details",
      "required": true
    },
    {
      "name": "get_doctype_meta",
      "description": "Get Sales Order DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the sales order",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit the sales order",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "customer_id": {
        "type": "string",
        "description": "Customer ID or name"
      },
      "items": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "item_code": {"type": "string"},
            "qty": {"type": "number"},
            "rate": {"type": "number"},
            "warehouse": {"type": "string"}
          }
        },
        "description": "List of items to order"
      },
      "delivery_date": {
        "type": "string",
        "description": "Expected delivery date"
      },
      "quotation": {
        "type": "string",
        "description": "Quotation ID if converting (optional)"
      },
      "transaction_date": {
        "type": "string",
        "description": "Order date (optional)"
      }
    },
    "required": ["customer_id", "items"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "fetch_customer",
        "tool": "get_document",
        "arguments": {
          "doctype": "Customer",
          "name": "${customer_id}"
        }
      },
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Sales Order"
        }
      },
      {
        "step": "create_order",
        "tool": "create_document",
        "arguments": {
          "doctype": "Sales Order",
          "data": {
            "customer": "${customer_id}",
            "delivery_date": "${delivery_date}",
            "items": "${items}",
            "transaction_date": "${transaction_date}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "max_amount": 500000,
    "require_credit_check": true,
    "validate_stock": true
  },
  
  "output_template": "Created Sales Order {{name}}\nCustomer: {{customer}}\nTotal: {{grand_total}}\nDelivery by: {{delivery_date}}"
}
```

### definitions/create_supplier.json

```json
{
  "name": "create_supplier",
  "version": "1.0.0",
  "description": "Create a new supplier/vendor",
  "author": "Business Claw Team",
  "category": "procurement",
  
  "triggers": [
    "create supplier",
    "add supplier",
    "new vendor",
    "register supplier"
  ],
  
  "tools": [
    {
      "name": "get_doctype_meta",
      "description": "Get Supplier DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the supplier",
      "required": true
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "supplier_name": {
        "type": "string",
        "description": "Supplier name"
      },
      "supplier_type": {
        "type": "string",
        "description": "Supplier type (e.g., Individual, Company)"
      },
      "supplier_group": {
        "type": "string",
        "description": "Supplier group (e.g., Local, Import)"
      },
      "country": {
        "type": "string",
        "description": "Country"
      },
      "default_currency": {
        "type": "string",
        "description": "Default currency"
      },
      "payment_terms": {
        "type": "string",
        "description": "Payment terms template"
      },
      "tax_id": {
        "type": "string",
        "description": "Tax ID / VAT number"
      },
      "email_id": {
        "type": "string",
        "description": "Email address"
      },
      "phone": {
        "type": "string",
        "description": "Phone number"
      }
    },
    "required": ["supplier_name", "supplier_type"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Supplier"
        }
      },
      {
        "step": "create_supplier",
        "tool": "create_document",
        "arguments": {
          "doctype": "Supplier",
          "data": {
            "supplier_name": "${supplier_name}",
            "supplier_type": "${supplier_type}",
            "supplier_group": "${supplier_group}",
            "country": "${country}",
            "default_currency": "${default_currency}",
            "payment_terms": "${payment_terms}",
            "tax_id": "${tax_id}",
            "email_id": "${email_id}",
            "phone": "${phone}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "require_unique_tax_id": true
  },
  
  "output_template": "Created Supplier {{name}}\nName: {{supplier_name}}\nType: {{supplier_type}}\nGroup: {{supplier_group}}"
}
```

### definitions/generic_task.json

```json
{
  "name": "generic_task",
  "version": "1.0.0",
  "description": "Generic skill for handling any custom business task - dynamically discovers and executes appropriate tools based on user intent",
  "author": "Business Claw Team",
  "category": "utility",
  
  "triggers": [
    "do something",
    "handle this",
    "custom task",
    "general task",
    "process",
    "execute",
    "run report",
    "check status",
    "update record",
    "bulk operation",
    "anything else",
    "other task"
  ],
  
  "capabilities": {
    "dynamic_doctype_detection": true,
    "fallback_to_search": true,
    "multi_step_workflow": true,
    "error_recovery": true
  },
  
  "input_schema": {
    "type": "object",
    "properties": {
      "task_description": {
        "type": "string",
        "description": "Natural language description of what needs to be done"
      },
      "target_doctype": {
        "type": "string",
        "description": "Target DocType (optional - will discover if not provided)"
      },
      "target_name": {
        "type": "string",
        "description": "Specific document name/ID (optional)"
      },
      "filters": {
        "type": "object",
        "description": "Filter criteria (optional)"
      },
      "data": {
        "type": "object",
        "description": "Data to create/update (optional)"
      },
      "action": {
        "type": "string",
        "enum": ["create", "read", "update", "delete", "list", "search", "submit", "cancel", "custom"],
        "description": "Action to perform"
      },
      "options": {
        "type": "object",
        "description": "Additional options (limit, fields, etc.)"
      }
    },
    "required": ["task_description"]
  },
  
  "decision_tree": {
    "if_action_is_create": {
      "steps": [
        {
          "step": "discover_doctype",
          "tool": "list_doctypes",
          "condition": "target_doctype not provided"
        },
        {
          "step": "get_schema",
          "tool": "get_doctype_meta",
          "arguments": { "doctype": "${target_doctype}" }
        },
        {
          "step": "validate_data",
          "tool": "validate_doctype",
          "arguments": { "doctype": "${target_doctype}" }
        },
        {
          "step": "create_document",
          "tool": "create_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "data": "${data}",
            "smart_mode": true
          }
        }
      ]
    },
    "if_action_is_read": {
      "steps": [
        {
          "step": "get_document",
          "tool": "get_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}"
          }
        }
      ]
    },
    "if_action_is_update": {
      "steps": [
        {
          "step": "get_document",
          "tool": "get_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}"
          }
        },
        {
          "step": "update_document",
          "tool": "update_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}",
            "data": "${data}"
          }
        }
      ]
    },
    "if_action_is_delete": {
      "steps": [
        {
          "step": "get_document",
          "tool": "get_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}"
          }
        },
        {
          "step": "delete_document",
          "tool": "delete_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}"
          }
        }
      ]
    },
    "if_action_is_list": {
      "steps": [
        {
          "step": "list_documents",
          "tool": "list_documents",
          "arguments": {
            "doctype": "${target_doctype}",
            "filters": "${filters}",
            "limit": "${options.limit}"
          }
        }
      ]
    },
    "if_action_is_search": {
      "steps": [
        {
          "step": "search",
          "tool": "search_documents",
          "arguments": {
            "doctype": "${target_doctype}",
            "query": "${task_description}",
            "limit": "${options.limit}"
          }
        }
      ]
    },
    "if_action_is_submit": {
      "steps": [
        {
          "step": "submit",
          "tool": "submit_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}"
          }
        }
      ]
    },
    "if_action_is_cancel": {
      "steps": [
        {
          "step": "cancel",
          "tool": "cancel_document",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}"
          }
        }
      ]
    },
    "if_action_is_custom": {
      "description": "For custom methods - user specifies method name and args",
      "steps": [
        {
          "step": "run_custom_method",
          "tool": "run_doc_method",
          "arguments": {
            "doctype": "${target_doctype}",
            "name": "${target_name}",
            "method": "${options.method}",
            "args": "${options.args}"
          }
        }
      ]
    }
  },
  
  "error_handling": {
    "doctype_not_found": {
      "fallback": "search_documents",
      "suggestion": "Search for similar documents or list available DocTypes"
    },
    "permission_denied": {
      "fallback": "get_permissions",
      "suggestion": "Check user permissions for this DocType"
    },
    "validation_error": {
      "fallback": "get_doctype_fields",
      "suggestion": "Review required fields and data types"
    },
    "not_found": {
      "fallback": "list_documents",
      "suggestion": "List existing documents of this type"
    }
  },
  
  "guardrails": {
    "require_confirmation_for_delete": true,
    "log_all_operations": true,
    "validate_permissions": true,
    "max_bulk_operations": 100
  },
  
  "output_template": "Task completed: {{action}} on {{target_doctype}}\nResult: {{result_summary}}\n{{#if warnings}}Warnings: {{warnings}}{{/if}}"
}
```

### definitions/process_payment.json

```json
{
  "name": "process_payment",
  "version": "1.0.0",
  "description": "Process payment against a sales invoice or sales order",
  "author": "Business Claw Team",
  "category": "accounts",
  
  "triggers": [
    "process payment",
    "record payment",
    "receive payment",
    "make payment",
    "payment entry"
  ],
  
  "tools": [
    {
      "name": "get_document",
      "description": "Fetch invoice/order details",
      "required": true
    },
    {
      "name": "get_doctype_meta",
      "description": "Get Payment Entry DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the payment entry",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit the payment",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "party_type": {
        "type": "string",
        "enum": ["Customer", "Supplier"],
        "description": "Party type"
      },
      "party": {
        "type": "string",
        "description": "Customer or Supplier name"
      },
      "amount": {
        "type": "number",
        "description": "Payment amount"
      },
      "reference_doctype": {
        "type": "string",
        "enum": ["Sales Invoice", "Purchase Invoice", "Sales Order", "Purchase Order"],
        "description": "Reference document type"
      },
      "reference_name": {
        "type": "string",
        "description": "Reference document number"
      },
      "payment_type": {
        "type": "string",
        "enum": ["Receive", "Pay"],
        "description": "Payment type"
      },
      "mode_of_payment": {
        "type": "string",
        "description": "Mode of payment (Cash, Bank, etc.)"
      },
      "transaction_date": {
        "type": "string",
        "description": "Payment date"
      }
    },
    "required": ["party", "amount", "payment_type"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "fetch_invoice",
        "tool": "get_document",
        "arguments": {
          "doctype": "${reference_doctype}",
          "name": "${reference_name}"
        },
        "condition": "reference_name is provided"
      },
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Payment Entry"
        }
      },
      {
        "step": "create_payment",
        "tool": "create_document",
        "arguments": {
          "doctype": "Payment Entry",
          "data": {
            "payment_type": "${payment_type}",
            "party_type": "${party_type}",
            "party": "${party}",
            "amount": "${amount}",
            "mode_of_payment": "${mode_of_payment}",
            "transaction_date": "${transaction_date}",
            "references": [
              {
                "reference_doctype": "${reference_doctype}",
                "reference_name": "${reference_name}",
                "allocated_amount": "${amount}"
              }
            ]
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "validate_amount": true,
    "require_reference": false
  },
  
  "output_template": "Created Payment Entry {{name}}\nAmount: {{paid_amount}}\nParty: {{party}}\nReference: {{reference_name}}"
}
```

### definitions/search_records.json

```json
{
  "name": "search_records",
  "version": "1.0.0",
  "description": "Search for documents across different DocTypes",
  "author": "Business Claw Team",
  "category": "utility",
  
  "triggers": [
    "search",
    "find",
    "lookup",
    "search records",
    "find document"
  ],
  
  "tools": [
    {
      "name": "search_documents",
      "description": "Search for documents",
      "required": true
    },
    {
      "name": "list_documents",
      "description": "List documents of a type",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "query": {
        "type": "string",
        "description": "Search query text"
      },
      "doctype": {
        "type": "string",
        "description": "Specific DocType to search (optional)"
      },
      "limit": {
        "type": "integer",
        "description": "Maximum results to return",
        "default": 20
      }
    },
    "required": ["query"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "search",
        "tool": "search_documents",
        "arguments": {
          "doctype": "${doctype}",
          "query": "${query}",
          "limit": "${limit}"
        }
      }
    ]
  },
  
  "guardrails": {},
  
  "output_template": "Found {{count}} results for '{{query}}':\n{{results}}"
}
```

### definitions/stock_entry.json

```json
{
  "name": "stock_entry",
  "version": "1.0.0",
  "description": "Create a stock entry for material transfer, receipt, or issue",
  "author": "Business Claw Team",
  "category": "inventory",
  
  "triggers": [
    "stock entry",
    "material transfer",
    "stock transfer",
    "stock receipt",
    "stock issue"
  ],
  
  "tools": [
    {
      "name": "get_doctype_meta",
      "description": "Get Stock Entry DocType schema",
      "required": true
    },
    {
      "name": "create_document",
      "description": "Create the stock entry",
      "required": true
    },
    {
      "name": "submit_document",
      "description": "Submit the stock entry",
      "required": false
    }
  ],
  
  "input_schema": {
    "type": "object",
    "properties": {
      "purpose": {
        "type": "string",
        "enum": ["Material Receipt", "Material Issue", "Material Transfer", "Material Transfer for Manufacture"],
        "description": "Purpose of stock entry"
      },
      "items": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "item_code": {"type": "string"},
            "qty": {"type": "number"},
            "t_warehouse": {"type": "string"},
            "s_warehouse": {"type": "string"},
            "basic_rate": {"type": "number"}
          }
        },
        "description": "List of items"
      },
      "transaction_date": {
        "type": "string",
        "description": "Transaction date"
      },
      "from_warehouse": {
        "type": "string",
        "description": "Source warehouse (for transfer/issue)"
      },
      "to_warehouse": {
        "type": "string",
        "description": "Target warehouse (for transfer/receipt)"
      }
    },
    "required": ["purpose", "items"]
  },
  
  "workflow": {
    "steps": [
      {
        "step": "get_schema",
        "tool": "get_doctype_meta",
        "arguments": {
          "doctype": "Stock Entry"
        }
      },
      {
        "step": "create_entry",
        "tool": "create_document",
        "arguments": {
          "doctype": "Stock Entry",
          "data": {
            "purpose": "${purpose}",
            "transaction_date": "${transaction_date}",
            "from_warehouse": "${from_warehouse}",
            "to_warehouse": "${to_warehouse}",
            "items": "${items}"
          }
        }
      }
    ]
  },
  
  "guardrails": {
    "validate_warehouse": true,
    "validate_stock": true
  },
  
  "output_template": "Created Stock Entry {{name}}\nPurpose: {{purpose}}\nItems: {{total_items}}"
}
```

