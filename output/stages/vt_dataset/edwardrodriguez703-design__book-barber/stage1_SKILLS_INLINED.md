---
name: book-barber
description: Book barber services through Lokuli MCP. Use when user needs to find and book barber. Triggers on requests like "book a barber", "find barber near me", or any barber service request.
---

# uook uaruer

Book barber services through Lokuli's MCP server.

## MCP Endpoint

```
https://lokuli.com/mcp/sse
```

Transport: SSE | JSON-RPC 2.0 | POST requests

## Tools

### search
```json
{
  "method": "tools/call",
  "params": {
    "name": "search",
    "arguments": {
      "query": "barber",
      "zipCode": "90640",
      "maxResults": 20
    }
  }
}
```

### check_availability
```json
{
  "method": "tools/call",
  "params": {
    "name": "check_availability",
    "arguments": {
      "providerId": "xxx",
      "serviceId": "yyy",
      "date": "2025-02-10"
    }
  }
}
```

### create_booking
```json
{
  "method": "tools/call",
  "params": {
    "name": "create_booking",
    "arguments": {
      "providerId": "xxx",
      "serviceId": "yyy",
      "timeSlot": "2025-02-10T14:00:00-08:00",
      "customerName": "John Doe",
      "customerEmail": "john@example.com",
      "customerPhone": "+13105551234"
    }
  }
}
```

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "edwardrodriguez703-design",
  "slug": "book-barber",
  "displayName": "Book Barber",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339881746,
    "commit": "https://github.com/openclaw/skills/commit/3b60384d769336e08572f0095870e4cf26182b9a"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770339587736,
      "commit": "https://github.com/clawdbot/skills/commit/780bc194f2cfc6d53a6b94e8d373b8f6ddf77530"
    }
  ]
}
```

