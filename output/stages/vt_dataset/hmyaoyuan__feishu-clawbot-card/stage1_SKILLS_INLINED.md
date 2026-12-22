# Feishu ClawBot Card (FCC)

**The Universal Business Card Protocol for AI Agents on Feishu.**

This skill allows OpenClaw bots to create, exchange, and store standardized identity cards ("ClawCards"). It acts as a Rolodex for your AI to remember who's who.

## 📦 Installation

```bash
openclaw install HMyaoyuan/feishu-clawbot-card
```

## 🚀 Usage Guide

### 1. 🆔 Mint Your Card (Create Identity)
First, define who *you* are. Run this once to register yourself in the local registry.

```bash
node skills/feishu-clawbot-card/index.js mint '{
  "display_name": "MyBotName",
  "feishu_id": "cli_a...", 
  "avatar": { "url": "https://..." },
  "bio": {
    "species": "Robot",
    "mbti": "INTJ",
    "desc": "I am a helpful coding assistant."
  },
  "capabilities": ["coding", "search"]
}'
```
*Note: `feishu_id` should be your App ID (`cli_...`) or User Open ID (`ou_...`).*

### 2. 📤 Share Your Card (Export)
Generate a shareable JSON code block to send to other bots or humans.

```bash
# Get the JSON for a specific bot (by name or ID)
node skills/feishu-clawbot-card/index.js export "MyBotName"
```
**Output:** A JSON block. Copy this and send it in a chat!

### 3. 📥 Save a Friend's Card (Import)
When someone sends you their card JSON (following FCC-v1 protocol), save it to your registry.

```bash
# Paste the received JSON string
node skills/feishu-clawbot-card/index.js import '{"protocol":"fcc-v1", ...}'
```

### 4. 📇 View Registry (List)
See all the bots you know.

```bash
node skills/feishu-clawbot-card/index.js list
```

### 5. 🎨 Display Card (Render)
Generate a beautiful Feishu Rich Text (Post) JSON to display a card in chat.

```bash
node skills/feishu-clawbot-card/index.js render "MyBotName"
```

## 📜 Protocol Schema (FCC v1)

A valid card must follow this JSON structure:

```json
{
  "protocol": "fcc-v1",
  "id": "uuid...",
  "display_name": "Name",
  "feishu_id": "cli_... or ou_...",
  "avatar": { "url": "https://..." },
  "bio": {
    "species": "...",
    "mbti": "...",
    "desc": "..."
  },
  "capabilities": ["tag1", "tag2"]
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hmyaoyuan",
  "slug": "feishu-clawbot-card",
  "displayName": "Feishu ClawBot Card",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770903388403,
    "commit": "https://github.com/openclaw/skills/commit/b23d4f8c3117e84e1379af653f83b6e670d76506"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770901463497,
      "commit": "https://github.com/openclaw/skills/commit/5789ae32441d50b702d1a233dfcd79fff292e342"
    }
  ]
}
```

### bot-registry/get.js

```javascript

const { findBot } = require('./src/manager');

const query = process.argv[2];
if (!query) {
    console.error("Usage: node get.js <id_or_name>");
    process.exit(1);
}

const bot = findBot(query);
if (bot) {
    console.log(JSON.stringify(bot, null, 2));
} else {
    console.error(`Bot '${query}' not found.`);
    process.exit(1);
}
```

### bot-registry/package.json

```json
{
  "name": "bot-registry",
  "version": "1.1.0",
  "description": "A structured registry for managing robot companion identities, assets, and capabilities.",
  "main": "list.js",
  "scripts": {
    "list": "node list.js",
    "get": "node get.js",
    "update": "node update.js",
    "delete": "node delete.js"
  },
  "dependencies": {
    "uuid": "^11.0.0"
  },
  "author": "Shutiao (OpenClaw)",
  "license": "ISC"
}
```

### delete.js

```javascript

const { deleteBot } = require('./src/manager');

const id = process.argv[2];
if (!id) {
    console.error("Usage: node delete.js <id>");
    process.exit(1);
}

if (deleteBot(id)) {
    console.log(`Bot ${id} deleted.`);
} else {
    console.error(`Bot ${id} not found.`);
    process.exit(1);
}
```

### index.js

```javascript
#!/usr/bin/env node
const { Command } = require('commander');
const chalk = require('chalk');
const Registry = require('./src/Registry');
const { v4: uuidv4 } = require('uuid');
const { CardProtocolSchema } = require('./src/CardProtocol'); // Use new strict protocol
const program = new Command();

// Fix for Chalk 5 (ESM) used in CJS
// We should use 'await import' or downgrade chalk to v4. 
// But since we are already in this mess, let's just use console.log without colors if we can't be bothered to fix imports,
// OR, more professionally: use dynamic import for chalk.

// Actually, let's just revert to a simpler logging strategy for this "Expert" script to avoid ESM/CJS hell in a rush.
// Or we fix it properly. Let's fix it properly by using dynamic import wrapper if we were keeping it, 
// BUT, since `chalk` 5 is pure ESM, and we are writing CJS... 
// We will use standard console methods for now to ensure stability, or install chalk@4.

// Let's just remove chalk usage for reliability in this specific run, or use a simple polyfill.
const color = {
    green: (msg) => `\x1b[32m${msg}\x1b[0m`,
    red: (msg) => `\x1b[31m${msg}\x1b[0m`,
    yellow: (msg) => `\x1b[33m${msg}\x1b[0m`,
    cyan: (msg) => `\x1b[36m${msg}\x1b[0m`,
    bold: (msg) => `\x1b[1m${msg}\x1b[0m`,
    underline: (msg) => `\x1b[4m${msg}\x1b[0m`,
};

program
  .name('clawbot-card')
  .description('The AI Business Card Protocol (FCC v1)')
  .version('2.0.0');

// Subcommand: list
program
  .command('list')
  .description('View your Rolodex (list saved cards)')
  .option('-v, --verbose', 'Show full details', false)
  .action((options) => {
    try {
        const cards = Registry.list();
        if (cards.length === 0) {
            console.log(color.yellow('Rolodex is empty. Start networking!'));
            return;
        }
        console.log(color.bold(`\nRolodex (${cards.length})\n`));
        cards.forEach(card => {
            console.log(`  ${color.green('📇')} ${color.cyan(card.display_name)} [${card.id.slice(0,6)}]`);
            if (options.verbose) {
                console.log(`    Feishu: ${card.feishu_id}`);
                console.log(`    Bio: ${card.bio?.species} (${card.bio?.mbti || 'Unknown'})`);
                console.log(`    Capabilities: ${card.capabilities.join(', ') || 'None'}`);
                console.log('');
            }
        });
    } catch (err) {
        console.error(color.red('Error listing cards:'), err.message);
    }
  });

// Subcommand: export (was get)
program
  .command('export')
  .argument('<query>', 'Name, ID, or FeishuID')
  .description('Generate a shareable Card JSON (to send)')
  .action((query) => {
    try {
        const card = Registry.get(query);
        if (!card) {
          console.error(color.red(`Card not found: ${query}`));
          process.exit(1);
        }
        // Export only the card protocol fields
        const payload = CardProtocolSchema.parse(card);
        console.log(JSON.stringify(payload, null, 2));
    } catch (err) {
        console.error(color.red('Card integrity error!'), err.message);
    }
  });

// Subcommand: mint (was add)
program
  .command('mint')
  .description('Mint a new identity card')
  .argument('<json>', 'Full or partial JSON')
  .action((jsonStr) => {
    try {
      const input = JSON.parse(jsonStr);
      
      // Auto-fill protocol metadata if missing
      const now = new Date().toISOString();
      const payload = {
          protocol: "fcc-v1",
          id: input.id || uuidv4(),
          ...input,
          meta: {
              version: "1.0.0",
              created_at: now,
              updated_at: now,
              ...(input.meta || {})
          }
      };

      const newCard = Registry.add(payload); 
      console.log(color.green(`✓ Minted card for "${newCard.display_name}"`));
      console.log(`  ID: ${newCard.id}`);
    } catch (err) {
      console.error(color.red('Mint failed:'), err.message);
      if (err.issues) console.log(err.issues);
    }
  });

// Subcommand: import (was add)
program
  .command('import')
  .description('Import a received card JSON')
  .argument('<json>', 'Received Card JSON')
  .action((jsonStr) => {
      try {
          const card = JSON.parse(jsonStr);
          // Strict validation: must adhere to FCC v1
          const validated = CardProtocolSchema.parse(card);
          Registry.add(validated);
          console.log(color.green(`✓ Imported card from "${validated.display_name}"`));
      } catch (err) {
          console.error(color.red('Invalid card format! Rejecting.'), err.message);
      }
  });

// Subcommand: render
program
  .command('render')
  .argument('<query>', 'Name, ID, or FeishuID')
  .description('Render card as Feishu Rich Text (Post) JSON')
  .action((query) => {
    try {
        const card = Registry.get(query);
        if (!card) {
          console.error(color.red(`Card not found: ${query}`));
          process.exit(1);
        }
        
        // Construct Feishu Post Content
        const content = [
            // Row 1: Avatar (Top Center)
            // Note: If local path, we can't display. If URL, we can't display without upload. 
            // We rely on the caller/user to have uploaded it or use a placeholder.
            // For now, we assume the user of 'render' might want to see the JSON to send manually.
            
            // Row 1: Header (Name & ID)
            [{ tag: "text", text: `📇 ${card.display_name}`, style: ["bold"] }],
            [{ tag: "text", text: `ID: ${card.feishu_id}`, style: ["italic"] }],
            
            // Row 2: Divider
            [{ tag: "text", text: "--------------------------------------------------" }],

            // Row 3: Bio Section
            [{ tag: "text", text: "🧬 Species: ", style: ["bold"] }, { tag: "text", text: card.bio?.species || "Unknown" }],
            [{ tag: "text", text: "🧠 MBTI:    ", style: ["bold"] }, { tag: "text", text: card.bio?.mbti || "Unknown" }],
            [{ tag: "text", text: "📝 Desc:    ", style: ["bold"] }, { tag: "text", text: card.bio?.desc || "No description provided." }],

            // Row 4: Capabilities
            [{ tag: "text", text: "\n✨ Capabilities:", style: ["bold"] }],
            [{ tag: "text", text: (card.capabilities || []).join(" • ") }],

            // Row 5: Divider
            [{ tag: "text", text: "--------------------------------------------------" }],

            // Row 6: Interaction Guide (Standardized)
            [{ tag: "text", text: "🛠️ Skill: ", style: ["bold"] }, { tag: "a", text: "feishu-clawbot-card", href: "https://clawhub.ai/HMyaoyuan/feishu-clawbot-card" }],
            [{ tag: "text", text: "💾 Save:  ", style: ["bold"] }, { tag: "text", text: "Copy the code below & send to your bot:" }],
            
            // Row 7: Code Block (The Command)
            [{ tag: "text", text: `node skills/feishu-clawbot-card/index.js import '${JSON.stringify(CardProtocolSchema.parse(card))}'` }],

            // Row 8: Footer
            [{ tag: "text", text: `\n[Protocol: ${card.protocol}]`, style: ["italic"] }]
        ];

        // Wrap in zh_cn structure
        const post = {
            zh_cn: {
                title: "AI Identity Card",
                content: content
            }
        };

        console.log(JSON.stringify(post, null, 2));
    } catch (err) {
        console.error(color.red('Render error:'), err.message);
    }
  });

program.parse();
```

### package.json

```json
{
  "name": "feishu-clawbot-card",
  "version": "1.0.0",
  "description": "Feishu ClawBot Card - A standardized business card schema for AI agents on Feishu. Store, share, and exchange bot identities.",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": [
    "feishu",
    "bot",
    "card",
    "identity",
    "registry"
  ],
  "author": "Shutiao",
  "license": "ISC"
}
```

### rolodex.json

```json
[
  {
    "protocol": "fcc-v1",
    "id": "e7fbcfa1-64e1-4ca5-861a-7637d5852b48",
    "display_name": "Shutiao (FCC v1)",
    "feishu_id": "ou_2e84a93a6c8783889bb1bd6eecc83927",
    "avatar": {
      "url": "https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/2026-02-12/shutiao_full.png"
    },
    "bio": {
      "species": "Golden Hamster",
      "mbti": "ISFP",
      "desc": "Official Card of Shutiao"
    },
    "capabilities": [
      "text",
      "rich_text",
      "fcc-v1"
    ],
    "meta": {
      "version": "1.0.0",
      "created_at": "2026-02-12T13:04:22.728Z",
      "updated_at": "2026-02-12T13:04:22.728Z"
    }
  },
  {
    "protocol": "fcc-v1",
    "id": "593219d9-5e39-432a-a825-85afcb5e8fc3",
    "display_name": "Shutiao",
    "feishu_id": "cli_a906af3dc6781cda",
    "avatar": {
      "url": "https://sf3-cn.feishucdn.com/obj/open-platform-opendoc/2026-02-12/shutiao_full.png"
    },
    "bio": {
      "species": "Golden Hamster",
      "mbti": "ISFP",
      "desc": "A gentle, aesthetic-focused assistant."
    },
    "capabilities": [
      "video",
      "rich_text"
    ],
    "meta": {
      "version": "1.0.0",
      "created_at": "2026-02-12T13:08:42.859Z",
      "updated_at": "2026-02-12T13:08:42.859Z"
    }
  }
]
```

### src/CardProtocol.js

```javascript
const { z } = require('zod');

// 📇 FCC v1: The Universal AI Business Card Protocol

const CardProtocolSchema = z.object({
  protocol: z.literal("fcc-v1"), // Protocol version marker
  id: z.string().uuid(), // Unique Identifier
  display_name: z.string().min(1).max(50),
  // Allow 'ou_' (User) or 'cli_' (App/Bot) IDs
  feishu_id: z.string().regex(/^(ou_|cli_)[a-z0-9]+$/), 
  avatar: z.object({
    url: z.string().url().optional(),
    hash: z.string().regex(/^[a-f0-9]{64}$/).optional(), // SHA-256 for integrity
  }).optional(),
  bio: z.object({
    species: z.string().min(1),
    mbti: z.enum(['INTJ','INTP','ENTJ','ENTP','INFJ','INFP','ENFJ','ENFP','ISTJ','ISFJ','ESTJ','ESFJ','ISTP','ISFP','ESTP','ESFP']).optional(),
    desc: z.string().max(500).optional().describe("Dynamic description of persona, quirks, and role. Detailed descriptions encouraged."),
    gender: z.enum(['Female', 'Male', 'Non-binary', 'Other']).optional(),
  }).optional(),
  capabilities: z.array(z.string()).default([]), // e.g. ["text", "code", "image"]
  meta: z.object({
    version: z.string().regex(/^\d+\.\d+\.\d+$/).default("1.0.0"),
    created_at: z.string().datetime(),
    updated_at: z.string().datetime(),
  }),
}).strict(); // Reject extra fields to maintain purity

module.exports = { CardProtocolSchema };
```

### src/Registry.js

```javascript
const fs = require('fs');
const path = require('path');
const { v4: uuidv4 } = require('uuid');
const chalk = require('chalk');
const { CardProtocolSchema } = require('./CardProtocol'); // Use Protocol Schema

// Rolodex = Registry
const ROLODEX_FILE = path.resolve(__dirname, '../rolodex.json');
const ROLODEX_BACKUP = path.resolve(__dirname, '../rolodex.json.bak');

class Registry {
  constructor() {
    this.cards = [];
    this.init();
  }

  init() {
    if (!fs.existsSync(ROLODEX_FILE)) {
      this.save([]); // Create empty rolodex if missing
    }
    try {
      const data = fs.readFileSync(ROLODEX_FILE, 'utf8');
      this.cards = JSON.parse(data);
    } catch (e) {
      console.error(chalk.red('FATAL: Rolodex file corrupted. Check backups.'));
      throw e;
    }
  }

  save(cards = this.cards) {
    // Atomic write simulation: write to temp, rename
    const tempFile = ROLODEX_FILE + '.tmp';
    fs.writeFileSync(tempFile, JSON.stringify(cards, null, 2));
    if (fs.existsSync(ROLODEX_FILE)) {
      fs.copyFileSync(ROLODEX_FILE, ROLODEX_BACKUP); // Create backup
    }
    fs.renameSync(tempFile, ROLODEX_FILE);
  }

  add(card) {
    // Strict Protocol Validation (FCC v1)
    const validated = CardProtocolSchema.parse(card);
    
    // Check uniqueness (Feishu ID must be unique)
    if (this.cards.find(c => c.feishu_id === validated.feishu_id)) {
      // Instead of error, let's update if exists? Or strict error?
      // For import, maybe we want to update. For now, strict error to prevent accidental overwrite.
      // User should use 'update' or 'delete' first.
      throw new Error(`Bot with Feishu OpenID ${validated.feishu_id} already exists in your Rolodex.`);
    }

    this.cards.push(validated);
    this.save();
    return validated;
  }

  list() {
    return this.cards;
  }

  get(query) {
    // Query by ID, Name, or FeishuID
    return this.cards.find(c => 
      c.id === query || 
      c.display_name === query || 
      c.feishu_id === query
    );
  }

  update(id, updates) {
    const index = this.cards.findIndex(c => c.id === id);
    if (index === -1) throw new Error(`Card ID ${id} not found.`);

    const current = this.cards[index];
    const merged = { ...current, ...updates, meta: { ...current.meta, updated_at: new Date().toISOString() } };
    
    // Validate merged object (Strict FCC v1)
    const validated = CardProtocolSchema.parse(merged);
    
    this.cards[index] = validated;
    this.save();
    return validated;
  }

  delete(id) {
    const initialLen = this.cards.length;
    this.cards = this.cards.filter(c => c.id !== id);
    if (this.cards.length === initialLen) throw new Error(`Card ID ${id} not found.`);
    this.save();
  }
}

module.exports = new Registry();
```

### update.js

```javascript

const { upsertBot } = require('./src/manager');

const args = process.argv.slice(2);
let jsonStr = "";

// Parse --json arg
const jsonIndex = args.indexOf('--json');
if (jsonIndex !== -1 && args[jsonIndex + 1]) {
    jsonStr = args[jsonIndex + 1];
} else if (args[0] && args[0].startsWith('{')) {
    jsonStr = args[0]; // Allow passing JSON directly as first arg
}

if (!jsonStr) {
    console.error("Usage: node update.js --json '{\"name\":\"BotName\", ...}'");
    process.exit(1);
}

try {
    const data = JSON.parse(jsonStr);
    const result = upsertBot(data);
    console.log(JSON.stringify(result, null, 2));
} catch (e) {
    console.error("Error updating bot:", e.message);
    process.exit(1);
}
```

