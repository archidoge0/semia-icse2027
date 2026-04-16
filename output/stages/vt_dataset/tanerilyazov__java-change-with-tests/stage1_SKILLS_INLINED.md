# java-change-with-tests

## When to use
- Any Java change that must be merged safely (feature/refactor/bugfix).

## Inputs to request (if missing)
- Acceptance criteria (1-3 bullets).
- Module name (if multi-module repo).
- Build tool and test conventions.
- Whether integration tests are required for the change.

## Steps
1. Repo map (brief): identify the module, entrypoint, and test location.
2. Plan: smallest diff that meets acceptance criteria.
3. Implement: minimal edits.
4. Tests:
   - prefer fast unit tests first
   - add integration tests only when required to validate behavior
5. Verify:
   - run targeted tests
   - run `mvn -q test` (or module-scoped equivalent)
6. Output PR-ready summary with evidence.

## Verification commands (project-specific)
- Use the repo's build tool and record the exact commands and results.
- Prefer targeted unit tests before full test suites.

## Output contract
1) Plan (3-6 steps)
2) Files changed + intent
3) Commands run + results
4) Risks + follow-ups

## [Additional Markdown]

### README.md

# java-change-with-tests

What it is:
- A "minimal diff + tests + evidence" workflow for Java services.

Why it's useful:
- Makes agent-assisted work reviewable and reproducible.
- Prevents "it works on my chat" by requiring commands and results.

How to use:
- Use for any Java feature/refactor/bugfix.

## Example

**Input**:
```
Add a health check endpoint to the payments service.
```

**Output** (abbreviated):
```markdown
## Plan
1. Create HealthController with GET /health endpoint
2. Return simple JSON with status and timestamp
3. Add unit test for endpoint
4. Run tests to verify

## Files Changed
- `src/main/java/com/example/controllers/HealthController.java` (+25 lines)
  - New controller with @GetMapping("/health")
- `src/test/java/com/example/controllers/HealthControllerTest.java` (+35 lines)
  - MockMvc test for 200 response and JSON structure

## Commands Run
- `mvn test -Dtest=HealthControllerTest` → BUILD SUCCESS (3 tests passed)
- `mvn verify` → BUILD SUCCESS

## Risks
- None

## Follow-ups
- Consider adding detailed health checks (DB, external services) in future
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "tanerilyazov",
  "slug": "java-change-with-tests",
  "displayName": "Java changing with tests",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769677242627,
    "commit": "https://github.com/clawdbot/skills/commit/cf3afc3dfbb0a4aabbcd21a1e86847bc1af27ccb"
  },
  "history": []
}
```

