---
name: serpapi-mcp
description: Run SerpAPI searches via SerpAPI's MCP server using mcporter. Use when the user asks to search the web with SerpAPI/SerpAPI MCP, wants SerpAPI inside Clawdbot, or to use the /serp command.
---

# serpapi-mcp

A wrapper skill that calls **SerpAPI’s MCP server** (Model Context Protocol) via the **`mcporter`** CLI.

## What this skill provides

- Runs SerpAPI searches from OpenClaw via MCP (HTTP).
- Returns the full SerpAPI JSON to stdout (the primary contract).
- Optionally persists each query + response into **Airtable**:
  - raw JSON (full SerpAPI payload)
  - a structured “summary” (Top 10 organics, PAA/Related questions, videos, images, counts, flags)

## /serp usage

Treat this skill as providing the `/serp` command.

Syntax:
- `/serp <query>`
- `/serp <query> [engine] [num] [mode]`

Defaults:
- `engine=google_light`
- `num=5`
- `mode=compact`

Notes:
- If you want SERP features such as **People also ask (PAA)**, video packs, knowledge graph, etc., prefer:
  - `engine=google`
  - `mode=complete`

Examples:
- `/serp site:cnmv.es "educación financiera"`
- `/serp "AAPL stock" google 3 compact`
- `/serp "mortgage pay off vs invest" google 10 complete`

## How it works

Main script (prints JSON to stdout):
- `skills/serpapi-mcp/scripts/serp.sh "<query>" [engine] [num] [mode]`

It calls this MCP tool endpoint:
- `https://mcp.serpapi.com/$SERPAPI_API_KEY/mcp.search`

Optional Airtable logger:
- `skills/serpapi-mcp/scripts/airtable_log.mjs`

## Requirements

### 1) MCP client (`mcporter`)

This skill requires **`mcporter`** installed on the host.

Install:
- `npm install -g mcporter`

Verify:
- `mcporter --help`

### 2) SerpAPI key(s) + failover

You can configure either a single key or a failover pool:

- Single key:
  - `SERPAPI_API_KEY`
- Failover pool (comma-separated, tried in order):
  - `SERPAPI_API_KEYS`

Recommended placement (any of these is supported):
- Skill-scoped:
  - `skills.entries.serpapi-mcp.env.SERPAPI_API_KEY`
  - `skills.entries.serpapi-mcp.env.SERPAPI_API_KEYS`
- Global:
  - `env.vars.SERPAPI_API_KEY`
  - `env.vars.SERPAPI_API_KEYS`

Failover behavior:
- The script retries with the next key on common **quota / auth / rate-limit** errors (e.g. 429/401/403, “quota exceeded”, “rate limit”).
- For other errors (e.g. malformed request), it stops early and returns the error.

## Optional: store searches/results in Airtable

### Enable / disable

Enable logging:
- `SERP_LOG_AIRTABLE=1` (or `true`)

You can set this globally in the Gateway env (always on) or per-run when executing the script.

### Airtable configuration (Gateway env)

Set these environment variables (do not store secrets in the repo/workspace):
- `AIRTABLE_TOKEN` (Airtable Personal Access Token)
- `AIRTABLE_BASE_ID`
- `AIRTABLE_TABLE` (table name **or** table id)

### Write behavior & compatibility

- Airtable does **not** auto-create fields.
- The logger is **schema-aware**:
  - It reads the table schema via Airtable Metadata API.
  - It only writes fields that already exist in your table (by name).
  - It coerces values to the Airtable field type when possible (checkbox/number/text/select/date).

### Airtable table schema (recommended)

Field names must match exactly.

Core:
- `Query` → Single line text
- `Engine` → Single line text
- `Num` → Number (integer)
- `Mode` → Single line text
- `CreatedAt` → Date/Time

Provenance:
- `SerpApiSearchId` → Single line text
- `SerpApiJsonEndpoint` → URL
- `GoogleUrl` → URL

Raw payload:
- `ResultJson` → Long text
- `ResultJsonTruncatedFlag` → Checkbox
  - (Back-compat: the logger also supports `ResultJsonTruncated` if you prefer that name.)

Structured summary:
- `SummaryJson` → Long text
- `SummaryJsonTruncated` → Checkbox
- `OrganicTop10Json` → Long text
- `RelatedQuestionsTop10Json` → Long text
- `ShortVideosTop10Json` → Long text
- `VideosTop10Json` → Long text
- `ImagesTop10Json` → Long text

Flags + counts:
- `HasAiOverview` → Checkbox
- `HasAnswerBox` → Checkbox
- `HasKnowledgeGraph` → Checkbox
- `OrganicCount` → Number (integer)
- `RelatedQuestionsCount` → Number (integer)
- `ShortVideosCount` → Number (integer)
- `VideosCount` → Number (integer)
- `ImagesCount` → Number (integer)

### Airtable size limits

Airtable has per-cell size limits. The logger truncates JSON strings if needed:
- `AIRTABLE_MAX_JSON_CHARS` (default: 90000)
- `AIRTABLE_MAX_SUMMARY_CHARS` (default: 90000)

## Output

Returns SerpAPI JSON. Depending on engine and what Google shows, the payload may include keys like:
- `organic_results`
- `short_videos` / `videos_results`
- `images_results`
- `related_questions`
- `knowledge_graph`
- `answer_box` / `ai_overview`
- ads blocks (`top_ads`, `bottom_ads`, etc.)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "merlintxu",
  "slug": "serpapi-mcp",
  "displayName": "Serpapi Mcp",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1770544439309,
    "commit": "https://github.com/openclaw/skills/commit/630b8b27f97b50da51ee758f226de14eb2247849"
  },
  "history": [
    {
      "version": "1.1.0",
      "publishedAt": 1770295944910,
      "commit": "https://github.com/clawdbot/skills/commit/d4dea7fe1cd849927fa4ed4a53a7bd10a502e12f"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769687090053,
      "commit": "https://github.com/clawdbot/skills/commit/23da6f197af00d1ad8fcbe1b1501fc24691c174f"
    }
  ]
}
```

### scripts/airtable_log.mjs

```
#!/usr/bin/env node
/**
 * Log a SerpAPI JSON result into Airtable.
 *
 * Reads SerpAPI JSON from stdin.
 * Required env:
 *   AIRTABLE_TOKEN      (Personal Access Token)
 *   AIRTABLE_BASE_ID
 *   AIRTABLE_TABLE      (table name or table id)
 * Optional env:
 *   AIRTABLE_MAX_JSON_CHARS (default 90000)
 */

const token = process.env.AIRTABLE_TOKEN;
const baseId = process.env.AIRTABLE_BASE_ID;
const table = process.env.AIRTABLE_TABLE;

if (!token || !baseId || !table) {
  console.error(
    "Missing Airtable config. Set AIRTABLE_TOKEN, AIRTABLE_BASE_ID, AIRTABLE_TABLE."
  );
  process.exit(2);
}

const maxChars = Number(process.env.AIRTABLE_MAX_JSON_CHARS || 90000);
const maxSummaryChars = Number(process.env.AIRTABLE_MAX_SUMMARY_CHARS || 90000);

const meta = {
  query: process.env.SERP_QUERY || "",
  engine: process.env.SERP_ENGINE || "",
  num: Number(process.env.SERP_NUM || "") || undefined,
  mode: process.env.SERP_MODE || "",
  run_id: process.env.SERP_RUN_ID || "",
  created_at: new Date().toISOString(),
};

function clip(str, limit) {
  if (typeof str !== "string") str = String(str ?? "");
  if (str.length <= limit) return { value: str, truncated: false };
  return { value: str.slice(0, limit), truncated: true };
}

function pick(obj, keys) {
  const out = {};
  for (const k of keys) if (obj && obj[k] !== undefined) out[k] = obj[k];
  return out;
}

function normalizeOrganic(item) {
  return {
    position: item?.position,
    title: item?.title,
    link: item?.link,
    displayed_link: item?.displayed_link,
    snippet: item?.snippet,
    date: item?.date,
    source: item?.source,
  };
}

function normalizeVideo(item) {
  return {
    position: item?.position,
    title: item?.title,
    link: item?.link,
    source: item?.source,
    channel: item?.channel || item?.profile_name,
    duration: item?.duration,
    date: item?.date,
  };
}

function normalizeImage(item) {
  return {
    position: item?.position,
    title: item?.title,
    link: item?.link,
    source: item?.source,
    original: item?.original,
    thumbnail: item?.thumbnail,
  };
}

function normalizePaa(item) {
  return {
    question: item?.question,
    snippet: item?.snippet,
    title: item?.title,
    link: item?.link,
  };
}

function buildSummary(parsed) {
  if (!parsed || typeof parsed !== "object") return null;

  const organic = Array.isArray(parsed.organic_results)
    ? parsed.organic_results.slice(0, 10).map(normalizeOrganic)
    : [];

  const paa = Array.isArray(parsed.related_questions)
    ? parsed.related_questions.slice(0, 10).map(normalizePaa)
    : [];

  const shortVideos = Array.isArray(parsed.short_videos)
    ? parsed.short_videos.slice(0, 10).map(normalizeVideo)
    : [];

  const videos = Array.isArray(parsed.videos_results)
    ? parsed.videos_results.slice(0, 10).map(normalizeVideo)
    : [];

  const images = Array.isArray(parsed.images_results)
    ? parsed.images_results.slice(0, 10).map(normalizeImage)
    : [];

  const ads = {
    top_ads_count: Array.isArray(parsed.top_ads) ? parsed.top_ads.length : 0,
    bottom_ads_count: Array.isArray(parsed.bottom_ads) ? parsed.bottom_ads.length : 0,
    ads_count: Array.isArray(parsed.ads) ? parsed.ads.length : 0,
    // keep small samples only
    top_ads_sample: Array.isArray(parsed.top_ads)
      ? parsed.top_ads.slice(0, 3).map((a) => pick(a, ["position", "title", "link", "displayed_link"]))
      : [],
  };

  const aiOverview = parsed.ai_overview || parsed.ai_overview_result || parsed.ai_overview_results || null;
  const answerBox = parsed.answer_box || null;
  const knowledgeGraph = parsed.knowledge_graph || null;

  return {
    query: parsed?.search_information?.query_displayed || meta.query,
    engine: meta.engine,
    num: meta.num,
    mode: meta.mode,
    captured_at: meta.created_at,

    organic_top10: organic,
    organic_top10_count: organic.length,

    related_questions_top10: paa,
    related_questions_count: Array.isArray(parsed.related_questions) ? parsed.related_questions.length : 0,

    short_videos_top10: shortVideos,
    short_videos_count: Array.isArray(parsed.short_videos) ? parsed.short_videos.length : 0,

    videos_top10: videos,
    videos_count: Array.isArray(parsed.videos_results) ? parsed.videos_results.length : 0,

    images_top10: images,
    images_count: Array.isArray(parsed.images_results) ? parsed.images_results.length : 0,

    has_ai_overview: !!aiOverview,
    ai_overview: aiOverview,

    has_answer_box: !!answerBox,
    answer_box: answerBox,

    has_knowledge_graph: !!knowledgeGraph,
    knowledge_graph: knowledgeGraph,

    ads,
  };
}

let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (c) => (input += c));
process.stdin.on("end", async () => {
  const raw = input.trim();
  if (!raw) process.exit(0);

  let parsed;
  try {
    parsed = JSON.parse(raw);
  } catch {
    parsed = null;
  }

  const searchId = parsed?.search_metadata?.id;
  const jsonEndpoint = parsed?.search_metadata?.json_endpoint;
  const googleUrl = parsed?.search_metadata?.google_url;

  const clippedRaw = clip(raw, maxChars);
  const resultJson = clippedRaw.value;

  const summaryObj = buildSummary(parsed);
  const summaryRaw = summaryObj ? JSON.stringify(summaryObj) : "";
  const clippedSummary = clip(summaryRaw, maxSummaryChars);

  const fields = {
    Query: meta.query,
    Engine: meta.engine,
    Num: meta.num,
    Mode: meta.mode,
    CreatedAt: meta.created_at,

    SerpApiSearchId: searchId || "",
    SerpApiJsonEndpoint: jsonEndpoint || "",
    GoogleUrl: googleUrl || "",

    ResultJson: resultJson,
    // Support both naming conventions (some tables use a *Flag suffix).
    ResultJsonTruncated: clippedRaw.truncated,
    ResultJsonTruncatedFlag: clippedRaw.truncated,

    SummaryJson: clippedSummary.value,
    SummaryJsonTruncated: clippedSummary.truncated,

    OrganicTop10Json: summaryObj ? JSON.stringify(summaryObj.organic_top10) : "",
    RelatedQuestionsTop10Json: summaryObj ? JSON.stringify(summaryObj.related_questions_top10) : "",
    ShortVideosTop10Json: summaryObj ? JSON.stringify(summaryObj.short_videos_top10) : "",
    VideosTop10Json: summaryObj ? JSON.stringify(summaryObj.videos_top10) : "",
    ImagesTop10Json: summaryObj ? JSON.stringify(summaryObj.images_top10) : "",

    HasAiOverview: summaryObj ? summaryObj.has_ai_overview : false,
    HasAnswerBox: summaryObj ? summaryObj.has_answer_box : false,
    HasKnowledgeGraph: summaryObj ? summaryObj.has_knowledge_graph : false,

    OrganicCount: summaryObj ? summaryObj.organic_top10_count : 0,
    RelatedQuestionsCount: summaryObj ? summaryObj.related_questions_count : 0,
    ShortVideosCount: summaryObj ? summaryObj.short_videos_count : 0,
    VideosCount: summaryObj ? summaryObj.videos_count : 0,
    ImagesCount: summaryObj ? summaryObj.images_count : 0,
  };

  // Remove undefined to avoid Airtable complaints.
  for (const k of Object.keys(fields)) {
    if (fields[k] === undefined) delete fields[k];
  }

  const url = `https://api.airtable.com/v0/${encodeURIComponent(baseId)}/${encodeURIComponent(table)}`;

  async function getTableSchema() {
    const metaUrl = `https://api.airtable.com/v0/meta/bases/${encodeURIComponent(baseId)}/tables`;
    const resp = await fetch(metaUrl, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!resp.ok) {
      const text = await resp.text().catch(() => "");
      throw new Error(`Failed to read Airtable schema (${resp.status}): ${text}`);
    }
    const data = await resp.json();
    const tables = data?.tables || [];
    const t = tables.find((x) => x?.id === table || x?.name === table);
    if (!t) throw new Error(`Table not found in base metadata: ${table}`);

    const fieldByName = new Map();
    for (const f of t.fields || []) fieldByName.set(f.name, f);

    const primary = (t.fields || []).find((f) => f?.isPrimaryField);
    return { fieldByName, primaryFieldName: primary?.name || null };
  }

  function coerceForAirtable(fieldMeta, value) {
    const type = fieldMeta?.type;

    // null/undefined: leave out
    if (value === undefined) return undefined;

    // Most types accept null, but we prefer empty string for text fields.
    if (value === null) {
      if (type === "singleLineText" || type === "multilineText" || type === "richText" || type === "url") return "";
      return null;
    }

    // Checkbox expects boolean.
    if (type === "checkbox") return Boolean(value);

    // Numbers.
    if (type === "number" || type === "currency" || type === "percent") {
      const n = typeof value === "number" ? value : Number(value);
      return Number.isFinite(n) ? n : null;
    }

    // URLs and text.
    if (type === "singleLineText" || type === "multilineText" || type === "richText" || type === "url") {
      return typeof value === "string" ? value : JSON.stringify(value);
    }

    // Date/time: Airtable accepts ISO-8601 strings.
    if (type === "date" || type === "dateTime") {
      return typeof value === "string" ? value : new Date(value).toISOString();
    }

    // Single select expects a string option name.
    if (type === "singleSelect") {
      return typeof value === "string" ? value : String(value);
    }

    // Multiple selects expects array of strings.
    if (type === "multipleSelects") {
      if (Array.isArray(value)) return value.map((v) => (typeof v === "string" ? v : String(v)));
      return [typeof value === "string" ? value : String(value)];
    }

    // Fallback: send as-is (Airtable will reject if incompatible).
    return value;
  }

  async function postSchemaAware() {
    const { fieldByName, primaryFieldName } = await getTableSchema();

    // Keep only fields that exist, and coerce values to the Airtable field type.
    const working = {};
    for (const [k, v] of Object.entries(fields)) {
      const metaField = fieldByName.get(k);
      if (!metaField) continue;
      const coerced = coerceForAirtable(metaField, v);
      if (coerced !== undefined) working[k] = coerced;
    }

    // Populate primary field if it exists and is empty.
    if (primaryFieldName && fieldByName.has(primaryFieldName) && working[primaryFieldName] == null) {
      const pfMeta = fieldByName.get(primaryFieldName);
      working[primaryFieldName] = coerceForAirtable(
        pfMeta,
        `${meta.query}`.slice(0, 100) || "SerpAPI query"
      );
    }

    if (Object.keys(working).length === 0) {
      throw new Error(
        `No matching Airtable fields found. Create fields in table '${table}' (e.g. ResultJson, SummaryJson, OrganicTop10Json, etc.) or rename them to match.`
      );
    }

    const resp = await fetch(url, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ records: [{ fields: working }] }),
    });

    if (resp.ok) return;

    const text = await resp.text().catch(() => "");
    throw new Error(`Airtable error (${resp.status}): ${text}`);
  }

  try {
    await postSchemaAware();
  } catch (e) {
    console.error(String(e?.message || e));
    process.exit(1);
  }

  // Intentionally quiet on success.
});

process.stdin.resume();
```

### scripts/fetch_ai_overview.mjs

```
#!/usr/bin/env node

const fs = require('fs');
const https = require('https');

const apiKey = process.argv[2];
const inputFile = process.argv[3];

if (!apiKey || !inputFile) {
  console.error("Usage: node fetch_ai_overview.mjs <api_key> <input_json_file>");
  process.exit(1);
}

const raw = fs.readFileSync(inputFile, 'utf8');
let data;
try {
  data = JSON.parse(raw);
} catch (e) {
  console.error("Failed to parse input JSON");
  process.exit(1);
}

// Logic: Look for a token to fetch the full AI Overview.
// The user specified: https://serpapi.com/google-ai-overview-api
// This endpoint typically takes 'token' and 'api_key'.
// We look for 'ai_overview.token' or 'ai_overview_token'.

const token = data.ai_overview?.token || data.ai_overview_token;

if (!token) {
  // No token found, return original data as-is (maybe AI overview is already there or not triggered).
  console.log(JSON.stringify(data));
  process.exit(0);
}

const url = `https://serpapi.com/google-ai-overview-api?api_key=${apiKey}&token=${token}&output=json`;

function fetchJson(url) {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          try {
            resolve(JSON.parse(body));
          } catch (e) {
            reject(new Error("Failed to parse AI Overview response"));
          }
        } else {
          reject(new Error(`AI Overview API failed: ${res.statusCode} ${body}`));
        }
      });
    }).on('error', reject);
  });
}

fetchJson(url).then(result => {
  // Merge the result.
  // If the result is the AI overview object itself, we replace/enrich data.ai_overview.
  // Usually the API returns { ai_overview: { ... } } or just the object.
  // Let's assume it returns the standard SerpAPI structure.

  if (result.ai_overview) {
    data.ai_overview = result.ai_overview;
  } else {
    // If the response is the overview itself (less likely but possible)
    // or has a different structure, we attach it.
    // Safest is to attach the whole result to a debug field if unsure, 
    // but typically it mimics the main search structure.
    // We'll trust the 'ai_overview' key presence.
    // If not present, we might attach 'result' to ai_overview to be safe.
    data.ai_overview_fetched = result;
  }
  
  // Clear the token to avoid confusion? No, keep it for provenance.
  console.log(JSON.stringify(data));
}).catch(err => {
  // On error, print the original data but maybe log a warning to stderr
  console.error(`[serpapi-mcp] Failed to fetch AI Overview: ${err.message}`);
  console.log(JSON.stringify(data));
});
```

### scripts/serp.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# Skill script for SerpAPI MCP via mcporter.
# Usage:
#   serp.sh 'query' [engine] [num] [mode]
#
# Optional Airtable logging (off by default):
#   SERP_LOG_AIRTABLE=1
#   AIRTABLE_TOKEN=...
#   AIRTABLE_BASE_ID=...
#   AIRTABLE_TABLE=...

q="${1:-}"
engine="${2:-google_light}"
num="${3:-5}"
mode="${4:-compact}"

if [[ -z "$q" ]]; then
  echo "Missing query. Usage: $0 'query' [engine] [num] [mode]" >&2
  exit 2
fi

# SerpAPI key(s)
# - Single key: SERPAPI_API_KEY
# - Failover pool: SERPAPI_API_KEYS (comma-separated)

keys_raw="${SERPAPI_API_KEYS:-${SERPAPI_API_KEY:-}}"
if [[ -z "$keys_raw" ]]; then
  echo "SERPAPI_API_KEY (or SERPAPI_API_KEYS) env var is not set (set it in OpenClaw gateway config: skills.entries.serpapi-mcp.env.SERPAPI_API_KEY / SERPAPI_API_KEYS, or env.vars.*)" >&2
  exit 2
fi

# Split comma-separated keys (and trim whitespace).
IFS=',' read -r -a keys_arr <<< "$keys_raw"
keys=()
for k in "${keys_arr[@]}"; do
  k_trimmed="$(echo "$k" | sed -e 's/^ *//; s/ *$//')"
  if [[ -n "$k_trimmed" ]]; then keys+=("$k_trimmed"); fi
done

if [[ ${#keys[@]} -eq 0 ]]; then
  echo "No usable SerpAPI keys found in SERPAPI_API_KEY(S)." >&2
  exit 2
fi

args=$(node -e 'const [q,engine,num,mode,hl,gl,location]=process.argv.slice(1);
const params={q,engine,num:Number(num)};
if(hl) params.hl=hl;
if(gl) params.gl=gl;
if(location) params.location=location;
console.log(JSON.stringify({params,mode}));' "$q" "$engine" "$num" "$mode" "${SERPAPI_HL:-}" "${SERPAPI_GL:-}" "${SERPAPI_LOCATION:-}")

# Capture JSON once so we can both print it and (optionally) log it.
tmpfile="$(mktemp)"
errfile="$(mktemp)"
trap 'rm -f "$tmpfile" "$errfile"' EXIT

# Try keys in order. Fail over on common auth/quota/rate-limit errors.
# If it's a non-quota error (bad request, etc.), we stop early.
last_err=""
used_key=""
for key in "${keys[@]}"; do
  endpoint="https://mcp.serpapi.com/${key}/mcp.search"
  : > "$errfile"

  if mcporter call "$endpoint" --args "$args" --output json > "$tmpfile" 2>"$errfile"; then
    used_key="$key"
    break
  fi

  last_err="$(cat "$errfile" 2>/dev/null || true)"

  # Heuristics: fail over on quota / auth / rate-limit.
  if echo "$last_err" | grep -Eiq "(\b429\b|rate.?limit|quota|exceed|too many requests|unauthorized|forbidden|invalid api key|payment required|402|403|401)"; then
    continue
  fi

  # Otherwise, stop and surface the error.
  echo "$last_err" >&2
  exit 1
done

if [[ -z "$used_key" ]]; then
  echo "[serpapi-mcp] All SerpAPI keys failed. Last error:" >&2
  echo "$last_err" >&2
  exit 1
fi

# AI Overview enrichment:
# If the result contains an AI Overview token, fetch the full content.
enriched_file="$(mktemp)"
# Use 'node' to run the fetch script. Capture output to enriched_file.
# If it fails (node error), we just keep the original tmpfile (handled by the script printing original on error).
if node "$(dirname "$0")/fetch_ai_overview.mjs" "$used_key" "$tmpfile" > "$enriched_file"; then
  mv "$enriched_file" "$tmpfile"
else
  # If the script crashed completely (non-zero exit), warn but proceed with original data.
  echo "[serpapi-mcp] Warning: fetch_ai_overview.mjs failed. Using original result." >&2
  rm -f "$enriched_file"
fi

# Always print JSON to stdout (the skill's primary contract).
cat "$tmpfile"

# Optional: log to Airtable if configured.
if [[ "${SERP_LOG_AIRTABLE:-}" == "1" || "${SERP_LOG_AIRTABLE:-}" == "true" ]]; then
  if [[ -z "${AIRTABLE_TOKEN:-}" || -z "${AIRTABLE_BASE_ID:-}" || -z "${AIRTABLE_TABLE:-}" ]]; then
    echo "\n[serpapi-mcp] SERP_LOG_AIRTABLE enabled but missing AIRTABLE_TOKEN/AIRTABLE_BASE_ID/AIRTABLE_TABLE; skipping log." >&2
    exit 0
  fi

  SERP_QUERY="$q" \
  SERP_ENGINE="$engine" \
  SERP_NUM="$num" \
  SERP_MODE="$mode" \
  node "$(dirname "$0")/airtable_log.mjs" < "$tmpfile" || true
fi
```

