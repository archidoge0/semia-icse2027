---
name: bring-rezepte
version: 1.3.0
description: Use when running the OpenClaw/ClawHub Bring! skill to search recipes on the web, parse recipe URLs for ingredients, and add ingredients to a Bring shopping list. Covers recipe search via web_search, URL parsing, recipe batch-add, list management, and inspiration filters.
metadata:
  openclaw:
    emoji: "🛒"
    requires:
      bins: ["node"]
      env:
        - name: BRING_EMAIL
          description: "Bring! account email address"
          required: true
        - name: BRING_PASSWORD
          description: "Bring! account password"
          required: true
        - name: BRING_COUNTRY
          description: "Country code for Bring! (e.g. DE, AT, CH)"
          required: false
          default: "DE"
---

# Bring App

## When to Use

- User fragt nach Rezeptvorschlägen oder saisonalen Gerichten ("Was essen wir heute?", "Rezeptideen", "saisonale Inspirationen")
- User möchte Einkaufslisten anzeigen oder aktualisieren ("Was steht auf der Einkaufsliste?", "Füge ... hinzu")
- User will Zutaten für ein Rezept hinzufügen
- User fragt nach Bring-Liste-Status oder Rezept-Markern
- Jegliche Anfragen rund um Einkaufsplanung und Rezeptauswahl

## Overview

Build a Bring! CLI-focused skill that uses the updated `node-bring-api` to fetch inspirations (recipes), highlight seasonal dishes, and add user-selected ingredients to a shopping list.

**WICHTIG: Immer explizit nach Bestätigung fragen, bevor Artikel zur Liste hinzugefügt werden!**

## Quick start workflow

1. List inspiration filters and identify seasonal tags.
2. Fetch inspirations using those tags.
3. Summarize 3-7 seasonal dishes.
4. **IMMER FRAGEN**: "Soll ich die Zutaten für [Rezeptname] zur Bring-Liste hinzufügen?"
5. Nur bei expliziter Bestätigung: Add their ingredients (not the dish name).

Use `references/bring-inspirations.md` for endpoint details and headers.
These scripts load `node-bring-api` from:

1. `BRING_NODE_API_PATH` (if set), or
2. `../../node-bring-api/build/bring.js` relative to this skill, or
3. the installed `bring-shopping` package.

## Tasks

### 1) Discover available filters (season, diet, cuisine)

Run:

```
node scripts/bring_inspirations.js --filters
```

- Read the JSON and pick tags that look seasonal (e.g., winter/sommer/fruehling/herbst).
- If unsure, ask the user to pick from the filter list.

### 2) Fetch inspirations

Run:

```
node scripts/bring_inspirations.js --tags "<comma-separated-tags>" --limit 20
```

- If the user did not specify tags, default to `mine`.
- Inspect the JSON and extract a short list of suggested dishes with any available metadata.
- Capture `content.contentSrcUrl` for each dish (needed to load ingredients).

### 3) Suggest seasonal dishes

- Return 3-7 options.
- Include dish name and 1 short sentence (if available in the JSON).
- **WICHTIG**: Frage explizit: "Welche Rezepte sollen zur Bring-Liste hinzugefügt werden?" oder "Soll ich die Zutaten hinzufügen?"
- Warte auf explizite Bestätigung des Users.

### 4) Add selected dishes to a list (ingredients only)

**NUR NACH EXPLIZITER BESTÄTIGUNG**, list available lists if needed:

```
node scripts/bring_list.js --lists
```

Add ingredients from the selected dish content URL(s):

```
node scripts/bring_list.js --list <list-uuid> --content-url "https://api.getbring.com/rest/v2/bringtemplates/content/<uuid>"
```

Or resolve by list name:

```
node scripts/bring_list.js --list-name "Einkauf" --content-url "https://api.getbring.com/rest/v2/bringtemplates/content/<uuid>"
```

## List Management (v2.2.0)

Create a new shopping list:

```
node scripts/bring_list.js --create-list "Amazon"
```

Returns the new list's UUID and name. If a list with that name already exists, returns the existing list info without creating a duplicate.

Note: List deletion is not supported by the Bring API — lists can only be deleted via the Bring app.

## Environment

These scripts default to ENV values:

- `BRING_EMAIL`
- `BRING_PASSWORD`
- `BRING_COUNTRY` (default `DE`)
- `BRING_NODE_API_PATH` (optional path to `build/bring.js`)

If ENV is not set, pass `--email` and `--password` explicitly.

## Recipe Markers (v2.1.0)

Add items tagged with a recipe name so you can track which ingredients belong to which recipe:

```
node scripts/bring_list.js --list-name "Einkauf" --add-recipe "Lasagne" --recipe-items "Nudeln,Hackfleisch,Tomaten"
```

This stores each item with the specification `[Rezept] Lasagne`, acting as a recipe marker.

List distinct recipe markers on a list:

```
node scripts/bring_list.js --list-name "Einkauf" --recipe-markers
```

Returns a sorted array of recipe names currently on the list.

## Recipe Search & URL Parsing (v2.2.0)

### Workflow: Rezeptvorschläge machen

When a user asks for recipe suggestions ("Was soll ich heute kochen?", "Rezeptideen für Sommer"):

**Step 1: Search for recipes**
Use your `web_search` tool (Brave API) to find recipe URLs:

```
web_search("Sommer Rezepte vegetarisch site:chefkoch.de")
web_search("schnelle Abendessen Rezepte site:chefkoch.de OR site:lecker.de")
```

Pick 3-5 promising recipe URLs from the search results.

**Step 2: Parse recipe URLs for structured data**

```
node scripts/bring_inspirations.js --parse-url "url1,url2,url3"
```

Returns structured JSON per recipe: name, ingredients (itemId + spec), image URL, source URL.
For a single URL, returns a single object. For multiple URLs, returns an array.

**Step 3: Present options to the user**
Show the user the parsed recipes with:

- Recipe name
- Number of ingredients
- Source URL
- Key ingredients (first 5-6)

**IMMER FRAGEN**: "Möchtest du die Zutaten für [Rezeptname] zur Bring-Liste hinzufügen?" oder "Welche Rezepte soll ich zur Einkaufsliste hinzufügen?"

**Step 4: Add selected recipe to list (NUR BEI BESTÄTIGUNG)**

```
node scripts/bring_list.js --list-name "Einkauf" --add-recipe-url "https://www.chefkoch.de/rezepte/123/lasagne.html"
```

This parses the recipe, creates a marker (e.g., `=== LASAGNE ===`), tags all ingredients with the recipe name, and batch-adds everything to the list.

### Parse recipe URL (standalone)

```
node scripts/bring_inspirations.js --parse-url "https://www.chefkoch.de/rezepte/123/lasagne.html"
```

Returns structured ingredient data without adding to any list. Useful for previewing.

### Supported recipe sites

The Bring parser supports most major recipe websites including:

- chefkoch.de
- lecker.de
- eatsmarter.de
- kitchenstories.com
- And many more (any site with structured recipe data / JSON-LD)

## Recipe Images

**CRITICAL: Never generate images for recipes.** Recipe websites always include photos. Extract and use those instead.

### Extract recipe image from URL

**Method 1: Use --parse-url (preferred)**

If the parser supports the site, the image URL is included in the JSON response:

```bash
node scripts/bring_inspirations.js --parse-url "https://www.chefkoch.de/rezepte/123/lasagne.html"
# Returns: { ..., "image": "https://img.chefkoch-cdn.de/rezepte/123/lasagne.jpg", ... }
```

**Method 2: Fallback (manual extraction with web_fetch)**

If `--parse-url` fails or returns no image, use `web_fetch` to extract the Open Graph image tag:

```javascript
// Use web_fetch tool to get HTML (no exec approval needed)
web_fetch("https://www.chefkoch.de/rezepte/123/lasagne.html")

// Parse the returned markdown/text for og:image meta tag
// Extract URL from: <meta property="og:image" content="https://...">
```

The image URL can then be used directly in markdown or Discord embeds — **no download required**:

```markdown
![Recipe Image](https://img.chefkoch-cdn.de/rezepte/123/lasagne.jpg)
```

### Workflow for recipe suggestions with images

1. Search for recipe URLs (`web_search`)
2. Parse recipe URL (`--parse-url` or `web_fetch` fallback)
3. **Extract the recipe image URL** (no download needed)
4. Present recipe with:
   - Name
   - Image (embed via URL: `![](image_url)`)
   - Key ingredients
   - Source URL
5. **IMMER FRAGEN**: "Soll ich die Zutaten für dieses Rezept zur Bring-Liste hinzufügen?"
6. **NUR BEI EXPLIZITER BESTÄTIGUNG**: Add to shopping list

### Example: Complete recipe workflow

```bash
# Step 1: Search
web_search("Lachs Honig Senf Rezept")

# Step 2: Parse via --parse-url (preferred)
node scripts/bring_inspirations.js --parse-url "https://www.eatclub.de/rezept/honig-senf-lachs/"
# → { ..., "image": "https://www.eatclub.de/wp-content/uploads/2023/09/shutterstock-416951386.jpg" }

# Step 2 (Fallback): Use web_fetch if parser fails
web_fetch("https://www.eatclub.de/rezept/honig-senf-lachs/")
# Parse HTML response for: <meta property="og:image" content="...">

# Step 3: Present to user with image URL embedded
# ![Honig-Senf-Lachs](https://www.eatclub.de/wp-content/uploads/2023/09/shutterstock-416951386.jpg)
# Zutaten: Lachs, Honig, Senf, Olivenöl, Knoblauch...

# Step 4: IMMER FRAGEN
# "Soll ich die Zutaten für Honig-Senf-Lachs zur Bring-Liste hinzufügen?"
# Warte auf: Ja / Nein / Bestätigung

# Step 5: NUR BEI BESTÄTIGUNG hinzufügen
# node scripts/bring_list.js --list-name "Zuhause" --add-recipe "Honig-Senf-Lachs" --recipe-items "..."
```

### Beispiel-Dialog

**Agent**: "Ich habe 3 leckere Rezepte gefunden:
1. 🍝 Spaghetti Carbonara (5 Zutaten)
2. 🍛 Chicken-Curry (9 Zutaten)  
3. 🥗 Griechischer Salat (7 Zutaten)

**Welche Rezepte soll ich zur Bring-Liste hinzufügen?**"

**User**: "Das Curry klingt gut"

**Agent**: "Soll ich die Zutaten für Chicken-Curry zur Bring-Liste 'Zuhause' hinzufügen? (9 Artikel: Hähnchen, Kokosmilch, Curry...)"

**User**: "Ja"

**Agent**: "✅ Zutaten für Chicken-Curry hinzugefügt!"

### Mehrere Rezepte gleichzeitig

Bei mehreren Rezepten IMMER einzeln bestätigen lassen oder explizit fragen:
- "Soll ich ALLE 3 Rezepte hinzufügen?"
- "Welche der Rezepte soll ich hinzufügen? (1, 2, 3 oder alle)"

**Remember:** 
- Recipe images come from the source website, never from image generation tools
- Use the image URL directly — no download needed (platforms load images themselves)
- `web_fetch` avoids exec approvals and works seamlessly with OpenClaw

## Notes

- Keep the skill output in German for Germany by default.
- **KRITISCH**: NIEMALS Artikel ohne explizite Bestätigung hinzufügen!
- **IMMER FRAGEN**: "Soll ich die Zutaten zur Bring-Liste hinzufügen?" oder ähnliche Formulierung
- **NUR BEI JA/BESTÄTIGUNG**: Erst dann zur Liste hinzufügen
- Always add ingredients instead of the dish name when using inspirations.
- Bei mehreren Rezepten: Einzeln oder alle zusammen bestätigen lassen

## Resources

### scripts/

- `scripts/bring_inspirations.js`: Log in and call inspirations and filter endpoints.
- `scripts/bring_list.js`: List available shopping lists and add items.

### references/

- `references/bring-inspirations.md`: Endpoint details and headers.

## [Additional Markdown]

### references/bring-inspirations.md

# Bring Inspirations API Reference (node-bring-api)

## Purpose

Use the Bring! inspirations endpoints to retrieve recipe suggestions and filters. This skill is optimized for seasonal recipe ideas and can optionally add selected dish names to a shopping list.

## Auth flow

1. POST `https://api.getbring.com/rest/v2/bringauth`
   - Body: `email`, `password` (URL-encoded)
   - Response includes `uuid`, `access_token`, `refresh_token`, `publicUuid`
2. Set headers for subsequent calls:
   - `X-BRING-API-KEY`: `<public client key from bring-shopping npm package>`
   - `X-BRING-CLIENT`: `webApp`
   - `X-BRING-CLIENT-SOURCE`: `webApp`
   - `X-BRING-COUNTRY`: `DE` (use user locale country if known)
   - `X-BRING-USER-UUID`: `<uuid from login>`
   - `Authorization`: `Bearer <access_token>`

## Inspirations

- **Filters list**: `GET /bringusers/{uuid}/inspirationstreamfilters`
  - Use to discover available filter tags (season, diet, cuisine, etc.).
- **Inspirations**: `GET /bringusers/{uuid}/inspirations?filterTags=<tags>&offset=0&limit=2147483647`
  - `filterTags` is passed as a string. Use the tags from the filters endpoint.
  - Each entry includes `content.contentSrcUrl` for fetching full recipe data.
  - Fetch `contentSrcUrl` with the same headers to get `items[]` (ingredient list).

## Lists (optional for adding dishes)

- **Lists**: `GET /bringusers/{uuid}/lists`
- **Add item**: `PUT /bringlists/{listUuid}`
  - Body (URL-encoded): `purchase=<item>&recently=&specification=&remove=&sender=null`

## Recipe content details

- `GET https://api.getbring.com/rest/v2/bringtemplates/content/<contentUuid>`
  - Requires auth headers (same as other endpoints).
  - Response includes `items[]` with `itemId` and `spec` per ingredient.

## Notes

- The inspirations response structure is not documented here; inspect the JSON payload at runtime and map fields to the user-facing output.
- Prefer calling the filters endpoint first, then choose seasonal tags based on the returned list.
- Keep output lightweight: propose 3-7 recipes, include name and short description if available.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "dolverin",
  "slug": "bring-rezepte",
  "displayName": "Bring Rezepte",
  "latest": {
    "version": "1.3.0",
    "publishedAt": 1771073464633,
    "commit": "https://github.com/openclaw/skills/commit/5bb48a3931ff12ed2c8319ed1e46d7d4ec4c0464"
  },
  "history": [
    {
      "version": "1.2.0",
      "publishedAt": 1771025257034,
      "commit": "https://github.com/openclaw/skills/commit/6e965281705a2097e1d3f34e495f7a3b538ccb20"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1771014959186,
      "commit": "https://github.com/openclaw/skills/commit/c890a3bb97cb3ddd13f00c28079919bb3bba4668"
    }
  ]
}
```

### scripts/bring_inspirations.js

```javascript
const fs = require("fs");
const path = require("path");

function loadBring() {
  const envPath = process.env.BRING_NODE_API_PATH;
  if (envPath) {
    return require(envPath);
  }

  const localPath = path.resolve(
    __dirname,
    "..",
    "..",
    "..",
    "node-bring-api",
    "build",
    "bring.js",
  );
  if (fs.existsSync(localPath)) {
    return require(localPath);
  }

  return require("bring-shopping");
}

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (!token.startsWith("--")) {
      args._.push(token);
      continue;
    }
    const key = token.replace(/^--/, "");
    const next = argv[i + 1];
    if (!next || next.startsWith("--")) {
      args[key] = true;
      continue;
    }
    args[key] = next;
    i += 1;
  }
  return args;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help || args.h) {
    const usage = [
      "Usage:",
      "  node bring_inspirations.js --filters",
      '  node bring_inspirations.js --tags "winter,vegetarisch" --limit 10',
      '  node bring_inspirations.js --parse-url "https://www.chefkoch.de/rezepte/123/lasagne.html"',
      '  node bring_inspirations.js --parse-url "url1,url2,url3"',
      "",
      "Env:",
      "  BRING_EMAIL, BRING_PASSWORD, BRING_COUNTRY (default DE)",
      "  BRING_NODE_API_PATH (optional path to bring.js)",
    ];
    console.log(usage.join("\n"));
    return;
  }

  const email = args.email || process.env.BRING_EMAIL;
  const password = args.password || process.env.BRING_PASSWORD;
  const country = args.country || process.env.BRING_COUNTRY || "DE";

  if (!email || !password) {
    throw new Error("Missing BRING_EMAIL/BRING_PASSWORD (or --email/--password).");
  }

  const Bring = loadBring();
  const bring = new Bring({ mail: email, password });
  bring.headers["X-BRING-COUNTRY"] = country;
  await bring.login();

  if (args.filters) {
    const filters = await bring.getInspirationFilters();
    console.log(JSON.stringify(filters, null, 2));
    return;
  }

  if (args["parse-url"]) {
    const urls = String(args["parse-url"])
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean);
    if (urls.length === 0) {
      throw new Error("--parse-url requires at least one URL.");
    }
    const results = [];
    for (const url of urls) {
      try {
        const template = await bring.parseRecipe(url);
        results.push({
          url,
          name: template.name || template.title || null,
          imageUrl: template.imageUrl || template.image || null,
          sourceUrl: template.sourceUrl || url,
          servings: template.servings || null,
          items: Array.isArray(template.items)
            ? template.items.map((i) => ({
                itemId: i.itemId || i.name || "",
                spec: i.spec || i.amount || "",
              }))
            : [],
          raw: template,
        });
      } catch (err) {
        results.push({ url, error: err.message });
      }
    }
    console.log(JSON.stringify(results.length === 1 ? results[0] : results, null, 2));
    return;
  }

  const filterTags = args.tags || args.filter || "mine";
  const inspirations = await bring.getInspirations(filterTags);
  console.log(JSON.stringify(inspirations, null, 2));
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
```

### scripts/bring_list.js

```javascript
const fs = require("fs");
const path = require("path");

function loadBring() {
  const envPath = process.env.BRING_NODE_API_PATH;
  if (envPath) {
    return require(envPath);
  }

  const localPath = path.resolve(
    __dirname,
    "..",
    "..",
    "..",
    "node-bring-api",
    "build",
    "bring.js",
  );
  if (fs.existsSync(localPath)) {
    return require(localPath);
  }

  return require("bring-shopping");
}

function parseArgs(argv) {
  const args = { _: [] };
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (!token.startsWith("--")) {
      args._.push(token);
      continue;
    }
    const key = token.replace(/^--/, "");
    const next = argv[i + 1];
    if (!next || next.startsWith("--")) {
      args[key] = true;
      continue;
    }
    args[key] = next;
    i += 1;
  }
  return args;
}

async function fetchContent(url, headers) {
  const resp = await fetch(url, { headers });
  const text = await resp.text();
  try {
    return JSON.parse(text);
  } catch (err) {
    throw new Error(`Non-JSON response (${resp.status}): ${text.slice(0, 200)}`);
  }
}

function extractItemsFromContent(content) {
  if (!content || !Array.isArray(content.items)) {
    return [];
  }
  const seen = new Set();
  const items = [];
  for (const item of content.items) {
    const name = String(item.itemId || "").trim();
    if (!name) {
      continue;
    }
    const spec = String(item.spec || "").trim();
    const key = `${name}||${spec}`;
    if (seen.has(key)) {
      continue;
    }
    seen.add(key);
    items.push({ name, spec });
  }
  return items;
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (args.help || args.h) {
    const usage = [
      "Usage:",
      "  node bring_list.js --lists",
      '  node bring_list.js --create-list "Amazon"',
      '  node bring_list.js --list <uuid> --add "Item 1,Item 2"',
      '  node bring_list.js --list-name "Einkauf" --add "Item 1"',
      '  node bring_list.js --list-name "Einkauf" --content-url "<url>"',
      '  node bring_list.js --list-name "Einkauf" --add-recipe "Lasagne" --recipe-items "Nudeln,Hackfleisch,Tomaten"',
      '  node bring_list.js --list-name "Einkauf" --add-recipe-url "https://www.chefkoch.de/rezepte/123/lasagne.html"',
      '  node bring_list.js --list-name "Einkauf" --recipe-markers',
      "",
      "Flags:",
      "  --lists                   List all shopping lists",
      "  --create-list <name>      Create a new shopping list",
      "  --list <uuid>             Select list by UUID",
      "  --list-name <name>        Select list by name",
      '  --add "i1,i2"             Add plain items',
      '  --content-url "<url>"     Add items from Bring content URL',
      "  --add-recipe <name>       Add items tagged with a recipe marker",
      '  --recipe-items "i1,i2"    Items to add (used with --add-recipe)',
      "  --add-recipe-url <url>    Parse recipe URL and add all ingredients to list",
      "  --recipe-markers          Show distinct recipe markers on a list",
      "",
      "Env:",
      "  BRING_EMAIL, BRING_PASSWORD, BRING_COUNTRY (default DE)",
      "  BRING_NODE_API_PATH (optional path to bring.js)",
    ];
    console.log(usage.join("\n"));
    return;
  }

  const email = args.email || process.env.BRING_EMAIL;
  const password = args.password || process.env.BRING_PASSWORD;
  const country = args.country || process.env.BRING_COUNTRY || "DE";

  if (!email || !password) {
    throw new Error("Missing BRING_EMAIL/BRING_PASSWORD (or --email/--password).");
  }

  const Bring = loadBring();
  const bring = new Bring({ mail: email, password });
  bring.headers["X-BRING-COUNTRY"] = country;
  await bring.login();

  if (args.lists) {
    const lists = await bring.loadLists();
    console.log(JSON.stringify(lists, null, 2));
    return;
  }

  // --create-list: create a new shopping list
  if (args["create-list"]) {
    const listName = String(args["create-list"]).trim();
    if (!listName) {
      throw new Error("--create-list requires a non-empty list name.");
    }

    // Check if list already exists
    const existingLists = await bring.loadLists();
    const existing = (existingLists.lists || []).find(
      (l) => String(l.name || "").toLowerCase() === listName.toLowerCase(),
    );
    if (existing) {
      console.log(
        JSON.stringify(
          {
            error: false,
            message: `List "${existing.name}" already exists.`,
            listUuid: existing.listUuid,
            name: existing.name,
            created: false,
          },
          null,
          2,
        ),
      );
      return;
    }

    // Generate a new UUID for the list
    const { randomUUID } = require("crypto");
    const newListUuid = randomUUID();

    // Create the list via the Bring API (POST with form-urlencoded)
    const userUuid = bring.uuid || bring.headers["X-BRING-USER-UUID"];
    const baseUrl = bring.url || "https://api.getbring.com/rest/v2/";
    const createUrl = `${baseUrl}bringusers/${userUuid}/lists`;

    const formBody = new URLSearchParams({
      listUuid: newListUuid,
      name: listName,
      theme: "ch.publisheria.bring.theme.home",
    }).toString();

    const resp = await fetch(createUrl, {
      method: "POST",
      headers: {
        ...bring.headers,
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
      },
      body: formBody,
    });

    if (!resp.ok) {
      const body = await resp.text();
      throw new Error(`Cannot create list (${resp.status}): ${body.slice(0, 300)}`);
    }

    // Verify the list was created
    const updatedLists = await bring.loadLists();
    const created = (updatedLists.lists || []).find(
      (l) => String(l.name || "").toLowerCase() === listName.toLowerCase(),
    );

    if (created) {
      console.log(
        JSON.stringify(
          {
            error: false,
            message: `List "${created.name}" created successfully.`,
            listUuid: created.listUuid,
            name: created.name,
            created: true,
          },
          null,
          2,
        ),
      );
    } else {
      console.log(
        JSON.stringify(
          {
            error: false,
            message: `Create request succeeded but list "${listName}" not found in loadLists. It may take a moment to appear.`,
            requestedName: listName,
            requestedUuid: newListUuid,
            created: true,
          },
          null,
          2,
        ),
      );
    }
    return;
  }

  const RECIPE_PREFIX = "[Rezept] ";

  // --recipe-markers: list distinct recipe names found on a list
  if (args["recipe-markers"]) {
    let listUuid = args.list;
    if (!listUuid && args["list-name"]) {
      const lists = await bring.loadLists();
      const name = String(args["list-name"]).toLowerCase();
      const matches = (lists.lists || []).filter(
        (l) => String(l.name || "").toLowerCase() === name,
      );
      if (matches.length === 1) {
        listUuid = matches[0].listUuid;
      } else if (matches.length > 1) {
        throw new Error(`Multiple lists match name: ${args["list-name"]}`);
      } else {
        throw new Error(`No list matches name: ${args["list-name"]}`);
      }
    }
    if (!listUuid) {
      throw new Error('Missing --list <uuid> or --list-name "Name".');
    }
    const listItems = await bring.getItems(listUuid);
    const purchase = listItems.purchase || [];
    const markers = new Set();
    for (const item of purchase) {
      const spec = String(item.specification || "");
      if (spec.startsWith(RECIPE_PREFIX)) {
        const recipeName = spec.slice(RECIPE_PREFIX.length).trim();
        if (recipeName) {
          markers.add(recipeName);
        }
      }
    }
    console.log(JSON.stringify({ listUuid, recipeMarkers: [...markers].sort() }, null, 2));
    return;
  }

  // --add-recipe: add items tagged with a recipe marker
  if (args["add-recipe"]) {
    const recipeName = String(args["add-recipe"]).trim();
    if (!recipeName) {
      throw new Error("--add-recipe requires a non-empty recipe name.");
    }
    const recipeItemsRaw = args["recipe-items"] || "";
    if (!recipeItemsRaw) {
      throw new Error('--add-recipe requires --recipe-items "item1,item2".');
    }
    let listUuid = args.list;
    if (!listUuid && args["list-name"]) {
      const lists = await bring.loadLists();
      const name = String(args["list-name"]).toLowerCase();
      const matches = (lists.lists || []).filter(
        (l) => String(l.name || "").toLowerCase() === name,
      );
      if (matches.length === 1) {
        listUuid = matches[0].listUuid;
      } else if (matches.length > 1) {
        throw new Error(`Multiple lists match name: ${args["list-name"]}`);
      } else {
        throw new Error(`No list matches name: ${args["list-name"]}`);
      }
    }
    if (!listUuid) {
      throw new Error('Missing --list <uuid> or --list-name "Name".');
    }
    const spec = `${RECIPE_PREFIX}${recipeName}`;
    const items = recipeItemsRaw
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean);
    if (items.length === 0) {
      throw new Error("No items found in --recipe-items.");
    }
    const results = [];
    for (const item of items) {
      const res = await bring.saveItem(listUuid, item, spec);
      results.push({ item, spec, result: res });
    }
    console.log(JSON.stringify({ listUuid, recipe: recipeName, added: results }, null, 2));
    return;
  }

  // --add-recipe-url: parse a recipe URL and add all ingredients via batch
  if (args["add-recipe-url"]) {
    const recipeUrl = String(args["add-recipe-url"]).trim();
    if (!recipeUrl) {
      throw new Error("--add-recipe-url requires a URL.");
    }
    let listUuid = args.list;
    if (!listUuid && args["list-name"]) {
      const lists = await bring.loadLists();
      const name = String(args["list-name"]).toLowerCase();
      const matches = (lists.lists || []).filter(
        (l) => String(l.name || "").toLowerCase() === name,
      );
      if (matches.length === 1) {
        listUuid = matches[0].listUuid;
      } else if (matches.length > 1) {
        throw new Error(`Multiple lists match name: ${args["list-name"]}`);
      } else {
        throw new Error(`No list matches name: ${args["list-name"]}`);
      }
    }
    if (!listUuid) {
      throw new Error('Missing --list <uuid> or --list-name "Name".');
    }

    // Parse recipe from URL
    const template = await bring.parseRecipe(recipeUrl);
    const recipeName = template.name || template.title || "Rezept";

    // Convert BringTemplate items to Recipe format
    const recipeItems = Array.isArray(template.items)
      ? template.items
          .map((i) => ({
            name: String(i.itemId || i.name || "").trim(),
            amount: String(i.spec || i.amount || "").trim(),
          }))
          .filter((i) => i.name)
      : [];

    if (recipeItems.length === 0) {
      throw new Error(`No ingredients found in recipe: ${recipeName}`);
    }

    const recipe = { name: recipeName, items: recipeItems };
    const result = await bring.addRecipeToList(listUuid, recipe);

    console.log(
      JSON.stringify(
        {
          listUuid,
          recipe: recipeName,
          sourceUrl: recipeUrl,
          itemCount: result.added.length,
          marker: result.marker || null,
          added: result.added,
        },
        null,
        2,
      ),
    );
    return;
  }

  const contentUrlRaw =
    args["content-url"] || args["content-urls"] || args["from-content-url"] || "";
  const itemsRaw = args.add || "";
  if (!itemsRaw && !contentUrlRaw) {
    throw new Error('Missing --add "item1,item2" or --content-url "<url>".');
  }

  let listUuid = args.list;
  if (!listUuid && args["list-name"]) {
    const lists = await bring.loadLists();
    const name = String(args["list-name"]).toLowerCase();
    const matches = (lists.lists || []).filter((l) => String(l.name || "").toLowerCase() === name);
    if (matches.length === 1) {
      listUuid = matches[0].listUuid;
    } else if (matches.length > 1) {
      throw new Error(`Multiple lists match name: ${args["list-name"]}`);
    } else {
      throw new Error(`No list matches name: ${args["list-name"]}`);
    }
  }

  if (!listUuid) {
    throw new Error('Missing --list <uuid> or --list-name "Name".');
  }

  if (contentUrlRaw) {
    const urls = contentUrlRaw
      .split(",")
      .map((s) => s.trim())
      .filter(Boolean);
    const allItems = [];
    for (const url of urls) {
      const content = await fetchContent(url, bring.headers);
      const items = extractItemsFromContent(content);
      allItems.push(...items);
    }
    if (allItems.length === 0) {
      throw new Error("No items found in content payload.");
    }
    const results = [];
    for (const item of allItems) {
      const res = await bring.saveItem(listUuid, item.name, item.spec);
      results.push({ item: item.name, spec: item.spec, result: res });
    }
    console.log(JSON.stringify({ listUuid, added: results }, null, 2));
    return;
  }

  const items = itemsRaw
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);
  const results = [];
  for (const item of items) {
    const res = await bring.saveItem(listUuid, item, "");
    results.push({ item, result: res });
  }

  console.log(JSON.stringify({ listUuid, added: results }, null, 2));
}

main().catch((err) => {
  console.error(err.message || err);
  process.exit(1);
});
```

### scripts/package.json

```json
{
  "type": "commonjs",
  "dependencies": {
    "bring-shopping": "^2.0.1"
  }
}
```

