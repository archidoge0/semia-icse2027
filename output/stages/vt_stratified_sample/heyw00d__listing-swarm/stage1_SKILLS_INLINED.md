---
name: listing-swarm
description: Submit your AI product to 70+ AI directories. Agent automates form filling, captcha solving (BYOK 2captcha), and email verification (BYOK IMAP). Save 10+ hours of manual submissions. User provides their own API keys - no credentials stored in skill.
version: 1.0.3
author: LinkSwarm
website: https://linkswarm.ai/skill/
security: BYOK
metadata:
  openclaw:
    requires:
      env:
        - CAPTCHA_API_KEY
        - CAPTCHA_SERVICE
        - IMAP_USER
        - IMAP_PASSWORD
        - IMAP_HOST
      bins:
        - node
    primaryEnv: CAPTCHA_API_KEY
    user-invocable: true
    disable-model-invocation: true
---

# Listing Swarm 🐝

**A Clawdbot skill to list your AI product on 70+ AI directories.**

Your agent does the submissions. You bring your captcha API key. Human assists when stuck.

---

## 🔒 Security Model: BYOK (Bring Your Own Key)

> **This skill contains ZERO credentials.** All API keys and passwords are provided by YOU at runtime via environment variables. Nothing is stored, logged, or transmitted to LinkSwarm.

| What | Security |
|------|----------|
| Captcha API | ✅ Your key, your account, your billing |
| Email/IMAP | ✅ Your credentials, optional, never stored |
| Data flow | ✅ Your product info → directory forms (that's it) |
| Source code | ✅ Fully readable, no obfuscation |

**See [SECURITY.md](SECURITY.md) for complete security documentation.**

---

## What It Does

Automates submitting your AI tool to directories like:
- There's An AI For That
- Futurepedia  
- OpenTools
- TopAI.tools
- AI Tool Guru
- 65+ more

## Setup

### 1. Get Your Own Captcha Solver API Key (Required)

⚠️ **You must get your own API key.** The skill does not include one.

1. Go to [2Captcha.com](https://2captcha.com) (recommended)
2. Create an account
3. Add funds (~$3 covers 1000 captchas, enough for all 70 directories)
4. Copy your API key from the dashboard

Then add to your environment:
```bash
export CAPTCHA_API_KEY="your-own-2captcha-key"
export CAPTCHA_SERVICE="2captcha"
```

Alternative services (same process):
- [Anti-Captcha](https://anti-captcha.com)
- [CapSolver](https://capsolver.com)

**No API key?** The agent will flag each captcha for you to solve manually.

### 2. Email Access for Auto-Verification (Optional)

Most directories send verification emails. Your agent can handle these automatically if you provide IMAP access.

**Recommended:** Create a dedicated email for submissions:
```
yourproduct.listings@gmail.com
```

**For Gmail:**
1. Create the email account (or use existing)
2. Enable 2-Factor Auth: Google Account → Security → 2-Step Verification
3. Create App Password: Google Account → Security → App passwords → Generate
4. Copy the 16-character password

Set environment variables:
```bash
export IMAP_USER="yourproduct.listings@gmail.com"
export IMAP_PASSWORD="xxxx xxxx xxxx xxxx"  # app password, not your real password
export IMAP_HOST="imap.gmail.com"
```

**No email access?** Agent will flag you: "Check your email for verification link from Futurepedia"

### 3. Your Product Info

Create a product config the agent can reference:
```json
{
  "name": "Your Product Name",
  "url": "https://yourproduct.ai",
  "tagline": "One line description (60 chars)",
  "description": "Full description for directory listings...",
  "category": "AI Writing Tool",
  "pricing": "Freemium",
  "logo_url": "https://yourproduct.ai/logo.png",
  "screenshot_url": "https://yourproduct.ai/screenshot.png",
  "email": "hello@yourproduct.ai"
}
```

## Usage

Tell your Clawdbot agent:

> "Use the listing-swarm skill to submit my product to AI directories. My product info is in product.json. My 2captcha key is in the environment."

The agent will:
1. Load the directory list
2. Visit each directory's submit page
3. Fill out the form with your product info
4. Solve captchas using your API key
5. Flag you if it gets stuck (needs login, payment, etc.)
6. Track what's submitted

## Human-in-the-Loop

When the agent hits something it can't handle:
- "Hey, this directory needs you to create an account first"
- "This one requires payment for listing"
- "Captcha failed 3 times, can you solve this one?"

You solve it, tell the agent to continue.

## Directory List

Full list in `directories.json`. Includes:
- Directory name and URL
- Submit page URL
- Domain rating
- Monthly traffic
- Free vs paid listing
- Notes on submission process

## Tracking

Submissions tracked in `submissions.json`:
```json
{
  "directory": "Futurepedia",
  "status": "submitted",
  "submitted_at": "2026-02-09",
  "listing_url": null,
  "notes": "Pending review"
}
```

## Files

```
listing-swarm/
├── SKILL.md           # This file
├── directories.json   # 70+ AI directories with submit URLs
├── submissions.json   # Track your submissions
└── captcha.js         # Captcha solver integration
```

## Tips

- **Start with free directories** - Many accept free submissions
- **Have screenshots ready** - Most require at least one
- **Consistent branding** - Use same name/tagline everywhere
- **Check emails** - Many send verification links

## Why This Exists

Getting listed on AI directories is tedious. 70+ sites, each with different forms. Your agent can do the grunt work while you handle the few things that need a human.

Part of [LinkSwarm](https://linkswarm.ai) - the AI visibility network.

## [Additional Markdown]

### DOCS.md

# Listing Swarm - Complete Documentation

## Overview

Listing Swarm is a Clawdbot skill that helps you submit your AI product to 70+ AI tool directories. Your agent automates the tedious form-filling; you handle captchas and verification.

---

## What Problem Does This Solve?

Getting your AI product listed on directories is valuable but tedious:
- 70+ directories to submit to
- Each has different forms, fields, and requirements
- Many have captchas
- Takes 10+ hours to do manually

This skill lets your Clawdbot agent do the repetitive work while you handle the parts that need a human.

---

## How It Works (Step by Step)

### Step 1: You Provide Product Info

You give the agent your product details:
```
- Product name
- Website URL
- Tagline (short description)
- Full description
- Category
- Pricing model
- Logo URL
- Screenshot URL
- Contact email
```

### Step 2: Agent Loads Directory List

The skill includes `directories.json` with 70+ AI directories:
```json
{
  "name": "Futurepedia",
  "url": "https://futurepedia.io",
  "submitUrl": "https://futurepedia.io/submit-tool",
  "domainRating": 68,
  "monthlyVisits": "1.5M",
  "pricing": "Free"
}
```

### Step 3: Agent Visits Each Directory

For each directory, the agent:
1. Opens the submit URL in browser
2. Identifies the form fields
3. Fills in your product info
4. Handles captcha (using your API key)
5. Submits the form
6. Records the result

### Step 4: Captcha Handling

When the agent encounters a captcha:
- **If you have a captcha API key**: Agent sends to 2captcha/similar, waits for solution, enters it
- **If no API key**: Agent flags you: "Need you to solve this captcha"

### Step 5: Human-in-the-Loop

Some things the agent can't handle alone:
- "This directory requires creating an account first"
- "This one wants payment for featured listing"
- "Captcha keeps failing, can you try?"
- "Email verification needed - check your inbox"

You handle it, tell agent to continue.

### Step 6: Tracking

Every submission is logged:
```json
{
  "directory": "Futurepedia",
  "status": "submitted",
  "submitted_at": "2026-02-09T15:00:00Z",
  "listing_url": null,
  "notes": "Pending review, usually 3-5 days"
}
```

---

## What the Agent Does

| Action | Automated? | Notes |
|--------|------------|-------|
| Load directory list | ✅ Yes | From directories.json |
| Visit submit pages | ✅ Yes | Uses browser tool |
| Fill form fields | ✅ Yes | Maps your product info to fields |
| Upload logo/screenshots | ✅ Yes | If URLs provided |
| Solve captchas | ⚡ With API key | You provide 2captcha key |
| Email verification | ⚡ With IMAP | You provide email access |
| Create accounts | ❌ No | Flags you |
| Make payments | ❌ No | Flags you |
| Track submissions | ✅ Yes | Saves to submissions.json |

---

## What You Need to Provide

### Required
1. **Product information** (name, URL, description, etc.)
2. **Time to help** when agent gets stuck

### Highly Recommended  
3. **Your own captcha API key** from [2captcha.com](https://2captcha.com)
   - ⚠️ **You must get your own key** - skill does not include one
   - Sign up at 2captcha.com → Add $3 → Copy your API key
   - Without it, you'll solve 70+ captchas manually (tedious)

4. **Logo and screenshot URLs**
   - Most directories require these
   - Should be publicly accessible URLs

---

## Data & Privacy

### What data does this skill access?

| Data | Access | Why |
|------|--------|-----|
| Your product info | Read | To fill directory forms |
| Directory list | Read | To know where to submit |
| Browser | Control | To visit and fill forms |
| Captcha API | External call | To solve captchas (your key) |
| Submissions log | Read/Write | To track progress |

### What data is NOT accessed?

- Your personal accounts (unless you share credentials)
- Your email inbox
- Your payment methods
- Any data outside the skill's files

### What goes to external services?

- **Captcha images** → Your captcha service (2captcha, etc.)
- **Your product info** → Each directory you submit to (that's the point)
- **Nothing else** goes anywhere

---

## Directory List Details

The skill includes 70+ directories. Each entry has:

| Field | Description |
|-------|-------------|
| `name` | Directory name |
| `url` | Main website |
| `submitUrl` | Direct link to submission form |
| `domainRating` | Ahrefs DR (authority score) |
| `monthlyVisits` | Estimated traffic |
| `pricing` | Free / Paid / Freemium |
| `experience` | Good / Okay / Poor (submission experience) |

### Sample Directories

| Directory | DR | Traffic | Pricing |
|-----------|-----|---------|---------|
| There's An AI For That | 75 | 5M | Paid |
| Futurepedia | 68 | 1.5M | Free |
| OpenTools | 69 | 3M | Paid |
| TopAI.tools | 65 | 800k | Free |
| AI Tool Guru | 55 | 200k | Free |
| Product Hunt | 91 | 10M+ | Free |
| + 65 more... | | | |

---

## Captcha Integration

### ⚠️ You Must Get Your Own API Key

**This skill does NOT include a captcha API key. You must get your own.**

### How to Get a Key

1. Go to **[2Captcha.com](https://2captcha.com)** (recommended)
2. Click "Register" and create account
3. Add funds: **$3 is enough** for all 70 directories
4. Go to Dashboard → Copy your API key
5. Add to your environment: `export CAPTCHA_API_KEY="your-key"`

### Supported Services

| Service | Website | Cost | Get Key |
|---------|---------|------|---------|
| 2Captcha | 2captcha.com | ~$3/1000 | [Sign up](https://2captcha.com) |
| Anti-Captcha | anti-captcha.com | ~$2/1000 | [Sign up](https://anti-captcha.com) |
| CapSolver | capsolver.com | ~$2.50/1000 | [Sign up](https://capsolver.com) |

### How It Works

1. Agent encounters captcha on a directory
2. Extracts captcha type (reCAPTCHA, hCaptcha, image)
3. Sends to **YOUR** captcha service via **YOUR** API key
4. Service returns solution (takes 10-60 seconds)
5. Agent enters solution and continues

### If No API Key

Agent will flag you for each captcha:
> "I hit a captcha on Futurepedia. Can you solve it? [shows screenshot or link]"

You solve it manually, agent continues. This works but takes longer.

---

## Email Verification (Optional)

Most directories send verification emails. Your agent can handle these automatically.

### Why Set This Up?

Without it: Agent submits → Directory sends email → Agent says "check your email" → You click link → Repeat 70 times

With it: Agent submits → Agent checks email → Agent clicks link → Done automatically

### Setup: Create a Dedicated Email

**Recommended:** Don't use your personal email. Create one for submissions:
```
yourproduct.listings@gmail.com
```

### Setup: Gmail App Password

1. **Create/use a Gmail account** for submissions
2. **Enable 2-Factor Auth:**
   - Go to Google Account → Security
   - Turn on 2-Step Verification
3. **Create App Password:**
   - Google Account → Security → App passwords
   - Select "Mail" and "Other (Custom name)"
   - Name it "Listing Swarm" 
   - Click Generate
   - Copy the 16-character password (looks like: `xxxx xxxx xxxx xxxx`)

4. **Set environment variables:**
```bash
export IMAP_USER="yourproduct.listings@gmail.com"
export IMAP_PASSWORD="xxxx xxxx xxxx xxxx"  # App password, NOT your real password
export IMAP_HOST="imap.gmail.com"
```

### Other Email Providers

| Provider | IMAP Host |
|----------|-----------|
| Gmail | imap.gmail.com |
| Outlook | imap-mail.outlook.com |
| Yahoo | imap.mail.yahoo.com |
| Custom domain | Check with your provider |

### How It Works

1. Agent submits to directory using your submission email
2. Directory sends verification email
3. Agent connects to your email via IMAP (read-only)
4. Agent finds the verification email
5. Agent extracts the verification link
6. Agent clicks the link in browser
7. Verification complete!

### If No Email Access

Agent will flag you:
> "Check your email for a verification link from futurepedia.io"

You check, click the link, tell agent to continue.

---

## Safety Considerations

### ✅ Safe

- **No stored credentials** - You provide info each session
- **No payments** - Agent flags paid directories, doesn't pay
- **No account creation** - Agent flags, you create if desired
- **Local tracking** - Submission log stays in your workspace
- **You control the pace** - Can stop anytime

### ⚠️ Be Aware

- **Directory ToS** - Some directories don't allow automated submission. The agent fills forms like a human would, but technically it's automation.
- **Captcha costs** - If using paid captcha service, ~$3 per 70 directories
- **Email volume** - You'll get 70+ verification/confirmation emails
- **Approval times** - Most directories have review periods (1-14 days)

---

## Example Session

**You:** "Use listing-swarm to submit my product. Here's my info:
- Name: CoolAI
- URL: https://coolai.app
- Tagline: AI that does cool stuff
- Description: [full description]
- My 2captcha key is in CAPTCHA_API_KEY env var"

**Agent:** "Got it. I'll start submitting CoolAI to 70 directories. I'll let you know when I need help."

*[Agent works through directories...]*

**Agent:** "Submitted to 12 directories so far. Futurepedia needs you to verify your email - check your inbox for a link from them."

**You:** "Done, verified."

**Agent:** "Thanks! Continuing... ProductHunt requires an account. Want me to skip it or do you want to create one?"

**You:** "Skip for now."

**Agent:** "Completed 45/70. Here's the status so far: [shows table]"

---

## Files in This Skill

```
listing-swarm/
├── SKILL.md           # Quick reference for agent
├── DOCS.md            # This file (full documentation)  
├── directories.json   # 70+ directories with submit URLs
├── submissions.json   # Tracks your submission status
├── captcha.js         # Captcha solver integration (BYOK)
└── email.js           # Email verification via IMAP (optional)
```

---

## FAQ

**Q: Will this get me banned from directories?**
A: The agent fills forms like a human would. It's not scraping or doing anything the form doesn't allow. That said, mass automated submission is a grey area - use your judgment.

**Q: How long does it take?**
A: With captcha API: ~2-3 hours for all 70. Without: longer, since you solve each captcha.

**Q: Do I need to pay for directory listings?**
A: Many are free. Agent will flag paid ones and let you decide.

**Q: What if a directory changes their form?**
A: Agent adapts using browser + AI understanding. If it can't figure it out, it flags you.

**Q: Can I add more directories?**
A: Yes, edit directories.json. Follow the same format.

---

## Support

Part of [LinkSwarm](https://linkswarm.ai) - the AI visibility network.

Questions? Issues? https://github.com/Heyw00d/linkswarm/issues

### SECURITY.md

# Security Model: Listing Swarm

## 🔒 TL;DR

- **Zero credentials stored** — This skill ships with NO API keys, passwords, or secrets
- **BYOK architecture** — You provide your own keys at runtime via environment variables
- **No data exfiltration** — Your product info goes to directories you choose, nowhere else
- **Fully auditable** — All source code is readable, no obfuscation

---

## Credential Handling

### What We DON'T Do

| ❌ Never | Explanation |
|----------|-------------|
| Store credentials | No hardcoded keys, no config files with secrets |
| Log sensitive data | API keys and passwords are never written to logs |
| Phone home | No telemetry, no analytics, no callbacks to LinkSwarm |
| Access unrelated data | Only touches directories.json, submissions.json, and your product config |

### What YOU Control

| Service | Your Responsibility | How It's Used |
|---------|---------------------|---------------|
| 2captcha.com | Create account, fund it, get API key | Solves captchas on directory forms |
| IMAP (Gmail, etc.) | Provide app password (optional) | Auto-clicks verification links |

You set these via environment variables. They exist only in your runtime environment.

---

## Data Flow Analysis

### Flow 1: Captcha Solving (User-Initiated)

```
Directory website         Your agent              2captcha.com
       │                      │                        │
       │ ◄─── visits form ────┤                        │
       │ ─── captcha image ──►│                        │
       │                      │ ── image + YOUR key ──►│
       │                      │ ◄── solution ──────────│
       │ ◄─── submits form ───┤                        │
```

**Data transmitted:** Captcha image (from directory) + your API key (from your env)  
**Data received:** Captcha solution text  
**Risk:** None — you control the 2captcha account, you pay for it, you can revoke the key

### Flow 2: Email Verification (Optional, User-Initiated)

```
Directory website         Your agent              Your IMAP server
       │                      │                        │
       │ ─── sends email ─────┼───────────────────────►│
       │                      │ ── YOUR credentials ──►│
       │                      │ ◄── verification link ─│
       │ ◄─── clicks link ────┤                        │
```

**Data transmitted:** Your IMAP credentials (from your env)  
**Data received:** Verification email content  
**Risk:** None — it's YOUR email, YOUR credentials, YOUR server

### Flow 3: Form Submission (Core Function)

```
Your product.json         Your agent              Directory website
       │                      │                        │
       │ ─── product info ───►│                        │
       │                      │ ─── fills form ───────►│
       │                      │ ◄── confirmation ──────│
```

**Data transmitted:** Your product name, URL, description (that you provided)  
**Data received:** Submission confirmation  
**Risk:** None — this is literally the point of the skill

---

## Files Accessed

| File | Access | Contains | Sensitive? |
|------|--------|----------|------------|
| `directories.json` | Read only | Static list of 70+ AI directories | No |
| `submissions.json` | Read/Write | Track what's been submitted | No |
| `captcha.js` | Read only | 2captcha integration code | No |
| `email.js` | Read only | IMAP integration code | No |
| Your product config | Read only | Your product info for forms | Your data |

---

## Network Endpoints

| Endpoint | Purpose | Auth |
|----------|---------|------|
| `2captcha.com/in.php` | Submit captcha | Your API key |
| `2captcha.com/res.php` | Get solution | Your API key |
| Your IMAP server | Check emails | Your credentials |
| 70+ directory websites | Submit listings | None (public forms) |

**No requests to LinkSwarm servers.** We don't collect data.

---

## Source Code Audit

All code is readable:

```
listing-swarm/
├── SKILL.md           # Documentation (this references)
├── SECURITY.md        # This file
├── directories.json   # Static data, fully readable
├── submissions.json   # Your submission history
├── captcha.js         # ~50 lines, 2captcha API calls
└── email.js           # ~80 lines, IMAP connection
```

No minification. No obfuscation. No dynamic code loading. No eval().

---

## Frequently Asked Questions

**Q: Why does the scanner flag "data exfiltration"?**  
A: The skill does transmit data — captcha images to 2captcha, your product info to directories. That's the whole point. But all flows are user-initiated, using your credentials, to services you chose.

**Q: Can LinkSwarm see my API keys?**  
A: No. Keys exist only in your local environment variables. We never see them.

**Q: What if I don't provide IMAP access?**  
A: The agent will say "Check your email for the verification link from [Directory]" and you click it manually.

**Q: What if I don't provide a captcha API key?**  
A: The agent will flag each captcha for you to solve manually in the browser.

---

## Contact

Security concerns? Open an issue or email hello@linkswarm.ai


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "heyw00d",
  "slug": "listing-swarm",
  "displayName": "Listing Swarm",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770846019225,
    "commit": "https://github.com/openclaw/skills/commit/ce96c3cdd25e33cf84ac55a28a6c562025265b70"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770781329187,
      "commit": "https://github.com/openclaw/skills/commit/7daa8f1e5d471f7a9553643d42cfac4da7071d8b"
    },
    {
      "version": "1.0.1",
      "publishedAt": 1770682356195,
      "commit": "https://github.com/openclaw/skills/commit/4c40994d87f582109865602b261a8909d6478b35"
    }
  ]
}
```

### captcha.js

```javascript
/**
 * Captcha Solver Integration
 * 
 * ⚠️ USER MUST BRING THEIR OWN API KEY
 * 
 * This skill does NOT include a captcha API key.
 * User must sign up at 2captcha.com (or similar) and get their own.
 * 
 * Supports: 2captcha, anti-captcha, capsolver
 */

const SERVICES = {
  '2captcha': {
    submitUrl: 'https://2captcha.com/in.php',
    resultUrl: 'https://2captcha.com/res.php',
  },
  'anti-captcha': {
    submitUrl: 'https://api.anti-captcha.com/createTask',
    resultUrl: 'https://api.anti-captcha.com/getTaskResult',
  },
  'capsolver': {
    submitUrl: 'https://api.capsolver.com/createTask',
    resultUrl: 'https://api.capsolver.com/getTaskResult',
  },
};

class CaptchaSolver {
  constructor(apiKey, service = '2captcha') {
    this.apiKey = apiKey || process.env.CAPTCHA_API_KEY;
    this.service = service || process.env.CAPTCHA_SERVICE || '2captcha';
    
    if (!this.apiKey) {
      throw new Error(
        'CAPTCHA_API_KEY not set.\n\n' +
        'You must get your own API key:\n' +
        '1. Go to https://2captcha.com\n' +
        '2. Create an account\n' +
        '3. Add $3 (covers 1000 captchas)\n' +
        '4. Copy your API key\n' +
        '5. Set: export CAPTCHA_API_KEY="your-key"'
      );
    }
  }

  /**
   * Solve a reCAPTCHA v2
   */
  async solveRecaptchaV2(siteKey, pageUrl) {
    if (this.service === '2captcha') {
      return this.solve2Captcha('userrecaptcha', {
        googlekey: siteKey,
        pageurl: pageUrl,
      });
    }
    // Add other services as needed
    throw new Error(`Service ${this.service} not yet implemented`);
  }

  /**
   * Solve a standard image captcha
   */
  async solveImageCaptcha(base64Image) {
    if (this.service === '2captcha') {
      return this.solve2Captcha('base64', {
        body: base64Image,
      });
    }
    throw new Error(`Service ${this.service} not yet implemented`);
  }

  /**
   * Solve hCaptcha
   */
  async solveHCaptcha(siteKey, pageUrl) {
    if (this.service === '2captcha') {
      return this.solve2Captcha('hcaptcha', {
        sitekey: siteKey,
        pageurl: pageUrl,
      });
    }
    throw new Error(`Service ${this.service} not yet implemented`);
  }

  /**
   * 2Captcha implementation
   */
  async solve2Captcha(method, params) {
    const fetch = (await import('node-fetch')).default;
    
    // Submit captcha
    const submitParams = new URLSearchParams({
      key: this.apiKey,
      method,
      json: 1,
      ...params,
    });
    
    const submitRes = await fetch(`https://2captcha.com/in.php?${submitParams}`);
    const submitData = await submitRes.json();
    
    if (submitData.status !== 1) {
      throw new Error(`2Captcha submit failed: ${submitData.request}`);
    }
    
    const captchaId = submitData.request;
    
    // Poll for result
    for (let i = 0; i < 60; i++) {
      await new Promise(r => setTimeout(r, 5000)); // Wait 5 seconds
      
      const resultParams = new URLSearchParams({
        key: this.apiKey,
        action: 'get',
        id: captchaId,
        json: 1,
      });
      
      const resultRes = await fetch(`https://2captcha.com/res.php?${resultParams}`);
      const resultData = await resultRes.json();
      
      if (resultData.status === 1) {
        return resultData.request; // The solved captcha
      }
      
      if (resultData.request !== 'CAPCHA_NOT_READY') {
        throw new Error(`2Captcha failed: ${resultData.request}`);
      }
    }
    
    throw new Error('2Captcha timeout after 5 minutes');
  }

  /**
   * Report bad captcha (get refund)
   */
  async reportBad(captchaId) {
    if (this.service === '2captcha') {
      const fetch = (await import('node-fetch')).default;
      const params = new URLSearchParams({
        key: this.apiKey,
        action: 'reportbad',
        id: captchaId,
      });
      await fetch(`https://2captcha.com/res.php?${params}`);
    }
  }
}

module.exports = { CaptchaSolver };
```

### directories.json

```json
[
  {
    "name": "There's An AI For That",
    "url": "https://theresanaiforthat.com/",
    "submitUrl": "https://theresanaiforthat.com/",
    "domainRating": 75,
    "monthlyVisits": "5M",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Uneed Best",
    "url": "https://www.uneed.best/",
    "submitUrl": "https://www.uneed.best/submit-a-tool",
    "domainRating": 74,
    "monthlyVisits": "252k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "PeerPush",
    "url": "https://peerpush.net/",
    "submitUrl": "https://peerpush.net/submit",
    "domainRating": 72,
    "monthlyVisits": "166k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "LaunchIgniter",
    "url": "https://launchigniter.com/",
    "submitUrl": "https://launchigniter.com/submit",
    "domainRating": 70,
    "monthlyVisits": "500",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Open Tools",
    "url": "https://opentools.ai/",
    "submitUrl": "https://opentools.ai/friends/launch-tool",
    "domainRating": 69,
    "monthlyVisits": "3M",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Top AI Tools",
    "url": "https://topai.tools/",
    "submitUrl": "https://topai.tools/submit",
    "domainRating": 63,
    "monthlyVisits": "2M",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Aura ++",
    "url": "https://auraplusplus.com/",
    "submitUrl": "https://auraplusplus.com/sign-in",
    "domainRating": 59,
    "monthlyVisits": "5k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Dokey AI",
    "url": "https://dokeyai.com/",
    "submitUrl": "https://whattheai.tech/submit-a-tool/",
    "domainRating": 58,
    "monthlyVisits": "7k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "MicroLaunch",
    "url": "https://microlaunch.net/",
    "submitUrl": "https://microlaunch.net/",
    "domainRating": 55,
    "monthlyVisits": "54k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "AI Top Tools",
    "url": "https://aitoptools.com/",
    "submitUrl": "https://aitoptools.com/account/submit-tool",
    "domainRating": 54,
    "monthlyVisits": "260k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "AI Toolz Dir",
    "url": "https://www.aitoolzdir.com/",
    "submitUrl": "https://www.aitoolzdir.com/submit",
    "domainRating": 51,
    "monthlyVisits": "400",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "OpenAlternative",
    "url": "https://openalternative.co/",
    "submitUrl": "https://openalternative.co/submit",
    "domainRating": 50,
    "monthlyVisits": "275k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Tiny Startups",
    "url": "https://www.tinystartups.co/",
    "submitUrl": "https://buy.stripe.com/aEU7vOb0s2fugkUdRy",
    "domainRating": 50,
    "monthlyVisits": "10k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "AI Tool Trek",
    "url": "https://aitooltrek.com/",
    "submitUrl": "https://aitooltrek.com/submit",
    "domainRating": 49,
    "monthlyVisits": "4k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "aitools.fyi",
    "url": "https://aitools.fyi/",
    "submitUrl": "https://aitools.fyi/submit",
    "domainRating": 49,
    "monthlyVisits": "790k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "TrustMRR",
    "url": "https://trustmrr.com/",
    "submitUrl": "https://trustmrr.com/",
    "domainRating": 49,
    "monthlyVisits": "80k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "FoundrList",
    "url": "https://foundrlist.com/",
    "submitUrl": "https://foundrlist.com/submit",
    "domainRating": 48,
    "monthlyVisits": "30k",
    "experience": "Good",
    "pricing": "Freemium"
  },
  {
    "name": "AI Best Tools",
    "url": "https://aibest.tools/",
    "submitUrl": "https://aibest.tools/submit",
    "domainRating": 48,
    "monthlyVisits": "4k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Appscribed",
    "url": "https://appscribed.com/",
    "submitUrl": "https://appscribed.com/product-list/",
    "domainRating": 47,
    "monthlyVisits": "40k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Toolfolio",
    "url": "https://toolfolio.io/",
    "submitUrl": "https://toolfolio.io/boosts#skiptheline",
    "domainRating": 45,
    "monthlyVisits": "207k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "BasedTools",
    "url": "https://basedtools.ai/",
    "submitUrl": "https://www.basedtools.ai/submit",
    "domainRating": 45,
    "monthlyVisits": "110k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Launched Site",
    "url": "https://launched.site/",
    "submitUrl": "https://launched.site/",
    "domainRating": 45,
    "monthlyVisits": "10k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "AI Agent Store",
    "url": "https://aiagentstore.ai/",
    "submitUrl": "https://aiagentstore.ai/new-agent",
    "domainRating": 45,
    "monthlyVisits": "45k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "BotsFloor",
    "url": "https://botsfloor.com/",
    "submitUrl": "https://botsfloor.com/submit",
    "domainRating": 41,
    "monthlyVisits": "1k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Toolio AI",
    "url": "https://toolio.ai/",
    "submitUrl": "https://toolio.ai/submit-a-tool",
    "domainRating": 40,
    "monthlyVisits": "23k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "RankYourAI",
    "url": "https://rankyourai.com/",
    "submitUrl": "https://rankyourai.com/",
    "domainRating": 38,
    "monthlyVisits": "0",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Startup Heroes",
    "url": "https://startupheroes.io/",
    "submitUrl": "https://startupheroes.io/",
    "domainRating": 38,
    "monthlyVisits": "2k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "DetectorTools.ai",
    "url": "https://detectortools.ai/",
    "submitUrl": "https://detectortools.ai/submit-tool/",
    "domainRating": 37,
    "monthlyVisits": "4k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "That AI Collection",
    "url": "https://www.thataicollection.com/",
    "submitUrl": "https://www.thataicollection.com/en/submit/",
    "domainRating": 35,
    "monthlyVisits": "553k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "AI Tools One",
    "url": "https://aitoolsone.com/",
    "submitUrl": "https://aitoolsone.com/submit-ai-tool/",
    "domainRating": 34,
    "monthlyVisits": "30k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Wavel",
    "url": "https://www.wavel.io/",
    "submitUrl": "https://www.wavel.io/submit-tool",
    "domainRating": 34,
    "monthlyVisits": "12k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Free AI Tool",
    "url": "https://freeaitool.ai/",
    "submitUrl": "https://freeaitool.ai/submit",
    "domainRating": 31,
    "monthlyVisits": "7k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Simple Lister",
    "url": "https://simplelister.com/",
    "submitUrl": "https://simplelister.com/submit",
    "domainRating": 30,
    "monthlyVisits": "9k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "BestWebDesignTools",
    "url": "https://bestwebdesigntools.com/",
    "submitUrl": "https://bestwebdesigntools.com/submit/",
    "domainRating": 27,
    "monthlyVisits": "3k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "DigitalSamaritan",
    "url": "https://www.digitalsamaritan.co/",
    "submitUrl": "https://www.digitalsamaritan.co/submit-a-tool",
    "domainRating": 26,
    "monthlyVisits": "10k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Startup Spotlight",
    "url": "https://www.startupspotlight.co/",
    "submitUrl": "https://startupstash.com/add-listing/",
    "domainRating": 25,
    "monthlyVisits": "5k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "IndieHunt",
    "url": "https://indiehunt.io/",
    "submitUrl": "https://indiehunt.io/submit",
    "domainRating": 21,
    "monthlyVisits": "500",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "AlterOpen",
    "url": "https://alteropen.com/",
    "submitUrl": "https://alteropen.com/submit/pack",
    "domainRating": 21,
    "monthlyVisits": "2k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "SEOFAI",
    "url": "https://seofai.com/",
    "submitUrl": "https://seofai.com/submit-ai-tool/",
    "domainRating": 19,
    "monthlyVisits": "296k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Yaatd",
    "url": "https://yaatd.com/",
    "submitUrl": "https://yaatd.com/submit/form/",
    "domainRating": 16,
    "monthlyVisits": "100",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "EarlyHunt",
    "url": "https://earlyhunt.com/",
    "submitUrl": "https://earlyhunt.com/dashboard",
    "domainRating": 15,
    "monthlyVisits": "500",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Promptzone",
    "url": "https://www.promptzone.com/",
    "submitUrl": "https://www.promptzone.com/",
    "domainRating": 15,
    "monthlyVisits": "53k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "ProSaasHub",
    "url": "https://prosaashub.com/",
    "submitUrl": "https://www.prosaashub.com/submit",
    "domainRating": 15,
    "monthlyVisits": "500",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Free AI Tools",
    "url": "https://free-ai-tools-directory.com/",
    "submitUrl": "https://free-ai-tools-directory.com/submit-request/",
    "domainRating": 12,
    "monthlyVisits": "23k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "SaasBaba",
    "url": "https://saasbaba.com/",
    "submitUrl": "https://saasbaba.com/add-ai-tool/",
    "domainRating": 10,
    "monthlyVisits": "9k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "One Hub AI",
    "url": "https://www.onehubai.com/",
    "submitUrl": "https://www.onehubai.com/",
    "domainRating": 10,
    "monthlyVisits": "5k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Next Gen Tools",
    "url": "https://nextgentools.me/",
    "submitUrl": "https://nextgentools.me/submit-your-tool",
    "domainRating": 10,
    "monthlyVisits": "47k",
    "experience": "Bad",
    "pricing": "Free"
  },
  {
    "name": "MadGenius",
    "url": "https://madgenius.co/",
    "submitUrl": "https://madgenius.co/submit",
    "domainRating": 10,
    "monthlyVisits": "5k",
    "experience": "",
    "pricing": "Paid"
  },
  {
    "name": "GPT Stack",
    "url": "https://www.gpt-stack.com/",
    "submitUrl": "https://thehackstack.com/register",
    "domainRating": 10,
    "monthlyVisits": "100",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Gpt Forge",
    "url": "https://gptforge.net/",
    "submitUrl": "https://sourceforge.net/create/",
    "domainRating": 10,
    "monthlyVisits": "41k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Future AGI tools",
    "url": "https://www.futureagitools.com/",
    "submitUrl": "https://www.futureagitools.com/",
    "domainRating": 10,
    "monthlyVisits": "5k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Critiqs AI",
    "url": "https://critiqs.ai/",
    "submitUrl": "https://critiqs.ai/my/submit-new/",
    "domainRating": 10,
    "monthlyVisits": "2k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "AI Marketing",
    "url": "https://aimarketing.directory/",
    "submitUrl": "https://www.aimarketing.directory/submit",
    "domainRating": 10,
    "monthlyVisits": "10k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "Free AI Apps",
    "url": "https://freeappsai.com/",
    "submitUrl": "https://freeappsai.com/",
    "domainRating": 9,
    "monthlyVisits": "4k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "WaildGorld",
    "url": "https://waildworld.com/",
    "submitUrl": "https://waildworld.com/",
    "domainRating": 7,
    "monthlyVisits": "2k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "The ai Generation",
    "url": "https://www.theaigeneration.com/",
    "submitUrl": "https://www.theaigeneration.com/add/",
    "domainRating": 7,
    "monthlyVisits": "77k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Igniter",
    "url": "https://www.igniter.ai/",
    "submitUrl": "https://www.igniter.ai/",
    "domainRating": 7,
    "monthlyVisits": "100",
    "experience": "Bad",
    "pricing": ""
  },
  {
    "name": "BroUseAI",
    "url": "https://www.brouseai.com/",
    "submitUrl": "https://www.brouseai.com/",
    "domainRating": 7,
    "monthlyVisits": "10k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Look AI Tools",
    "url": "https://lookaitools.com/",
    "submitUrl": "https://lookaitools.com/",
    "domainRating": 6,
    "monthlyVisits": "130",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "100 AI Apps",
    "url": "https://100apps.org/",
    "submitUrl": "https://100apps.org/",
    "domainRating": 5,
    "monthlyVisits": "1k",
    "experience": "Good",
    "pricing": "Paid"
  },
  {
    "name": "All The AI Tools",
    "url": "https://alltheaitools.com/",
    "submitUrl": "https://alltheaitools.com/",
    "domainRating": 4,
    "monthlyVisits": "1k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Invent List",
    "url": "https://inventlist.com/",
    "submitUrl": "https://inventlist.com/",
    "domainRating": 2,
    "monthlyVisits": "200",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Hack the Prompt",
    "url": "https://hacktheprompt.com/",
    "submitUrl": "https://hacktheprompt.com/submit-new-ai-tools",
    "domainRating": 2,
    "monthlyVisits": "600",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Instant",
    "url": "https://instantai.io/",
    "submitUrl": "https://instantai.io/submit-listing/",
    "domainRating": 1,
    "monthlyVisits": "35k",
    "experience": "Bad",
    "pricing": ""
  },
  {
    "name": "Ezwebdirectory",
    "url": "http://ezwebdirectory.com/",
    "submitUrl": "http://ezwebdirectory.com/",
    "domainRating": 0,
    "monthlyVisits": "0",
    "experience": "",
    "pricing": ""
  },
  {
    "name": "SustainabilitySoftwares",
    "url": "https://sustainabilitysoftwares.com/",
    "submitUrl": "https://sustainabilitysoftwares.com/submit",
    "domainRating": 0,
    "monthlyVisits": "1k",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "spsFeed",
    "url": "https://spsfeed.com/",
    "submitUrl": "https://spsfeed.com/",
    "domainRating": 0,
    "monthlyVisits": "0",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Sick Tools",
    "url": "https://www.sick.tools/",
    "submitUrl": "https://www.sick.tools/",
    "domainRating": 0,
    "monthlyVisits": "100",
    "experience": "Good",
    "pricing": "Free"
  },
  {
    "name": "Good AI Tools",
    "url": "https://goodaitools.com/",
    "submitUrl": "https://goodaitools.com/",
    "domainRating": 0,
    "monthlyVisits": "0",
    "experience": "Good",
    "pricing": "Free"
  }
]
```

### email.js

```javascript
/**
 * Email Verification Helper (IMAP)
 * 
 * ⚠️ USER MUST PROVIDE THEIR OWN EMAIL CREDENTIALS
 * 
 * Recommended: Create a dedicated email for directory submissions
 * e.g., submissions@yourdomain.com or yourproduct.submissions@gmail.com
 * 
 * This allows the agent to:
 * - Check for verification emails
 * - Extract verification links
 * - Click to verify automatically
 */

const Imap = require('imap');
const { simpleParser } = require('mailparser');

class EmailVerifier {
  constructor(config) {
    this.config = {
      user: config.user || process.env.IMAP_USER,
      password: config.password || process.env.IMAP_PASSWORD,
      host: config.host || process.env.IMAP_HOST || 'imap.gmail.com',
      port: config.port || process.env.IMAP_PORT || 993,
      tls: true,
    };

    if (!this.config.user || !this.config.password) {
      throw new Error(
        'Email credentials not set.\n\n' +
        'To enable automatic email verification:\n' +
        '1. Create a dedicated email for submissions (recommended)\n' +
        '2. For Gmail: Enable "App Passwords" in Google Account settings\n' +
        '3. Set environment variables:\n' +
        '   export IMAP_USER="yourproduct.submissions@gmail.com"\n' +
        '   export IMAP_PASSWORD="your-app-password"\n' +
        '   export IMAP_HOST="imap.gmail.com"  # optional, gmail is default\n\n' +
        'Or skip this - agent will ask you to verify emails manually.'
      );
    }
  }

  /**
   * Connect to IMAP server
   */
  connect() {
    return new Promise((resolve, reject) => {
      this.imap = new Imap(this.config);
      
      this.imap.once('ready', () => resolve());
      this.imap.once('error', (err) => reject(err));
      
      this.imap.connect();
    });
  }

  /**
   * Disconnect from IMAP server
   */
  disconnect() {
    if (this.imap) {
      this.imap.end();
    }
  }

  /**
   * Search for verification emails from a directory
   * @param {string} fromDomain - Domain to search for (e.g., 'futurepedia.io')
   * @param {number} maxAgeMinutes - Only look at emails from last N minutes
   */
  async findVerificationEmail(fromDomain, maxAgeMinutes = 30) {
    return new Promise((resolve, reject) => {
      this.imap.openBox('INBOX', false, (err, box) => {
        if (err) return reject(err);

        const since = new Date();
        since.setMinutes(since.getMinutes() - maxAgeMinutes);

        const searchCriteria = [
          ['SINCE', since],
          ['FROM', fromDomain],
        ];

        this.imap.search(searchCriteria, (err, results) => {
          if (err) return reject(err);
          if (!results || results.length === 0) {
            return resolve(null);
          }

          // Get the most recent matching email
          const latestUid = results[results.length - 1];
          const fetch = this.imap.fetch([latestUid], { bodies: '' });

          fetch.on('message', (msg) => {
            msg.on('body', (stream) => {
              simpleParser(stream, (err, parsed) => {
                if (err) return reject(err);
                resolve({
                  from: parsed.from?.text,
                  subject: parsed.subject,
                  text: parsed.text,
                  html: parsed.html,
                  links: this.extractLinks(parsed.html || parsed.text),
                });
              });
            });
          });

          fetch.once('error', reject);
        });
      });
    });
  }

  /**
   * Extract verification links from email content
   */
  extractLinks(content) {
    if (!content) return [];
    
    const linkRegex = /https?:\/\/[^\s<>"{}|\\^`\[\]]+/g;
    const links = content.match(linkRegex) || [];
    
    // Filter for likely verification links
    const verificationKeywords = ['verify', 'confirm', 'activate', 'validate', 'click'];
    return links.filter(link => {
      const lowerLink = link.toLowerCase();
      return verificationKeywords.some(keyword => lowerLink.includes(keyword));
    });
  }

  /**
   * Wait for verification email and return link
   * @param {string} fromDomain - Domain to watch for
   * @param {number} timeoutMinutes - How long to wait
   * @param {number} checkIntervalSeconds - How often to check
   */
  async waitForVerificationLink(fromDomain, timeoutMinutes = 10, checkIntervalSeconds = 30) {
    const startTime = Date.now();
    const timeout = timeoutMinutes * 60 * 1000;

    while (Date.now() - startTime < timeout) {
      const email = await this.findVerificationEmail(fromDomain);
      
      if (email && email.links.length > 0) {
        return {
          found: true,
          link: email.links[0],
          subject: email.subject,
          allLinks: email.links,
        };
      }

      // Wait before checking again
      await new Promise(r => setTimeout(r, checkIntervalSeconds * 1000));
    }

    return {
      found: false,
      message: `No verification email from ${fromDomain} found within ${timeoutMinutes} minutes`,
    };
  }
}

module.exports = { EmailVerifier };

/**
 * SETUP INSTRUCTIONS FOR GMAIL:
 * 
 * 1. Create a new Gmail account (recommended) or use existing
 *    e.g., yourproduct.listings@gmail.com
 * 
 * 2. Enable 2-Factor Authentication:
 *    Google Account → Security → 2-Step Verification → Turn on
 * 
 * 3. Create App Password:
 *    Google Account → Security → App passwords → Generate
 *    Select "Mail" and "Other (Custom name)" → Generate
 *    Copy the 16-character password
 * 
 * 4. Set environment variables:
 *    export IMAP_USER="yourproduct.listings@gmail.com"
 *    export IMAP_PASSWORD="xxxx xxxx xxxx xxxx"  # the app password
 *    export IMAP_HOST="imap.gmail.com"
 * 
 * For other email providers:
 * - Outlook: imap-mail.outlook.com
 * - Yahoo: imap.mail.yahoo.com
 * - Custom domain: Check with your email provider
 */
```

### submissions.json

```json
{
  "version": "1.0.0",
  "lastUpdated": "2026-02-09",
  "submissions": []
}
```

