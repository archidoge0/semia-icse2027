---
name: GraphQL
slug: graphql
version: 1.0.1
description: Design GraphQL schemas and resolvers with proper performance, security, and error handling.
metadata: {"clawdbot":{"emoji":"◈","os":["linux","darwin","win32"]}}
---

## Quick Reference

| Topic | File |
|-------|------|
| Schema design patterns | `schema.md` |
| Security and limits | `security.md` |
| Performance optimization | `performance.md` |
| Client-side patterns | `client.md` |

## N+1 Problem (Critical)

- Each resolver runs independently—fetching user for each of 100 posts = 100 queries
- DataLoader required: batches requests within single tick—100 posts = 1 user query
- DataLoader per-request: create new instance per request—prevents cross-request caching
- Even with DataLoader, watch for nested N+1—posts → comments → authors chains

## Schema Design

- Fields nullable by default—make non-null explicit: `name: String!`
- Input types separate from output—`CreateUserInput` vs `User`; allows different validation
- Connections for pagination: `users(first: 10, after: "cursor")` returns `edges` + `pageInfo`
- Avoid deeply nested types—flatten where possible; 5+ levels = resolver complexity

## Pagination

- Cursor-based (Relay style): `first/after`, `last/before`—stable across insertions
- Offset-based: `limit/offset`—simpler but skips or duplicates on concurrent writes
- Return `pageInfo { hasNextPage, endCursor }`—client knows when to stop
- `totalCount` expensive on large datasets—make optional or estimate

## Security Traps

- Query depth limiting—prevent `{ user { friends { friends { friends... } } } }`
- Query complexity scoring—count fields, multiply by list sizes; reject above threshold
- Disable introspection in production—or protect with auth; schema is attack surface
- Timeout per query—malicious queries can be slow without being deep
- Rate limit by complexity, not just requests—one complex query = many simple ones

## Error Handling

- Partial success normal—query returns data AND errors; check both
- Errors array with path—shows which field failed: `"path": ["user", "posts", 0]`
- Error extensions for codes—`"extensions": {"code": "FORBIDDEN"}`; don't parse message
- Throw in resolver = null + error—parent nullable = partial data; parent non-null = error propagates up

## Resolver Patterns

- Return object with ID, let sub-resolvers fetch details—avoids over-fetching at top level
- `__resolveType` for unions/interfaces—required to determine concrete type
- Context for auth, DataLoaders, DB connection—pass through resolver chain
- Field-level auth in resolvers—check permissions per field, not just per query

## Mutations

- Return modified object—client updates cache without re-fetch
- Input validation before DB—return user-friendly error, not DB constraint violation
- Idempotency for critical mutations—accept client-generated ID or idempotency key
- One mutation per operation typically—batch mutations exist but complicate error handling

## Performance

- Persisted queries: hash → query mapping—smaller payloads, prevents arbitrary queries
- `@defer` for slow fields—returns fast fields first, streams slow ones (if supported)
- Fragment colocation: components define data needs—reduces over-fetching
- Query allowlisting: only registered queries in production—blocks exploratory attacks

## Subscriptions

- WebSocket-based—`graphql-ws` protocol; separate from HTTP
- Scaling: pub/sub needed—Redis or similar for multi-server broadcast
- Filter at subscription level—don't push everything and filter client-side
- Unsubscribe on disconnect—clean up resources; connection tracking required

## Client-Side

- Normalized cache (Apollo, Relay)—deduplicate by ID; updates propagate automatically
- Optimistic UI: predict mutation result—rollback if server differs
- Error policies: decide per-query—ignore errors, return partial, or treat as failure
- Fragment reuse—define once, use in multiple queries; keeps fields in sync

## Common Mistakes

- No DataLoader—N+1 kills performance; one query becomes hundreds
- Exposing internal errors—stack traces leak implementation details
- No query limits—attackers craft expensive queries; DoS with single request
- Over-fetching in resolvers—fetching full object when query only needs ID + name
- Treating like REST—GraphQL is a graph; design for traversal, not resources

## [Additional Markdown]

### client.md

# Client-Side Traps

## Cache Normalization Traps

- Without `id`, objects not deduplicated—fetching same user twice = two cache entries
- `id` must be globally unique—`User:1` and `Post:1` need `__typename`
- Nested object without `id` not individually cached—updates don't propagate
- Cache doesn't know about server deletions—manual removal needed

## Optimistic Update Traps

- Optimistic response needs `__typename`—cache won't normalize without it
- Rollback on error can flash old state—handle loading state
- Optimistic ID must match server ID—or use merge functions
- List additions need to update queries—cache doesn't know position

## Fragment Traps

- Fragment on wrong type silently matches nothing—no error
- Fragment spread without `...` is syntax error—easy typo
- Collocated fragments need unique names—duplicates error
- Fragment can reference field that query doesn't fetch—runtime null

## Query Traps

- `skip: true` doesn't remove from response—field is undefined
- `include: false` same as skip—conditional including
- Variable not passed but required—runtime error not compile error
- Watching query with different variables—multiple cache entries

## Subscription Traps

- Reconnect doesn't re-establish subscriptions—must re-subscribe
- Subscription returns one item at a time—no batching like query
- Error in subscription handler can kill connection
- Server restart requires client reconnect logic

## Error Handling Traps

- Partial data with errors is valid—check both `data` and `errors`
- `error.graphQLErrors` for field errors—`error.networkError` for transport
- Error policy determines behavior—`none` throws, `all` returns both
- Subscription error handling different—`onError` callback

### performance.md

# Performance Traps

## N+1 Traps

- No DataLoader = each resolver queries independently—100 items = 100 queries
- DataLoader per-request only—shared loader caches across requests = stale data
- Batch function must return same order as input—mismatch = wrong data
- Nested N+1—posts → comments → users chains multiply

## DataLoader Traps

- Missing item must return null in position—not filtered out
- DataLoader dedupes within request—same ID twice = one DB query
- Doesn't work across async boundaries without context
- Cache doesn't invalidate—mutation needs manual clear

## Resolver Traps

- Resolver runs even if field not selected—use `info` to check
- Parent object may be partial—don't assume all fields populated
- Async resolver without await still runs—but returns promise not value
- Throwing in resolver nulls field—may cascade up if non-null

## Caching Traps

- HTTP caching only for GET—mutations always POST
- `max-age` in response works but GraphQL responses vary
- CDN cache key must include query hash—not just URL
- Persisted queries enable better caching—but need setup

## Pagination Traps

- Cursor pagination doesn't allow "jump to page 50"—sequential only
- `totalCount` costs extra query—make optional or estimate
- Changing sort order invalidates all cursors—client must refetch
- `offset` + concurrent inserts = skipped or duplicate items

## Response Size Traps

- No built-in response size limit—giant query returns giant response
- Depth limit doesn't limit breadth—shallow but wide still big
- `@defer` and `@stream` help but not widely supported
- Compression helps but still need query limits

### schema.md

# Schema Design Traps

## Nullability Traps

- Non-null field error bubbles up to parent—entire parent becomes null
- `[User!]!` vs `[User]!` vs `[User!]`—each fails differently
- Changing nullable to non-null is breaking—existing queries may fail
- Default nullable is safer—non-null when truly guaranteed

## List Traps

- Empty list `[]` is valid for `[Type!]!`—only `null` for list fails
- Nested lists `[[Int]]` need explicit handling—clients may not expect
- Unbounded lists kill performance—always paginate
- List of nullable `[User]` can have null holes—client must handle

## Input Type Traps

- Input types can't have fields returning types—only scalars and other inputs
- Same field name in input and output types—different objects, different validation
- Required input field can't be added later—breaks existing clients
- Nested input types make validation complex—flatten when possible

## Connection/Pagination Traps

- `first` + `after` OR `last` + `before`—not all four together
- Cursor is opaque string—don't parse or generate client-side
- `totalCount` requires extra query—consider making nullable/optional
- `edges` vs direct `nodes`—Relay expects `edges[].node`

## Union/Interface Traps

- Can't query fields without fragment—`... on Type { field }`
- `__typename` needed for client caching—always include
- Adding type to union is semi-breaking—clients with exhaustive switches fail
- Interface field added = all implementers must add—coordinated change

## Deprecation Traps

- `@deprecated` doesn't hide field—still works, just warns
- Removing deprecated field is breaking—wait for clients to migrate
- No built-in usage tracking—need logging to know when safe to remove

### security.md

# Security Traps

## Query Depth/Complexity Traps

- No depth limit = `{ user { friends { friends { friends... } } } }` DoS
- Depth limit alone not enough—wide queries still expensive
- Complexity scoring must multiply lists—`users(first:1000)` = 1000x cost
- Introspection queries can be expensive—limit or disable in prod

## Authentication Traps

- Auth in resolvers runs AFTER parsing—malformed query still parsed
- Token in header, not query—queries are often logged
- Subscription auth checked once at connect—not per message
- Schema visible without auth (introspection)—reveals attack surface

## Authorization Traps

- Field-level auth easy to forget—new field defaults to accessible
- `@auth` directives not standard—implementation varies
- Nested data may expose unauthorized parent info—check at each level
- Returning null vs error—null hides existence, error confirms it

## Input Validation Traps

- GraphQL validates types, not business rules—length, format, ranges
- Deeply nested input can crash parser—limit input depth
- Batch mutations bypass per-request limits—10 mutations = 10x load
- Variables not sanitized—injection still possible in dynamic queries

## Rate Limiting Traps

- Per-request limit not enough—one complex query = many simple ones
- Rate by complexity score, not just count
- Persisted queries bypass limits differently—known cost
- Subscriptions hold connections—limit concurrent per user

## Information Disclosure Traps

- Error messages expose internals—stack traces, SQL, paths
- Suggestions in errors helpful but revealing—"did you mean password?"
- Introspection reveals entire schema—disable or auth-protect
- Timing attacks on auth—null for missing vs unauthorized


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "graphql",
  "displayName": "GraphQL",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771080847234,
    "commit": "https://github.com/openclaw/skills/commit/53c0a8a9347f66afccbe41a2c16dd0358a74c13c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770691430761,
      "commit": "https://github.com/openclaw/skills/commit/25002bcf10abe7e14a75d02fd606c07e33511788"
    }
  ]
}
```

