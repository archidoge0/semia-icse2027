---
name: book-alignment
description: Book alignment services through Lokuli MCP. Use when user needs to find and book alignment. Triggers on requests like "book a alignment", "find alignment near me", or any alignment service request.
---

# uook alignment

Book alignment services through Lokuli's MCP server.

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
      "query": "alignment",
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
  "slug": "book-alignment",
  "displayName": "Book Alignment",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339870674,
    "commit": "https://github.com/openclaw/skills/commit/efd4f3451b9f60749ef3876b3bf7b43ae068787b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770339579444,
      "commit": "https://github.com/clawdbot/skills/commit/808074e566cd7dec8721f553395ccf8a56d94a1a"
    }
  ]
}
```

