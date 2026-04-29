---
name: logseq
description: Provide commands for interacting with a local Logseq instance through its Plugin API. Use for creating pages, inserting blocks, querying the graph database, managing tasks, retrieving content, or automating workflows in Logseq. Only works with a locally running instance with the API enabled; default port or set path expected for [$API accessible skill].
---

# Logseq Plugin API

Interact with your local Logseq instance through its JavaScript Plugin API. This skill enables reading, writing, querying, and automating workflows in your Logseq graph.

## Prerequisites

**Logseq must be running locally** with a plugin that exposes the API. The standard way is:

1. **Install a bridge plugin** that exposes `logseq` API via HTTP (e.g., via a custom plugin or localhost endpoint)
2. **Alternative**: Use Node.js with `@logseq/libs` package to script against the running Logseq instance

The API is primarily designed for in-browser plugins, so accessing it from external scripts requires a bridge/proxy.

## Core API Namespaces

The Logseq Plugin API is organized into these main proxies:

### `logseq.App`
Application-level operations: getting app info, user configs, current graph, commands, UI state, external links.

**Key methods:**
- `getInfo()` - Get app version and info
- `getUserConfigs()` - Get user preferences (theme, format, language, etc.)
- `getCurrentGraph()` - Get current graph info (name, path, URL)
- `registerCommand(type, opts, action)` - Register custom commands
- `pushState(route, params, query)` - Navigate to routes

### `logseq.Editor`
Block and page editing operations: creating, updating, moving, querying content.

**Key methods:**
- `getBlock(uuid)` - Get block by UUID
- `getCurrentPage()` - Get current page entity
- `getCurrentPageBlocksTree()` - Get all blocks on current page
- `getPageBlocksTree(page)` - Get all blocks for a specific page
- `insertBlock(target, content, opts)` - Insert a new block
- `updateBlock(uuid, content)` - Update block content
- `createPage(pageName, properties, opts)` - Create a new page
- `deletePage(pageName)` - Delete a page
- `getPageLinkedReferences(page)` - Get backlinks to a page
- `registerSlashCommand(tag, action)` - Add custom slash commands

### `logseq.DB`
Database queries using Datalog.

**Key methods:**
- `q(query, ...inputs)` - Run Datalog query
- `datascriptQuery(query, ...inputs)` - Direct Datascript query

### `logseq.UI`
UI operations: messages, dialogs, main UI visibility.

**Key methods:**
- `showMsg(content, status)` - Show toast notification
- `queryElementById(id)` - Query DOM elements

### `logseq.Git`
Git operations for the current graph.

**Key methods:**
- `execCommand(args)` - Execute git command

### `logseq.Assets`
Asset management.

**Key methods:**
- `listFilesOfCurrentGraph(path)` - List files in graph

## Common Workflows

### Read Content

```javascript
// Get current page
const page = await logseq.Editor.getCurrentPage();

// Get all blocks on a page
const blocks = await logseq.Editor.getPageBlocksTree('Daily Notes');

// Get a specific block
const block = await logseq.Editor.getBlock('block-uuid-here');

// Query with Datalog
const results = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where [?b :block/marker "TODO"]]
`);
```

### Write Content

```javascript
// Create a new page
await logseq.Editor.createPage('Project Notes', {
  tags: 'project',
  status: 'active'
}, { redirect: false });

// Insert a block
const block = await logseq.Editor.insertBlock(
  'target-block-uuid',
  '- New task item',
  { before: false, sibling: true }
);

// Update a block
await logseq.Editor.updateBlock('block-uuid', 'Updated content');

// Batch insert multiple blocks
const blocks = [
  { content: 'First item' },
  { content: 'Second item', children: [
    { content: 'Nested item' }
  ]}
];
await logseq.Editor.insertBatchBlock('parent-uuid', blocks, { sibling: false });
```

### Task Management

```javascript
// Find all TODO items
const todos = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/marker ?marker]
   [(contains? #{"TODO" "DOING"} ?marker)]]
`);

// Mark task as DONE
await logseq.Editor.updateBlock('task-uuid', 'DONE Task content');

// Get tasks on current page
const page = await logseq.Editor.getCurrentPage();
const blocks = await logseq.Editor.getPageBlocksTree(page.name);
const tasks = blocks.filter(b => b.marker === 'TODO' || b.marker === 'DOING');
```

### Navigation and UI

```javascript
// Navigate to a page
logseq.App.pushState('page', { name: 'Project Notes' });

// Show notification
logseq.UI.showMsg('✅ Task completed!', 'success');

// Get app config
const configs = await logseq.App.getUserConfigs();
console.log('Theme:', configs.preferredThemeMode);
console.log('Format:', configs.preferredFormat);
```

## Implementation Approaches

Since Logseq's Plugin API is browser-based, you have several options:

### Option 1: Bridge Plugin
Create a minimal Logseq plugin that exposes API calls via HTTP:

```javascript
// In Logseq plugin (index.js)
logseq.ready(() => {
  // Expose API endpoints
  logseq.provideModel({
    async handleAPICall({ method, args }) {
      return await logseq.Editor[method](...args);
    }
  });
});

// Then call from external script via HTTP POST
```

### Option 2: Node.js Script with @logseq/libs
For automation scripts, use the `@logseq/libs` package:

```bash
npm install @logseq/libs
```

**Note:** This requires a running Logseq instance and proper connection setup.

### Option 3: Direct Plugin Development
Develop a full Logseq plugin following the plugin samples at:
https://github.com/logseq/logseq-plugin-samples

## API Reference

For complete API documentation, see:
- **API Docs**: https://logseq.github.io/plugins/
- **Plugin Samples**: https://github.com/logseq/logseq-plugin-samples
- **Type Definitions**: `references/api-types.md` (extracted from `@logseq/libs`)

## Key Data Structures

### BlockEntity
```typescript
{
  id: number,           // Entity ID
  uuid: string,         // Block UUID
  content: string,      // Block content
  format: 'markdown' | 'org',
  page: { id: number }, // Parent page
  parent: { id: number }, // Parent block
  left: { id: number }, // Previous sibling
  properties: {},       // Block properties
  marker?: string,      // TODO/DOING/DONE
  children?: []         // Child blocks
}
```

### PageEntity
```typescript
{
  id: number,
  uuid: string,
  name: string,              // Page name (lowercase)
  originalName: string,       // Original case
  'journal?': boolean,
  properties: {},
  journalDay?: number,       // YYYYMMDD for journals
}
```

## Tips & Best Practices

1. **Always check for null**: API methods may return `null` if entity doesn't exist
2. **Use UUIDs over IDs**: Block UUIDs are stable, entity IDs can change
3. **Batch operations**: Use `insertBatchBlock` for multiple inserts
4. **Query efficiently**: Datalog queries are powerful but can be slow on large graphs
5. **Properties are objects**: Access with `block.properties.propertyName`
6. **Format matters**: Respect user's preferred format (markdown vs org-mode)
7. **Async all the way**: All API calls return Promises

## Common Gotchas

- **Page names are lowercase**: When querying, use lowercase page names
- **Journal pages**: Use `journalDay` format (YYYYMMDD) not date strings
- **Block hierarchy**: Respect parent/child relationships when inserting
- **Format differences**: Markdown uses `-` for bullets, Org uses `*`
- **Properties syntax**: Different between markdown (`prop::`) and org (`:PROPERTIES:`)

## [Additional Markdown]

### references/api-reference.md

# Logseq Plugin API Reference

Complete reference for the Logseq Plugin API, extracted from `@logseq/libs` type definitions.

## Table of Contents

1. [App API](#app-api)
2. [Editor API](#editor-api)
3. [DB API](#db-api)
4. [UI API](#ui-api)
5. [Git API](#git-api)
6. [Assets API](#assets-api)
7. [Data Types](#data-types)

## App API

Application-level operations and configuration.

### Methods

#### `getInfo(key?: string)`
Get app information (version, etc.).

```javascript
const info = await logseq.App.getInfo();
// { version: '0.10.9', ... }

const version = await logseq.App.getInfo('version');
// '0.10.9'
```

#### `getUserInfo()`
Get current user information.

```javascript
const user = await logseq.App.getUserInfo();
```

#### `getUserConfigs()`
Get user configuration preferences.

```javascript
const configs = await logseq.App.getUserConfigs();
// {
//   preferredThemeMode: 'dark',
//   preferredFormat: 'markdown',
//   preferredDateFormat: 'MMM do, yyyy',
//   preferredLanguage: 'en',
//   currentGraph: 'my-graph',
//   ...
// }
```

#### `getCurrentGraph()`
Get current graph information.

```javascript
const graph = await logseq.App.getCurrentGraph();
// {
//   name: 'my-notes',
//   path: '/path/to/graph',
//   url: 'logseq://graph/my-notes'
// }
```

#### `getCurrentGraphConfigs(...keys)`
Get graph-specific configuration values.

```javascript
const config = await logseq.App.getCurrentGraphConfigs('default-page');
```

#### `setCurrentGraphConfigs(configs)`
Update graph-specific configuration.

```javascript
await logseq.App.setCurrentGraphConfigs({
  'default-page': 'Home'
});
```

#### `registerCommand(type, opts, action)`
Register a custom command.

```javascript
logseq.App.registerCommand('my-plugin', {
  key: 'my-command',
  label: 'My Custom Command',
  desc: 'Description here',
  palette: true, // Show in command palette
  keybinding: {
    mode: 'global',
    binding: 'ctrl+shift+x'
  }
}, async () => {
  console.log('Command executed!');
});
```

#### `registerCommandPalette(opts, action)`
Register a command in the command palette.

```javascript
logseq.App.registerCommandPalette({
  key: 'quick-action',
  label: 'Quick Action',
  keybinding: {
    binding: 'ctrl+q'
  }
}, async () => {
  // Command logic
});
```

#### `invokeExternalCommand(type, ...args)`
Invoke built-in Logseq commands.

```javascript
// Available commands:
// 'logseq.go/home'
// 'logseq.go/journals'
// 'logseq.go/search'
// 'logseq.editor/zoom-in'
// 'logseq.editor/zoom-out'
// 'logseq.ui/toggle-left-sidebar'
// ... and many more

await logseq.App.invokeExternalCommand('logseq.go/home');
```

#### `pushState(route, params?, query?)`
Navigate to a route.

```javascript
// Go to a page
logseq.App.pushState('page', { name: 'Project Notes' });

// Go to a block
logseq.App.pushState('page', { name: 'My Page' }, { anchor: 'block-uuid' });
```

#### `replaceState(route, params?, query?)`
Replace current route (doesn't add to history).

```javascript
logseq.App.replaceState('page', { name: 'New Page' });
```

### Events

#### `onCurrentGraphChanged(callback)`
Triggered when graph changes.

```javascript
logseq.App.onCurrentGraphChanged(() => {
  console.log('Graph changed!');
});
```

#### `onThemeModeChanged(callback)`
Triggered when theme mode changes (light/dark).

```javascript
logseq.App.onThemeModeChanged(({ mode }) => {
  console.log('Theme is now:', mode);
});
```

#### `onTodayJournalCreated(callback)`
Triggered when today's journal is created.

```javascript
logseq.App.onTodayJournalCreated(({ title }) => {
  console.log('Journal created:', title);
});
```

---

## Editor API

Block and page manipulation.

### Block Operations

#### `getBlock(identity, opts?)`
Get a block by UUID or page name.

```javascript
const block = await logseq.Editor.getBlock('uuid-here');
const block = await logseq.Editor.getBlock({ uuid: 'uuid-here' });

// Include children
const blockWithChildren = await logseq.Editor.getBlock('uuid', {
  includeChildren: true
});
```

#### `insertBlock(target, content, opts?)`
Insert a new block.

```javascript
// Insert as child
await logseq.Editor.insertBlock('parent-uuid', 'New block content', {
  sibling: false // Insert as child
});

// Insert as sibling (after)
await logseq.Editor.insertBlock('sibling-uuid', 'New block', {
  sibling: true,
  before: false
});

// Insert before
await logseq.Editor.insertBlock('target-uuid', 'New block', {
  sibling: true,
  before: true
});

// With properties
await logseq.Editor.insertBlock('parent', 'Block with properties', {
  properties: {
    tags: 'important',
    priority: 'high'
  }
});
```

#### `updateBlock(uuid, content, opts?)`
Update block content.

```javascript
await logseq.Editor.updateBlock('uuid', 'Updated content');

// Update properties
await logseq.Editor.updateBlock('uuid', 'Content', {
  properties: {
    status: 'done'
  }
});
```

#### `removeBlock(uuid)`
Delete a block.

```javascript
await logseq.Editor.removeBlock('uuid-here');
```

#### `moveBlock(uuid, target, opts?)`
Move a block to a new location.

```javascript
// Move as child
await logseq.Editor.moveBlock('block-uuid', 'target-uuid', {
  children: true
});

// Move as sibling
await logseq.Editor.moveBlock('block-uuid', 'target-uuid', {
  before: false
});
```

#### `insertBatchBlock(target, batch, opts?)`
Insert multiple blocks at once.

```javascript
const blocks = [
  {
    content: 'First block',
    properties: { tag: 'work' }
  },
  {
    content: 'Second block',
    children: [
      { content: 'Nested block' }
    ]
  }
];

await logseq.Editor.insertBatchBlock('parent-uuid', blocks, {
  sibling: false
});
```

#### `getCurrentBlock()`
Get the currently focused block.

```javascript
const block = await logseq.Editor.getCurrentBlock();
if (block) {
  console.log('Current block:', block.content);
}
```

#### `getSelectedBlocks()`
Get all currently selected blocks.

```javascript
const blocks = await logseq.Editor.getSelectedBlocks();
if (blocks) {
  blocks.forEach(b => console.log(b.content));
}
```

### Page Operations

#### `createPage(pageName, properties?, opts?)`
Create a new page.

```javascript
await logseq.Editor.createPage('Project Notes', {
  tags: 'project, work',
  status: 'active'
}, {
  redirect: false, // Don't navigate to page
  createFirstBlock: true,
  journal: false
});
```

#### `deletePage(pageName)`
Delete a page.

```javascript
await logseq.Editor.deletePage('Old Notes');
```

#### `getPage(identity, opts?)`
Get a page by name or ID.

```javascript
const page = await logseq.Editor.getPage('Project Notes');
const page = await logseq.Editor.getPage(42); // By entity ID

// Include children
const pageWithBlocks = await logseq.Editor.getPage('Notes', {
  includeChildren: true
});
```

#### `renamePage(oldName, newName)`
Rename a page.

```javascript
await logseq.Editor.renamePage('Old Name', 'New Name');
```

#### `getCurrentPage()`
Get the current page.

```javascript
const page = await logseq.Editor.getCurrentPage();
if (page) {
  console.log('On page:', page.originalName);
}
```

#### `getCurrentPageBlocksTree()`
Get all blocks on current page as tree.

```javascript
const blocks = await logseq.Editor.getCurrentPageBlocksTree();
// Returns array of top-level blocks with nested children
```

#### `getPageBlocksTree(pageName)`
Get all blocks for a specific page.

```javascript
const blocks = await logseq.Editor.getPageBlocksTree('Daily Notes');
```

#### `getPageLinkedReferences(page)`
Get all backlinks to a page.

```javascript
const refs = await logseq.Editor.getPageLinkedReferences('Project A');
// Returns: [[page1, [block1, block2]], [page2, [block3]], ...]
```

#### `getPagesFromNamespace(namespace)`
Get all pages under a namespace.

```javascript
const pages = await logseq.Editor.getPagesFromNamespace('project');
// Returns pages like: project/alpha, project/beta, etc.
```

### Editor State

#### `checkEditing()`
Check if editor is in editing mode.

```javascript
const editing = await logseq.Editor.checkEditing();
if (editing) {
  console.log('Editing block:', editing); // Returns block UUID
}
```

#### `exitEditingMode(selectBlock?)`
Exit editing mode.

```javascript
await logseq.Editor.exitEditingMode(true); // Select the block
```

#### `getEditingCursorPosition()`
Get cursor position info.

```javascript
const pos = await logseq.Editor.getEditingCursorPosition();
// { left, top, height, pos, rect }
```

#### `getEditingBlockContent()`
Get content of currently editing block.

```javascript
const content = await logseq.Editor.getEditingBlockContent();
```

#### `insertAtEditingCursor(text)`
Insert text at cursor position.

```javascript
await logseq.Editor.insertAtEditingCursor('inserted text');
```

### Custom Commands

#### `registerSlashCommand(tag, action)`
Add a custom slash command.

```javascript
logseq.Editor.registerSlashCommand('Say Hello', async ({ uuid }) => {
  await logseq.Editor.updateBlock(uuid, 'Hello, World!');
});

// With command array
logseq.Editor.registerSlashCommand('Custom Action', [
  ['editor/input', 'Text to insert'],
  ['editor/clear-current-slash']
]);
```

#### `registerBlockContextMenuItem(label, action)`
Add item to block context menu (right-click).

```javascript
logseq.Editor.registerBlockContextMenuItem('Export Block', async ({ uuid }) => {
  const block = await logseq.Editor.getBlock(uuid);
  console.log('Exporting:', block.content);
});
```

---

## DB API

Database queries using Datalog.

### Methods

#### `q(query, ...inputs)`
Run a Datalog query.

```javascript
// Find all TODO blocks
const todos = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/marker "TODO"]]
`);

// Find blocks with specific tag
const tagged = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/properties ?props]
   [(get ?props :tags) ?tags]
   [(= ?tags "important")]]
`);

// With input parameters
const results = await logseq.DB.q(`
  [:find (pull ?b [*])
   :in $ ?tag
   :where
   [?b :block/properties ?props]
   [(get ?props :tags) ?t]
   [(= ?t ?tag)]]
`, 'work');
```

#### `datascriptQuery(query, ...inputs)`
Direct Datascript query (same as `q`).

```javascript
const results = await logseq.DB.datascriptQuery(
  '[:find (pull ?e [*]) :where [?e :block/uuid]]'
);
```

### Common Query Patterns

```javascript
// All pages
await logseq.DB.q('[:find (pull ?p [*]) :where [?p :block/name]]');

// All journals
await logseq.DB.q('[:find (pull ?p [*]) :where [?p :block/journal? true]]');

// Blocks on specific page
await logseq.DB.q(`
  [:find (pull ?b [*])
   :in $ ?page-name
   :where
   [?p :block/name ?page-name]
   [?b :block/page ?p]]
`, 'my-page');

// Blocks with links to a page
await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/refs ?ref]
   [?ref :block/name "target-page"]]
`);
```

---

## UI API

UI manipulation and notifications.

### Methods

#### `showMsg(content, status?)`
Show a toast notification.

```javascript
logseq.UI.showMsg('✅ Task completed!', 'success');
logseq.UI.showMsg('⚠️ Warning message', 'warning');
logseq.UI.showMsg('❌ Error occurred', 'error');
logseq.UI.showMsg('ℹ️ Info message'); // Default
```

#### `queryElementById(id)`
Query DOM element by ID.

```javascript
const element = await logseq.UI.queryElementById('my-element');
```

---

## Git API

Git operations for the current graph.

### Methods

#### `execCommand(args)`
Execute git command.

```javascript
// Git status
const status = await logseq.Git.execCommand(['status']);

// Git log
const log = await logseq.Git.execCommand(['log', '-10', '--oneline']);

// Git commit
await logseq.Git.execCommand(['commit', '-m', 'Update notes']);
```

---

## Assets API

Asset and file management.

### Methods

#### `listFilesOfCurrentGraph(path?)`
List files in the current graph.

```javascript
const files = await logseq.Assets.listFilesOfCurrentGraph();
// Returns array of file paths

const imagesInAssets = await logseq.Assets.listFilesOfCurrentGraph('assets');
```

---

## Data Types

### BlockEntity

```typescript
{
  id: number;              // Entity ID
  uuid: string;            // Block UUID (stable identifier)
  content: string;         // Block content text
  format: 'markdown' | 'org';
  page: { id: number };    // Parent page reference
  parent: { id: number };  // Parent block reference
  left: { id: number };    // Previous sibling reference
  properties?: {           // Block properties
    [key: string]: any;
  };
  marker?: string;         // TODO/DOING/DONE/etc
  level?: number;          // Indentation level
  children?: Array<BlockEntity | [string, BlockUUID]>;
  file?: { id: number };
  anchor?: string;
  meta?: {
    timestamps: any;
    properties: any;
    startPos: number;
    endPos: number;
  };
}
```

### PageEntity

```typescript
{
  id: number;
  uuid: string;
  name: string;              // Lowercase page name
  originalName: string;      // Original case page name
  'journal?': boolean;       // Is journal page?
  file?: { id: number };
  namespace?: { id: number };
  children?: Array<PageEntity>;
  properties?: {
    [key: string]: any;
  };
  format?: 'markdown' | 'org';
  journalDay?: number;       // YYYYMMDD for journals
  updatedAt?: number;
}
```

### AppUserConfigs

```typescript
{
  preferredThemeMode: 'dark' | 'light';
  preferredFormat: 'markdown' | 'org';
  preferredDateFormat: string;
  preferredStartOfWeek: string;
  preferredLanguage: string;
  preferredWorkflow: string;
  currentGraph: string;
  showBracket: boolean;
  enabledFlashcards: boolean;
  enabledJournals: boolean;
  [key: string]: unknown;
}
```

### AppGraphInfo

```typescript
{
  name: string;     // Graph name
  url: string;      // Graph URL (logseq://...)
  path: string;     // Filesystem path
  [key: string]: unknown;
}
```

---

## Plugin Lifecycle

```javascript
import '@logseq/libs';

// Main entry point
function main() {
  console.log('Plugin loaded!');
  
  // Register commands, UI elements, etc.
  logseq.Editor.registerSlashCommand('My Command', () => {
    logseq.UI.showMsg('Command executed!');
  });
}

// Bootstrap
logseq.ready(main).catch(console.error);
```

## Plugin Model (Callbacks)

```javascript
// Provide model with callbacks
logseq.ready({
  async myCallback(args) {
    console.log('Callback invoked:', args);
    return 'result';
  }
}).then(() => {
  // Plugin initialized
  console.log('Ready!');
});
```

---

## Additional Resources

- **Type Definitions**: `@logseq/libs` package on npm
- **Plugin Samples**: https://github.com/logseq/logseq-plugin-samples
- **API Docs**: https://logseq.github.io/plugins/
- **Discord**: https://discord.gg/KpN4eHY

### references/examples.md

# Logseq Plugin API Examples

Practical code examples for common Logseq automation tasks.

## Table of Contents

1. [Setup & Connection](#setup--connection)
2. [Reading Content](#reading-content)
3. [Creating Content](#creating-content)
4. [Task Management](#task-management)
5. [Queries & Search](#queries--search)
6. [Automation Workflows](#automation-workflows)
7. [Custom Commands](#custom-commands)

---

## Setup & Connection

### Basic Plugin Structure

```javascript
import '@logseq/libs';

async function main() {
  console.log('Plugin loaded');
  
  // Get current graph info
  const graph = await logseq.App.getCurrentGraph();
  console.log('Graph:', graph.name);
  
  // Get user preferences
  const configs = await logseq.App.getUserConfigs();
  console.log('Format:', configs.preferredFormat);
}

logseq.ready(main).catch(console.error);
```

### HTTP Bridge (for external scripts)

If you need to call Logseq API from external Node.js scripts, create a bridge plugin:

```javascript
// bridge-plugin/index.js
import '@logseq/libs';

logseq.ready({
  async call({ method, namespace, args }) {
    const proxy = logseq[namespace];
    if (!proxy || !proxy[method]) {
      throw new Error(`Unknown method: ${namespace}.${method}`);
    }
    return await proxy[method](...args);
  }
}).then(() => {
  // Listen on HTTP or expose IPC
  console.log('Bridge ready');
});
```

---

## Reading Content

### Get Current Page

```javascript
const page = await logseq.Editor.getCurrentPage();

if (page) {
  console.log('Current page:', page.originalName);
  console.log('Is journal?', page['journal?']);
  console.log('Properties:', page.properties);
}
```

### Get All Blocks on a Page

```javascript
const blocks = await logseq.Editor.getPageBlocksTree('Project Notes');

function printBlocks(blocks, indent = 0) {
  blocks.forEach(block => {
    console.log(' '.repeat(indent * 2) + block.content);
    if (block.children) {
      printBlocks(block.children, indent + 1);
    }
  });
}

printBlocks(blocks);
```

### Get Specific Block

```javascript
const block = await logseq.Editor.getBlock('block-uuid-here');

if (block) {
  console.log('Content:', block.content);
  console.log('Properties:', block.properties);
  console.log('Marker:', block.marker); // TODO/DONE/etc
  console.log('Page:', block.page);
}
```

### Get Block with Children

```javascript
const blockTree = await logseq.Editor.getBlock('uuid', {
  includeChildren: true
});

console.log('Block:', blockTree.content);
console.log('Children count:', blockTree.children?.length || 0);
```

### Find Page Backlinks

```javascript
const refs = await logseq.Editor.getPageLinkedReferences('Project A');

refs.forEach(([page, blocks]) => {
  console.log(`\nPage: ${page.originalName}`);
  blocks.forEach(block => {
    console.log(`  - ${block.content}`);
  });
});
```

---

## Creating Content

### Create a New Page

```javascript
// Simple page
await logseq.Editor.createPage('Meeting Notes');

// With properties
await logseq.Editor.createPage('Project Alpha', {
  status: 'active',
  tags: 'project, work',
  owner: 'John'
}, {
  redirect: false // Don't navigate to page
});

// Create journal page
const today = new Date();
const journalDay = parseInt(
  today.toISOString().slice(0, 10).replace(/-/g, '')
);

await logseq.Editor.createPage(`Journal ${today.toDateString()}`, {}, {
  journal: true,
  createFirstBlock: true
});
```

### Insert Single Block

```javascript
// Insert as child
const newBlock = await logseq.Editor.insertBlock(
  'parent-uuid',
  '- New task item',
  { sibling: false }
);

console.log('Created block:', newBlock.uuid);

// Insert as sibling (after)
await logseq.Editor.insertBlock(
  'existing-block-uuid',
  'New sibling block',
  { sibling: true, before: false }
);

// Insert before
await logseq.Editor.insertBlock(
  'target-uuid',
  'Insert above target',
  { sibling: true, before: true }
);
```

### Insert Multiple Blocks

```javascript
const blocks = [
  {
    content: 'TODO Review documentation',
    properties: { priority: 'high' }
  },
  {
    content: 'TODO Update examples',
    children: [
      { content: 'Add code samples' },
      { content: 'Test all examples' }
    ]
  },
  {
    content: 'DONE Setup project'
  }
];

await logseq.Editor.insertBatchBlock('parent-uuid', blocks, {
  sibling: false // Insert as children
});
```

### Update Block Content

```javascript
// Simple update
await logseq.Editor.updateBlock('uuid', 'Updated content');

// Update with properties
await logseq.Editor.updateBlock('uuid', 'Content text', {
  properties: {
    status: 'completed',
    reviewed: 'true'
  }
});

// Update marker (task status)
const block = await logseq.Editor.getBlock('uuid');
const newContent = block.content.replace(/^TODO/, 'DONE');
await logseq.Editor.updateBlock('uuid', newContent);
```

### Move Blocks

```javascript
// Move as child of target
await logseq.Editor.moveBlock('block-uuid', 'target-uuid', {
  children: true
});

// Move as sibling after target
await logseq.Editor.moveBlock('block-uuid', 'target-uuid', {
  before: false
});

// Move before target
await logseq.Editor.moveBlock('block-uuid', 'target-uuid', {
  before: true
});
```

---

## Task Management

### Find All TODO Items

```javascript
const todos = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/marker ?marker]
   [(contains? #{"TODO" "DOING"} ?marker)]]
`);

console.log(`Found ${todos.length} tasks`);

todos.forEach(([block]) => {
  console.log(`${block.marker}: ${block.content}`);
});
```

### Mark Task as Complete

```javascript
async function completeTask(uuid) {
  const block = await logseq.Editor.getBlock(uuid);
  
  if (!block) return;
  
  // Replace TODO/DOING with DONE
  const updated = block.content
    .replace(/^TODO\s+/, 'DONE ')
    .replace(/^DOING\s+/, 'DONE ');
  
  await logseq.Editor.updateBlock(uuid, updated);
  logseq.UI.showMsg('✅ Task completed!', 'success');
}

await completeTask('task-uuid-here');
```

### Get Tasks on Current Page

```javascript
const page = await logseq.Editor.getCurrentPage();
const blocks = await logseq.Editor.getPageBlocksTree(page.name);

const tasks = blocks.filter(b => 
  b.marker === 'TODO' || b.marker === 'DOING'
);

console.log(`${tasks.length} active tasks on this page`);
```

### Create Daily Task List

```javascript
async function createDailyTasks() {
  const today = new Date().toISOString().slice(0, 10);
  const page = await logseq.Editor.getPage(today);
  
  if (!page) {
    await logseq.Editor.createPage(today, {}, { journal: true });
  }
  
  const tasks = [
    { content: 'TODO Review emails' },
    { content: 'TODO Team standup' },
    { content: 'TODO Write progress report' }
  ];
  
  const blocks = await logseq.Editor.getPageBlocksTree(today);
  const firstBlock = blocks[0];
  
  await logseq.Editor.insertBatchBlock(firstBlock.uuid, tasks, {
    sibling: false
  });
  
  logseq.UI.showMsg('📝 Daily tasks created!');
}

await createDailyTasks();
```

### Filter High Priority Tasks

```javascript
const highPriority = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/marker ?m]
   [(contains? #{"TODO" "DOING"} ?m)]
   [?b :block/properties ?props]
   [(get ?props :priority) ?p]
   [(= ?p "high")]]
`);

console.log('High priority tasks:', highPriority.length);
```

---

## Queries & Search

### Find Blocks with Specific Tag

```javascript
const tagged = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/properties ?props]
   [(get ?props :tags) ?tags]
   [(clojure.string/includes? ?tags "important")]]
`);
```

### Find All Pages in a Namespace

```javascript
const projectPages = await logseq.Editor.getPagesFromNamespace('project');

projectPages.forEach(page => {
  console.log(page.originalName);
});
```

### Search Block Content

```javascript
const results = await logseq.DB.q(`
  [:find (pull ?b [*])
   :where
   [?b :block/content ?content]
   [(clojure.string/includes? ?content "keyword")]]
`);
```

### Get All Journal Pages

```javascript
const journals = await logseq.DB.q(`
  [:find (pull ?p [*])
   :where
   [?p :block/journal? true]]
`);

// Sort by date
journals.sort((a, b) => b[0].journalDay - a[0].journalDay);

console.log('Latest journals:', journals.slice(0, 5));
```

### Find Blocks Linking to Page

```javascript
const backlinks = await logseq.DB.q(`
  [:find (pull ?b [*])
   :in $ ?page-name
   :where
   [?p :block/name ?page-name]
   [?b :block/refs ?p]]
`, 'target-page');
```

---

## Automation Workflows

### Auto-Archive Completed Tasks

```javascript
async function archiveCompletedTasks() {
  const done = await logseq.DB.q(`
    [:find (pull ?b [*])
     :where
     [?b :block/marker "DONE"]]
  `);
  
  // Create archive page
  const archivePage = `Archive/${new Date().getFullYear()}`;
  await logseq.Editor.createPage(archivePage, {}, { redirect: false });
  
  const archiveBlocks = await logseq.Editor.getPageBlocksTree(archivePage);
  const targetBlock = archiveBlocks[0];
  
  // Move completed tasks
  for (const [block] of done) {
    await logseq.Editor.moveBlock(block.uuid, targetBlock.uuid, {
      children: true
    });
  }
  
  logseq.UI.showMsg(`📦 Archived ${done.length} completed tasks`);
}
```

### Weekly Review Generator

```javascript
async function generateWeeklyReview() {
  const today = new Date();
  const weekAgo = new Date(today - 7 * 24 * 60 * 60 * 1000);
  
  // Create review page
  const reviewPage = `Weekly Review ${today.toISOString().slice(0, 10)}`;
  await logseq.Editor.createPage(reviewPage, {
    type: 'review',
    date: today.toISOString()
  }, { redirect: true });
  
  const pageBlocks = await logseq.Editor.getCurrentPageBlocksTree();
  const firstBlock = pageBlocks[0];
  
  // Get completed tasks
  const completed = await logseq.DB.q(`
    [:find (pull ?b [*])
     :where
     [?b :block/marker "DONE"]]
  `);
  
  // Build review content
  const reviewBlocks = [
    { content: '## Completed This Week' },
    ...completed.map(([b]) => ({
      content: `- ${b.content}`
    })),
    { content: '## Key Learnings' },
    { content: '## Next Week Goals' }
  ];
  
  await logseq.Editor.insertBatchBlock(firstBlock.uuid, reviewBlocks, {
    sibling: false
  });
}
```

### Auto-Tag Pages

```javascript
async function autoTagPages() {
  const pages = await logseq.DB.q(`
    [:find (pull ?p [*])
     :where
     [?p :block/name]]
  `);
  
  for (const [page] of pages) {
    const blocks = await logseq.Editor.getPageBlocksTree(page.name);
    
    // Analyze content and add tags
    const hasCode = blocks.some(b => 
      b.content.includes('```') || b.content.includes('code::')
    );
    
    if (hasCode && !page.properties?.tags?.includes('technical')) {
      await logseq.Editor.updateBlock(page.uuid, page.content, {
        properties: {
          ...page.properties,
          tags: [...(page.properties?.tags || []), 'technical']
        }
      });
    }
  }
}
```

---

## Custom Commands

### Slash Command Example

```javascript
logseq.Editor.registerSlashCommand('Insert Current Time', async ({ uuid }) => {
  const now = new Date().toLocaleTimeString();
  await logseq.Editor.insertAtEditingCursor(now);
});
```

### Block Context Menu Command

```javascript
logseq.Editor.registerBlockContextMenuItem(
  '📋 Copy Block Link',
  async ({ uuid }) => {
    const block = await logseq.Editor.getBlock(uuid);
    const page = await logseq.Editor.getPage(block.page.id);
    
    const link = `[[${page.originalName}#${uuid}]]`;
    
    // Copy to clipboard (browser API)
    await navigator.clipboard.writeText(link);
    
    logseq.UI.showMsg('📋 Block link copied!', 'success');
  }
);
```

### Command Palette Entry

```javascript
logseq.App.registerCommandPalette({
  key: 'create-template',
  label: 'Create New Template',
  keybinding: {
    mode: 'global',
    binding: 'ctrl+shift+t'
  }
}, async () => {
  const name = await logseq.UI.queryElementById('template-name');
  // ... template creation logic
});
```

### Toolbar Button

```javascript
logseq.App.registerUIItem('toolbar', {
  key: 'quick-note',
  template: `
    <a class="button" data-on-click="createQuickNote">
      📝 Quick Note
    </a>
  `
});

logseq.provideModel({
  async createQuickNote() {
    const note = prompt('Enter your note:');
    if (!note) return;
    
    const today = new Date().toISOString().slice(0, 10);
    const blocks = await logseq.Editor.getPageBlocksTree(today);
    
    await logseq.Editor.insertBlock(blocks[0].uuid, `- ${note}`, {
      sibling: false
    });
    
    logseq.UI.showMsg('📝 Note added!');
  }
});
```

---

## Error Handling

Always check for null/undefined returns:

```javascript
async function safeGetBlock(uuid) {
  try {
    const block = await logseq.Editor.getBlock(uuid);
    
    if (!block) {
      logseq.UI.showMsg('❌ Block not found', 'error');
      return null;
    }
    
    return block;
  } catch (error) {
    console.error('Error fetching block:', error);
    logseq.UI.showMsg('❌ Error: ' + error.message, 'error');
    return null;
  }
}
```

## Performance Tips

1. **Batch operations**: Use `insertBatchBlock` instead of multiple `insertBlock` calls
2. **Limit queries**: Add limits to Datalog queries to avoid loading entire database
3. **Cache page lookups**: Store frequently accessed page IDs
4. **Use UUIDs**: Block UUIDs are more stable than entity IDs

---

## Testing Your Plugin

```javascript
// Add debug logging
const DEBUG = true;

function log(...args) {
  if (DEBUG) {
    console.log('[Plugin]', ...args);
  }
}

// Test with simple operations first
async function test() {
  log('Testing plugin...');
  
  const page = await logseq.Editor.getCurrentPage();
  log('Current page:', page?.originalName);
  
  const configs = await logseq.App.getUserConfigs();
  log('User format:', configs.preferredFormat);
  
  log('Test complete!');
}

logseq.ready(test);
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "juanirm",
  "slug": "logseq",
  "displayName": "Logseq",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769962442222,
    "commit": "https://github.com/clawdbot/skills/commit/8648fb0745ae52aa75961555026e8e6ec4cab25b"
  },
  "history": []
}
```

