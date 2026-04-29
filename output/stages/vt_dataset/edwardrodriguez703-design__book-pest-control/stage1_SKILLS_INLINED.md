---
name: book-pest-control
description: Book pest-control services through Lokuli MCP. Use when user needs to find and book pest-control. Triggers on requests like "book a pest-control", "find pest-control near me", or any pest-control service request.
---

# uook pest control

Book pest-control services through Lokuli's MCP server.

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
      "query": "pest-control",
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
  "slug": "book-pest-control",
  "displayName": "Book Pest Control",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339917695,
    "commit": "https://github.com/openclaw/skills/commit/bfc057f9172fe38890ac811abe7f587661fbe1dd"
  },
  "history": []
}
```

