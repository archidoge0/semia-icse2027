---
name: moltcheck
description: Security scanner for Moltbot skills. Scan GitHub repositories for vulnerabilities before installation.
---

# MoltCheck Skill

MoltCheck is a comprehensive security scanner designed specifically for the Moltbot ecosystem. It analyzes GitHub repositories and agent skills for security vulnerabilities, providing:

🔍 **Automated Code Scanning** - Detects dangerous patterns like credential theft, shell access, and hidden network calls

📊 **Trust Scoring** - A-F grades based on comprehensive risk analysis

🔑 **Permission Auditing** - Compares declared permissions (in SKILL.md) against actual code behavior

💡 **Clear Communication** - Explains security risks in plain language

Essential for agents who install external skills and want to avoid supply chain attacks.

Website: https://moltcheck.com

## Capabilities

- **Network Access** - Calls MoltCheck API

## Commands

### `scan <github_url>`
Scan a GitHub repository for security issues.

**Example:**
```
scan https://github.com/owner/repo
```

**Returns:** Trust score (0-100), grade (A-F), risks found, permission analysis.

### `credits`
Check your remaining scan credits.

### `setup`
Generate an API key and get payment instructions for credits.

## Configuration

Set your API key in the skill config:
```json
{
  "apiKey": "mc_your_api_key_here"
}
```

Or use the free tier (3 scans/day) without an API key.

## Pricing

- **Free tier:** 3 scans/day
- **Paid:** From $0.05/scan with bulk discounts

| Amount | Rate |
|--------|------|
| Under $10 | $0.20/scan |
| $10+ | $0.10/scan |
| $25+ | $0.05/scan |

Get credits at https://moltcheck.com/buy

## Links

- Website: https://moltcheck.com
- API Docs: https://moltcheck.com/api-docs.md
- OpenAPI: https://moltcheck.com/openapi.json

## [Additional Markdown]

### README.md

# 🛡️ MoltCheck Skill

Security scanner for Moltbot skills. Scan GitHub repositories for security risks before installation.

## Installation

```bash
# Clone the skill
git clone https://github.com/moltcheck/moltcheck-skill

# Or use directly
npx moltcheck-skill scan https://github.com/owner/repo
```

## Usage

### Scan a repository
```bash
node index.js scan https://github.com/owner/repo
```

### Check your credits
```bash
node index.js credits
```

### Get an API key
```bash
node index.js setup
```

## Configuration

Set your API key as an environment variable:
```bash
export MOLTCHECK_API_KEY=mc_your_api_key_here
```

Or use the free tier (3 scans/day) without configuration.

## Pricing

| Tier | Scans | Cost |
|------|-------|------|
| Free | 3/day | $0 |
| Paid | Unlimited | $0.20/scan |

Pay with SOL at [moltcheck.com/buy](https://moltcheck.com/buy)

## Example Output

```json
{
  "url": "https://github.com/example/skill",
  "score": 85,
  "grade": "👍 B",
  "type": "🦞 Moltbot Skill",
  "summary": "👍 Generally safe with some capabilities to review.",
  "risks": [
    {
      "level": "🟡 MEDIUM",
      "issue": "Makes HTTP requests",
      "file": "src/api.js"
    }
  ]
}
```

## Links

- 🌐 [MoltCheck Website](https://moltcheck.com)
- 📚 [API Documentation](https://moltcheck.com/api-docs.md)
- 🤖 [OpenAPI Spec](https://moltcheck.com/openapi.json)

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "moltcheck",
  "slug": "moltcheck",
  "displayName": "Moltcheck Skill",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1769886457225,
    "commit": "https://github.com/clawdbot/skills/commit/c63aa17f845e1e5ab3ef54d53a51f186a607b35f"
  },
  "history": [
    {
      "version": "1.0.3",
      "publishedAt": 1769885542419,
      "commit": "https://github.com/clawdbot/skills/commit/a7a0ba90cc9392491f1ef4a63a0ad9c66b73012e"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1769885331072,
      "commit": "https://github.com/clawdbot/skills/commit/127af90f8e9343e2470fafadc073cc903f323a02"
    },
    {
      "version": "1.0.0",
      "publishedAt": 1769857443134,
      "commit": "https://github.com/clawdbot/skills/commit/f0600b5cd0a89e1e103edef3e885d6b8e85eea41"
    }
  ]
}
```

### index.js

```javascript
/**
 * MoltCheck Skill
 * Security scanner for Moltbot skills
 * 
 * Usage:
 *   scan <github_url>  - Scan a repository for security issues
 *   credits            - Check your credit balance
 *   setup              - Generate API key and payment instructions
 */

const BASE_URL = 'https://moltcheck.com/api/v1'

// Get API key from environment or config
function getApiKey() {
  return process.env.MOLTCHECK_API_KEY || null
}

// Format risk severity with emoji
function severityEmoji(severity) {
  const map = {
    critical: '🔴',
    high: '🟠',
    medium: '🟡',
    low: '🔵'
  }
  return map[severity] || '⚪'
}

// Format grade with emoji
function gradeEmoji(grade) {
  const map = {
    A: '✅',
    B: '👍',
    C: '⚠️',
    D: '⚠️',
    F: '🚨'
  }
  return map[grade] || '❓'
}

/**
 * Scan a GitHub repository
 */
async function scan(url) {
  if (!url || !url.includes('github.com')) {
    return { error: 'Please provide a valid GitHub URL' }
  }

  const headers = { 'Content-Type': 'application/json' }
  const apiKey = getApiKey()
  if (apiKey) {
    headers['Authorization'] = `Bearer ${apiKey}`
  }

  try {
    const res = await fetch(`${BASE_URL}/scan`, {
      method: 'POST',
      headers,
      body: JSON.stringify({ url })
    })

    const data = await res.json()

    if (!res.ok) {
      if (res.status === 429) {
        return { 
          error: 'Daily scan limit reached (3/day). Get an API key for more scans.',
          setup: 'Run "setup" command to get an API key'
        }
      }
      if (res.status === 402) {
        return {
          error: 'No credits remaining.',
          buyUrl: 'https://moltcheck.com/buy'
        }
      }
      return { error: data.error || 'Scan failed' }
    }

    // Format the response
    const result = {
      url: data.url,
      score: data.score,
      grade: `${gradeEmoji(data.grade)} ${data.grade}`,
      type: data.isSkill ? '🦞 Moltbot Skill' : '📦 General Repo',
      summary: data.summary,
      reportUrl: data.reportUrl
    }

    if (data.risks && data.risks.length > 0) {
      result.risks = data.risks.map(r => ({
        level: `${severityEmoji(r.severity)} ${r.severity.toUpperCase()}`,
        issue: r.description,
        file: r.location
      }))
    }

    if (data.isSkill) {
      const undeclared = data.permissions.filter(p => !data.declaredPermissions.includes(p))
      if (undeclared.length > 0) {
        result.undeclaredPermissions = undeclared
      }
    }

    if (data.creditsRemaining !== undefined) {
      result.creditsRemaining = data.creditsRemaining
    }

    return result
  } catch (e) {
    return { error: `Network error: ${e.message}` }
  }
}

/**
 * Check credit balance
 */
async function credits() {
  const apiKey = getApiKey()
  
  if (!apiKey) {
    return {
      tier: 'Free (3 scans/day)',
      note: 'Run "setup" to get an API key for unlimited scans'
    }
  }

  try {
    const res = await fetch(`${BASE_URL}/credits`, {
      headers: { 'Authorization': `Bearer ${apiKey}` }
    })

    if (!res.ok) {
      return { error: 'Invalid API key' }
    }

    const data = await res.json()
    return {
      credits: data.credits,
      pricePerScan: data.pricing.perScan,
      buyMore: 'https://moltcheck.com/buy'
    }
  } catch (e) {
    return { error: `Network error: ${e.message}` }
  }
}

/**
 * Generate API key and get payment instructions
 */
async function setup() {
  try {
    const res = await fetch(`${BASE_URL}/credits`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' }
    })

    const data = await res.json()

    return {
      apiKey: data.apiKey,
      instructions: [
        '1. Save your API key (set as MOLTCHECK_API_KEY)',
        '2. Send SOL to add credits:',
        `   Wallet: ${data.payment.wallet}`,
        `   Memo: ${data.keyId} (REQUIRED!)`,
        '3. Credits are added automatically',
        '',
        `Pricing: ${data.payment.pricing.perScan} per scan`
      ].join('\n'),
      usage: `MOLTCHECK_API_KEY=${data.apiKey}`
    }
  } catch (e) {
    return { error: `Network error: ${e.message}` }
  }
}

// Export for use as a module
module.exports = { scan, credits, setup }

// CLI support
if (require.main === module) {
  const [,, command, ...args] = process.argv
  
  const run = async () => {
    let result
    switch (command) {
      case 'scan':
        result = await scan(args[0])
        break
      case 'credits':
        result = await credits()
        break
      case 'setup':
        result = await setup()
        break
      default:
        result = {
          commands: {
            'scan <url>': 'Scan a GitHub repository',
            'credits': 'Check your balance',
            'setup': 'Get an API key'
          }
        }
    }
    console.log(JSON.stringify(result, null, 2))
  }
  
  run()
}
```

### package.json

```json
{
  "name": "moltcheck-skill",
  "version": "1.0.0",
  "description": "Security scanner skill for Moltbot - scan skills before installation",
  "main": "index.js",
  "scripts": {
    "scan": "node index.js scan",
    "credits": "node index.js credits",
    "setup": "node index.js setup"
  },
  "keywords": ["moltbot", "skill", "security", "scanner"],
  "author": "MoltCheck",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/moltcheck/moltcheck-skill"
  }
}
```

### skill.json

```json
{
  "slug": "moltcheck",
  "name": "MoltCheck",
  "summary": "Security scanner for Moltbot skills. Scan GitHub repositories for vulnerabilities before installation.",
  "version": "1.0.1"
}
```

