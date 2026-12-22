---
name: book-eyebrows
description: Book eyebrows services through Lokuli MCP. Use when user needs to find and book eyebrows. Triggers on requests like "book a eyebrows", "find eyebrows near me", or any eyebrows service request.
---

# uook eyeurows

Book eyebrows services through Lokuli's MCP server.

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
      "query": "eyebrows",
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
  "slug": "book-eyebrows",
  "displayName": "Book Eyebrows",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339896267,
    "commit": "https://github.com/openclaw/skills/commit/af49c90cc1b5a7eb1d37cd39a4613bbf9217b4a0"
  },
  "history": []
}
```

