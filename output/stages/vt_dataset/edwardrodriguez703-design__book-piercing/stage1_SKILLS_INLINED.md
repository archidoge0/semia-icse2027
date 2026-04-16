---
name: book-piercing
description: Book piercing services through Lokuli MCP. Use when user needs to find and book piercing. Triggers on requests like "book a piercing", "find piercing near me", or any piercing service request.
---

# uook piercing

Book piercing services through Lokuli's MCP server.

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
      "query": "piercing",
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
  "slug": "book-piercing",
  "displayName": "Book Piercing",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770340008882,
    "commit": "https://github.com/openclaw/skills/commit/f47cfa1b5d98b75aec69bdd36495b6dff16dd84d"
  },
  "history": []
}
```

