---
name: action-suggester
description: "Generate non-binding follow-up action suggestions from lead summaries or lead lists. Use when users ask for next best actions, call list for hot leads, or follow-up draft plan without automatic execution. Recommended chain: summary-generator then action-suggester then supervisor approval. Do not use for parsing, storage, or autonomous action execution."
---

# Action Suggester

Produce ranked follow-up suggestions without taking any external action.

## Quick Triggers

- Suggest next actions for today's P1 leads.
- Build a call/email/visit plan from summary.
- Draft follow-up queue for unresolved high-priority leads.

## Recommended Chain

`summary-generator -> action-suggester -> supervisor confirmation`

## Execute Workflow

1. Accept input from Supervisor.
2. Validate input with `references/action-input.schema.json`.
3. Apply deterministic prioritization rules to propose follow-up items.
4. Emit actions with:
   - `action_type` in `call`, `email`, or `visit`
   - `lead_id`
   - `description`
5. Validate output with `references/action-output.schema.json`.
6. Return suggestions for human or Supervisor review only.

## Enforce Boundaries

- Never execute suggested actions.
- Never send messages, emails, or calendar invites.
- Never write to database or stateful systems.
- Never parse raw chat exports.
- Never approve its own output for execution.

## Handle Errors

1. Return an empty action list when evidence is insufficient.
2. Reject inputs that fail schema validation.
3. Surface deterministic rule conflicts in plain text diagnostics.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "action-suggester",
  "displayName": "Action Suggester",
  "latest": {
    "version": "1.0.5",
    "publishedAt": 1771814812286,
    "commit": "https://github.com/openclaw/skills/commit/9338f675f23b0c50f445d4bd7cb1594805e9e1a0"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Action Suggester RE-India"
  short_description: "Produce non-binding follow-up action suggestions."
  default_prompt: "Suggest follow-up actions from lead data or summaries; do not execute any action."
```

### references/action-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ActionSuggesterInput",
  "oneOf": [
    {
      "type": "object",
      "properties": {
        "summary": {
          "type": "object",
          "properties": {
            "new_leads_count": {
              "type": "integer"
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
                  "type": "integer"
                },
                "buyer_requirement": {
                  "type": "integer"
                }
              },
              "additionalProperties": false
            },
            "priority_breakdown": {
              "type": "object",
              "properties": {
                "P1": {
                  "type": "integer"
                },
                "P2": {
                  "type": "integer"
                },
                "P3": {
                  "type": "integer"
                }
              },
              "additionalProperties": false
            },
            "urgency_breakdown": {
              "type": "object",
              "properties": {
                "high": {
                  "type": "integer"
                },
                "medium": {
                  "type": "integer"
                },
                "low": {
                  "type": "integer"
                }
              },
              "additionalProperties": false
            },
            "top_localities": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "locality": {
                    "type": "string"
                  },
                  "count": {
                    "type": "integer"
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
            "new_leads_count"
          ],
          "additionalProperties": false
        }
      },
      "required": [
        "summary"
      ],
      "additionalProperties": false
    },
    {
      "type": "object",
      "properties": {
        "leads": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/lead"
          }
        }
      },
      "required": [
        "leads"
      ],
      "additionalProperties": false
    }
  ],
  "$defs": {
    "lead": {
      "type": "object",
      "properties": {
        "lead_id": {
          "type": "string",
          "minLength": 1
        },
        "name": {
          "type": "string"
        },
        "phone": {
          "type": "string"
        },
        "property_type": {
          "type": "string"
        },
        "budget": {
          "type": "number"
        }
      },
      "required": [
        "lead_id",
        "name",
        "phone"
      ],
      "additionalProperties": false
    }
  }
}
```

### references/action-output.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ActionSuggesterOutput",
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "action_type": {
        "type": "string",
        "enum": [
          "call",
          "email",
          "visit"
        ]
      },
      "lead_id": {
        "type": "string",
        "minLength": 1
      },
      "description": {
        "type": "string",
        "minLength": 1
      }
    },
    "required": [
      "action_type",
      "lead_id",
      "description"
    ],
    "additionalProperties": false
  }
}
```

