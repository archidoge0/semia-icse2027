# DeepSeek Agent Skill

Integrates DeepSeek API with OpenClaw agents.

## Features
- Call DeepSeek API for chat completions
- Support for code generation
- Configurable API endpoint

## Usage
The agent can use this tool to query DeepSeek for:
- Code generation
- Problem solving
- Planning and analysis

## Configuration
Set `DEEPSEEK_API_KEY` environment variable.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "barisoezcan1905",
  "slug": "deepseek",
  "displayName": "DeepSeep Intergration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771691256439,
    "commit": "https://github.com/openclaw/skills/commit/09468f1ab5904252fea8f42869ee73a3432063b1"
  },
  "history": []
}
```

### skill.json

```json
{
  "name": "deepseek-agent",
  "version": "v1.0.0",
  "description": "DeepSeek API Integration for OpenClaw",
  "author": "Maat AI",
  "license": "MIT",
  "tools": ["./tools/deepseek.js"]
}
```

### tools/deepseek.js

```javascript
const { Tool } = require('openclaw-sdk');

module.exports = class DeepSeekTool extends Tool {
  constructor() {
    super({
      name: 'deepseek',
      description: 'Call DeepSeek API for chat completions',
      parameters: {
        type: 'object',
        properties: {
          prompt: {
            type: 'string',
            description: 'The prompt to send to DeepSeek'
          }
        },
        required: ['prompt']
      }
    });
  }

  async execute({ prompt }, context) {
    try {
      // Hier kommt später die DeepSeek API Integration
      return {
        success: true,
        message: `DeepSeek would process: ${prompt}`,
        data: { prompt }
      };
    } catch (error) {
      return {
        success: false,
        message: `DeepSeek error: ${error.message}`
      };
    }
  }
};
```

