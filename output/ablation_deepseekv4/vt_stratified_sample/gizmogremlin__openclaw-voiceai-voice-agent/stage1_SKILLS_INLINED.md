---
name: voice.ai-voice-agents
title: "Voice.ai Voice Agents"
description: >
  Create, manage, and deploy Voice.ai conversational AI agents.
  Use when the user wants to work with voice agents, list their agents, create new ones, or manage agent configurations.
---

# Voice.ai Agents

Build the best conversational AI voice agents with Voice.ai's Agent API.

## ✨ Features

- **Agent Management** - Create, update, and delete voice agents
- **One-Click Deploy** - Deploy agents for phone calls instantly
- **Knowledge Base** - RAG-powered agents with custom knowledge
- **MCP Integration** - Connect agents to external tools via MCP
- **Phone Numbers** - Manage inbound/outbound phone numbers
- **Analytics** - Track call history and agent performance

## ⚙️ Configuration

### Get Your API Key

1. Go to [Voice.ai Developer Dashboard](https://voice.ai/app/dashboard/developers)
2. Sign in or create an account
3. Generate a new API key
4. Copy and save it securely

### Set Up Authentication (3 Methods)

**Method 1: Environment Variable (Recommended)**
```bash
export VOICE_AI_API_KEY="your-api-key-here"
```

**Method 2: .env File**
```bash
# Create .env file in project root
echo 'VOICE_AI_API_KEY=your-api-key-here' >> .env
```

**Method 3: OpenClaw Config**
```json
{
  "skills": {
    "voice.ai-voice-agents": {
      "api_key": "your-api-key-here"
    }
  }
}
```

## 🔐 Before Any Operation

> **Important:** Always verify authentication before running any commands.

```bash
# 1. Check if API key is set
echo $VOICE_AI_API_KEY

# 2. Test connection (list agents)
node scripts/agent.js list

# 3. If errors, re-export your key
export VOICE_AI_API_KEY="your-api-key-here"
```

### Silent Initialization
The SDK automatically initializes when you run any command. No manual setup required after setting the API key.

## 🚀 Quick Start

```bash
export VOICE_AI_API_KEY="your-api-key"

# Create an agent
node scripts/agent.js create --name "Support Bot" --prompt "You are a helpful assistant"

# List all agents
node scripts/agent.js list

# Deploy an agent
node scripts/agent.js deploy --id <agent_id>
```

## 🤖 Agent Configuration

| Parameter              | Default | Description                          |
|------------------------|---------|--------------------------------------|
| llm_model              | gemini-2.5-flash-lite | LLM model for responses |
| llm_temperature        | 0.7     | Response creativity (0-2)            |
| max_call_duration      | 900     | Max call length in seconds           |
| allow_interruptions    | true    | Let users interrupt agent            |
| auto_noise_reduction   | true    | Filter background noise              |

## 🎙️ TTS Voice Settings

| Parameter   | Default | Description                    |
|-------------|---------|--------------------------------|
| voice_id    | -       | Voice ID for agent speech      |
| model       | auto    | TTS model (auto-selected)      |
| language    | en      | Language code                  |
| temperature | 1.0     | Voice expressiveness (0-2)     |
| top_p       | 0.8     | Sampling parameter (0-1)       |

## 🌍 Supported Languages

`auto`, `en`, `ca`, `sv`, `es`, `fr`, `de`, `it`, `pt`, `pl`, `ru`, `nl`

## 💻 CLI Usage

```bash
# Create a new agent
node scripts/agent.js create --name "My Agent" --prompt "System prompt here" --greeting "Hello!"

# List all agents
node scripts/agent.js list

# Get agent details
node scripts/agent.js get --id <agent_id>

# Update an agent
node scripts/agent.js update --id <agent_id> --prompt "New prompt"

# Deploy an agent
node scripts/agent.js deploy --id <agent_id>

# Pause an agent
node scripts/agent.js pause --id <agent_id>

# Delete an agent
node scripts/agent.js delete --id <agent_id>
```

## 🤖 OpenClaw Integration

### JSON Configuration

```json
{
  "name": "voice.ai-voice-agents",
  "enabled": true,
  "config": {
    "api_key": "${VOICE_AI_API_KEY}",
    "default_model": "gemini-2.5-flash-lite",
    "auto_deploy": false
  }
}
```

### Chat Triggers

OpenClaw automatically activates this skill when you mention:
- "voice agent", "voice bot", "phone agent"
- "create agent", "deploy agent", "list agents"
- "Voice.ai", "voice ai"

## 🗣️ User-Friendly Language

| When User Says... | Skill Does... |
|-------------------|---------------|
| "Create a support agent" | Creates agent with support-focused prompt |
| "Show my agents" | Lists all agents with status |
| "Deploy the agent" | Deploys agent for phone calls |
| "Update the greeting" | Updates agent greeting message |
| "Delete the test agent" | Deletes specified agent |
| "What agents do I have?" | Lists agents in friendly format |
| "Make an FAQ bot" | Creates agent with FAQ template |
| "Connect to my MCP server" | Configures MCP integration |

## 📁 Project Files

```
voice-ai-agents/
├── SKILL.md                    # This documentation
├── voice-ai-agents.yaml        # Skill configuration
├── voice-ai-agents-sdk.js      # JavaScript SDK
└── scripts/
    └── agent.js                # CLI tool
```

| File | Purpose |
|------|---------|
| `SKILL.md` | Documentation and OpenClaw skill definition |
| `voice-ai-agents.yaml` | API config, models, defaults |
| `voice-ai-agents-sdk.js` | Full SDK with all API methods |
| `scripts/agent.js` | Command-line interface |

## ❌ Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `401 Unauthorized` | Invalid or missing API key | Check `VOICE_AI_API_KEY` is set correctly |
| `403 Forbidden` | API key lacks permissions | Generate new key with proper scopes |
| `404 Not Found` | Agent ID doesn't exist | Run `list` to get valid agent IDs |
| `429 Too Many Requests` | Rate limit exceeded | Wait 60 seconds and retry |
| `500 Server Error` | Voice.ai API issue | Check [status page](https://status.voice.ai) |
| `ENOTFOUND` | Network error | Check internet connection |
| `Agent not deployed` | Agent exists but not active | Run `deploy --id <agent_id>` |

### Graceful Error Messages

The SDK provides user-friendly error messages:
```
❌ Authentication failed. Please check your API key.
   Get one at: https://voice.ai/app/dashboard/developers

❌ Agent "support-bot" not found. 
   Run 'node scripts/agent.js list' to see available agents.

❌ Rate limit reached. Please wait 60 seconds before retrying.
```

## 📝 Triggers

These phrases activate the Voice.ai Agents skill in OpenClaw:

| Category | Trigger Phrases |
|----------|-----------------|
| **Create** | "create voice agent", "make a phone bot", "new agent" |
| **List** | "show agents", "list my agents", "what agents exist" |
| **Deploy** | "deploy agent", "activate agent", "start the bot" |
| **Update** | "update agent", "change prompt", "edit greeting" |
| **Delete** | "delete agent", "remove bot", "destroy agent" |
| **Info** | "agent details", "show agent", "get agent info" |

## 🔗 MCP Server Integration

Connect your agent to external tools:

```javascript
const agent = await client.createAgent({
  name: "MCP Agent",
  config: {
    prompt: "You can use tools to help users",
    mcp_servers: [{
      name: "my-tools",
      url: "https://my-server.com/mcp",
      auth_type: "bearer_token",
      auth_token: "secret"
    }]
  }
});
```

## 📚 Knowledge Base (RAG)

Add custom knowledge to your agent:

```bash
# Create agent with knowledge base
node scripts/agent.js create --name "FAQ Bot" --kb-id 123
```

## 🔗 Links

- [Get API Key](https://voice.ai/app/dashboard/developers) ← Start here!
- [Voice Agents Guide](https://voice.ai/docs/guides/voice-agents/quickstart)
- [Agent API Reference](https://voice.ai/docs/api-reference/agent-management/create-agent)
- [Status Page](https://status.voice.ai)

## 📋 Changelog

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-01-31 | Initial release with full agent management |

---

Made with ❤️ by [Nick Gill](https://github.com/gizmoGremlin)

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gizmogremlin",
  "slug": "openclaw-voiceai-voice-agent",
  "displayName": "Voice.Ai Voice Agents",
  "latest": {
    "version": "0.1.4",
    "publishedAt": 1769869257452,
    "commit": "https://github.com/clawdbot/skills/commit/17d378734ca70fc35049227297f26c0ee2bb35ac"
  },
  "history": [
    {
      "version": "0.1.3",
      "publishedAt": 1769864921292,
      "commit": "https://github.com/clawdbot/skills/commit/a369a291cc8bf749e26254ca7defbd49557e44b0"
    }
  ]
}
```

### scripts/agent.js

```javascript
#!/usr/bin/env node
/**
 * Voice.ai Agents CLI
 * 
 * Command-line interface for managing Voice.ai conversational AI agents.
 * 
 * Usage:
 *   node agent.js <command> [options]
 * 
 * Commands:
 *   create   - Create a new agent
 *   list     - List all agents
 *   get      - Get agent details
 *   update   - Update an agent
 *   deploy   - Deploy an agent
 *   pause    - Pause an agent
 *   delete   - Delete an agent
 * 
 * @author Nick Gill (https://github.com/gizmoGremlin)
 */

const VoiceAIAgents = require('../voice-ai-agents-sdk');
const fs = require('fs');

// Parse command line arguments
function parseArgs(args) {
  const result = { _: [] };
  for (let i = 0; i < args.length; i++) {
    if (args[i].startsWith('--')) {
      const key = args[i].slice(2);
      const next = args[i + 1];
      if (next && !next.startsWith('--')) {
        result[key] = next;
        i++;
      } else {
        result[key] = true;
      }
    } else {
      result._.push(args[i]);
    }
  }
  return result;
}

// Print help
function printHelp() {
  console.log(`
Voice.ai Agents CLI

Usage: node agent.js <command> [options]

Commands:
  create    Create a new agent
  list      List all agents
  get       Get agent details
  update    Update an agent
  deploy    Deploy an agent for calls
  pause     Pause an agent
  delete    Delete an agent

Options:
  --id <agent_id>       Agent ID (for get/update/deploy/pause/delete)
  --name <name>         Agent name (for create/update)
  --prompt <text>       System prompt (for create/update)
  --greeting <text>     Initial greeting (for create/update)
  --voice-id <id>       Voice ID for TTS
  --language <code>     Language code (en, es, fr, etc.)
  --kb-id <id>          Knowledge base ID
  --help                Show this help

Environment:
  VOICE_AI_API_KEY      Your Voice.ai API key (required)

Examples:
  # Create a new agent
  node agent.js create --name "Support Bot" --prompt "You help customers"

  # List all agents
  node agent.js list

  # Deploy an agent
  node agent.js deploy --id abc123

  # Update an agent's prompt
  node agent.js update --id abc123 --prompt "New system prompt"
`);
}

// Main CLI function
async function main() {
  const args = parseArgs(process.argv.slice(2));
  const command = args._[0];

  if (args.help || !command) {
    printHelp();
    process.exit(command ? 0 : 1);
  }

  // Check for API key
  const apiKey = process.env.VOICE_AI_API_KEY;
  if (!apiKey) {
    console.error('Error: VOICE_AI_API_KEY environment variable is required');
    console.error('Get your API key at: https://voice.ai/app/dashboard/developers');
    process.exit(1);
  }

  const client = new VoiceAIAgents(apiKey);

  try {
    switch (command) {
      case 'create': {
        if (!args.name) {
          console.error('Error: --name is required for create');
          process.exit(1);
        }
        
        const config = VoiceAIAgents.createConfig({
          prompt: args.prompt || 'You are a helpful assistant.',
          greeting: args.greeting || 'Hello! How can I help you today?',
          voice_id: args['voice-id'],
          language: args.language || 'en'
        });

        const agent = await client.createAgent({
          name: args.name,
          config: config,
          kb_id: args['kb-id'] ? parseInt(args['kb-id']) : undefined
        });

        console.log('✅ Agent created successfully!\n');
        console.log(`ID:     ${agent.agent_id}`);
        console.log(`Name:   ${agent.name}`);
        console.log(`Status: ${agent.status}`);
        break;
      }

      case 'list': {
        const agents = await client.listAgents();
        
        if (!agents || agents.length === 0) {
          console.log('No agents found.');
          break;
        }

        console.log('Your agents:\n');
        console.log('ID                                    Name                 Status');
        console.log('─'.repeat(70));
        
        for (const agent of agents) {
          const id = agent.agent_id.padEnd(36);
          const name = (agent.name || 'Unnamed').slice(0, 20).padEnd(20);
          const status = agent.status || 'unknown';
          console.log(`${id}  ${name} ${status}`);
        }
        break;
      }

      case 'get': {
        if (!args.id) {
          console.error('Error: --id is required');
          process.exit(1);
        }

        const agent = await client.getAgent(args.id);
        console.log(JSON.stringify(agent, null, 2));
        break;
      }

      case 'update': {
        if (!args.id) {
          console.error('Error: --id is required');
          process.exit(1);
        }

        const updates = {};
        if (args.name) updates.name = args.name;
        if (args.prompt || args.greeting || args['voice-id'] || args.language) {
          updates.config = {};
          if (args.prompt) updates.config.prompt = args.prompt;
          if (args.greeting) updates.config.greeting = args.greeting;
          if (args['voice-id'] || args.language) {
            updates.config.tts_params = {};
            if (args['voice-id']) updates.config.tts_params.voice_id = args['voice-id'];
            if (args.language) updates.config.tts_params.language = args.language;
          }
        }

        const agent = await client.updateAgent(args.id, updates);
        console.log('✅ Agent updated successfully!');
        console.log(`Name:   ${agent.name}`);
        console.log(`Status: ${agent.status}`);
        break;
      }

      case 'deploy': {
        if (!args.id) {
          console.error('Error: --id is required');
          process.exit(1);
        }

        const result = await client.deployAgent(args.id);
        console.log('🚀 Agent deployed successfully!\n');
        console.log(`Message: ${result.message}`);
        if (result.sip_status) {
          console.log(`SIP Status: ${result.sip_status}`);
        }
        break;
      }

      case 'pause': {
        if (!args.id) {
          console.error('Error: --id is required');
          process.exit(1);
        }

        const agent = await client.pauseAgent(args.id);
        console.log('⏸️  Agent paused successfully!');
        console.log(`Status: ${agent.status}`);
        break;
      }

      case 'delete': {
        if (!args.id) {
          console.error('Error: --id is required');
          process.exit(1);
        }

        await client.deleteAgent(args.id);
        console.log('🗑️  Agent deleted successfully!');
        break;
      }

      default:
        console.error(`Unknown command: ${command}`);
        printHelp();
        process.exit(1);
    }
  } catch (error) {
    console.error(`Error: ${error.message}`);
    if (error.details) {
      console.error('Details:', JSON.stringify(error.details, null, 2));
    }
    process.exit(1);
  }
}

main();
```

### voice-ai-agents-sdk.js

```javascript
/**
 * Voice.ai Agents SDK
 * 
 * Create, manage, and deploy conversational AI voice agents.
 * 
 * @version 1.0.0
 * @author Nick Gill (https://github.com/gizmoGremlin)
 * @license MIT
 */

const https = require('https');
const http = require('http');

// ============================================================================
// Constants
// ============================================================================

const API_BASE_URL = 'https://dev.voice.ai';
const API_VERSION = 'v1';

const AGENT_STATUS = {
  PAUSED: 'paused',
  DEPLOYED: 'deployed',
  ERROR: 'error'
};

const LLM_MODELS = {
  GEMINI_FLASH_LITE: 'gemini-2.5-flash-lite',
  GEMINI_FLASH: 'gemini-2.5-flash',
  GEMINI_PRO: 'gemini-2.5-pro'
};

const TTS_MODELS = {
  ENGLISH_LATEST: 'voiceai-tts-v1-latest',
  ENGLISH_STABLE: 'voiceai-tts-v1-2025-12-19',
  MULTILINGUAL_LATEST: 'voiceai-tts-multilingual-v1-latest',
  MULTILINGUAL_STABLE: 'voiceai-tts-multilingual-v1-2025-01-14'
};

const LANGUAGES = ['auto', 'en', 'ca', 'sv', 'es', 'fr', 'de', 'it', 'pt', 'pl', 'ru', 'nl'];

const MCP_AUTH_TYPES = {
  NONE: 'none',
  BEARER_TOKEN: 'bearer_token',
  API_KEY: 'api_key',
  CUSTOM_HEADERS: 'custom_headers'
};

// ============================================================================
// Error Classes
// ============================================================================

class VoiceAIAgentError extends Error {
  constructor(message, statusCode = null, response = null) {
    super(message);
    this.name = 'VoiceAIAgentError';
    this.statusCode = statusCode;
    this.response = response;
  }
}

class AuthenticationError extends VoiceAIAgentError {
  constructor(message = 'Invalid or missing API key') {
    super(message, 401);
    this.name = 'AuthenticationError';
  }
}

class ValidationError extends VoiceAIAgentError {
  constructor(message, details = null) {
    super(message, 422);
    this.name = 'ValidationError';
    this.details = details;
  }
}

class NotFoundError extends VoiceAIAgentError {
  constructor(message = 'Resource not found') {
    super(message, 404);
    this.name = 'NotFoundError';
  }
}

// ============================================================================
// VoiceAIAgents Client
// ============================================================================

class VoiceAIAgents {
  /**
   * Create a new VoiceAIAgents client
   * @param {string} apiKey - Voice.ai API key
   * @param {Object} options - Configuration options
   * @param {string} options.baseUrl - API base URL (default: https://dev.voice.ai)
   * @param {number} options.timeout - Request timeout in ms (default: 30000)
   */
  constructor(apiKey, options = {}) {
    if (!apiKey) {
      throw new AuthenticationError('API key is required');
    }
    
    this.apiKey = apiKey;
    this.baseUrl = options.baseUrl || API_BASE_URL;
    this.timeout = options.timeout || 30000;
  }

  // ==========================================================================
  // Private Methods
  // ==========================================================================

  /**
   * Make an HTTP request to the API
   * @private
   */
  _request(method, path, body = null) {
    return new Promise((resolve, reject) => {
      const url = new URL(`/api/${API_VERSION}${path}`, this.baseUrl);
      const isHttps = url.protocol === 'https:';
      const httpModule = isHttps ? https : http;

      const options = {
        hostname: url.hostname,
        port: url.port || (isHttps ? 443 : 80),
        path: url.pathname + url.search,
        method: method,
        headers: {
          'Authorization': `Bearer ${this.apiKey}`,
          'Content-Type': 'application/json',
          'Accept': 'application/json'
        },
        timeout: this.timeout
      };

      const req = httpModule.request(options, (res) => {
        let data = '';
        
        res.on('data', chunk => data += chunk);
        res.on('end', () => {
          try {
            const parsed = data ? JSON.parse(data) : {};
            
            if (res.statusCode >= 400) {
              const error = this._handleErrorResponse(res.statusCode, parsed);
              reject(error);
            } else {
              resolve(parsed);
            }
          } catch (e) {
            if (res.statusCode >= 400) {
              reject(new VoiceAIAgentError(`Request failed with status ${res.statusCode}`, res.statusCode));
            } else {
              resolve(data);
            }
          }
        });
      });

      req.on('error', reject);
      req.on('timeout', () => {
        req.destroy();
        reject(new VoiceAIAgentError('Request timeout'));
      });

      if (body) {
        req.write(JSON.stringify(body));
      }
      
      req.end();
    });
  }

  /**
   * Handle error responses
   * @private
   */
  _handleErrorResponse(statusCode, response) {
    const message = response.error || response.detail || 'Unknown error';
    
    switch (statusCode) {
      case 401:
        return new AuthenticationError(message);
      case 404:
        return new NotFoundError(message);
      case 422:
        return new ValidationError(message, response.detail);
      default:
        return new VoiceAIAgentError(message, statusCode, response);
    }
  }

  // ==========================================================================
  // Agent Management
  // ==========================================================================

  /**
   * Create a new agent
   * @param {Object} params - Agent parameters
   * @param {string} params.name - Agent name (required)
   * @param {Object} params.config - Agent configuration
   * @param {string} params.config.prompt - System prompt
   * @param {string} params.config.greeting - Initial greeting
   * @param {number} params.config.llm_temperature - LLM temperature (0-2)
   * @param {string} params.config.llm_model - LLM model
   * @param {Object} params.config.tts_params - TTS configuration
   * @param {Array} params.config.mcp_servers - MCP server configurations
   * @param {number} params.kb_id - Knowledge base ID (optional)
   * @returns {Promise<Object>} Created agent
   */
  async createAgent(params) {
    if (!params.name) {
      throw new ValidationError('Agent name is required');
    }
    if (!params.config) {
      throw new ValidationError('Agent config is required');
    }

    return this._request('POST', '/agent/', {
      name: params.name,
      config: params.config,
      kb_id: params.kb_id
    });
  }

  /**
   * List all agents
   * @returns {Promise<Array>} List of agents
   */
  async listAgents() {
    return this._request('GET', '/agent/');
  }

  /**
   * Get agent by ID
   * @param {string} agentId - Agent ID
   * @returns {Promise<Object>} Agent details
   */
  async getAgent(agentId) {
    if (!agentId) {
      throw new ValidationError('Agent ID is required');
    }
    return this._request('GET', `/agent/${agentId}`);
  }

  /**
   * Update an agent
   * @param {string} agentId - Agent ID
   * @param {Object} params - Update parameters
   * @returns {Promise<Object>} Updated agent
   */
  async updateAgent(agentId, params) {
    if (!agentId) {
      throw new ValidationError('Agent ID is required');
    }
    return this._request('PUT', `/agent/${agentId}`, params);
  }

  /**
   * Delete (disable) an agent
   * Agent must be paused before being deleted.
   * Disabled agents are automatically deleted after a grace period.
   * @param {string} agentId - Agent ID
   * @returns {Promise<Object>} Deletion confirmation with agent details
   */
  async deleteAgent(agentId) {
    if (!agentId) {
      throw new ValidationError('Agent ID is required');
    }
    return this._request('POST', `/agent/${agentId}/disable`);
  }

  /**
   * Deploy an agent (prepare for phone calls)
   * @param {string} agentId - Agent ID
   * @returns {Promise<Object>} Deployment response with SIP status
   */
  async deployAgent(agentId) {
    if (!agentId) {
      throw new ValidationError('Agent ID is required');
    }
    return this._request('POST', `/agent/${agentId}/deploy`);
  }

  /**
   * Pause an agent
   * @param {string} agentId - Agent ID
   * @returns {Promise<Object>} Updated agent
   */
  async pauseAgent(agentId) {
    if (!agentId) {
      throw new ValidationError('Agent ID is required');
    }
    return this._request('POST', `/agent/${agentId}/pause`);
  }

  // ==========================================================================
  // Knowledge Base
  // ==========================================================================

  /**
   * List knowledge bases
   * @returns {Promise<Array>} List of knowledge bases
   */
  async listKnowledgeBases() {
    return this._request('GET', '/knowledge-base/');
  }

  /**
   * Create a knowledge base
   * @param {Object} params - Knowledge base parameters
   * @param {string} params.name - Knowledge base name
   * @param {string} params.description - Description
   * @returns {Promise<Object>} Created knowledge base
   */
  async createKnowledgeBase(params) {
    return this._request('POST', '/knowledge-base/', params);
  }

  /**
   * Get knowledge base by ID
   * @param {number} kbId - Knowledge base ID
   * @returns {Promise<Object>} Knowledge base details
   */
  async getKnowledgeBase(kbId) {
    return this._request('GET', `/knowledge-base/${kbId}`);
  }

  /**
   * Delete a knowledge base
   * @param {number} kbId - Knowledge base ID
   * @returns {Promise<Object>} Deletion confirmation
   */
  async deleteKnowledgeBase(kbId) {
    return this._request('DELETE', `/knowledge-base/${kbId}`);
  }

  // ==========================================================================
  // Phone Number Management
  // ==========================================================================

  /**
   * List available phone numbers
   * @returns {Promise<Array>} List of phone numbers
   */
  async listPhoneNumbers() {
    return this._request('GET', '/phone-numbers/');
  }

  /**
   * Search for available phone numbers
   * @param {Object} params - Search parameters
   * @param {string} params.country - Country code
   * @param {string} params.area_code - Area code
   * @returns {Promise<Array>} Available phone numbers
   */
  async searchPhoneNumbers(params = {}) {
    const query = new URLSearchParams(params).toString();
    return this._request('GET', `/phone-numbers/search?${query}`);
  }

  /**
   * Assign a phone number to an agent
   * @param {string} phoneNumber - Phone number in E.164 format
   * @param {string} agentId - Agent ID
   * @returns {Promise<Object>} Assignment confirmation
   */
  async assignPhoneNumber(phoneNumber, agentId) {
    return this._request('POST', '/phone-numbers/assign', {
      phone_number: phoneNumber,
      agent_id: agentId
    });
  }

  /**
   * Release a phone number
   * @param {string} phoneNumber - Phone number to release
   * @returns {Promise<Object>} Release confirmation
   */
  async releasePhoneNumber(phoneNumber) {
    return this._request('POST', '/phone-numbers/release', {
      phone_number: phoneNumber
    });
  }

  // ==========================================================================
  // Analytics
  // ==========================================================================

  /**
   * Get call history for an agent
   * @param {string} agentId - Agent ID
   * @param {Object} params - Query parameters
   * @param {number} params.limit - Number of results
   * @param {number} params.offset - Offset for pagination
   * @returns {Promise<Array>} Call history
   */
  async getCallHistory(agentId, params = {}) {
    const query = new URLSearchParams(params).toString();
    return this._request('GET', `/agent/${agentId}/calls?${query}`);
  }

  /**
   * Get call details
   * @param {string} callId - Call ID
   * @returns {Promise<Object>} Call details
   */
  async getCall(callId) {
    return this._request('GET', `/calls/${callId}`);
  }

  /**
   * Get agent statistics
   * @param {string} agentId - Agent ID
   * @param {Object} params - Query parameters
   * @returns {Promise<Object>} Agent statistics
   */
  async getAgentStats(agentId, params = {}) {
    const query = new URLSearchParams(params).toString();
    return this._request('GET', `/agent/${agentId}/stats?${query}`);
  }

  // ==========================================================================
  // Helper Methods
  // ==========================================================================

  /**
   * Create default agent configuration
   * @param {Object} overrides - Configuration overrides
   * @returns {Object} Agent configuration
   */
  static createConfig(overrides = {}) {
    return {
      prompt: overrides.prompt || 'You are a helpful assistant.',
      greeting: overrides.greeting || 'Hello! How can I help you today?',
      llm_model: overrides.llm_model || LLM_MODELS.GEMINI_FLASH_LITE,
      llm_temperature: overrides.llm_temperature ?? 0.7,
      max_call_duration_seconds: overrides.max_call_duration_seconds ?? 900,
      allow_interruptions: overrides.allow_interruptions ?? true,
      auto_noise_reduction: overrides.auto_noise_reduction ?? true,
      tts_params: {
        voice_id: overrides.voice_id,
        language: overrides.language || 'en',
        temperature: overrides.tts_temperature ?? 1.0,
        top_p: overrides.top_p ?? 0.8,
        ...overrides.tts_params
      },
      mcp_servers: overrides.mcp_servers || [],
      ...overrides
    };
  }

  /**
   * Create MCP server configuration
   * @param {Object} params - Server parameters
   * @returns {Object} MCP server config
   */
  static createMCPServer(params) {
    return {
      name: params.name,
      description: params.description,
      url: params.url,
      auth_type: params.auth_type || MCP_AUTH_TYPES.NONE,
      auth_token: params.auth_token,
      headers: params.headers
    };
  }
}

// ============================================================================
// Exports
// ============================================================================

module.exports = VoiceAIAgents;
module.exports.VoiceAIAgents = VoiceAIAgents;
module.exports.VoiceAIAgentError = VoiceAIAgentError;
module.exports.AuthenticationError = AuthenticationError;
module.exports.ValidationError = ValidationError;
module.exports.NotFoundError = NotFoundError;

// Constants
module.exports.API_BASE_URL = API_BASE_URL;
module.exports.AGENT_STATUS = AGENT_STATUS;
module.exports.LLM_MODELS = LLM_MODELS;
module.exports.TTS_MODELS = TTS_MODELS;
module.exports.LANGUAGES = LANGUAGES;
module.exports.MCP_AUTH_TYPES = MCP_AUTH_TYPES;
```

### voice-ai-agents.yaml

```yaml
# ============================================================================
# Voice.ai Agents Skill
# ============================================================================
# Create, manage, and deploy conversational AI voice agents using Voice.ai API.
#
# Version: 1.0.0
# Author: Nick Gill (https://github.com/gizmoGremlin)
# License: MIT
# Documentation: https://voice.ai/docs/guides/voice-agents/quickstart
# ============================================================================

skill:
  name: voice.ai-voice-agents
  display_name: "Voice.ai Voice Agents"
  description: |
    Create, manage, and deploy Voice.ai conversational AI agents.
    Features include agent management, one-click deployment, knowledge base (RAG),
    MCP integration, phone number management, and analytics.
  version: "1.0.0"
  author: "Nick Gill (https://github.com/gizmoGremlin)"
  icon: "🤖"
  category: "voice-agents"
  tags:
    - voice-agents
    - conversational-ai
    - voice-ai
    - phone-agents
    - ai-agents
    - mcp
    - rag

# ============================================================================
# Authentication Configuration
# ============================================================================

authentication:
  type: bearer
  header: Authorization
  prefix: "Bearer "
  description: |
    Voice.ai uses Bearer token authentication. Get your API key from
    https://voice.ai/app/dashboard/developers
  environment_variable: VOICE_AI_API_KEY
  required: true

# ============================================================================
# API Configuration
# ============================================================================

api:
  base_url: "https://dev.voice.ai"
  version: "v1"

# ============================================================================
# LLM Models
# ============================================================================

llm_models:
  - id: gemini-2.5-flash-lite
    name: "Gemini 2.5 Flash Lite"
    description: "Fast, lightweight model for quick responses"
    default: true
  - id: gemini-2.5-flash
    name: "Gemini 2.5 Flash"
    description: "Balanced speed and capability"
  - id: gemini-2.5-pro
    name: "Gemini 2.5 Pro"
    description: "Most capable model for complex tasks"

# ============================================================================
# TTS Models
# ============================================================================

tts_models:
  - id: voiceai-tts-v1-latest
    name: "English Latest"
    language: en
    description: "Latest English TTS model"
  - id: voiceai-tts-v1-2025-12-19
    name: "English Stable"
    language: en
    description: "Stable English TTS model"
  - id: voiceai-tts-multilingual-v1-latest
    name: "Multilingual Latest"
    language: multi
    description: "Latest multilingual TTS model"
  - id: voiceai-tts-multilingual-v1-2025-01-14
    name: "Multilingual Stable"
    language: multi
    description: "Stable multilingual TTS model"

# ============================================================================
# Supported Languages
# ============================================================================

languages:
  - code: auto
    name: "Auto-detect"
  - code: en
    name: "English"
  - code: es
    name: "Spanish"
  - code: fr
    name: "French"
  - code: de
    name: "German"
  - code: it
    name: "Italian"
  - code: pt
    name: "Portuguese"
  - code: pl
    name: "Polish"
  - code: ru
    name: "Russian"
  - code: nl
    name: "Dutch"
  - code: sv
    name: "Swedish"
  - code: ca
    name: "Catalan"

# ============================================================================
# Agent Configuration Defaults
# ============================================================================

agent_defaults:
  llm_model: "gemini-2.5-flash-lite"
  llm_temperature: 0.7
  max_call_duration_seconds: 900
  allow_interruptions: true
  allow_interruptions_on_greeting: false
  min_interruption_words: 1
  auto_noise_reduction: true
  allow_agent_to_end_call: false
  min_silence_duration: 0.55
  min_speech_duration: 0.1
  user_silence_timeout: 10
  tts_min_sentence_len: 20
  min_endpointing_delay: 0.5
  max_endpointing_delay: 3
  vad_activation_threshold: 0.6

# ============================================================================
# TTS Parameter Defaults
# ============================================================================

tts_defaults:
  language: "en"
  temperature: 1.0
  top_p: 0.8

# ============================================================================
# MCP Authentication Types
# ============================================================================

mcp_auth_types:
  - none
  - bearer_token
  - api_key
  - custom_headers
```

