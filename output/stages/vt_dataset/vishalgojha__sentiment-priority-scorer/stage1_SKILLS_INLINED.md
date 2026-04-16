---
name: sentiment-priority-scorer
description: "Score normalized real-estate leads using sentiment, urgency, intent, recency, and record type to produce deterministic priority rankings and P1-P3 buckets. Use when users ask to prioritize hot leads, rank callback queue, or triage follow-ups without performing writes or outbound sends. Recommended chain: india-location-normalizer then sentiment-priority-scorer then summary-generator and action-suggester."
---

# Sentiment Priority Scorer

Produce deterministic priority scores for leads without mutating any state.

## Quick Triggers

- Rank leads by urgency and tone for callback priority.
- Classify leads into P1/P2/P3 queue.
- Score follow-up priority from normalized lead records.

## Recommended Chain

`india-location-normalizer -> sentiment-priority-scorer -> summary-generator`

## Execute Workflow

1. Accept input from Supervisor containing normalized leads.
2. Validate input with `references/sentiment-priority-input.schema.json`.
3. Score each lead with:
   - `sentiment_score` in range `[-1, 1]`
   - `intent_score` in range `[0, 1]`
   - `recency_score` in range `[0, 1]`
   - mapped `urgency_score` from lead urgency (`high=1.0`, `medium=0.6`, `low=0.3`)
4. Use `record_type` to avoid over-prioritizing generic bulk inventory:
   - `buyer_requirement`: apply +0.10 intent lift (hard demand signal)
   - `inventory_listing`: no lift unless high-action cues are present
5. Boost `intent_score` when high-action cues exist in listing text:
   - `immediately`, `keys at office`, `one day notice`, `possession`, `inspection any time`
6. Compute `priority_score` on a 0-100 scale:
   - `priority_score = 100 * (0.40*urgency_score + 0.30*intent_score + 0.20*recency_score + 0.10*sentiment_risk)`
   - `sentiment_risk = max(0, -sentiment_score)`
7. Assign buckets:
   - `P1` for `priority_score >= 75`
   - `P2` for `priority_score >= 50 and < 75`
   - `P3` for `< 50`
8. Produce plain-language `evidence` tokens that explain the score, including record-type evidence.
9. Validate output with `references/sentiment-priority-output.schema.json`.

## Enforce Boundaries

- Never write to Google Sheets, databases, or files.
- Never send messages or trigger outbound channels.
- Never create reminders or execute actions.
- Never bypass Supervisor routing or approvals.
- Never replace upstream urgency; only derive scoring fields.

## Handle Errors

1. Reject schema-invalid inputs.
2. Return field-level reasons when scoring cannot be computed.
3. Fail closed if required scoring features are missing.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "sentiment-priority-scorer",
  "displayName": "Sentiment Priority Scorer",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771814819044,
    "commit": "https://github.com/openclaw/skills/commit/9eea80a6b864051ed1d348135239a6c0d5477446"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Sentiment Priority Scorer RE-India"
  short_description: "Score lead priority using sentiment, urgency, recency, and record type."
  default_prompt: "Score normalized leads into P1-P3 buckets using sentiment, intent, urgency, recency, and record_type without writes or sends."
```

### references/sentiment-priority-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SentimentPriorityInput",
  "type": "object",
  "properties": {
    "leads": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/lead"
      }
    },
    "scoring_time": {
      "type": "string",
      "format": "date-time"
    },
    "timezone": {
      "type": "string"
    }
  },
  "required": [
    "leads",
    "scoring_time"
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
        "record_type": {
          "type": "string",
          "enum": [
            "inventory_listing",
            "buyer_requirement"
          ]
        },
        "urgency": {
          "type": "string",
          "enum": [
            "high",
            "medium",
            "low"
          ]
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
        "raw_text": {
          "type": "string",
          "minLength": 1
        },
        "created_at": {
          "type": "string",
          "format": "date-time"
        },
        "source": {
          "type": "string"
        }
      },
      "required": [
        "lead_id",
        "record_type",
        "urgency",
        "raw_text",
        "created_at"
      ],
      "additionalProperties": true
    }
  }
}
```

### references/sentiment-priority-output.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "SentimentPriorityOutput",
  "type": "object",
  "properties": {
    "scored_leads": {
      "type": "array",
      "items": {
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
          "record_type": {
            "type": "string",
            "enum": [
              "inventory_listing",
              "buyer_requirement"
            ]
          },
          "sentiment_label": {
            "type": "string",
            "enum": [
              "positive",
              "neutral",
              "negative"
            ]
          },
          "sentiment_score": {
            "type": "number",
            "minimum": -1,
            "maximum": 1
          },
          "intent_score": {
            "type": "number",
            "minimum": 0,
            "maximum": 1
          },
          "recency_score": {
            "type": "number",
            "minimum": 0,
            "maximum": 1
          },
          "urgency_score": {
            "type": "number",
            "minimum": 0,
            "maximum": 1
          },
          "priority_score": {
            "type": "number",
            "minimum": 0,
            "maximum": 100
          },
          "priority_bucket": {
            "type": "string",
            "enum": [
              "P1",
              "P2",
              "P3"
            ]
          },
          "evidence": {
            "type": "array",
            "items": {
              "type": "string"
            }
          }
        },
        "required": [
          "lead_id",
          "record_type",
          "sentiment_label",
          "sentiment_score",
          "intent_score",
          "recency_score",
          "urgency_score",
          "priority_score",
          "priority_bucket",
          "evidence"
        ],
        "additionalProperties": false
      }
    }
  },
  "required": [
    "scored_leads"
  ],
  "additionalProperties": false
}
```

