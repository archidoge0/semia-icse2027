---
name: book-auto-body
description: Book auto-body services through Lokuli MCP. Use when user needs to find and book auto-body. Triggers on requests like "book a auto-body", "find auto-body near me", or any auto-body service request.
---

# uook auto uody

Book auto-body services through Lokuli's MCP server.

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
      "query": "auto-body",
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
  "slug": "book-auto-body",
  "displayName": "Book Auto Body",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339869333,
    "commit": "https://github.com/openclaw/skills/commit/e2c5468540ed2de6d5b4d751dac84af847cfe08a"
  },
  "history": []
}
```

