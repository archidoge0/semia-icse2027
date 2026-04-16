---
name: react-performance
model: standard
description:
  React and Next.js performance optimization patterns. Use when writing,
  reviewing, or refactoring React/Next.js code to ensure optimal performance.
  Triggers on tasks involving components, data fetching, bundle optimization,
  re-render reduction, or server component architecture.
version: "1.0"
---

# React Performance Patterns

Performance optimization guide for React and Next.js applications. Patterns
across 7 categories, prioritized by impact. Detailed examples in `references/`.

## When to Apply

- Writing new React components or Next.js pages
- Implementing data fetching (client or server-side)
- Reviewing or refactoring for performance
- Optimizing bundle size or load times

## Categories by Priority

| # | Category             | Impact     |
|---|----------------------|------------|
| 1 | Async / Waterfalls   | CRITICAL   |
| 2 | Bundle Size          | CRITICAL   |
| 3 | Server Components    | HIGH       |
| 4 | Re-renders           | MEDIUM     |
| 5 | Rendering            | MEDIUM     |
| 6 | Client-Side Data     | MEDIUM     |
| 7 | JS Performance       | LOW-MEDIUM |


## Installation

### OpenClaw / Moltbot / Clawbot

```bash
npx clawhub@latest install react-performance
```


---

## 1. Async — Eliminating Waterfalls (CRITICAL)

### Parallelize independent operations

Sequential awaits are the single biggest performance mistake in React apps.

```typescript
// BAD — sequential, 3 round trips
const user = await fetchUser()
const posts = await fetchPosts()
const comments = await fetchComments()

// GOOD — parallel, 1 round trip
const [user, posts, comments] = await Promise.all([
  fetchUser(), fetchPosts(), fetchComments(),
])
```

### Defer await until needed

Move `await` into branches where the value is actually used.

```typescript
// BAD — blocks both branches
async function handle(userId: string, skip: boolean) {
  const data = await fetchUserData(userId)
  if (skip) return { skipped: true }    // Still waited
  return process(data)
}

// GOOD — only blocks when needed
async function handle(userId: string, skip: boolean) {
  if (skip) return { skipped: true }    // Returns immediately
  return process(await fetchUserData(userId))
}
```

### Strategic Suspense boundaries

Show layout immediately while data-dependent sections load independently.

```tsx
// BAD — entire page blocked
async function Page() {
  const data = await fetchData()
  return <div><Sidebar /><Header /><DataDisplay data={data} /><Footer /></div>
}

// GOOD — layout renders immediately, data streams in
function Page() {
  return (
    <div>
      <Sidebar /><Header />
      <Suspense fallback={<Skeleton />}><DataDisplay /></Suspense>
      <Footer />
    </div>
  )
}
async function DataDisplay() {
  const data = await fetchData()
  return <div>{data.content}</div>
}
```

Share a promise across components with `use()` to avoid duplicate fetches.

---

## 2. Bundle Size (CRITICAL)

### Avoid barrel file imports

Barrel files load thousands of unused modules. Direct imports save 200-800ms.

```tsx
// BAD — loads 1,583 modules
import { Check, X, Menu } from 'lucide-react'

// GOOD — loads only 3 modules
import Check from 'lucide-react/dist/esm/icons/check'
import X from 'lucide-react/dist/esm/icons/x'
import Menu from 'lucide-react/dist/esm/icons/menu'
```

Next.js 13.5+: use `experimental.optimizePackageImports` in config.
Commonly affected: `lucide-react`, `@mui/material`, `react-icons`, `@radix-ui`,
`lodash`, `date-fns`.

### Dynamic imports for heavy components

```tsx
import dynamic from 'next/dynamic'
const MonacoEditor = dynamic(
  () => import('./monaco-editor').then((m) => m.MonacoEditor),
  { ssr: false }
)
```

### Defer non-critical third-party libraries

Analytics, logging, error tracking — load after hydration with `dynamic()` and
`{ ssr: false }`.

### Preload on user intent

```tsx
const preload = () => { void import('./monaco-editor') }
<button onMouseEnter={preload} onFocus={preload} onClick={onClick}>Open Editor</button>
```

---

## 3. Server Components (HIGH)

### Minimize serialization at RSC boundaries

Only pass fields the client actually uses across the server/client boundary.

```tsx
// BAD — serializes all 50 user fields
return <Profile user={user} />

// GOOD — serializes 1 field
return <Profile name={user.name} />
```

### Parallel data fetching with composition

RSC execute sequentially within a tree. Restructure to parallelize.

```tsx
// BAD — Sidebar waits for header fetch
export default async function Page() {
  const header = await fetchHeader()
  return <div><div>{header}</div><Sidebar /></div>
}

// GOOD — sibling async components fetch simultaneously
async function Header() { return <div>{await fetchHeader()}</div> }
async function Sidebar() { return <nav>{(await fetchSidebarItems()).map(renderItem)}</nav> }
export default function Page() { return <div><Header /><Sidebar /></div> }
```

### React.cache() for per-request deduplication

```typescript
import { cache } from 'react'
export const getCurrentUser = cache(async () => {
  const session = await auth()
  if (!session?.user?.id) return null
  return await db.user.findUnique({ where: { id: session.user.id } })
})
```

Use primitive args (not inline objects) — `React.cache()` uses `Object.is`.
Next.js auto-deduplicates `fetch`, but `React.cache()` is needed for DB queries,
auth checks, and computations.

### after() for non-blocking operations

```tsx
import { after } from 'next/server'
export async function POST(request: Request) {
  await updateDatabase(request)
  after(async () => { logUserAction({ userAgent: request.headers.get('user-agent') }) })
  return Response.json({ status: 'success' })
}
```

---

## 4. Re-render Optimization (MEDIUM)

### Derive state during render — not in effects

```tsx
// BAD — redundant state + effect
const [fullName, setFullName] = useState('')
useEffect(() => { setFullName(first + ' ' + last) }, [first, last])

// GOOD — derive inline
const fullName = first + ' ' + last
```

### Functional setState for stable callbacks

```tsx
// BAD — recreated on every items change
const addItem = useCallback((item: Item) => {
  setItems([...items, item])
}, [items])

// GOOD — stable, always latest state
const addItem = useCallback((item: Item) => {
  setItems((curr) => [...curr, item])
}, [])
```

### Defer state reads to usage point

Don't subscribe to dynamic state if you only read it in callbacks.

```tsx
// BAD — re-renders on every searchParams change
const searchParams = useSearchParams()
const handleShare = () => shareChat(chatId, { ref: searchParams.get('ref') })

// GOOD — reads on demand
const handleShare = () => {
  const ref = new URLSearchParams(window.location.search).get('ref')
  shareChat(chatId, { ref })
}
```

### Lazy state initialization

```tsx
// BAD — JSON.parse runs every render
const [settings] = useState(JSON.parse(localStorage.getItem('s') || '{}'))

// GOOD — runs only once
const [settings] = useState(() => JSON.parse(localStorage.getItem('s') || '{}'))
```

### Subscribe to derived booleans

```tsx
// BAD — re-renders on every pixel
const width = useWindowWidth(); const isMobile = width < 768

// GOOD — re-renders only when boolean flips
const isMobile = useMediaQuery('(max-width: 767px)')
```

### Transitions for non-urgent updates

```tsx
// BAD — blocks UI on scroll
const handler = () => setScrollY(window.scrollY)

// GOOD — non-blocking
const handler = () => startTransition(() => setScrollY(window.scrollY))
```

### Extract expensive work into memoized components

```tsx
const UserAvatar = memo(function UserAvatar({ user }: { user: User }) {
  const id = useMemo(() => computeAvatarId(user), [user])
  return <Avatar id={id} />
})
function Profile({ user, loading }: Props) {
  if (loading) return <Skeleton />
  return <div><UserAvatar user={user} /></div>
}
```

Note: React Compiler makes manual `memo()`/`useMemo()` unnecessary.

---

## 5. Rendering Performance (MEDIUM)

### CSS content-visibility for long lists

For 1000 items, browser skips ~990 off-screen (10x faster initial render).

```css
.list-item { content-visibility: auto; contain-intrinsic-size: 0 80px; }
```

### Hoist static JSX outside components

Avoids re-creation, especially for large SVG nodes. React Compiler does this
automatically.

```tsx
const skeleton = <div className="skeleton" />
function Container() { return <div>{loading && skeleton}</div> }
```

---

## 6. Client-Side Data (MEDIUM)

### SWR for deduplication and caching

```tsx
// BAD — each instance fetches independently
useEffect(() => { fetch('/api/users').then(r => r.json()).then(setUsers) }, [])

// GOOD — multiple instances share one request
const { data: users } = useSWR('/api/users', fetcher)
```

---

## 7. JS Performance (LOW-MEDIUM)

### Set/Map for O(1) lookups

```typescript
// BAD — O(n)
items.filter(i => allowed.includes(i.id))
// GOOD — O(1)
const allowedSet = new Set(allowed)
items.filter(i => allowedSet.has(i.id))
```

### Combine array iterations

```typescript
// BAD — 3 passes
const a = users.filter(u => u.isAdmin)
const t = users.filter(u => u.isTester)
// GOOD — 1 pass
const a: User[] = [], t: User[] = []
for (const u of users) { if (u.isAdmin) a.push(u); if (u.isTester) t.push(u) }
```

**Also:** early returns, cache property access in loops, hoist RegExp outside
loops, prefer `for...of` for hot paths.

---

## Quick Decision Guide

1. **Slow page load?** → Bundle size (2), then async waterfalls (1)
2. **Sluggish interactions?** → Re-renders (4), then JS perf (7)
3. **Server page slow?** → RSC serialization & parallel fetching (3)
4. **Client data stale/slow?** → SWR (6)
5. **Long lists janky?** → content-visibility (5)

## [Additional Markdown]

### README.md

# React Performance Patterns

Performance optimization guide for React and Next.js applications. Patterns across 7 categories, prioritized by impact.

## What's Inside

- Async / Waterfalls (CRITICAL) — parallel fetching, deferred await, Suspense boundaries
- Bundle Size (CRITICAL) — barrel imports, dynamic imports, deferred third-party libs, preloading
- Server Components (HIGH) — RSC serialization, parallel data fetching, React.cache(), after()
- Re-renders (MEDIUM) — derived state, functional setState, lazy init, transitions, memoization
- Rendering (MEDIUM) — content-visibility, static JSX hoisting
- Client-Side Data (MEDIUM) — SWR for deduplication and caching
- JS Performance (LOW-MEDIUM) — Set/Map lookups, combined iterations, early returns
- Quick decision guide for diagnosing performance issues

## When to Use

- Writing new React components or Next.js pages
- Implementing data fetching (client or server-side)
- Reviewing or refactoring for performance
- Optimizing bundle size or load times

## Installation

```bash
npx add https://github.com/wpank/ai/tree/main/skills/frontend/react-performance
```

### OpenClaw / Moltbot / Clawbot

```bash
npx clawhub@latest install react-performance
```

### Manual Installation

#### Cursor (per-project)

From your project root:

```bash
mkdir -p .cursor/skills
cp -r ~/.ai-skills/skills/frontend/react-performance .cursor/skills/react-performance
```

#### Cursor (global)

```bash
mkdir -p ~/.cursor/skills
cp -r ~/.ai-skills/skills/frontend/react-performance ~/.cursor/skills/react-performance
```

#### Claude Code (per-project)

From your project root:

```bash
mkdir -p .claude/skills
cp -r ~/.ai-skills/skills/frontend/react-performance .claude/skills/react-performance
```

#### Claude Code (global)

```bash
mkdir -p ~/.claude/skills
cp -r ~/.ai-skills/skills/frontend/react-performance ~/.claude/skills/react-performance
```

## Related Skills

- `react-best-practices` — Full 57-rule guide with detailed code examples

---

Part of the [Frontend](..) skill category.

### references/async-patterns.md

# Async Patterns — Eliminating Waterfalls

## Promise.all() for Independent Operations (CRITICAL)

When async operations have no interdependencies, execute them concurrently.

```typescript
// BAD — sequential, 3 round trips
const user = await fetchUser()
const posts = await fetchPosts()
const comments = await fetchComments()

// GOOD — parallel, 1 round trip
const [user, posts, comments] = await Promise.all([
  fetchUser(), fetchPosts(), fetchComments(),
])
```

## Defer Await Until Needed (HIGH)

Move `await` into branches where actually used.

```typescript
// BAD — blocks both branches
async function handleRequest(userId: string, skip: boolean) {
  const userData = await fetchUserData(userId)
  if (skip) return { skipped: true }
  return processUserData(userData)
}

// GOOD — only blocks when needed
async function handleRequest(userId: string, skip: boolean) {
  if (skip) return { skipped: true }
  const userData = await fetchUserData(userId)
  return processUserData(userData)
}
```

Also applies to early-return patterns: check cheapest conditions first before
expensive async operations.

## Strategic Suspense Boundaries (HIGH)

Use Suspense to stream content — show layout immediately while data loads.

```tsx
// BAD — entire page blocked by fetch
async function Page() {
  const data = await fetchData()
  return (
    <div>
      <Sidebar /><Header /><DataDisplay data={data} /><Footer />
    </div>
  )
}

// GOOD — layout renders immediately, data streams in
function Page() {
  return (
    <div>
      <Sidebar />
      <Header />
      <Suspense fallback={<Skeleton />}>
        <DataDisplay />
      </Suspense>
      <Footer />
    </div>
  )
}

async function DataDisplay() {
  const data = await fetchData()
  return <div>{data.content}</div>
}
```

**Share promises across components:**

```tsx
function Page() {
  const dataPromise = fetchData()   // Start, don't await
  return (
    <Suspense fallback={<Skeleton />}>
      <DataDisplay dataPromise={dataPromise} />
      <DataSummary dataPromise={dataPromise} />  {/* Same promise */}
    </Suspense>
  )
}

function DataDisplay({ dataPromise }: { dataPromise: Promise<Data> }) {
  const data = use(dataPromise)
  return <div>{data.content}</div>
}
```

**When NOT to use Suspense:**
- Critical data needed for layout decisions
- SEO-critical above-the-fold content
- Small/fast queries where overhead isn't worth it

### references/bundle-optimization.md

# Bundle Size Optimization

## Avoid Barrel File Imports (CRITICAL)

Import directly from source files. Barrel files re-export thousands of modules.

```tsx
// BAD — loads 1,583 modules, 200-800ms import cost
import { Check, X, Menu } from 'lucide-react'
import { Button, TextField } from '@mui/material'

// GOOD — loads only what you need
import Check from 'lucide-react/dist/esm/icons/check'
import X from 'lucide-react/dist/esm/icons/x'
import Button from '@mui/material/Button'
```

**Next.js 13.5+ auto-optimization:**

```js
// next.config.js
module.exports = {
  experimental: {
    optimizePackageImports: ['lucide-react', '@mui/material']
  }
}
```

Commonly affected: `lucide-react`, `@mui/material`, `@mui/icons-material`,
`@tabler/icons-react`, `react-icons`, `@radix-ui/react-*`, `lodash`, `date-fns`.

Benefits: 15-70% faster dev boot, 28% faster builds, 40% faster cold starts.

## Dynamic Imports for Heavy Components (CRITICAL)

Use `next/dynamic` to lazy-load components not needed on initial render.

```tsx
import dynamic from 'next/dynamic'

const MonacoEditor = dynamic(
  () => import('./monaco-editor').then((m) => m.MonacoEditor),
  { ssr: false }
)
```

## Defer Non-Critical Third-Party Libraries (MEDIUM)

Analytics, logging, error tracking don't block interaction — load after hydration.

```tsx
const Analytics = dynamic(
  () => import('@vercel/analytics/react').then((m) => m.Analytics),
  { ssr: false }
)
```

## Conditional Module Loading (HIGH)

Load large data/modules only when a feature is activated.

```tsx
useEffect(() => {
  if (enabled && !frames && typeof window !== 'undefined') {
    import('./animation-frames.js')
      .then((mod) => setFrames(mod.frames))
      .catch(() => setEnabled(false))
  }
}, [enabled, frames, setEnabled])
```

The `typeof window !== 'undefined'` check prevents bundling for SSR.

## Preload on User Intent (MEDIUM)

Preload heavy bundles on hover/focus before they're needed.

```tsx
function EditorButton({ onClick }: { onClick: () => void }) {
  const preload = () => {
    if (typeof window !== 'undefined') void import('./monaco-editor')
  }
  return (
    <button onMouseEnter={preload} onFocus={preload} onClick={onClick}>
      Open Editor
    </button>
  )
}
```

Also works with feature flags:

```tsx
useEffect(() => {
  if (flags.editorEnabled && typeof window !== 'undefined') {
    void import('./monaco-editor').then((mod) => mod.init())
  }
}, [flags.editorEnabled])
```

### references/rerender-optimization.md

# Re-render Optimization

## Derive State During Render — Not in Effects (MEDIUM)

If a value can be computed from current props/state, derive it inline.

```tsx
// BAD — redundant state + effect
const [fullName, setFullName] = useState('')
useEffect(() => {
  setFullName(firstName + ' ' + lastName)
}, [firstName, lastName])

// GOOD — derive during render
const fullName = firstName + ' ' + lastName
```

Reference: [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect)

## Functional setState for Stable Callbacks (MEDIUM)

Use functional updates to prevent stale closures and eliminate state
dependencies from callbacks.

```tsx
// BAD — requires state dependency, risk of stale closure
const addItems = useCallback((newItems: Item[]) => {
  setItems([...items, ...newItems])
}, [items])

// GOOD — stable callback, always latest state
const addItems = useCallback((newItems: Item[]) => {
  setItems((curr) => [...curr, ...newItems])
}, [])
```

Benefits: stable callback references, no stale closures, fewer dependencies.

Use functional updates when: state depends on current value, inside
useCallback/useMemo, in event handlers, in async operations.
Direct updates fine for: static values (`setCount(0)`), props-only (`setName(newName)`).

## Defer State Reads to Usage Point (MEDIUM)

Don't subscribe to dynamic state if you only read it inside callbacks.

```tsx
// BAD — subscribes to all searchParams changes
const searchParams = useSearchParams()
const handleShare = () => {
  const ref = searchParams.get('ref')
  shareChat(chatId, { ref })
}

// GOOD — reads on demand, no subscription
const handleShare = () => {
  const params = new URLSearchParams(window.location.search)
  shareChat(chatId, { ref: params.get('ref') })
}
```

## Lazy State Initialization (MEDIUM)

Pass a function to `useState` for expensive initial values.

```tsx
// BAD — runs on every render
const [settings, setSettings] = useState(
  JSON.parse(localStorage.getItem('settings') || '{}')
)

// GOOD — runs only once
const [settings, setSettings] = useState(() =>
  JSON.parse(localStorage.getItem('settings') || '{}')
)
```

Use for: localStorage/sessionStorage reads, building data structures, DOM reads,
heavy transformations. Skip for: `useState(0)`, `useState(props.value)`.

## Subscribe to Derived Booleans (MEDIUM)

Subscribe to derived booleans instead of continuous values to reduce re-renders.

```tsx
// BAD — re-renders on every pixel
const width = useWindowWidth()
const isMobile = width < 768

// GOOD — re-renders only when boolean flips
const isMobile = useMediaQuery('(max-width: 767px)')
```

## Use Transitions for Non-Urgent Updates (MEDIUM)

Mark frequent, non-urgent updates as transitions.

```tsx
import { startTransition } from 'react'

// BAD — blocks UI on every scroll
const handler = () => setScrollY(window.scrollY)

// GOOD — non-blocking
const handler = () => startTransition(() => setScrollY(window.scrollY))
```

## Extract to Memoized Components (MEDIUM)

Extract expensive work into memoized components to enable early returns.

```tsx
const UserAvatar = memo(function UserAvatar({ user }: { user: User }) {
  const id = useMemo(() => computeAvatarId(user), [user])
  return <Avatar id={id} />
})

function Profile({ user, loading }: Props) {
  if (loading) return <Skeleton />
  return <div><UserAvatar user={user} /></div>
}
```

Note: React Compiler makes manual `memo()`/`useMemo()` unnecessary.

### references/server-components.md

# Server Component Performance

## Minimize Serialization at RSC Boundaries (HIGH)

The server/client boundary serializes all props. Only pass fields the client uses.

```tsx
// BAD — serializes all 50 fields
async function Page() {
  const user = await fetchUser()
  return <Profile user={user} />
}

'use client'
function Profile({ user }: { user: User }) {
  return <div>{user.name}</div>     // Uses 1 field
}

// GOOD — serializes only 1 field
async function Page() {
  const user = await fetchUser()
  return <Profile name={user.name} />
}
```

## Parallel Data Fetching with Composition (CRITICAL)

RSC execute sequentially within a tree. Restructure to parallelize.

```tsx
// BAD — Sidebar waits for Page's fetch
export default async function Page() {
  const header = await fetchHeader()
  return <div><div>{header}</div><Sidebar /></div>
}

// GOOD — both fetch simultaneously as sibling async components
async function Header() {
  const data = await fetchHeader()
  return <div>{data}</div>
}
async function Sidebar() {
  const items = await fetchSidebarItems()
  return <nav>{items.map(renderItem)}</nav>
}
export default function Page() {
  return <div><Header /><Sidebar /></div>
}
```

## Per-Request Deduplication with React.cache() (MEDIUM)

Deduplicate server-side operations within a single request.

```typescript
import { cache } from 'react'

export const getCurrentUser = cache(async () => {
  const session = await auth()
  if (!session?.user?.id) return null
  return await db.user.findUnique({ where: { id: session.user.id } })
})
```

**Avoid inline objects as arguments** — `React.cache()` uses `Object.is`:

```typescript
// BAD — always cache miss (new object each call)
const getUser = cache(async (params: { uid: number }) => { ... })
getUser({ uid: 1 })
getUser({ uid: 1 })    // Miss — different reference

// GOOD — cache hit (primitive value)
const getUser = cache(async (uid: number) => { ... })
getUser(1)
getUser(1)              // Hit — same value
```

Next.js auto-deduplicates `fetch` calls, but `React.cache()` is needed for
database queries, auth checks, heavy computations, and file system operations.

## Non-Blocking Operations with after() (MEDIUM)

Use Next.js `after()` for work that should run after the response.

```tsx
import { after } from 'next/server'

export async function POST(request: Request) {
  await updateDatabase(request)

  after(async () => {
    const userAgent = (await headers()).get('user-agent') || 'unknown'
    logUserAction({ userAgent })
  })

  return Response.json({ status: 'success' })
}
```

Use for analytics, audit logging, notifications, cache invalidation, cleanup.

## Avoid Duplicate Serialization in RSC Props (LOW)

RSC serialization deduplicates by reference, not value. Transformations create
new references that duplicate data.

```tsx
// BAD — duplicates the array
<ClientList usernames={usernames} usernamesOrdered={usernames.toSorted()} />

// GOOD — send once, transform in client
<ClientList usernames={usernames} />

// Client-side:
const sorted = useMemo(() => [...usernames].sort(), [usernames])
```

Operations that break deduplication: `.toSorted()`, `.filter()`, `.map()`,
`.slice()`, `[...arr]`, `{...obj}`, `structuredClone()`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "wpank",
  "slug": "react-performance",
  "displayName": "React Performance",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770728109502,
    "commit": "https://github.com/openclaw/skills/commit/e22bb0ec4a9e8e0f61958afddff72b889dcdef4e"
  },
  "history": []
}
```

