---
name: lead-storage
description: "Persist validated lead objects through write-only storage operations after Supervisor provides explicit confirmation. Use when users ask to save approved leads to Google Sheets or DB, including normalized location and priority fields. Recommended chain end: supervisor confirmation then lead-storage. Do not use for parsing, extraction, analytics, or action recommendation."
---

# Lead Storage

Store validated leads with strict confirmation gating.

## Quick Triggers

- Save approved leads to Google Sheets.
- Persist these normalized records after confirmation.
- Commit validated leads with confirmation token.

## Recommended Chain

`... -> supervisor confirmation -> lead-storage`

## Execute Workflow

1. Accept payload from Supervisor.
2. Validate payload with `references/storage-input.schema.json`.
3. Verify `confirmation_token` is present and non-empty.
4. Write leads to storage through write-only interfaces.
5. Preserve optional extraction/normalization/scoring metadata when present:
   - extraction: `deal_type`, `asset_class`, `price_basis`, `area_sqft`, `area_basis`
   - record typing: `dataset_mode`, `record_type`
   - location: `city`, `city_canonical`, `locality_canonical`, `micro_market`, `location_hint`
   - prioritization: `urgency`, `priority_bucket`
6. Enforce idempotency by `lead_id` and avoid duplicate inserts for repeated broker forwards.
7. Return result using `references/storage-output.schema.json`.
8. On partial failures, return `status: "failure"` and a populated `error_message`.

## Enforce Boundaries

- Never parse raw messages.
- Never extract new lead entities.
- Never perform read queries for analytics or summaries.
- Never generate suggested actions.
- Never write anything when confirmation token is missing or invalid.
- Never self-approve writes.

## Reliability Rules

1. Prefer idempotent writes keyed by `lead_id`.
2. Log rejected writes with validation reason.
3. Fail closed on any permission ambiguity.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "lead-storage",
  "displayName": "Lead Storage",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1771814816785,
    "commit": "https://github.com/openclaw/skills/commit/0bb16eee0a50d583a4e0ded45cbe11e03a3050bd"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Lead Storage RE-India"
  short_description: "Store validated normalized leads with supervisor confirmation."
  default_prompt: "Insert validated leads, including record type and priority metadata, only when a supervisor confirmation token is present."
```

### references/storage-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "LeadStorageInput",
  "type": "object",
  "properties": {
    "leads": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/lead"
      }
    },
    "confirmation_token": {
      "type": "string",
      "minLength": 1
    }
  },
  "required": [
    "leads",
    "confirmation_token"
  ],
  "additionalProperties": false,
  "$defs": {
    "lead": {
      "type": "object",
      "properties": {
        "lead_id": {
          "type": "string",
          "minLength": 1
        },
        "dataset_mode": {
          "type": "string",
          "enum": [
            "broker_group",
            "buyer_inquiry",
            "mixed"
          ]
        },
        "name": {
          "type": "string",
          "minLength": 1
        },
        "phone": {
          "type": "string",
          "minLength": 1
        },
        "record_type": {
          "type": "string",
          "enum": [
            "inventory_listing",
            "buyer_requirement"
          ]
        },
        "property_type": {
          "type": "string"
        },
        "budget": {
          "type": "number"
        },
        "budget_min": {
          "type": "number"
        },
        "budget_max": {
          "type": "number"
        },
        "deal_type": {
          "type": "string",
          "enum": [
            "sale",
            "rent",
            "lease",
            "outright",
            "unknown"
          ]
        },
        "asset_class": {
          "type": "string",
          "enum": [
            "residential",
            "commercial",
            "mixed",
            "pg",
            "unknown"
          ]
        },
        "price_basis": {
          "type": "string",
          "enum": [
            "total",
            "per_sqft",
            "monthly_rent",
            "deposit",
            "unknown"
          ]
        },
        "area_sqft": {
          "type": "number",
          "minimum": 0
        },
        "area_basis": {
          "type": "string",
          "enum": [
            "carpet",
            "rera_carpet",
            "builtup",
            "unknown"
          ]
        },
        "location_hint": {
          "type": "string"
        },
        "city": {
          "type": "string"
        },
        "city_canonical": {
          "type": "string"
        },
        "locality_canonical": {
          "type": "string"
        },
        "micro_market": {
          "type": "string"
        },
        "urgency": {
          "type": "string",
          "enum": [
            "high",
            "medium",
            "low"
          ]
        },
        "priority_bucket": {
          "type": "string",
          "enum": [
            "P1",
            "P2",
            "P3"
          ]
        },
        "raw_text": {
          "type": "string"
        },
        "source": {
          "type": "string"
        },
        "created_at": {
          "type": "string",
          "format": "date-time"
        }
      },
      "required": [
        "lead_id",
        "name",
        "phone",
        "record_type"
      ],
      "additionalProperties": false
    }
  }
}
```

### references/storage-output.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "LeadStorageOutput",
  "type": "object",
  "properties": {
    "status": {
      "type": "string",
      "enum": [
        "success",
        "failure"
      ]
    },
    "stored_ids": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "error_message": {
      "type": "string"
    }
  },
  "required": [
    "status"
  ],
  "additionalProperties": false
}
```

