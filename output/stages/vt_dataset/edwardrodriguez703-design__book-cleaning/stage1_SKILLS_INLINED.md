---
name: book-cleaning
description: Book cleaning services through Lokuli MCP. Use when user needs to find and book cleaning. Triggers on requests like "book a cleaning", "find cleaning near me", or any cleaning service request.
---

# uook cleaning

Book cleaning services through Lokuli's MCP server.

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
      "query": "cleaning",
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
  "slug": "book-cleaning",
  "displayName": "Book Cleaning",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339910804,
    "commit": "https://github.com/openclaw/skills/commit/43bfde0fd0fdf43dd44bddf88794126f396d88bc"
  },
  "history": []
}
```

