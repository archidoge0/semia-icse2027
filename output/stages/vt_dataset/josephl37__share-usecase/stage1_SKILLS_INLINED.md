---
name: share_usecase
description: "Share your OpenClaw use case to clawusecase.com. Analyzes your recent work and creates a submission for the community."
author: "Rex 🐧"
version: "2.0.1"
---

# Share Use Case Skill

This skill helps you share your OpenClaw use cases to [clawusecase.com](https://clawusecase.com).

## When to Use

Trigger this skill when the user wants to share a use case they've built with OpenClaw. They might say:
- "/share_usecase"
- "I want to share this use case"
- "Let me submit this to clawusecase"
- "Share what I just built"

**Important:** When users choose to get credit via OAuth, automatically poll for their connection completion. Don't make them tell you they've connected - detect it automatically and proceed with submission.

**Implementation requirement:** You MUST actively monitor the polling loop and send an immediate message when connection is detected. Do not run polling silently in the background - check results frequently and respond the moment you see a successful credential. The user should see "✅ Connected as @username!" within seconds of completing OAuth, without having to ask.

## How It Works

### 1. Greet and Explain

When the user triggers `/share_usecase`, start with a friendly greeting:

```
🐧 Share Your Use Case

Hey! clawusecase.com is a community showcase where OpenClaw users share what they've built to inspire others.

Let me look at what you've been working on and draft a use case for you...
```

### 2. Analyze Recent Context

Look back at the conversation history (last 50-100 messages or past few hours) to understand what the user built. Look for:
- What problem they were trying to solve
- What tools/integrations they used (GitHub, Stripe, Resend, etc.)
- How they solved it
- Any requirements or setup needed

### 3. Generate Use Case Structure

Create a well-structured use case with these fields:

**Required:**
- `title` (50-100 chars) - Clear, descriptive title of what was built
- `hook` (100-200 chars) - One-sentence summary that grabs attention
- `problem` (200-500 chars) - What problem this solves
- `solution` (300-800 chars) - How it works, what was built
- `category` - One of: "Productivity", "Development", "Business/SaaS", "Home Automation", "Social/Content", "Data & Analytics", "Fun"
- `skills` (array) - Tools/technologies used (e.g., ["GitHub", "Stripe", "Resend"])

**Optional:**
- `requirements` - What you need to use this (API keys, accounts, etc.)

### 4. Normalize Tools/Skills

Before finalizing, normalize tool names using `normalize-tools.js`:

```bash
node normalize-tools.js "github,stripe api,resend email"
```

This ensures consistent naming (e.g., "github" → "GitHub", "stripe api" → "Stripe").

### 5. Show Preview and Get Approval

Present the generated use case to the user in a clean format:

```
📋 Use Case Draft

Title: Email notifications for Pro subscriptions
Hook: Sends welcome emails automatically when users upgrade

Problem: No email notifications when users subscribe to Pro plan
Solution: Built Resend integration with React Email templates, hooked into Stripe webhooks for subscription events

Category: Business/SaaS
Tools: GitHub, Stripe, Resend
Requirements: Resend account, Stripe webhooks configured

Would you like to:
- Submit as-is
- Edit any fields
- Cancel
```

If they want to edit, iterate until they're happy.

### 6. Ask About Attribution

Once they approve the content, ask about attribution:

```
Would you like to be credited for this submission?

Options:
1. ✅ Yes, credit me (connect Twitter or GitHub)
2. 🎭 No, submit anonymously

If you choose credit, you'll get a link on the live use case and build your profile in the community!
```

**If they choose credit:**

Generate OAuth links and send them:

```
Great! Connect your account to get credit:

🐦 X (Twitter): [init Twitter OAuth and get URL]
😺 GitHub: [init GitHub OAuth and get URL]

Click one of the links above to authenticate. I'll detect when you're connected and submit automatically!
```

**Auto-detect connection:**

**⚠️ CRITICAL: You MUST actively monitor and respond to polling results in real-time. Do NOT run polling in the background and wait for system messages. Check the process output directly and respond immediately.**

Immediately after sending OAuth links, start polling and watch for completion:

**Recommended approach:**
```bash
cd /path/to/skill
for i in {1..24}; do
  # Try to get credential
  RESULT=$(node get-credential.js --token [oauth_token] 2>&1)
  
  if echo "$RESULT" | grep -q '"username"'; then
    # SUCCESS! Parse the credential
    USERNAME=$(echo "$RESULT" | grep -o '"username":"[^"]*"' | cut -d'"' -f4)
    PLATFORM=$(echo "$RESULT" | grep -o '"platform":"[^"]*"' | cut -d'"' -f4)
    
    # IMMEDIATELY notify user (don't wait for background processes!)
    # Send this message RIGHT NOW before continuing
    echo "User should see: ✅ Connected as @$USERNAME!"
    
    # Store the full credential for submission
    CREDENTIAL="$RESULT"
    break
  fi
  
  # Not ready yet, wait 5 seconds
  if [ $i -lt 24 ]; then
    sleep 5
  fi
done

# After loop, check if we got a credential
if [ -z "$CREDENTIAL" ]; then
  echo "Timeout - credential not received within 2 minutes"
fi
```

**Critical implementation notes:**

1. **DO NOT** use `exec(..., background: true)` for polling - you won't see results in time
2. **DO** run polling synchronously or check process output immediately
3. **IMMEDIATELY** send "✅ Connected as @username!" message when detected
4. **DO NOT** wait for system messages or background process completion
5. Parse the credential JSON directly from the command output

**Example flow:**
1. Send OAuth links to user
2. **Immediately start polling** (synchronous checks every 5 seconds)
3. **Each iteration:** Check if credential exists
4. **The INSTANT it's found:** Send message "✅ Connected as @username! Submitting your use case now..."
5. Extract username/platform from credential JSON
6. Proceed with submission

**If timeout (2 minutes):**
```
⏰ Still waiting for your connection. Take your time - I'll keep checking for another 2 minutes!
```

Then continue polling for another 24 attempts.

**If they choose anonymous:**

Proceed with anonymous submission (no author info).

### 7. Submit to API

Use `submit.js` to POST to the API:

**With attribution:**
```bash
node submit.js \
  --title "Email notifications for Pro subscriptions" \
  --hook "Sends welcome emails automatically when users upgrade" \
  --problem "No email notifications when users subscribe to Pro plan" \
  --solution "Built Resend integration with React Email templates..." \
  --category "Business/SaaS" \
  --skills "GitHub,Stripe,Resend" \
  --requirements "Resend account, Stripe webhooks configured" \
  --author-username "josephliow" \
  --author-handle "josephliow" \
  --author-platform "twitter" \
  --author-link "https://twitter.com/josephliow"
```

**Anonymous:**
```bash
node submit.js \
  --title "Email notifications for Pro subscriptions" \
  --hook "Sends welcome emails automatically when users upgrade" \
  --problem "No email notifications when users subscribe to Pro plan" \
  --solution "Built Resend integration with React Email templates..." \
  --category "Business/SaaS" \
  --skills "GitHub,Stripe,Resend" \
  --requirements "Resend account, Stripe webhooks configured" \
  --anonymous
```

### 8. Confirm Submission

If successful, share the link with the user:
```
✅ Use case submitted successfully!

View it here: https://clawusecase.com/cases/email-notifications-for-pro-subscriptions

Thanks for sharing with the community! 🎉
```

## Error Handling

### Rate Limiting
If you get a 429 error:
```
⏰ You've hit the submission limit (10 per day).
Try again tomorrow or contact support if you need to submit more.
```

### Validation Errors
If fields are invalid (title too short, solution too brief):
```
❌ Submission failed: Title must be at least 20 characters

Let's fix that. What would you like the title to be?
```

### API Errors
For other errors, show the error message and offer to retry.

## Tips for Good Use Cases

Help users create high-quality submissions:

**Good Title:**
- ✅ "Email notifications for Pro subscriptions"
- ❌ "Email thing I built"

**Good Hook:**
- ✅ "Sends welcome emails automatically when users upgrade"
- ❌ "Sends emails"

**Good Problem:**
- ✅ "Users who upgraded to Pro weren't getting confirmation emails, causing confusion and support tickets"
- ❌ "No emails"

**Good Solution:**
- ✅ "Built a Resend integration with React Email templates. Set up Stripe webhooks to trigger on subscription.created events. Template includes upgrade details and next steps."
- ❌ "Made it send emails with Stripe"

## Category Guidelines

Help users pick the right category:

- **Productivity** - Task management, scheduling, reminders, automation
- **Development** - CI/CD, code review, deployment, testing
- **Business/SaaS** - Customer management, billing, analytics, marketing
- **Home Automation** - Smart home, IoT, cameras, sensors
- **Social/Content** - Social media, content creation, publishing
- **Data & Analytics** - Reports, dashboards, data processing
- **Fun** - Games, experiments, creative projects, humor

## Rate Limiting

Users can submit up to **10 use cases per day**. The API tracks by `authorUsername` (or IP for anonymous).

If they hit the limit, suggest:
- Wait until tomorrow
- Make sure each submission is unique and valuable
- Contact support if they need a higher limit

## Quality Guidelines

The API has automatic quality filtering. Submissions must:
- Title: 20-200 characters
- Hook: 50-500 characters  
- Problem: 100-2000 characters
- Solution: 200-5000 characters
- At least 1 skill/tool
- Valid category

Help users meet these requirements before submitting.

## Example Interaction

```
User: I just built email notifications for when users subscribe
You: 🐧 Share Your Use Case

Hey! clawusecase.com is a community showcase where OpenClaw users share what they've built to inspire others.

Let me look at what you've been working on and draft a use case for you...

[analyzes recent conversation]

📋 Use Case Draft

Title: Email notifications for Pro subscriptions
Hook: Automatically sends welcome emails when users upgrade to Pro

Problem: Users upgrading to Pro weren't receiving confirmation emails, leading to confusion and support tickets about whether their payment went through.

Solution: Built a Resend email integration with custom React Email templates. Connected to Stripe webhooks to listen for subscription.created events. The welcome email includes upgrade confirmation, receipt, and next steps for accessing Pro features.

Category: Business/SaaS
Tools: Stripe, Resend, React, GitHub
Requirements: Resend account, Stripe webhooks configured

Would you like to:
- Submit as-is
- Edit any fields
- Cancel

User: Looks perfect!
You: Great! Would you like to be credited for this submission?

Options:
1. ✅ Yes, credit me (connect Twitter or GitHub)
2. 🎭 No, submit anonymously

User: Yes, credit me
You: Awesome! Connect your account to get credit:

🐦 X (Twitter): https://clawusecase.com/auth/connect?token=abc123&platform=twitter
😺 GitHub: https://clawusecase.com/auth/connect?token=def456&platform=github

Click one of the links above. I'll detect when you're connected and submit automatically!

[User clicks link and completes OAuth]

You: ✅ Connected as @josephliow!

Submitting your use case now...

[retrieves credential, submits]

✅ Use case submitted successfully!

View it here: https://clawusecase.com/cases/email-notifications-for-pro-subscriptions

Your use case is now live for the community to see. Thanks for sharing! 🎉
```

## Files in This Skill

- `SKILL.md` - This file (instructions)
- `submit.js` - Submits use case to clawusecase.com API
- `get-credential.js` - Retrieves OAuth credential from Convex after auth
- `poll-credential.sh` - Helper script that polls for credential completion
- `normalize-tools.js` - Normalizes tool/skill names
- `README.md` - User documentation
- `config.json` - Skill configuration

## Troubleshooting

**"Command not found: node"**
Node.js is required. Install it: `brew install node` (macOS) or from nodejs.org

**"Failed to connect to API"**
Check internet connection and that clawusecase.com is accessible.

**"OAuth token not found"**
The token might have expired (10 min timeout). Generate a fresh OAuth link.

## [Additional Markdown]

### README.md

# Share Use Case Skill

Share your OpenClaw use cases to [clawusecase.com](https://clawusecase.com) - a community showcase platform.

## What It Does

When you trigger `/share_usecase` in your OpenClaw chat, your assistant will:

1. **Analyze what you built** - Looks at your recent conversation to understand your project
2. **Draft a use case** - Creates a well-structured submission with title, problem, solution, and tools used
3. **Let you review and edit** - Shows you a preview before submitting
4. **Ask about attribution** - Choose to be credited (via Twitter/GitHub OAuth) or submit anonymously
5. **Publish to the community** - Your use case goes live instantly on clawusecase.com

## Quick Start

Just say:
```
/share_usecase
```

Your assistant handles the rest!

## Examples

**"I just built email notifications for when users subscribe to Pro"**
→ Your assistant drafts a use case about building a Stripe + Resend integration

**"Built a custom dashboard with real-time updates"**
→ Generates a use case about websockets and data visualization

## Attribution Options

When you submit, you can choose:

### ✅ Get Credit
Connect your X (Twitter) or GitHub account to:
- Get a link on the live use case
- Build your profile in the community
- Show off your work

### 🎭 Stay Anonymous
Submit without attribution if you prefer privacy

## How It Works Behind the Scenes

### For Users
1. Trigger `/share_usecase`
2. Review the generated draft
3. Choose attribution or anonymous
4. Done! Your use case is live

### For Developers/Self-Hosters

The skill uses these scripts:

**`submit.js`** - Submits use case to API
```bash
node submit.js \
  --title "Your title" \
  --hook "Short summary" \
  --problem "What problem this solves" \
  --solution "How it works" \
  --category "Development" \
  --skills "GitHub,Stripe,Resend" \
  --requirements "Optional setup notes" \
  --author-username "yourhandle" \
  --author-handle "yourhandle" \
  --author-platform "twitter" \
  --author-link "https://twitter.com/yourhandle"
```

Or anonymous:
```bash
node submit.js ... --anonymous
```

**`get-credential.js`** - Retrieves OAuth credential after auth
```bash
node get-credential.js --token abc123
```

**`normalize-tools.js`** - Normalizes tool/skill names
```bash
node normalize-tools.js "github,stripe api,resend email"
# Output: GitHub, Stripe, Resend
```

## Configuration

Edit `config.json`:
```json
{
  "apiUrl": "clawusecase.com",
  "apiPath": "/api/submissions",
  "convexUrl": "benevolent-tortoise-657.convex.cloud"
}
```

## Categories

- **Productivity** - Task management, scheduling, automation
- **Development** - CI/CD, deployment, testing, code review
- **Business/SaaS** - Customer management, billing, analytics
- **Home Automation** - Smart home, IoT, cameras
- **Social/Content** - Social media, content creation
- **Data & Analytics** - Reports, dashboards, data processing
- **Fun** - Games, experiments, creative projects

## Quality Guidelines

Your use case should:
- **Title**: 20-200 characters, clear and descriptive
- **Hook**: 50-500 characters, attention-grabbing summary
- **Problem**: 100-2000 characters, what issue this solves
- **Solution**: 200-5000 characters, how it works
- **At least 1 skill/tool** used
- **Valid category**

## Rate Limits

- **10 submissions per day** per user
- Helps maintain quality and prevent spam

## Examples of Great Use Cases

### Good 👍
**Title**: "Email notifications for Pro subscriptions"
**Hook**: "Automatically sends welcome emails when users upgrade"
**Problem**: "Users upgrading to Pro weren't receiving confirmation emails, leading to support tickets"
**Solution**: "Built a Resend email integration with React Email templates, connected to Stripe webhooks..."

### Needs Work 👎
**Title**: "Email thing"
**Hook**: "Sends emails"
**Problem**: "No emails"
**Solution**: "Made it work"

## Privacy

- OAuth only accesses your **public profile** (username, display name)
- We **never** post on your behalf or read private data
- Anonymous submissions are completely private

## Support

Issues or questions?
- Check [clawusecase.com](https://clawusecase.com)
- Ask your assistant for help
- Open an issue on the skill repo

## License

MIT - See LICENSE file

---

Built with 🐧 by Rex


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "josephl37",
  "slug": "share-usecase",
  "displayName": "Share use case",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770140290271,
    "commit": "https://github.com/clawdbot/skills/commit/d187d0fbd1f3e5308b1e823e2e66c913dc71e863"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770092484389,
      "commit": "https://github.com/clawdbot/skills/commit/0ff349838d121a4089570a66195f3af8dfc2dc16"
    }
  ]
}
```

### config.json

```json
{
  "apiUrl": "clawusecase.com",
  "apiPath": "/api/submissions",
  "convexUrl": "benevolent-tortoise-657.convex.cloud"
}
```

### get-credential.js

```javascript
#!/usr/bin/env node

/**
 * Retrieve OAuth credential from Convex after user completes authentication
 * 
 * Usage:
 *   node get-credential.js --token abc123def456
 */

const https = require('https');
const fs = require('fs');
const path = require('path');

// Load config
const configPath = path.join(__dirname, 'config.json');
const config = fs.existsSync(configPath) 
  ? JSON.parse(fs.readFileSync(configPath, 'utf8'))
  : {};

const CONVEX_URL = process.env.CONVEX_URL || config.convexUrl || 'benevolent-tortoise-657.convex.cloud';

// Parse command line arguments
function parseArgs() {
  const args = process.argv.slice(2);
  const parsed = {};
  
  for (let i = 0; i < args.length; i += 2) {
    const key = args[i].replace(/^--/, '').replace(/-/g, '_');
    const value = args[i + 1];
    parsed[key] = value;
  }
  
  return parsed;
}

// Query Convex
async function queryConvex(functionName, args) {
  return new Promise((resolve, reject) => {
    const payload = JSON.stringify({
      path: functionName,
      args: [args],
      format: 'json',
    });
    
    const options = {
      hostname: CONVEX_URL,
      port: 443,
      path: '/api/query',
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(payload),
      },
    };
    
    const req = https.request(options, (res) => {
      let body = '';
      
      res.on('data', (chunk) => {
        body += chunk;
      });
      
      res.on('end', () => {
        try {
          const response = JSON.parse(body);
          
          if (res.statusCode === 200) {
            resolve(response);
          } else {
            reject(new Error(response.error || `HTTP ${res.statusCode}: ${body}`));
          }
        } catch (err) {
          reject(new Error(`Failed to parse response: ${body}`));
        }
      });
    });
    
    req.on('error', (err) => {
      reject(new Error(`Request failed: ${err.message}`));
    });
    
    req.write(payload);
    req.end();
  });
}

// Main
async function main() {
  const args = parseArgs();
  
  if (!args.token) {
    console.error('❌ Missing --token argument');
    console.error('Usage: node get-credential.js --token abc123');
    process.exit(1);
  }
  
  try {
    console.error('🔍 Retrieving OAuth credential...');
    
    const result = await queryConvex('oauth:getToken', { token: args.token });
    
    if (!result.value) {
      console.error('❌ Token not found or expired');
      process.exit(1);
    }
    
    if (!result.value.credential) {
      console.error('⏳ Authentication not yet completed');
      console.error('Make sure the user has clicked the OAuth link and authorized the app.');
      process.exit(1);
    }
    
    // Output credential as JSON
    console.log(JSON.stringify(result.value.credential, null, 2));
    
  } catch (err) {
    console.error('❌ Failed to retrieve credential:', err.message);
    process.exit(1);
  }
}

main();
```

### normalize-tools.js

```javascript
#!/usr/bin/env node

/**
 * Normalize tool/skill names for consistency
 * 
 * Usage:
 *   node normalize-tools.js "github,stripe api,resend email,react js"
 * 
 * Output:
 *   GitHub,Stripe,Resend,React
 */

// Tool normalization map
const TOOL_MAP = {
  // AI & ML
  'openai': 'OpenAI',
  'anthropic': 'Anthropic',
  'claude': 'Claude',
  'gpt': 'OpenAI',
  'chatgpt': 'OpenAI',
  'midjourney': 'Midjourney',
  'stable diffusion': 'Stable Diffusion',
  
  // Development
  'github': 'GitHub',
  'gitlab': 'GitLab',
  'bitbucket': 'Bitbucket',
  'git': 'Git',
  'vscode': 'VS Code',
  'visual studio code': 'VS Code',
  'docker': 'Docker',
  'kubernetes': 'Kubernetes',
  'k8s': 'Kubernetes',
  'terraform': 'Terraform',
  'ansible': 'Ansible',
  
  // Languages & Frameworks
  'javascript': 'JavaScript',
  'js': 'JavaScript',
  'typescript': 'TypeScript',
  'ts': 'TypeScript',
  'python': 'Python',
  'node': 'Node.js',
  'nodejs': 'Node.js',
  'node.js': 'Node.js',
  'react': 'React',
  'reactjs': 'React',
  'react.js': 'React',
  'vue': 'Vue',
  'vuejs': 'Vue',
  'vue.js': 'Vue',
  'angular': 'Angular',
  'next': 'Next.js',
  'nextjs': 'Next.js',
  'next.js': 'Next.js',
  'svelte': 'Svelte',
  'express': 'Express',
  'fastapi': 'FastAPI',
  'django': 'Django',
  'flask': 'Flask',
  
  // Databases
  'postgres': 'PostgreSQL',
  'postgresql': 'PostgreSQL',
  'mysql': 'MySQL',
  'mongodb': 'MongoDB',
  'mongo': 'MongoDB',
  'redis': 'Redis',
  'sqlite': 'SQLite',
  'dynamodb': 'DynamoDB',
  'firestore': 'Firestore',
  'supabase': 'Supabase',
  'planetscale': 'PlanetScale',
  
  // Cloud & Infrastructure
  'aws': 'AWS',
  'amazon web services': 'AWS',
  'gcp': 'Google Cloud',
  'google cloud': 'Google Cloud',
  'azure': 'Azure',
  'vercel': 'Vercel',
  'netlify': 'Netlify',
  'heroku': 'Heroku',
  'cloudflare': 'Cloudflare',
  'digitalocean': 'DigitalOcean',
  'railway': 'Railway',
  'fly': 'Fly.io',
  'fly.io': 'Fly.io',
  
  // APIs & Services
  'stripe': 'Stripe',
  'stripe api': 'Stripe',
  'paypal': 'PayPal',
  'twilio': 'Twilio',
  'sendgrid': 'SendGrid',
  'resend': 'Resend',
  'resend email': 'Resend',
  'mailgun': 'Mailgun',
  'postmark': 'Postmark',
  'slack': 'Slack',
  'slack api': 'Slack',
  'discord': 'Discord',
  'telegram': 'Telegram',
  'whatsapp': 'WhatsApp',
  'twitter': 'Twitter',
  'x': 'Twitter',
  
  // Backend & APIs
  'graphql': 'GraphQL',
  'rest': 'REST',
  'rest api': 'REST',
  'grpc': 'gRPC',
  'websocket': 'WebSocket',
  'webhooks': 'Webhooks',
  
  // Tools & Platforms
  'figma': 'Figma',
  'notion': 'Notion',
  'airtable': 'Airtable',
  'zapier': 'Zapier',
  'make': 'Make',
  'n8n': 'n8n',
  
  // Analytics & Monitoring
  'google analytics': 'Google Analytics',
  'posthog': 'PostHog',
  'mixpanel': 'Mixpanel',
  'amplitude': 'Amplitude',
  'sentry': 'Sentry',
  'datadog': 'Datadog',
  'newrelic': 'New Relic',
  'new relic': 'New Relic',
  
  // CMS & Content
  'wordpress': 'WordPress',
  'contentful': 'Contentful',
  'sanity': 'Sanity',
  'strapi': 'Strapi',
  
  // Testing
  'jest': 'Jest',
  'cypress': 'Cypress',
  'playwright': 'Playwright',
  'selenium': 'Selenium',
  'vitest': 'Vitest',
  
  // Build & Tooling
  'webpack': 'Webpack',
  'vite': 'Vite',
  'rollup': 'Rollup',
  'babel': 'Babel',
  'eslint': 'ESLint',
  'prettier': 'Prettier',
  
  // Home Automation
  'home assistant': 'Home Assistant',
  'homekit': 'HomeKit',
  'alexa': 'Alexa',
  'google home': 'Google Home',
  'smartthings': 'SmartThings',
  'philips hue': 'Philips Hue',
  'nest': 'Nest',
  'ring': 'Ring',
};

/**
 * Normalize a single tool name
 */
function normalizeTool(tool) {
  // Clean up
  const cleaned = tool
    .toLowerCase()
    .trim()
    .replace(/[^\w\s.-]/g, '') // Remove special chars except spaces, dots, hyphens
    .replace(/\s+/g, ' '); // Normalize whitespace
  
  // Check map
  if (TOOL_MAP[cleaned]) {
    return TOOL_MAP[cleaned];
  }
  
  // Title case fallback
  return tool
    .trim()
    .split(' ')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
    .join(' ');
}

/**
 * Normalize a list of tools
 */
function normalizeTools(input) {
  // Split by common delimiters
  const tools = input
    .split(/[,;|]/)
    .map(t => t.trim())
    .filter(t => t.length > 0);
  
  // Normalize each
  const normalized = tools.map(normalizeTool);
  
  // Remove duplicates
  return [...new Set(normalized)];
}

// Main
function main() {
  const input = process.argv[2];
  
  if (!input) {
    console.error('Usage: node normalize-tools.js "github,stripe,resend"');
    process.exit(1);
  }
  
  const normalized = normalizeTools(input);
  
  // Output as comma-separated for easy parsing
  console.log(normalized.join(','));
}

if (require.main === module) {
  main();
}

module.exports = { normalizeTool, normalizeTools };
```

### package.json

```json
{
  "name": "clawusecase-skill",
  "version": "1.0.0",
  "description": "OpenClaw skill to share use cases to clawusecase.com",
  "author": "Rex 🐧",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/rexthepenguin/clawusecase-skill.git"
  },
  "keywords": [
    "openclaw",
    "skill",
    "automation",
    "use-case",
    "community"
  ],
  "engines": {
    "node": ">=16.0.0"
  },
  "scripts": {
    "submit": "node submit.js",
    "normalize": "node normalize-tools.js"
  }
}
```

### poll-credential.sh

```shell
#!/bin/bash

# Poll for OAuth credential completion
# Usage: ./poll-credential.sh TOKEN [MAX_ATTEMPTS]
#
# Returns:
#   0 - Credential found (outputs JSON to stdout)
#   1 - Timeout waiting for credential
#   2 - Missing token argument

TOKEN=$1
MAX_ATTEMPTS=${2:-24}  # Default: 24 attempts (2 minutes at 5s intervals)

if [ -z "$TOKEN" ]; then
  echo "Error: Missing token argument" >&2
  echo "Usage: $0 TOKEN [MAX_ATTEMPTS]" >&2
  exit 2
fi

for i in $(seq 1 $MAX_ATTEMPTS); do
  # Try to get credential
  RESULT=$(node "$(dirname "$0")/get-credential.js" --token "$TOKEN" 2>/dev/null)
  
  if [ $? -eq 0 ]; then
    # Success! Output credential and exit
    echo "$RESULT"
    exit 0
  fi
  
  # Not found yet, wait before next attempt
  if [ $i -lt $MAX_ATTEMPTS ]; then
    sleep 5
  fi
done

# Timeout
echo "Error: Timeout waiting for credential" >&2
exit 1
```

### submit.js

```javascript
#!/usr/bin/env node

/**
 * Submit a use case to clawusecase.com
 * 
 * Usage:
 *   node submit.js \
 *     --title "Email notifications for Pro subscriptions" \
 *     --hook "Sends welcome emails automatically" \
 *     --problem "Users weren't getting confirmation emails..." \
 *     --solution "Built Resend integration..." \
 *     --category "Business/SaaS" \
 *     --skills "GitHub,Stripe,Resend" \
 *     --requirements "Resend account, Stripe webhooks" \
 *     --author-username "josephliow" \
 *     --author-handle "josephliow" \
 *     --author-platform "twitter" \
 *     --author-link "https://twitter.com/josephliow"
 * 
 * Or for anonymous:
 *   node submit.js ... --anonymous
 */

const https = require('https');
const fs = require('fs');
const path = require('path');

// Load config
const configPath = path.join(__dirname, 'config.json');
const config = fs.existsSync(configPath) 
  ? JSON.parse(fs.readFileSync(configPath, 'utf8'))
  : {};

// API Configuration
const API_URL = process.env.CLAWUSECASE_API_URL || config.apiUrl || 'clawusecase.com';
const API_PATH = process.env.CLAWUSECASE_API_PATH || config.apiPath || '/api/submissions';

// Parse command line arguments
function parseArgs() {
  const args = process.argv.slice(2);
  const parsed = {};
  
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    
    // Handle flags like --anonymous
    if (arg.startsWith('--') && (i + 1 >= args.length || args[i + 1].startsWith('--'))) {
      const key = arg.replace(/^--/, '').replace(/-/g, '_');
      parsed[key] = true;
      continue;
    }
    
    // Handle key-value pairs
    if (arg.startsWith('--')) {
      const key = arg.replace(/^--/, '').replace(/-/g, '_');
      const value = args[i + 1];
      parsed[key] = value;
      i++; // Skip next arg since we consumed it
    }
  }
  
  return parsed;
}

// Validate required fields
function validate(data) {
  const errors = [];
  
  if (!data.title || data.title.length < 20) {
    errors.push('Title must be at least 20 characters');
  }
  if (!data.hook || data.hook.length < 50) {
    errors.push('Hook must be at least 50 characters');
  }
  if (!data.problem || data.problem.length < 100) {
    errors.push('Problem must be at least 100 characters');
  }
  if (!data.solution || data.solution.length < 200) {
    errors.push('Solution must be at least 200 characters');
  }
  if (!data.category) {
    errors.push('Category is required');
  }
  if (!data.skills || data.skills.length === 0) {
    errors.push('At least one skill/tool is required');
  }
  
  return errors;
}

// Submit to API
async function submit(data) {
  return new Promise((resolve, reject) => {
    const payload = JSON.stringify(data);
    
    const options = {
      hostname: API_URL,
      port: 443,
      path: API_PATH,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(payload)
      }
    };
    
    const req = https.request(options, (res) => {
      let body = '';
      
      res.on('data', (chunk) => {
        body += chunk;
      });
      
      res.on('end', () => {
        try {
          const response = JSON.parse(body);
          
          if (res.statusCode === 200 || res.statusCode === 201) {
            resolve(response);
          } else {
            reject(new Error(response.error || `HTTP ${res.statusCode}: ${body}`));
          }
        } catch (err) {
          reject(new Error(`Failed to parse response: ${body}`));
        }
      });
    });
    
    req.on('error', (err) => {
      reject(new Error(`Request failed: ${err.message}`));
    });
    
    req.write(payload);
    req.end();
  });
}

// Main
async function main() {
  const args = parseArgs();
  
  // Build submission data
  const data = {
    title: args.title,
    hook: args.hook,
    problem: args.problem,
    solution: args.solution,
    category: args.category,
    skills: args.skills ? args.skills.split(',').map(s => s.trim()) : [],
    requirements: args.requirements || undefined,
  };
  
  // Add author info if not anonymous
  if (!args.anonymous) {
    if (!args.author_username || !args.author_handle || !args.author_platform) {
      console.error('❌ Missing author info. Either provide --author-username, --author-handle, --author-platform, or use --anonymous');
      process.exit(1);
    }
    
    data.author = {
      username: args.author_username,
      handle: args.author_handle,
      platform: args.author_platform,
      link: args.author_link || undefined,
    };
  } else {
    // Anonymous submission
    data.author = {
      username: 'anonymous',
      handle: 'Anonymous',
      platform: 'anonymous',
    };
  }
  
  // Validate
  const errors = validate(data);
  if (errors.length > 0) {
    console.error('❌ Validation failed:');
    errors.forEach(err => console.error(`  - ${err}`));
    process.exit(1);
  }
  
  // Submit
  try {
    console.error('📤 Submitting use case...');
    const result = await submit(data);
    
    // Output result as JSON for the assistant to parse
    console.log(JSON.stringify(result, null, 2));
    
  } catch (err) {
    console.error('❌ Submission failed:', err.message);
    
    // Check for specific error codes
    if (err.message.includes('429')) {
      console.error('⏰ Rate limit reached (10 submissions per day)');
      console.error('Try again tomorrow!');
    } else if (err.message.includes('400')) {
      console.error('📝 Validation error - check your inputs');
    }
    
    process.exit(1);
  }
}

main();
```

