---
name: servicenow-agent
description: Read-only CLI access to ServiceNow Table, Attachment, Aggregate, and Service Catalog APIs; includes schema inspection and history retrieval (read-only).
read_when:
  - Need to read ServiceNow Table API records
  - Need to query a table or fetch a record by sys_id
  - Need to download attachment content or metadata
  - Need aggregate statistics or service catalog variables
metadata: {"clawdbot":{"emoji":"🧾","requires":{"bins":["node"]}}}
---

# ServiceNow Table API Read Only

Use this skill to read data from ServiceNow via the Table API. Do not create or update or delete records.

## Configuration

Set these environment variables in the .env file in this folder.

- SERVICENOW_DOMAIN instance domain such as myinstance.service-now.com
- SERVICENOW_USERNAME username for basic auth
- SERVICENOW_PASSWORD password for basic auth

If your domain already includes https:// then use it as is. Otherwise requests should be made to:

```
https://$SERVICENOW_DOMAIN
```

## Allowed Operations GET only

Use only the GET endpoints from these files.

- openapi.yaml for Table API
- references/attachment.yaml for Attachment API
- references/aggregate-api.yaml for Aggregate API
- references/service-catalog-api.yaml for Service Catalog API

### List records
- GET /api/now/table/{tableName}

### Get a record by sys_id
- GET /api/now/table/{tableName}/{sys_id}

Never use POST or PUT or PATCH or DELETE.

## Common Query Params Table API

- sysparm_query encoded query such as active=true^priority=1
- sysparm_fields comma separated fields to return
- sysparm_limit limit record count to keep small for safety
- sysparm_display_value true or false or all
- sysparm_exclude_reference_link true to reduce clutter

See openapi.yaml for the full list of parameters.

## CLI

Use the bundled CLI for all reads. It pulls auth from .env by default. You can override with flags.

### Command overview

- list table lists records from a table
- get table sys_id fetches one record by sys_id
- batch file.json runs multiple read requests in one call
- attach reads attachments and file content
- stats table aggregates stats
- schema table lists valid field names and types
- history table sys_id reads full comment and work note timeline
- sc endpoint Service Catalog GET endpoints

### Auth flags

- --domain domain instance domain
- --username user
- --password pass

### Query flags

Use any of these as --sysparm_* flags.

- --sysparm_query
- --sysparm_fields
- --sysparm_limit
- --sysparm_display_value
- --sysparm_exclude_reference_link
- --sysparm_suppress_pagination_header
- --sysparm_view
- --sysparm_query_category
- --sysparm_query_no_domain
- --sysparm_no_count

### Attachment API params

- --sysparm_query
- --sysparm_suppress_pagination_header
- --sysparm_limit
- --sysparm_query_category

### Aggregate API params

- --sysparm_query
- --sysparm_avg_fields
- --sysparm_count
- --sysparm_min_fields
- --sysparm_max_fields
- --sysparm_sum_fields
- --sysparm_group_by
- --sysparm_order_by
- --sysparm_having
- --sysparm_display_value
- --sysparm_query_category

### Service Catalog params

- --sysparm_view
- --sysparm_limit
- --sysparm_text
- --sysparm_offset
- --sysparm_category
- --sysparm_type
- --sysparm_catalog
- --sysparm_top_level_only
- --record_id
- --template_id
- --mode

### Output

- --pretty pretty print JSON output
- --out path save binary attachment content to a file

### Examples

List recent incidents.

```bash
node cli.mjs list incident --sysparm_limit 5 --sysparm_fields number,short_description,priority,sys_id
```

Query with a filter.

```bash
node cli.mjs list cmdb_ci --sysparm_query "operational_status=1^install_status=1" --sysparm_limit 10
```

Fetch a single record.

```bash
node cli.mjs get incident <sys_id> --sysparm_fields number,short_description,opened_at
```

Override auth on the fly.

```bash
node cli.mjs list incident --domain myinstance.service-now.com --username admin --password "***" --sysparm_limit 3
```

Attachment metadata and file download.

```bash
node cli.mjs attach list --sysparm_query "table_name=incident" --sysparm_limit 5
node cli.mjs attach file <sys_id> --out /tmp/attachment.bin
```

Aggregate stats.

```bash
node cli.mjs stats incident --sysparm_query "active=true^priority=1" --sysparm_count true
```

Service Catalog read only GETs.

```bash
node cli.mjs sc catalogs --sysparm_text "laptop" --sysparm_limit 5
node cli.mjs sc items --sysparm_text "mac" --sysparm_limit 5
node cli.mjs sc item <sys_id>
node cli.mjs sc item-variables <sys_id>
```

### Service Catalog endpoints GET only

- cart
- delivery-address user_id
- validate-categories
- on-change-choices entity_id
- catalogs
- catalog sys_id
- catalog-categories sys_id
- category sys_id
- items
- item sys_id
- item-variables sys_id
- item-delegation item_sys_id user_sys_id
- producer-record producer_id record_id
- record-wizard record_id wizard_id
- generate-stage-pool quantity
- step-configs
- wishlist
- wishlist-item cart_item_id
- wizard sys_id

### Schema Inspection

Use this if you are unsure of a field name.

```bash
node cli.mjs schema incident
```

### Reading Ticket History

Use this to read the full conversation instead of just the current state.

```bash
node cli.mjs history incident <sys_id>
```

### Specialist presets

Create JSON batch files under specialists/ to run multiple reads at once.

- specialists/incidents.json

Each entry supports sysparm_* fields plus these items.

- name label in the batch output
- table target table
- sys_id optional single record fetch

Run a batch preset.

```bash
node cli.mjs batch specialists/incidents.json --pretty
```

## Output

The Table API returns JSON by default. Results appear under result.

## Notes

- Keep result sizes small with sysparm_limit.
- Use sysparm_fields to avoid large payloads.
- This skill is read only by design.

## Summary of the Agent Toolkit

- list and get show the current state of records.
- attach shows files and screenshots.
- stats shows analytics and aggregates.
- sc shows requested item variables.
- schema shows the database map to correct errors.
- history shows the timeline of human conversations.

## Observations & Notes (important)

- Service Catalog endpoints may return empty arrays depending on catalog content and search text — try more specific `--sysparm_text` terms or increase `--sysparm_limit`.
- `sysparm_display_value` is enabled by default for table reads to return human-friendly values (e.g., user names instead of sys_ids). If you need raw system ids, pass `--sysparm_display_value false`.
- Keep `--sysparm_limit` small for agent-initiated queries to avoid large payloads and timeouts. Prefer `stats` for counts or aggregates instead of downloading many rows.
- Attachments: metadata is available via `attach list`/`attach get`; use `attach file <sys_id> --out <path>` to download binary content for local analysis.
- Schema inspection (`schema`) avoids guessing field names and is the recommended first step before reading unknown tables.
- History (`history`) fetches journal entries (comments/work_notes) from `sys_journal_field` and is useful to read the full conversation thread for a ticket.
- Use `--pretty` to make JSON outputs readable for human review and to help the agent summarize long results.

## Recommended Batch Presets

I recommend these specialist JSON presets under `specialists/` to speed up common read workflows. They are safe (read-only) and demonstrate how to combine related reads.

1) `specialists/inspect_incident_schema.json` — schema inspection for `incident`:

```json
[
  {
    "name": "schema-incident",
    "table": "sys_dictionary",
    "sysparm_query": "name=incident^elementISNOTEMPTY",
    "sysparm_fields": "element,column_label,internal_type,reference",
    "sysparm_limit": 500
  }
]
```

2) `specialists/incident_history_template.json` — history template (replace `<SYS_ID>` with the target sys_id before running):

```json
[
  {
    "name": "incident-history",
    "table": "sys_journal_field",
    "sysparm_query": "name=incident^element_id=<SYS_ID>",
    "sysparm_fields": "value,element,sys_created_on,sys_created_by",
    "sysparm_order_by": "sys_created_on",
    "sysparm_limit": 500
  }
]
```

3) `specialists/attachments_incident.json` — recent attachments for incident table:

```json
[
  {
    "name": "recent-incident-attachments",
    "table": "attachment",
    "sysparm_query": "table_name=incident",
    "sysparm_fields": "sys_id,file_name,content_type,table_sys_id,sys_created_on",
    "sysparm_limit": 20
  }
]
```

How to use these:
- For schema: `node cli.mjs batch specialists/inspect_incident_schema.json --pretty`
- For history: replace `<SYS_ID>` then `node cli.mjs batch specialists/incident_history_template.json --pretty` (or run `node cli.mjs history incident <SYS_ID> --pretty`)
- For attachments: `node cli.mjs batch specialists/attachments_incident.json --pretty`, then `node cli.mjs attach file <sys_id> --out /tmp/file` to download a file.

These presets are intentionally read-only and conservative (limits set small). Feel free to ask for additional presets (P1 dashboards, recent changes, escalations).

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "thesethrose",
  "slug": "servicenow-agent",
  "displayName": "ServiceNow Agent",
  "latest": {
    "version": "0.1.1",
    "publishedAt": 1768513478441,
    "commit": "https://github.com/clawdbot/skills/commit/204e0ab7be01c8a51b8792441a2dcfa2eb5b4131"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1768511602008,
      "commit": "https://github.com/clawdbot/skills/commit/5b6d895eb3da29484eed005f3810a8b3ed1bee74"
    }
  ]
}
```

### cli.mjs

```
#!/usr/bin/env node

import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

function loadDotEnv(filePath) {
  if (!fs.existsSync(filePath)) return {};
  const text = fs.readFileSync(filePath, 'utf8');
  const env = {};
  for (const line of text.split(/\r?\n/)) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#')) continue;
    const eq = trimmed.indexOf('=');
    if (eq === -1) continue;
    const key = trimmed.slice(0, eq).trim();
    let value = trimmed.slice(eq + 1).trim();
    if ((value.startsWith('"') && value.endsWith('"')) || (value.startsWith("'") && value.endsWith("'"))) {
      value = value.slice(1, -1);
    }
    env[key] = value;
  }
  return env;
}

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (!token.startsWith('-')) {
      args._.push(token);
      continue;
    }
    if (token === '--') {
      args._.push(...argv.slice(i + 1));
      break;
    }
    const next = argv[i + 1];
    if (token.includes('=')) {
      const [key, value] = token.split('=');
      args[key.replace(/^--/, '')] = value;
    } else if (next && !next.startsWith('-')) {
      args[token.replace(/^--/, '')] = next;
      i += 1;
    } else {
      args[token.replace(/^--/, '')] = true;
    }
  }
  return args;
}

function buildBaseUrl(domain) {
  if (!domain) return '';
  if (domain.startsWith('http://') || domain.startsWith('https://')) return domain.replace(/\/$/, '');
  return `https://${domain.replace(/\/$/, '')}`;
}

function buildTableQuery(params) {
  const query = new URLSearchParams();
  const allowed = [
    'sysparm_query',
    'sysparm_display_value',
    'sysparm_exclude_reference_link',
    'sysparm_suppress_pagination_header',
    'sysparm_fields',
    'sysparm_limit',
    'sysparm_view',
    'sysparm_query_category',
    'sysparm_query_no_domain',
    'sysparm_no_count',
  ];
  if (params.sysparm_display_value === undefined) {
    query.set('sysparm_display_value', 'true');
  }
  for (const key of allowed) {
    if (params[key] !== undefined) {
      query.set(key, String(params[key]));
    }
  }
  return query.toString();
}

function buildAttachmentQuery(params) {
  const query = new URLSearchParams();
  const allowed = [
    'sysparm_query',
    'sysparm_suppress_pagination_header',
    'sysparm_limit',
    'sysparm_query_category',
  ];
  for (const key of allowed) {
    if (params[key] !== undefined) {
      query.set(key, String(params[key]));
    }
  }
  return query.toString();
}

function buildAggregateQuery(params) {
  const query = new URLSearchParams();
  const allowed = [
    'sysparm_query',
    'sysparm_avg_fields',
    'sysparm_count',
    'sysparm_min_fields',
    'sysparm_max_fields',
    'sysparm_sum_fields',
    'sysparm_group_by',
    'sysparm_order_by',
    'sysparm_having',
    'sysparm_display_value',
    'sysparm_query_category',
  ];
  for (const key of allowed) {
    if (params[key] !== undefined) {
      query.set(key, String(params[key]));
    }
  }
  return query.toString();
}

function buildServiceCatalogQuery(params) {
  const query = new URLSearchParams();
  const allowed = [
    'sysparm_view',
    'sysparm_limit',
    'sysparm_text',
    'sysparm_offset',
    'sysparm_category',
    'sysparm_type',
    'sysparm_catalog',
    'sysparm_top_level_only',
    'record_id',
    'template_id',
    'mode',
  ];
  for (const key of allowed) {
    if (params[key] !== undefined) {
      query.set(key, String(params[key]));
    }
  }
  return query.toString();
}

function resolveAuth(args, dotenv) {
  const domain = args.domain || process.env.SERVICENOW_DOMAIN || dotenv.SERVICENOW_DOMAIN;
  const username = args.username || args.user || process.env.SERVICENOW_USERNAME || dotenv.SERVICENOW_USERNAME;
  const password = args.password || args.pass || process.env.SERVICENOW_PASSWORD || dotenv.SERVICENOW_PASSWORD;
  return { domain, username, password };
}

function formatHelp() {
  return `ServiceNow Table API CLI (read-only)

Usage:
  cli.mjs list <table> [options]
  cli.mjs get <table> <sys_id> [options]
  cli.mjs batch <file.json> [options]
  cli.mjs attach list [options]
  cli.mjs attach get <sys_id>
  cli.mjs attach file <sys_id> [--out <path>]
  cli.mjs attach file-by-name <table_sys_id> <file_name> [--out <path>]
  cli.mjs stats <table> [options]
  cli.mjs schema <table>
  cli.mjs history <table> <sys_id>
  cli.mjs sc <endpoint> [args] [options]

Auth (flags override env):
  --domain <domain>     ServiceNow instance domain
  --username <user>     Basic auth username (alias: --user)
  --password <pass>     Basic auth password (alias: --pass)

Common options:
  --sysparm_query <q>
  --sysparm_fields <fields>
  --sysparm_limit <n>
  --sysparm_display_value <true|false|all>
  --sysparm_exclude_reference_link <true|false>
  --pretty              Pretty-print JSON
  --out <path>           Save binary attachment content to a file

Examples:
  node cli.mjs list incident --sysparm_limit 5 --sysparm_fields number,short_description
  node cli.mjs get incident <sys_id> --sysparm_fields number,opened_at
  node cli.mjs batch specialists/incidents.json
  node cli.mjs attach list --sysparm_query "table_name=incident" --sysparm_limit 5
  node cli.mjs attach file <sys_id> --out /tmp/error.png
  node cli.mjs stats incident --sysparm_query "active=true" --sysparm_count true
  node cli.mjs schema incident
  node cli.mjs history incident <sys_id>
  node cli.mjs sc catalogs --sysparm_text "laptop" --sysparm_limit 5
  node cli.mjs sc item-variables <item_sys_id>
`;
}

async function requestJson(baseUrl, username, password, pathAndQuery) {
  const auth = Buffer.from(`${username}:${password}`).toString('base64');
  const url = `${baseUrl}${pathAndQuery}`;
  const response = await fetch(url, {
    headers: {
      'Accept': 'application/json',
      'Authorization': `Basic ${auth}`,
    },
  });
  const text = await response.text();
  if (!response.ok) {
    throw new Error(`HTTP ${response.status}: ${text.slice(0, 500)}`);
  }
  return text;
}

async function requestBinary(baseUrl, username, password, pathAndQuery) {
  const auth = Buffer.from(`${username}:${password}`).toString('base64');
  const url = `${baseUrl}${pathAndQuery}`;
  const response = await fetch(url, {
    headers: {
      'Authorization': `Basic ${auth}`,
    },
  });
  if (!response.ok) {
    const text = await response.text();
    throw new Error(`HTTP ${response.status}: ${text.slice(0, 500)}`);
  }
  const arrayBuffer = await response.arrayBuffer();
  return Buffer.from(arrayBuffer);
}

async function handleList(args, auth, pretty) {
  const table = args._[1];
  if (!table) throw new Error('Missing <table>');
  const query = buildTableQuery(args);
  const pathAndQuery = query
    ? `/api/now/table/${encodeURIComponent(table)}?${query}`
    : `/api/now/table/${encodeURIComponent(table)}`;
  return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery, pretty);
}

async function handleGet(args, auth, pretty) {
  const table = args._[1];
  const sysId = args._[2];
  if (!table || !sysId) throw new Error('Missing <table> or <sys_id>');
  const query = buildTableQuery(args);
  const pathAndQuery = query
    ? `/api/now/table/${encodeURIComponent(table)}/${encodeURIComponent(sysId)}?${query}`
    : `/api/now/table/${encodeURIComponent(table)}/${encodeURIComponent(sysId)}`;
  return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery, pretty);
}

async function handleBatch(args, auth, pretty) {
  const filePath = args._[1];
  if (!filePath) throw new Error('Missing <file.json>');
  const absolutePath = path.isAbsolute(filePath) ? filePath : path.join(process.cwd(), filePath);
  const text = fs.readFileSync(absolutePath, 'utf8');
  const data = JSON.parse(text);
  const requests = Array.isArray(data) ? data : data.requests;
  if (!Array.isArray(requests)) {
    throw new Error('Batch file must be an array or { "requests": [...] }');
  }

  const results = [];
  for (const req of requests) {
    const table = req.table;
    if (!table) {
      results.push({ name: req.name || null, error: 'Missing table' });
      continue;
    }
    const params = { ...req };
    delete params.name;
    delete params.table;
    delete params.sys_id;
    const query = buildTableQuery(params);

    let pathAndQuery = `/api/now/table/${encodeURIComponent(table)}`;
    if (req.sys_id) {
      pathAndQuery += `/${encodeURIComponent(req.sys_id)}`;
    }
    if (query) {
      pathAndQuery += `?${query}`;
    }

    try {
      const body = await requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery);
      results.push({ name: req.name || null, ok: true, result: JSON.parse(body) });
    } catch (error) {
      results.push({ name: req.name || null, ok: false, error: String(error) });
    }
  }

  return JSON.stringify(results, null, pretty ? 2 : 0);
}

async function handleAttachment(args, auth) {
  const sub = args._[1];
  if (sub === 'list') {
    const query = buildAttachmentQuery(args);
    const pathAndQuery = query ? `/api/now/attachment?${query}` : '/api/now/attachment';
    return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery);
  }
  if (sub === 'get') {
    const sysId = args._[2];
    if (!sysId) throw new Error('Missing <sys_id>');
    return requestJson(auth.baseUrl, auth.username, auth.password, `/api/now/attachment/${encodeURIComponent(sysId)}`);
  }
  if (sub === 'file') {
    const sysId = args._[2];
    if (!sysId) throw new Error('Missing <sys_id>');
    const data = await requestBinary(auth.baseUrl, auth.username, auth.password, `/api/now/attachment/${encodeURIComponent(sysId)}/file`);
    return { binary: data };
  }
  if (sub === 'file-by-name') {
    const tableSysId = args._[2];
    const fileName = args._[3];
    if (!tableSysId || !fileName) throw new Error('Missing <table_sys_id> or <file_name>');
    const data = await requestBinary(
      auth.baseUrl,
      auth.username,
      auth.password,
      `/api/now/attachment/${encodeURIComponent(tableSysId)}/${encodeURIComponent(fileName)}/file`
    );
    return { binary: data };
  }
  throw new Error('Unknown attach command. Use: list | get | file | file-by-name');
}

async function handleStats(args, auth) {
  const table = args._[1];
  if (!table) throw new Error('Missing <table>');
  const query = buildAggregateQuery(args);
  const pathAndQuery = query
    ? `/api/now/stats/${encodeURIComponent(table)}?${query}`
    : `/api/now/stats/${encodeURIComponent(table)}`;
  return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery);
}

async function handleServiceCatalog(args, auth) {
  const endpoint = args._[1];
  if (!endpoint) throw new Error('Missing <endpoint>');
  const query = buildServiceCatalogQuery(args);
  let path = '';

  switch (endpoint) {
    case 'cart':
      path = '/api/sn_sc/servicecatalog/cart';
      break;
    case 'delivery-address': {
      const userId = args._[2];
      if (!userId) throw new Error('Missing <user_id>');
      path = `/api/sn_sc/servicecatalog/cart/delivery_address/${encodeURIComponent(userId)}`;
      break;
    }
    case 'validate-categories':
      path = '/api/sn_sc/servicecatalog/catalog_builder/validate_catalog_categories';
      break;
    case 'on-change-choices': {
      const entityId = args._[2];
      if (!entityId) throw new Error('Missing <entity_id>');
      path = `/api/sn_sc/servicecatalog/catalog_client_script/on_change_choices/${encodeURIComponent(entityId)}`;
      break;
    }
    case 'catalogs':
      path = '/api/sn_sc/servicecatalog/catalogs';
      break;
    case 'catalog': {
      const sysId = args._[2];
      if (!sysId) throw new Error('Missing <sys_id>');
      path = `/api/sn_sc/servicecatalog/catalogs/${encodeURIComponent(sysId)}`;
      break;
    }
    case 'catalog-categories': {
      const sysId = args._[2];
      if (!sysId) throw new Error('Missing <sys_id>');
      path = `/api/sn_sc/servicecatalog/catalogs/${encodeURIComponent(sysId)}/categories`;
      break;
    }
    case 'category': {
      const sysId = args._[2];
      if (!sysId) throw new Error('Missing <sys_id>');
      path = `/api/sn_sc/servicecatalog/categories/${encodeURIComponent(sysId)}`;
      break;
    }
    case 'items':
      path = '/api/sn_sc/servicecatalog/items';
      break;
    case 'item': {
      const sysId = args._[2];
      if (!sysId) throw new Error('Missing <sys_id>');
      path = `/api/sn_sc/servicecatalog/items/${encodeURIComponent(sysId)}`;
      break;
    }
    case 'item-variables': {
      const sysId = args._[2];
      if (!sysId) throw new Error('Missing <sys_id>');
      path = `/api/sn_sc/servicecatalog/items/${encodeURIComponent(sysId)}/variables`;
      break;
    }
    case 'item-delegation': {
      const itemSysId = args._[2];
      const userSysId = args._[3];
      if (!itemSysId || !userSysId) throw new Error('Missing <item_sys_id> or <user_sys_id>');
      path = `/api/sn_sc/servicecatalog/items/${encodeURIComponent(itemSysId)}/delegation/${encodeURIComponent(userSysId)}`;
      break;
    }
    case 'producer-record': {
      const producerId = args._[2];
      const recordId = args._[3];
      if (!producerId || !recordId) throw new Error('Missing <producer_id> or <record_id>');
      path = `/api/sn_sc/servicecatalog/producer/${encodeURIComponent(producerId)}/record/${encodeURIComponent(recordId)}`;
      break;
    }
    case 'record-wizard': {
      const recordId = args._[2];
      const wizardId = args._[3];
      if (!recordId || !wizardId) throw new Error('Missing <record_id> or <wizard_id>');
      path = `/api/sn_sc/servicecatalog/record_id/${encodeURIComponent(recordId)}/wizard/${encodeURIComponent(wizardId)}`;
      break;
    }
    case 'generate-stage-pool': {
      const quantity = args._[2];
      if (!quantity) throw new Error('Missing <quantity>');
      path = `/api/sn_sc/servicecatalog/service_fulfillment/generateStagePoolIds/${encodeURIComponent(quantity)}`;
      break;
    }
    case 'step-configs':
      path = '/api/sn_sc/servicecatalog/service_fulfillment/step_configs';
      break;
    case 'wishlist':
      path = '/api/sn_sc/servicecatalog/wishlist';
      break;
    case 'wishlist-item': {
      const cartItemId = args._[2];
      if (!cartItemId) throw new Error('Missing <cart_item_id>');
      path = `/api/sn_sc/servicecatalog/wishlist/${encodeURIComponent(cartItemId)}`;
      break;
    }
    case 'wizard': {
      const sysId = args._[2];
      if (!sysId) throw new Error('Missing <sys_id>');
      path = `/api/sn_sc/servicecatalog/wizard/${encodeURIComponent(sysId)}`;
      break;
    }
    default:
      throw new Error('Unknown service catalog endpoint');
  }

  const pathAndQuery = query ? `${path}?${query}` : path;
  return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery);
}

async function handleSchema(args, auth, pretty) {
  const table = args._[1];
  if (!table) throw new Error('Missing <table>');

  const query = `name=${table}^elementISNOTEMPTY`;
  const fields = 'element,column_label,internal_type,reference';

  const pathAndQuery = `/api/now/table/sys_dictionary?sysparm_query=${encodeURIComponent(query)}&sysparm_fields=${fields}`;

  return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery, pretty);
}

async function handleHistory(args, auth, pretty) {
  const table = args._[1];
  const sysId = args._[2];
  if (!table || !sysId) throw new Error('Missing <table> or <sys_id>');

  const query = `name=${table}^element_id=${sysId}`;
  const sort = 'sys_created_on';
  const fields = 'value,element,sys_created_on,sys_created_by';

  const pathAndQuery = `/api/now/table/sys_journal_field?sysparm_query=${encodeURIComponent(query)}&sysparm_order_by=${sort}&sysparm_fields=${fields}`;

  return requestJson(auth.baseUrl, auth.username, auth.password, pathAndQuery, pretty);
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const command = args._[0] || 'help';
  if (args.help || command === 'help' || command === '--help' || command === '-h') {
    console.log(formatHelp());
    return;
  }

  const dotenv = loadDotEnv(path.join(__dirname, '.env'));
  const { domain, username, password } = resolveAuth(args, dotenv);
  const baseUrl = buildBaseUrl(domain);

  if (!baseUrl || !username || !password) {
    throw new Error('Missing auth. Set SERVICENOW_DOMAIN, SERVICENOW_USERNAME, SERVICENOW_PASSWORD or pass --domain/--username/--password.');
  }

  const auth = { baseUrl, username, password };
  const pretty = Boolean(args.pretty);
  let text;

  if (command === 'list') {
    text = await handleList(args, auth, pretty);
  } else if (command === 'get') {
    text = await handleGet(args, auth, pretty);
  } else if (command === 'batch') {
    text = await handleBatch(args, auth, pretty);
  } else if (command === 'attach') {
    const result = await handleAttachment(args, auth);
    if (result && result.binary) {
      const outPath = args.out;
      if (outPath) {
        fs.writeFileSync(outPath, result.binary);
        console.log(`Saved ${result.binary.length} bytes to ${outPath}`);
        return;
      }
      console.log(result.binary.toString('base64'));
      return;
    }
    text = result;
  } else if (command === 'stats') {
    text = await handleStats(args, auth);
  } else if (command === 'schema') {
    text = await handleSchema(args, auth, pretty);
  } else if (command === 'history') {
    text = await handleHistory(args, auth, pretty);
  } else if (command === 'sc') {
    text = await handleServiceCatalog(args, auth);
  } else {
    throw new Error(`Unknown command: ${command}`);
  }

  if (command === 'batch') {
    console.log(text);
    return;
  }

  if (pretty) {
    try {
      console.log(JSON.stringify(JSON.parse(text), null, 2));
      return;
    } catch {
      console.log(text);
      return;
    }
  }

  console.log(text);
}

main().catch((error) => {
  console.error(`Error: ${error.message || error}`);
  process.exit(1);
});
```

### references/aggregate-api.yaml

```yaml
---
openapi: "3.0.1"
info:
  title: "Aggregate API"
  description: "Allows you to compute aggregate statistics about existing table and\
    \ column data"
  version: "latest"
externalDocs:
  url: "https://docs.servicenow.com/?context=CSHelp:REST-Aggregate-API"
servers:
- url: "https://onegditservicecenter.gdit.com/"
paths:
  /api/now/stats/{tableName}:
    get:
      description: "Retrieve statistical calculations for a table"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_query"
        in: "query"
        description: "An encoded query string"
        required: false
        schema: {}
      - name: "sysparm_avg_fields"
        in: "query"
        description: "A comma-separated list of fields for which to calculate the\
          \ average value"
        required: false
        schema: {}
      - name: "sysparm_count"
        in: "query"
        description: "Calculate the number of records (default: false)"
        required: false
        schema: {}
      - name: "sysparm_min_fields"
        in: "query"
        description: "A comma-separated list of fields for which to calculate the\
          \ minimum value"
        required: false
        schema: {}
      - name: "sysparm_max_fields"
        in: "query"
        description: "A comma-separated list of fields for which to calculate the\
          \ maximum value"
        required: false
        schema: {}
      - name: "sysparm_sum_fields"
        in: "query"
        description: "A comma-separated list of fields for which to calculate the\
          \ sum of the values"
        required: false
        schema: {}
      - name: "sysparm_group_by"
        in: "query"
        description: "A comma-separated list of fields to group results by"
        required: false
        schema: {}
      - name: "sysparm_order_by"
        in: "query"
        description: "A comma-separated list of fields to order results by"
        required: false
        schema: {}
      - name: "sysparm_having"
        in: "query"
        description: "An additional query allowing you to filter the data based on\
          \ an aggregate operation"
        required: false
        schema: {}
      - name: "sysparm_display_value"
        in: "query"
        description: "Return the display value (true), actual value (false), or both\
          \ (all) in grouped results (default: false)"
        required: false
        schema: {}
      - name: "sysparm_query_category"
        in: "query"
        description: "Name of the query category (read replica category) to use for\
          \ queries"
        required: false
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
```

### references/attachment.yaml

```yaml
---
openapi: "3.0.1"
info:
  title: "Attachment API"
  description: "Allows you to upload, download, and remove attachments and to retrieve\
    \ attachment metadata"
  version: "latest"
externalDocs:
  url: "https://docs.servicenow.com/?context=CSHelp:REST-Attachment-API"
servers:
- url: "https://onegditservicecenter.gdit.com/"
paths:
  /api/now/attachment:
    get:
      description: "Retrieve metadata for attachments"
      parameters:
      - name: "sysparm_query"
        in: "query"
        description: "An encoded query string used to filter the results (relative\
          \ to Attachment table)"
        required: false
        schema: {}
      - name: "sysparm_suppress_pagination_header"
        in: "query"
        description: "True to supress pagination header (default: false)"
        required: false
        schema: {}
      - name: "sysparm_limit"
        in: "query"
        description: "The maximum number of results returned per page (default: 10,000)"
        required: false
        schema: {}
      - name: "sysparm_query_category"
        in: "query"
        description: "Name of the query category (read replica category) to use for\
          \ queries"
        required: false
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/now/attachment/file:
    post:
      description: "Upload an attachment from a binary request"
      parameters:
      - name: "table_name"
        in: "query"
        description: "Table to attach the file to"
        required: true
        schema: {}
      - name: "table_sys_id"
        in: "query"
        description: "Record to attach the file to"
        required: true
        schema: {}
      - name: "file_name"
        in: "query"
        description: "File name for the attachment"
        required: true
        schema: {}
      - name: "encryption_context"
        in: "query"
        description: "Encryption Context or Crypto Module to be used if file to be\
          \ saved encrypted"
        required: false
        schema: {}
      - name: "creation_time"
        in: "query"
        description: "Custom creation time for the attachment"
        required: false
        schema: {}
      requestBody:
        content:
          '*/*': {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/now/attachment/upload:
    post:
      description: "Upload an attachment from a multipart form"
      parameters: []
      requestBody:
        content:
          multipart/form-data: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/now/attachment/{sys_id}:
    get:
      description: "Retrieve attachment metadata"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    delete:
      description: "Delete an attachment"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/now/attachment/{sys_id}/file:
    get:
      description: "Retrieve attachment content"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            '*/*': {}
  /api/now/attachment/{table_sys_id}/{file_name}/file:
    get:
      description: "Retrieve first attachment content by file name"
      parameters:
      - name: "table_sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "file_name"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            '*/*': {}
```

### references/service-catalog-api.yaml

```yaml
---
openapi: "3.0.1"
info:
  title: "Service Catalog API"
  description: "Allows you to use Service Catalog via REST"
  version: "latest"
externalDocs:
  url: ""
servers:
- url: "https://onegditservicecenter.gdit.com/"
paths:
  /api/sn_sc/servicecatalog/cart:
    get:
      description: ""
      parameters: []
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/cart/checkout:
    post:
      description: ""
      parameters: []
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/cart/delivery_address/{user_id}:
    get:
      description: ""
      parameters:
      - name: "user_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/cart/submit_order:
    post:
      description: ""
      parameters: []
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/cart/{cart_item_id}:
    put:
      description: ""
      parameters:
      - name: "cart_item_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    delete:
      description: ""
      parameters:
      - name: "cart_item_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/cart/{sys_id}/empty:
    delete:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/catalog_builder/validate_catalog_categories:
    get:
      description: ""
      parameters: []
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/catalog_client_script/on_change_choices/{entity_id}:
    get:
      description: ""
      parameters:
      - name: "entity_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/catalogs:
    get:
      description: "Retrives the list of catalogs you have access to"
      parameters:
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      - name: "sysparm_limit"
        in: "query"
        description: "Specifies number of entities in the response. Applies to categories,\
          \ items"
        required: false
        schema: {}
        example: "10"
      - name: "sysparm_text"
        in: "query"
        description: "Query text for search support. This is required"
        required: true
        schema: {}
        example: ""
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/catalogs/{sys_id}:
    get:
      description: "Retrives details of a catalog"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/catalogs/{sys_id}/categories:
    get:
      description: "Retrive list of categories for a specific catalog"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_top_level_only"
        in: "query"
        description: "Show only top level categories"
        required: false
        schema: {}
        example: "true"
      - name: "sysparm_limit"
        in: "query"
        description: "Specifies number of entities in the response. Applies to categories,\
          \ items"
        required: false
        schema: {}
        example: "10"
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      - name: "sysparm_offset"
        in: "query"
        description: ""
        required: false
        schema: {}
        example: ""
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/categories/{sys_id}:
    get:
      description: "Retrives details of a category"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/item/{record_id}:
    delete:
      description: ""
      parameters:
      - name: "record_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items:
    get:
      description: "Get list of catalog items"
      parameters:
      - name: "sysparm_category"
        in: "query"
        description: "Category sys_id"
        required: false
        schema: {}
        example: ""
      - name: "sysparm_type"
        in: "query"
        description: "Used by Item Search to search for the specific type of Item"
        required: false
        schema: {}
        example: "record_producer"
      - name: "sysparm_limit"
        in: "query"
        description: "Specifies number of entities in the response. Applies to categories,\
          \ items"
        required: false
        schema: {}
        example: "10"
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      - name: "sysparm_text"
        in: "query"
        description: "Query text for search support. This is required"
        required: true
        schema: {}
        example: ""
      - name: "sysparm_offset"
        in: "query"
        description: ""
        required: false
        schema: {}
        example: ""
      - name: "sysparm_catalog"
        in: "query"
        description: "Catalog sys_id"
        required: false
        schema: {}
        example: ""
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}:
    get:
      description: "Retrieves details of a specific catalog item"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/add_to_cart:
    post:
      description: "Adds a catalog item to the cart for checkout"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/add_to_wishlist:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/checkout_guide:
    post:
      description: "Checkout items of an order guide."
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{item_sys_id}/delegation/{user_sys_id}:
    get:
      description: ""
      parameters:
      - name: "item_sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "user_sys_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{item_sys_id}/get_invalid_delegated_users:
    post:
      description: ""
      parameters:
      - name: "item_sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/order_now:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/price:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/save_catalog_item:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/save_producer:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/submit_guide:
    put:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/submit_producer:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/variables:
    get:
      description: "Retrives variables of a catalog item"
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "View type"
        required: false
        schema: {}
        example: "mobile, desktop"
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/versioning/cancel_review:
    put:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/items/{sys_id}/versioning/checkout:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/producer/{producer_id}/record/{record_id}:
    get:
      description: ""
      parameters:
      - name: "producer_id"
        in: "path"
        required: true
        schema: {}
      - name: "record_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/question_designer/create_resource/{action}:
    post:
      description: ""
      parameters:
      - name: "action"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/question_designer/delete_resource/{action}:
    post:
      description: ""
      parameters:
      - name: "action"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/question_designer/update_resource/{action}/{sys_id}:
    post:
      description: ""
      parameters:
      - name: "action"
        in: "path"
        required: true
        schema: {}
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/record_id/{record_id}/wizard/{wizard_id}:
    get:
      description: ""
      parameters:
      - name: "record_id"
        in: "path"
        required: true
        schema: {}
      - name: "wizard_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/service_fulfillment/generateStagePoolIds/{quantity}:
    get:
      description: ""
      parameters:
      - name: "quantity"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/service_fulfillment/step:
    post:
      description: ""
      parameters: []
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/service_fulfillment/step/{sys_id}:
    put:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    delete:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/service_fulfillment/step_configs:
    get:
      description: ""
      parameters: []
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/template/{sys_id}/duplicate:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/variableSetLayout:
    post:
      description: ""
      parameters: []
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/variables/{sys_id}/display_value:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/variables/{sys_id}/dynamic_value:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/variables/{sys_id}/validate_regex:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/variables/{table_name}/{sys_id}:
    put:
      description: ""
      parameters:
      - name: "table_name"
        in: "path"
        required: true
        schema: {}
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/wishlist:
    get:
      description: ""
      parameters: []
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/wishlist/{cart_item_id}:
    get:
      description: ""
      parameters:
      - name: "cart_item_id"
        in: "path"
        required: true
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/wizard/{sys_id}:
    get:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "record_id"
        in: "query"
        description: "sys_id of record in targetTable or sc_template based on the\
          \ value given to mode"
        required: false
        schema: {}
        example: ""
      - name: "template_id"
        in: "query"
        description: "sys_id of template to be applied while creating a record in\
          \ target tables."
        required: false
        schema: {}
        example: ""
      - name: "mode"
        in: "query"
        description: "Mode of the wizard"
        required: false
        schema: {}
        example: "template,normal"
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/sn_sc/servicecatalog/wizard/{sys_id}/record_id/{record_id}:
    post:
      description: ""
      parameters:
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "record_id"
        in: "path"
        required: true
        schema: {}
      - name: "mode"
        in: "query"
        description: "Mode of the wizard"
        required: false
        schema: {}
        example: "template,normal"
      - name: "template_id"
        in: "query"
        description: "sys_id of template to be applied while creating a record in\
          \ target tables."
        required: false
        schema: {}
        example: ""
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
```

### references/table-api.yaml

```yaml
---
openapi: "3.0.1"
info:
  title: "Table API"
  description: "Allows you to perform create, read, update and delete (CRUD) operations\
    \ on existing tables"
  version: "latest"
externalDocs:
  url: "https://docs.servicenow.com/?context=CSHelp:REST-Table-API"
servers:
- url: "https://onegditservicecenter.gdit.com/"
paths:
  /api/now/table/{tableName}:
    get:
      description: "Retrieve records from a table"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_query"
        in: "query"
        description: "An encoded query string used to filter the results"
        required: false
        schema: {}
      - name: "sysparm_display_value"
        in: "query"
        description: "Return field display values (true), actual values (false), or\
          \ both (all) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_exclude_reference_link"
        in: "query"
        description: "True to exclude Table API links for reference fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_suppress_pagination_header"
        in: "query"
        description: "True to supress pagination header (default: false)"
        required: false
        schema: {}
      - name: "sysparm_fields"
        in: "query"
        description: "A comma-separated list of fields to return in the response"
        required: false
        schema: {}
      - name: "sysparm_limit"
        in: "query"
        description: "The maximum number of results returned per page (default: 10,000)"
        required: false
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "Render the response according to the specified UI view (overridden\
          \ by sysparm_fields)"
        required: false
        schema: {}
      - name: "sysparm_query_category"
        in: "query"
        description: "Name of the query category (read replica category) to use for\
          \ queries"
        required: false
        schema: {}
      - name: "sysparm_query_no_domain"
        in: "query"
        description: "True to access data across domains if authorized (default: false)"
        required: false
        schema: {}
      - name: "sysparm_no_count"
        in: "query"
        description: "Do not execute a select count(*) on table (default: false)"
        required: false
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    post:
      description: "Create a record"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_display_value"
        in: "query"
        description: "Return field display values (true), actual values (false), or\
          \ both (all) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_exclude_reference_link"
        in: "query"
        description: "True to exclude Table API links for reference fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_fields"
        in: "query"
        description: "A comma-separated list of fields to return in the response"
        required: false
        schema: {}
      - name: "sysparm_input_display_value"
        in: "query"
        description: "Set field values using their display value (true) or actual\
          \ value (false) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_suppress_auto_sys_field"
        in: "query"
        description: "True to suppress auto generation of system fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "Render the response according to the specified UI view (overridden\
          \ by sysparm_fields)"
        required: false
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
  /api/now/table/{tableName}/{sys_id}:
    get:
      description: "Retrieve a record"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_display_value"
        in: "query"
        description: "Return field display values (true), actual values (false), or\
          \ both (all) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_exclude_reference_link"
        in: "query"
        description: "True to exclude Table API links for reference fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_fields"
        in: "query"
        description: "A comma-separated list of fields to return in the response"
        required: false
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "Render the response according to the specified UI view (overridden\
          \ by sysparm_fields)"
        required: false
        schema: {}
      - name: "sysparm_query_no_domain"
        in: "query"
        description: "True to access data across domains if authorized (default: false) "
        required: false
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    put:
      description: "Modify a record"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_display_value"
        in: "query"
        description: "Return field display values (true), actual values (false), or\
          \ both (all) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_exclude_reference_link"
        in: "query"
        description: "True to exclude Table API links for reference fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_fields"
        in: "query"
        description: "A comma-separated list of fields to return in the response"
        required: false
        schema: {}
      - name: "sysparm_input_display_value"
        in: "query"
        description: "Set field values using their display value (true) or actual\
          \ value (false) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_suppress_auto_sys_field"
        in: "query"
        description: "True to suppress auto generation of system fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "Render the response according to the specified UI view (overridden\
          \ by sysparm_fields)"
        required: false
        schema: {}
      - name: "sysparm_query_no_domain"
        in: "query"
        description: "True to access data across domains if authorized (default: false)"
        required: false
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    delete:
      description: "Delete a record"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_query_no_domain"
        in: "query"
        description: "True to access data across domains if authorized (default: false)"
        required: false
        schema: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
    patch:
      description: "Update a record"
      parameters:
      - name: "tableName"
        in: "path"
        required: true
        schema: {}
      - name: "sys_id"
        in: "path"
        required: true
        schema: {}
      - name: "sysparm_display_value"
        in: "query"
        description: "Return field display values (true), actual values (false), or\
          \ both (all) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_exclude_reference_link"
        in: "query"
        description: "True to exclude Table API links for reference fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_fields"
        in: "query"
        description: "A comma-separated list of fields to return in the response"
        required: false
        schema: {}
      - name: "sysparm_input_display_value"
        in: "query"
        description: "Set field values using their display value (true) or actual\
          \ value (false) (default: false)"
        required: false
        schema: {}
      - name: "sysparm_suppress_auto_sys_field"
        in: "query"
        description: "True to suppress auto generation of system fields (default:\
          \ false)"
        required: false
        schema: {}
      - name: "sysparm_view"
        in: "query"
        description: "Render the response according to the specified UI view (overridden\
          \ by sysparm_fields)"
        required: false
        schema: {}
      - name: "sysparm_query_no_domain"
        in: "query"
        description: "True to access data across domains if authorized (default: false)"
        required: false
        schema: {}
      requestBody:
        content:
          application/json: {}
          application/xml: {}
          text/xml: {}
      responses:
        "200":
          description: "ok"
          content:
            application/json: {}
            application/xml: {}
            text/xml: {}
```

### specialists/attachments_incident.json

```json
[
  {
    "name": "recent-incident-attachments",
    "table": "attachment",
    "sysparm_query": "table_name=incident",
    "sysparm_fields": "sys_id,file_name,content_type,table_sys_id,sys_created_on",
    "sysparm_limit": 20
  }
]
```

### specialists/incident_history_template.json

```json
[
  {
    "name": "incident-history",
    "table": "sys_journal_field",
    "sysparm_query": "name=incident^element_id=<SYS_ID>",
    "sysparm_fields": "value,element,sys_created_on,sys_created_by",
    "sysparm_order_by": "sys_created_on",
    "sysparm_limit": 500
  }
]
```

### specialists/incidents.json

```json
[
  {
    "name": "recent-incidents",
    "table": "incident",
    "sysparm_limit": 5,
    "sysparm_fields": "number,short_description,priority,sys_id"
  },
  {
    "name": "p1-active",
    "table": "incident",
    "sysparm_query": "active=true^priority=1",
    "sysparm_limit": 10,
    "sysparm_fields": "number,short_description,priority,opened_at,sys_id"
  }
]
```

### specialists/inspect_incident_schema.json

```json
[
  {
    "name": "schema-incident",
    "table": "sys_dictionary",
    "sysparm_query": "name=incident^elementISNOTEMPTY",
    "sysparm_fields": "element,column_label,internal_type,reference",
    "sysparm_limit": 500
  }
]
```

