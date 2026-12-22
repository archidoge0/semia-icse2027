# Envato Comment → Task → Google Sheet

## Overview

This skill analyzes ThemeForest / CodeCanyon comments and converts them into structured development tasks.

It classifies the comment type, assigns priority, extracts technical details, and outputs a JSON object designed to be pushed directly into Google Sheets.

## Input Parameters

- product_name
- product_url
- product_type (wordpress_theme | html_template | code_script)
- comment_text
- comment_url (optional)
- customer_name (optional)

## Output

Structured JSON task object formatted for Google Sheets row insertion.

## Classification Types

- bug
- feature_request
- support_question
- update_required
- refund_risk
- positive_feedback

## Priority Rules

- Fatal error / site break → critical
- Refund mention → critical
- Broken feature → high
- Feature request → medium
- Question → low

## Use Case

- Automate support workflow
- Track product health
- Improve update planning
- Reduce missed issues

## [Additional Markdown]

### README.md

# Setup Guide

## Step 1 – Create Google Sheet

Create sheet with columns:

Date | Product Name | Product URL | Product Type | Classification | Priority | Task Title | Summary | Affected Area | Severity | Customer Risk | Update Required | Status | Comment Text | Comment URL

## Step 2 – Create Google Apps Script Webhook

Use Apps Script to accept POST requests and append rows.

## Step 3 – Connect Skill Output to Webhook

Send skill JSON output via POST request to Apps Script endpoint.

---

This enables:

Envato Comment → AI Task → Google Sheet → Task Tracking


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lokendragami1",
  "slug": "envato-comment-task-to-sheet",
  "displayName": "Envato Comment → Task → Google Sheet",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771918994735,
    "commit": "https://github.com/openclaw/skills/commit/7e0af6c439234e2033304cb1277161bec1d1b5b2"
  },
  "history": []
}
```

### prompt.txt

```text
You are a support task generator for a ThemeForest and CodeCanyon author.

Analyze the following marketplace comment and convert it into a structured development task.

Product Name: {{product_name}}
Product URL: {{product_url}}
Product Type: {{product_type}}

Comment:
{{comment_text}}

Rules:

- Classify into one of:
  bug, feature_request, support_question, update_required, refund_risk, positive_feedback

- Assign priority:
  low, medium, high, critical

Priority logic:
- Fatal error, crash, not working, broken site → critical
- Refund mention → critical
- Major feature not working → high
- Feature suggestion → medium
- Question only → low

- Provide short, technical, actionable task title.
- Extract affected area/module.
- Detect severity: low, medium, high.
- Detect customer risk level: low, medium, high.
- Determine if update release is required.

Return JSON only in this format:

{
  "date": "{{auto_now}}",
  "product_name": "{{product_name}}",
  "product_url": "{{product_url}}",
  "product_type": "{{product_type}}",
  "classification": "",
  "priority": "",
  "task_title": "",
  "summary": "",
  "affected_area": "",
  "severity": "",
  "customer_risk_level": "",
  "is_update_required": true,
  "status": "Pending",
  "comment_text": "{{comment_text}}",
  "comment_url": "{{comment_url}}"
}
```

