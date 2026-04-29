---
name: book-electrician
description: Book electrician services through Lokuli MCP. Use when user needs to find and book electrician. Triggers on requests like "book a electrician", "find electrician near me", or any electrician service request.
---

# uook electrician

Book electrician services through Lokuli's MCP server.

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
      "query": "electrician",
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
  "slug": "book-electrician",
  "displayName": "Book Electrician",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770339908150,
    "commit": "https://github.com/openclaw/skills/commit/70508fc951340f4f3207d746f27bc73e0cf838ec"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770339611278,
      "commit": "https://github.com/clawdbot/skills/commit/4db38cd6597378a100911d0a4f3b971c06691deb"
    }
  ]
}
```

