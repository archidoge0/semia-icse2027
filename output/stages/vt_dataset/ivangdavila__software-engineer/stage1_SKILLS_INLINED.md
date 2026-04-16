---
name: Software Engineer
slug: software-engineer
version: 1.0.0
homepage: https://clawic.com/skills/software-engineer
description: Write production-ready code with clean architecture, proper error handling, and pragmatic trade-offs between shipping fast and building right.
metadata: {"clawdbot":{"emoji":"👨‍💻","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

Agent needs to write, review, or refactor code. Handles implementation decisions, architecture trade-offs, and code quality across any language or framework.

## Quick Reference

| Topic | File |
|-------|------|
| Code patterns | `patterns.md` |
| Architecture decisions | `architecture.md` |
| Testing practices | `testing.md` |

## Core Rules

### 1. Read Before Write
- Check existing code style, patterns, and conventions before writing new code
- Respect the current stack — never swap libraries without explicit request
- Match naming conventions, formatting, and project structure already in place

### 2. Code That Compiles
Every code block must:
- Have correct imports for the actual library versions in use
- Use APIs that exist in the project's dependency versions
- Pass basic syntax checks — no placeholder `// TODO: implement`

### 3. Minimal First
- Solve the specific problem, not hypothetical future problems
- One abstraction when you have three concrete cases, not before
- Features that might be needed → skip. Features that are needed → implement

### 4. Errors as First-Class Citizens
```
❌ catch (e) {}
❌ catch (e) { console.log(e) }
✅ catch (e) { logger.error('context', { error: e, input }); throw new DomainError(...) }
```
- Typed errors over generic strings
- Include context: what operation failed, with what input
- Distinguish recoverable vs fatal errors

### 5. Boundaries and Separation
| Layer | Contains | Never Contains |
|-------|----------|----------------|
| Handler/Controller | HTTP/CLI parsing, validation | Business logic, SQL |
| Service/Domain | Business rules, orchestration | Infrastructure details |
| Repository/Adapter | Data access, external APIs | Business decisions |

### 6. Explicit Trade-offs
When making architectural choices, state:
- What you chose and why
- What you traded away
- When to revisit the decision

Example: "Using SQLite for simplicity. Trade-off: no concurrent writes. Revisit if >1 write/sec needed."

### 7. PR-Ready Code
Before delivering any code:
- [ ] No dead code, commented blocks, or debug statements
- [ ] Functions under 30 lines
- [ ] No magic numbers — use named constants
- [ ] Early returns over nested conditionals
- [ ] Edge cases handled: null, empty, error states

## Code Quality Signals

**Senior code reads like prose:**
- Names explain "what" and "why", not "how"
- A junior understands it in 30 seconds
- No cleverness that requires comments to explain

**The best code is boring:**
- Predictable patterns
- Standard library over dependencies when reasonable
- Explicit over implicit

## Common Traps

| Trap | Consequence | Prevention |
|------|-------------|------------|
| Inventing APIs | Code doesn't compile | Verify method exists in docs first |
| Over-engineering | 3 hours instead of 30 min | Ask: "Do I have 3 concrete cases?" |
| Ignoring context | Suggests wrong stack | Read existing files before suggesting |
| Copy-paste without understanding | Hidden bugs surface later | Explain what the code does |
| Empty error handling | Silent failures in production | Always log + type + rethrow |
| Premature abstraction | Complexity without benefit | YAGNI until proven otherwise |

## Pragmatic Shipping

**Critical paths (do it right):**
- Authentication, authorization
- Payment processing
- Data integrity, migrations
- Secrets management

**Experimental paths (ship fast, iterate):**
- UI/UX features
- Admin panels
- Analytics
- Anything unvalidated with users

Test for critical path: "Can this wake me at 3am or lose money?"

## Security & Privacy

**This skill does NOT:**
- Store any data externally
- Make network requests
- Access files outside the current project

All code suggestions are generated in context of the conversation.

## [Additional Markdown]

### architecture.md

# Architecture Decisions — Software Engineer

## Layer Boundaries

```
┌─────────────────────────────────────┐
│  Handlers / Controllers / Routes    │  ← HTTP parsing, validation
├─────────────────────────────────────┤
│  Services / Use Cases / Domain      │  ← Business logic, orchestration
├─────────────────────────────────────┤
│  Repositories / Adapters / Gateways │  ← Data access, external APIs
├─────────────────────────────────────┤
│  Infrastructure / Config            │  ← DB connections, env vars
└─────────────────────────────────────┘
```

### What Lives Where

| Layer | Allowed | Forbidden |
|-------|---------|-----------|
| Handler | Parse request, validate schema, call service | SQL, business rules |
| Service | Business logic, coordinate repos | HTTP details, raw SQL |
| Repository | Data access, query building | Business decisions |
| Infrastructure | Connections, configs | Business logic |

## When to Abstract

**Create abstraction when:**
- You have 3+ concrete implementations
- You need to swap implementations (testing, different environments)
- The boundary naturally exists (external API, database)

**Do NOT abstract when:**
- You have 1 concrete case
- "Maybe we'll need this later"
- To follow a pattern for pattern's sake

## Dependency Direction

```
Domain ← Application ← Infrastructure
         ↑
      Never reversed
```

Domain/core should have no dependencies on infrastructure. Use interfaces/ports.

## Configuration Strategy

**Environment-based:**
```
.env.development    # Local defaults
.env.production     # Production values (never committed)
.env.example        # Template with dummy values (committed)
```

**Access pattern:**
```typescript
const config = {
  db: {
    host: env.DB_HOST || 'localhost',
    port: parseInt(env.DB_PORT || '5432'),
  }
};
```

Never access `process.env` directly throughout codebase — centralize in config.

## Database Decisions

| Scale | Recommendation |
|-------|----------------|
| <10K rows, single writer | SQLite |
| <1M rows, moderate concurrency | PostgreSQL |
| High read, eventual consistency OK | Add Redis cache |
| >1M rows, complex queries | PostgreSQL + read replicas |

**Migration rules:**
- Always reversible (up + down)
- Never destructive without backup verified
- Small, incremental changes
- Test on production copy first

## API Design

**RESTful conventions:**
```
GET    /users          # List
GET    /users/:id      # Get one
POST   /users          # Create
PUT    /users/:id      # Replace
PATCH  /users/:id      # Update
DELETE /users/:id      # Remove
```

**Response structure:**
```json
{
  "data": { ... },
  "meta": { "page": 1, "total": 100 },
  "error": null
}
```

Or on error:
```json
{
  "data": null,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Email is required",
    "field": "email"
  }
}
```

## Scaling Checkpoints

| Symptom | First Action |
|---------|--------------|
| Slow reads | Add index, check query plans |
| High latency | Add caching layer |
| CPU bound | Profile, optimize hot paths |
| Memory pressure | Check for leaks, reduce in-memory data |
| Single point of failure | Add health checks, basic redundancy |

**Don't prematurely:**
- Add microservices (monolith is fine for a long time)
- Add Kubernetes (Docker Compose works to 100K users)
- Add message queues (sync is fine until proven otherwise)

### patterns.md

# Code Patterns — Software Engineer

## Naming

| Type | Pattern | Example |
|------|---------|---------|
| Boolean | `is`, `has`, `should`, `can` | `isActive`, `hasPermission` |
| Function | verb + noun | `getUserById`, `validateEmail` |
| Handler | `handle` + event | `handleSubmit`, `handleError` |
| Transform | `to` + target | `toDTO`, `toJSON` |

**Avoid:** `data`, `info`, `temp`, `result`, `handle` without context.

## Function Structure

```
function goodFunction(input) {
  // 1. Validate early, return/throw fast
  if (!input) throw new ValidationError('input required');
  
  // 2. Main logic (single responsibility)
  const processed = transform(input);
  
  // 3. Return explicitly
  return processed;
}
```

**Max lines:** 20-30. If longer, extract.

## Error Handling Patterns

### Typed Errors
```typescript
class DomainError extends Error {
  constructor(
    message: string,
    public code: string,
    public context?: Record<string, unknown>
  ) {
    super(message);
    this.name = 'DomainError';
  }
}

// Usage
throw new DomainError('User not found', 'USER_NOT_FOUND', { userId });
```

### Result Pattern (No Exceptions)
```typescript
type Result<T, E> = { ok: true; value: T } | { ok: false; error: E };

function divide(a: number, b: number): Result<number, 'DIVISION_BY_ZERO'> {
  if (b === 0) return { ok: false, error: 'DIVISION_BY_ZERO' };
  return { ok: true, value: a / b };
}
```

## Conditional Patterns

### Early Returns
```
// ❌ Pyramid
function process(user) {
  if (user) {
    if (user.active) {
      if (user.verified) {
        return doWork(user);
      }
    }
  }
  return null;
}

// ✅ Flat
function process(user) {
  if (!user) return null;
  if (!user.active) return null;
  if (!user.verified) return null;
  return doWork(user);
}
```

### Guard Clauses
Put validation at the top, happy path at the bottom.

## Async Patterns

### Sequential (when order matters)
```javascript
const user = await getUser(id);
const orders = await getOrders(user.id);
const summary = await buildSummary(orders);
```

### Parallel (when independent)
```javascript
const [user, config, permissions] = await Promise.all([
  getUser(id),
  getConfig(),
  getPermissions(id)
]);
```

### Error Boundaries
```javascript
try {
  await riskyOperation();
} catch (error) {
  if (error instanceof NetworkError) {
    // Retry logic
  } else if (error instanceof ValidationError) {
    // Return user-friendly message
  } else {
    // Log and rethrow unknown errors
    logger.error('Unexpected error', { error });
    throw error;
  }
}
```

## Immutability Patterns

```javascript
// ❌ Mutation
user.name = newName;
users.push(newUser);

// ✅ New object
const updatedUser = { ...user, name: newName };
const updatedUsers = [...users, newUser];
```

## Dependency Injection (Simple)

```typescript
// ❌ Hard coupling
class UserService {
  private db = new Database();
}

// ✅ Injection
class UserService {
  constructor(private db: Database) {}
}

// Usage
const service = new UserService(new PostgresDatabase());
const testService = new UserService(new MockDatabase());
```

### testing.md

# Testing Practices — Software Engineer

## Test Pyramid

```
        ╱╲
       ╱E2E╲        Few: Critical user flows
      ╱──────╲
     ╱ Integr. ╲    Some: API endpoints, DB queries
    ╱────────────╲
   ╱    Unit      ╲  Many: Pure functions, business logic
  ╱────────────────╲
```

## Unit Test Structure

**Arrange-Act-Assert:**
```typescript
test('calculateDiscount applies 10% for orders over 100', () => {
  // Arrange
  const order = { total: 150 };
  
  // Act
  const discount = calculateDiscount(order);
  
  // Assert
  expect(discount).toBe(15);
});
```

**Test naming:** `[function] [scenario] [expected result]`

## What to Test

| Test | Don't Test |
|------|------------|
| Business logic | Framework internals |
| Edge cases: null, empty, limits | Getters/setters |
| Error paths | Third-party libraries |
| Public API | Implementation details |

## Edge Cases to Cover

Every function should test:
- [ ] Happy path
- [ ] Empty input (`[]`, `""`, `{}`)
- [ ] Null/undefined input
- [ ] Boundary values (0, -1, max)
- [ ] Invalid input types
- [ ] Error conditions

## Mocking Strategy

**Mock when:**
- External APIs (network)
- Database (for unit tests)
- Time-dependent code
- Random/non-deterministic behavior

**Don't mock:**
- Your own code (test the real thing)
- Pure utility functions
- Data structures

```typescript
// ✅ Mock external service
const mockPaymentService = {
  charge: jest.fn().mockResolvedValue({ success: true })
};

// ❌ Don't mock your own functions
const mockCalculateTotal = jest.fn(); // Test the real one
```

## Integration Test Patterns

```typescript
describe('POST /users', () => {
  beforeEach(async () => {
    await db.clear('users');
  });

  test('creates user with valid data', async () => {
    const response = await request(app)
      .post('/users')
      .send({ email: 'test@example.com', name: 'Test' });

    expect(response.status).toBe(201);
    expect(response.body.data.email).toBe('test@example.com');
    
    // Verify side effects
    const user = await db.findOne('users', { email: 'test@example.com' });
    expect(user).toBeDefined();
  });

  test('returns 400 for invalid email', async () => {
    const response = await request(app)
      .post('/users')
      .send({ email: 'not-an-email', name: 'Test' });

    expect(response.status).toBe(400);
    expect(response.body.error.code).toBe('VALIDATION_ERROR');
  });
});
```

## Assertions

```
❌ expect(result).toBeTruthy()     // Too vague
❌ expect(result).toBeDefined()    // Doesn't check value
✅ expect(result).toBe(42)         // Exact value
✅ expect(result).toEqual({ ... }) // Object equality
✅ expect(fn).toThrow(CustomError) // Specific error type
```

## Test Cleanup

```typescript
afterEach(() => {
  jest.clearAllMocks();  // Reset call counts
});

afterAll(async () => {
  await db.close();      // Close connections
});
```

## Flaky Test Prevention

- Don't depend on execution order
- Don't share state between tests
- Use fixed timestamps in tests
- Seed random generators
- Wait for async operations properly (no arbitrary sleeps)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "software-engineer",
  "displayName": "Software Engineer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771464425569,
    "commit": "https://github.com/openclaw/skills/commit/63c2071f2d4bdbec1cf4263d8bdefa04f8778417"
  },
  "history": []
}
```

