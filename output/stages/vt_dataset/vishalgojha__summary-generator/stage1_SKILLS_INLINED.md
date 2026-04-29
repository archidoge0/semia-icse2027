---
name: summary-generator
description: "Generate daily or range-based lead summaries from read-only lead data. Use when users ask for todays lead summary, broker inventory counts, locality trends, or priority bucket breakdown for human review and downstream action suggestion. Recommended chain: sentiment-priority-scorer then summary-generator then action-suggester. Do not use for ingestion, extraction, storage writes, or outbound communication."
---

# Summary Generator

Build concise daily lead summaries from read-only lead records.

## Quick Triggers

- Give me today's lead summary with trends.
- Show high-priority lead counts by location.
- Summarize broker inventory vs buyer requirements for this week.

## Recommended Chain

`sentiment-priority-scorer -> summary-generator -> action-suggester`

## Execute Workflow

1. Accept a date-range request from Supervisor.
2. Validate request with `references/summary-input.schema.json`.
3. Query lead storage using read-only access.
4. Aggregate summary metrics, including:
   - `new_leads_count`
   - `trends`
   - `record_type_breakdown` (`inventory_listing`, `buyer_requirement`)
   - `priority_breakdown` (`P1`, `P2`, `P3`)
   - `urgency_breakdown` (`high`, `medium`, `low`)
   - `top_localities` (top volume areas with counts)
   - `dataset_mode` echoed from request or inferred from source
5. Validate output with `references/summary-output.schema.json`.
6. Return only the validated summary object.

## Enforce Boundaries

- Never parse chat dumps.
- Never extract new leads from messages.
- Never write or mutate storage.
- Never suggest or execute follow-up actions.
- Never send reports directly to external systems.

## Handle Errors

1. Return explicit query or validation failure reasons.
2. Return zero-valued metrics when no leads exist in the requested range.
3. Fail closed when read permissions are absent.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "summary-generator",
  "displayName": "Summary Generator",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771814821531,
    "commit": "https://github.com/openclaw/skills/commit/c57da669caf3ef35900bd2a0790d4eb89414091e"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Summary Generator RE-India"
  short_description: "Generate broker-focused summaries with record and priority breakdowns."
  default_prompt: "Generate a date-range summary with record_type, urgency, locality, and priority breakdowns using read-only queries."
```

### references/summary-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SummaryInput",
  "type": "object",
  "properties": {
    "start_date": {
      "type": "string",
      "format": "date"
    },
    "end_date": {
      "type": "string",
      "format": "date"
    },
    "timezone": {
      "type": "string"
    },
    "dataset_mode": {
      "type": "string",
      "enum": [
        "broker_group",
        "buyer_inquiry",
        "mixed"
      ]
    },
    "record_type_filter": {
      "type": "array",
      "items": {
        "type": "string",
        "enum": [
          "inventory_listing",
          "buyer_requirement"
        ]
      }
    }
  },
  "required": [
    "start_date",
    "end_date"
  ],
  "additionalProperties": false
}
```

### references/summary-output.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SummaryOutput",
  "type": "object",
  "properties": {
    "summary": {
      "type": "object",
      "properties": {
        "new_leads_count": {
          "type": "integer",
          "minimum": 0
        },
        "dataset_mode": {
          "type": "string",
          "enum": [
            "broker_group",
            "buyer_inquiry",
            "mixed"
          ]
        },
        "trends": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "record_type_breakdown": {
          "type": "object",
          "properties": {
            "inventory_listing": {
              "type": "integer",
              "minimum": 0
            },
            "buyer_requirement": {
              "type": "integer",
              "minimum": 0
            }
          },
          "required": [
            "inventory_listing",
            "buyer_requirement"
          ],
          "additionalProperties": false
        },
        "priority_breakdown": {
          "type": "object",
          "properties": {
            "P1": {
              "type": "integer",
              "minimum": 0
            },
            "P2": {
              "type": "integer",
              "minimum": 0
            },
            "P3": {
              "type": "integer",
              "minimum": 0
            }
          },
          "required": [
            "P1",
            "P2",
            "P3"
          ],
          "additionalProperties": false
        },
        "urgency_breakdown": {
          "type": "object",
          "properties": {
            "high": {
              "type": "integer",
              "minimum": 0
            },
            "medium": {
              "type": "integer",
              "minimum": 0
            },
            "low": {
              "type": "integer",
              "minimum": 0
            }
          },
          "required": [
            "high",
            "medium",
            "low"
          ],
          "additionalProperties": false
        },
        "top_localities": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "locality": {
                "type": "string",
                "minLength": 1
              },
              "count": {
                "type": "integer",
                "minimum": 0
              }
            },
            "required": [
              "locality",
              "count"
            ],
            "additionalProperties": false
          }
        }
      },
      "required": [
        "new_leads_count",
        "record_type_breakdown",
        "priority_breakdown"
      ],
      "additionalProperties": false
    }
  },
  "required": [
    "summary"
  ],
  "additionalProperties": false
}
```

