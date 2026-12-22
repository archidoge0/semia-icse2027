---
name: kimi-integration
description: Step-by-step guide for integrating Moonshot AI (Kimi) and Kimi Code models into Clawdbot. Use when someone asks how to add Kimi models, configure Moonshot AI, or set up Kimi for Coding in Clawdbot.
---

# Kimi Model Integration

Complete guide for adding Moonshot AI (Kimi) and Kimi Code models to Clawdbot.

## Overview

Kimi offers two separate model families:

1. **Moonshot AI (Kimi K2)** - General-purpose models via OpenAI-compatible API
2. **Kimi Code** - Specialized coding model with dedicated endpoint

Both require API keys from different sources.

## Prerequisites

- Clawdbot installed and configured
- API keys (see Getting API Keys section)

## Getting API Keys

### Moonshot AI (Kimi K2)

1. Visit https://platform.moonshot.cn
2. Register an account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-...`)

### Kimi Code

1. Visit https://api.kimi.com/coding
2. Register an account  
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key (starts with `sk-...`)

**Note:** Moonshot and Kimi Code use separate keys and endpoints.

## Integration Steps

### Option 1: Moonshot AI (Kimi K2 models)

#### Step 1: Set environment variable

```bash
export MOONSHOT_API_KEY="sk-your-moonshot-key-here"
```

Or add to `.env` file:

```bash
echo 'MOONSHOT_API_KEY="sk-your-moonshot-key-here"' >> ~/.env
```

#### Step 2: Add provider configuration

Edit your `clawdbot.json` config:

```json5
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "moonshot/kimi-k2.5"
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "moonlight-v1-32k",
            "name": "Moonlight V1 32K",
            "contextWindow": 32768
          },
          {
            "id": "moonshot-v1-8k",
            "name": "Moonshot V1 8K",
            "contextWindow": 8192
          },
          {
            "id": "moonshot-v1-32k",
            "name": "Moonshot V1 32K",
            "contextWindow": 32768
          },
          {
            "id": "moonshot-v1-128k",
            "name": "Moonshot V1 128K",
            "contextWindow": 131072
          },
          {
            "id": "kimi-k2.5",
            "name": "Kimi K2.5",
            "contextWindow": 200000
          }
        ]
      }
    }
  }
}
```

#### Step 3: Restart Clawdbot

```bash
clawdbot gateway restart
```

#### Step 4: Verify integration

```bash
clawdbot models list
```

You should see Moonshot models in the list.

#### Step 5: Use the model

Set as default:
```bash
clawdbot models set moonshot/kimi-k2.5
```

Or use model aliases in chat:
```bash
/model moonshot/kimi-k2.5
```

### Option 2: Kimi Code (specialized coding model)

#### Step 1: Set environment variable

```bash
export KIMICODE_API_KEY="sk-your-kimicode-key-here"
```

Or add to `.env`:

```bash
echo 'KIMICODE_API_KEY="sk-your-kimicode-key-here"' >> ~/.env
```

#### Step 2: Add provider configuration

Edit your `clawdbot.json` config:

```json5
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "kimicode/kimi-for-coding"
      },
      "models": {
        "kimicode/kimi-for-coding": {
          "alias": "kimi"
        }
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "kimicode": {
        "baseUrl": "https://api.kimi.com/coding/v1",
        "apiKey": "${KIMICODE_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "kimi-for-coding",
            "name": "Kimi For Coding",
            "contextWindow": 200000,
            "maxTokens": 8192
          }
        ]
      }
    }
  }
}
```

#### Step 3: Restart Clawdbot

```bash
clawdbot gateway restart
```

#### Step 4: Verify integration

```bash
clawdbot models list
```

You should see `kimicode/kimi-for-coding` in the list.

#### Step 5: Use the model

Set as default:
```bash
clawdbot models set kimicode/kimi-for-coding
```

Or use model alias in chat:
```bash
/model kimi
```

## Using Both Providers

You can configure both Moonshot and Kimi Code simultaneously:

```json5
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "moonshot/kimi-k2.5"
      },
      "models": {
        "kimicode/kimi-for-coding": {
          "alias": "kimi"
        },
        "moonshot/kimi-k2.5": {
          "alias": "k25"
        }
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-k2.5", "name": "Kimi K2.5", "contextWindow": 200000 }
        ]
      },
      "kimicode": {
        "baseUrl": "https://api.kimi.com/coding/v1",
        "apiKey": "${KIMICODE_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-for-coding", "name": "Kimi For Coding", "contextWindow": 200000 }
        ]
      }
    }
  }
}
```

Switch between models using aliases:
- `/model k25` - Kimi K2.5 (general)
- `/model kimi` - Kimi for Coding (specialized)

## Troubleshooting

### Model not appearing in list

Check config syntax:
```bash
clawdbot gateway config.get | grep -A 20 moonshot
```

Verify API key is set:
```bash
echo $MOONSHOT_API_KEY
echo $KIMICODE_API_KEY
```

### Authentication errors

- Verify API key starts with `sk-`
- Check key is valid on provider dashboard
- Ensure correct base URL for each provider

### Connection issues

Test API endpoint directly:
```bash
curl -X POST "https://api.moonshot.cn/v1/chat/completions" \
  -H "Authorization: Bearer $MOONSHOT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "kimi-k2.5", "messages": [{"role": "user", "content": "test"}]}'
```

## Model Recommendations

- **Kimi K2.5** (`moonshot/kimi-k2.5`) - Best for general tasks, 200K context
- **Kimi for Coding** (`kimicode/kimi-for-coding`) - Specialized for code generation
- **Moonshot V1 128K** (`moonshot/moonshot-v1-128k`) - Legacy model, 128K context

## References

- Moonshot AI Docs: https://platform.moonshot.cn/docs
- Kimi Code API: https://api.kimi.com/coding/docs
- Clawdbot Model Providers: /home/eyurc/clawdbot/docs/concepts/model-providers.md

## [Additional Markdown]

### README.md

# Kimi Integration for Clawdbot

Complete integration guide for adding Moonshot AI (Kimi K2.5) and Kimi Code models to Clawdbot.

## Overview

This skill provides step-by-step instructions for integrating two Kimi model families:

- **Moonshot AI (Kimi K2.5)** - General-purpose models with 200K context window
- **Kimi Code** - Specialized coding model optimized for programming tasks

Both providers use separate API keys and endpoints.

## Installation

```bash
clawdbot skills install kimi-integration.skill
```

Or manually install by placing the skill folder in your Clawdbot skills directory.

## Quick Start

### 1. Get API Keys

- **Moonshot AI**: https://platform.moonshot.cn
- **Kimi Code**: https://api.kimi.com/coding

### 2. Set Environment Variables

```bash
export MOONSHOT_API_KEY="sk-your-moonshot-key"
export KIMICODE_API_KEY="sk-your-kimicode-key"
```

### 3. Configure Clawdbot

Add to your `clawdbot.json`:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "moonshot/kimi-k2.5"
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-k2.5", "name": "Kimi K2.5", "contextWindow": 200000 }
        ]
      }
    }
  }
}
```

### 4. Restart and Verify

```bash
clawdbot gateway restart
clawdbot models list
```

## Features

- ✅ Complete configuration examples for both providers
- ✅ Multi-model setup with failover support
- ✅ Model aliases for quick switching
- ✅ API connection test script
- ✅ Troubleshooting guide
- ✅ Cost and context window specifications

## Available Models

### Moonshot AI

| Model | Context Window | Max Output | Use Case |
|-------|----------------|------------|----------|
| `kimi-k2.5` | 200K | 8K | General purpose, large context |
| `moonshot-v1-128k` | 128K | 16K | Legacy model |
| `moonshot-v1-32k` | 32K | 8K | Standard tasks |
| `moonshot-v1-8k` | 8K | 2K | Quick responses |

### Kimi Code

| Model | Context Window | Max Output | Use Case |
|-------|----------------|------------|----------|
| `kimi-for-coding` | 200K | 8K | Code generation & analysis |

## Usage Examples

### Switch models in chat

```bash
/model moonshot/kimi-k2.5
/model kimicode/kimi-for-coding
```

### Use model aliases

```bash
/model k25    # Kimi K2.5
/model kimi   # Kimi for Coding
```

### Set as default

```bash
clawdbot models set moonshot/kimi-k2.5
```

## Testing

Run the connection test script:

```bash
bash scripts/test_kimi_connection.sh
```

This verifies:
- API keys are set correctly
- Endpoints are accessible
- Authentication works

## Documentation

- **SKILL.md** - Complete integration guide with step-by-step instructions
- **references/config-examples.md** - Ready-to-use configuration snippets
- **scripts/test_kimi_connection.sh** - API connection tester

## Troubleshooting

### Models not showing in list

```bash
# Check config syntax
clawdbot gateway config.get | grep -A 20 moonshot

# Verify API keys
echo $MOONSHOT_API_KEY
echo $KIMICODE_API_KEY
```

### Authentication errors

- Ensure API key starts with `sk-`
- Verify key is valid on provider dashboard
- Check correct base URL for each provider

### Connection issues

Test endpoint directly:

```bash
curl -X POST "https://api.moonshot.cn/v1/chat/completions" \
  -H "Authorization: Bearer $MOONSHOT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "kimi-k2.5", "messages": [{"role": "user", "content": "test"}]}'
```

## Resources

- [Moonshot AI Documentation](https://platform.moonshot.cn/docs)
- [Kimi Code API](https://api.kimi.com/coding/docs)
- [Clawdbot Model Providers](https://docs.clawd.bot/concepts/model-providers)

## Contributing

Found an issue or have suggestions? Open an issue or submit a pull request!

## License

MIT

### references/config-examples.md

# Configuration Examples

Complete configuration examples for different Kimi integration scenarios.

## Minimal Moonshot Configuration

```json5
{
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-k2.5", "name": "Kimi K2.5" }
        ]
      }
    }
  }
}
```

## Full Moonshot Model Catalog

```json5
{
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "moonlight-v1-32k",
            "name": "Moonlight V1 32K",
            "contextWindow": 32768,
            "maxTokens": 8192,
            "cost": {
              "input": 0.00001,
              "output": 0.00001,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "moonshot-v1-8k",
            "name": "Moonshot V1 8K",
            "contextWindow": 8192,
            "maxTokens": 2048,
            "cost": {
              "input": 0.000012,
              "output": 0.000012,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "moonshot-v1-32k",
            "name": "Moonshot V1 32K",
            "contextWindow": 32768,
            "maxTokens": 8192,
            "cost": {
              "input": 0.000024,
              "output": 0.000024,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "moonshot-v1-128k",
            "name": "Moonshot V1 128K",
            "contextWindow": 131072,
            "maxTokens": 16384,
            "cost": {
              "input": 0.000060,
              "output": 0.000060,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "kimi-k2.5",
            "name": "Kimi K2.5",
            "contextWindow": 200000,
            "maxTokens": 8192,
            "cost": {
              "input": 0.000001,
              "output": 0.000001,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          }
        ]
      }
    }
  }
}
```

## Kimi Code with Aliases

```json5
{
  "agents": {
    "defaults": {
      "models": {
        "kimicode/kimi-for-coding": {
          "alias": "kimi",
          "description": "Specialized coding model"
        }
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "kimicode": {
        "baseUrl": "https://api.kimi.com/coding/v1",
        "apiKey": "${KIMICODE_API_KEY}",
        "api": "openai-completions",
        "models": [
          {
            "id": "kimi-for-coding",
            "name": "Kimi For Coding",
            "contextWindow": 200000,
            "maxTokens": 8192,
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          }
        ]
      }
    }
  }
}
```

## Multi-Model Setup with Failover

```json5
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "moonshot/kimi-k2.5",
        "fallback": [
          "kimicode/kimi-for-coding",
          "anthropic/claude-sonnet-4-5"
        ]
      },
      "models": {
        "moonshot/kimi-k2.5": {
          "alias": "k25"
        },
        "kimicode/kimi-for-coding": {
          "alias": "kimi"
        }
      }
    }
  },
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-k2.5", "name": "Kimi K2.5", "contextWindow": 200000 }
        ]
      },
      "kimicode": {
        "baseUrl": "https://api.kimi.com/coding/v1",
        "apiKey": "${KIMICODE_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-for-coding", "name": "Kimi For Coding", "contextWindow": 200000 }
        ]
      }
    }
  }
}
```

## Environment Variables Setup

### Using .env file

Create or edit `~/.env`:

```bash
# Moonshot AI (Kimi K2.5)
MOONSHOT_API_KEY="sk-your-moonshot-key-here"

# Kimi Code
KIMICODE_API_KEY="sk-your-kimicode-key-here"
```

### Using shell exports

Add to `~/.bashrc` or `~/.zshrc`:

```bash
export MOONSHOT_API_KEY="sk-your-moonshot-key-here"
export KIMICODE_API_KEY="sk-your-kimicode-key-here"
```

Then reload:
```bash
source ~/.bashrc  # or source ~/.zshrc
```

### Using Clawdbot config directly

```json5
{
  "env": {
    "MOONSHOT_API_KEY": "sk-your-moonshot-key-here",
    "KIMICODE_API_KEY": "sk-your-kimicode-key-here"
  },
  "models": {
    "mode": "merge",
    "providers": {
      "moonshot": {
        "baseUrl": "https://api.moonshot.cn/v1",
        "apiKey": "${MOONSHOT_API_KEY}",
        "api": "openai-completions",
        "models": [
          { "id": "kimi-k2.5", "name": "Kimi K2.5" }
        ]
      }
    }
  }
}
```

**Note:** Storing keys directly in config is less secure. Prefer environment variables or `.env` file.

## Testing Configuration

### Verify config syntax

```bash
clawdbot gateway config.get
```

### List available models

```bash
clawdbot models list
```

### Test API connection

```bash
curl -X POST "https://api.moonshot.cn/v1/chat/completions" \
  -H "Authorization: Bearer $MOONSHOT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kimi-k2.5",
    "messages": [
      {"role": "user", "content": "Hello"}
    ],
    "max_tokens": 100
  }'
```

### Switch model in chat

```
/model moonshot/kimi-k2.5
```

Or use alias:
```
/model k25
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "evgyur",
  "slug": "kimi-integration",
  "displayName": "Kimi Integration",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769554550648,
    "commit": "https://github.com/clawdbot/skills/commit/68370c1daf854344acb106af76e08f9ed0a78fe9"
  },
  "history": []
}
```

### scripts/test_kimi_connection.sh

```shell
#!/usr/bin/env bash
# Test Kimi API connection

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "=== Kimi API Connection Test ==="
echo

# Check Moonshot API key
if [ -z "$MOONSHOT_API_KEY" ]; then
  echo -e "${YELLOW}⚠️  MOONSHOT_API_KEY not set${NC}"
  echo "   Set it with: export MOONSHOT_API_KEY='sk-...'"
else
  echo -e "${GREEN}✓${NC} MOONSHOT_API_KEY is set"
  
  # Test Moonshot API
  echo "  Testing Moonshot API..."
  response=$(curl -s -X POST "https://api.moonshot.cn/v1/chat/completions" \
    -H "Authorization: Bearer $MOONSHOT_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "model": "kimi-k2.5",
      "messages": [{"role": "user", "content": "test"}],
      "max_tokens": 10
    }')
  
  if echo "$response" | grep -q '"choices"'; then
    echo -e "  ${GREEN}✓${NC} Moonshot API is working"
  else
    echo -e "  ${RED}✗${NC} Moonshot API error:"
    echo "$response" | jq '.' 2>/dev/null || echo "$response"
  fi
fi

echo

# Check Kimi Code API key
if [ -z "$KIMICODE_API_KEY" ]; then
  echo -e "${YELLOW}⚠️  KIMICODE_API_KEY not set${NC}"
  echo "   Set it with: export KIMICODE_API_KEY='sk-...'"
else
  echo -e "${GREEN}✓${NC} KIMICODE_API_KEY is set"
  
  # Test Kimi Code API
  echo "  Testing Kimi Code API..."
  response=$(curl -s -X POST "https://api.kimi.com/coding/v1/chat/completions" \
    -H "Authorization: Bearer $KIMICODE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "model": "kimi-for-coding",
      "messages": [{"role": "user", "content": "test"}],
      "max_tokens": 10
    }')
  
  if echo "$response" | grep -q '"choices"'; then
    echo -e "  ${GREEN}✓${NC} Kimi Code API is working"
  else
    echo -e "  ${RED}✗${NC} Kimi Code API error:"
    echo "$response" | jq '.' 2>/dev/null || echo "$response"
  fi
fi

echo
echo "=== Test Complete ==="
```

