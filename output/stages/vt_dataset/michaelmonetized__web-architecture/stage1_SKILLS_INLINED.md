---
name: web-architecture
description: Multi-agent orchestration for complex TypeScript/Next.js/Convex projects. Phased builds, functional verification, the full playbook for delegating to sub-agents without chaos.
---

# Web Architecture

Multi-agent development workflow for TypeScript/Next.js/Convex projects.

*Born from: 29 agents, 50K lines, 212 errors, 1 hard lesson*

---

## ⚠️ SUB-AGENT POLICY (READ FIRST)

### No Timeouts
**Sub-agents MUST run without timeout limits.** A 10-minute timeout that cuts off an agent mid-implementation leaves broken, partial code. Let agents finish.

### Completion Means Working, Not Compiling
**"Build passes" is necessary but NOT sufficient.**

Before marking ANY phase complete, verify:
1. **Functions actually work** — Call them, verify data flows
2. **UI actually renders data** — Not just loading spinners forever
3. **User flows complete end-to-end** — Click through, verify state changes persist
4. **Error states are handled** — Not just happy path

### The Lesson
An agent produced 15K lines of "working" code that:
- ✅ Compiled with zero TypeScript errors
- ✅ Passed `bun run build`
- ❌ Had ZERO actual functionality
- ❌ All data was mocked or hardcoded
- ❌ Every button was a no-op

**Self-grade: 5/10** — A prototype, not a product.

---

## The Core Lesson

> **Single agent with full context > Many agents with partial context**

29 parallel agents wrote 50K lines of code that didn't compile. Why?
- No schema coordination → duplicate table definitions
- No type contracts → frontend expected `user.role`, backend returned `profile.plan`
- No initialization → `npx convex dev` never ran, no generated types
- No integration checkpoints → errors discovered only at the end

**The fix:** One agent with full context rewrote the entire Convex backend in 11 minutes.

---

## When to Use Multi-Agent

✅ **Good for parallel work:**
- Marketing pages (after design system exists)
- Documentation files (independent)
- Isolated features with clear contracts

❌ **Bad for parallel work:**
- Schema design (needs single owner)
- Core type definitions (must be shared)
- Interconnected backend functions
- Component library (needs consistency)

---

## The Workflow

### Phase 0: Bootstrap (SEQUENTIAL — One Agent)

**Must complete before spawning ANY other agents.**

1. Initialize project structure
2. Initialize Convex: `npx convex dev --once`
3. Create complete `schema.ts` (ALL tables)
4. Run `npx convex dev` to generate types
5. Create `CONTRACTS.md` (all data shapes)
6. Create shared types in `lib/types.ts`
7. Verify: `bun run build` passes

**Deliverables:**
- [ ] `convex/schema.ts` — Complete, no TODOs
- [ ] `convex/_generated/` — Types generated
- [ ] `CONTRACTS.md` — API shapes documented
- [ ] `lib/types.ts` — Shared frontend types
- [ ] `bun run build` — Passes with 0 errors

---

### Phase 1: Foundation Documents (CAN BE PARALLEL)

Only spawn AFTER Phase 0 completes.

| Agent | Output | Dependencies |
|-------|--------|--------------|
| Tech Requirements | `TECH-REQ.md` | None |
| Compliance | `COMPLIANCE.md` | None |
| Design Principles | `DESIGN.md` | None |
| Coding Standards | `STANDARDS.md` | None |

**Rule:** These agents READ the schema. They do NOT modify it.

---

### Phase 2: Backend Implementation (SEQUENTIAL or CAREFUL PARALLEL)

**Option A: Single Backend Agent (Recommended)**
- One agent implements all Convex functions
- Consistent patterns, no conflicts

**Option B: Parallel with File Locks**
- Each agent owns specific files
- NO shared file writes
- Must reference CONTRACTS.md

**Functional Requirements:**
1. Test CRUD operations — Create, read, update, delete
2. Verify queries return data — Not empty arrays
3. Check mutations persist — Data survives refresh
4. Test auth guards — Protected functions reject unauthorized
5. Verify indexes work — Queries return correct filtered data

---

### Phase 3: Component Library (SEQUENTIAL)

**Single agent builds the component library.**

Why? Components reference each other. Parallel work creates duplicate components with different APIs.

**Functional Requirements:**
1. Interactive states work — Buttons trigger onClick
2. Form components submit — Not just styled divs
3. Loading/error states exist
4. Accessibility basics — Labels, ARIA, keyboard nav
5. Consistent API — All components follow same patterns

---

### Phase 4: Features & Pages (CAN BE PARALLEL)

Now safe to parallelize because schema is locked, types exist, components exist.

| Agent | Scope | Can Modify |
|-------|-------|------------|
| Admin Suite | `/app/(admin)/**` | Own files only |
| Support Portal | `/app/(support)/**` | Own files only |
| Marketing Pages | `/app/(marketing)/**` | Own files only |
| User Flows | `/app/(app)/**` | Own files only |

**Rules:**
1. Read schema, types, contracts — don't modify
2. Use existing components — don't recreate
3. Write to assigned directories only

**Functional Requirements:**
- [ ] Page loads without console errors
- [ ] Data appears (not mock/placeholder)
- [ ] Forms submit and persist data
- [ ] Can complete full user flow (create → view → edit → delete)
- [ ] Refresh preserves state

**Red flags (NOT complete):**
- `// TODO` comments in business logic
- Hardcoded arrays instead of useQuery
- onClick handlers that console.log instead of mutate
- "Coming soon" placeholders in core features

---

### Phase 5: Integration & QA (SEQUENTIAL)

1. `bun run build` (must pass)
2. `npx convex dev --once` (must pass)
3. Generate sitemap from routes
4. Route crawl & 404 check
5. Browser smoke test (all routes return 200)
6. **End-to-end flow verification**

**E2E Verification Checklist:**

Auth Flow:
- [ ] Sign up creates user in database
- [ ] Sign in authenticates and redirects
- [ ] Protected routes redirect to sign-in

Core CRUD Flow:
- [ ] Create: Form submits → record appears
- [ ] Read: List shows real data
- [ ] Update: Edit form saves → changes persist
- [ ] Delete: Remove action → record gone

---

## Directory Structure

```
project/
├── convex/
│   ├── schema.ts            # 🔒 Phase 0 only
│   ├── _generated/          # 🔒 Auto-generated
│   └── [domain].ts
├── lib/
│   ├── types.ts             # 🔒 Phase 0 only
│   └── utils.ts
├── components/
│   ├── ui/                  # Component library agent
│   └── [domain]/            # Feature agents
├── app/
│   ├── (admin)/             # Admin agent
│   ├── (app)/               # App agent
│   └── (marketing)/         # Marketing agents
└── CONTRACTS.md             # 🔒 Phase 0 only
```

🔒 = Locked after Phase 0. Agents read, don't modify.

---

## Agent Spawn Order

```
1. Bootstrap Agent (MUST COMPLETE FIRST)
   └── schema.ts, types, contracts
   
2. Doc Agents (parallel)
   ├── TECH-REQ.md
   ├── COMPLIANCE.md
   └── DESIGN.md
   
3. Backend Agent (single)
   └── All convex/*.ts functions
   
4. Component Agent (single)
   └── All components/ui/*
   
5. Feature Agents (parallel, isolated directories)
   ├── Admin Suite
   ├── Support Portal
   ├── Marketing Pages
   └── User Flows
   
6. Integration Agent (single)
   └── Final build, fixes, QA
```

---

## Anti-Patterns

❌ **Spawn all agents at once** — No coordination, duplicate work

❌ **Let agents invent types** — Use CONTRACTS.md, not imagination

❌ **Skip Phase 0** — "We'll figure out the schema later" = disaster

❌ **Parallel schema writes** — One owner only

❌ **Frontend before backend types** — Generates type mismatches

❌ **No build checkpoints** — Errors compound

---

## Related Files

- [TECH-REQ.md](./TECH-REQ.md) — Full stack specification
- [CODING-STANDARDS.md](./CODING-STANDARDS.md) — TypeScript/React/Convex patterns
- [CONTRACTS-TEMPLATE.md](./CONTRACTS-TEMPLATE.md) — API contracts template

## [Additional Markdown]

### CODING-STANDARDS.md

# Coding Standards

> Next.js 16 + React 19 + Convex + TypeScript

---

## Table of Contents

1. [TypeScript Standards](#1-typescript-standards)
2. [React/Next.js Patterns](#2-reactnextjs-patterns)
3. [File Organization](#3-file-organization)
4. [Convex Patterns](#4-convex-patterns)
5. [Component Standards](#5-component-standards)
6. [Error Handling](#6-error-handling)
7. [Testing Standards](#7-testing-standards)
8. [Git Conventions](#8-git-conventions)

---

## 1. TypeScript Standards

### Strict Mode Configuration

We use strict TypeScript. The `tsconfig.json` must include:

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "exactOptionalPropertyTypes": true
  }
}
```

### Type vs Interface Conventions

| Use | When |
|-----|------|
| `interface` | Object shapes, component props, extendable contracts |
| `type` | Unions, intersections, mapped types, primitives |

```typescript
// ✅ Interface for props and object shapes
interface UserProps {
  id: string;
  name: string;
  email: string;
}

// ✅ Type for unions and computed types
type Status = "pending" | "active" | "archived";
type UserWithStatus = UserProps & { status: Status };

// ✅ Interface for extension
interface AdminProps extends UserProps {
  permissions: string[];
}
```

### Generic Patterns

```typescript
// ✅ Constrained generics with meaningful names
function getProperty<TObj, TKey extends keyof TObj>(
  obj: TObj,
  key: TKey
): TObj[TKey] {
  return obj[key];
}

// ✅ Default generic types
interface ApiResponse<TData = unknown> {
  data: TData;
  error: string | null;
  status: number;
}

// ✅ Generic React components
interface ListProps<TItem> {
  items: TItem[];
  renderItem: (item: TItem, index: number) => React.ReactNode;
  keyExtractor: (item: TItem) => string;
}

function List<TItem>({ items, renderItem, keyExtractor }: ListProps<TItem>) {
  return (
    <ul>
      {items.map((item, index) => (
        <li key={keyExtractor(item)}>{renderItem(item, index)}</li>
      ))}
    </ul>
  );
}
```

### Utility Types Usage

```typescript
// ✅ Prefer built-in utility types
type PartialUser = Partial<User>;
type RequiredUser = Required<User>;
type ReadonlyUser = Readonly<User>;
type UserName = Pick<User, "firstName" | "lastName">;
type UserWithoutId = Omit<User, "id">;

// ✅ Record for dictionaries
type UserMap = Record<string, User>;

// ✅ Extract and Exclude for union manipulation
type ActiveStatus = Extract<Status, "active" | "pending">;
type InactiveStatus = Exclude<Status, "active">;

// ✅ ReturnType and Parameters for function types
type FetchUserReturn = ReturnType<typeof fetchUser>;
type FetchUserParams = Parameters<typeof fetchUser>;
```

### Zod Schema Patterns

```typescript
import { z } from "zod";

// ✅ Define schemas in lib/validations/
// File: lib/validations/user.ts

export const userSchema = z.object({
  id: z.string().uuid(),
  email: z.string().email("Invalid email address"),
  name: z.string().min(2, "Name must be at least 2 characters"),
  role: z.enum(["user", "admin", "moderator"]),
  createdAt: z.date(),
});

// ✅ Infer types from schemas
export type User = z.infer<typeof userSchema>;

// ✅ Create partial/pick schemas for forms
export const createUserSchema = userSchema.omit({ id: true, createdAt: true });
export type CreateUserInput = z.infer<typeof createUserSchema>;

export const updateUserSchema = userSchema.partial().required({ id: true });
export type UpdateUserInput = z.infer<typeof updateUserSchema>;

// ✅ Reusable field schemas
export const emailSchema = z.string().email("Invalid email");
export const passwordSchema = z
  .string()
  .min(8, "Password must be at least 8 characters")
  .regex(/[A-Z]/, "Password must contain an uppercase letter")
  .regex(/[0-9]/, "Password must contain a number");

// ✅ Use with react-hook-form
import { zodResolver } from "@hookform/resolvers/zod";
import { useForm } from "react-hook-form";

function CreateUserForm() {
  const form = useForm<CreateUserInput>({
    resolver: zodResolver(createUserSchema),
    defaultValues: {
      email: "",
      name: "",
      role: "user",
    },
  });
  // ...
}
```

---

## 2. React/Next.js Patterns

### Server vs Client Component Decisions

```
┌─────────────────────────────────────────────────────────────────┐
│                     DECISION TREE                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Does it need browser APIs, state, or effects?                  │
│     ├── YES → Client Component ("use client")                   │
│     └── NO  → Does it fetch data?                               │
│                  ├── YES → Server Component (default)           │
│                  └── NO  → Does it render user-specific data?   │
│                               ├── YES → Consider both           │
│                               └── NO  → Server Component        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

| Server Components (Default) | Client Components ("use client") |
|-----------------------------|----------------------------------|
| Data fetching | useState, useEffect, useRef |
| Database access | Event handlers (onClick, onChange) |
| Sensitive operations | Browser APIs (localStorage, etc.) |
| Large dependencies | Real-time subscriptions |
| Static content | Interactive UI |

```typescript
// ✅ Server Component (default) - app/users/page.tsx
import { api } from "@/convex/_generated/api";
import { fetchQuery } from "convex/nextjs";

export default async function UsersPage() {
  const users = await fetchQuery(api.users.list);
  return <UserList users={users} />;
}

// ✅ Client Component - components/users/user-form.tsx
"use client";

import { useState } from "react";
import { useMutation } from "convex/react";
import { api } from "@/convex/_generated/api";

export function UserForm() {
  const [name, setName] = useState("");
  const createUser = useMutation(api.users.create);
  // ...
}
```

### File Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Components | kebab-case | `user-avatar.tsx` |
| Pages | kebab-case folders | `app/user-profile/page.tsx` |
| Utilities | kebab-case | `format-date.ts` |
| Hooks | camelCase with `use` prefix | `use-user.ts` |
| Types | kebab-case | `user-types.ts` |
| Constants | SCREAMING_SNAKE_CASE | `API_ENDPOINTS` |
| Convex functions | camelCase | `users.ts` |

### Component Structure (Co-location)

```
components/
├── ui/                          # shadcn/ui primitives
│   ├── button.tsx
│   ├── input.tsx
│   └── dialog.tsx
├── users/                       # Feature: Users
│   ├── user-avatar.tsx
│   ├── user-card.tsx
│   ├── user-form.tsx
│   ├── user-list.tsx
│   └── index.ts                 # Barrel export
├── auth/                        # Feature: Auth
│   ├── sign-in-form.tsx
│   ├── sign-up-form.tsx
│   └── index.ts
└── layout/                      # Layout components
    ├── header.tsx
    ├── footer.tsx
    ├── sidebar.tsx
    └── index.ts
```

### Custom Hooks Patterns

```typescript
// ✅ Location: hooks/use-user.ts or components/users/use-user.ts

import { useQuery, useMutation } from "convex/react";
import { api } from "@/convex/_generated/api";
import { useCallback, useMemo } from "react";

// ✅ Encapsulate related Convex operations
export function useUser(userId: string) {
  const user = useQuery(api.users.get, { id: userId });
  const updateUser = useMutation(api.users.update);
  const deleteUser = useMutation(api.users.delete);

  const isLoading = user === undefined;

  const handleUpdate = useCallback(
    async (data: Partial<User>) => {
      await updateUser({ id: userId, ...data });
    },
    [updateUser, userId]
  );

  const handleDelete = useCallback(async () => {
    await deleteUser({ id: userId });
  }, [deleteUser, userId]);

  return {
    user,
    isLoading,
    updateUser: handleUpdate,
    deleteUser: handleDelete,
  };
}

// ✅ Hooks for complex state logic
export function useToggle(initialValue = false) {
  const [value, setValue] = useState(initialValue);

  const toggle = useCallback(() => setValue((v) => !v), []);
  const setTrue = useCallback(() => setValue(true), []);
  const setFalse = useCallback(() => setValue(false), []);

  return [value, { toggle, setTrue, setFalse }] as const;
}

// ✅ Hooks for side effects
export function useDebounce<T>(value: T, delay: number): T {
  const [debouncedValue, setDebouncedValue] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebouncedValue(value), delay);
    return () => clearTimeout(timer);
  }, [value, delay]);

  return debouncedValue;
}
```

### State Management Approaches

```
┌─────────────────────────────────────────────────────────────────┐
│                     STATE LOCATION                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Server State (Convex)                                          │
│  └── useQuery, useMutation, useAction                           │
│      └── Real-time, persistent, shared                          │
│                                                                  │
│  URL State (Next.js)                                            │
│  └── useSearchParams, usePathname                               │
│      └── Filters, pagination, tabs                              │
│                                                                  │
│  Form State (react-hook-form)                                   │
│  └── useForm with Zod resolver                                  │
│      └── Validation, submission                                 │
│                                                                  │
│  UI State (React)                                               │
│  └── useState, useReducer                                       │
│      └── Modals, dropdowns, local toggles                       │
│                                                                  │
│  Shared UI State (Context)                                      │
│  └── Only when prop drilling becomes painful                    │
│      └── Theme, sidebar state, toasts                           │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Data Fetching Patterns (Convex)

```typescript
// ✅ Server Component fetching
import { fetchQuery } from "convex/nextjs";
import { api } from "@/convex/_generated/api";

export default async function Page() {
  const data = await fetchQuery(api.posts.list);
  return <PostList initialPosts={data} />;
}

// ✅ Client Component real-time subscription
"use client";

import { useQuery } from "convex/react";
import { api } from "@/convex/_generated/api";

export function PostList({ initialPosts }: { initialPosts: Post[] }) {
  // Real-time updates, falls back to initialPosts while loading
  const posts = useQuery(api.posts.list) ?? initialPosts;
  return <>{posts.map((post) => <PostCard key={post._id} post={post} />)}</>;
}

// ✅ Conditional queries
const user = useQuery(
  api.users.get,
  userId ? { id: userId } : "skip"
);

// ✅ Mutations with optimistic updates
const createPost = useMutation(api.posts.create);

async function handleSubmit(data: CreatePostInput) {
  try {
    await createPost(data);
    toast.success("Post created");
  } catch (error) {
    toast.error("Failed to create post");
  }
}
```

### Layout Composition Pattern

**Don't rely on nested `layout.tsx` files for page chrome.** Use a composable Layout component instead.

❌ **Anti-pattern:**
```typescript
// app/(dashboard)/layout.tsx
// Complex conditionals bleeding into every child page
export default function Layout({ children }) {
  const isDeveloperSection = /* complex check */;
  return (
    <div className={isDeveloperSection ? "grid-with-sidebar" : "full-width"}>
      {children}
    </div>
  );
}
```

✅ **Correct pattern:**

```typescript
// components/layout/layout.tsx
import { cn } from "@/lib/utils";
import Navbar from "./navbar";
import Footer from "./footer";

export type LayoutStyle = "default" | "full" | "canvas" | "dashboard";

interface LayoutProps {
  children: React.ReactNode;
  style?: LayoutStyle;
  sidebar?: boolean;
  className?: string;
}

export function Layout({
  children,
  style = "default",
  sidebar = false,
  className,
}: LayoutProps) {
  switch (style) {
    case "dashboard":
      return (
        <div className={cn("flex flex-col min-h-dvh", className)}>
          <Navbar />
          <div className="flex flex-1">
            {sidebar && <Sidebar />}
            <main className="flex-1">{children}</main>
          </div>
        </div>
      );
    case "canvas":
      // No navbar, no footer — for onboarding, auth, custom flows
      return (
        <div className={cn("flex flex-col min-h-dvh", className)}>
          {children}
        </div>
      );
    case "full":
      return (
        <div className={cn("flex flex-col min-h-dvh", className)}>
          <Navbar sticky={false} />
          {children}
          <Footer />
        </div>
      );
    case "default":
    default:
      return (
        <div className={cn("flex flex-col min-h-dvh", className)}>
          <Navbar sticky={true} />
          {children}
          <Footer />
        </div>
      );
  }
}
```

```typescript
// Usage in pages — explicit control per-page
import { Layout } from "@/components/layout";

export default function DeveloperDashboard() {
  return (
    <Layout style="dashboard" sidebar>
      {/* page content */}
    </Layout>
  );
}

export default function OnboardingPage() {
  return (
    <Layout style="canvas">
      {/* full control, no inherited chrome */}
    </Layout>
  );
}
```

**Why:** Parent `layout.tsx` cascades whether you want it or not. Composition gives per-page control without conditional gymnastics.

---

### Provider Composition Pattern

**Don't nest providers directly in layout.tsx.** Use a `/providers` folder with a single composed export.

❌ **Anti-pattern:**
```typescript
// app/layout.tsx — messy nesting
export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <ClerkProvider>
          <ConvexProviderWithClerk client={convex} useAuth={useAuth}>
            <ThemeProvider>
              <PostHogProvider>
                <TooltipProvider>
                  {children}
                  <Toaster />
                </TooltipProvider>
              </PostHogProvider>
            </ThemeProvider>
          </ConvexProviderWithClerk>
        </ClerkProvider>
      </body>
    </html>
  );
}
```

✅ **Correct pattern:**

```
providers/
├── index.tsx         # Composed export
├── convex.tsx        # Convex + Clerk
├── posthog.tsx       # Analytics
└── theme.tsx         # Theme provider
```

```typescript
// providers/convex.tsx
"use client";

import { ConvexReactClient } from "convex/react";
import { ConvexProviderWithClerk } from "convex/react-clerk";
import { ClerkProvider, useAuth } from "@clerk/nextjs";

const convex = new ConvexReactClient(process.env.NEXT_PUBLIC_CONVEX_URL!);

export function ConvexClientProvider({ children }: { children: React.ReactNode }) {
  return (
    <ClerkProvider publishableKey={process.env.NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY}>
      <ConvexProviderWithClerk useAuth={useAuth} client={convex}>
        {children}
      </ConvexProviderWithClerk>
    </ClerkProvider>
  );
}
```

```typescript
// providers/index.tsx
import { ConvexClientProvider } from "@/providers/convex";
import { PostHogProvider } from "@/providers/posthog";
import { ThemeProvider } from "@/providers/theme";
import { Toaster } from "@/components/ui/sonner";

export default function Providers({ children }: { children: React.ReactNode }) {
  return (
    <ConvexClientProvider>
      <PostHogProvider>
        <ThemeProvider>
          {children}
          <Toaster />
        </ThemeProvider>
      </PostHogProvider>
    </ConvexClientProvider>
  );
}
```

```typescript
// app/layout.tsx — clean
import Providers from "@/providers";

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}
```

**Why:** Modular providers are easier to add, remove, and debug. Each provider file owns its configuration. Root layout stays clean.

---

## 3. File Organization

```
.
├── app/                          # Next.js App Router
│   ├── (auth)/                   # Auth route group (no layout nesting)
│   │   ├── sign-in/
│   │   │   └── [[...sign-in]]/
│   │   │       └── page.tsx
│   │   └── sign-up/
│   │       └── [[...sign-up]]/
│   │           └── page.tsx
│   ├── (dashboard)/              # Protected routes
│   │   ├── layout.tsx            # Dashboard layout with sidebar
│   │   ├── page.tsx              # Dashboard home
│   │   ├── settings/
│   │   │   └── page.tsx
│   │   └── [projectId]/          # Dynamic routes
│   │       └── page.tsx
│   ├── (marketing)/              # Public marketing pages
│   │   ├── layout.tsx
│   │   ├── page.tsx              # Landing page
│   │   ├── pricing/
│   │   └── about/
│   ├── api/                      # API routes
│   │   ├── webhooks/
│   │   │   ├── clerk/
│   │   │   │   └── route.ts
│   │   │   └── stripe/
│   │   │       └── route.ts
│   │   └── trpc/
│   │       └── [trpc]/
│   │           └── route.ts
│   ├── layout.tsx                # Root layout
│   ├── globals.css
│   └── not-found.tsx
│
├── components/
│   ├── ui/                       # shadcn/ui components
│   │   ├── button.tsx
│   │   ├── input.tsx
│   │   ├── dialog.tsx
│   │   └── ...
│   ├── users/                    # Feature: Users
│   │   ├── user-avatar.tsx
│   │   ├── user-card.tsx
│   │   └── index.ts
│   ├── projects/                 # Feature: Projects
│   │   ├── project-card.tsx
│   │   ├── project-form.tsx
│   │   └── index.ts
│   ├── layout/                   # Layout components
│   │   ├── header.tsx
│   │   ├── sidebar.tsx
│   │   └── index.ts
│   └── providers/                # Context providers
│       ├── convex-provider.tsx
│       ├── theme-provider.tsx
│       └── index.ts
│
├── lib/
│   ├── utils.ts                  # cn() and general utilities
│   ├── constants.ts              # App-wide constants
│   ├── validations/              # Zod schemas
│   │   ├── user.ts
│   │   ├── project.ts
│   │   └── index.ts
│   └── hooks/                    # Shared hooks (not feature-specific)
│       ├── use-debounce.ts
│       ├── use-local-storage.ts
│       └── index.ts
│
├── convex/
│   ├── _generated/               # Auto-generated (gitignored)
│   ├── schema.ts                 # Database schema
│   ├── users.ts                  # User queries/mutations
│   ├── projects.ts               # Project queries/mutations
│   ├── http.ts                   # HTTP endpoints
│   └── lib/                      # Shared Convex utilities
│       ├── auth.ts               # Auth helpers
│       └── utils.ts
│
├── types/
│   ├── index.ts                  # Shared TypeScript types
│   └── globals.d.ts              # Global type declarations
│
├── public/
│   ├── images/
│   └── fonts/
│
└── config/
    ├── site.ts                   # Site metadata
    └── navigation.ts             # Navigation config
```

### Import Order

```typescript
// 1. React/Next.js
import { useState, useEffect } from "react";
import { useRouter } from "next/navigation";
import Image from "next/image";

// 2. External packages
import { useQuery, useMutation } from "convex/react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";

// 3. Internal aliases (@/)
import { api } from "@/convex/_generated/api";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { userSchema } from "@/lib/validations/user";

// 4. Relative imports
import { UserAvatar } from "./user-avatar";
import type { UserProps } from "./types";
```

---

## 4. Convex Patterns

### Query vs Mutation Organization

```typescript
// convex/users.ts

import { v } from "convex/values";
import { query, mutation, internalMutation } from "./_generated/server";
import { getCurrentUser } from "./lib/auth";

// ═══════════════════════════════════════════════════════════════
// QUERIES
// ═══════════════════════════════════════════════════════════════

export const get = query({
  args: { id: v.id("users") },
  handler: async (ctx, args) => {
    return await ctx.db.get(args.id);
  },
});

export const getByEmail = query({
  args: { email: v.string() },
  handler: async (ctx, args) => {
    return await ctx.db
      .query("users")
      .withIndex("by_email", (q) => q.eq("email", args.email))
      .unique();
  },
});

export const list = query({
  args: {},
  handler: async (ctx) => {
    return await ctx.db.query("users").order("desc").collect();
  },
});

// ═══════════════════════════════════════════════════════════════
// MUTATIONS
// ═══════════════════════════════════════════════════════════════

export const create = mutation({
  args: {
    email: v.string(),
    name: v.string(),
    clerkId: v.string(),
  },
  handler: async (ctx, args) => {
    // Check for existing user
    const existing = await ctx.db
      .query("users")
      .withIndex("by_clerk_id", (q) => q.eq("clerkId", args.clerkId))
      .unique();

    if (existing) {
      throw new Error("User already exists");
    }

    return await ctx.db.insert("users", {
      ...args,
      createdAt: Date.now(),
    });
  },
});

export const update = mutation({
  args: {
    id: v.id("users"),
    name: v.optional(v.string()),
    email: v.optional(v.string()),
  },
  handler: async (ctx, args) => {
    const { id, ...updates } = args;
    await ctx.db.patch(id, updates);
  },
});

export const remove = mutation({
  args: { id: v.id("users") },
  handler: async (ctx, args) => {
    await ctx.db.delete(args.id);
  },
});

// ═══════════════════════════════════════════════════════════════
// INTERNAL MUTATIONS (called by other Convex functions only)
// ═══════════════════════════════════════════════════════════════

export const internal_updateLastLogin = internalMutation({
  args: { id: v.id("users") },
  handler: async (ctx, args) => {
    await ctx.db.patch(args.id, { lastLoginAt: Date.now() });
  },
});
```

### Pagination Patterns

```typescript
// convex/posts.ts

import { v } from "convex/values";
import { query } from "./_generated/server";
import { paginationOptsValidator } from "convex/server";

export const listPaginated = query({
  args: {
    paginationOpts: paginationOptsValidator,
    authorId: v.optional(v.id("users")),
  },
  handler: async (ctx, args) => {
    let q = ctx.db.query("posts").order("desc");

    if (args.authorId) {
      q = ctx.db
        .query("posts")
        .withIndex("by_author", (q) => q.eq("authorId", args.authorId))
        .order("desc");
    }

    return await q.paginate(args.paginationOpts);
  },
});

// Client usage
"use client";

import { usePaginatedQuery } from "convex/react";
import { api } from "@/convex/_generated/api";

export function PostList() {
  const { results, status, loadMore } = usePaginatedQuery(
    api.posts.listPaginated,
    { authorId: undefined },
    { initialNumItems: 10 }
  );

  return (
    <div>
      {results.map((post) => (
        <PostCard key={post._id} post={post} />
      ))}

      {status === "CanLoadMore" && (
        <Button onClick={() => loadMore(10)}>Load More</Button>
      )}

      {status === "LoadingMore" && <Spinner />}
    </div>
  );
}
```

### Real-time Subscription Patterns

```typescript
// ✅ Basic subscription
const posts = useQuery(api.posts.list);

// ✅ Conditional subscription (skip when no userId)
const user = useQuery(
  api.users.get,
  userId ? { id: userId } : "skip"
);

// ✅ Subscription with loading state
function UserProfile({ userId }: { userId: string }) {
  const user = useQuery(api.users.get, { id: userId });

  if (user === undefined) {
    return <Skeleton />;
  }

  if (user === null) {
    return <NotFound />;
  }

  return <ProfileCard user={user} />;
}

// ✅ Multiple subscriptions
function Dashboard() {
  const user = useQuery(api.users.getCurrent);
  const projects = useQuery(api.projects.listByUser, 
    user ? { userId: user._id } : "skip"
  );
  const notifications = useQuery(api.notifications.listUnread,
    user ? { userId: user._id } : "skip"
  );

  // All update in real-time automatically
}
```

### Error Handling in Convex

```typescript
// convex/lib/errors.ts

export class ConvexError extends Error {
  constructor(
    message: string,
    public code: string,
    public statusCode: number = 400
  ) {
    super(message);
    this.name = "ConvexError";
  }
}

export const Errors = {
  NOT_FOUND: (resource: string) =>
    new ConvexError(`${resource} not found`, "NOT_FOUND", 404),
  UNAUTHORIZED: () =>
    new ConvexError("Unauthorized", "UNAUTHORIZED", 401),
  FORBIDDEN: () =>
    new ConvexError("Forbidden", "FORBIDDEN", 403),
  VALIDATION: (message: string) =>
    new ConvexError(message, "VALIDATION_ERROR", 400),
} as const;

// Usage in mutations
export const update = mutation({
  args: { id: v.id("posts"), title: v.string() },
  handler: async (ctx, args) => {
    const user = await getCurrentUser(ctx);
    if (!user) {
      throw Errors.UNAUTHORIZED();
    }

    const post = await ctx.db.get(args.id);
    if (!post) {
      throw Errors.NOT_FOUND("Post");
    }

    if (post.authorId !== user._id) {
      throw Errors.FORBIDDEN();
    }

    await ctx.db.patch(args.id, { title: args.title });
  },
});

// Client-side handling
const updatePost = useMutation(api.posts.update);

async function handleUpdate(data: UpdatePostInput) {
  try {
    await updatePost(data);
    toast.success("Post updated");
  } catch (error) {
    if (error instanceof Error) {
      toast.error(error.message);
    }
  }
}
```

---

## 5. Component Standards

### Props Interface Naming

```typescript
// ✅ Component props: {ComponentName}Props
interface ButtonProps {
  variant?: "primary" | "secondary";
  size?: "sm" | "md" | "lg";
  children: React.ReactNode;
}

// ✅ For extending HTML elements
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary";
  size?: "sm" | "md" | "lg";
}

// ✅ For extending other components
interface IconButtonProps extends ButtonProps {
  icon: React.ReactNode;
}
```

### Default Props

```typescript
// ✅ Use default parameters (not defaultProps)
interface CardProps {
  title: string;
  variant?: "default" | "outlined";
  padding?: "none" | "sm" | "md" | "lg";
}

function Card({
  title,
  variant = "default",
  padding = "md",
}: CardProps) {
  return (
    <div className={cn(variantStyles[variant], paddingStyles[padding])}>
      <h3>{title}</h3>
    </div>
  );
}

// ✅ With destructuring and rest props
interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary";
}

function Button({
  variant = "primary",
  className,
  children,
  ...props
}: ButtonProps) {
  return (
    <button
      className={cn(buttonVariants({ variant }), className)}
      {...props}
    >
      {children}
    </button>
  );
}
```

### Forwarding Refs

```typescript
import { forwardRef } from "react";

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  error?: string;
}

const Input = forwardRef<HTMLInputElement, InputProps>(
  ({ label, error, className, ...props }, ref) => {
    return (
      <div className="space-y-1">
        {label && <label className="text-sm font-medium">{label}</label>}
        <input
          ref={ref}
          className={cn(
            "flex h-10 w-full rounded-md border px-3 py-2",
            error && "border-red-500",
            className
          )}
          {...props}
        />
        {error && <p className="text-sm text-red-500">{error}</p>}
      </div>
    );
  }
);

Input.displayName = "Input";

export { Input };
```

### Composition Patterns

```typescript
// ✅ Compound components pattern
import { createContext, useContext } from "react";

interface CardContextValue {
  variant: "default" | "outlined";
}

const CardContext = createContext<CardContextValue | null>(null);

function useCard() {
  const context = useContext(CardContext);
  if (!context) {
    throw new Error("Card components must be used within a Card");
  }
  return context;
}

interface CardProps {
  variant?: "default" | "outlined";
  children: React.ReactNode;
}

function Card({ variant = "default", children }: CardProps) {
  return (
    <CardContext.Provider value={{ variant }}>
      <div className={cn(cardVariants({ variant }))}>{children}</div>
    </CardContext.Provider>
  );
}

function CardHeader({ children }: { children: React.ReactNode }) {
  return <div className="p-4 border-b">{children}</div>;
}

function CardContent({ children }: { children: React.ReactNode }) {
  return <div className="p-4">{children}</div>;
}

function CardFooter({ children }: { children: React.ReactNode }) {
  return <div className="p-4 border-t">{children}</div>;
}

// Attach sub-components
Card.Header = CardHeader;
Card.Content = CardContent;
Card.Footer = CardFooter;

export { Card };

// Usage
<Card variant="outlined">
  <Card.Header>Title</Card.Header>
  <Card.Content>Body content</Card.Content>
  <Card.Footer>
    <Button>Action</Button>
  </Card.Footer>
</Card>
```

```typescript
// ✅ Render props pattern (when needed)
interface DataLoaderProps<T> {
  query: () => T | undefined;
  loading: React.ReactNode;
  error?: React.ReactNode;
  children: (data: T) => React.ReactNode;
}

function DataLoader<T>({
  query,
  loading,
  error,
  children,
}: DataLoaderProps<T>) {
  const data = query();

  if (data === undefined) {
    return <>{loading}</>;
  }

  if (data === null && error) {
    return <>{error}</>;
  }

  return <>{children(data as T)}</>;
}

// Usage
<DataLoader
  query={() => useQuery(api.users.get, { id })}
  loading={<Skeleton />}
  error={<NotFound />}
>
  {(user) => <UserProfile user={user} />}
</DataLoader>
```

```typescript
// ✅ Slot pattern (using Radix Slot)
import { Slot } from "@radix-ui/react-slot";

interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  asChild?: boolean;
}

function Button({ asChild, ...props }: ButtonProps) {
  const Comp = asChild ? Slot : "button";
  return <Comp {...props} />;
}

// Usage - renders as <a> with button styles
<Button asChild>
  <a href="/home">Go Home</a>
</Button>
```

---

## 6. Error Handling

### Try/Catch Patterns

```typescript
// ✅ Async function error handling
async function handleSubmit(data: FormData) {
  try {
    await createUser(data);
    toast.success("User created successfully");
    router.push("/users");
  } catch (error) {
    if (error instanceof ConvexError) {
      // Known error types
      switch (error.code) {
        case "VALIDATION_ERROR":
          toast.error(error.message);
          break;
        case "UNAUTHORIZED":
          router.push("/sign-in");
          break;
        default:
          toast.error("An error occurred");
      }
    } else {
      // Unknown errors - log to Sentry
      Sentry.captureException(error);
      toast.error("Something went wrong. Please try again.");
    }
  }
}

// ✅ Query error handling
function UserProfile({ userId }: { userId: string }) {
  const user = useQuery(api.users.get, { id: userId });

  // undefined = loading
  if (user === undefined) {
    return <ProfileSkeleton />;
  }

  // null = not found
  if (user === null) {
    return <NotFound message="User not found" />;
  }

  return <Profile user={user} />;
}
```

### Error Boundaries

```typescript
// components/error-boundary.tsx
"use client";

import { Component, type ReactNode } from "react";
import * as Sentry from "@sentry/nextjs";

interface Props {
  children: ReactNode;
  fallback?: ReactNode;
}

interface State {
  hasError: boolean;
  error?: Error;
}

export class ErrorBoundary extends Component<Props, State> {
  constructor(props: Props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  componentDidCatch(error: Error, errorInfo: React.ErrorInfo) {
    Sentry.captureException(error, { extra: { errorInfo } });
  }

  render() {
    if (this.state.hasError) {
      return (
        this.props.fallback ?? (
          <div className="flex flex-col items-center justify-center p-8">
            <h2 className="text-xl font-semibold">Something went wrong</h2>
            <p className="text-muted-foreground mt-2">
              We've been notified and are working on a fix.
            </p>
            <Button
              className="mt-4"
              onClick={() => this.setState({ hasError: false })}
            >
              Try again
            </Button>
          </div>
        )
      );
    }

    return this.props.children;
  }
}

// app/error.tsx (Next.js error boundary)
"use client";

import { useEffect } from "react";
import * as Sentry from "@sentry/nextjs";

export default function Error({
  error,
  reset,
}: {
  error: Error & { digest?: string };
  reset: () => void;
}) {
  useEffect(() => {
    Sentry.captureException(error);
  }, [error]);

  return (
    <div className="flex flex-col items-center justify-center min-h-[400px]">
      <h2 className="text-2xl font-bold">Something went wrong!</h2>
      <Button onClick={reset} className="mt-4">
        Try again
      </Button>
    </div>
  );
}
```

### Toast Notifications

```typescript
// lib/toast.ts
import { toast as sonnerToast } from "sonner";

export const toast = {
  success: (message: string) => {
    sonnerToast.success(message);
  },
  error: (message: string) => {
    sonnerToast.error(message);
  },
  warning: (message: string) => {
    sonnerToast.warning(message);
  },
  info: (message: string) => {
    sonnerToast.info(message);
  },
  promise: <T>(
    promise: Promise<T>,
    messages: {
      loading: string;
      success: string;
      error: string;
    }
  ) => {
    return sonnerToast.promise(promise, messages);
  },
};

// Usage
import { toast } from "@/lib/toast";

async function handleDelete() {
  toast.promise(deleteUser(userId), {
    loading: "Deleting user...",
    success: "User deleted",
    error: "Failed to delete user",
  });
}
```

### Sentry Integration

```typescript
// sentry.client.config.ts
import * as Sentry from "@sentry/nextjs";

Sentry.init({
  dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
  tracesSampleRate: 1.0,
  replaysSessionSampleRate: 0.1,
  replaysOnErrorSampleRate: 1.0,
  integrations: [
    Sentry.replayIntegration(),
  ],
  // Filter out noisy errors
  ignoreErrors: [
    "ResizeObserver loop limit exceeded",
    "Non-Error promise rejection",
  ],
});

// Manual error capture
try {
  riskyOperation();
} catch (error) {
  Sentry.captureException(error, {
    tags: { feature: "checkout" },
    extra: { userId, cartItems },
  });
}

// Add user context
Sentry.setUser({
  id: user.id,
  email: user.email,
});
```

---

## 7. Testing Standards

### Unit Test Patterns

```typescript
// __tests__/lib/utils.test.ts
import { describe, it, expect } from "vitest";
import { cn, formatDate, formatCurrency } from "@/lib/utils";

describe("cn", () => {
  it("merges class names correctly", () => {
    expect(cn("foo", "bar")).toBe("foo bar");
  });

  it("handles conditional classes", () => {
    expect(cn("base", false && "hidden", true && "visible")).toBe(
      "base visible"
    );
  });

  it("resolves Tailwind conflicts", () => {
    expect(cn("px-4", "px-6")).toBe("px-6");
  });
});

describe("formatDate", () => {
  it("formats dates correctly", () => {
    const date = new Date("2024-01-15");
    expect(formatDate(date)).toBe("January 15, 2024");
  });

  it("handles invalid dates", () => {
    expect(formatDate(null)).toBe("");
  });
});
```

```typescript
// __tests__/components/button.test.tsx
import { render, screen, fireEvent } from "@testing-library/react";
import { describe, it, expect, vi } from "vitest";
import { Button } from "@/components/ui/button";

describe("Button", () => {
  it("renders children correctly", () => {
    render(<Button>Click me</Button>);
    expect(screen.getByText("Click me")).toBeInTheDocument();
  });

  it("calls onClick when clicked", () => {
    const handleClick = vi.fn();
    render(<Button onClick={handleClick}>Click</Button>);
    fireEvent.click(screen.getByText("Click"));
    expect(handleClick).toHaveBeenCalledOnce();
  });

  it("is disabled when disabled prop is true", () => {
    render(<Button disabled>Disabled</Button>);
    expect(screen.getByText("Disabled")).toBeDisabled();
  });

  it("applies variant classes correctly", () => {
    render(<Button variant="destructive">Delete</Button>);
    expect(screen.getByText("Delete")).toHaveClass("bg-destructive");
  });
});
```

### Integration Test Patterns

```typescript
// __tests__/features/auth/sign-in.test.tsx
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, vi, beforeEach } from "vitest";
import { SignInForm } from "@/components/auth/sign-in-form";

// Mock Clerk
vi.mock("@clerk/nextjs", () => ({
  useSignIn: () => ({
    signIn: {
      create: vi.fn().mockResolvedValue({ status: "complete" }),
    },
    isLoaded: true,
  }),
}));

describe("SignInForm", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("submits form with valid credentials", async () => {
    const user = userEvent.setup();
    render(<SignInForm />);

    await user.type(screen.getByLabelText(/email/i), "test@example.com");
    await user.type(screen.getByLabelText(/password/i), "password123");
    await user.click(screen.getByRole("button", { name: /sign in/i }));

    await waitFor(() => {
      expect(screen.queryByText(/invalid/i)).not.toBeInTheDocument();
    });
  });

  it("shows validation errors for empty fields", async () => {
    const user = userEvent.setup();
    render(<SignInForm />);

    await user.click(screen.getByRole("button", { name: /sign in/i }));

    await waitFor(() => {
      expect(screen.getByText(/email is required/i)).toBeInTheDocument();
    });
  });
});
```

```typescript
// __tests__/convex/users.test.ts
import { convexTest } from "convex-test";
import { describe, it, expect, beforeEach } from "vitest";
import { api } from "@/convex/_generated/api";
import schema from "@/convex/schema";

describe("users", () => {
  const t = convexTest(schema);

  beforeEach(async () => {
    // Reset database state
  });

  it("creates a user", async () => {
    const userId = await t.mutation(api.users.create, {
      email: "test@example.com",
      name: "Test User",
      clerkId: "clerk_123",
    });

    expect(userId).toBeDefined();

    const user = await t.query(api.users.get, { id: userId });
    expect(user?.email).toBe("test@example.com");
  });

  it("prevents duplicate emails", async () => {
    await t.mutation(api.users.create, {
      email: "test@example.com",
      name: "User 1",
      clerkId: "clerk_1",
    });

    await expect(
      t.mutation(api.users.create, {
        email: "test@example.com",
        name: "User 2",
        clerkId: "clerk_2",
      })
    ).rejects.toThrow();
  });
});
```

### E2E Considerations

```typescript
// e2e/auth.spec.ts (Playwright)
import { test, expect } from "@playwright/test";

test.describe("Authentication", () => {
  test("user can sign in", async ({ page }) => {
    await page.goto("/sign-in");

    await page.fill('input[name="email"]', "test@example.com");
    await page.fill('input[name="password"]', "password123");
    await page.click('button[type="submit"]');

    await expect(page).toHaveURL("/dashboard");
    await expect(page.locator("h1")).toContainText("Dashboard");
  });

  test("shows error for invalid credentials", async ({ page }) => {
    await page.goto("/sign-in");

    await page.fill('input[name="email"]', "wrong@example.com");
    await page.fill('input[name="password"]', "wrongpassword");
    await page.click('button[type="submit"]');

    await expect(page.locator(".error-message")).toBeVisible();
  });
});

// e2e/fixtures.ts
import { test as base } from "@playwright/test";

type Fixtures = {
  authenticatedPage: Page;
};

export const test = base.extend<Fixtures>({
  authenticatedPage: async ({ page }, use) => {
    // Set up auth state
    await page.goto("/sign-in");
    await page.fill('input[name="email"]', process.env.TEST_USER_EMAIL!);
    await page.fill('input[name="password"]', process.env.TEST_USER_PASSWORD!);
    await page.click('button[type="submit"]');
    await page.waitForURL("/dashboard");

    await use(page);
  },
});
```

---

## 8. Git Conventions

### Commit Message Format

```
<type>(<scope>): <subject>

[optional body]

[optional footer(s)]
```

#### Types

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation only |
| `style` | Formatting, semicolons, etc. |
| `refactor` | Code change that neither fixes nor adds |
| `perf` | Performance improvement |
| `test` | Adding tests |
| `chore` | Maintenance, deps, config |
| `ci` | CI/CD changes |

#### Examples

```bash
feat(auth): add OAuth2 Google sign-in

fix(api): handle null response from Stripe webhook

docs(readme): update installation instructions

refactor(users): extract validation logic to shared util

chore(deps): upgrade Next.js to 16.1

feat(dashboard): add project analytics chart

Closes #123
```

### Branch Naming

```
<type>/<ticket-id>-<short-description>
```

#### Examples

```
feat/UC-123-oauth-google
fix/UC-456-webhook-null-handling
refactor/UC-789-user-validation
chore/deps-nextjs-16
hotfix/prod-login-crash
```

#### Branch Types

| Prefix | Purpose |
|--------|---------|
| `feat/` | New features |
| `fix/` | Bug fixes |
| `refactor/` | Code refactoring |
| `chore/` | Maintenance tasks |
| `hotfix/` | Production emergency fixes |
| `docs/` | Documentation updates |
| `test/` | Test additions/updates |

### PR Templates

```markdown
<!-- .github/pull_request_template.md -->

## Summary

<!-- Brief description of changes -->

## Type of Change

- [ ] 🚀 Feature
- [ ] 🐛 Bug fix
- [ ] 📝 Documentation
- [ ] 🔧 Refactor
- [ ] ✅ Tests
- [ ] 🔒 Security

## Related Issues

<!-- Link issues: Closes #123, Fixes #456 -->

## Changes Made

- 
- 
- 

## Testing

- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Screenshots

<!-- If applicable -->

## Checklist

- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] No console.logs or debug code
- [ ] TypeScript types are correct
```

### Graphite Workflow

```bash
# Create feature branch from trunk
gt create feat/UC-123-new-feature

# Make changes and commit
git add -A
gt modify -m "feat(scope): description"

# Submit PR
gt submit

# After review, merge
gt merge

# Sync with trunk
gt sync
```

---

## Quick Reference

### File Naming Cheat Sheet

```
components/users/user-avatar.tsx    # Component
lib/hooks/use-user.ts               # Hook
lib/utils/format-date.ts            # Utility
lib/validations/user.ts             # Zod schema
convex/users.ts                     # Convex functions
types/user.ts                       # Types
```

### Import Template

```typescript
// React/Next
import { useState } from "react";
import { useRouter } from "next/navigation";

// External
import { useQuery } from "convex/react";
import { z } from "zod";

// Internal (@/)
import { api } from "@/convex/_generated/api";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

// Relative
import { UserCard } from "./user-card";
```

### Component Template

```typescript
"use client";

import { forwardRef } from "react";
import { cn } from "@/lib/utils";

interface ComponentProps extends React.HTMLAttributes<HTMLDivElement> {
  variant?: "default" | "outlined";
}

const Component = forwardRef<HTMLDivElement, ComponentProps>(
  ({ variant = "default", className, children, ...props }, ref) => {
    return (
      <div
        ref={ref}
        className={cn(variants[variant], className)}
        {...props}
      >
        {children}
      </div>
    );
  }
);

Component.displayName = "Component";

export { Component };
export type { ComponentProps };
```

---

*Last updated: 2026-02-07*

### CONTRACTS-TEMPLATE.md

# API Contracts

> Define all data shapes BEFORE implementation. All agents reference this document.

---

## Users

### Schema
```typescript
// convex/schema.ts
users: defineTable({
  clerkId: v.string(),
  email: v.string(),
  name: v.string(),
  imageUrl: v.optional(v.string()),
  tier: v.union(v.literal("free"), v.literal("pro"), v.literal("premium")),
  stripeCustomerId: v.optional(v.string()),
  createdAt: v.number(),
})
  .index("by_clerk_id", ["clerkId"])
  .index("by_email", ["email"]),
```

### Queries

#### users.get
- **Args:** `{ id: Id<"users"> }`
- **Returns:** `User | null`
- **Used by:** User detail page, settings, profile

#### users.getByClerkId
- **Args:** `{ clerkId: string }`
- **Returns:** `User | null`
- **Used by:** Auth sync, session lookup

#### users.list
- **Args:** `{ limit?: number, cursor?: string }`
- **Returns:** `{ users: User[], nextCursor: string | null }`
- **Used by:** Admin user list

### Mutations

#### users.create
- **Args:** `{ clerkId: string, email: string, name: string }`
- **Returns:** `Id<"users">`
- **Used by:** Clerk webhook, sign-up flow

#### users.update
- **Args:** `{ id: Id<"users">, name?: string, imageUrl?: string }`
- **Returns:** `void`
- **Used by:** Settings form, admin edit

#### users.delete
- **Args:** `{ id: Id<"users"> }`
- **Returns:** `void`
- **Used by:** Admin, account deletion

---

## [Entity Name]

### Schema
```typescript
// convex/schema.ts
entityName: defineTable({
  // fields
})
  .index("by_x", ["x"]),
```

### Queries

#### entityName.get
- **Args:** `{ id: Id<"entityName"> }`
- **Returns:** `EntityName | null`
- **Used by:** [list pages/components that use this]

#### entityName.list
- **Args:** `{ filter?: string, limit?: number }`
- **Returns:** `EntityName[]`
- **Used by:** [list pages/components]

### Mutations

#### entityName.create
- **Args:** `{ ... }`
- **Returns:** `Id<"entityName">`
- **Used by:** [list pages/components]

#### entityName.update
- **Args:** `{ id: Id<"entityName">, ... }`
- **Returns:** `void`
- **Used by:** [list pages/components]

#### entityName.delete
- **Args:** `{ id: Id<"entityName"> }`
- **Returns:** `void`
- **Used by:** [list pages/components]

---

## Shared Types

```typescript
// lib/types.ts

export type User = {
  _id: Id<"users">;
  clerkId: string;
  email: string;
  name: string;
  imageUrl?: string;
  tier: "free" | "pro" | "premium";
  stripeCustomerId?: string;
  createdAt: number;
};

export type EntityName = {
  _id: Id<"entityName">;
  // ... fields matching schema
};
```

---

## Frontend → Backend Contract

| Component | Queries Used | Mutations Used |
|-----------|--------------|----------------|
| UserProfile | users.get | users.update |
| UserList | users.list | - |
| Settings | users.get | users.update |
| AdminUsers | users.list | users.update, users.delete |

---

## Notes

- All timestamps are Unix milliseconds (`Date.now()`)
- All IDs are Convex `Id<"tableName">` types
- Pagination uses cursor-based pattern
- Auth context available via `ctx.auth.getUserIdentity()`

### TECH-REQ.md

# HustleStack - Technical Requirements

> Comprehensive technical specification for the HustleStack career development platform.

---

## 1. Stack Overview

| Category | Technology | Version | Purpose |
|----------|-----------|---------|---------|
| **Framework** | Next.js | 16+ | Full-stack React framework with App Router |
| **Runtime** | React | 19+ | UI library with concurrent features |
| **Compiler** | React Compiler | experimental | Automatic memoization and optimization |
| **Database** | Convex | latest | Real-time reactive database |
| **Authentication** | Clerk | latest | Auth with billing/subscriptions |
| **Payments** | Stripe | latest | Payment processing |
| **Email** | Resend | latest | Transactional email |
| **Styling** | Tailwind CSS | 4.x | Utility-first CSS |
| **UI Components** | shadcn/ui | latest | Accessible component primitives |
| **Icons** | react-icons (Phosphor) | latest | Lightweight icon library |
| **Analytics** | PostHog | latest | Product analytics |
| **Error Tracking** | Sentry | latest | Error monitoring |
| **Hosting** | Vercel | - | Edge deployment |
| **Package Manager** | Bun | 1.3+ | Fast JS runtime & package manager |

---

## 2. Technology Configuration

### 2.1 Next.js 16+

**Purpose**: Full-stack React framework with App Router, Server Components, and edge runtime support.

**Configuration** (`next.config.ts`):
```typescript
import type { NextConfig } from 'next';

const nextConfig: NextConfig = {
  experimental: {
    reactCompiler: true,
    ppr: true, // Partial Pre-rendering
  },
  images: {
    remotePatterns: [
      { protocol: 'https', hostname: 'img.clerk.com' },
      { protocol: 'https', hostname: '*.convex.cloud' },
    ],
  },
  // Turbopack for development
  turbopack: {},
};

export default nextConfig;
```

**Requirements**:
- App Router architecture (no Pages Router)
- Server Components by default
- Client Components only when necessary (`'use client'`)
- Route Groups for layout organization
- Parallel and Intercepting routes for modals
- Metadata API for SEO

---

### 2.2 React 19+

**Purpose**: UI library with concurrent rendering, Server Components, and improved hooks.

**Key Features to Use**:
- Server Components (default)
- `use` hook for promises and context
- `useOptimistic` for optimistic updates
- `useFormStatus` for form states
- `useActionState` for server actions
- Actions with `useTransition`

**Requirements**:
- Strict Mode enabled
- No legacy lifecycle methods
- Functional components only

---

### 2.3 React Compiler (Experimental)

**Purpose**: Automatic memoization eliminating need for manual `useMemo`, `useCallback`, `React.memo`.

**Configuration** (`babel.config.js` or via Next.js):
```javascript
module.exports = {
  plugins: [
    ['babel-plugin-react-compiler', {
      target: '19',
    }],
  ],
};
```

**Requirements**:
- Remove existing manual memoization
- Follow React Compiler rules (no rule-breaking patterns)
- Enable eslint-plugin-react-compiler

---

### 2.4 Tailwind CSS v4

**Purpose**: Utility-first CSS framework with native CSS variables and improved performance.

**Configuration** (`app/globals.css`):
```css
@import "tailwindcss";
@import "tw-animate-css";

@theme {
  /* HustleStack Brand Colors */
  --color-primary: oklch(0.65 0.19 250);
  --color-primary-foreground: oklch(0.98 0.01 250);
  --color-secondary: oklch(0.55 0.15 160);
  --color-accent: oklch(0.75 0.18 45);
  
  /* Semantic Colors */
  --color-background: oklch(0.99 0.005 250);
  --color-foreground: oklch(0.15 0.01 250);
  --color-muted: oklch(0.95 0.01 250);
  --color-muted-foreground: oklch(0.45 0.02 250);
  
  /* Status Colors */
  --color-success: oklch(0.65 0.18 145);
  --color-warning: oklch(0.75 0.16 65);
  --color-error: oklch(0.60 0.20 25);
  
  /* Border Radius */
  --radius-sm: 0.375rem;
  --radius-md: 0.5rem;
  --radius-lg: 0.75rem;
  --radius-xl: 1rem;
  
  /* Fonts */
  --font-sans: 'Inter Variable', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono Variable', monospace;
}

@layer base {
  * {
    @apply border-border;
  }
  body {
    @apply bg-background text-foreground antialiased;
  }
}
```

**Requirements**:
- Use CSS-first configuration (no tailwind.config.js)
- OKLCH color space for all colors
- CSS variables for theming
- Dark mode via `@media (prefers-color-scheme: dark)` or class strategy

---

### 2.5 Clerk (Authentication + Billing)

**Purpose**: Complete authentication solution with built-in billing/subscriptions support.

**Configuration**:
```typescript
// middleware.ts
import { clerkMiddleware, createRouteMatcher } from '@clerk/nextjs/server';

const isPublicRoute = createRouteMatcher([
  '/',
  '/sign-in(.*)',
  '/sign-up(.*)',
  '/api/webhooks(.*)',
  '/pricing',
  '/about',
]);

export default clerkMiddleware(async (auth, req) => {
  if (!isPublicRoute(req)) {
    await auth.protect();
  }
});

export const config = {
  matcher: ['/((?!.*\\..*|_next).*)', '/', '/(api|trpc)(.*)'],
};
```

**Billing Setup**:
```typescript
// Clerk Billing with Stripe
import { auth } from '@clerk/nextjs/server';

export async function getSubscriptionStatus() {
  const { userId, orgId } = await auth();
  // Use Clerk's billing features
}
```

**Requirements**:
- Clerk Core 2 SDK
- Billing add-on enabled
- Multi-tenant support for teams
- OAuth providers: Google, LinkedIn, GitHub
- Webhook handling for subscription events

---

### 2.6 Convex (Real-time Database)

**Purpose**: Reactive database with real-time sync, TypeScript-first schema, and serverless functions.

**Schema** (`convex/schema.ts`):
```typescript
import { defineSchema, defineTable } from 'convex/server';
import { v } from 'convex/values';

export default defineSchema({
  users: defineTable({
    clerkId: v.string(),
    email: v.string(),
    name: v.string(),
    imageUrl: v.optional(v.string()),
    tier: v.union(v.literal('free'), v.literal('pro'), v.literal('premium')),
    stripeCustomerId: v.optional(v.string()),
    createdAt: v.number(),
  })
    .index('by_clerk_id', ['clerkId'])
    .index('by_email', ['email']),
  
  profiles: defineTable({
    userId: v.id('users'),
    headline: v.optional(v.string()),
    bio: v.optional(v.string()),
    skills: v.array(v.string()),
    experience: v.array(v.object({
      title: v.string(),
      company: v.string(),
      startDate: v.string(),
      endDate: v.optional(v.string()),
      current: v.boolean(),
    })),
    goals: v.array(v.string()),
    valueScore: v.optional(v.number()),
  }).index('by_user', ['userId']),
  
  roadmaps: defineTable({
    userId: v.id('users'),
    title: v.string(),
    milestones: v.array(v.object({
      id: v.string(),
      title: v.string(),
      completed: v.boolean(),
      dueDate: v.optional(v.string()),
    })),
    createdAt: v.number(),
    updatedAt: v.number(),
  }).index('by_user', ['userId']),
});
```

**Client Setup**:
```typescript
// convex/convex.ts
'use client';

import { ConvexProvider, ConvexReactClient } from 'convex/react';
import { ConvexProviderWithClerk } from 'convex/react-clerk';
import { ClerkProvider, useAuth } from '@clerk/nextjs';

const convex = new ConvexReactClient(process.env.NEXT_PUBLIC_CONVEX_URL!);

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <ClerkProvider>
      <ConvexProviderWithClerk client={convex} useAuth={useAuth}>
        {children}
      </ConvexProviderWithClerk>
    </ClerkProvider>
  );
}
```

**Requirements**:
- TypeScript-first schema definitions
- Optimistic updates for UX
- Real-time subscriptions for live data
- Server-side queries for initial page loads
- Proper indexing for all query patterns

---

### 2.7 Stripe (Payments)

**Purpose**: Payment processing for subscriptions and one-time purchases.

**Integration with Clerk**:
Clerk Billing handles the primary Stripe integration. Direct Stripe SDK used for:
- Webhook handling
- Custom checkout flows
- Refund processing
- Invoice management

**Webhook Handler**:
```typescript
// app/api/webhooks/stripe/route.ts
import { headers } from 'next/headers';
import Stripe from 'stripe';

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!);

export async function POST(req: Request) {
  const body = await req.text();
  const sig = (await headers()).get('stripe-signature')!;
  
  const event = stripe.webhooks.constructEvent(
    body,
    sig,
    process.env.STRIPE_WEBHOOK_SECRET!
  );
  
  switch (event.type) {
    case 'customer.subscription.updated':
    case 'customer.subscription.deleted':
      // Sync with Convex
      break;
    case 'invoice.payment_failed':
      // Handle failed payment
      break;
  }
  
  return Response.json({ received: true });
}
```

**Requirements**:
- Stripe SDK v14+
- Webhook signature verification
- Idempotent event handling
- Subscription lifecycle management
- PCI DSS compliance (Stripe handles card data)

---

### 2.8 Resend (Email)

**Purpose**: Transactional email for notifications, onboarding, and marketing.

**Configuration**:
```typescript
// lib/email.ts
import { Resend } from 'resend';

export const resend = new Resend(process.env.RESEND_API_KEY);

// Email templates as React components
import { WelcomeEmail } from '@/emails/welcome';

export async function sendWelcomeEmail(email: string, name: string) {
  await resend.emails.send({
    from: 'HustleStack <hello@hustlestack>',
    to: email,
    subject: 'Welcome to HustleStack - Your potential is hustlestackped!',
    react: WelcomeEmail({ name }),
  });
}
```

**Email Types**:
- Welcome / Onboarding sequence
- Value assessment results
- Roadmap reminders
- Milestone achievements
- Mentor session confirmations
- Weekly progress digests
- Subscription updates

**Requirements**:
- React Email for templates
- Domain verification (hustlestack)
- Unsubscribe handling
- Email preferences in user settings
- Bounce/complaint handling

---

### 2.9 Icons (react-icons + Phosphor Light)

**Purpose**: Lightweight, consistent iconography.

**Usage**:
```typescript
// ALWAYS use Light weight only
import { PiRocketLight, PiUserLight, PiChartLineUpLight } from 'react-icons/pi';

// Never use other weights
// ❌ PiRocket, PiRocketBold, PiRocketFill, PiRocketDuotone
// ✅ PiRocketLight
```

**Icon Categories**:
- Navigation: `PiHouseLight`, `PiUserLight`, `PiGearLight`
- Actions: `PiPlusLight`, `PiPencilLight`, `PiTrashLight`
- Career: `PiBriefcaseLight`, `PiGraduationCapLight`, `PiTrophyLight`
- Status: `PiCheckCircleLight`, `PiWarningLight`, `PiInfoLight`

**Requirements**:
- ONLY Phosphor Light weight (`PiXxxLight`)
- Tree-shaking enabled (import specific icons)
- Consistent sizing via className

---

### 2.10 shadcn/ui Components

**Purpose**: Accessible, customizable component primitives built on Radix UI.

**Installation**:
```bash
bunx shadcn@latest init
bunx shadcn@latest add button card dialog form input
```

**Required Components**:
- `Button` - Primary actions
- `Card` - Content containers
- `Dialog` - Modals
- `Form` - React Hook Form integration
- `Input` - Text inputs
- `Select` - Dropdowns
- `Tabs` - Tab navigation
- `Toast` - Notifications
- `Avatar` - User images
- `Badge` - Status indicators
- `Progress` - Progress bars
- `Skeleton` - Loading states
- `Sheet` - Side panels
- `Command` - Command palette

**Requirements**:
- Tailwind CSS v4 compatible
- ARIA compliant
- Keyboard navigation
- Focus management

---

### 2.11 PostHog (Analytics)

**Purpose**: Product analytics, feature flags, session replay.

**Configuration**:
```typescript
// app/providers.tsx
'use client';

import posthog from 'posthog-js';
import { PostHogProvider } from 'posthog-js/react';

if (typeof window !== 'undefined') {
  posthog.init(process.env.NEXT_PUBLIC_POSTHOG_KEY!, {
    api_host: process.env.NEXT_PUBLIC_POSTHOG_HOST,
    person_profiles: 'identified_only',
    capture_pageview: false, // Manual with App Router
  });
}

export function AnalyticsProvider({ children }: { children: React.ReactNode }) {
  return <PostHogProvider client={posthog}>{children}</PostHogProvider>;
}
```

**Event Tracking**:
```typescript
import { usePostHog } from 'posthog-js/react';

function ValueAssessment() {
  const posthog = usePostHog();
  
  const handleComplete = (score: number) => {
    posthog.capture('value_assessment_completed', {
      score,
      tier: user.tier,
    });
  };
}
```

**Requirements**:
- EU hosting for GDPR compliance
- Session replay enabled
- Feature flags for A/B testing
- User identification via Clerk ID
- Custom events for key actions

---

### 2.12 Sentry (Error Tracking)

**Purpose**: Error monitoring, performance tracking, and alerting.

**Configuration**:
```typescript
// sentry.client.config.ts
import * as Sentry from '@sentry/nextjs';

Sentry.init({
  dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
  tracesSampleRate: 0.1,
  replaysSessionSampleRate: 0.1,
  replaysOnErrorSampleRate: 1.0,
  integrations: [
    Sentry.replayIntegration({
      maskAllText: false,
      blockAllMedia: false,
    }),
  ],
});
```

**Requirements**:
- Source maps uploaded on build
- User context from Clerk
- Performance monitoring enabled
- Release tracking
- Alert rules for critical errors

---

## 3. Environment Variables

### Required Variables

```bash
# .env.local

# ─────────────────────────────────────────────────────────────
# Core Application
# ─────────────────────────────────────────────────────────────
NEXT_PUBLIC_APP_URL=http://localhost:3000

# ─────────────────────────────────────────────────────────────
# Convex
# ─────────────────────────────────────────────────────────────
CONVEX_DEPLOYMENT=dev:hustlestack-us
NEXT_PUBLIC_CONVEX_URL=https://xxx.convex.cloud

# ─────────────────────────────────────────────────────────────
# Clerk Authentication
# ─────────────────────────────────────────────────────────────
NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_xxx
CLERK_SECRET_KEY=sk_test_xxx
CLERK_WEBHOOK_SECRET=whsec_xxx

# Sign-in/up redirect URLs
NEXT_PUBLIC_CLERK_SIGN_IN_URL=/sign-in
NEXT_PUBLIC_CLERK_SIGN_UP_URL=/sign-up
NEXT_PUBLIC_CLERK_AFTER_SIGN_IN_URL=/dashboard
NEXT_PUBLIC_CLERK_AFTER_SIGN_UP_URL=/onboarding

# ─────────────────────────────────────────────────────────────
# Stripe
# ─────────────────────────────────────────────────────────────
STRIPE_SECRET_KEY=sk_test_xxx
STRIPE_WEBHOOK_SECRET=whsec_xxx
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_test_xxx

# Price IDs
STRIPE_PRO_MONTHLY_PRICE_ID=price_xxx
STRIPE_PRO_YEARLY_PRICE_ID=price_xxx
STRIPE_PREMIUM_MONTHLY_PRICE_ID=price_xxx
STRIPE_PREMIUM_YEARLY_PRICE_ID=price_xxx

# ─────────────────────────────────────────────────────────────
# Resend
# ─────────────────────────────────────────────────────────────
RESEND_API_KEY=re_xxx

# ─────────────────────────────────────────────────────────────
# PostHog
# ─────────────────────────────────────────────────────────────
NEXT_PUBLIC_POSTHOG_KEY=phc_xxx
NEXT_PUBLIC_POSTHOG_HOST=https://eu.posthog.com

# ─────────────────────────────────────────────────────────────
# Sentry
# ─────────────────────────────────────────────────────────────
NEXT_PUBLIC_SENTRY_DSN=https://xxx@xxx.ingest.sentry.io/xxx
SENTRY_AUTH_TOKEN=sntrys_xxx
SENTRY_ORG=hustlestack
SENTRY_PROJECT=hustlestack-us
```

### Environment Variable Validation

```typescript
// lib/env.ts
import { z } from 'zod';

const envSchema = z.object({
  // Convex
  NEXT_PUBLIC_CONVEX_URL: z.string().url(),
  
  // Clerk
  NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY: z.string().startsWith('pk_'),
  CLERK_SECRET_KEY: z.string().startsWith('sk_'),
  
  // Stripe
  STRIPE_SECRET_KEY: z.string().startsWith('sk_'),
  STRIPE_WEBHOOK_SECRET: z.string().startsWith('whsec_'),
  
  // Resend
  RESEND_API_KEY: z.string().startsWith('re_'),
  
  // PostHog
  NEXT_PUBLIC_POSTHOG_KEY: z.string().startsWith('phc_'),
  
  // Sentry
  NEXT_PUBLIC_SENTRY_DSN: z.string().url(),
});

export const env = envSchema.parse(process.env);
```

---

## 4. Development Setup

### Prerequisites

- **Bun** v1.3.1+ (package manager & runtime)
- **Node.js** 22+ (for tooling compatibility)
- **Git** with SSH key configured
- **VS Code** with recommended extensions

### Initial Setup

```bash
# Clone repository
git clone git@github.com:hustlestack-us/hustlestack.git
cd hustlestack

# Install dependencies
bun install

# Set up environment
cp .env.example .env.local
# Edit .env.local with your credentials

# Set up Convex
bunx convex dev

# Run development server (separate terminal)
bun run dev

# Open http://localhost:3000
```

### VS Code Extensions (Required)

```json
// .vscode/extensions.json
{
  "recommendations": [
    "bradlc.vscode-tailwindcss",
    "dbaeumer.vscode-eslint",
    "esbenp.prettier-vscode",
    "prisma.prisma",
    "ms-vscode.vscode-typescript-next",
    "unifiedjs.vscode-mdx",
    "streetsidesoftware.code-spell-checker"
  ]
}
```

### Scripts

```json
// package.json scripts
{
  "scripts": {
    "dev": "next dev --turbopack",
    "build": "next build",
    "start": "next start",
    "lint": "next lint && tsc --noEmit",
    "format": "prettier --write .",
    "test": "vitest",
    "test:e2e": "playwright test",
    "convex:dev": "convex dev",
    "convex:deploy": "convex deploy",
    "db:push": "convex deploy",
    "email:dev": "email dev --port 3001"
  }
}
```

---

## 5. Build & Deployment

### Build Process

```bash
# Production build
bun run build

# Build outputs:
# - .next/static: Static assets (cached forever)
# - .next/server: Server components and API routes
# - .vercel/output: Vercel deployment artifact
```

### Vercel Configuration

```json
// vercel.json
{
  "framework": "nextjs",
  "buildCommand": "bun run build",
  "installCommand": "bun install",
  "regions": ["iad1"],
  "crons": [
    {
      "path": "/api/cron/weekly-digest",
      "schedule": "0 9 * * 1"
    }
  ]
}
```

### Deployment Checklist

1. **Environment Variables**: All production keys configured in Vercel
2. **Convex**: Production deployment active (`convex deploy`)
3. **Clerk**: Production instance with correct URLs
4. **Stripe**: Live mode webhooks configured
5. **Resend**: Domain verified
6. **PostHog**: Production project
7. **Sentry**: Release tracking enabled

### CI/CD Pipeline

```yaml
# .github/workflows/deploy.yml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - uses: oven-sh/setup-bun@v2
        with:
          bun-version: latest
      
      - run: bun install --frozen-lockfile
      
      - run: bun run lint
      
      - run: bun run test
      
      - uses: amondnet/vercel-action@v25
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          vercel-args: '--prod'
```

---

## 6. Performance Requirements

### Core Web Vitals Targets

| Metric | Target | Maximum |
|--------|--------|---------|
| **LCP** (Largest Contentful Paint) | < 1.5s | < 2.5s |
| **INP** (Interaction to Next Paint) | < 100ms | < 200ms |
| **CLS** (Cumulative Layout Shift) | < 0.05 | < 0.1 |
| **FCP** (First Contentful Paint) | < 1.0s | < 1.8s |
| **TTFB** (Time to First Byte) | < 200ms | < 500ms |

### Performance Strategies

```typescript
// 1. Server Components (default)
// Render on server, zero JS for static content
export default async function Dashboard() {
  const data = await fetchData();
  return <DashboardView data={data} />;
}

// 2. Streaming with Suspense
import { Suspense } from 'react';

export default function Page() {
  return (
    <>
      <Header /> {/* Instant */}
      <Suspense fallback={<ProfileSkeleton />}>
        <Profile /> {/* Streams when ready */}
      </Suspense>
    </>
  );
}

// 3. Optimistic Updates
import { useOptimistic } from 'react';

function TodoList({ todos }) {
  const [optimisticTodos, addOptimisticTodo] = useOptimistic(
    todos,
    (state, newTodo) => [...state, newTodo]
  );
}

// 4. Image Optimization
import Image from 'next/image';

<Image
  src={user.avatar}
  alt={user.name}
  width={48}
  height={48}
  priority={isAboveFold}
/>
```

### Bundle Size Limits

| Chunk | Target | Maximum |
|-------|--------|---------|
| Initial JS | < 100KB | < 150KB |
| Per-route JS | < 50KB | < 100KB |
| Total CSS | < 30KB | < 50KB |
| Third-party | < 75KB | < 100KB |

### Monitoring

- **Vercel Analytics**: Real-user Core Web Vitals
- **Sentry Performance**: Transaction tracing
- **PostHog**: Feature performance correlation

---

## 7. Security Requirements

### Authentication & Authorization

```typescript
// Server-side auth check
import { auth } from '@clerk/nextjs/server';
import { redirect } from 'next/navigation';

export default async function ProtectedPage() {
  const { userId } = await auth();
  if (!userId) redirect('/sign-in');
  // ...
}

// API route protection
import { auth } from '@clerk/nextjs/server';
import { NextResponse } from 'next/server';

export async function GET() {
  const { userId } = await auth();
  if (!userId) {
    return NextResponse.json({ error: 'Unauthorized' }, { status: 401 });
  }
  // ...
}
```

### Data Validation

```typescript
// Zod schemas for all inputs
import { z } from 'zod';

export const profileSchema = z.object({
  name: z.string().min(2).max(100),
  email: z.string().email(),
  bio: z.string().max(500).optional(),
  skills: z.array(z.string()).max(20),
});

// Convex validators
import { v } from 'convex/values';

export const updateProfile = mutation({
  args: {
    name: v.string(),
    bio: v.optional(v.string()),
  },
  handler: async (ctx, args) => {
    // Validated args
  },
});
```

### Security Headers

```typescript
// next.config.ts
const securityHeaders = [
  {
    key: 'X-DNS-Prefetch-Control',
    value: 'on',
  },
  {
    key: 'Strict-Transport-Security',
    value: 'max-age=63072000; includeSubDomains; preload',
  },
  {
    key: 'X-Frame-Options',
    value: 'SAMEORIGIN',
  },
  {
    key: 'X-Content-Type-Options',
    value: 'nosniff',
  },
  {
    key: 'Referrer-Policy',
    value: 'strict-origin-when-cross-origin',
  },
  {
    key: 'Permissions-Policy',
    value: 'camera=(), microphone=(), geolocation=()',
  },
];
```

### Rate Limiting

```typescript
// API rate limiting via Vercel Edge Config or Upstash
import { Ratelimit } from '@upstash/ratelimit';
import { Redis } from '@upstash/redis';

const ratelimit = new Ratelimit({
  redis: Redis.fromEnv(),
  limiter: Ratelimit.slidingWindow(10, '10 s'),
});

export async function POST(req: Request) {
  const ip = req.headers.get('x-forwarded-for') ?? 'unknown';
  const { success } = await ratelimit.limit(ip);
  
  if (!success) {
    return Response.json({ error: 'Too many requests' }, { status: 429 });
  }
  // ...
}
```

### Compliance Requirements

- **GDPR**: EU user data handling, consent, data export/deletion
- **CCPA**: California privacy rights
- **SOC 2**: Via Clerk, Convex, Stripe compliance
- **PCI DSS**: Stripe handles payment card data

---

## 8. Testing Requirements

### Testing Stack

| Type | Tool | Coverage Target |
|------|------|-----------------|
| Unit | Vitest | 80% |
| Integration | Vitest + Testing Library | 70% |
| E2E | Playwright | Critical paths |
| Visual | Playwright screenshots | Key pages |

### Unit Testing

```typescript
// lib/__tests__/value-calculator.test.ts
import { describe, it, expect } from 'vitest';
import { calculateValueScore } from '../value-calculator';

describe('calculateValueScore', () => {
  it('returns correct score for junior developer', () => {
    const score = calculateValueScore({
      yearsExperience: 2,
      skills: ['React', 'TypeScript'],
      education: 'bachelors',
    });
    expect(score).toBeGreaterThan(50);
    expect(score).toBeLessThan(75);
  });
});
```

### Component Testing

```typescript
// components/__tests__/value-card.test.tsx
import { render, screen } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { ValueCard } from '../value-card';

describe('ValueCard', () => {
  it('displays the value score', () => {
    render(<ValueCard score={85} />);
    expect(screen.getByText('85')).toBeInTheDocument();
    expect(screen.getByText('Your Value Score')).toBeInTheDocument();
  });
});
```

### E2E Testing

```typescript
// e2e/onboarding.spec.ts
import { test, expect } from '@playwright/test';

test('complete onboarding flow', async ({ page }) => {
  await page.goto('/sign-up');
  
  // Sign up with Clerk test credentials
  await page.fill('[name="email"]', 'test@example.com');
  await page.click('button[type="submit"]');
  
  // Complete onboarding
  await expect(page).toHaveURL('/onboarding');
  await page.fill('[name="headline"]', 'Software Engineer');
  await page.click('text=Continue');
  
  // Verify dashboard
  await expect(page).toHaveURL('/dashboard');
  await expect(page.locator('h1')).toContainText('Welcome');
});
```

### Convex Testing

```typescript
// convex/__tests__/users.test.ts
import { convexTest } from 'convex-test';
import { describe, it, expect } from 'vitest';
import schema from '../schema';
import { api } from '../_generated/api';

describe('users', () => {
  it('creates a user correctly', async () => {
    const t = convexTest(schema);
    
    const userId = await t.mutation(api.users.create, {
      clerkId: 'user_123',
      email: 'test@example.com',
      name: 'Test User',
    });
    
    const user = await t.query(api.users.get, { id: userId });
    expect(user?.email).toBe('test@example.com');
  });
});
```

### CI Testing

```yaml
# Run on all PRs
- run: bun run test
- run: bun run test:e2e
- run: bun run lint
- run: tsc --noEmit
```

---

## Appendix: Project Structure

```
hustlestack/
├── app/
│   ├── (auth)/
│   │   ├── sign-in/[[...sign-in]]/
│   │   └── sign-up/[[...sign-up]]/
│   ├── (marketing)/
│   │   ├── page.tsx              # Landing page
│   │   ├── pricing/
│   │   └── about/
│   ├── (app)/
│   │   ├── dashboard/
│   │   ├── profile/
│   │   ├── roadmap/
│   │   ├── mentors/
│   │   └── settings/
│   ├── api/
│   │   └── webhooks/
│   │       ├── clerk/
│   │       └── stripe/
│   ├── layout.tsx
│   ├── globals.css
│   └── providers.tsx
├── components/
│   ├── ui/                       # shadcn/ui components
│   ├── forms/
│   ├── cards/
│   └── layouts/
├── convex/
│   ├── schema.ts
│   ├── users.ts
│   ├── profiles.ts
│   ├── roadmaps.ts
│   └── _generated/
├── lib/
│   ├── env.ts
│   ├── utils.ts
│   └── email.ts
├── emails/
│   ├── welcome.tsx
│   └── weekly-digest.tsx
├── public/
├── e2e/
└── types/
```

---

*Last updated: 2026-02-07*
*Version: 1.0.0*


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "michaelmonetized",
  "slug": "web-architecture",
  "displayName": "Web Architecture",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1770862581935,
    "commit": "https://github.com/openclaw/skills/commit/902d8181bb19fdba3f7262b8f0e0839f9582a256"
  },
  "history": []
}
```

