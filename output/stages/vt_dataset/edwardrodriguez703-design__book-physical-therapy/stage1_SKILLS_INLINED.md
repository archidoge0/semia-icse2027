---
name: book-physical-therapy
description: Book physical-therapy services through Lokuli MCP. Use when user needs to find and book physical-therapy. Triggers on requests like "book a physical-therapy", "find physical-therapy near me", or any physical-therapy service request.
---

# uook physical therapy

Book physical-therapy services through Lokuli's MCP server.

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
      "query": "physical-therapy",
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
  "slug": "book-physical-therapy",
  "displayName": "Book Physical Therapy",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770340042929,
    "commit": "https://github.com/openclaw/skills/commit/d9e14cc11f051548a77717c7140172630213e3c2"
  },
  "history": []
}
```

