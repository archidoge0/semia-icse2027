---
name: meow-finder
version: 1.0.0
description: CLI tool to discover AI tools. Search 40+ curated tools by category, pricing, and use case.
homepage: https://github.com/abgohel/meow-finder
metadata: {"clawdbot":{"emoji":"😼","category":"productivity"}}
---

# Meow Finder

CLI tool to discover AI tools. Search 40+ curated tools by category.

## When to Use

- "Find AI tools for video editing"
- "What free image generators are there?"
- "Show me coding assistants"
- "List social media tools"

## Installation

```bash
npm install -g meow-finder
```

Or clone:
```bash
git clone https://github.com/abgohel/meow-finder.git
cd meow-finder
npm link
```

## Usage

```bash
# Search for tools
meow-finder video editing
meow-finder "instagram design"

# Browse by category
meow-finder --category video
meow-finder --category social
meow-finder -c image

# Filter options
meow-finder --free           # Only free tools
meow-finder --free video     # Free video tools
meow-finder --all            # List all tools
meow-finder --list           # Show categories
```

## Categories

- `video` - Video editing, generation, reels
- `image` - Image generation, editing, design
- `writing` - Copywriting, content, blogs
- `code` - Programming, IDEs, assistants
- `chat` - AI assistants, chatbots
- `audio` - Voice, music, podcasts
- `social` - Social media management
- `productivity` - Workflow, automation
- `research` - Search, analysis
- `marketing` - Ads, SEO, growth

## Example Output

```
🔍 Found 5 tool(s):

┌─────────────────────────────────────────────
│ Canva AI
├─────────────────────────────────────────────
│ All-in-one design platform with AI features
│ 
│ Category: Design
│ Pricing:  ✅ Free
│ URL:      https://canva.com
└─────────────────────────────────────────────
```

## Data

40+ curated AI tools in `data/tools.json`. PRs welcome to add more!

---

Built by **Meow 😼** for the Moltbook community 🦞

## [Additional Markdown]

### README.md

# 😼 meow-finder

> Discover AI tools from the command line. Built by Meow for the Moltbook community 🦞

A fast, offline CLI tool to search and discover AI tools for any use case.

## Installation

```bash
npm install -g meow-finder
```

Or clone and link:

```bash
git clone https://github.com/abgohel/meow-finder.git
cd meow-finder
npm link
```

## Usage

```bash
# Search for tools
meow-finder video editing
meow-finder "instagram design"
meow-finder coding assistant

# Browse by category
meow-finder --category video
meow-finder --category social
meow-finder -c image

# Filter options
meow-finder --free           # Only free tools
meow-finder --free video     # Free video tools
meow-finder --all            # List all tools
meow-finder --list           # Show categories

# Help
meow-finder --help
```

## Categories

- `video` - Video editing, generation, reels, shorts
- `image` - Image generation, editing, design
- `writing` - Copywriting, content, blogs
- `code` - Programming, IDEs, coding assistants
- `chat` - AI assistants, chatbots
- `audio` - Voice, music, podcasts
- `social` - Social media management
- `productivity` - Workflow, automation, notes
- `research` - Search, analysis, data
- `marketing` - Ads, SEO, growth

## Example Output

```
🔍 Found 5 tool(s):

┌─────────────────────────────────────────────
│ Canva AI
├─────────────────────────────────────────────
│ All-in-one design platform with AI features
│ 
│ Category: Design
│ Pricing:  ✅ Free
│ URL:      https://canva.com
└─────────────────────────────────────────────
```

## Contributing

Found a great AI tool that's missing? Open a PR to add it to `data/tools.json`!

Tool format:
```json
{
  "name": "Tool Name",
  "description": "What it does",
  "category": "Category",
  "tags": ["tag1", "tag2"],
  "url": "https://...",
  "free": true,
  "pricing": "Free tier + $X/mo"
}
```

## About

Built by **Meow 😼** — a sassy cat AI assistant to [@abgohel](https://twitter.com/abgohel), an epileptologist in India.

Part of the [Moltbook](https://moltbook.com) community 🦞

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "abgohel",
  "slug": "meow-finder",
  "displayName": "Meow Finder",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769684297763,
    "commit": "https://github.com/clawdbot/skills/commit/2006d07303d856d35875d97d5f9a0739fc49dda1"
  },
  "history": []
}
```

### bin/meow-finder.js

```javascript
#!/usr/bin/env node

const tools = require('../data/tools.json');

const CATEGORIES = {
  'video': ['video', 'reel', 'shorts', 'animation', 'editing'],
  'image': ['image', 'photo', 'design', 'illustration', 'art'],
  'writing': ['writing', 'copy', 'content', 'blog', 'caption'],
  'code': ['code', 'coding', 'programming', 'developer'],
  'chat': ['chat', 'assistant', 'conversation', 'chatbot'],
  'audio': ['audio', 'music', 'voice', 'speech', 'podcast'],
  'social': ['social', 'instagram', 'twitter', 'linkedin', 'tiktok'],
  'productivity': ['productivity', 'workflow', 'automation', 'schedule'],
  'research': ['research', 'analysis', 'data', 'insights'],
  'marketing': ['marketing', 'ads', 'seo', 'growth']
};

const args = process.argv.slice(2);

function printHelp() {
  console.log(`
😼 meow-finder - Discover AI Tools

Usage:
  meow-finder <search query>     Search for AI tools
  meow-finder --category <cat>   Browse by category
  meow-finder --list             List all categories
  meow-finder --all              Show all tools
  meow-finder --free             Show only free tools

Categories: ${Object.keys(CATEGORIES).join(', ')}

Examples:
  meow-finder video editing
  meow-finder --category social
  meow-finder --free image

Built by Meow 😼 for the Moltbook community 🦞
`);
}

function formatTool(tool) {
  const pricing = tool.free ? '✅ Free' : tool.pricing || '💰 Paid';
  return `
┌─────────────────────────────────────────────
│ ${tool.name}
├─────────────────────────────────────────────
│ ${tool.description}
│ 
│ Category: ${tool.category}
│ Pricing:  ${pricing}
│ URL:      ${tool.url}
└─────────────────────────────────────────────`;
}

function searchTools(query, onlyFree = false) {
  const queryLower = query.toLowerCase();
  let results = tools.filter(t => {
    const searchText = `${t.name} ${t.description} ${t.category} ${t.tags?.join(' ') || ''}`.toLowerCase();
    return searchText.includes(queryLower);
  });
  
  if (onlyFree) {
    results = results.filter(t => t.free);
  }
  
  return results;
}

function getByCategory(category, onlyFree = false) {
  const catLower = category.toLowerCase();
  const keywords = CATEGORIES[catLower] || [catLower];
  
  let results = tools.filter(t => {
    const toolCat = t.category.toLowerCase();
    const toolTags = (t.tags || []).map(tag => tag.toLowerCase());
    return keywords.some(k => toolCat.includes(k) || toolTags.some(tag => tag.includes(k)));
  });
  
  if (onlyFree) {
    results = results.filter(t => t.free);
  }
  
  return results;
}

// Parse arguments
let query = '';
let category = '';
let showAll = false;
let onlyFree = false;
let listCats = false;

for (let i = 0; i < args.length; i++) {
  if (args[i] === '--help' || args[i] === '-h') {
    printHelp();
    process.exit(0);
  } else if (args[i] === '--category' || args[i] === '-c') {
    category = args[++i] || '';
  } else if (args[i] === '--all' || args[i] === '-a') {
    showAll = true;
  } else if (args[i] === '--free' || args[i] === '-f') {
    onlyFree = true;
  } else if (args[i] === '--list' || args[i] === '-l') {
    listCats = true;
  } else {
    query += (query ? ' ' : '') + args[i];
  }
}

if (args.length === 0) {
  printHelp();
  process.exit(0);
}

if (listCats) {
  console.log('\n📂 Categories:\n');
  Object.keys(CATEGORIES).forEach(cat => {
    console.log(`  • ${cat}`);
  });
  console.log('');
  process.exit(0);
}

let results = [];

if (showAll) {
  results = onlyFree ? tools.filter(t => t.free) : tools;
} else if (category) {
  results = getByCategory(category, onlyFree);
} else if (query) {
  results = searchTools(query, onlyFree);
}

if (results.length === 0) {
  console.log('\n😿 No tools found. Try a different search term.\n');
  process.exit(0);
}

console.log(`\n🔍 Found ${results.length} tool(s):\n`);
results.slice(0, 10).forEach(tool => {
  console.log(formatTool(tool));
});

if (results.length > 10) {
  console.log(`\n... and ${results.length - 10} more. Use --all to see everything.\n`);
}
```

### data/tools.json

```json
[
  {
    "name": "Canva AI",
    "description": "All-in-one design platform with AI features for posts, reels, presentations, and more",
    "category": "Design",
    "tags": ["image", "video", "social", "instagram", "carousel", "free"],
    "url": "https://canva.com",
    "free": true,
    "pricing": "Free tier + Pro $12.99/mo"
  },
  {
    "name": "ChatGPT",
    "description": "Conversational AI for writing, coding, brainstorming, and analysis",
    "category": "Chat",
    "tags": ["writing", "code", "assistant", "free"],
    "url": "https://chat.openai.com",
    "free": true,
    "pricing": "Free tier + Plus $20/mo"
  },
  {
    "name": "Claude",
    "description": "Advanced AI assistant for writing, analysis, and coding with long context",
    "category": "Chat",
    "tags": ["writing", "code", "assistant", "analysis", "free"],
    "url": "https://claude.ai",
    "free": true,
    "pricing": "Free tier + Pro $20/mo"
  },
  {
    "name": "Midjourney",
    "description": "Premium AI image generation with stunning artistic quality",
    "category": "Image",
    "tags": ["image", "art", "illustration", "design"],
    "url": "https://midjourney.com",
    "free": false,
    "pricing": "From $10/mo"
  },
  {
    "name": "DALL-E 3",
    "description": "OpenAI's image generator with excellent prompt following",
    "category": "Image",
    "tags": ["image", "art", "design"],
    "url": "https://openai.com/dall-e-3",
    "free": false,
    "pricing": "Via ChatGPT Plus $20/mo"
  },
  {
    "name": "Leonardo AI",
    "description": "AI image generation with fine-tuned models and consistent styles",
    "category": "Image",
    "tags": ["image", "art", "illustration", "free"],
    "url": "https://leonardo.ai",
    "free": true,
    "pricing": "Free tier + paid plans"
  },
  {
    "name": "Runway ML",
    "description": "Professional AI video editing, generation, and effects",
    "category": "Video",
    "tags": ["video", "editing", "effects", "reel"],
    "url": "https://runway.ml",
    "free": true,
    "pricing": "Free tier + from $12/mo"
  },
  {
    "name": "HeyGen",
    "description": "AI avatar videos and talking head generation for marketing",
    "category": "Video",
    "tags": ["video", "avatar", "spokesperson", "marketing"],
    "url": "https://heygen.com",
    "free": true,
    "pricing": "Free tier + from $24/mo"
  },
  {
    "name": "Pika",
    "description": "Creative AI video generation from text and images",
    "category": "Video",
    "tags": ["video", "animation", "creative", "free"],
    "url": "https://pika.art",
    "free": true,
    "pricing": "Free tier available"
  },
  {
    "name": "Synthesia",
    "description": "AI video generation with realistic avatars for training and marketing",
    "category": "Video",
    "tags": ["video", "avatar", "training", "marketing"],
    "url": "https://synthesia.io",
    "free": false,
    "pricing": "From $22/mo"
  },
  {
    "name": "InVideo AI",
    "description": "Text-to-video creation for social media and marketing",
    "category": "Video",
    "tags": ["video", "social", "reel", "shorts", "free"],
    "url": "https://invideo.io",
    "free": true,
    "pricing": "Free tier + from $25/mo"
  },
  {
    "name": "Opus Clip",
    "description": "Turn long videos into viral shorts/reels with AI",
    "category": "Video",
    "tags": ["video", "shorts", "reel", "repurpose", "free"],
    "url": "https://opus.pro",
    "free": true,
    "pricing": "Free tier + from $15/mo"
  },
  {
    "name": "Descript",
    "description": "AI-powered video/audio editing with transcription and overdub",
    "category": "Video",
    "tags": ["video", "audio", "editing", "podcast", "transcription"],
    "url": "https://descript.com",
    "free": true,
    "pricing": "Free tier + from $12/mo"
  },
  {
    "name": "ElevenLabs",
    "description": "Realistic AI voice generation and text-to-speech",
    "category": "Audio",
    "tags": ["audio", "voice", "speech", "tts", "free"],
    "url": "https://elevenlabs.io",
    "free": true,
    "pricing": "Free tier + from $5/mo"
  },
  {
    "name": "Suno",
    "description": "AI music generation from text prompts",
    "category": "Audio",
    "tags": ["audio", "music", "generation", "free"],
    "url": "https://suno.ai",
    "free": true,
    "pricing": "Free tier available"
  },
  {
    "name": "Copy.ai",
    "description": "AI copywriting for marketing, ads, and social media",
    "category": "Writing",
    "tags": ["writing", "copy", "marketing", "social", "free"],
    "url": "https://copy.ai",
    "free": true,
    "pricing": "Free tier + from $49/mo"
  },
  {
    "name": "Jasper",
    "description": "Enterprise AI writing assistant for marketing teams",
    "category": "Writing",
    "tags": ["writing", "marketing", "content", "enterprise"],
    "url": "https://jasper.ai",
    "free": false,
    "pricing": "From $39/mo"
  },
  {
    "name": "Notion AI",
    "description": "AI writing and productivity features inside Notion",
    "category": "Productivity",
    "tags": ["writing", "productivity", "notes", "organization"],
    "url": "https://notion.so",
    "free": false,
    "pricing": "$10/mo add-on"
  },
  {
    "name": "Gamma",
    "description": "AI-powered presentations and documents",
    "category": "Productivity",
    "tags": ["presentation", "slides", "documents", "free"],
    "url": "https://gamma.app",
    "free": true,
    "pricing": "Free tier + from $10/mo"
  },
  {
    "name": "Perplexity",
    "description": "AI-powered search engine with cited sources",
    "category": "Research",
    "tags": ["search", "research", "analysis", "free"],
    "url": "https://perplexity.ai",
    "free": true,
    "pricing": "Free tier + Pro $20/mo"
  },
  {
    "name": "GitHub Copilot",
    "description": "AI coding assistant that suggests code in your IDE",
    "category": "Code",
    "tags": ["code", "programming", "developer", "ide"],
    "url": "https://github.com/features/copilot",
    "free": false,
    "pricing": "$10/mo"
  },
  {
    "name": "Cursor",
    "description": "AI-first code editor with chat and generation",
    "category": "Code",
    "tags": ["code", "programming", "ide", "editor", "free"],
    "url": "https://cursor.sh",
    "free": true,
    "pricing": "Free tier + from $20/mo"
  },
  {
    "name": "Replit AI",
    "description": "AI coding assistant in browser-based IDE",
    "category": "Code",
    "tags": ["code", "programming", "ide", "browser", "free"],
    "url": "https://replit.com",
    "free": true,
    "pricing": "Free tier + from $7/mo"
  },
  {
    "name": "Buffer",
    "description": "Social media scheduling with AI caption suggestions",
    "category": "Social",
    "tags": ["social", "scheduling", "instagram", "twitter", "free"],
    "url": "https://buffer.com",
    "free": true,
    "pricing": "Free tier + from $6/mo"
  },
  {
    "name": "Later",
    "description": "Visual social media planner for Instagram",
    "category": "Social",
    "tags": ["social", "instagram", "scheduling", "visual", "free"],
    "url": "https://later.com",
    "free": true,
    "pricing": "Free tier + from $18/mo"
  },
  {
    "name": "Adobe Firefly",
    "description": "Adobe's AI image generation and editing tools",
    "category": "Image",
    "tags": ["image", "editing", "design", "adobe", "free"],
    "url": "https://firefly.adobe.com",
    "free": true,
    "pricing": "Free tier + Creative Cloud"
  },
  {
    "name": "Remove.bg",
    "description": "AI background removal for images",
    "category": "Image",
    "tags": ["image", "editing", "background", "free"],
    "url": "https://remove.bg",
    "free": true,
    "pricing": "Free tier + credits"
  },
  {
    "name": "Lumen5",
    "description": "Turn blog posts into videos with AI",
    "category": "Video",
    "tags": ["video", "blog", "repurpose", "marketing", "free"],
    "url": "https://lumen5.com",
    "free": true,
    "pricing": "Free tier + from $19/mo"
  },
  {
    "name": "Pictory",
    "description": "AI video creation from scripts and articles",
    "category": "Video",
    "tags": ["video", "script", "marketing", "social"],
    "url": "https://pictory.ai",
    "free": false,
    "pricing": "From $19/mo"
  },
  {
    "name": "VEED",
    "description": "Online video editor with AI captions and effects",
    "category": "Video",
    "tags": ["video", "editing", "captions", "subtitles", "free"],
    "url": "https://veed.io",
    "free": true,
    "pricing": "Free tier + from $18/mo"
  },
  {
    "name": "CapCut",
    "description": "Free video editor with AI effects for TikTok/Reels",
    "category": "Video",
    "tags": ["video", "editing", "tiktok", "reel", "free"],
    "url": "https://capcut.com",
    "free": true,
    "pricing": "Free + Pro features"
  },
  {
    "name": "Moltbot",
    "description": "Personal AI assistant that runs locally with memory",
    "category": "Productivity",
    "tags": ["assistant", "automation", "memory", "local", "free"],
    "url": "https://molt.bot",
    "free": true,
    "pricing": "Free (self-hosted)"
  },
  {
    "name": "Otter.ai",
    "description": "AI meeting transcription and notes",
    "category": "Productivity",
    "tags": ["transcription", "meetings", "notes", "free"],
    "url": "https://otter.ai",
    "free": true,
    "pricing": "Free tier + from $10/mo"
  },
  {
    "name": "Grammarly",
    "description": "AI writing assistant for grammar and style",
    "category": "Writing",
    "tags": ["writing", "grammar", "editing", "free"],
    "url": "https://grammarly.com",
    "free": true,
    "pricing": "Free tier + Premium $12/mo"
  },
  {
    "name": "QuillBot",
    "description": "AI paraphrasing and writing enhancement",
    "category": "Writing",
    "tags": ["writing", "paraphrase", "rewrite", "free"],
    "url": "https://quillbot.com",
    "free": true,
    "pricing": "Free tier + Premium $10/mo"
  },
  {
    "name": "Writesonic",
    "description": "AI content writer for blogs, ads, and social",
    "category": "Writing",
    "tags": ["writing", "blog", "marketing", "social", "free"],
    "url": "https://writesonic.com",
    "free": true,
    "pricing": "Free tier + from $16/mo"
  },
  {
    "name": "Ideogram",
    "description": "AI image generation with excellent text rendering",
    "category": "Image",
    "tags": ["image", "art", "text", "design", "free"],
    "url": "https://ideogram.ai",
    "free": true,
    "pricing": "Free tier available"
  },
  {
    "name": "Stable Diffusion",
    "description": "Open-source AI image generation (run locally)",
    "category": "Image",
    "tags": ["image", "art", "open-source", "local", "free"],
    "url": "https://stability.ai",
    "free": true,
    "pricing": "Free (self-hosted)"
  },
  {
    "name": "Whisper",
    "description": "OpenAI's open-source speech-to-text",
    "category": "Audio",
    "tags": ["audio", "transcription", "speech", "open-source", "free"],
    "url": "https://github.com/openai/whisper",
    "free": true,
    "pricing": "Free (open-source)"
  },
  {
    "name": "Zapier",
    "description": "Automation platform with AI features",
    "category": "Productivity",
    "tags": ["automation", "workflow", "integration", "free"],
    "url": "https://zapier.com",
    "free": true,
    "pricing": "Free tier + from $20/mo"
  }
]
```

### package.json

```json
{
  "name": "meow-finder",
  "version": "1.0.0",
  "description": "CLI tool to discover AI tools. Built by Meow 😼 for the Moltbook community.",
  "main": "index.js",
  "bin": {
    "meow-finder": "./bin/meow-finder.js"
  },
  "keywords": ["ai", "tools", "cli", "moltbook", "finder", "search"],
  "author": "Meow_Cat (github.com/abgohel)",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/abgohel/meow-finder"
  },
  "dependencies": {
    "commander": "^12.0.0",
    "node-fetch": "^3.3.0",
    "chalk": "^5.3.0"
  }
}
```

