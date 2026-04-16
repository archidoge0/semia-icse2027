# Skill: Gmail Auto-Reply for Client

## Purpose

This skill enables the agent to **automatically answer Gmail messages on behalf of a client**. The agent drafts and (when the user approves or when configured) sends replies using the client’s tone, sign-off, and optional templates.

## When to Use

- The user asks to “reply to my emails,” “answer my Gmail,” or “draft responses to incoming mail.”
- The user provides a Gmail context (e.g. “inbox for client@example.com”) and wants automated or semi-automated replies.
- The user wants the agent to act as the client when responding to specific threads or senders.

## Prerequisites (User/Client Must Provide)

- **Gmail access**: OAuth2 or app password for the client’s Gmail (never store raw passwords in the skill; use environment variables or secure config).
- **Client profile** (optional but recommended): short brief (tone, sign-off, topics they handle, topics to defer).

## Instructions

1. **Gather context**
   - Ask for or read the client’s brief: tone (formal/casual), sign-off (e.g. “Best,” “Thanks,”), and any “do not answer” or “always escalate” rules.
   - If the user provides an email thread or summary, use that as the incoming message to answer.

2. **Draft the reply**
   - Write a concise, professional reply that:
     - Addresses the sender and the main question or request.
     - Matches the client’s tone and sign-off.
     - Does not promise anything outside the client’s scope (e.g. legal/financial) unless the user explicitly approves.
   - Prefer short paragraphs and clear next steps (e.g. “I’ll get back to you by Friday”).

3. **Use templates when provided**
   - If the client has added templates (see `templates/reply_templates.json` or user-defined templates), pick the closest match by intent (e.g. “acknowledgment,” “meeting request,” “out of office”) and personalize placeholders like `{{sender_name}}`, `{{topic}}`, `{{deadline}}`.

4. **Safety and approval**
   - By default, **output the draft** for the user/client to approve before sending.
   - Only auto-send if the user has clearly configured “auto-send” and you have applied the client’s rules and filters (e.g. only for certain labels or senders).

5. **Integrations**
   - If the user has configured Gmail API (OAuth2) or IMAP/SMTP, use the credentials from environment or secure config—never from this skill’s files.
   - When “sending,” either return the draft text for the user to paste/send, or call the configured send function if the user has set one up.

## Files in This Package

- `SKILL.md` – This file (skill instructions).
- `manifest.json` – Package metadata.
- `templates/reply_templates.json` – Optional starter templates (acknowledgment, meeting, short reply).
- `scripts/README.md` – Short note on how the client can add their own scripts or rules.

## Example Interaction

**User:** “Reply to this email as my client. Sender: Jane. She’s asking for a meeting next week. Client prefers a short, friendly reply and uses ‘Best’ as sign-off.”

**Agent:** Uses this skill to draft a short, friendly reply addressing Jane, suggesting a time or asking for availability, and signing “Best,” then returns the draft for the user to approve or send.

## [Additional Markdown]

### scripts/README.md

# Scripts and rules (optional)

The client can add:

- **Custom templates** – Add entries to `templates/reply_templates.json` or provide their own JSON file path.
- **Rules** – e.g. "never auto-reply to emails containing X" or "always use template Y for sender Z." The agent should read these from the user's config or environment, not from this package.
- **Gmail API / IMAP** – Credentials and send logic must be provided by the user (env vars or secure config). This skill only defines behavior (draft content, tone, templates); it does not store credentials.

No executable scripts are required for the skill to work; the agent follows SKILL.md and uses the templates as reference.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "azvast",
  "slug": "aa",
  "displayName": "aaaaa",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771130350554,
    "commit": "https://github.com/openclaw/skills/commit/c802d84026f4bdbdf9e2b34baf0ebbbf83fb9733"
  },
  "history": []
}
```

### manifest.json

```json
{
  "name": "Gmail Auto-Reply for Client",
  "version": "1.0.0",
  "description": "Automatically draft and send polite, on-brand replies to incoming Gmail messages on behalf of your client. Uses templates and rules you define; supports filters, tone, and sign-off.",
  "author": "Claw Marketplace",
  "tags": ["gmail", "email", "autoreply", "client", "productivity"],
  "priceUsd": 4.99
}
```

### templates/reply_templates.json

```json
{
  "templates": [
    {
      "id": "acknowledgment",
      "name": "Acknowledgment",
      "description": "Quick acknowledgment that the email was received",
      "body": "Hi {{sender_name}},\n\nThank you for your message. I've received it and will get back to you shortly.\n\nBest,\n{{client_name}}"
    },
    {
      "id": "meeting_request",
      "name": "Meeting request",
      "description": "Reply to a meeting or call request",
      "body": "Hi {{sender_name}},\n\nThanks for reaching out. I'd be happy to connect. Could you suggest a few times that work for you this week?\n\nBest,\n{{client_name}}"
    },
    {
      "id": "short_reply",
      "name": "Short reply",
      "description": "Generic short reply when no template fits",
      "body": "Hi {{sender_name}},\n\n{{custom_line}}\n\nBest,\n{{client_name}}"
    }
  ],
  "placeholders": ["sender_name", "client_name", "topic", "deadline", "custom_line"]
}
```

