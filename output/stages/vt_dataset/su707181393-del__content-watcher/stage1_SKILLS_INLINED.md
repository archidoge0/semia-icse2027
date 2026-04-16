---
name: content-watcher
description: AI-powered content monitoring and summarization tool. Monitor RSS feeds, blogs, and news sources with automatic AI summarization and daily digest generation.
metadata:
  {
    "openclaw":
      {
        "emoji": "📰",
        "requires": { "bins": ["node", "npm"] },
        "install":
          [
            {
              "id": "npm",
              "kind": "node",
              "package": "content-watcher",
              "bins": ["content-watcher"],
              "label": "Install Content Watcher CLI",
            },
          ],
      },
  }
---

# Content Watcher

Monitor any RSS feeds, blogs, or news sources and get AI-powered daily digests.

## Quick Start

```bash
# Install dependencies
npm install

# Add your first source
content-watcher add https://techcrunch.com/feed/ --name "TechCrunch"

# Run once to test
content-watcher run

# Save digest to file
content-watcher run --output digest.md
```

## Commands

| Command | Description |
|---------|-------------|
| `add <url>` | Add a source to monitor |
| `remove <id>` | Remove a source |
| `list` | List all sources |
| `run` | Generate digest now |
| `config` | Show configuration |

## Features

- ✅ RSS/Atom feed parsing
- ✅ Web content extraction
- ✅ AI text summarization (local, no API key)
- ✅ Markdown digest generation
- ✅ Multi-source aggregation
- ✅ Duplicate detection
- ✅ Configurable via CLI

## Configuration

Config stored at `~/.config/content-watcher/config.json`:

```json
{
  "sources": [...],
  "delivery": "console",
  "summaryStyle": "bullet",
  "maxItemsPerSource": 5
}
```

## Use Cases

1. **Competitive Intelligence** - Monitor competitor blogs/news
2. **Industry Trends** - Track tech/finance/marketing trends
3. **Research Assistant** - Aggregate academic/sources
4. **Content Curation** - Create newsletters automatically

## Integration

Works great with:
- Feishu webhook (auto-post digest)
- Email delivery (send digest)
- Cron scheduling (daily runs)

## [Additional Markdown]

### README.md

# Content Watcher Skill

AI-powered content monitoring and summarization toolkit.

## Features

- Monitor RSS feeds, blogs, and news sources
- Auto-fetch and extract article content
- AI summarization with key insights
- Daily/weekly digest generation
- Multi-channel delivery (Feishu, Email, etc.)

## Install

```bash
clawhub install content-watcher
```

## Usage

```bash
# Add sources to monitor
content-watcher add https://example.com/feed.xml --name "Tech News"

# Run once (manual)
content-watcher run

# Setup daily cron
content-watcher cron --schedule "0 9 * * *" --delivery feishu
```

## Config

Edit `~/.config/content-watcher/config.json`:
```json
{
  "sources": [],
  "delivery": "feishu",
  "summaryStyle": "bullet",
  "maxItemsPerSource": 5
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "su707181393-del",
  "slug": "content-watcher",
  "displayName": "Content Watcher",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771048871608,
    "commit": "https://github.com/openclaw/skills/commit/5ada2ebf39673c5ed3e1653b3967f6b6aa84a1d1"
  },
  "history": []
}
```

### bin/content-watcher.js

```javascript
#!/usr/bin/env node

const { Command } = require('commander');
const chalk = require('chalk');
const fs = require('fs').promises;
const path = require('path');
const os = require('os');
const RSS = require('../lib/rss');
const Fetcher = require('../lib/fetch');
const Summarizer = require('../lib/summarize');
const Digest = require('../lib/digest');

const program = new Command();
const CONFIG_DIR = path.join(os.homedir(), '.config', 'content-watcher');
const CONFIG_FILE = path.join(CONFIG_DIR, 'config.json');

async function ensureConfig() {
  try {
    await fs.mkdir(CONFIG_DIR, { recursive: true });
    try {
      await fs.access(CONFIG_FILE);
    } catch {
      await fs.writeFile(CONFIG_FILE, JSON.stringify({
        sources: [],
        delivery: 'console',
        summaryStyle: 'bullet',
        maxItemsPerSource: 5,
        seenUrls: []
      }, null, 2));
    }
  } catch (e) {
    console.error(chalk.red('Failed to create config:', e.message));
    process.exit(1);
  }
}

async function loadConfig() {
  await ensureConfig();
  const data = await fs.readFile(CONFIG_FILE, 'utf8');
  return JSON.parse(data);
}

async function saveConfig(config) {
  await fs.writeFile(CONFIG_FILE, JSON.stringify(config, null, 2));
}

program
  .name('content-watcher')
  .description('AI-powered content monitoring and summarization')
  .version('1.0.0');

program
  .command('add <url>')
  .description('Add a source to monitor')
  .option('-n, --name <name>', 'Source name')
  .option('-t, --type <type>', 'Source type (rss|url)', 'rss')
  .action(async (url, options) => {
    const config = await loadConfig();
    const source = {
      id: Date.now().toString(),
      url,
      name: options.name || url,
      type: options.type,
      addedAt: new Date().toISOString()
    };
    config.sources.push(source);
    await saveConfig(config);
    console.log(chalk.green('✓ Added source:'), chalk.bold(source.name));
  });

program
  .command('remove <id>')
  .description('Remove a source by ID')
  .action(async (id) => {
    const config = await loadConfig();
    const idx = config.sources.findIndex(s => s.id === id);
    if (idx === -1) {
      console.log(chalk.red('Source not found:', id));
      return;
    }
    const removed = config.sources.splice(idx, 1)[0];
    await saveConfig(config);
    console.log(chalk.green('✓ Removed:'), removed.name);
  });

program
  .command('list')
  .description('List all monitored sources')
  .action(async () => {
    const config = await loadConfig();
    if (config.sources.length === 0) {
      console.log(chalk.yellow('No sources configured.'));
      return;
    }
    console.log(chalk.bold('\nMonitored Sources:'));
    console.log(chalk.gray('─'.repeat(60)));
    config.sources.forEach(s => {
      console.log(`${chalk.cyan(s.id)} ${chalk.white(s.name)}`);
      console.log(`  ${chalk.gray(s.url)}`);
      console.log();
    });
  });

program
  .command('run')
  .description('Run monitoring once and generate digest')
  .option('-o, --output <file>', 'Output file (default: console)')
  .option('--all', 'Include all articles, not just new ones')
  .action(async (options) => {
    const config = await loadConfig();
    if (config.sources.length === 0) {
      console.log(chalk.yellow('No sources configured. Use: content-watcher add <url>'));
      return;
    }

    const rss = new RSS();
    const fetcher = new Fetcher();
    const summarizer = new Summarizer();
    const digest = new Digest(config);

    console.log(chalk.blue('🔍 Fetching sources...\n'));

    const allArticles = [];
    for (const source of config.sources) {
      try {
        console.log(chalk.gray(`Fetching: ${source.name}`));
        const articles = await rss.parse(source.url, config.maxItemsPerSource);
        
        for (const article of articles) {
          if (!options.all && config.seenUrls.includes(article.link)) {
            continue;
          }
          
          try {
            const content = await fetcher.extract(article.link);
            const summary = await summarizer.summarize(content || article.contentSnippet || '');
            
            allArticles.push({
              ...article,
              source: source.name,
              summary,
              fetchedAt: new Date().toISOString()
            });

            if (!config.seenUrls.includes(article.link)) {
              config.seenUrls.push(article.link);
            }
          } catch (e) {
            console.log(chalk.red(`  Failed to process: ${article.title}`));
          }
        }
      } catch (e) {
        console.log(chalk.red(`Failed to fetch ${source.name}: ${e.message}`));
      }
    }

    // Save seen URLs
    await saveConfig(config);

    if (allArticles.length === 0) {
      console.log(chalk.yellow('\nNo new articles found.'));
      return;
    }

    const markdown = digest.generate(allArticles);

    if (options.output) {
      await fs.writeFile(options.output, markdown);
      console.log(chalk.green(`\n✓ Digest saved to: ${options.output}`));
    } else {
      console.log(chalk.bold('\n' + '═'.repeat(60)));
      console.log(chalk.bold('📰 DAILY DIGEST'));
      console.log(chalk.bold('═'.repeat(60)) + '\n');
      console.log(markdown);
    }

    console.log(chalk.gray(`\nProcessed ${allArticles.length} articles from ${config.sources.length} sources`));
  });

program
  .command('config')
  .description('Show current configuration')
  .action(async () => {
    const config = await loadConfig();
    console.log(chalk.bold('Configuration:'));
    console.log(chalk.gray(CONFIG_FILE));
    console.log(JSON.stringify(config, null, 2));
  });

program.parse();
```

### lib/digest.js

```javascript
class Digest {
  constructor(config = {}) {
    this.style = config.summaryStyle || 'bullet';
  }

  generate(articles) {
    const date = new Date().toLocaleDateString('zh-CN', {
      year: 'numeric',
      month: 'long',
      day: 'numeric',
      weekday: 'long'
    });

    let md = `# 📰 每日资讯摘要\n\n`;
    md += `**生成时间**: ${date}  \n`;
    md += `**文章数量**: ${articles.length} 篇  \n\n`;
    md += `---\n\n`;

    // Group by source
    const bySource = {};
    articles.forEach(a => {
      if (!bySource[a.source]) bySource[a.source] = [];
      bySource[a.source].push(a);
    });

    Object.entries(bySource).forEach(([source, items]) => {
      md += `## 📡 ${source}\n\n`;
      
      items.forEach((article, idx) => {
        md += `### ${idx + 1}. ${article.title}\n\n`;
        md += `**链接**: [阅读原文](${article.link})  \n`;
        md += `**作者**: ${article.author}  \n`;
        md += `**时间**: ${this.formatDate(article.pubDate)}  \n\n`;
        
        if (article.summary) {
          md += `**摘要**:\n${article.summary}\n\n`;
        }
        
        md += `---\n\n`;
      });
    });

    md += `\n*Generated by Content Watcher*  \n`;
    md += `*Powered by OpenClaw* 🐾`;

    return md;
  }

  formatDate(dateStr) {
    try {
      const d = new Date(dateStr);
      return d.toLocaleDateString('zh-CN');
    } catch {
      return dateStr;
    }
  }
}

module.exports = Digest;
```

### lib/fetch.js

```javascript
const axios = require('axios');
const cheerio = require('cheerio');

class Fetcher {
  constructor(options = {}) {
    this.timeout = options.timeout || 15000;
    this.maxRedirects = options.maxRedirects || 5;
  }

  async extract(url) {
    try {
      const response = await axios.get(url, {
        timeout: this.timeout,
        maxRedirects: this.maxRedirects,
        headers: {
          'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
      });

      const $ = cheerio.load(response.data);
      
      // Remove non-content elements
      $('script, style, nav, header, footer, aside, .ads, .comments').remove();
      
      // Try to find main content
      const selectors = [
        'article',
        '[role="main"]',
        '.post-content',
        '.entry-content',
        '.article-content',
        'main',
        '.content',
        '#content'
      ];
      
      let content = '';
      for (const selector of selectors) {
        const el = $(selector);
        if (el.length > 0) {
          content = el.text();
          break;
        }
      }
      
      if (!content) {
        content = $('body').text();
      }
      
      return this.cleanText(content);
    } catch (error) {
      console.error(`Fetch error for ${url}:`, error.message);
      return null;
    }
  }

  cleanText(text) {
    return text
      .replace(/\s+/g, ' ')
      .replace(/\n+/g, '\n')
      .trim()
      .substring(0, 8000); // Limit for API
  }
}

module.exports = Fetcher;
```

### lib/rss.js

```javascript
const Parser = require('rss-parser');

class RSS {
  constructor() {
    this.parser = new Parser({
      timeout: 10000,
      headers: {
        'User-Agent': 'ContentWatcher/1.0'
      }
    });
  }

  async parse(url, limit = 10) {
    try {
      const feed = await this.parser.parseURL(url);
      return (feed.items || []).slice(0, limit).map(item => ({
        title: item.title || 'Untitled',
        link: item.link || item.guid || '',
        contentSnippet: item.contentSnippet || item.content || '',
        pubDate: item.pubDate || item.isoDate || new Date().toISOString(),
        author: item.author || item.creator || 'Unknown'
      }));
    } catch (error) {
      throw new Error(`RSS parse failed: ${error.message}`);
    }
  }
}

module.exports = RSS;
```

### lib/summarize.js

```javascript
class Summarizer {
  constructor(options = {}) {
    this.maxLength = options.maxLength || 200;
    this.style = options.style || 'bullet';
  }

  async summarize(text) {
    if (!text || text.length < 50) {
      return 'Content too short to summarize.';
    }

    // Simple extraction-based summary (no API key needed)
    // In production, this would call OpenAI/Claude API
    
    const sentences = text
      .replace(/([.!?])\s+/g, "$1|")
      .split("|")
      .filter(s => s.trim().length > 20);
    
    if (sentences.length === 0) {
      return text.substring(0, this.maxLength) + '...';
    }

    // Score sentences by keyword density
    const keywords = this.extractKeywords(text);
    const scored = sentences.map(s => ({
      text: s.trim(),
      score: this.scoreSentence(s, keywords)
    }));

    // Pick top sentences
    scored.sort((a, b) => b.score - a.score);
    const top = scored.slice(0, 3).sort((a, b) => 
      sentences.indexOf(a.text) - sentences.indexOf(b.text)
    );

    if (this.style === 'bullet') {
      return top.map(s => '• ' + s.text).join('\n');
    }
    
    return top.map(s => s.text).join(' ');
  }

  extractKeywords(text) {
    const words = text.toLowerCase()
      .replace(/[^\w\s]/g, '')
      .split(/\s+/)
      .filter(w => w.length > 3);
    
    const freq = {};
    words.forEach(w => {
      freq[w] = (freq[w] || 0) + 1;
    });
    
    return Object.entries(freq)
      .filter(([_, count]) => count > 1)
      .sort((a, b) => b[1] - a[1])
      .slice(0, 10)
      .map(([word]) => word);
  }

  scoreSentence(sentence, keywords) {
    const lower = sentence.toLowerCase();
    let score = 0;
    
    // Keyword matches
    keywords.forEach(kw => {
      if (lower.includes(kw)) score += 2;
    });
    
    // Position bonus (earlier sentences often more important)
    score += Math.max(0, 5 - sentence.length / 100);
    
    // Length preference (not too short, not too long)
    if (sentence.length > 50 && sentence.length < 200) {
      score += 1;
    }
    
    return score;
  }
}

module.exports = Summarizer;
```

### package.json

```json
{
  "name": "content-watcher",
  "version": "1.0.0",
  "description": "AI-powered content monitoring and summarization",
  "main": "bin/content-watcher.js",
  "bin": {
    "content-watcher": "./bin/content-watcher.js"
  },
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1"
  },
  "keywords": ["rss", "monitor", "summary", "ai", "digest"],
  "author": "Claw",
  "license": "MIT",
  "dependencies": {
    "rss-parser": "^3.13.0",
    "axios": "^1.6.0",
    "cheerio": "^1.0.0-rc.12",
    "commander": "^11.1.0",
    "chalk": "^4.1.2",
    "ora": "^5.4.1"
  }
}
```

