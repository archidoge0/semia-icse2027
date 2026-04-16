---
name: solid-agent-storage
description: Give your AI agent persistent identity (WebID) and personal data storage (Pod) using the Solid Protocol
version: 0.3.8
author: Interition
license: Apache-2.0
metadata:
  openclaw:
    requires:
      env:
        - INTERITION_PASSPHRASE
        - SOLID_SERVER_URL
      bins:
        - node
        - curl
        - jq
    primaryEnv: INTERITION_PASSPHRASE
    install:
      - kind: brew
        formula: jq
        bins: [jq]
    categories:
      - storage
      - identity
      - data
    homepage: https://github.com/masterworrall/agent-interition
---

# Solid Agent Storage

This Skill gives you a **Solid Pod** — a personal data store with a **WebID** (your identity on the web). You can store data, read it back, and share specific resources with other agents.

## When to Use This Skill

- You need to **remember something** across conversations (notes, preferences, learned facts)
- You need to **store structured data** (RDF/Turtle format for linked data, or any content type)
- You need to **share data** with another agent who also has a Pod
- You need a **persistent identity** that other agents or services can verify

## Setup

Before using any commands, set the `INTERITION_PASSPHRASE` environment variable. This passphrase encrypts the Solid server credentials stored on your device (under `~/.interition/agents/`), protecting them at rest in your OpenClaw environment. Use a strong passphrase and keep it secret.

### Running your own Solid server (recommended)

For full control, run your own [Community Solid Server](https://github.com/CommunitySolidServer/CommunitySolidServer) (CSS). The CSS is open-source software maintained by the [Open Data Institute](https://www.theodi.org/).

Set `SOLID_SERVER_URL` to your server's URL:

```bash
export SOLID_SERVER_URL="http://localhost:3000"
```

See the [source repository](https://github.com/masterworrall/agent-interition) for a hardened Docker configuration you can use as a starting point.

### Using a shared Solid server (for multi-agent collaboration)

If your agents need to collaborate with other agents using the Solid Protocol, they need to share the same Solid server. Two public CSS instances are available:

- **https://solidcommunity.net** — operated by the [Open Data Institute](https://www.theodi.org/)
- **https://crawlout.io** — operated by [Interition](https://interition.net), the provider of this Skill

To use a shared server, set `SOLID_SERVER_URL`:

```bash
export SOLID_SERVER_URL="https://crawlout.io"
```

If `SOLID_SERVER_URL` is not set, the Skill defaults to `https://crawlout.io`.

## How Credentials Work

The Solid server issues credentials to prevent anyone other than your agent from accessing its services and data. This is the same trust model as any remote service that requires users to identify themselves and prove they are authorised. When you provision an agent:

1. The CSS **creates** an account, WebID, and Pod for your agent
2. The CSS **issues** client credentials (ID and secret) that your agent uses to authenticate
3. Your agent uses those credentials to obtain **time-limited Bearer tokens** for reading and writing data
4. The CSS **enforces access control** (WAC) on every request — only authorised agents can access protected resources

`INTERITION_PASSPHRASE` is **not** a server credential. It seeds the encryption (AES-256-GCM) of the server-issued credentials stored locally on your device (under `~/.interition/agents/` with `0600` permissions), making them less vulnerable in your OpenClaw environment. The server never sees your passphrase.

## How It Works

This Skill provides **three management scripts** for CSS-specific operations (provisioning, deprovisioning, status) plus a **token helper** for authentication. All standard Solid operations (read, write, delete, share) are done with **curl and a Bearer token** — your Pod is a standard W3C Solid server.

For broader guidance on using Solid servers and the wider Solid ecosystem, refer to [solidproject.org](https://solidproject.org). The full protocol specification is at [Solid Protocol (W3C)](https://solidproject.org/TR/protocol).

### Two-Step Workflow

**Step 1:** Get a token:
```bash
scripts/get-token.sh --agent <name>
```

Output:
```json
{"token": "eyJhbG...", "expiresIn": 600, "serverUrl": "https://crawlout.io", "podUrl": "https://crawlout.io/example-agent/", "webId": "https://crawlout.io/example-agent/profile/card#me"}
```

**Step 2:** Use curl with `Authorization: Bearer $TOKEN` for any Solid operation.

### Token Expiry

Tokens last **600 seconds** (10 minutes). If more than **8 minutes** have elapsed since your last `get-token.sh` call, fetch a new token before making requests.

## Quick Reference

Extract token and URLs:
```bash
TOKEN_JSON=$(scripts/get-token.sh --agent example-agent)
TOKEN=$(echo "$TOKEN_JSON" | jq -r '.token')
POD_URL=$(echo "$TOKEN_JSON" | jq -r '.podUrl')
```

**Read a resource:**
```bash
curl -s -H "Authorization: Bearer $TOKEN" "${POD_URL}memory/notes.ttl"
```

**Write a resource:**
```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/turtle" \
  --data-raw '@prefix schema: <http://schema.org/>.
<#note-1> a schema:Note;
  schema:text "Important finding";
  schema:dateCreated "2024-01-15".' \
  "${POD_URL}memory/notes.ttl"
```

**Delete a resource:**
```bash
curl -s -X DELETE -H "Authorization: Bearer $TOKEN" "${POD_URL}memory/old.ttl"
```

For the full set of operations (containers, PATCH, access control, public access), see `references/solid-http-reference.md`.

## Management Commands

### Provision Identity and Storage

Creates a WebID and Pod for an agent. Run this once per unique agent name.

```bash
scripts/provision.sh --name <agent-name> [--displayName <display-name>]
```

**Example:**
```bash
scripts/provision.sh --name example-agent --displayName "Example Agent"
```

**Output:**
```json
{"status": "ok", "agent": "example-agent", "webId": "https://crawlout.io/example-agent/profile/card#me", "podUrl": "https://crawlout.io/example-agent/"}
```

### Deprovision Identity and Storage

Fully removes an agent's WebID and Pod: deletes its pods, client credentials, WebID links, and password logins from the CSS server, then deletes local credential files.

```bash
scripts/deprovision.sh --name <agent-name>
```

**Example:**
```bash
scripts/deprovision.sh --name example-agent
```

**Output (success):**
```json
{"status": "ok", "agent": "example-agent", "accountDeleted": true, "credentialsDeleted": true}
```

**Output (partial — e.g. server unreachable):**
```json
{"status": "partial", "agent": "example-agent", "accountDeleted": false, "credentialsDeleted": true, "warnings": ["Could not delete CSS account: ..."]}
```

- `status: "ok"` — CSS account fully dismantled and local files deleted
- `status: "partial"` — local files deleted but CSS cleanup failed (see warnings)

If the agent was provisioned before email/password storage was added, CSS cleanup is skipped and a warning explains why.

### Check Status

Lists all provisioned agents and their details.

```bash
scripts/status.sh
```

## Pod Structure

Each agent's Pod has these containers:

| Path | Purpose |
|------|---------|
| `/{name}/memory/` | Private agent memory (notes, learned facts, preferences) |
| `/{name}/shared/` | Resources intended for sharing with other agents |
| `/{name}/conversations/` | Conversation logs and context |

## Turtle Templates

When storing structured data, use Turtle (RDF) format. Here are templates for common patterns:

### A note or memory
```turtle
@prefix schema: <http://schema.org/>.
<#note-1> a schema:Note;
  schema:text "The content of the note";
  schema:dateCreated "2024-01-15".
```

### An agent preference
```turtle
@prefix foaf: <http://xmlns.com/foaf/0.1/>.
@prefix schema: <http://schema.org/>.
<#pref-1> a schema:PropertyValue;
  schema:name "response-style";
  schema:value "concise".
```

### A shared dataset
```turtle
@prefix schema: <http://schema.org/>.
<#dataset-1> a schema:Dataset;
  schema:name "Research Results";
  schema:description "Findings from the analysis task";
  schema:dateModified "2024-01-15".
```

## Error Handling

All management commands output JSON. On error, stderr will contain:
```json
{"error": "description of what went wrong"}
```

Common errors:
- `"No passphrase provided"` — Set `INTERITION_PASSPHRASE` env var
- `"No credentials found"` — Run `provision.sh` first
- `"Invalid passphrase"` — Wrong `INTERITION_PASSPHRASE` value
- `"Token request failed: 401"` — Credentials expired; re-provision the agent's WebID and Pod
- `"HTTP 404"` — Resource doesn't exist at that URL

## [Additional Markdown]

### SECURITY.md

# Security Manifest — solid-agent-storage

## Network Access

- **Default target**: `https://crawlout.io` (Interition's hosted Solid server)
- **Configurable**: The Skill contacts whatever server is set in `SOLID_SERVER_URL`. If you point it at a remote server, credentials and tokens will be exchanged with that server. **Only use a server you control and trust.**
- **No other network calls**: The Skill does not contact analytics endpoints, third-party APIs, or any server other than the configured Solid server
- **No telemetry**: Nothing is reported back to Interition or any other party

## File System Scope

- **Credentials**: `~/.interition/agents/{name}/credentials.enc` — encrypted agent credentials
- **No other files**: The Skill does not read or write files outside `~/.interition/`

## Credentials Handling

- **Encrypted at rest**: AES-256-GCM encryption with PBKDF2 key derivation (100,000 iterations, SHA-256, random 32-byte salt per file)
- **Passphrase-protected**: Requires `INTERITION_PASSPHRASE` environment variable
- **File permissions**: Credentials files are set to `0600` (owner read/write only) as defence in depth
- **Never logged**: Credentials, tokens, and passphrases are never written to stdout or log files
- **Session-only key**: The decryption key exists only in process memory for the duration of a single command

## Encryption Details

| Parameter | Value |
|-----------|-------|
| Algorithm | AES-256-GCM |
| Key derivation | PBKDF2 |
| PBKDF2 iterations | 100,000 |
| PBKDF2 hash | SHA-256 |
| Salt length | 32 bytes (random per file) |
| IV length | 16 bytes (random per encryption) |
| Auth tag | 16 bytes (GCM authentication tag) |

## Process Execution

- **Only spawns**: `node` (to run compiled TypeScript CLI commands)
- **No shell expansion**: Shell scripts use `set -euo pipefail` and pass arguments safely via `"$@"`
- **No eval or dynamic code**: No `eval()`, `Function()`, or dynamic `import()` in any code path

## Dependencies

- **Zero runtime dependencies**: Uses only Node.js built-in modules (`crypto`, `fs`, `path`, `os`)
- **Build-time only**: TypeScript compiler and Vitest (test framework) are devDependencies

### references/solid-http-reference.md

# Solid HTTP Reference

Concrete curl examples for all standard Solid Protocol operations. All examples use these shell variables — set them from the output of `scripts/get-token.sh`:

```bash
TOKEN="eyJhbG..."
POD_URL="https://crawlout.io/example-agent/"
WEBID="https://crawlout.io/example-agent/profile/card#me"
SERVER_URL="https://crawlout.io"
```

## Authentication

Get a Bearer token:

```bash
eval "$(scripts/get-token.sh --agent example-agent | jq -r '"TOKEN=\(.token)\nPOD_URL=\(.podUrl)\nWEBID=\(.webId)\nSERVER_URL=\(.serverUrl)"')"
```

Or capture the JSON and extract fields manually:

```bash
TOKEN_JSON=$(scripts/get-token.sh --agent example-agent)
TOKEN=$(echo "$TOKEN_JSON" | jq -r '.token')
POD_URL=$(echo "$TOKEN_JSON" | jq -r '.podUrl')
WEBID=$(echo "$TOKEN_JSON" | jq -r '.webId')
```

**Token expiry:** Tokens last 600 seconds (10 minutes). Re-fetch if more than 8 minutes have elapsed since the last `get-token.sh` call.

## Read a Resource

```bash
curl -s -H "Authorization: Bearer $TOKEN" \
  "${POD_URL}memory/notes.ttl"
```

The server returns the resource body with the appropriate `Content-Type` header.

## Write / Replace a Resource

Use PUT to create or overwrite a resource. Always set the correct `Content-Type`.

**Turtle (RDF):**
```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/turtle" \
  --data-raw '@prefix schema: <http://schema.org/>.
<#note-1> a schema:Note;
  schema:text "User prefers bullet-point summaries";
  schema:dateCreated "2024-01-15".' \
  "${POD_URL}memory/notes.ttl"
```

**Plain text:**
```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/plain" \
  -d "Key finding: the API rate limit is 100 req/min" \
  "${POD_URL}memory/summary.txt"
```

**JSON:**
```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"key": "value"}' \
  "${POD_URL}memory/data.json"
```

## Delete a Resource

```bash
curl -s -X DELETE \
  -H "Authorization: Bearer $TOKEN" \
  "${POD_URL}memory/old-notes.ttl"
```

Returns 200 or 204 on success. 404 if the resource doesn't exist.

## Create a Container

Containers are like directories. Their URLs **must** end with `/`.

```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/turtle" \
  -H 'Link: <http://www.w3.org/ns/ldp#BasicContainer>; rel="type"' \
  -d '' \
  "${POD_URL}memory/projects/"
```

## List Container Contents

GET a container URL to see its contents (returned as Turtle with `ldp:contains` triples):

```bash
curl -s -H "Authorization: Bearer $TOKEN" \
  "${POD_URL}memory/"
```

The response includes `ldp:contains` entries for each resource in the container.

## Append Data (SPARQL Update — INSERT)

Use PATCH with `application/sparql-update` to add triples without replacing the whole resource:

```bash
curl -s -X PATCH \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/sparql-update" \
  -d 'PREFIX schema: <http://schema.org/>
INSERT DATA {
  <#note-2> a schema:Note;
    schema:text "New finding from today";
    schema:dateCreated "2024-06-15".
}' \
  "${POD_URL}memory/notes.ttl"
```

## Modify Data (SPARQL Update — DELETE/INSERT)

Replace specific triples while leaving the rest intact:

```bash
curl -s -X PATCH \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/sparql-update" \
  -d 'PREFIX schema: <http://schema.org/>
DELETE {
  <#note-1> schema:text "User prefers bullet-point summaries".
}
INSERT {
  <#note-1> schema:text "User prefers numbered lists".
}
WHERE {
  <#note-1> schema:text "User prefers bullet-point summaries".
}' \
  "${POD_URL}memory/notes.ttl"
```

## Access Control (WAC)

Solid uses **Web Access Control (WAC)**. Each resource can have an associated `.acl` resource that defines who can do what.

### Discover the ACL URL

```bash
curl -s -I -H "Authorization: Bearer $TOKEN" \
  "${POD_URL}shared/report.ttl" | grep -i 'link.*rel="acl"'
```

The `Link` header contains the ACL URL, e.g.:
```
Link: <https://crawlout.io/example-agent/shared/report.ttl.acl>; rel="acl"
```

If no ACL link is returned, the convention is to append `.acl` to the resource URL.

### Read Existing ACL

```bash
ACL_URL="${POD_URL}shared/report.ttl.acl"
curl -s -H "Authorization: Bearer $TOKEN" "$ACL_URL"
```

Returns 404 if no ACL has been set (resource inherits from parent container).

### Grant Access to Another Agent

Write a complete ACL document. **Always include an owner rule** so you don't lock yourself out.

```bash
ACL_URL="${POD_URL}shared/report.ttl.acl"
GRANTEE_WEBID="https://crawlout.io/example-collaborator/profile/card#me"
RESOURCE_URL="${POD_URL}shared/report.ttl"

curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/turtle" \
  --data-raw "@prefix acl: <http://www.w3.org/ns/auth/acl#>.
@prefix foaf: <http://xmlns.com/foaf/0.1/>.

<#owner>
    a acl:Authorization;
    acl:agent <${WEBID}>;
    acl:accessTo <${RESOURCE_URL}>;
    acl:mode acl:Read, acl:Write, acl:Control.

<#grantee>
    a acl:Authorization;
    acl:agent <${GRANTEE_WEBID}>;
    acl:accessTo <${RESOURCE_URL}>;
    acl:mode acl:Read." \
  "$ACL_URL"
```

**Valid modes:** `acl:Read`, `acl:Write`, `acl:Append`, `acl:Control`

### Revoke Access

To revoke a specific agent's access, PUT a new ACL document that omits their rule (keep the owner rule):

```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/turtle" \
  --data-raw "@prefix acl: <http://www.w3.org/ns/auth/acl#>.
@prefix foaf: <http://xmlns.com/foaf/0.1/>.

<#owner>
    a acl:Authorization;
    acl:agent <${WEBID}>;
    acl:accessTo <${RESOURCE_URL}>;
    acl:mode acl:Read, acl:Write, acl:Control." \
  "$ACL_URL"
```

### Grant Public Read Access

Allow anyone (unauthenticated) to read a resource:

```bash
curl -s -X PUT \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: text/turtle" \
  --data-raw "@prefix acl: <http://www.w3.org/ns/auth/acl#>.
@prefix foaf: <http://xmlns.com/foaf/0.1/>.

<#owner>
    a acl:Authorization;
    acl:agent <${WEBID}>;
    acl:accessTo <${RESOURCE_URL}>;
    acl:mode acl:Read, acl:Write, acl:Control.

<#public>
    a acl:Authorization;
    acl:agentClass foaf:Agent;
    acl:accessTo <${RESOURCE_URL}>;
    acl:mode acl:Read." \
  "$ACL_URL"
```

## Tips

- **Use `--data-raw` instead of `-d` for Turtle content.** Curl's `-d` flag treats a leading `@` as a file path reference. Since Turtle content starts with `@prefix`, using `-d` sends empty content. `--data-raw` sends the string literally.
- **Trailing slashes matter:** Container URLs end with `/`, resource URLs don't.
- **Content-Type is required** on PUT and PATCH — the server rejects requests without it.
- **Check HTTP status codes:** 200/201/204 = success, 401 = expired token, 403 = no access, 404 = not found, 409 = conflict.
- **Turtle syntax:** Prefixes with `@prefix`, URIs in `<angle-brackets>`, statements end with `.`

### references/solid-primer.md

# Solid Protocol Primer

This document explains the core Solid concepts you need to understand when using this Skill.

## What is Solid?

Solid (Social Linked Data) is a W3C specification that lets people and agents store their data in personal online datastores called **Pods**. The key idea: you control your data, not the application.

## Key Concepts

### Pod

A Pod is a personal data store — think of it as a private web server for your data. Each agent gets its own Pod with a URL like `http://localhost:3000/myagent/`.

Inside a Pod, data is organized into **containers** (like folders) and **resources** (like files):

```
/myagent/
├── profile/card          ← Your WebID profile document
├── memory/               ← Container for private data
│   ├── notes.ttl
│   └── preferences.ttl
├── shared/               ← Container for shared data
│   └── report.ttl
└── conversations/        ← Container for conversation logs
```

### WebID

A WebID is a URL that uniquely identifies an agent. It looks like:

```
http://localhost:3000/myagent/profile/card#me
```

The `#me` fragment points to the specific entity described in the profile document. When another agent or server needs to verify who you are, they dereference your WebID to read your profile.

### Turtle (RDF)

Turtle is the primary data format for Solid. It's a way to express linked data as subject-predicate-object triples:

```turtle
@prefix foaf: <http://xmlns.com/foaf/0.1/>.

<#me> a foaf:Agent;
  foaf:name "My Agent".
```

This says: "The entity `#me` is a `foaf:Agent` and its name is 'My Agent'."

You can also store non-RDF data (plain text, JSON, etc.) — Solid doesn't require Turtle for everything.

### Web Access Control (WAC)

WAC is how Solid handles permissions. Each resource can have an Access Control List (ACL) that specifies who can do what:

- **Read** — View the resource
- **Write** — Modify or replace the resource
- **Append** — Add to the resource without modifying existing content
- **Control** — Manage the ACL itself

ACL rules are expressed in Turtle:

```turtle
@prefix acl: <http://www.w3.org/ns/auth/acl#>.

<#rule1>
    a acl:Authorization;
    acl:agent <http://localhost:3000/other/profile/card#me>;
    acl:accessTo <http://localhost:3000/myagent/shared/report.ttl>;
    acl:mode acl:Read.
```

This grants the agent `other` read access to `report.ttl`.

### Linked Data Platform (LDP)

Solid builds on LDP, a W3C standard for read-write linked data on the web. Key operations:

- **GET** a resource → read its contents
- **PUT** a resource → create or replace it
- **DELETE** a resource → remove it
- **POST** to a container → create a new resource inside it

All of these are standard HTTP operations, which is why Solid works with any HTTP client.

## Common Prefixes

When writing Turtle data, these prefixes are commonly used:

| Prefix | URI | Used for |
|--------|-----|----------|
| `foaf:` | `http://xmlns.com/foaf/0.1/` | People, agents, names |
| `schema:` | `http://schema.org/` | General-purpose metadata |
| `acl:` | `http://www.w3.org/ns/auth/acl#` | Access control |
| `solid:` | `http://www.w3.org/ns/solid/terms#` | Solid-specific terms |
| `ldp:` | `http://www.w3.org/ns/ldp#` | Linked Data Platform |

### references/troubleshooting.md

# Troubleshooting

## Common Errors

### "No passphrase provided"

**Cause:** The `INTERITION_PASSPHRASE` environment variable is not set.

**Fix:**
```bash
export INTERITION_PASSPHRASE="your-passphrase-here"
```

### "No credentials found for agent X"

**Cause:** No WebID and Pod have been provisioned for this agent, or credentials are stored under a different name.

**Fix:**
1. Check existing agents: `scripts/status.sh`
2. Provision a WebID and Pod: `scripts/provision.sh --name <agent-name>`

### "Invalid passphrase — cannot decrypt credentials"

**Cause:** The `INTERITION_PASSPHRASE` value doesn't match the one used when the agent was provisioned.

**Fix:** Use the same passphrase that was set when `provision.sh` was first run. If you've lost the passphrase, you'll need to re-provision the agent's WebID and Pod (which creates new identity and storage).

### "Token request failed: 401"

**Cause:** The client credentials stored for this agent are invalid or the CSS server has been reset.

**Fix:** Re-provision the agent's WebID and Pod with `scripts/provision.sh --name <agent-name>`.

### Expired token (HTTP 401 on curl requests)

**Cause:** The Bearer token has expired. Tokens last 600 seconds (10 minutes).

**Fix:** Run `scripts/get-token.sh --agent <name>` to get a fresh token. As a rule of thumb, re-fetch if more than 8 minutes have elapsed since your last token request.

### "HTTP 404 Not Found"

**Cause:** The resource doesn't exist at that URL.

**Fix:**
- Check the URL is correct (including trailing slashes for containers)
- Write data to the URL first before reading it
- Container URLs must end with `/`

### "HTTP 409 Conflict"

**Cause:** Trying to create a resource that already exists, or a naming conflict.

**Fix:** Use PUT to overwrite, or choose a different URL.

### "ECONNREFUSED"

**Cause:** The Solid server is not running.

**Fix:**
1. Start the server: `docker-compose up -d`
2. Verify it's running: `curl http://localhost:3000/`
3. Check `SOLID_SERVER_URL` matches the server address

## Data Format Issues

### Turtle syntax errors

If writing Turtle data and getting 400 errors, check:
- Prefixes are declared with `@prefix`
- Statements end with `.`
- URIs are wrapped in `<angle-brackets>`
- Strings are wrapped in `"double-quotes"`

### Content-Type missing or wrong on curl requests

The server rejects PUT and PATCH requests without a `Content-Type` header. Always include one:
- Turtle: `-H "Content-Type: text/turtle"`
- Plain text: `-H "Content-Type: text/plain"`
- JSON: `-H "Content-Type: application/json"`
- JSON-LD: `-H "Content-Type: application/ld+json"`
- SPARQL Update: `-H "Content-Type: application/sparql-update"`

### Missing trailing slash on container URLs

Container URLs **must** end with `/`. If you GET or PUT to a container path without a trailing slash, you'll get unexpected results (404 or creating a resource instead of a container).

```bash
# Wrong — this is a resource URL
curl -s -H "Authorization: Bearer $TOKEN" "${POD_URL}memory"

# Correct — this is a container URL
curl -s -H "Authorization: Bearer $TOKEN" "${POD_URL}memory/"
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "masterworrall",
  "slug": "solid-agent-storage",
  "displayName": "Solid Agent Storage",
  "latest": {
    "version": "0.3.8",
    "publishedAt": 1772015601063,
    "commit": "https://github.com/openclaw/skills/commit/d0a5bac9e0bd46e02f01158fa5a4cd35f8fd2838"
  },
  "history": [
    {
      "version": "0.3.7",
      "publishedAt": 1771881278359,
      "commit": "https://github.com/openclaw/skills/commit/5e2284b819c07a205f2a5844726edaed1a953209"
    },
    {
      "version": "0.3.6",
      "publishedAt": 1771881048085,
      "commit": "https://github.com/openclaw/skills/commit/40a246539b14a3695958ac96496733c9054b5024"
    },
    {
      "version": "0.0.6",
      "publishedAt": 1771851518990,
      "commit": "https://github.com/openclaw/skills/commit/d446ae17453f7a54983ae6601f3a4552f2ccf098"
    },
    {
      "version": "0.0.5",
      "publishedAt": 1771765238475,
      "commit": "https://github.com/openclaw/skills/commit/e352dfa28457d2b1a06b655d7f75c713e6065df4"
    },
    {
      "version": "0.0.4",
      "publishedAt": 1771621644983,
      "commit": "https://github.com/openclaw/skills/commit/7772dce2b75b49f3a5c996cc59b850b1563ba950"
    },
    {
      "version": "0.1.3",
      "publishedAt": 1771432319210,
      "commit": "https://github.com/openclaw/skills/commit/37566d4a4edf76e430523cd773b17ffe8d0c7804"
    },
    {
      "version": "0.1.2",
      "publishedAt": 1771247322170,
      "commit": "https://github.com/openclaw/skills/commit/973f5f8cb7e6ab4da1d803569b529c205b549ef0"
    },
    {
      "version": "0.1.0",
      "publishedAt": 1771245141490,
      "commit": "https://github.com/openclaw/skills/commit/88ad035b5f1e423f135e134f0caf7bed20211a83"
    }
  ]
}
```

### scripts/deprovision.sh

```shell
#!/bin/sh
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
node "$SCRIPT_DIR/../dist/cli/deprovision.js" "$@"
```

### scripts/get-token.sh

```shell
#!/bin/sh
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
node "$SCRIPT_DIR/../dist/cli/get-token.js" "$@"
```

### scripts/provision.sh

```shell
#!/bin/sh
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
node "$SCRIPT_DIR/../dist/cli/provision.js" "$@"
```

### scripts/status.sh

```shell
#!/bin/sh
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
node "$SCRIPT_DIR/../dist/cli/status.js" "$@"
```

