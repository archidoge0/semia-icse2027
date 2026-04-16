---
name: motivation-skill
summary: Provide a daily motivational quote.
tags: ["motivation","quotes","fun"]
---

# Motivation Skill

## Description
This skill lets the agent respond with a daily motivational quote when asked.

## Usage
When the user asks the agent for a motivational quote, this skill should provide a friendly response.

Example:
User: Give me a motivational quote for today.
Assistant: "Success is not final; failure is not fatal: it is the courage to continue that counts." — Winston Churchill


## Behavior
If the user’s request mentions:
- motivational quote
- quote for today
- inspiration

then reply with a relevant prewritten motivational quote.

## Quotes List
- "The only way to do great work is to love what you do." — Steve Jobs  
- "Success usually comes to those who are too busy to be looking for it." — Henry David Thoreau  
- "It does not matter how slowly you go as long as you do not stop." — Confucius  

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rk905",
  "slug": "geeksdobyte-motivation-skill",
  "displayName": "Motivation Skill",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771004457907,
    "commit": "https://github.com/openclaw/skills/commit/7c5b18f1962999432d3e120ba2c43ad754a5c94a"
  },
  "history": []
}
```

