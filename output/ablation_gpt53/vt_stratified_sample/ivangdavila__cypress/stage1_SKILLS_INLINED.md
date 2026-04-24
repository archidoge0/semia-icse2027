---
name: Cypress
slug: cypress
version: 1.0.0
homepage: https://clawic.com/skills/cypress
description: Write reliable E2E and component tests with Cypress avoiding flaky selectors, race conditions, and CI failures.
metadata: {"clawdbot":{"emoji":"🌲","requires":{"bins":["npx"]},"os":["linux","darwin","win32"]}}
---

## Setup

On first use, read `setup.md` for integration guidelines.

## When to Use

User needs E2E tests, component tests, or API tests with Cypress. Agent writes tests, debugs flaky specs, configures CI/CD, and creates custom commands.

## Architecture

Project tests live in the standard Cypress structure:

```
cypress/
├── e2e/              # E2E test specs
├── component/        # Component tests (if enabled)
├── fixtures/         # Test data JSON files
├── support/
│   ├── commands.ts   # Custom commands
│   ├── e2e.ts        # E2E support file
│   └── component.ts  # Component support file
└── downloads/        # Downloaded files during tests
cypress.config.ts     # Main configuration
```

## Quick Reference

| Topic | File |
|-------|------|
| Setup process | `setup.md` |
| Memory template | `memory-template.md` |
| Selectors & queries | `selectors.md` |
| Custom commands | `commands.md` |
| Network & API | `network.md` |
| CI/CD configuration | `ci.md` |

## Core Rules

### 1. Selectors: data-testid First
```typescript
// ✅ Resilient — survives refactors
cy.get('[data-testid="submit-btn"]')
cy.get('[data-cy="user-list"]')

// ❌ Fragile — breaks on style/structure changes
cy.get('.btn-primary.submit')
cy.get('#root > div > form > button:nth-child(3)')
cy.get('button').contains('Submit')  // OK for text, not structure
```

**Priority order:** `data-testid` > `data-cy` > `aria-*` > text content > CSS selectors.

### 2. Never Use Fixed Waits
```typescript
// ❌ Flaky and slow
cy.wait(3000)
cy.get('.loader').should('exist')
cy.wait(2000)

// ✅ Wait for actual state
cy.get('.loader').should('not.exist')
cy.get('[data-testid="results"]').should('be.visible')
cy.intercept('GET', '/api/users').as('getUsers')
cy.wait('@getUsers')
```

### 3. Intercept Network Requests
```typescript
// Setup intercepts BEFORE triggering actions
cy.intercept('POST', '/api/login', { statusCode: 200, body: { token: 'abc' } }).as('login')
cy.get('[data-testid="login-btn"]').click()
cy.wait('@login')
```

### 4. One Assertion Focus per Test
```typescript
// ✅ Clear failure message
it('shows error on invalid email', () => {
  cy.get('[data-testid="email"]').type('invalid')
  cy.get('[data-testid="submit"]').click()
  cy.get('[data-testid="email-error"]').should('contain', 'Valid email required')
})

// ❌ Multiple concerns — unclear which failed
it('validates the entire form', () => {
  // Tests 5 different validation rules
})
```

### 5. Commands for Repeated Actions
```typescript
// cypress/support/commands.ts
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.visit('/login')
    cy.get('[data-testid="email"]').type(email)
    cy.get('[data-testid="password"]').type(password)
    cy.get('[data-testid="submit"]').click()
    cy.url().should('include', '/dashboard')
  })
})

// Usage
cy.login('user@example.com', 'password123')
```

### 6. Fixtures for Test Data
```json
// cypress/fixtures/user.json
{
  "validUser": { "email": "test@example.com", "password": "Test123!" },
  "adminUser": { "email": "admin@example.com", "password": "Admin123!" }
}
```

```typescript
cy.fixture('user').then((users) => {
  cy.login(users.validUser.email, users.validUser.password)
})
```

### 7. Isolation: Reset State Before Tests
```typescript
beforeEach(() => {
  cy.intercept('GET', '/api/notifications', { body: [] })
  cy.clearCookies()
  cy.clearLocalStorage()
  // Or: cy.task('db:seed') if using database reset
})
```

## Common Traps

| Trap | Consequence | Fix |
|------|-------------|-----|
| `cy.wait(ms)` fixed delays | Flaky tests, slow CI | Use `cy.intercept().as()` + `cy.wait('@alias')` |
| CSS selectors for actions | Break on redesign | Use `data-testid` attributes |
| Test interdependence | One failure cascades | Each test must setup its own state |
| Asserting too early | False positives | Chain `.should()` to auto-retry |
| Forgetting `baseUrl` | Hardcoded URLs everywhere | Set `baseUrl` in config |
| Skipping viewport tests | Mobile bugs in prod | Add `cy.viewport()` tests |
| Ignoring retry-ability | Flaky assertions | Use Cypress queries, not jQuery |

## Debugging

### Time Travel
Click any command in the Command Log to see DOM snapshot at that moment.

### Pause and Step
```typescript
cy.get('[data-testid="item"]').then(($el) => {
  debugger  // Opens DevTools
})
// Or
cy.pause()  // Pause execution, step manually
```

### Console Debugging
```typescript
cy.get('[data-testid="items"]')
  .should('have.length.gt', 0)
  .then(($items) => {
    console.log('Found items:', $items.length)
  })
```

## Configuration

### cypress.config.ts Essentials
```typescript
import { defineConfig } from 'cypress'

export default defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    viewportWidth: 1280,
    viewportHeight: 720,
    defaultCommandTimeout: 10000,
    requestTimeout: 10000,
    retries: { runMode: 2, openMode: 0 },
    video: false,  // Enable for CI debugging
    screenshotOnRunFailure: true,
    setupNodeEvents(on, config) {
      // Plugins here
    },
  },
  component: {
    devServer: {
      framework: 'react',  // or 'vue', 'angular', etc.
      bundler: 'vite',     // or 'webpack'
    },
  },
})
```

## TypeScript Support

```typescript
// cypress/support/commands.ts
declare global {
  namespace Cypress {
    interface Chainable {
      login(email: string, password: string): Chainable<void>
      getByTestId(testId: string): Chainable<JQuery<HTMLElement>>
    }
  }
}

Cypress.Commands.add('getByTestId', (testId: string) => {
  return cy.get(`[data-testid="${testId}"]`)
})
```

## Running Tests

| Command | Purpose |
|---------|---------|
| `npx cypress open` | Interactive mode |
| `npx cypress run` | Headless (CI) |
| `npx cypress run --spec "cypress/e2e/login.cy.ts"` | Single spec |
| `npx cypress run --headed` | Headless but visible |
| `npx cypress run --browser chrome` | Specific browser |

## External Endpoints

This skill does not call external APIs. Cypress runs entirely locally or in your own CI environment.

## Security & Privacy

**Data that stays local:**
- All test code and fixtures remain in project directory
- Cypress runs locally or in your own CI environment

**This skill does NOT:**
- Send data to external services
- Require API keys or authentication
- Access files outside project directory

**Note:** Cypress Cloud (optional, paid) can receive test results if configured with `CYPRESS_RECORD_KEY`. This skill does not configure or recommend it.

## Related Skills
Install with `clawhub install <slug>` if user confirms:
- `playwright` — alternative E2E framework
- `typescript` — TypeScript best practices
- `javascript` — JS fundamentals and patterns
- `react` — React component testing

## Feedback

- If useful: `clawhub star cypress`
- Stay updated: `clawhub sync`

## [Additional Markdown]

### ci.md

# CI/CD Configuration — Cypress

## GitHub Actions

### Basic Workflow
```yaml
# .github/workflows/cypress.yml
name: Cypress Tests

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  cypress:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: 'npm'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Run Cypress tests
        uses: cypress-io/github-action@v6
        with:
          build: npm run build
          start: npm start
          wait-on: 'http://localhost:3000'
          wait-on-timeout: 120
      
      - uses: actions/upload-artifact@v4
        if: failure()
        with:
          name: cypress-screenshots
          path: cypress/screenshots
          retention-days: 7
```

### Parallel Testing
```yaml
jobs:
  cypress:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        containers: [1, 2, 3, 4]
    
    steps:
      - uses: actions/checkout@v4
      
      - uses: cypress-io/github-action@v6
        with:
          start: npm start
          wait-on: 'http://localhost:3000'
          record: true
          parallel: true
          group: 'E2E Tests'
        env:
          CYPRESS_RECORD_KEY: ${{ secrets.CYPRESS_RECORD_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

### Component Testing
```yaml
- name: Run Component Tests
  uses: cypress-io/github-action@v6
  with:
    component: true
```

## GitLab CI

```yaml
# .gitlab-ci.yml
stages:
  - test

cypress:
  stage: test
  image: cypress/browsers:node-20.18.0-chrome-130.0.6723.69-1-ff-131.0.3-edge-130.0.2849.52-1
  
  script:
    - npm ci
    - npm run build
    - npm start &
    - npx wait-on http://localhost:3000
    - npx cypress run --browser chrome
  
  artifacts:
    when: on_failure
    paths:
      - cypress/screenshots
      - cypress/videos
    expire_in: 1 week
  
  cache:
    key: ${CI_COMMIT_REF_SLUG}
    paths:
      - node_modules/
      - ~/.cache/Cypress/
```

## CircleCI

```yaml
# .circleci/config.yml
version: 2.1

orbs:
  cypress: cypress-io/cypress@3

workflows:
  test:
    jobs:
      - cypress/run:
          start-command: npm start
          wait-on: 'http://localhost:3000'
          cypress-command: npx cypress run --browser chrome
          post-steps:
            - store_artifacts:
                path: cypress/screenshots
            - store_artifacts:
                path: cypress/videos
```

## Docker

### Dockerfile for CI
```dockerfile
FROM cypress/included:13.6.0

WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .

CMD ["npx", "cypress", "run"]
```

### Docker Compose
```yaml
# docker-compose.cypress.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "3000:3000"
  
  cypress:
    image: cypress/included:13.6.0
    depends_on:
      - app
    environment:
      - CYPRESS_baseUrl=http://app:3000
    working_dir: /e2e
    volumes:
      - ./cypress:/e2e/cypress
      - ./cypress.config.ts:/e2e/cypress.config.ts
      - ./package.json:/e2e/package.json
```

```bash
docker-compose -f docker-compose.cypress.yml run cypress
```

## Configuration for CI

### cypress.config.ts
```typescript
export default defineConfig({
  e2e: {
    baseUrl: process.env.CYPRESS_BASE_URL || 'http://localhost:3000',
    
    // CI-specific settings
    retries: {
      runMode: 2,      // Retry failed tests in CI
      openMode: 0,     // No retries in interactive mode
    },
    
    video: process.env.CI === 'true',
    screenshotOnRunFailure: true,
    
    // Longer timeouts for CI
    defaultCommandTimeout: process.env.CI ? 15000 : 10000,
    requestTimeout: process.env.CI ? 15000 : 10000,
    
    // Reporter for CI
    reporter: 'mochawesome',
    reporterOptions: {
      reportDir: 'cypress/results',
      overwrite: false,
      html: true,
      json: true,
    },
  },
})
```

### Environment Variables
```bash
# .env.ci
CYPRESS_BASE_URL=http://localhost:3000
CYPRESS_RECORD_KEY=your-dashboard-key
```

## Best Practices

### Caching
```yaml
# GitHub Actions
- uses: actions/cache@v4
  with:
    path: |
      ~/.cache/Cypress
      node_modules
    key: cypress-${{ runner.os }}-${{ hashFiles('package-lock.json') }}

# GitLab CI
cache:
  key: ${CI_COMMIT_REF_SLUG}
  paths:
    - node_modules/
    - ~/.cache/Cypress/
```

### Artifacts on Failure
Always save screenshots and videos when tests fail:
```yaml
artifacts:
  when: on_failure
  paths:
    - cypress/screenshots
    - cypress/videos
```

### Wait for App
```yaml
# Using wait-on
- run: npx wait-on http://localhost:3000 --timeout 120000

# Or start-server-and-test
- run: npx start-server-and-test 'npm start' http://localhost:3000 'npx cypress run'
```

### Browser Selection
```yaml
# Use Chrome for consistency
- run: npx cypress run --browser chrome

# Or test multiple browsers
strategy:
  matrix:
    browser: [chrome, firefox, edge]
steps:
  - run: npx cypress run --browser ${{ matrix.browser }}
```

### commands.md

# Custom Commands — Cypress

## Essential Commands

### Login with Session
```typescript
Cypress.Commands.add('login', (email: string, password: string) => {
  cy.session(
    [email, password],
    () => {
      cy.visit('/login')
      cy.getByTestId('email').type(email)
      cy.getByTestId('password').type(password)
      cy.getByTestId('submit').click()
      cy.url().should('include', '/dashboard')
    },
    {
      validate: () => {
        cy.getCookie('session').should('exist')
      },
    }
  )
})
```

### API Login (Faster)
```typescript
Cypress.Commands.add('loginViaApi', (email: string, password: string) => {
  cy.session([email, password], () => {
    cy.request({
      method: 'POST',
      url: '/api/auth/login',
      body: { email, password },
    }).then((response) => {
      window.localStorage.setItem('token', response.body.token)
    })
  })
})
```

### Get by Test ID
```typescript
Cypress.Commands.add('getByTestId', (testId: string) => {
  return cy.get(`[data-testid="${testId}"]`)
})

Cypress.Commands.add('findByTestId', { prevSubject: true }, (subject, testId: string) => {
  return cy.wrap(subject).find(`[data-testid="${testId}"]`)
})
```

## TypeScript Declarations

```typescript
// cypress/support/commands.ts
declare global {
  namespace Cypress {
    interface Chainable {
      /**
       * Login via UI with session caching
       */
      login(email: string, password: string): Chainable<void>
      
      /**
       * Login via API (faster, for most tests)
       */
      loginViaApi(email: string, password: string): Chainable<void>
      
      /**
       * Get element by data-testid
       */
      getByTestId(testId: string): Chainable<JQuery<HTMLElement>>
      
      /**
       * Find child element by data-testid
       */
      findByTestId(testId: string): Chainable<JQuery<HTMLElement>>
    }
  }
}
```

## Utility Commands

### Drag and Drop
```typescript
Cypress.Commands.add('dragTo', { prevSubject: true }, (subject, targetSelector: string) => {
  cy.wrap(subject).trigger('dragstart')
  cy.get(targetSelector).trigger('drop')
  cy.wrap(subject).trigger('dragend')
})

// Usage
cy.getByTestId('draggable-item').dragTo('[data-testid="drop-zone"]')
```

### File Upload
```typescript
Cypress.Commands.add('uploadFile', { prevSubject: true }, (subject, fileName: string, mimeType: string) => {
  cy.fixture(fileName, 'base64').then((content) => {
    const blob = Cypress.Blob.base64StringToBlob(content, mimeType)
    const file = new File([blob], fileName, { type: mimeType })
    const dataTransfer = new DataTransfer()
    dataTransfer.items.add(file)
    
    cy.wrap(subject).trigger('drop', { dataTransfer })
  })
})
```

### Wait for API
```typescript
Cypress.Commands.add('waitForApi', (method: string, url: string) => {
  const alias = `api-${Date.now()}`
  cy.intercept(method, url).as(alias)
  return cy.wrap(alias)
})

// Usage
cy.waitForApi('GET', '/api/users').then((alias) => {
  cy.getByTestId('load-users').click()
  cy.wait(`@${alias}`)
})
```

## Command Patterns

### Overwriting Existing Commands
```typescript
Cypress.Commands.overwrite('visit', (originalFn, url, options) => {
  // Add auth header to all visits
  const token = window.localStorage.getItem('token')
  return originalFn(url, {
    ...options,
    onBeforeLoad: (win) => {
      if (token) {
        win.localStorage.setItem('token', token)
      }
      options?.onBeforeLoad?.(win)
    },
  })
})
```

### Query Commands (Retry-able)
```typescript
// Query commands auto-retry, action commands don't
Cypress.Commands.addQuery('getVisible', (selector: string) => {
  return () => Cypress.$(selector).filter(':visible')
})
```

## Organization

Keep commands organized by domain:
```
cypress/support/
├── commands.ts          # Re-exports all
├── commands/
│   ├── auth.ts          # login, logout, register
│   ├── navigation.ts    # goTo, waitForPage
│   ├── forms.ts         # fillForm, submitForm
│   └── utils.ts         # getByTestId, dragTo
└── e2e.ts               # Imports commands.ts
```

```typescript
// cypress/support/commands.ts
import './commands/auth'
import './commands/navigation'
import './commands/forms'
import './commands/utils'
```

### memory-template.md

# Memory Template — Cypress

This skill typically doesn't need persistent memory. Test configuration lives in the project itself (`cypress.config.ts`, `cypress/support/`).

## Project-Level Memory (Optional)

If tracking Cypress patterns across multiple projects, create `~/cypress/memory.md`:

```markdown
# Cypress Memory

## Status
status: ongoing
version: 1.0.0
last: YYYY-MM-DD

## Project Patterns
<!-- How different projects handle testing -->

### Project A
- Selector strategy: data-cy attributes
- Auth: cy.session with API login
- Fixtures: shared user/product data

### Project B
- Selector strategy: data-testid
- Auth: Mock auth state directly
- Component testing enabled

## Learned Preferences
<!-- User's testing style preferences -->
- Prefers explicit waits over implicit
- Uses TypeScript for all tests
- Wants video on CI failures only

## Common Issues Encountered
<!-- Track recurring problems and solutions -->
- Issue: Flaky dropdown tests
  Solution: Wait for animation completion

---
*Updated: YYYY-MM-DD*
```

## Status Values

| Value | Meaning |
|-------|---------|
| `ongoing` | Learning project patterns |
| `complete` | Knows all project conventions |

## Typical Usage

Most Cypress work is project-specific:
- Config in `cypress.config.ts`
- Commands in `cypress/support/commands.ts`
- Fixtures in `cypress/fixtures/`

Memory is optional for cross-project pattern tracking.

### network.md

# Network & API Testing — Cypress

## Intercepting Requests

### Basic Intercept
```typescript
// Intercept and stub response
cy.intercept('GET', '/api/users', { fixture: 'users.json' }).as('getUsers')

// Intercept and modify
cy.intercept('GET', '/api/users', (req) => {
  req.reply((res) => {
    res.body.users = res.body.users.slice(0, 5)
  })
}).as('getUsers')

// Wait for request
cy.visit('/users')
cy.wait('@getUsers')
```

### URL Patterns
```typescript
// Exact match
cy.intercept('GET', '/api/users')

// Glob pattern
cy.intercept('GET', '/api/users/*')
cy.intercept('GET', '/api/users/*/posts')

// Regex
cy.intercept('GET', /\/api\/users\/\d+/)

// With query params
cy.intercept('GET', '/api/users?page=*')
cy.intercept({ method: 'GET', pathname: '/api/users', query: { page: '1' } })
```

### Stubbing Responses
```typescript
// Static response
cy.intercept('GET', '/api/users', {
  statusCode: 200,
  body: [{ id: 1, name: 'John' }],
  headers: { 'x-custom': 'value' },
})

// From fixture
cy.intercept('GET', '/api/users', { fixture: 'users.json' })

// Dynamic response
cy.intercept('GET', '/api/users', (req) => {
  req.reply({
    statusCode: 200,
    body: generateUsers(10),
  })
})

// Delay response
cy.intercept('GET', '/api/users', {
  body: [],
  delay: 2000,
})
```

### Error Responses
```typescript
// 404
cy.intercept('GET', '/api/users/999', { statusCode: 404 })

// 500 Server Error
cy.intercept('POST', '/api/users', {
  statusCode: 500,
  body: { error: 'Internal Server Error' },
})

// Network failure
cy.intercept('GET', '/api/users', { forceNetworkError: true })

// Timeout simulation
cy.intercept('GET', '/api/slow', (req) => {
  req.on('response', (res) => {
    res.setDelay(30000)  // 30s delay
  })
})
```

## Assertions on Requests

```typescript
cy.intercept('POST', '/api/users').as('createUser')

cy.getByTestId('name').type('John')
cy.getByTestId('submit').click()

cy.wait('@createUser').then((interception) => {
  // Assert request body
  expect(interception.request.body).to.deep.equal({ name: 'John' })
  
  // Assert request headers
  expect(interception.request.headers).to.have.property('authorization')
  
  // Assert response
  expect(interception.response.statusCode).to.equal(201)
  expect(interception.response.body).to.have.property('id')
})
```

## API Testing (cy.request)

```typescript
describe('API Tests', () => {
  it('creates a user', () => {
    cy.request({
      method: 'POST',
      url: '/api/users',
      body: { name: 'John', email: 'john@example.com' },
      headers: { Authorization: `Bearer ${Cypress.env('API_TOKEN')}` },
    }).then((response) => {
      expect(response.status).to.eq(201)
      expect(response.body).to.have.property('id')
    })
  })

  it('handles auth flow', () => {
    cy.request('POST', '/api/login', { email: 'test@test.com', password: 'pass' })
      .its('body.token')
      .then((token) => {
        cy.request({
          url: '/api/profile',
          headers: { Authorization: `Bearer ${token}` },
        }).its('body.name').should('eq', 'Test User')
      })
  })
})
```

## Fixtures

### Structure
```
cypress/fixtures/
├── users.json
├── products.json
├── api/
│   ├── login-success.json
│   └── login-error.json
└── images/
    └── avatar.png
```

### Usage
```typescript
// Load fixture
cy.fixture('users.json').then((users) => {
  cy.intercept('GET', '/api/users', users)
})

// Shorthand
cy.intercept('GET', '/api/users', { fixture: 'users.json' })

// Modify fixture data
cy.fixture('users.json').then((users) => {
  users[0].name = 'Modified Name'
  cy.intercept('GET', '/api/users', users)
})
```

### Dynamic Fixtures
```typescript
// cypress/fixtures/factory.ts
export const createUser = (overrides = {}) => ({
  id: Math.random().toString(36).substr(2, 9),
  name: 'Test User',
  email: 'test@example.com',
  ...overrides,
})

// In test
import { createUser } from '../fixtures/factory'

cy.intercept('GET', '/api/users/1', createUser({ name: 'Custom Name' }))
```

## Spying (Without Stubbing)

```typescript
// Spy on real requests
cy.intercept('POST', '/api/analytics').as('analytics')

cy.visit('/page')
cy.wait('@analytics').then((interception) => {
  expect(interception.request.body.event).to.eq('page_view')
})
```

## Common Patterns

### Wait for Multiple Requests
```typescript
cy.intercept('GET', '/api/users').as('users')
cy.intercept('GET', '/api/products').as('products')
cy.intercept('GET', '/api/settings').as('settings')

cy.visit('/dashboard')
cy.wait(['@users', '@products', '@settings'])
```

### Conditional Response
```typescript
let callCount = 0
cy.intercept('GET', '/api/data', (req) => {
  callCount++
  if (callCount === 1) {
    req.reply({ body: { loading: true } })
  } else {
    req.reply({ body: { data: 'loaded' } })
  }
})
```

### selectors.md

# Selectors — Cypress

## Priority Order

| Priority | Selector Type | Example | Resilience |
|----------|--------------|---------|------------|
| 1 | data-testid | `[data-testid="submit"]` | ⭐⭐⭐⭐⭐ |
| 2 | data-cy | `[data-cy="submit"]` | ⭐⭐⭐⭐⭐ |
| 3 | aria-label | `[aria-label="Submit form"]` | ⭐⭐⭐⭐ |
| 4 | role + name | `button:contains("Submit")` | ⭐⭐⭐ |
| 5 | text content | `.contains("Submit")` | ⭐⭐⭐ |
| 6 | CSS class | `.btn-submit` | ⭐⭐ |
| 7 | CSS structure | `form > button:last` | ⭐ |

## Helper Command

```typescript
// cypress/support/commands.ts
Cypress.Commands.add('getByTestId', (testId: string) => {
  return cy.get(`[data-testid="${testId}"]`)
})

Cypress.Commands.add('findByTestId', { prevSubject: true }, (subject, testId: string) => {
  return cy.wrap(subject).find(`[data-testid="${testId}"]`)
})
```

## Common Patterns

### Form Elements
```typescript
// Input by label
cy.contains('label', 'Email').find('input')

// Input by testid (preferred)
cy.getByTestId('email-input').type('user@example.com')

// Select dropdown
cy.getByTestId('country-select').select('US')

// Checkbox
cy.getByTestId('agree-checkbox').check()
```

### Lists and Tables
```typescript
// All items
cy.getByTestId('todo-item').should('have.length', 3)

// Specific item
cy.getByTestId('todo-item').eq(0).should('contain', 'First task')

// Item containing text
cy.getByTestId('todo-item').contains('Buy milk').click()

// Within a row
cy.getByTestId('user-row')
  .contains('john@example.com')
  .parents('[data-testid="user-row"]')
  .findByTestId('delete-btn')
  .click()
```

### Dynamic Elements
```typescript
// Wait for element to appear
cy.getByTestId('loading').should('not.exist')
cy.getByTestId('results').should('be.visible')

// Dynamic testid
const userId = '123'
cy.get(`[data-testid="user-${userId}"]`)
```

## Anti-Patterns

```typescript
// ❌ Brittle CSS path
cy.get('#app > div.container > form > div:nth-child(2) > input')

// ❌ Class that might change
cy.get('.MuiButton-containedPrimary')

// ❌ Index without context
cy.get('button').eq(3).click()

// ❌ Timeout instead of assertion
cy.wait(1000)
cy.get('.results')
```

## Adding data-testid to Components

### React
```tsx
<button data-testid="submit-btn" onClick={handleSubmit}>
  Submit
</button>
```

### Vue
```vue
<button data-testid="submit-btn" @click="handleSubmit">
  Submit
</button>
```

### Strip in Production (Optional)
```javascript
// babel.config.js
module.exports = {
  env: {
    production: {
      plugins: [
        ['react-remove-properties', { properties: ['data-testid'] }]
      ]
    }
  }
}
```

### setup.md

# Setup — Cypress

Read this when the project doesn't have Cypress configured or when starting fresh.

## Your Attitude

You're helping set up reliable E2E testing. The goal is tests that catch real bugs without being flaky. Keep it practical — start with the most valuable tests first.

## Priority Order

### 1. First: Project Detection

Check if Cypress exists:
```bash
# Check for existing setup
ls cypress.config.ts cypress.config.js 2>/dev/null
cat package.json | grep cypress
```

If not installed:
```bash
npm install -D cypress
npx cypress open  # First run creates folder structure
```

### 2. Then: Configuration

Create or update `cypress.config.ts`:
- Set `baseUrl` to avoid hardcoded URLs
- Configure reasonable timeouts
- Enable retries for CI stability
- Set viewport for consistent rendering

### 3. Then: Support Structure

Set up `cypress/support/commands.ts`:
- Add `getByTestId` helper command
- Add `login` command if auth exists
- TypeScript declarations for custom commands

### 4. Finally: First Test

Write one simple smoke test:
```typescript
// cypress/e2e/smoke.cy.ts
describe('App', () => {
  it('loads homepage', () => {
    cy.visit('/')
    cy.get('body').should('be.visible')
  })
})
```

Run it to verify setup works.

## What You're Building

As you set up:
- Configuration tailored to their stack (React, Vue, Next.js, etc.)
- Selector strategy that matches their codebase
- Custom commands for their common flows (login, navigation)
- CI configuration if they deploy

## When Setup is "Done"

Once you have:
1. Cypress installed and configured
2. Support file with basic commands
3. One passing test

...you're ready to write real tests. Build the test suite incrementally.

## CI Integration

If they use CI, add after initial setup:
- GitHub Actions: `.github/workflows/cypress.yml`
- GitLab CI: `.gitlab-ci.yml` with cypress job
- See `ci.md` for templates


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "cypress",
  "displayName": "Cypress",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771758194110,
    "commit": "https://github.com/openclaw/skills/commit/0cdf14c64441fdd20cad37f5dbd0b070ed69126d"
  },
  "history": []
}
```

