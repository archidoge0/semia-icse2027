---
name: india-location-normalizer
description: "Normalize Indian real-estate location text into canonical city and locality fields (Mumbai and Pune v1) with confidence and unresolved flags. Use when leads contain aliases like Goregaon, Andheri W, PCMC, Hinjewadi, Baner, or Wakad. Recommended chain position: lead-extractor then india-location-normalizer then sentiment-priority-scorer. Do not use for writes or outbound actions."
---

# India Location Normalizer

Resolve messy India locality aliases into canonical location fields without side effects.

## Quick Triggers

- Normalize Mumbai/Pune location aliases from extracted leads.
- Map PCMC and Hinjewadi variants to canonical localities.
- Resolve Mumbai shorthand like `Scruz`, `Khar`, `Andheri W`, `Turner Road`, `Carter Road`.
- Standardize locality names before scoring or storage.

## Recommended Chain

`message-parser -> lead-extractor -> india-location-normalizer -> sentiment-priority-scorer`

Target KPI for production tuning: improve canonical Mumbai/Pune locality resolution versus extractor-only baseline.

## Execute Workflow

1. Accept lead-location payload from Supervisor.
2. Validate input against `references/location-normalizer-input.schema.json`.
3. Use `references/india-location-aliases-v1.json` as the authoritative lookup map.
4. Match in this order:
   - exact alias match (case-insensitive)
   - token-normalized alias match (trim punctuation, collapse spaces)
   - conservative fuzzy match only when clearly unambiguous
5. Return one normalized location record per input lead with:
   - `city`
   - `locality_canonical`
   - `micro_market`
   - `matched_alias`
   - `confidence`
   - `unresolved_flag`
6. Validate output against `references/location-normalizer-output.schema.json`.

## Enforce Boundaries

- Never parse raw chat exports.
- Never extract non-location entities.
- Never write to Google Sheets, databases, or files.
- Never send messages or trigger external channels.
- Never auto-resolve low-confidence ambiguous aliases.

## Handle Ambiguity

1. If multiple localities match equally, set `unresolved_flag: true`.
2. If no confident match exists, preserve input in `matched_alias` and mark unresolved.
3. Prefer false-negative over false-positive for city/locality assignment.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "vishalgojha",
  "slug": "india-location-normalizer",
  "displayName": "India Location Normalizer RE-India",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771809505774,
    "commit": "https://github.com/openclaw/skills/commit/807ee4a61fdcc75d29f124976b5765bc84d3a690"
  },
  "history": []
}
```

### agents/openai.yaml

```yaml
interface:
  display_name: "India Location Normalizer"
  short_description: "Normalize Indian city and locality aliases for leads."
  default_prompt: "Normalize Indian real-estate location aliases into canonical city and locality fields with confidence scores."
```

### references/india-location-aliases-v1.json

```json
{
  "version": "1.0.0",
  "supported_cities": [
    "Mumbai",
    "Pune"
  ],
  "cities": {
    "Mumbai": {
      "city_aliases": [
        "mumbai",
        "bombay",
        "mum",
        "bambai"
      ],
      "localities": [
        {
          "canonical": "Andheri West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "andheri west",
            "andheri w",
            "andheri (w)",
            "andheriw",
            "andheri wes",
            "andheri side"
          ]
        },
        {
          "canonical": "Andheri East",
          "micro_market": "Western Suburbs",
          "aliases": [
            "andheri east",
            "andheri e",
            "andheri (e)",
            "andheri e side",
            "andheriest"
          ]
        },
        {
          "canonical": "Goregaon West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "goregaon west",
            "goregaon w",
            "goregaon (w)",
            "goregaon",
            "goregoan west",
            "goregao west"
          ]
        },
        {
          "canonical": "Goregaon East",
          "micro_market": "Western Suburbs",
          "aliases": [
            "goregaon east",
            "goregaon e",
            "goregaon (e)",
            "goregoan east",
            "goregao east"
          ]
        },
        {
          "canonical": "Powai",
          "micro_market": "Central Suburbs",
          "aliases": [
            "powai",
            "pawai",
            "hiranandani powai",
            "powai side"
          ]
        },
        {
          "canonical": "Thane West",
          "micro_market": "Thane Belt",
          "aliases": [
            "thane west",
            "thane w",
            "thane",
            "t-town",
            "thana west"
          ]
        },
        {
          "canonical": "Thane East",
          "micro_market": "Thane Belt",
          "aliases": [
            "thane east",
            "thane e",
            "thana east"
          ]
        },
        {
          "canonical": "Vashi",
          "micro_market": "Navi Mumbai",
          "aliases": [
            "vashi",
            "navi mumbai vashi",
            "navi vashi"
          ]
        },
        {
          "canonical": "Kharghar",
          "micro_market": "Navi Mumbai",
          "aliases": [
            "kharghar",
            "khar gar",
            "navi mumbai kharghar"
          ]
        },
        {
          "canonical": "CBD Belapur",
          "micro_market": "Navi Mumbai",
          "aliases": [
            "belapur",
            "cbd belapur",
            "cbd",
            "navi mumbai belapur"
          ]
        },
        {
          "canonical": "Borivali West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "borivali west",
            "borivali",
            "bori",
            "borivali w"
          ]
        },
        {
          "canonical": "Malad West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "malad west",
            "malad",
            "malad w"
          ]
        },
        {
          "canonical": "Kandivali West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "kandivali west",
            "kandivali",
            "kandivli",
            "kandivali w"
          ]
        },
        {
          "canonical": "Dahisar",
          "micro_market": "Western Suburbs",
          "aliases": [
            "dahisar",
            "dahiser",
            "dahisar east",
            "dahisar west"
          ]
        },
        {
          "canonical": "Mira Road",
          "micro_market": "Mira-Bhayandar",
          "aliases": [
            "mira road",
            "mira",
            "miraroad",
            "mira rd"
          ]
        },
        {
          "canonical": "Bhayandar",
          "micro_market": "Mira-Bhayandar",
          "aliases": [
            "bhayandar",
            "bhayander",
            "bhayander west",
            "bhayandar west"
          ]
        },
        {
          "canonical": "Worli",
          "micro_market": "South Mumbai",
          "aliases": [
            "worli",
            "worldi",
            "worli sea face"
          ]
        },
        {
          "canonical": "Cuffe Parade",
          "micro_market": "South Mumbai",
          "aliases": [
            "cuffe parade",
            "cuff parade",
            "cufe parade"
          ]
        },
        {
          "canonical": "Bandra West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "bandra west",
            "bandra w",
            "bandra",
            "bandra west side",
            "bandra station west",
            "bandra stn west"
          ]
        },
        {
          "canonical": "Bandra East",
          "micro_market": "Western Suburbs",
          "aliases": [
            "bandra east",
            "bandra e",
            "bkc",
            "bandra kurla complex"
          ]
        },
        {
          "canonical": "Khar West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "khar",
            "khar west",
            "khar w",
            "14 rd khar",
            "14th rd khar",
            "15th road khar",
            "17th road khar",
            "khar station"
          ]
        },
        {
          "canonical": "Khar East",
          "micro_market": "Western Suburbs",
          "aliases": [
            "khar east",
            "khar e"
          ]
        },
        {
          "canonical": "Santacruz West",
          "micro_market": "Western Suburbs",
          "aliases": [
            "santacruz west",
            "santa cruz west",
            "santacruz",
            "scruz",
            "scrz",
            "sacruz",
            "scruz west",
            "scrz west"
          ]
        },
        {
          "canonical": "Santacruz East",
          "micro_market": "Western Suburbs",
          "aliases": [
            "santacruz east",
            "santa cruz east",
            "scruz east",
            "scrz east",
            "sacruz east"
          ]
        },
        {
          "canonical": "Juhu",
          "micro_market": "Western Suburbs",
          "aliases": [
            "juhu",
            "juhu tara",
            "gulmohar road juhu",
            "ns road juhu",
            "jvpd",
            "juhu side"
          ]
        },
        {
          "canonical": "Turner Road",
          "micro_market": "Bandra West",
          "aliases": [
            "turner road",
            "off turner road",
            "off turners",
            "turners",
            "turner rd"
          ]
        },
        {
          "canonical": "Carter Road",
          "micro_market": "Bandra West",
          "aliases": [
            "carter road",
            "off carter road",
            "carter rd"
          ]
        },
        {
          "canonical": "Linking Road",
          "micro_market": "Bandra-Khar Belt",
          "aliases": [
            "linking road",
            "link road bandra",
            "link road khar"
          ]
        },
        {
          "canonical": "Almeida Park",
          "micro_market": "Bandra West",
          "aliases": [
            "almeida park",
            "almeda park",
            "almeida"
          ]
        },
        {
          "canonical": "Ghatkopar East",
          "micro_market": "Central Suburbs",
          "aliases": [
            "ghatkopar east",
            "ghatkopar",
            "ghatkopar e"
          ]
        },
        {
          "canonical": "Chembur",
          "micro_market": "Central Suburbs",
          "aliases": [
            "chembur",
            "chembur east",
            "chembur west"
          ]
        },
        {
          "canonical": "Kurla",
          "micro_market": "Central Suburbs",
          "aliases": [
            "kurla",
            "kurla east",
            "kurla west"
          ]
        }
      ]
    },
    "Pune": {
      "city_aliases": [
        "pune",
        "poona",
        "p-town"
      ],
      "localities": [
        {
          "canonical": "Hinjewadi Phase 1",
          "micro_market": "West IT Corridor",
          "aliases": [
            "hinjewadi phase 1",
            "hinjewadi p1",
            "phase 1 hinjewadi",
            "hinj phase 1"
          ]
        },
        {
          "canonical": "Hinjewadi Phase 2",
          "micro_market": "West IT Corridor",
          "aliases": [
            "hinjewadi phase 2",
            "hinjewadi p2",
            "phase 2 hinjewadi",
            "hinj phase 2"
          ]
        },
        {
          "canonical": "Hinjewadi Phase 3",
          "micro_market": "West IT Corridor",
          "aliases": [
            "hinjewadi phase 3",
            "hinjewadi p3",
            "phase 3 hinjewadi",
            "hinj phase 3"
          ]
        },
        {
          "canonical": "Wakad",
          "micro_market": "West IT Corridor",
          "aliases": [
            "wakad",
            "wakar",
            "wakad bridge",
            "wakad pune"
          ]
        },
        {
          "canonical": "Baner",
          "micro_market": "West Pune",
          "aliases": [
            "baner",
            "baner road",
            "baner side"
          ]
        },
        {
          "canonical": "Balewadi",
          "micro_market": "West Pune",
          "aliases": [
            "balewadi",
            "balewadi high street",
            "bhs"
          ]
        },
        {
          "canonical": "Aundh",
          "micro_market": "West Pune",
          "aliases": [
            "aundh",
            "audh",
            "aundh road"
          ]
        },
        {
          "canonical": "Pimpri-Chinchwad",
          "micro_market": "PCMC",
          "aliases": [
            "pcmc",
            "pimpri chinchwad",
            "pimpri-chinchwad",
            "pimpri",
            "chinchwad"
          ]
        },
        {
          "canonical": "Kharadi",
          "micro_market": "East IT Corridor",
          "aliases": [
            "kharadi",
            "kharadi bypass",
            "eon kharadi"
          ]
        },
        {
          "canonical": "Viman Nagar",
          "micro_market": "East Pune",
          "aliases": [
            "viman nagar",
            "vimannagar",
            "vimanngr"
          ]
        },
        {
          "canonical": "Hadapsar",
          "micro_market": "East Pune",
          "aliases": [
            "hadapsar",
            "hadpsar",
            "hadapsar side"
          ]
        },
        {
          "canonical": "Wagholi",
          "micro_market": "East Pune",
          "aliases": [
            "wagholi",
            "waghuli",
            "wagholi side"
          ]
        },
        {
          "canonical": "Magarpatta",
          "micro_market": "East Pune",
          "aliases": [
            "magarpatta",
            "magarpatta city",
            "magarpatta hadapsar"
          ]
        },
        {
          "canonical": "Kondhwa",
          "micro_market": "South Pune",
          "aliases": [
            "kondhwa",
            "kondhva",
            "kondhwa khurd"
          ]
        },
        {
          "canonical": "NIBM Road",
          "micro_market": "South Pune",
          "aliases": [
            "nibm",
            "nibm road",
            "nibm area"
          ]
        },
        {
          "canonical": "Tathawade",
          "micro_market": "West IT Corridor",
          "aliases": [
            "tathawade",
            "tathwade",
            "tathawade wakad"
          ]
        },
        {
          "canonical": "Ravet",
          "micro_market": "PCMC",
          "aliases": [
            "ravet",
            "rawet",
            "ravet pcmc"
          ]
        },
        {
          "canonical": "Pimple Saudagar",
          "micro_market": "PCMC",
          "aliases": [
            "pimple saudagar",
            "pimplesaudagar",
            "saudagar"
          ]
        },
        {
          "canonical": "Bavdhan",
          "micro_market": "West Pune",
          "aliases": [
            "bavdhan",
            "bawdhan",
            "bavdhan budruk"
          ]
        },
        {
          "canonical": "Kothrud",
          "micro_market": "Central Pune",
          "aliases": [
            "kothrud",
            "kothrud depot",
            "kothrud side"
          ]
        }
      ]
    }
  }
}
```

### references/location-normalizer-input.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "IndiaLocationNormalizerInput",
  "type": "object",
  "properties": {
    "leads": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "lead_id": {
            "type": "string",
            "minLength": 1
          },
          "location_hint": {
            "type": "string",
            "minLength": 1
          },
          "raw_text": {
            "type": "string"
          },
          "source": {
            "type": "string"
          }
        },
        "required": [
          "lead_id",
          "location_hint"
        ],
        "additionalProperties": true
      }
    }
  },
  "required": [
    "leads"
  ],
  "additionalProperties": false
}
```

### references/location-normalizer-output.schema.json

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "IndiaLocationNormalizerOutput",
  "type": "object",
  "properties": {
    "normalized_locations": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "lead_id": {
            "type": "string",
            "minLength": 1
          },
          "city": {
            "type": "string",
            "enum": [
              "Mumbai",
              "Pune",
              "Unknown"
            ]
          },
          "locality_canonical": {
            "type": "string",
            "minLength": 1
          },
          "micro_market": {
            "type": "string",
            "minLength": 1
          },
          "matched_alias": {
            "type": "string",
            "minLength": 1
          },
          "confidence": {
            "type": "number",
            "minimum": 0,
            "maximum": 1
          },
          "unresolved_flag": {
            "type": "boolean"
          },
          "resolution_method": {
            "type": "string",
            "enum": [
              "exact_alias",
              "normalized_alias",
              "fuzzy_alias",
              "unresolved"
            ]
          }
        },
        "required": [
          "lead_id",
          "city",
          "locality_canonical",
          "micro_market",
          "matched_alias",
          "confidence",
          "unresolved_flag",
          "resolution_method"
        ],
        "additionalProperties": false
      }
    }
  },
  "required": [
    "normalized_locations"
  ],
  "additionalProperties": false
}
```

