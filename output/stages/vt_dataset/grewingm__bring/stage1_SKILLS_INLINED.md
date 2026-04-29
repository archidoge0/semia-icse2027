---
name: bring
description: Manage Bring! shopping lists - view, add, and remove grocery items from shared shopping lists. Use when the user wants to interact with their Bring! shopping list app, add groceries, check what's on the list, or remove items after shopping.
---

# Bring Shopping List Integration

Interact with Bring! shopping lists to manage groceries and shopping items.

## Prerequisites

The `bring-shopping` npm package must be installed:

```bash
npm install -g bring-shopping
```

## Initial Setup

Before first use, configure Bring credentials:

```bash
./bring configure <email> <password>
```

Credentials are stored in `~/.openclaw/bring/config.json`.

## Common Operations

### List All Shopping Lists

Get all available shopping lists with their UUIDs:

```bash
./bring lists
```

Output includes list names, UUIDs, and themes.

### Find a List by Name

Search for a list by partial name match:

```bash
./bring findlist "Home"
./bring findlist "Groceries"
```

Returns matching lists with their UUIDs.

### View List Items

Show all items in a shopping list:

```bash
./bring items <listUuid>
```

Or use the default list (if set):

```bash
./bring items
```

Returns items to purchase and recently purchased items.

### Add Items

Add an item to a shopping list:

```bash
./bring add <listUuid> "<item-name>" "<optional-note>"
```

Examples:
```bash
./bring add abc-123 "Latte" "2 litri"
./bring add abc-123 "Pane"
```

**Tip:** Use item names that match what you already use in the Bring app to ensure icons appear.

### Remove Items

Remove an item from a shopping list (moves to recent list):

```bash
./bring remove <listUuid> "<item-name>"
```

### Set Default List

Set a default list UUID to avoid passing it each time:

```bash
./bring setdefault <listUuid>
```

After setting default, you can use `./bring items` without specifying listUuid.

### Manage List Languages

Set the language for a list (for reference):

```bash
./bring setlang <listUuid> it-IT
./bring setlang <listUuid> es-ES
./bring setlang <listUuid> en-US
```

Get the configured language:

```bash
./bring getlang <listUuid>
```

Supported locales: `en-US`, `it-IT`, `es-ES`, `de-DE`, `fr-FR`

## Workflow Examples

### Adding to a Named List

When user says "Add milk to the Home list":

1. Find the list:
   ```bash
   ./bring findlist "Home"
   ```

2. Check what language/names are used in that list:
   ```bash
   ./bring items <listUuid>
   ```

3. Add using the appropriate name (match existing items):
   ```bash
   ./bring add <listUuid> "Latte"  # If list uses Italian
   # or
   ./bring add <listUuid> "Milk"   # If list uses English
   ```

### Checking What's Needed

When user asks "What's on my shopping list?":

```bash
./bring items <listUuid>
```

Or if default is set:

```bash
./bring items
```

Parse and present items in a readable format.

### Marking Items as Purchased

When user says "Remove milk from the list":

```bash
./bring remove <listUuid> "Latte"
```

## Multilingual Families

For families using multiple languages:

1. **Check existing items** in each list to see what language is used
2. **Use consistent naming** - match the names already in the list
3. **Set list language** with `setlang` for reference
4. **Learn from context** - if a list has "Latte", "Pane", "Uova", it's Italian

The Bring app automatically shows icons when item names match its catalog. To ensure icons appear, use names that match what the Bring app recognizes for that language.

## Technical Details

- The `bring` wrapper script sets NODE_PATH for the npm package
- Configuration stored in `~/.openclaw/bring/config.json`
- Session authenticated via email/password
- Lists can be shared among family members
- Changes sync in real-time across all devices

## Notes

- Item names are case-sensitive
- The "remove" command moves items to "recent" list (not permanent deletion)
- Multiple family members can share lists
- Each list can use different language conventions
- Match item names to what's already in your lists for best icon support

## [Additional Markdown]

### references/api.md

# Bring API Reference

This document provides detailed API information for the Bring shopping list integration.

## bring-shopping NPM Package

The skill uses the `bring-shopping` npm package (https://github.com/foxriver76/node-bring-api), a zero-dependency TypeScript library for Bring! API access.

## Core Methods

### Authentication

```javascript
const bring = new BringApi({ mail: 'email@example.com', password: 'password' });
await bring.login();  // Returns bearer token and user info
```

After login, `bring.name` contains the user's name and `bring.uuid` contains their user UUID.

### List Management

#### loadLists()
Get all shopping lists:

```javascript
const lists = await bring.loadLists();
```

Returns array of list objects:
```json
[
  {
    "listUuid": "9b3ba561-02ad-4744-a737-c43k7e5b93ec",
    "name": "Groceries",
    "theme": "blueFresh",
    "users": [...]
  }
]
```

#### getAllUsersFromList(listUuid)
Get members of a specific list:

```javascript
const users = await bring.getAllUsersFromList(listUuid);
```

### Item Management

#### getItems(listUuid)
Get all items in a shopping list:

```javascript
const items = await bring.getItems(listUuid);
```

Returns:
```json
{
  "uuid": "list-uuid",
  "status": "SHARED",
  "purchase": ["Milk", "Bread"],
  "recently": ["Eggs"]
}
```

- `purchase`: Items to buy
- `recently`: Recently purchased items

#### getItemsDetails(listUuid)
Get detailed item information including notes:

```javascript
const details = await bring.getItemsDetails(listUuid);
```

Returns detailed item objects with specifications and metadata.

#### saveItem(listUuid, itemName, specification)
Add or update an item:

```javascript
await bring.saveItem(listUuid, "Milk", "2 liters");
await bring.saveItem(listUuid, "Apples", "");  // No note
```

Parameters:
- `listUuid`: List UUID
- `itemName`: Item name (string)
- `specification`: Optional note/specification (string, can be empty)

#### moveToRecentList(listUuid, itemName)
Remove item from purchase list (move to recently purchased):

```javascript
await bring.moveToRecentList(listUuid, "Milk");
```

This is equivalent to "marking as purchased" in the app.

### Translations & Catalog

#### loadTranslations(locale)
Get localized item names:

```javascript
const translations = await bring.loadTranslations('en-US');
// Also supports: 'de-DE', 'fr-FR', 'it-IT', 'es-ES', etc.
```

#### getCatalog(locale)
Get the full catalog of available items with images:

```javascript
const catalog = await bring.getCatalog('en-US');
```

### Invitations

#### getPendingInvitations()
Get pending list invitations:

```javascript
const invitations = await bring.getPendingInvitations();
```

## Item Images

The package also supports associating images with items:

```javascript
// Link image to item
await bring.linkItemImage(listUuid, itemName, imageUrl);

// Remove image
await bring.removeItemImage(listUuid, itemName);
```

## Error Handling

All methods throw proper Error objects (not strings) on failure. Common errors:
- Authentication failure (wrong email/password)
- List not found (invalid listUuid)
- Network errors
- Invalid item names

## Rate Limiting

Bring API has rate limiting. Best practices:
- Cache list UUIDs when possible
- Batch operations when adding multiple items
- Don't poll for changes continuously (use push updates in production)

## Technical Notes

- Requires Node.js 18 or above (uses native fetch)
- Zero external dependencies
- Fully typed with TypeScript
- Async/await based API
- Bearer token automatically refreshed on expiry


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "grewingm",
  "slug": "bring",
  "displayName": "Bring! Shopping Lists",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770272566713,
    "commit": "https://github.com/clawdbot/skills/commit/11e90c0d729aaebc6043f295683b667607683a31"
  },
  "history": []
}
```

### scripts/bring-cli.js

```javascript
#!/usr/bin/env node
/**
 * Bring Shopping List CLI
 * Requires: bring-shopping npm package
 * Usage: node bring-cli.js <command> [args]
 */

const BringApi = require('bring-shopping');
const fs = require('fs');
const path = require('path');
const os = require('os');

const CONFIG_DIR = path.join(os.homedir(), '.openclaw', 'bring');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

// Ensure config directory exists
if (!fs.existsSync(CONFIG_DIR)) {
  fs.mkdirSync(CONFIG_DIR, { recursive: true });
}

// Load or create config
function loadConfig() {
  if (fs.existsSync(CONFIG_FILE)) {
    return JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));
  }
  return { email: null, password: null, defaultListUuid: null };
}

function saveConfig(config) {
  fs.writeFileSync(CONFIG_FILE, JSON.stringify(config, null, 2));
}

// Detect list language from existing items
async function detectListLanguage(bring, listUuid) {
  try {
    const items = await bring.getItems(listUuid);
    const allItems = [...(items.purchase || []), ...(items.recently || [])];
    
    if (allItems.length === 0) {
      return null; // No items to detect from
    }

    // Try each locale to see which has most matches
    const locales = ['it-IT', 'es-ES', 'en-US', 'de-DE', 'fr-FR'];
    let bestMatch = { locale: 'en-US', score: 0 };

    for (const locale of locales) {
      const catalog = await bring.getCatalog(locale);
      const catalogNames = new Set(catalog.map(item => item.name.toLowerCase()));
      
      let score = 0;
      for (const item of allItems) {
        if (catalogNames.has(item.toLowerCase())) {
          score++;
        }
      }

      if (score > bestMatch.score) {
        bestMatch = { locale, score };
      }
    }

    return bestMatch.score > 0 ? bestMatch.locale : null;
  } catch (e) {
    return null;
  }
}

async function main() {
  const command = process.argv[2];
  const args = process.argv.slice(3);

  if (!command) {
    console.error('Usage: node bring-cli.js <command> [args]');
    console.error('\nCommands:');
    console.error('  configure <email> <password>           - Set up Bring credentials');
    console.error('  lists                                  - Show all shopping lists');
    console.error('  findlist <name>                        - Find list by name (partial match)');
    console.error('  items [listUuid]                       - Show items in a list');
    console.error('  add <listUuid> <item> [note]           - Add item to list (custom name)');
    console.error('  smartadd <listUuid> <item> [locale] [note] - Add with icon support (locale-aware)');
    console.error('  remove <listUuid> <item>               - Remove item from list');
    console.error('  details [listUuid]                     - Show item details');
    console.error('  catalog [locale]                       - Get item catalog (default: en-US)');
    console.error('  translations [locale]                  - Get translations (default: en-US)');
    console.error('  setdefault <listUuid>                  - Set default list');
    console.error('  detectlang <listUuid>                  - Auto-detect list language');
    console.error('  setlang <listUuid> <locale>            - Manually set list language');
    console.error('  getlang <listUuid>                     - Get list language (cached or detected)');
    console.error('\nSupported locales: en-US, it-IT, es-ES, de-DE, fr-FR');
    process.exit(1);
  }

  const config = loadConfig();

  // Handle configure command without requiring login
  if (command === 'configure') {
    if (args.length < 2) {
      console.error('Usage: configure <email> <password>');
      process.exit(1);
    }
    config.email = args[0];
    config.password = args[1];
    saveConfig(config);
    
    // Test login
    try {
      const bring = new BringApi({ mail: config.email, password: config.password });
      await bring.login();
      console.log(`✓ Successfully configured and logged in as ${bring.name}`);
    } catch (e) {
      console.error(`✗ Login failed: ${e.message}`);
      process.exit(1);
    }
    return;
  }

  // All other commands require credentials
  if (!config.email || !config.password) {
    console.error('Error: Not configured. Run: node bring-cli.js configure <email> <password>');
    process.exit(1);
  }

  const bring = new BringApi({ mail: config.email, password: config.password });
  
  try {
    await bring.login();
  } catch (e) {
    console.error(`Login error: ${e.message}`);
    process.exit(1);
  }

  try {
    switch (command) {
      case 'lists': {
        const lists = await bring.loadLists();
        console.log(JSON.stringify(lists, null, 2));
        break;
      }

      case 'findlist': {
        const searchName = args[0];
        if (!searchName) {
          console.error('Usage: findlist <list-name>');
          process.exit(1);
        }
        const lists = await bring.loadLists();
        const matches = lists.filter(list => 
          list.name.toLowerCase().includes(searchName.toLowerCase())
        );
        if (matches.length === 0) {
          console.error(`No lists found matching "${searchName}"`);
          process.exit(1);
        }
        console.log(JSON.stringify(matches, null, 2));
        break;
      }

      case 'catalog': {
        const locale = args[0] || 'en-US';
        const catalog = await bring.getCatalog(locale);
        console.log(JSON.stringify(catalog, null, 2));
        break;
      }

      case 'translations': {
        const locale = args[0] || 'en-US';
        const translations = await bring.loadTranslations(locale);
        console.log(JSON.stringify(translations, null, 2));
        break;
      }

      case 'smartadd': {
        const listUuid = args[0];
        const searchTerm = args[1];
        const locale = args[2] || 'en-US';
        const specification = args[3] || '';
        
        if (!listUuid || !searchTerm) {
          console.error('Usage: smartadd <listUuid> <search-term> [locale] [note]');
          process.exit(1);
        }

        // Load catalog for the specified locale
        const catalog = await bring.getCatalog(locale);
        
        // Find matching item in catalog (case-insensitive search)
        const searchLower = searchTerm.toLowerCase();
        const match = catalog.find(item => 
          item.name.toLowerCase() === searchLower ||
          item.name.toLowerCase().includes(searchLower)
        );

        if (!match) {
          console.error(`Item "${searchTerm}" not found in ${locale} catalog`);
          console.error('Try using the exact catalog name or use "add" for custom items');
          process.exit(1);
        }

        // Add using the catalog name (ensures icon appears)
        await bring.saveItem(listUuid, match.name, specification);
        console.log(`✓ Added "${match.name}" to list (locale: ${locale})`);
        break;
      }

      case 'items': {
        const listUuid = args[0] || config.defaultListUuid;
        if (!listUuid) {
          console.error('Error: listUuid required or set a default list');
          process.exit(1);
        }
        const items = await bring.getItems(listUuid);
        console.log(JSON.stringify(items, null, 2));
        break;
      }

      case 'add': {
        const listUuid = args[0];
        const itemName = args[1];
        const specification = args[2] || '';
        if (!listUuid || !itemName) {
          console.error('Usage: add <listUuid> <item> [note]');
          process.exit(1);
        }
        await bring.saveItem(listUuid, itemName, specification);
        console.log(`✓ Added "${itemName}" to list`);
        break;
      }

      case 'remove': {
        const listUuid = args[0];
        const itemName = args[1];
        if (!listUuid || !itemName) {
          console.error('Usage: remove <listUuid> <item>');
          process.exit(1);
        }
        await bring.moveToRecentList(listUuid, itemName);
        console.log(`✓ Removed "${itemName}" from list`);
        break;
      }

      case 'details': {
        const listUuid = args[0] || config.defaultListUuid;
        if (!listUuid) {
          console.error('Error: listUuid required or set a default list');
          process.exit(1);
        }
        const details = await bring.getItemsDetails(listUuid);
        console.log(JSON.stringify(details, null, 2));
        break;
      }

      case 'setdefault': {
        const listUuid = args[0];
        if (!listUuid) {
          console.error('Usage: setdefault <listUuid>');
          process.exit(1);
        }
        config.defaultListUuid = listUuid;
        saveConfig(config);
        console.log(`✓ Set default list to ${listUuid}`);
        break;
      }

      case 'detectlang': {
        const listUuid = args[0];
        if (!listUuid) {
          console.error('Usage: detectlang <listUuid>');
          process.exit(1);
        }
        console.log('Detecting list language...');
        const detectedLocale = await detectListLanguage(bring, listUuid);
        if (detectedLocale) {
          console.log(JSON.stringify({ listUuid, locale: detectedLocale }, null, 2));
        } else {
          console.log('Could not detect language (empty list or no matches)');
        }
        break;
      }

      case 'setlang': {
        const listUuid = args[0];
        const locale = args[1];
        if (!listUuid || !locale) {
          console.error('Usage: setlang <listUuid> <locale>');
          process.exit(1);
        }
        if (!config.listLanguages) {
          config.listLanguages = {};
        }
        config.listLanguages[listUuid] = locale;
        saveConfig(config);
        console.log(`✓ Set language for list ${listUuid} to ${locale}`);
        break;
      }

      case 'getlang': {
        const listUuid = args[0];
        if (!listUuid) {
          console.error('Usage: getlang <listUuid>');
          process.exit(1);
        }
        
        // Check cached language
        if (config.listLanguages && config.listLanguages[listUuid]) {
          console.log(JSON.stringify({ 
            listUuid, 
            locale: config.listLanguages[listUuid],
            source: 'cached'
          }, null, 2));
        } else {
          // Auto-detect
          const detectedLocale = await detectListLanguage(bring, listUuid);
          if (detectedLocale) {
            console.log(JSON.stringify({ 
              listUuid, 
              locale: detectedLocale,
              source: 'detected'
            }, null, 2));
          } else {
            console.log('No language set and could not auto-detect');
            process.exit(1);
          }
        }
        break;
      }

      default:
        console.error(`Unknown command: ${command}`);
        process.exit(1);
    }
  } catch (e) {
    console.error(`Error: ${e.message}`);
    process.exit(1);
  }
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
```

