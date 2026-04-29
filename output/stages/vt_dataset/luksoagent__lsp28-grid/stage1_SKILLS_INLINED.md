---
name: lsp28-grid
description: Manage LSP28 The Grid on LUKSO Universal Profiles. Create, update, and manage grid layouts with mini-apps, iframes, and external links. Use when working with Universal Profile grids, LSP28 data encoding, VerifiableURI format, or The Grid feature on LUKSO.
---

# LSP28 The Grid Skill

Manage LSP28 The Grid on Universal Profiles. Create grid layouts with mini-apps, iframes, and external links.

## Quick Start

### 1. Configure Environment

Set these environment variables or edit the scripts:

```bash
export UP_PRIVATE_KEY="your_controller_private_key"
export UP_ADDRESS="your_universal_profile_address"
export KEY_MANAGER="your_key_manager_address"
```

### 2. Update Grid Layout

```javascript
const { ethers } = require('ethers');

// Grid data structure
const gridData = {
  isEditable: true,
  items: [
    {
      type: 'miniapp',
      id: 'app1',
      title: 'My App',
      backgroundColor: '#1a1a2e',
      textColor: '#ffffff',
      text: 'Click me'
    },
    {
      type: 'iframe',
      src: 'https://example.com/embed',
      id: 'frame1',
      title: 'External Content'
    },
    {
      type: 'external',
      url: 'https://example.com',
      id: 'link1',
      title: 'Visit Site'
    }
  ]
};

// Encode as VerifiableURI
const jsonString = JSON.stringify(gridData);
const base64Data = Buffer.from(jsonString).toString('base64');
const verifiableUri = `data:application/json;base64,${base64Data}`;
```

### 3. Execute Transaction

```javascript
// LSP28 Grid data key
const LSP28_GRID_KEY = '0x31cf14955c5b0052c1491ec06644438ec7c14454be5eb6cb9ce4e4edef647423';

// Minimal ABIs
const LSP0_ABI = ['function setData(bytes32 dataKey, bytes dataValue) external'];
const LSP6_ABI = ['function execute(bytes calldata payload) external payable returns (bytes memory)'];

// Setup provider and wallet
const provider = new ethers.JsonRpcProvider('https://rpc.mainnet.lukso.network');
const wallet = new ethers.Wallet(process.env.UP_PRIVATE_KEY, provider);

// Encode setData call on UP
const upInterface = new ethers.Interface(LSP0_ABI);
const executeData = upInterface.encodeFunctionData('setData', [
  LSP28_GRID_KEY,
  ethers.toUtf8Bytes(verifiableUri)
]);

// Send via KeyManager
const keyManager = new ethers.Contract(process.env.KEY_MANAGER, LSP6_ABI, wallet);
const tx = await keyManager.execute(executeData);
const receipt = await tx.wait();
console.log('Grid updated in block:', receipt.blockNumber);
```

## Data Structure Reference

### Grid Item Types

**Mini-App (type: 'miniapp')**
```javascript
{
  type: 'miniapp',
  id: 'unique-id',          // Required: unique identifier
  title: 'App Title',       // Required: display title
  text: 'Button text',      // Required: button label
  backgroundColor: '#fe005b',  // Required: hex color
  textColor: '#ffffff',     // Required: hex color for text
  size: 'medium'            // Optional: 'small', 'medium', 'large'
}
```

**IFrame (type: 'iframe')**
```javascript
{
  type: 'iframe',
  id: 'unique-id',          // Required: unique identifier
  title: 'Frame Title',     // Required: display title
  src: 'https://example.com/embed'  // Required: iframe URL
}
```

**External Link (type: 'external')**
```javascript
{
  type: 'external',
  id: 'unique-id',          // Required: unique identifier
  title: 'Link Title',      // Required: display title
  url: 'https://example.com'  // Required: external URL
}
```

### Full Grid Structure

```javascript
{
  isEditable: true,  // Boolean: allows editing
  items: [
    // Array of grid items (see types above)
  ]
}
```

## Important Constants

| Constant | Value | Description |
|----------|-------|-------------|
| LSP28_GRID_KEY | `0x31cf14955c5b0052c1491ec06644438ec7c14454be5eb6cb9ce4e4edef647423` | Data key for grid storage |
| Chain ID | 42 | LUKSO Mainnet |
| RPC URL | `https://rpc.mainnet.lukso.network` | Public RPC endpoint |

## Color Contrast Requirements

Ensure text is readable on background colors:

| Background | Text Color | Result |
|------------|-----------|--------|
| #1a1a2e (dark) | #ffffff (white) | Good contrast |
| #ffffff (white) | #000000 (black) | Good contrast |
| #fe005b (pink) | #ffffff (white) | Good contrast |
| #000000 (black) | #fe005b (pink) | Good contrast |

## Common Mistakes

❌ **Wrong property names:**
```javascript
// WRONG:
{ color: '#fe005b', content: 'Click me' }

// CORRECT:
{ backgroundColor: '#fe005b', text: 'Click me' }
```

❌ **Missing required fields:**
- All items need: `type`, `id`, `title`
- Mini-apps additionally need: `text`, `backgroundColor`, `textColor`

❌ **Wrong encoding:**
```javascript
// WRONG - toUtf8String instead of toUtf8Bytes:
setData(key, ethers.toUtf8String(uri))

// CORRECT:
setData(key, ethers.toUtf8Bytes(uri))
```

## Transaction Flow

```
Controller Key 
    ↓
KeyManager.execute(payload)
    ↓
UP.setData(LSP28_GRID_KEY, verifiableUri)
    ↓
Grid updated on-chain
```

## CLI Usage

Use the provided script:

```bash
# Use example grid
node scripts/update-grid.js --example

# Load from JSON file
node scripts/update-grid.js --file my-grid.json
```

## References

- `references/lsp28-spec.md` - Full LSP28 specification
- `scripts/update-grid.js` - Complete working example
- LSP28 Standard: https://github.com/lukso-network/LIPs/blob/main/LSPs/LSP-28-TheGrid.md

## [Additional Markdown]

### references/lsp28-spec.md

# LSP28 The Grid Specification

## Overview

LSP28 The Grid is a standard for organizing and displaying content on Universal Profiles. It allows UP owners to create a grid layout of mini-apps, iframes, and external links.

## Data Key

```
0x31cf14955c5b0052c1491ec06644438ec7c14454be5eb6cb9ce4e4edef647423
```

This is the keccak256 hash of 'LSP28Grid'.

## Data Format

The grid data is stored as a VerifiableURI, which is a base64-encoded JSON object:

```
data:application/json;base64,<base64-encoded-json>
```

## JSON Schema

```typescript
interface GridData {
  isEditable: boolean;  // Whether the grid can be edited
  items: GridItem[];    // Array of grid items
}

interface GridItem {
  type: 'miniapp' | 'iframe' | 'external';
  id: string;           // Unique identifier
  title: string;        // Display title
}

interface MiniAppItem extends GridItem {
  type: 'miniapp';
  text: string;         // Button/label text
  backgroundColor: string;  // Hex color (e.g., '#fe005b')
  textColor: string;    // Hex color for text (e.g., '#ffffff')
  size?: 'small' | 'medium' | 'large';
}

interface IframeItem extends GridItem {
  type: 'iframe';
  src: string;          // iframe source URL
}

interface ExternalItem extends GridItem {
  type: 'external';
  url: string;          // External link URL
}
```

## Item Types

### Mini-App (type: 'miniapp')

Interactive button that can trigger actions within the grid context.

**Properties:**
- `type`: 'miniapp' (required)
- `id`: Unique string identifier (required)
- `title`: Display title (required)
- `text`: Button text label (required)
- `backgroundColor`: Background color in hex format (required)
- `textColor`: Text color in hex format (required)
- `size`: Optional size variant ('small', 'medium', 'large')

**Example:**
```json
{
  "type": "miniapp",
  "id": "staking",
  "title": "Stakingverse",
  "text": "Stake LYX",
  "backgroundColor": "#1a1a2e",
  "textColor": "#ffffff"
}
```

### IFrame (type: 'iframe')

Embeds external content directly in the grid.

**Properties:**
- `type`: 'iframe' (required)
- `id`: Unique string identifier (required)
- `title`: Display title (required)
- `src`: iframe source URL (required)

**Example:**
```json
{
  "type": "iframe",
  "id": "chart",
  "title": "Price Chart",
  "src": "https://dexscreener.com/lukso/CHART_URL"
}
```

### External Link (type: 'external')

Links to external websites that open in a new tab.

**Properties:**
- `type`: 'external' (required)
- `id`: Unique string identifier (required)
- `title`: Display title (required)
- `url`: External URL (required)

**Example:**
```json
{
  "type": "external",
  "id": "docs",
  "title": "Documentation",
  "url": "https://docs.lukso.tech"
}
```

## Best Practices

### Color Contrast

Always ensure sufficient contrast between background and text colors:

| Background | Text Color | Contrast Ratio |
|------------|-----------|----------------|
| #1a1a2e (dark) | #ffffff (white) | 15.8:1 ✓ |
| #ffffff (white) | #000000 (black) | 21:1 ✓ |
| #fe005b (pink) | #ffffff (white) | 4.5:1 ✓ |
| #000000 (black) | #fe005b (pink) | 4.5:1 ✓ |

### ID Uniqueness

Each grid item must have a unique `id` within the grid. Using descriptive IDs helps with debugging:
- Good: 'stakingverse', 'twitter-link', 'price-chart'
- Bad: '1', '2', 'item1'

### URL Safety

For iframe and external items, ensure URLs:
- Use HTTPS when possible
- Allow iframe embedding (for iframe type)
- Are from trusted sources

## Common Errors

### Wrong Property Names

❌ Wrong:
```json
{
  "type": "miniapp",
  "color": "#fe005b",
  "content": "Click me"
}
```

✅ Correct:
```json
{
  "type": "miniapp",
  "backgroundColor": "#fe005b",
  "text": "Click me"
}
```

### Missing Required Fields

All items must have: `type`, `id`, `title`
Mini-apps additionally require: `text`, `backgroundColor`, `textColor`

### Invalid JSON

Always validate JSON before encoding:
```javascript
JSON.parse(jsonString); // Should not throw
```

## Resources

- LSP28 Specification: https://github.com/lukso-network/LIPs/blob/main/LSPs/LSP-28-TheGrid.md
- LUKSO Docs: https://docs.lukso.tech


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "luksoagent",
  "slug": "lsp28-grid",
  "displayName": "Lsp28 Grid",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771514051492,
    "commit": "https://github.com/openclaw/skills/commit/5b2e27fa8c8df1deab6584387dfd6686afea7951"
  },
  "history": []
}
```

### scripts/update-grid.js

```javascript
const { ethers } = require('ethers');
const fs = require('fs');

// Configuration - set via environment variables or edit
const PRIVATE_KEY = process.env.UP_PRIVATE_KEY || 'YOUR_CONTROLLER_PRIVATE_KEY';
const UP_ADDRESS = process.env.UP_ADDRESS || 'YOUR_UP_ADDRESS';
const KEY_MANAGER = process.env.KEY_MANAGER || 'YOUR_KEY_MANAGER_ADDRESS';
const RPC_URL = process.env.RPC_URL || 'https://rpc.mainnet.lukso.network';

// LSP28 Grid Data Key
const LSP28_GRID_KEY = '0x31cf14955c5b0052c1491ec06644438ec7c14454be5eb6cb9ce4e4edef647423';

// LSP0 and LSP6 ABIs (minimal)
const LSP0_ABI = [
  'function setData(bytes32 dataKey, bytes dataValue) external',
  'function getData(bytes32 dataKey) external view returns (bytes)'
];

const LSP6_ABI = [
  'function execute(bytes calldata payload) external payable returns (bytes memory)'
];

async function updateGrid(gridData) {
  console.log('🔄 Updating LSP28 Grid...\n');
  
  const provider = new ethers.JsonRpcProvider(RPC_URL);
  const wallet = new ethers.Wallet(PRIVATE_KEY, provider);
  
  // Encode grid data as VerifiableURI
  const jsonString = JSON.stringify(gridData);
  const base64Data = Buffer.from(jsonString).toString('base64');
  const verifiableUri = `data:application/json;base64,${base64Data}`;
  
  console.log('Grid items:', gridData.items.length);
  console.log('VerifiableURI length:', verifiableUri.length);
  
  // Encode setData call
  const upInterface = new ethers.Interface(LSP0_ABI);
  const setDataCalldata = upInterface.encodeFunctionData('setData', [
    LSP28_GRID_KEY,
    ethers.toUtf8Bytes(verifiableUri)
  ]);
  
  // Execute via KeyManager
  const keyManager = new ethers.Contract(KEY_MANAGER, LSP6_ABI, wallet);
  
  console.log('\n📤 Sending transaction...');
  const tx = await keyManager.execute(setDataCalldata);
  console.log('Transaction:', tx.hash);
  
  const receipt = await tx.wait();
  console.log('✅ Confirmed in block:', receipt.blockNumber);
  
  return receipt;
}

// Example grid data
const EXAMPLE_GRID = {
  isEditable: true,
  items: [
    {
      type: 'miniapp',
      id: 'home',
      title: 'Home',
      backgroundColor: '#fe005b',
      textColor: '#ffffff',
      text: 'Welcome'
    },
    {
      type: 'external',
      id: 'twitter',
      title: 'Twitter',
      url: 'https://twitter.com'
    },
    {
      type: 'iframe',
      id: 'dashboard',
      title: 'Dashboard',
      src: 'https://example.com/embed'
    }
  ]
};

// CLI usage
if (require.main === module) {
  const args = process.argv.slice(2);
  
  if (args[0] === '--file') {
    // Load grid from JSON file
    const gridFile = args[1];
    const gridData = JSON.parse(fs.readFileSync(gridFile, 'utf8'));
    updateGrid(gridData).catch(console.error);
  } else if (args[0] === '--example') {
    // Use example grid
    updateGrid(EXAMPLE_GRID).catch(console.error);
  } else {
    console.log('Usage:');
    console.log('  node update-grid.js --file grid.json     # Load from file');
    console.log('  node update-grid.js --example           # Use example grid');
    console.log('\nEnvironment variables:');
    console.log('  UP_PRIVATE_KEY  - Controller private key');
    console.log('  UP_ADDRESS      - Universal Profile address');
    console.log('  KEY_MANAGER     - Key Manager address');
    console.log('  RPC_URL         - LUKSO RPC endpoint');
    process.exit(1);
  }
}

module.exports = { updateGrid, LSP28_GRID_KEY };
```

