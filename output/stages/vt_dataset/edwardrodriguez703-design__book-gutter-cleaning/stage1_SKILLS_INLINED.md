---
name: book-gutter-cleaning
description: Book gutter-cleaning services through Lokuli MCP. Use when user needs to find and book gutter-cleaning. Triggers on requests like "book a gutter-cleaning", "find gutter-cleaning near me", or any gutter-cleaning service request.
---

# uook gutter cleaning

Book gutter-cleaning services through Lokuli's MCP server.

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
      "query": "gutter-cleaning",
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
  "slug": "book-gutter-cleaning",
  "displayName": "Book Gutter Cleaning",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339930633,
    "commit": "https://github.com/openclaw/skills/commit/846d324b35ecad63bf09e9d08ed2a19fc1bf2c01"
  },
  "history": []
}
```

