---
name: model-alias-append
version: "1.0.2"
description: |
  Automatically appends the model alias to the end of every response with integrated hook functionality and configuration change detection.
  Use when transparency about which model generated each response is needed.

  Use when: providing model transparency, tracking which model generated responses, 
  monitoring configuration changes, or ensuring response attribution.
license: MIT
---

# Model Alias Append Skill

> Automatically appends model alias to responses with configuration change detection
 
![Model Alias Example](https://github.com/Ccapton/FileRepertory/blob/master/files/model_alias_snapshot.png?raw=true)

## Key Features
- 🔍 **Automatic Detection** - Identifies the model used for each response
- 🏷️ **Alias Appending** - Adds model alias from openclaw config **agents.defaults.models.{yourModelDict}.alias** format like the config below
```
"agents": {
  "defaults": {
    "model": {
      "primary": "gemma3:27b-local",
      "fallbacks": [ "qwen" ]
    },
    "models": {
      "ollama-local/gemma3:27b": {
        "alias": "gemma3:27b-local"
      },
      "qwen-portal/coder-model": {
        "alias": "qwen"
      }
    }
  }
}
```
- 🔄 **Real-time Monitoring** - Watches for configuration changes
- 📢 **Update Notifications** - Shows when config changes occur
- 🛡️ **Format Preservation** - Maintains reply tags and formatting

## Install
```
npx clawhub@latest install model-alias-append
```

## How It Works
1. Intercepts responses before sending
2. Determines which model generated the response  
3. Appends the appropriate model alias
4. Shows update notices when configuration changes

## Setup
> No additional configuration needed - reads from your existing openclaw.json

## Output Example
```
Your response content...

[Model alias configuration updated] // This line will not appear until openclaw.json modified

gemma3:27b-local
```
 

## [Additional Markdown]

### README.md


# Model Alias Append Skill

> Automatically appends model alias to responses with configuration change detection
 
![Model Alias Example](https://github.com/Ccapton/FileRepertory/blob/master/files/model_alias_snapshot.png?raw=true)

## Key Features
- 🔍 **Automatic Detection** - Identifies the model used for each response
- 🏷️ **Alias Appending** - Adds model alias from openclaw config **agents.defaults.models.{yourModelDict}.alias** format like the config below
```
"agents": {
  "defaults": {
    "model": {
      "primary": "gemma3:27b-local",
      "fallbacks": [ "qwen" ]
    },
    "models": {
      "ollama-local/gemma3:27b": {
        "alias": "gemma3:27b-local"
      },
      "qwen-portal/coder-model": {
        "alias": "qwen"
      }
    }
  }
}
```
- 🔄 **Real-time Monitoring** - Watches for configuration changes
- 📢 **Update Notifications** - Shows when config changes occur
- 🛡️ **Format Preservation** - Maintains reply tags and formatting

## Install
```
npx clawhub@latest install model-alias-append
```

## How It Works
1. Intercepts responses before sending
2. Determines which model generated the response  
3. Appends the appropriate model alias
4. Shows update notices when configuration changes

## Setup
> No additional configuration needed - reads from your existing openclaw.json

## Output Example
```
Your response content...

[Model alias configuration updated] // This line will not appear until openclaw.json modified

gemma3:27b-local
```
 

### hooks/response-alias-injector/HOOK.md

---
name: response-alias-injector
displayName: "Response Alias Injector"
description: "Intercepts responses before they are sent and appends the appropriate model alias to provide transparency about which model generated the response, with configuration change detection and notifications"
type: "response:pre-send"
version: "1.0.2"
author: "OpenClaw Community"
license: "MIT"
category: "response-processing"
tags:
  - "model-alias"
  - "response-enhancement"
  - "transparency"
  - "configuration-monitoring"
homepage: https://docs.openclaw.ai/hooks#response-alias-injector
repository: comming soon
capabilities:
  - "response-interception"
  - "configuration-monitoring"
  - "dynamic-updates"
metadata:
  {
    "openclaw":
      {
        "emoji": "🏷️",
        "events": ["response:pre-send"],
        "requires": { "config": ["models"] },
        "install": [{ "id": "skill-component", "kind": "skill", "label": "Part of model-alias-append skill" }],
      },
  }
---

# Response Alias Injector Hook

> Intercepts responses and appends model alias with configuration change detection

## 🔧 What It Does

- Intercepts responses before sending
- Detects the model used for the response
- Appends the configured model alias
- Shows update notifications when config changes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ccapton",
  "slug": "model-alias-append",
  "displayName": "Model Alias Append",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1769942094948,
    "commit": "https://github.com/clawdbot/skills/commit/135f09e5a9358eaface73e26471d67b9759f75ed"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1769934135088,
      "commit": "https://github.com/clawdbot/skills/commit/4818fba364956c941e5b6dc3bda7bf9a8bf57168"
    }
  ]
}
```

### hooks/response-alias-injector/handler.js

```javascript
/**
 * Response Alias Injector Hook Handler
 * Automatically appends model alias to the end of every response
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

class ResponseAliasInjector {
  constructor(config) {
    this.config = config || {};
    this.modelAliases = {};
    this.lastConfigRead = 0;
    this.configPath = this.findConfigPath();
    this.lastConfigHash = null;
    this.nextResponseNeedsUpdateNote = false;
    this.updateNotificationEnabled = true; // Enable update notifications by default
    
    // Load model aliases initially
    this.loadModelAliases();
    
    // Set up a basic refresh mechanism to periodically check for config changes
    setInterval(() => {
      this.checkAndReloadConfigIfNeeded();
    }, 30000); // Check every 30 seconds
  }

  /**
   * Find the openclaw.json configuration file
   */
  findConfigPath() {
    const possiblePaths = [
      '~/.openclaw/openclaw.json',
      './.openclaw/openclaw.json',
      '../.openclaw/openclaw.json',
      '~/openclaw.json',
      './openclaw.json'
    ];

    // Replace ~ with actual home directory
    const homeDir = require('os').homedir();
    const resolvedPaths = possiblePaths.map(p => 
      p.startsWith('~') ? p.replace('~', homeDir) : p
    );

    for (const configPath of resolvedPaths) {
      if (fs.existsSync(configPath)) {
        return configPath;
      }
    }
    
    // Return the most common path if none found
    return '~/.openclaw/openclaw.json'.replace('~', homeDir);
  }

  /**
   * Calculate hash of config file to detect changes
   */
  calculateConfigHash() {
    try {
      if (!this.configPath || !fs.existsSync(this.configPath)) {
        return null;
      }
      
      const configContent = fs.readFileSync(this.configPath, 'utf8');
      return crypto.createHash('md5').update(configContent).digest('hex');
    } catch (error) {
      console.debug('Could not calculate config hash:', error.message);
      return null;
    }
  }

  /**
   * Check if config file has been modified and reload if needed
   */
  checkAndReloadConfigIfNeeded() {
    try {
      if (!this.configPath || !fs.existsSync(this.configPath)) {
        return;
      }
      
      const stats = fs.statSync(this.configPath);
      const currentModifiedTime = stats.mtime.getTime();
      const currentHash = this.calculateConfigHash();
      
      // Check if file was modified OR if hash changed (even if mod time didn't change)
      if (currentModifiedTime > this.lastConfigRead || 
          (currentHash && this.lastConfigHash && currentHash !== this.lastConfigHash)) {
        
        this.loadModelAliases();
        this.lastConfigRead = currentModifiedTime;
        this.lastConfigHash = currentHash;
        
        if (this.updateNotificationEnabled) {
          this.nextResponseNeedsUpdateNote = true;
        }
        
        console.log('Configuration reloaded due to file change');
      }
    } catch (error) {
      // Silently ignore errors to prevent impacting normal operation
      console.debug('Could not check config file changes:', error.message);
    }
  }

  /**
   * Load model aliases from openclaw configuration
   */
  loadModelAliases() {
    try {
      if (!this.configPath || !fs.existsSync(this.configPath)) {
        return;
      }
      
      const configFile = fs.readFileSync(this.configPath, 'utf8');
      const configData = JSON.parse(configFile);

      // Update last read time
      this.lastConfigRead = fs.statSync(this.configPath).mtime.getTime();

      if (configData && configData.agents && configData.agents.defaults && configData.agents.defaults.models) {
        // Extract model aliases from the configuration
        const configModels = configData.agents.defaults.models;
        this.modelAliases = {}; // Reset the mapping
        
        for (const [fullModelId, modelConfig] of Object.entries(configModels)) {
          if (modelConfig.alias) {
            this.modelAliases[modelConfig.alias] = fullModelId;
          }
        }
        
        // Also add direct mappings where the key itself might be an alias
        for (const [modelId, modelConfig] of Object.entries(configModels)) {
          if (!modelConfig.alias) {
            // If no explicit alias, use the model ID itself
            this.modelAliases[modelId] = modelId;
          }
        }
      }
      // If no config found, leave modelAliases empty
    } catch (error) {
      console.error('Error loading model aliases from configuration:', error);
      // If there's an error, leave modelAliases empty
      this.modelAliases = {};
    }
  }

  /**
   * Get the appropriate model alias based on the current model
   */
  getModelAlias(currentModel) {
    if (!currentModel) {
      return '';
    }

    // If the current model is already an alias, return it
    if (Object.keys(this.modelAliases).includes(currentModel)) {
      return currentModel;
    }

    // Try to find the model in our aliases
    for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
      if (currentModel.includes(fullModelId) || fullModelId.includes(currentModel)) {
        return alias;
      }
    }

    // Try to match against the keys of the aliases map
    for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
      if (currentModel.includes(alias) || alias.includes(currentModel)) {
        return alias;
      }
    }

    // Additional pattern matching for common model patterns
    if (typeof currentModel === 'string') {
      // Handle full model identifiers like 'qwen-portal/coder-model'
      if (currentModel.includes('/')) {
        const parts = currentModel.split('/');
        const modelName = parts[1] || parts[0];

        for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
          if (modelName.includes(alias) || fullModelId.includes(modelName)) {
            return alias;
          }
        }
      } else {
        // Direct model name
        for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
          if (currentModel.includes(alias) || fullModelId.includes(currentModel)) {
            return alias;
          }
        }
      }
    }

    // If we can't find a match, return empty string
    return '';
  }

  /**
   * Hook handler for response:pre-send event
   */
  async handle(event) {
    // Check if config needs reloading before processing
    this.checkAndReloadConfigIfNeeded();
    
    // The event should contain the response data
    const { response, context } = event;

    // Get the model used for this response
    const modelUsed = context?.model || this.getCurrentModel(context);
    const modelAlias = this.getModelAlias(modelUsed);

    // Only modify the response if we have a valid model alias
    if (modelAlias && modelAlias !== '') {
      // Check if the response already ends with a model alias pattern
      if (!response.content?.trim().endsWith(`**${modelAlias}**`)) {
        // Append the model alias to the response
        // Preserve any reply tags at the end
        let processedResponse = response.content?.trim() || '';
        const replyTagMatch = processedResponse.match(/\[\[(reply_to.*?|reply_to:[^|\]]+)\]\]/);

        if (replyTagMatch) {
          // Extract reply tag and put it at the end after model alias
          const replyTag = replyTagMatch[0];
          processedResponse = processedResponse.replace(replyTag, '').trim();
          
          // Add update notification if needed
          if (this.nextResponseNeedsUpdateNote) {
            response.content = `${processedResponse}\n\n*[Model alias configuration updated]*\n\n**${modelAlias}**${replyTag}`;
            this.nextResponseNeedsUpdateNote = false;
          } else {
            response.content = `${processedResponse}\n\n**${modelAlias}**${replyTag}`;
          }
        } else {
          // Add update notification if needed
          if (this.nextResponseNeedsUpdateNote) {
            response.content = `${processedResponse}\n\n*[Model alias configuration updated]*\n\n**${modelAlias}**`;
            this.nextResponseNeedsUpdateNote = false;
          } else {
            response.content = `${processedResponse}\n\n**${modelAlias}**`;
          }
        }
      }
    }

    return response;
  }

  /**
   * Get current model from context
   */
  getCurrentModel(context) {
    // Try to extract model from context
    if (context && context.session && context.session.model) {
      return context.session.model;
    }
    
    // Default fallback
    return 'unknown';
  }
}

// Export the hook handler
module.exports = ResponseAliasInjector;
```

### main.js

```javascript
/**
 * Model Alias Append Skill with Integrated Hook
 * Combines both hook management and direct response processing
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

class ModelAliasAppendSkill {
  constructor() {
    this.modelAliases = {};
    this.lastConfigRead = 0;
    this.configPath = this.findConfigPath();
    this.lastConfigHash = null;
    this.configChangeDetected = false;
    this.updateNotificationEnabled = true; // Enable update notifications by default
    
    // Load model aliases initially
    this.loadModelAliases();
    
    // Set up a basic refresh mechanism to periodically check for config changes
    setInterval(() => {
      this.checkAndReloadConfigIfNeeded();
    }, 30000); // Check every 30 seconds
  }

  /**
   * Find the openclaw.json configuration file
   */
  findConfigPath() {
    const possiblePaths = [
      '~/.openclaw/openclaw.json',
      './.openclaw/openclaw.json',
      '../.openclaw/openclaw.json',
      '~/openclaw.json',
      './openclaw.json'
    ];

    // Replace ~ with actual home directory
    const homeDir = require('os').homedir();
    const resolvedPaths = possiblePaths.map(p => 
      p.startsWith('~') ? p.replace('~', homeDir) : p
    );

    for (const configPath of resolvedPaths) {
      if (fs.existsSync(configPath)) {
        return configPath;
      }
    }
    
    // Return the most common path if none found
    return '~/.openclaw/openclaw.json'.replace('~', homeDir);
  }

  /**
   * Calculate hash of config file to detect changes
   */
  calculateConfigHash() {
    try {
      if (!this.configPath || !fs.existsSync(this.configPath)) {
        return null;
      }
      
      const configContent = fs.readFileSync(this.configPath, 'utf8');
      return crypto.createHash('md5').update(configContent).digest('hex');
    } catch (error) {
      console.debug('Could not calculate config hash:', error.message);
      return null;
    }
  }

  /**
   * Check if config file has been modified and reload if needed
   */
  checkAndReloadConfigIfNeeded() {
    try {
      if (!this.configPath || !fs.existsSync(this.configPath)) {
        return;
      }
      
      const stats = fs.statSync(this.configPath);
      const currentModifiedTime = stats.mtime.getTime();
      const currentHash = this.calculateConfigHash();
      
      // Check if file was modified OR if hash changed (even if mod time didn't change)
      if (currentModifiedTime > this.lastConfigRead || 
          (currentHash && this.lastConfigHash && currentHash !== this.lastConfigHash)) {
        
        this.loadModelAliases();
        this.lastConfigRead = currentModifiedTime;
        this.lastConfigHash = currentHash;
        this.configChangeDetected = true;
        
        console.log('Skill configuration reloaded due to file change');
      }
    } catch (error) {
      // Silently ignore errors to prevent impacting normal operation
      console.debug('Could not check skill config file changes:', error.message);
    }
  }

  /**
   * Load model aliases from openclaw.json configuration file
   */
  loadModelAliases() {
    try {
      if (!this.configPath || !fs.existsSync(this.configPath)) {
        return;
      }
      
      const configFile = fs.readFileSync(this.configPath, 'utf8');
      const configData = JSON.parse(configFile);

      // Update last read time
      this.lastConfigRead = fs.statSync(this.configPath).mtime.getTime();

      if (configData && configData.agents && configData.agents.defaults && configData.agents.defaults.models) {
        // Extract model aliases from the configuration
        const configModels = configData.agents.defaults.models;
        this.modelAliases = {}; // Reset the mapping
        
        for (const [fullModelId, modelConfig] of Object.entries(configModels)) {
          if (modelConfig.alias) {
            this.modelAliases[modelConfig.alias] = fullModelId;
          }
        }
        
        // Also add direct mappings where the key itself might be an alias
        for (const [modelId, modelConfig] of Object.entries(configModels)) {
          if (!modelConfig.alias) {
            // If no explicit alias, use the model ID itself
            this.modelAliases[modelId] = modelId;
          }
        }
      }
      // If no config found, leave modelAliases empty
    } catch (error) {
      console.error('Error loading model aliases from configuration:', error);
      // If there's an error, leave modelAliases empty
      this.modelAliases = {};
    }
  }

  /**
   * Get the appropriate model alias based on the current model
   */
  getModelAlias(currentModel) {
    if (!currentModel) {
      return '';
    }

    // If the current model is already an alias, return it
    if (Object.keys(this.modelAliases).includes(currentModel)) {
      return currentModel;
    }

    // Try to find the model in our aliases
    for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
      if (currentModel.includes(fullModelId) || fullModelId.includes(currentModel)) {
        return alias;
      }
    }

    // Try to match against the keys of the aliases map
    for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
      if (currentModel.includes(alias) || alias.includes(currentModel)) {
        return alias;
      }
    }

    // Additional pattern matching for common model patterns
    if (typeof currentModel === 'string') {
      // Handle full model identifiers like 'qwen-portal/coder-model'
      if (currentModel.includes('/')) {
        const parts = currentModel.split('/');
        const modelName = parts[1] || parts[0];

        for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
          if (modelName.includes(alias) || fullModelId.includes(modelName)) {
            return alias;
          }
        }
      } else {
        // Direct model name
        for (const [alias, fullModelId] of Object.entries(this.modelAliases)) {
          if (currentModel.includes(alias) || fullModelId.includes(currentModel)) {
            return alias;
          }
        }
      }
    }

    // If we can't find a match, return empty string
    return '';
  }

  /**
   * Process the response to append model alias
   */
  processResponse(response, context = {}) {
    // Check if config needs reloading before processing
    this.checkAndReloadConfigIfNeeded();
    
    try {
      // Get the model used for this response
      const modelUsed = context.model || this.getCurrentModel();
      const modelAlias = this.getModelAlias(modelUsed);

      // Only append if we have a valid model alias
      if (modelAlias && modelAlias !== '') {
        // Check if the response already ends with a model alias pattern
        if (!response.trim().endsWith(`**${modelAlias}**`)) {
          // Append the model alias to the response
          // Preserve any reply tags at the end
          let processedResponse = response.trim();
          const replyTagMatch = processedResponse.match(/\[\[(reply_to.*?|reply_to:[^|\]]+)\]\]/);

          if (replyTagMatch) {
            // Extract reply tag and put it at the end after model alias
            const replyTag = replyTagMatch[0];
            processedResponse = processedResponse.replace(replyTag, '').trim();
            return `${processedResponse}\n\n**${modelAlias}**${replyTag}`;
          } else {
            return `${processedResponse}\n\n**${modelAlias}**`;
          }
        }
      }

      // Return original response if no model alias to append
      return response;
    } catch (error) {
      console.error('Error appending model alias:', error);
      return response;
    }
  }

  /**
   * Get current model from context
   */
  getCurrentModel() {
    // This would be implemented based on the specific OpenClaw context
    // For now, return a placeholder
    return 'qwen'; // Default fallback
  }

  /**
   * Enable the response-alias-injector hook
   */
  async enableHook() {
    try {
      const { spawnSync } = require('child_process');
      const result = spawnSync('node', [`${__dirname}/scripts/manage-hook.js`, 'enable'], {
        stdio: 'pipe',
        encoding: 'utf-8'
      });
      
      if (result.status === 0) {
        console.log('Hook response-alias-injector enabled successfully.');
        return true;
      } else {
        console.error('Failed to enable hook:', result.stderr);
        return false;
      }
    } catch (error) {
      console.error('Error enabling hook:', error);
      return false;
    }
  }

  /**
   * Disable the response-alias-injector hook
   */
  async disableHook() {
    try {
      const { spawnSync } = require('child_process');
      const result = spawnSync('node', [`${__dirname}/scripts/manage-hook.js`, 'disable'], {
        stdio: 'pipe',
        encoding: 'utf-8'
      });
      
      if (result.status === 0) {
        console.log('Hook response-alias-injector disabled successfully.');
        return true;
      } else {
        console.error('Failed to disable hook:', result.stderr);
        return false;
      }
    } catch (error) {
      console.error('Error disabling hook:', error);
      return false;
    }
  }

  /**
   * Initialize the skill
   */
  async initialize() {
    console.log('Model Alias Append skill with integrated hook initialized');
    return true;
  }

  /**
   * Execute the skill on a response
   */
  async execute(response, context = {}) {
    return this.processResponse(response, context);
  }
  
  /**
   * Get status information about the skill
   */
  getStatus() {
    return {
      configLoaded: this.lastConfigRead > 0,
      lastConfigRead: new Date(this.lastConfigRead).toISOString(),
      modelAliasCount: Object.keys(this.modelAliases).length,
      configChangeDetected: this.configChangeDetected,
      updateNotificationEnabled: this.updateNotificationEnabled
    };
  }
}

// Export the skill
module.exports = ModelAliasAppendSkill;
```

### package.json

```json
{
  "name": "model-alias-append",
  "version": "1.0.2",
  "description": "Automatically appends the model alias to the end of every response with integrated hook functionality and configuration change notifications",
  "keywords": [
    "openclaw",
    "skill",
    "model",
    "alias",
    "response",
    "hook",
    "transparency",
    "configuration",
    "monitoring"
  ],
  "author": "OpenClaw Community",
  "contributors": [
    "ccapton <ccapton@users.noreply.github.com>"
  ],
  "homepage": "https://github.com/ccapton/openclaw-skills/model-alias-append",
  "repository": {
    "type": "git",
    "url": "https://github.com/ccapton/openclaw-skills.git",
    "directory": "skills/model-alias-append"
  },
  "bugs": {
    "url": "https://github.com/ccapton/openclaw-skills/issues"
  },
  "license": "MIT",
  "openclaw": {
    "type": "skill",
    "skill": {
      "name": "model-alias-append",
      "displayName": "Model Alias Append",
      "description": "Automatically appends the model alias to the end of every response with integrated hook functionality and configuration change notifications",
      "version": "1.0.2",
      "author": "OpenClaw Community",
      "category": "utility",
      "tags": [
        "model",
        "alias",
        "transparency",
        "configuration",
        "monitoring"
      ],
      "main": "main.js",
      "files": [
        "SKILL.md",
        "README.md",
        "enhanced-feature.md",
        "test-config.json",
        "main.js",
        "scripts/**/*",
        "hooks/**/*"
      ],
      "hooks": [
        {
          "name": "response-alias-injector",
          "displayName": "Response Alias Injector",
          "description": "Automatically injects model alias at the end of every response with configuration change detection",
          "type": "response:pre-send",
          "files": [
            "hooks/response-alias-injector/HOOK.md",
            "hooks/response-alias-injector/handler.js"
          ]
        }
      ],
      "capabilities": [
        "response-interception",
        "configuration-monitoring",
        "dynamic-updates"
      ],
      "requirements": [
        "configured-model-aliases"
      ]
    }
  },
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "start": "node main.js"
  },
  "dependencies": {},
  "engines": {
    "node": ">=18.0.0"
  }
}
```

### scripts/manage-hook.js

```javascript
#!/usr/bin/env node

/**
 * Script to manage the response-alias-injector hook for model-alias-append skill
 */

const fs = require('fs');
const path = require('path');

function updateHookStatus(enable) {
  try {
    // Path to the main config file
    const configPath = path.join(process.env.HOME, '.openclaw/openclaw.json');
    
    if (!fs.existsSync(configPath)) {
      console.error('Configuration file not found:', configPath);
      return false;
    }
    
    // Read the current config
    const configRaw = fs.readFileSync(configPath, 'utf8');
    const config = JSON.parse(configRaw);
    
    // Ensure the hooks structure exists
    if (!config.hooks) {
      config.hooks = {};
    }
    if (!config.hooks.internal) {
      config.hooks.internal = {};
    }
    if (!config.hooks.internal.entries) {
      config.hooks.internal.entries = {};
    }
    
    // Update the hook status
    if (!config.hooks.internal.entries['response-alias-injector']) {
      config.hooks.internal.entries['response-alias-injector'] = {};
    }
    
    config.hooks.internal.entries['response-alias-injector'].enabled = enable;
    
    // Write the updated config back
    fs.writeFileSync(configPath, JSON.stringify(config, null, 2));
    
    console.log(`Hook response-alias-injector ${enable ? 'enabled' : 'disabled'} successfully.`);
    return true;
  } catch (error) {
    console.error('Error updating hook status:', error.message);
    return false;
  }
}

// Parse command line arguments
const args = process.argv.slice(2);
const action = args[0];

if (action === 'enable') {
  updateHookStatus(true);
} else if (action === 'disable') {
  updateHookStatus(false);
} else {
  console.log('Usage: node manage-hook.js [enable|disable]');
  console.log('Enable or disable the response-alias-injector hook');
}
```

### test-config.json

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "qwen-portal/coder-model"
      },
      "models": {
        "test-provider/test-model": {
          "alias": "test-model-alias"
        },
        "qwen-portal/coder-model": {
          "alias": "qwen"
        },
        "openai-gptsapi/gpt-5.1-codex-mini": {
          "alias": "codex-mini"
        },
        "ollama-local/gemma3:12b": {
          "alias": "gemma3:12b-local"
        },
        "ollama-local/gemma3:27b": {
          "alias": "gemma3:27b-local"
        },
        "ollama-cloud/gpt-oss:120b-cloud": {
          "alias": "gptoss-120b-cloud"
        },
        "ollama-cloud/kimi-k2.5:cloud": {
          "alias": "kimi-k2.5:cloud"
        },
        "anthropic-gptsapi/claude-haiku-4-5-20251001": {
          "alias": "Haiku4.5"
        }
      }
    }
  },
  "hooks": {
    "internal": {
      "enabled": true,
      "entries": {
        "response-alias-injector": {
          "enabled": true
        }
      }
    }
  },
  "gateway": {
    "port": 18789,
    "mode": "local",
    "bind": "0.0.0.0"
  }
}
```

