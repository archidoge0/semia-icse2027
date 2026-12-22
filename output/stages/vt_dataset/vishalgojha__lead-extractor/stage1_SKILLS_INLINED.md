---
name: lead-extractor
description: "Extract structured real-estate lead records from parsed message objects. Use when users ask to find leads in WhatsApp exports, extract name-phone-budget, or classify listing vs requirement posts. Recommended chain: run after message-parser and before india-location-normalizer. Do not use for storage, summaries, outbound messaging, or action execution."
---

# Lead Extractor

Identify lead signals in parsed messages and emit strict lead objects.

## Quick Triggers

- Find all buyer leads from this WhatsApp chat.
- Extract contact details and budget from these messages.
- Identify serious property inquiries from parsed messages.

## Recommended Chain

`message-parser -> lead-extractor -> india-location-normalizer`

## Execute Workflow

1. Accept parsed messages from Supervisor.
2. Validate input with `references/parsed-message-input.schema.json`.
3. Apply chat-specific extraction rules from `references/extraction-rules-re-india-v1.md`.
4. Determine `dataset_mode` from Supervisor context:
   - default: `broker_group`
   - allowed: `broker_group`, `buyer_inquiry`, `mixed`
5. Detect lead-candidate messages using inquiry intent, contact details, and property-related preferences.
6. Classify `record_type`:
   - `inventory_listing` for broker inventory/availability posts (default in broker groups)
   - `buyer_requirement` for explicit "required/chahiye looking for" demand posts
   - drop non-lead/system noise instead of emitting `noise_or_system`
7. Handle multiline listings as one candidate record when body lines contain price, area, or location details.
8. Build lead records with:
   - required: `lead_id`, `name`, `phone`, `record_type`
   - optional: `dataset_mode`, `property_type`, `budget`, `deal_type`, `asset_class`, `price_basis`, `area_sqft`, `area_basis`, `location_hint`, `raw_text`, `source`, `created_at`
9. Normalize phone extraction from spaced variants such as `+91 98205 82462` and `98200 78845`.
10. Distinguish price intent from rate intent:
   - examples: `3.5 Lakh rent` (monthly), `60K psf` (per-sqft), `4.25 Cr` (total)
11. Deduplicate leads by stable keys when records clearly refer to the same person.
12. Validate output with `references/output-leads.schema.json`.
13. Return only validated lead objects.

## Enforce Boundaries

- Never write or update persistent storage.
- Never modify source messages.
- Never generate summaries.
- Never suggest or execute follow-up actions.
- Never send communication or invoke external side effects.

## Handle Errors

1. Reject invalid parsed-message input.
2. Emit an empty array when no lead evidence exists.
3. Return field-level validation errors when extracted records violate schema.

## [Additional Markdown]

### references/extraction-rules-re-india-v1.md

# Extraction Rules RE-India v1

Use these rules for WhatsApp broker-group style messages observed in real chat dumps.

## 1. Candidate Detection

Treat a message as a listing/lead candidate when at least one property signal and one transaction signal are present.

Property signals:
- `bhk`, `studio`, `shop`, `showroom`, `office`, `warehouse`, `pg`, `flat`, `carpet`

Transaction signals:
- `sale`, `outright`, `rent`, `lease`, `leave and licence`, `l & l`, `asking`

## 2. Phone Extraction

Accept these phone formats and normalize to `+91XXXXXXXXXX`:
- `+91 98205 82462`
- `98200 78845`
- `9773226679`

Rules:
- remove spaces, dashes, and punctuation
- if 10-digit and starts with `[6-9]`, prefix `+91`
- ignore obvious non-phone numeric tokens (`sqft`, `psf`, `cr`, `lakh`)

## 3. Multi-line Record Stitching

Many listings span multiple lines after the first timestamp line.

Keep collecting continuation lines into the same candidate while they contain supportive fields:
- area (`sqft`, `carpet`, `cpt`)
- price (`cr`, `lakh`, `k`, `psf`)
- location fragments (`near`, `off`, locality aliases)
- contact details

## 4. Deal-Type Classification

Map message to `deal_type`:
- `sale`: contains `sale`, `for sale`
- `outright`: contains `outright`
- `rent`: contains `rent`
- `lease`: contains `lease`, `leave and licence`, `l&l`, `l & l`
- fallback `unknown`

## 5. Asset-Class Classification

Map to `asset_class`:
- `commercial`: contains `office`, `showroom`, `shop`, `retail`, `commercial`
- `pg`: contains `pg`, `paying guest`
- `residential`: contains `bhk`, `flat`, `furnished`, `family`
- `mixed`: if both residential and commercial cues exist
- fallback `unknown`

## 6. Price Parsing Guards

Do not treat every numeric token as total budget.

Priority:
1. `psf` or `per sq ft` -> `price_basis=per_sqft`
2. `rent` / `lease` context -> `price_basis=monthly_rent` unless token explicitly marked as deposit
3. `deposit` context -> `price_basis=deposit`
4. otherwise -> `price_basis=total`

Examples:
- `60K psf` -> rate, not total deal value
- `3.5 Lakh rent` -> monthly rent
- `4.25 Cr` -> total sale value

## 7. Area Extraction

Extract `area_sqft` from tokens near:
- `sqft`, `sq ft`, `carpet`, `rera carpet`, `cpt`

Set `area_basis`:
- `carpet`, `rera_carpet`, `builtup`, fallback `unknown`

## 8. Low-Value / System Message Rejection

Reject candidate when message is clearly operational noise:
- group creation/add notices
- end-to-end encryption notice
- `<Media omitted>` with no supportive text


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "lead-extractor",
  "displayName": "Lead Extractor",
  "latest": {
    "version": "1.0.6",
    "publishedAt": 1771814814650,
    "commit": "https://github.com/openclaw/skills/commit/d1448fbf2cc1d931ae53d719fc76838dd489d327"
  },
  "history": [
    {
      "version": "1.0.5",
      "publishedAt": 1771809498725,
      "commit": "https://github.com/openclaw/skills/commit/7348f3542406560fb54cb79f43901d1cc031eb94"
    }
  ]
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "Lead Extractor RE-India"
  short_description: "Extract leads and classify inventory vs buyer requirement posts."
  default_prompt: "Extract structured real-estate leads from parsed messages, include record_type, and avoid any writes or outbound actions."
```

### references/output-leads.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ExtractedLeads",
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
```

### references/parsed-message-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "ParsedMessageInput",
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "timestamp": {
        "type": "string",
        "format": "date-time"
      },
      "sender": {
        "type": "string",
        "minLength": 1
      },
      "content": {
        "type": "string"
      }
    },
    "required": [
      "timestamp",
      "sender",
      "content"
    ],
    "additionalProperties": false
  }
}
```

