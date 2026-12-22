---
name: gatecrash-forms
description: CLI-first form builder with BYOK philosophy. Generate beautiful HTML forms from JSON schemas, handle submissions via your own SMTP server, store responses locally. Kimi Claw native. We crash gates, we don't build new ones.
metadata:
  {
    "openclaw":
      {
        "emoji": "🚀",
        "requires": { "bins": ["gatecrash-forms", "node"] },
        "install":
          [
            {
              "id": "npm-global",
              "kind": "node",
              "package": "gatecrash-forms",
              "bins": ["gatecrash-forms"],
              "label": "Install GateCrash Forms globally (npm)",
            },
          ],
      },
  }
---

# GateCrash Forms Skill

**CLI-first form builder with BYOK (Bring Your Own Keys) philosophy**

Generate beautiful, secure HTML forms from JSON schemas. Email notifications via YOUR SMTP server, response storage on YOUR infrastructure. No external services, no gatekeeping.

## ✨ Kimi Claw Ready

**Perfect for Kimi's 24/7 cloud agents:**
- ✅ Works natively in Kimi.com browser tabs
- ✅ Installed via ClawHub's 5,000+ skill library
- ✅ 40GB cloud storage for form responses
- ✅ Agent-friendly email providers (agentmail.to, Resend)

Your AI assistant can now generate and manage forms for you!

## Quick Start

### Generate a Form

```bash
./scripts/generate.sh examples/feedback.json output.html
```

### Start Server

```bash
./scripts/serve.sh 3000
```

Visits http://localhost:3000 to see all forms.

### Initialize Project

```bash
./scripts/init.sh
```

Creates `forms/` and `responses/` directories with example forms.

## Features

- 🎨 **8+ Field Types:** text, email, textarea, select, radio, checkbox, scale/rating, date
- 🔒 **Security Hardened:** XSS prevention, CSRF tokens, honeypot spam protection, rate limiting
- 📧 **BYOK Email:** Use your own SMTP server (Zoho, Gmail, SendGrid, etc.)
- 💾 **Local Storage:** Responses saved as JSON or CSV
- 🎨 **Beautiful UI:** Gradient purple theme, responsive design
- 🚀 **Self-Hosted:** Deploy anywhere Node.js runs

## Configuration

Set up your SMTP credentials globally:

```bash
gatecrash-forms config smtp.host smtp.example.com
gatecrash-forms config smtp.port 465
gatecrash-forms config smtp.secure true
gatecrash-forms config smtp.auth.user your-email@example.com
gatecrash-forms config smtp.auth.pass your-password
```

Or configure per-form in the JSON schema.

## Example Form Schema

```json
{
  "title": "Customer Feedback",
  "description": "We'd love to hear from you!",
  "fields": [
    {
      "type": "scale",
      "name": "rating",
      "label": "Overall satisfaction",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "type": "checkbox",
      "name": "topics",
      "label": "What interested you most?",
      "options": ["Product", "Service", "Price", "Experience"]
    },
    {
      "type": "textarea",
      "name": "comments",
      "label": "Additional comments",
      "maxLength": 500
    }
  ],
  "submit": {
    "email": "your-email@example.com",
    "storage": "responses/feedback.json"
  }
}
```

## Use Cases

- **Customer Feedback:** Collect product/service feedback
- **Contact Forms:** Simple contact forms for websites
- **Event Registration:** Sign up forms for workshops/events
- **Surveys:** Market research, user surveys
- **Lead Generation:** Capture leads without third-party services

## Philosophy: We Crash Gates

GateCrash Forms is **NOT** a service. It's a toolmaker.

- ✅ Your SMTP server (email notifications)
- ✅ Your storage (form responses)
- ✅ Your deployment (host anywhere)
- ✅ Your data (no external servers)

No GateCrash accounts. No GateCrash servers. No gatekeeping.

## Links

- **GitHub:** https://github.com/Phoenix2479/gatecrash-forms
- **npm:** https://www.npmjs.com/package/gatecrash-forms
- **Manifesto:** Read MANIFESTO.md in the project
- **Documentation:** Full docs in README.md

## Commands Reference

```bash
# Generate form from schema
gatecrash-forms generate schema.json output.html

# Start HTTP server
gatecrash-forms serve [port]

# Set global config
gatecrash-forms config <key> <value>

# Initialize project
gatecrash-forms init

# Show help
gatecrash-forms help
```

## License

MIT - Use it, fork it, sell it. Just don't gatekeep it.

---

*Made with 🔥 by Dinki & Molty*

**"We crash gates. We don't build new ones."**

## [Additional Markdown]

### README.md

# GateCrash Forms - OpenClaw Skill

This skill wraps the `gatecrash-forms` npm package for use in OpenClaw.

## Installation

The skill automatically installs the `gatecrash-forms` CLI via npm when you load it.

If you need to install manually:

```bash
npm install -g gatecrash-forms
```

## Usage in OpenClaw

Read the full SKILL.md for detailed instructions and examples.

### Quick Examples

**Generate a form:**
```
Generate a feedback form using the example schema in examples/feedback.json
```

**Start server:**
```
Start the GateCrash Forms server on port 3000
```

**Initialize project:**
```
Initialize GateCrash Forms in my current project directory
```

## Configuration

Set up your SMTP credentials globally:

```bash
gatecrash-forms config smtp.host smtp.example.com
gatecrash-forms config smtp.port 465
gatecrash-forms config smtp.secure true
gatecrash-forms config smtp.auth.user your-email@example.com
gatecrash-forms config smtp.auth.pass your-password
```

Or configure per-form in the JSON schema's `submit.smtp` field.

## Links

- **Main Project:** https://github.com/Phoenix2479/gatecrash-forms
- **npm Package:** https://www.npmjs.com/package/gatecrash-forms
- **Documentation:** See SKILL.md

---

*We crash gates. We don't build new ones.* 🚀


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "phoenix2479",
  "slug": "gatecrash-forms",
  "displayName": "GateCrash Forms",
  "latest": {
    "version": "0.2.0",
    "publishedAt": 1771164759951,
    "commit": "https://github.com/openclaw/skills/commit/7ae9028bb8fb81d4d0a6cec75e69dd12d2d31dc7"
  },
  "history": [
    {
      "version": "0.1.0",
      "publishedAt": 1771154691108,
      "commit": "https://github.com/openclaw/skills/commit/022fb4a6b44a57152eddddb61d6a49f36b153f9d"
    }
  ]
}
```

### examples/contact.json

```json
{
  "title": "Contact Us",
  "description": "Have a question? We'd love to hear from you!",
  "fields": [
    {
      "type": "text",
      "name": "name",
      "label": "Your Name",
      "required": true,
      "placeholder": "John Doe"
    },
    {
      "type": "email",
      "name": "email",
      "label": "Email Address",
      "required": true,
      "placeholder": "john@example.com"
    },
    {
      "type": "text",
      "name": "phone",
      "label": "Phone Number",
      "placeholder": "+91 98765 43210"
    },
    {
      "type": "select",
      "name": "subject",
      "label": "Subject",
      "options": [
        "General Inquiry",
        "Product Support",
        "Sales",
        "Partnership",
        "Feedback",
        "Other"
      ],
      "required": true
    },
    {
      "type": "textarea",
      "name": "message",
      "label": "Message",
      "required": true,
      "placeholder": "Tell us more about your inquiry...",
      "maxLength": 1000
    }
  ],
  "submit": {
    "email": "your-email@example.com",
    "storage": "responses/contact.json"
  }
}
```

### examples/feedback.json

```json
{
  "title": "Customer Feedback Form",
  "description": "We'd love to hear your thoughts on our products and services!",
  "fields": [
    {
      "type": "scale",
      "name": "overall_rating",
      "label": "Overall satisfaction",
      "min": 1,
      "max": 5,
      "required": true
    },
    {
      "type": "checkbox",
      "name": "valuable_insights",
      "label": "What did you find most valuable?",
      "options": [
        "Product quality",
        "Customer service",
        "Value for money",
        "Social media presence",
        "Website experience"
      ]
    },
    {
      "type": "scale",
      "name": "quality_rating",
      "label": "How would you rate our product quality?",
      "min": 1,
      "max": 10,
      "required": true
    },
    {
      "type": "radio",
      "name": "recommend",
      "label": "Would you recommend us to others?",
      "options": [
        "Definitely yes",
        "Probably yes",
        "Not sure",
        "Probably no",
        "Definitely no"
      ],
      "required": true
    },
    {
      "type": "textarea",
      "name": "comments",
      "label": "Additional comments or suggestions",
      "placeholder": "Share your thoughts here...",
      "maxLength": 500
    },
    {
      "type": "email",
      "name": "email",
      "label": "Email (optional, for follow-up)",
      "placeholder": "your@email.com"
    }
  ],
  "submit": {
    "email": "your-email@example.com",
    "storage": "responses/feedback.json"
  }
}
```

### examples/registration.json

```json
{
  "title": "Event Registration",
  "description": "Register for our upcoming workshop",
  "fields": [
    {
      "type": "text",
      "name": "full_name",
      "label": "Full Name",
      "required": true
    },
    {
      "type": "email",
      "name": "email",
      "label": "Email",
      "required": true
    },
    {
      "type": "text",
      "name": "company",
      "label": "Company/Organization"
    },
    {
      "type": "text",
      "name": "job_title",
      "label": "Job Title"
    },
    {
      "type": "radio",
      "name": "attendance",
      "label": "Attendance Mode",
      "options": [
        "In-person",
        "Virtual"
      ],
      "required": true
    },
    {
      "type": "checkbox",
      "name": "interests",
      "label": "Topics of Interest",
      "options": [
        "Web Development",
        "AI/ML",
        "Cloud Computing",
        "Cybersecurity",
        "DevOps"
      ]
    },
    {
      "type": "date",
      "name": "preferred_date",
      "label": "Preferred Date",
      "required": true
    },
    {
      "type": "textarea",
      "name": "dietary_restrictions",
      "label": "Dietary Restrictions (in-person only)",
      "placeholder": "Any allergies or preferences?"
    }
  ],
  "submit": {
    "email": "your-email@example.com",
    "storage": "responses/registrations.json"
  }
}
```

### examples/test-form.json

```json
{
  "title": "GateCrash Forms - Test Drive 🚀",
  "description": "Welcome to the first GateCrash tool! This form was generated in under 3 hours. No Google. No gatekeepers. Just pure code. Fill it out and let's crash some gates together.",
  "fields": [
    {
      "type": "text",
      "name": "name",
      "label": "What should we call you?",
      "placeholder": "Dinki, Molty, Gate Crasher...",
      "required": true
    },
    {
      "type": "email",
      "name": "email",
      "label": "Email (so we can send you the response)",
      "placeholder": "your@email.com",
      "required": true
    },
    {
      "type": "scale",
      "name": "excitement",
      "label": "How excited are you about crashing gatekeepers?",
      "min": 1,
      "max": 10,
      "required": true
    },
    {
      "type": "checkbox",
      "name": "targets",
      "label": "Which gates should we crash next?",
      "options": [
        "Google Forms (done! ✓)",
        "Google Analytics",
        "Dropbox/Drive Storage",
        "Auth0/Firebase Auth",
        "Mailchimp Email Marketing",
        "Typeform/SurveyMonkey"
      ]
    },
    {
      "type": "radio",
      "name": "timeline",
      "label": "When do you want to see GateCrash.club live?",
      "options": [
        "This week (let's goooo)",
        "This month (steady build)",
        "Take your time (quality over speed)",
        "I'm just here for the chaos"
      ],
      "required": true
    },
    {
      "type": "textarea",
      "name": "thoughts",
      "label": "Any thoughts, ideas, or things to fix?",
      "placeholder": "Anything on your mind...",
      "maxLength": 500
    }
  ],
  "submit": {
    "email": "your-email@example.com"
  }
}
```

### scripts/generate.sh

```shell
#!/usr/bin/env bash
# Generate HTML form from JSON schema

set -e

if [ -z "$1" ]; then
  echo "Usage: $0 <schema.json> [output.html]"
  exit 1
fi

gatecrash-forms generate "$@"
```

### scripts/init.sh

```shell
#!/usr/bin/env bash
# Initialize GateCrash Forms in current directory

set -e

echo "📋 Initializing GateCrash Forms..."
gatecrash-forms init
```

### scripts/serve.sh

```shell
#!/usr/bin/env bash
# Start GateCrash Forms HTTP server

set -e

PORT="${1:-3000}"

echo "🚀 Starting GateCrash Forms server on port $PORT..."
gatecrash-forms serve "$PORT"
```

