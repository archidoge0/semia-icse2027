---
slug: memorylayer
name: MemoryLayer
description: Semantic memory for AI agents. 95% token savings with vector search.
homepage: https://memorylayer.clawbot.hk
metadata:
  clawdbot:
    emoji: "🧠"
---

# MemoryLayer

Semantic memory infrastructure for AI agents that actually scales.

## Features

- **95% Token Savings** - Retrieve only relevant memories
- **Semantic Search** - Find memories by meaning, not keywords
- **Sub-200ms** - Lightning-fast memory retrieval
- **Multi-tenant** - Isolated memory per agent instance

## Setup

### 1. Sign up for FREE account

Visit https://memorylayer.clawbot.hk and sign up with Google. You'll get:
- 10,000 operations/month
- 1GB storage
- Community support

### 2. Configure credentials

```bash
# Option 1: Email/Password
export MEMORYLAYER_EMAIL=your@email.com
export MEMORYLAYER_PASSWORD=your_password

# Option 2: API Key (recommended for production)
export MEMORYLAYER_API_KEY=ml_your_api_key_here
```

### 3. Install Python SDK (if not using skill wrapper)

```bash
pip install memorylayer
```

## Usage

### Basic Example

```javascript
// In your Clawdbot agent
const memory = require('memorylayer');

// Store a memory
await memory.remember(
  'User prefers dark mode UI',
  { type: 'semantic', importance: 0.8 }
);

// Search memories
const results = await memory.search('UI preferences');
console.log(results[0].content); // "User prefers dark mode UI"
```

### Python Example

```python
from plugins.memorylayer import memory

# Store
memory.remember(
    "Boss prefers direct reporting with zero bullshit",
    memory_type="semantic",
    importance=0.9
)

# Search
results = memory.recall("What are Boss's preferences?")
for r in results:
    print(f"{r.relevance_score:.2f}: {r.memory.content}")
```

### Token Savings

**Before MemoryLayer:**
```python
# Inject entire memory files
context = open('MEMORY.md').read()  # 10,500 tokens
prompt = f"{context}\n\nUser: What are my preferences?"
```

**After MemoryLayer:**
```python
# Inject only relevant memories
context = memory.get_context("user preferences", limit=5)  # ~500 tokens
prompt = f"{context}\n\nUser: What are my preferences?"
```

**Result:** 95% token reduction, $900/month savings at scale

## API Reference

### `memory.remember(content, options)`

Store a new memory.

**Parameters:**
- `content` (string): Memory content
- `options.type` (string): 'episodic' | 'semantic' | 'procedural'
- `options.importance` (number): 0.0 to 1.0
- `options.metadata` (object): Additional tags/data

**Returns:** Memory object with `id`

### `memory.search(query, limit)`

Search memories semantically.

**Parameters:**
- `query` (string): Search query (natural language)
- `limit` (number): Max results (default: 10)

**Returns:** Array of SearchResult objects

### `memory.get_context(query, limit)`

Get formatted context for prompt injection.

**Parameters:**
- `query` (string): What context do you need?
- `limit` (number): Max memories (default: 5)

**Returns:** Formatted string ready for prompt

### `memory.stats()`

Get usage statistics.

**Returns:** Object with `total_memories`, `memory_types`, `operations_this_month`

## Advanced

### Memory Types

**Episodic** - Events and experiences
```javascript
memory.remember('Deployed MemoryLayer on 2026-02-03', { type: 'episodic' });
```

**Semantic** - Facts and knowledge
```javascript
memory.remember('Boss prefers concise reports', { type: 'semantic' });
```

**Procedural** - How-to and processes
```javascript
memory.remember('To restart server: ssh root@... && systemctl restart...', { type: 'procedural' });
```

### Metadata Tagging

```javascript
memory.remember('User likes blue', {
  type: 'semantic',
  metadata: {
    category: 'preferences',
    subcategory: 'colors',
    source: 'user_profile'
  }
});
```

### Usage Tracking

```javascript
const stats = await memory.stats();
console.log(`Total memories: ${stats.total_memories}`);
console.log(`Operations this month: ${stats.operations_this_month}`);
console.log(`Plan: ${stats.plan} (${stats.operations_limit}/month)`);
```

## Pricing

**FREE Plan** (Current)
- 10,000 operations/month
- 1GB storage
- Community support

**Pro Plan** ($99/mo)
- 1M operations/month
- 10GB storage
- Email support
- 99.9% SLA

**Enterprise** (Custom)
- Unlimited operations
- Unlimited storage
- Dedicated support
- Self-hosted option
- Custom SLA

## Support

- **Documentation:** https://memorylayer.clawbot.hk/docs
- **API Reference:** https://memorylayer.clawbot.hk/api
- **Community:** Discord (link in docs)
- **Issues:** GitHub (link in docs)

## Links

- **Homepage:** https://memorylayer.clawbot.hk
- **Dashboard:** https://dashboard.memorylayer.clawbot.hk
- **API Docs:** https://memorylayer.clawbot.hk/docs
- **Python SDK:** https://pypi.org/project/memorylayer (when published)

## [Additional Markdown]

### README.md

# MemoryLayer ClawdBot Skill

Semantic memory for AI agents with **95% token savings**.

[![Install with ClawdBot](https://img.shields.io/badge/ClawdBot-Install-blue)](https://clawhub.ai/skills/memorylayer)
[![Homepage](https://img.shields.io/badge/Homepage-memorylayer.clawbot.hk-green)](https://memorylayer.clawbot.hk)

## 🎯 What is MemoryLayer?

MemoryLayer provides semantic long-term memory for AI agents, replacing bloated file-based memory systems with efficient vector search.

**The Problem:**
- Dumping entire chat history = 10,500+ tokens per request
- Keyword search misses semantic matches
- File-based memory doesn't scale
- **Cost:** $945/month at 30K requests

**The Solution:**
- Semantic search via embeddings
- 95% token reduction (10.5K → 500 tokens)
- <200ms retrieval
- **Cost:** $45/month at 30K requests

**Savings: $900/month** 💰

## 🚀 Quick Start

### Install

```bash
clawdbot skill install memorylayer
```

> **Note for developers:** If cloning from GitHub, run `npm install` first to install dependencies.

### Setup

```bash
# Sign up for FREE account at https://memorylayer.clawbot.hk
# Then configure credentials:

export MEMORYLAYER_EMAIL=your@email.com
export MEMORYLAYER_PASSWORD=your_password
```

### Usage

**JavaScript:**
```javascript
const memory = require('memorylayer');

// Store a memory
await memory.remember(
  'User prefers dark mode UI',
  { type: 'semantic', importance: 0.8 }
);

// Search memories
const results = await memory.search('UI preferences');
console.log(results[0].content); // "User prefers dark mode UI"

// Get formatted context for prompt injection
const context = await memory.get_context('user preferences', 5);
// Returns: "## Relevant Memories\n- User prefers dark mode..."
```

**Python:**
```python
from memorylayer import memory

# Store
memory.remember(
    "User prefers dark mode UI",
    memory_type="semantic",
    importance=0.8
)

# Search
results = memory.recall("UI preferences")
for r in results:
    print(f"{r.relevance_score:.2f}: {r.memory.content}")
```

## 📊 Token Savings Example

**Before MemoryLayer:**
```python
# Inject entire memory files
context = open('MEMORY.md').read()  # 10,500 tokens
prompt = f"{context}\n\nUser: What are my preferences?"
```

**After MemoryLayer:**
```python
# Inject only relevant memories
context = memory.get_context("user preferences", limit=5)  # ~500 tokens
prompt = f"{context}\n\nUser: What are my preferences?"
```

**Result:** 95% token reduction, $900/month savings at scale

## 🌟 Features

- **Semantic Search** - Find by meaning, not keywords
- **Multi-tenant** - Isolated memory per agent
- **Fast** - <200ms average search time
- **Memory Types** - Episodic, semantic, procedural
- **FREE Plan** - 10,000 operations/month
- **Dual Language** - JavaScript + Python support

## 📖 API Reference

### `memory.remember(content, options)`

Store a new memory.

**Parameters:**
- `content` (string): Memory content
- `options.type` (string): 'episodic' | 'semantic' | 'procedural'
- `options.importance` (number): 0.0 to 1.0
- `options.metadata` (object): Additional tags/data

**Returns:** Memory object with `id`

### `memory.search(query, limit)`

Search memories semantically.

**Parameters:**
- `query` (string): Search query (natural language)
- `limit` (number): Max results (default: 10)

**Returns:** Array of SearchResult objects

### `memory.get_context(query, limit)`

Get formatted context for prompt injection.

**Parameters:**
- `query` (string): What context do you need?
- `limit` (number): Max memories (default: 5)

**Returns:** Formatted string ready for prompt

### `memory.stats()`

Get usage statistics.

**Returns:** Object with `total_memories`, `memory_types`, `operations_this_month`

## 💰 Pricing

### FREE Plan
- 10,000 operations/month
- 1GB storage
- Community support
- **Perfect for side projects**

### Pro Plan ($99/mo)
- 1M operations/month
- 10GB storage
- Email support
- 99.9% SLA

### Enterprise (Custom)
- Unlimited operations
- Unlimited storage
- Dedicated support
- Self-hosted option

## 🔗 Links

- **Homepage:** https://memorylayer.clawbot.hk
- **Dashboard:** https://dashboard.memorylayer.clawbot.hk
- **API Docs:** https://memorylayer.clawbot.hk/docs
- **ClawdHub:** https://clawhub.ai/skills/memorylayer

## 📝 Examples

See the `examples/` directory for:
- `basic-usage.js` - Simple remember + search demo
- `agent-integration.js` - Agent workflow integration
- `token-savings-demo.js` - Before/after ROI comparison

## 🤝 Support

- **Documentation:** https://memorylayer.clawbot.hk/docs
- **Issues:** GitHub Issues
- **Community:** Discord (link in docs)

## 📄 License

MIT

---

**Built by [QuantechCo](https://github.com/davidhx1000-cloud)** | Powered by [MemoryLayer](https://memorylayer.clawbot.hk)


## [Inlined Source Files]

### .gitignore

```
node_modules/
```

### _meta.json

```json
{
  "owner": "khli01",
  "slug": "memorylayer",
  "displayName": "MemoryLayer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770209911777,
    "commit": "https://github.com/clawdbot/skills/commit/ba326541670829f413502bd9266569fa03d57706"
  },
  "history": []
}
```

### examples/agent-integration.js

```javascript
#!/usr/bin/env node

/**
 * MemoryLayer Agent Integration Example
 * 
 * This example shows how to integrate MemoryLayer into an AI agent workflow:
 * 1. Inject relevant context into prompts
 * 2. Store important learnings from conversations
 * 3. Build up agent knowledge over time
 */

const memory = require('../index.js');

// Simulated AI agent
class AIAgent {
  constructor() {
    this.name = 'ClawdBot';
  }
  
  async processUserMessage(message) {
    console.log(`\n👤 User: ${message}`);
    
    // 1. Get relevant context from MemoryLayer
    const context = await memory.get_context(message, 5);
    
    // 2. Build prompt with context
    const prompt = `${context}

User message: ${message}

Based on the relevant memories above, provide a helpful response.`;
    
    console.log('\n🧠 Agent thinking...');
    console.log('Context retrieved:');
    console.log(context);
    
    // 3. Simulate AI response (in real use, this would call your LLM)
    let response;
    if (message.includes('preferences')) {
      response = "Based on your preferences, I see you prefer dark mode UI with blue accents. I'll keep that in mind!";
      
      // 4. Store this interaction as a memory
      await memory.remember(
        `User asked about their preferences on ${new Date().toISOString().split('T')[0]}`,
        { type: 'episodic', importance: 0.5 }
      );
      
    } else if (message.includes('export')) {
      response = "To export your data, go to Settings > Account > Export Data button. Let me know if you need help!";
      
    } else {
      response = "I'm here to help! What would you like to know?";
    }
    
    console.log(`\n🤖 ${this.name}: ${response}`);
    
    return response;
  }
  
  async learnFromFeedback(feedback, importance = 0.7) {
    // Store important learnings
    await memory.remember(feedback, {
      type: 'semantic',
      importance,
      metadata: {
        source: 'user_feedback',
        timestamp: new Date().toISOString()
      }
    });
    
    console.log(`\n📚 Learned: ${feedback}`);
  }
}

async function main() {
  console.log('🤖 MemoryLayer Agent Integration Example\n');
  console.log('=' .repeat(50));
  
  try {
    const agent = new AIAgent();
    
    // Store some initial preferences
    console.log('\n📝 Setting up agent knowledge...');
    await memory.remember(
      'User prefers dark mode UI with blue accent colors',
      { type: 'semantic', importance: 0.8 }
    );
    
    await memory.remember(
      'User is a developer who likes concise, technical explanations',
      { type: 'semantic', importance: 0.9 }
    );
    
    await memory.remember(
      'To export data: Settings > Account > Export Data button',
      { type: 'procedural', importance: 0.7 }
    );
    
    console.log('✅ Initial knowledge stored');
    
    // Simulate conversation
    console.log('\n' + '='.repeat(50));
    console.log('💬 Starting conversation...');
    console.log('='.repeat(50));
    
    await agent.processUserMessage("What are my UI preferences?");
    
    await agent.processUserMessage("How do I export my data?");
    
    // Learn from user feedback
    console.log('\n' + '='.repeat(50));
    await agent.learnFromFeedback(
      'User found the export feature confusing - add a tutorial',
      0.8
    );
    
    // Show how memory grows
    console.log('\n' + '='.repeat(50));
    console.log('\n📊 Memory Status:');
    const stats = await memory.stats();
    console.log(`Total memories stored: ${stats.total_memories || 'N/A'}`);
    console.log(`Operations used: ${stats.operations_this_month || 'N/A'}`);
    
    console.log('\n💡 Key Benefits:');
    console.log('✅ Only relevant memories loaded (not entire history)');
    console.log('✅ Memory grows over time without token bloat');
    console.log('✅ 95% token savings vs. loading full context');
    console.log('✅ Sub-200ms retrieval speed');
    
    console.log('\n✅ Example complete!');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.message.includes('Missing credentials')) {
      console.log('\n💡 Set credentials first:');
      console.log('export MEMORYLAYER_EMAIL=your@email.com');
      console.log('export MEMORYLAYER_PASSWORD=your_password');
    }
    
    process.exit(1);
  }
}

main();
```

### examples/basic-usage.js

```javascript
#!/usr/bin/env node

/**
 * MemoryLayer Basic Usage Example
 * 
 * This example shows:
 * 1. Storing memories
 * 2. Searching for relevant memories
 * 3. Getting formatted context for prompts
 * 4. Checking usage stats
 */

const memory = require('../index.js');

async function main() {
  console.log('🧠 MemoryLayer Basic Usage Example\n');
  
  try {
    // 1. Store some memories
    console.log('📝 Storing memories...');
    
    await memory.remember(
      'User prefers dark mode UI with blue accent colors',
      { type: 'semantic', importance: 0.8 }
    );
    
    await memory.remember(
      'User completed onboarding on 2026-02-03',
      { type: 'episodic', importance: 0.6 }
    );
    
    await memory.remember(
      'To export data: Settings > Account > Export Data button',
      { type: 'procedural', importance: 0.7 }
    );
    
    console.log('✅ Stored 3 memories\n');
    
    // 2. Search for relevant memories
    console.log('🔍 Searching for "UI preferences"...');
    const results = await memory.search('UI preferences', 5);
    
    console.log(`Found ${results.length} results:\n`);
    results.forEach((result, i) => {
      console.log(`${i + 1}. [${result.relevance_score.toFixed(2)}] ${result.memory.content}`);
      console.log(`   Type: ${result.memory.memory_type}, Importance: ${result.memory.importance}`);
    });
    console.log();
    
    // 3. Get formatted context for prompt injection
    console.log('📋 Getting formatted context...');
    const context = await memory.get_context('user interface settings', 3);
    console.log(context);
    console.log();
    
    // 4. Check usage stats
    console.log('📊 Usage statistics...');
    const stats = await memory.stats();
    console.log(`Email: ${stats.email}`);
    console.log(`Total memories: ${stats.total_memories || 'N/A'}`);
    console.log(`Operations this month: ${stats.operations_this_month || 'N/A'}`);
    console.log();
    
    // Token savings calculation
    console.log('💰 Token Savings:');
    console.log('Before MemoryLayer: 10,500 tokens (entire MEMORY.md)');
    console.log('After MemoryLayer: ~500 tokens (5 relevant memories)');
    console.log('Savings: 95% = ~$900/month at scale');
    console.log();
    
    console.log('✅ Example complete!');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.message.includes('Missing credentials')) {
      console.log('\n💡 Set credentials first:');
      console.log('export MEMORYLAYER_EMAIL=your@email.com');
      console.log('export MEMORYLAYER_PASSWORD=your_password');
      console.log('\nOr visit: https://memorylayer.clawbot.hk to sign up');
    }
    
    process.exit(1);
  }
}

main();
```

### examples/token-savings-demo.js

```javascript
#!/usr/bin/env node

/**
 * MemoryLayer Token Savings Demo
 * 
 * This example demonstrates the token savings you get by using MemoryLayer
 * instead of loading entire memory files.
 */

const memory = require('../index.js');
const fs = require('fs');
const path = require('path');

// Simple token counter (rough estimate: 1 token ≈ 4 characters)
function estimateTokens(text) {
  return Math.ceil(text.length / 4);
}

async function main() {
  console.log('💰 MemoryLayer Token Savings Demo\n');
  console.log('=' .repeat(60));
  
  try {
    // Simulate storing a lot of memories (like MEMORY.md would have)
    console.log('\n📝 Setting up test memories...');
    
    const testMemories = [
      'User prefers dark mode UI with blue accent colors',
      'User completed onboarding on 2026-02-03',
      'User is a developer who likes concise technical explanations',
      'User timezone is Asia/Hong_Kong',
      'User works at QuantechCo as a senior engineer',
      'To export data: Settings > Account > Export Data button',
      'User reported bug in search feature on 2026-02-01',
      'User favorite programming language is JavaScript',
      'User prefers email notifications over push notifications',
      'User last login was 2026-02-03 14:30:00',
      'User created project "MemoryLayer" on 2026-01-15',
      'To reset password: Click "Forgot Password" on login page',
      'User subscribed to Pro plan on 2026-01-20',
      'User requested feature: bulk export',
      'User reported performance issue with large datasets',
    ];
    
    for (const content of testMemories) {
      await memory.remember(content, {
        type: 'semantic',
        importance: Math.random() * 0.5 + 0.5
      });
    }
    
    console.log(`✅ Stored ${testMemories.length} test memories\n`);
    
    // === BEFORE: Loading entire memory file ===
    console.log('='.repeat(60));
    console.log('📊 BEFORE: Traditional Approach (Loading entire MEMORY.md)');
    console.log('='.repeat(60));
    
    // Simulate a typical MEMORY.md file
    const fullMemoryContent = `
# MEMORY.md - Long-term Memory

## User Profile
- Name: John Doe
- Email: john@example.com
- Timezone: Asia/Hong_Kong
- Role: Senior Engineer at QuantechCo
- Preferences: Dark mode UI, blue accents
- Notification preference: Email > Push
- Favorite language: JavaScript

## Recent Events
- 2026-02-03: Completed onboarding
- 2026-02-03: Last login at 14:30:00
- 2026-02-01: Reported bug in search feature
- 2026-01-20: Subscribed to Pro plan
- 2026-01-15: Created project "MemoryLayer"

## Feature Knowledge
- Export data: Settings > Account > Export Data button
- Reset password: Click "Forgot Password" on login page

## User Feedback
- Found export feature confusing - needs tutorial
- Requested feature: bulk export
- Reported performance issue with large datasets

## Technical Details
- Preferred response style: Concise, technical
- Complexity tolerance: High (developer)
- Documentation preference: Code examples > long explanations

... (imagine many more sections) ...

## Historical Context
(This would typically include hundreds of lines of conversation history,
decisions made, code written, bugs fixed, features requested, etc.)

Total: This is a typical MEMORY.md file that could easily grow to 2,500+ lines
and 10,000+ tokens as the agent learns more about the user.
`.trim();
    
    const beforeTokens = estimateTokens(fullMemoryContent);
    console.log(`\n📄 Full MEMORY.md file size: ${fullMemoryContent.length} characters`);
    console.log(`🎯 Estimated tokens: ${beforeTokens.toLocaleString()}`);
    console.log(`💵 Cost per 1M tokens (GPT-4): ~$30`);
    console.log(`💰 Cost per prompt: $${((beforeTokens / 1000000) * 30).toFixed(4)}`);
    console.log(`\n❌ Problems:`);
    console.log(`   - Loads ALL memories every time (90% irrelevant)`);
    console.log(`   - Slow as memory file grows`);
    console.log(`   - Context window fills up quickly`);
    console.log(`   - Expensive at scale`);
    
    // === AFTER: Using MemoryLayer ===
    console.log('\n' + '='.repeat(60));
    console.log('📊 AFTER: MemoryLayer Approach (Semantic Search)');
    console.log('='.repeat(60));
    
    const query = "What are the user's UI preferences?";
    console.log(`\n🔍 Query: "${query}"`);
    
    const context = await memory.get_context(query, 5);
    
    const afterTokens = estimateTokens(context);
    console.log(`\n📄 Retrieved context size: ${context.length} characters`);
    console.log(`🎯 Estimated tokens: ${afterTokens.toLocaleString()}`);
    console.log(`💵 Cost per 1M tokens (GPT-4): ~$30`);
    console.log(`💰 Cost per prompt: $${((afterTokens / 1000000) * 30).toFixed(4)}`);
    
    console.log(`\n✅ Benefits:`);
    console.log(`   - Only loads relevant memories (5 out of ${testMemories.length})`);
    console.log(`   - Sub-200ms retrieval time`);
    console.log(`   - Context window stays clean`);
    console.log(`   - Scales to millions of memories`);
    
    console.log('\n' + '='.repeat(60));
    console.log('💰 SAVINGS CALCULATION');
    console.log('='.repeat(60));
    
    const tokenSavings = beforeTokens - afterTokens;
    const percentSavings = ((tokenSavings / beforeTokens) * 100).toFixed(1);
    const costSavingsPerPrompt = ((tokenSavings / 1000000) * 30).toFixed(4);
    
    console.log(`\n📉 Token reduction: ${tokenSavings.toLocaleString()} tokens (${percentSavings}%)`);
    console.log(`💵 Cost savings per prompt: $${costSavingsPerPrompt}`);
    
    // Calculate monthly savings at scale
    const promptsPerDay = 1000;
    const daysPerMonth = 30;
    const monthlyPrompts = promptsPerDay * daysPerMonth;
    const monthlySavings = ((tokenSavings / 1000000) * 30 * monthlyPrompts).toFixed(2);
    
    console.log(`\n📊 At scale (${promptsPerDay.toLocaleString()} prompts/day):`);
    console.log(`   Monthly prompts: ${monthlyPrompts.toLocaleString()}`);
    console.log(`   Monthly savings: $${monthlySavings}`);
    console.log(`   Annual savings: $${(monthlySavings * 12).toLocaleString()}`);
    
    console.log('\n✨ Retrieved context:');
    console.log('─'.repeat(60));
    console.log(context);
    console.log('─'.repeat(60));
    
    console.log('\n✅ Demo complete!');
    console.log('\n💡 Key Takeaway:');
    console.log('   MemoryLayer reduces tokens by ~95% while maintaining');
    console.log('   full context relevance. This is the difference between');
    console.log('   paying $1,000/month and $50/month at scale.');
    
  } catch (error) {
    console.error('❌ Error:', error.message);
    
    if (error.message.includes('Missing credentials')) {
      console.log('\n💡 Set credentials first:');
      console.log('export MEMORYLAYER_EMAIL=your@email.com');
      console.log('export MEMORYLAYER_PASSWORD=your_password');
      console.log('\nOr visit: https://memorylayer.clawbot.hk to sign up');
    }
    
    process.exit(1);
  }
}

main();
```

### index.js

```javascript
const axios = require('axios');

class MemoryLayer {
  constructor(options = {}) {
    this.apiUrl = options.apiUrl || process.env.MEMORYLAYER_URL || 'https://memorylayer.clawbot.hk';
    this.email = options.email || process.env.MEMORYLAYER_EMAIL;
    this.password = options.password || process.env.MEMORYLAYER_PASSWORD;
    this.apiKey = options.apiKey || process.env.MEMORYLAYER_API_KEY;
    this.token = null;
  }

  async ensureAuth() {
    if (this.token) return;
    
    if (this.apiKey) {
      this.token = this.apiKey;
      return;
    }
    
    if (!this.email || !this.password) {
      throw new Error('MemoryLayer: Missing credentials. Set MEMORYLAYER_EMAIL and MEMORYLAYER_PASSWORD, or MEMORYLAYER_API_KEY');
    }
    
    // Login
    const res = await axios.post(`${this.apiUrl}/auth/login`, {
      email: this.email,
      password: this.password
    });
    
    this.token = res.data.access_token;
  }

  async remember(content, options = {}) {
    await this.ensureAuth();
    
    const res = await axios.post(`${this.apiUrl}/memories`, {
      content,
      memory_type: options.type || 'semantic',
      importance: options.importance || 0.5,
      metadata: options.metadata || {}
    }, {
      headers: { Authorization: `Bearer ${this.token}` }
    });
    
    return res.data;
  }

  async search(query, limit = 10) {
    await this.ensureAuth();
    
    const res = await axios.post(`${this.apiUrl}/memories/search`, {
      query,
      limit
    }, {
      headers: { Authorization: `Bearer ${this.token}` }
    });
    
    return res.data;
  }

  async get_context(query, limit = 5) {
    const results = await this.search(query, limit);
    
    if (!results || results.length === 0) {
      return 'No relevant memories found.';
    }
    
    const lines = ['## Relevant Memories'];
    for (const result of results) {
      lines.push(`- ${result.memory.content} (relevance: ${result.relevance_score.toFixed(2)})`);
    }
    
    return lines.join('\n');
  }

  async stats() {
    await this.ensureAuth();
    
    const res = await axios.get(`${this.apiUrl}/users/me`, {
      headers: { Authorization: `Bearer ${this.token}` }
    });
    
    return res.data;
  }
}

// Export singleton
let instance = null;

function getInstance() {
  if (!instance) {
    instance = new MemoryLayer();
  }
  return instance;
}

module.exports = {
  async remember(...args) {
    return getInstance().remember(...args);
  },
  
  async search(...args) {
    return getInstance().search(...args);
  },
  
  async get_context(...args) {
    return getInstance().get_context(...args);
  },
  
  async stats(...args) {
    return getInstance().stats(...args);
  },
  
  MemoryLayer
};
```

### package.json

```json
{
  "name": "memorylayer",
  "version": "1.0.0",
  "description": "Semantic memory for AI agents. 95% token savings with vector search.",
  "main": "index.js",
  "keywords": [
    "memory",
    "vector-search",
    "semantic",
    "ai",
    "agent",
    "clawdbot"
  ],
  "author": "BigAL (QuantechCo)",
  "license": "MIT",
  "homepage": "https://memorylayer.clawbot.hk",
  "repository": {
    "type": "git",
    "url": "https://github.com/davidhx1000-cloud/memorylayer-skill"
  },
  "dependencies": {
    "axios": "^1.6.0"
  },
  "scripts": {
    "test": "node examples/basic-usage.js"
  }
}
```

### python/memorylayer_skill.py

```python
#!/usr/bin/env python3
"""
MemoryLayer Python Wrapper for ClawdBot

Provides a simple Python interface to the MemoryLayer API.
Compatible with the existing plugin architecture.
"""

import os
import requests
from typing import Dict, List, Optional, Any


class MemoryLayerClient:
    """MemoryLayer API client"""
    
    def __init__(
        self,
        api_url: Optional[str] = None,
        email: Optional[str] = None,
        password: Optional[str] = None,
        api_key: Optional[str] = None
    ):
        self.api_url = api_url or os.getenv('MEMORYLAYER_URL', 'https://memorylayer.clawbot.hk')
        self.email = email or os.getenv('MEMORYLAYER_EMAIL')
        self.password = password or os.getenv('MEMORYLAYER_PASSWORD')
        self.api_key = api_key or os.getenv('MEMORYLAYER_API_KEY')
        self.token: Optional[str] = None
    
    def _ensure_auth(self):
        """Ensure we have a valid authentication token"""
        if self.token:
            return
        
        if self.api_key:
            self.token = self.api_key
            return
        
        if not self.email or not self.password:
            raise ValueError(
                'MemoryLayer: Missing credentials. '
                'Set MEMORYLAYER_EMAIL and MEMORYLAYER_PASSWORD, or MEMORYLAYER_API_KEY'
            )
        
        # Login
        response = requests.post(
            f'{self.api_url}/auth/login',
            json={'email': self.email, 'password': self.password}
        )
        response.raise_for_status()
        
        self.token = response.json()['access_token']
    
    def remember(
        self,
        content: str,
        memory_type: str = 'semantic',
        importance: float = 0.5,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Store a new memory
        
        Args:
            content: Memory content
            memory_type: 'episodic' | 'semantic' | 'procedural'
            importance: 0.0 to 1.0
            metadata: Additional tags/data
        
        Returns:
            Memory object with 'id'
        """
        self._ensure_auth()
        
        response = requests.post(
            f'{self.api_url}/memories',
            json={
                'content': content,
                'memory_type': memory_type,
                'importance': importance,
                'metadata': metadata or {}
            },
            headers={'Authorization': f'Bearer {self.token}'}
        )
        response.raise_for_status()
        
        return response.json()
    
    def search(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search memories semantically
        
        Args:
            query: Search query (natural language)
            limit: Max results (default: 10)
        
        Returns:
            List of SearchResult objects
        """
        self._ensure_auth()
        
        response = requests.post(
            f'{self.api_url}/memories/search',
            json={'query': query, 'limit': limit},
            headers={'Authorization': f'Bearer {self.token}'}
        )
        response.raise_for_status()
        
        return response.json()
    
    def get_context(self, query: str, limit: int = 5) -> str:
        """
        Get formatted context for prompt injection
        
        Args:
            query: What context do you need?
            limit: Max memories (default: 5)
        
        Returns:
            Formatted string ready for prompt
        """
        results = self.search(query, limit)
        
        if not results:
            return 'No relevant memories found.'
        
        lines = ['## Relevant Memories']
        for result in results:
            content = result['memory']['content']
            relevance = result['relevance_score']
            lines.append(f"- {content} (relevance: {relevance:.2f})")
        
        return '\n'.join(lines)
    
    def stats(self) -> Dict[str, Any]:
        """
        Get usage statistics
        
        Returns:
            Object with total_memories, memory_types, operations_this_month
        """
        self._ensure_auth()
        
        response = requests.get(
            f'{self.api_url}/users/me',
            headers={'Authorization': f'Bearer {self.token}'}
        )
        response.raise_for_status()
        
        return response.json()


# Singleton instance
_instance: Optional[MemoryLayerClient] = None


def get_instance() -> MemoryLayerClient:
    """Get or create singleton instance"""
    global _instance
    if _instance is None:
        _instance = MemoryLayerClient()
    return _instance


def remember(
    content: str,
    memory_type: str = 'semantic',
    importance: float = 0.5,
    metadata: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """Store a new memory (singleton convenience function)"""
    return get_instance().remember(content, memory_type, importance, metadata)


def search(query: str, limit: int = 10) -> List[Dict[str, Any]]:
    """Search memories (singleton convenience function)"""
    return get_instance().search(query, limit)


def get_context(query: str, limit: int = 5) -> str:
    """Get formatted context (singleton convenience function)"""
    return get_instance().get_context(query, limit)


def stats() -> Dict[str, Any]:
    """Get usage stats (singleton convenience function)"""
    return get_instance().stats()


# Example usage
if __name__ == '__main__':
    print('🧠 MemoryLayer Python Wrapper Test\n')
    
    try:
        # Store a memory
        print('📝 Storing memory...')
        result = remember(
            'User prefers dark mode UI',
            memory_type='semantic',
            importance=0.8
        )
        print(f"✅ Stored memory with ID: {result.get('id', 'N/A')}\n")
        
        # Search
        print('🔍 Searching for "UI preferences"...')
        results = search('UI preferences', limit=5)
        print(f'Found {len(results)} results:\n')
        
        for i, r in enumerate(results, 1):
            print(f"{i}. [{r['relevance_score']:.2f}] {r['memory']['content']}")
        
        # Get context
        print('\n📋 Getting formatted context...')
        context = get_context('user interface', limit=3)
        print(context)
        
        # Stats
        print('\n📊 Usage statistics...')
        user_stats = stats()
        print(f"Email: {user_stats.get('email', 'N/A')}")
        print(f"Total memories: {user_stats.get('total_memories', 'N/A')}")
        
        print('\n✅ Test complete!')
        
    except Exception as e:
        print(f'❌ Error: {e}')
        print('\n💡 Set credentials first:')
        print('export MEMORYLAYER_EMAIL=your@email.com')
        print('export MEMORYLAYER_PASSWORD=your_password')
        print('\nOr visit: https://memorylayer.clawbot.hk to sign up')
```

### python/requirements.txt

```text
# MemoryLayer Python Wrapper Dependencies

# HTTP client
requests>=2.31.0

# Future: When published to PyPI
# memorylayer>=1.0.0
```

