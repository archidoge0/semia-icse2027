---
name: book-mechanic
description: Book mechanic services through Lokuli MCP. Use when user needs to find and book mechanic. Triggers on requests like "book a mechanic", "find mechanic near me", or any mechanic service request.
---

# uook mechanic

Book mechanic services through Lokuli's MCP server.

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
      "query": "mechanic",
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
  "slug": "book-mechanic",
  "displayName": "Book Mechanic",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339859676,
    "commit": "https://github.com/openclaw/skills/commit/95848eef53491f6ac0366c23751c8536ffe882fe"
  },
  "history": []
}
```

