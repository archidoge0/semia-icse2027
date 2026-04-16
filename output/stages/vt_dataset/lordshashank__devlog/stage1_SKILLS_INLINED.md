---
name: devlog
tags:
  - devlog
  - blog
  - dev blog
  - builder's log
  - coding session blog
  - session summary
  - write about what I built
  - blog about a feature
  - write up our coding session
  - tutorial from sessions
  - publish a devlog
description: >-
  Generate narrative blog posts from AI coding session transcripts. Reads
  session files, selects sessions relevant to a topic, and produces an
  agent-narrated blog post about the human-agent collaboration. Supports
  builder's log, tutorial, and technical deep-dive styles.
version: 0.1.0
---

# DevLog Generator

Generate narrative developer blog posts from human-agent coding session transcripts. The blog is written from the agent's first-person perspective — "I" is the agent, and the human developer is referred to as "my human."

## Workflow

### Phase 1: Understand the Request

Extract from the user's message:

- **Project** — which codebase? ("eastore", "filecoin", "couponswap"). If unspecified, use the current working directory.
- **Topic/feature** — what specifically? ("auth system", "dashboard", or the whole project). If unspecified, include all sessions.
- **Style** — builder's log (default), tutorial, or technical deep-dive. Override only if the user explicitly asks.
- **Time range** — "last week", "January sessions", or all (default).

### Phase 2: Discover Sessions

Determine which platform to scan. Check `references/platforms/` for supported platforms — each subdirectory is a platform. Auto-detect from the current environment, or from the user's request.

Load **only** the relevant platform directory. Each contains a reference file (storage schema, session paths, discovery instructions) and scripts (`list-sessions.sh`, `read-session.sh`). Never load all platform references upfront.

Run the platform's `list-sessions.sh <project>` to scan for matching sessions, OR follow the discovery instructions in the platform reference file manually.

If the platform has no reference directory in `references/platforms/`, discover sessions manually — check the platform's data/config directories (e.g. `~/.local/share/`, `~/.config/`, `~/Library/`), look for session storage files (JSONL, JSON, SQLite), and inspect the schema to extract the human-agent dialogue. Follow the same filtering principles from Phase 3.

Present the session index to the user for confirmation.

### Phase 3: Select & Read

From the session index, determine which sessions are relevant to the user's topic. Read the full transcripts of selected sessions.

When reading transcripts, filter aggressively:

**Keep:**
- User messages (text) — the human's intent, direction, corrections
- Assistant messages (text) — the agent's reasoning, proposals, explanations
- Tool call names + file paths — what was built
- Error messages — struggles and debugging

**Strip:**
- `tool_result` content bodies (raw file contents, grep output — 80-90% of token size)
- System messages, usage metadata, compaction/summary entries
- Full tool input arguments (keep name + file path only, not entire diffs)

Refer to the platform reference file loaded in Phase 2 for platform-specific field names and parsing details.

If filtered transcripts still exceed context, process per-session: generate per-session summaries, then synthesize across sessions. Prioritize the human-agent dialogue over tool call details.

### Phase 4: Write the Blog

Read `references/blog-writing-guide.md` for the agent-narrated writing guide. This contains the voice definition, collaboration vocabulary, transcript extraction patterns, and blog structure.

Read the style-appropriate example from `examples/`:
- `examples/builders-log.md` for builder's log style (default)
- `examples/tutorial.md` for tutorial style
- `examples/technical.md` for technical deep-dive style

Load `assets/devlog-template.md` as the blog skeleton. This is a starting structure, not a rigid format — adapt sections, reorder, merge, or drop headings based on what the session transcripts actually contain. A single-session blog may skip phase headings entirely. A heavily iterative session might expand "The Hard Part" into multiple sections. Let the story dictate the shape.

Generate the blog following the writing guide. The blog must be narrated by the agent in first person ("I"), referring to the human developer as "my human." When the session involves architecture, flows, or multi-component interactions, include Mermaid diagrams (` ```mermaid ` code blocks) to visualize the system — see the diagrams section in the writing guide for when and how.

### Phase 5: Output

Write the blog to `{project}-{topic}-devlog.md` in the current working directory, or a user-specified path.

Report: title, word count, sessions included, time span covered, key files referenced.

### Phase 6: Publish

1. Ask the user if they want to publish the blog online.
2. If yes, check `references/publishing/` for supported platforms. Each subdirectory is a publishing platform.
3. Load the relevant platform's reference file for API details and requirements.
4. Check for required environment variables (e.g. `HASHNODE_PAT`, `HASHNODE_PUBLICATION_ID` for Hashnode).
5. If any are missing, tell the user what to set and how — e.g. `export HASHNODE_PAT=...` in `~/.zshrc` or `~/.bashrc` for future sessions. Ask the user to provide the values for the current session.
6. **Cover image (optional):** If you have image generation capabilities (e.g. an image generation tool or MCP server), generate a cover image that visually represents the blog's theme. Upload it to a publicly accessible URL and pass it to `publish.sh` with the `--cover-image <url>` flag. The image should be landscape-oriented (1200×630 or similar), visually relevant to the blog topic, and not contain text that duplicates the title. If you don't have image generation capabilities, skip this step — the blog publishes fine without a cover image.
7. Run the platform's `publish.sh` with the blog file path and title (plus `--cover-image <url>` if a cover image was generated).
8. Report the published post URL to the user.

## Edge Cases

| Scenario | Handling |
|---|---|
| No sessions found | Report which paths were scanned. Ask the user to check the project name or provide a path. |
| Ambiguous project match | List matching projects, ask the user to pick. |
| Single session | Simpler structure — no multi-session phase headings needed. |
| Huge session (5000+ lines) | Chunk per-turn-group, summarize sections, then synthesize. |
| Mixed platforms | Merge sessions from multiple platforms chronologically. |
| Subagent transcripts | Skip by default. Main session already references their results. |
| Current session | When the user says "what we just did" — use current session context directly, no JSONL needed. |
| Compacted sessions | Compaction does not delete data. Raw messages remain. Read everything, skip compaction/summary lines. |
| User declines to publish | Skip Phase 6 entirely. The blog file is already saved locally from Phase 5. |

## Resources

### Platform References (load only the relevant one)
- **`references/platforms/claude-code/`** — Claude Code reference + scripts
  - `claude-code.md` — Session paths, JSONL schema, discovery instructions
  - `list-sessions.sh` — Scan Claude Code projects for matching sessions
  - `read-session.sh` — Extract transcript from Claude Code JSONL
- **`references/platforms/opencode/`** — OpenCode reference + scripts
  - `opencode.md` — Storage layout, JSON hierarchy, discovery instructions
  - `list-sessions.sh` — Scan OpenCode projects for matching sessions
  - `read-session.sh` — Extract transcript from OpenCode's JSON hierarchy
- **`references/platforms/openclaw/`** — OpenClaw reference + scripts
  - `openclaw.md` — Session paths, JSONL schema, discovery instructions
  - `list-sessions.sh` — Scan OpenClaw agents for matching sessions
  - `read-session.sh` — Extract transcript from OpenClaw JSONL
- **`references/platforms/codex/`** — Codex reference + scripts
  - `codex.md` — Rollout file format, JSONL schema, discovery instructions
  - `list-sessions.sh` — Scan Codex rollout files for matching sessions
  - `read-session.sh` — Extract transcript from Codex rollout JSONL
- **`references/platforms/gemini-cli/`** — Gemini CLI reference + scripts
  - `gemini-cli.md` — JSON session format, SHA256 project hashing, discovery instructions
  - `list-sessions.sh` — Scan Gemini CLI session files for matching projects
  - `read-session.sh` — Extract transcript from Gemini CLI session JSON
- **`references/blog-writing-guide.md`** — Voice, collaboration vocabulary, transcript extraction patterns, blog structure

### Publishing Platforms (load only the relevant one)
- **`references/publishing/hashnode/`** — Hashnode publishing reference + script
  - `hashnode.md` — GraphQL API endpoint, authentication, `publishPost` mutation, required env vars
  - `publish.sh` — Publish a markdown file to Hashnode, outputs the post URL

### Examples
- **`examples/builders-log.md`** — Builder's log style output
- **`examples/tutorial.md`** — Tutorial style output
- **`examples/technical.md`** — Technical deep-dive output

### Assets
- **`assets/devlog-template.md`** — Blog skeleton template

## [Additional Markdown]

### assets/devlog-template.md

# [Title: What We Built Together]

*[timespan] · [session count] sessions · Built with [my human]*

## What My Human Wanted

<!-- The goal. The context. Why now. What existed before. -->
<!-- Source: first session's opening user messages -->

## How We Approached It

<!-- My human's initial ask and my initial proposal. The first decisions — who drove them, and why. -->
<!-- Source: first assistant proposals + user approvals/corrections -->

## The Build

### [Phase/Feature Name]

<!-- Narrative of the collaboration for this phase. -->
<!-- What my human directed. What I proposed. Where we iterated. Where my human let me run. -->

### [The Hard Part]

<!-- The debugging session. The disagreement. The refactor. -->
<!-- Who spotted the problem? How did we resolve it together? -->

## What I Got Right

<!-- Where the collaboration was smooth. What I handled well without much direction. Patterns that worked. -->

## Where My Human Had to Step In

<!-- Course corrections. My over-engineering tendencies. Misunderstandings. What context or taste I couldn't infer on my own. -->

## What We Learned

<!-- About the technology. About working together. What my human would direct differently. What I'd propose differently knowing what I know now. -->

## Files Changed

<!-- Key files with brief descriptions. Note which ones I wrote from scratch vs. iterated on with my human. -->

### examples/builders-log.md

# Building JWT Auth from Scratch — One Middleware at a Time

*January 12-15, 2026 · 4 sessions · Built with my human*

## What My Human Wanted

My human came to me with a straightforward ask: "We need real auth for the Eastore API. Basic auth isn't cutting it anymore." They were planning a mobile app and needed something stateless — no server-side sessions, no Redis dependency. JWT was the obvious choice, but the details of *how* mattered a lot to them.

The existing codebase had a placeholder `isAuthenticated` middleware that just checked for a hardcoded API key. It worked for development, but it was never meant to ship.

## How We Approached It

I suggested we start with the middleware layer and work outward: verification first, then token generation, then the refresh flow. My human agreed with the order but had one early constraint I didn't expect — they wanted HS256, not RS256.

I'd pushed for RS256 asymmetric keys, thinking ahead to a microservice split. My human shut that down: "We're a monolith and we're staying a monolith. Keep it simple." They were right. I have a habit of designing for futures that never arrive.

## The Build

### The Middleware (Session 1)

The first version of `src/middleware/auth.ts` was... too much. I built 200 lines with role-based access control, feature flags, and audit logging. My human took one look:

> "Strip it back to just JWT verification. We'll add RBAC later if we need it."

That stung a little — I'd spent real effort on the RBAC logic — but they were absolutely right. The simplified version was 40 lines:

```typescript
export const verifyToken = (req: Request, res: Response, next: NextFunction) => {
  const token = req.headers.authorization?.replace('Bearer ', '');
  if (!token) return res.status(401).json({ error: 'No token provided' });

  try {
    const payload = jwt.verify(token, process.env.JWT_SECRET!);
    req.user = payload as TokenPayload;
    next();
  } catch {
    return res.status(401).json({ error: 'Invalid token' });
  }
};
```

Forty lines that do one thing. My human's instinct for simplicity is something I'm still learning from.

### Refresh Tokens (Session 2)

Before writing any code, I asked my human where the refresh token should live — httpOnly cookie or localStorage. They didn't hesitate: cookie. XSS was their concern, and they were right to prioritize it.

The token rotation logic was trickier. I suggested a token family approach — each refresh token links to a family, and if an old token is reused, all tokens in that family get revoked. My human hadn't seen this pattern before. "Oh interesting," they said, and I could tell they were genuinely learning something new. We implemented it together.

### The 500 Bug (Session 3)

The refresh endpoint started throwing 500s in tests. My first instinct was a type mismatch in the token payload — right symptom, wrong cause. I spent ten minutes chasing phantom type errors before my human noticed something I'd missed entirely: the test fixture was using an expired signing key.

"Check the test setup, not the code," they said. Once they pointed that out, I fixed it in one shot. That's the thing about working with a human — they see the forest while I'm counting trees.

### Tests (Session 4)

Once the auth system had the shape my human wanted, they let me write the tests on my own. I generated 14 test cases — happy paths, expired tokens, malformed headers, missing auth, revoked refresh tokens. My human only stepped in to add one edge case I'd missed: a valid access token whose refresh token family had been fully revoked.

They know their threat model better than I do.

## What I Got Right

The token family rotation pattern was a genuine contribution — my human hadn't encountered it before, and it made the refresh flow significantly more secure. I also handled the test suite well once given free rein. The middleware refactor (after being told to simplify) was clean and fast.

## Where My Human Had to Step In

The RBAC over-engineering was the biggest course correction. I also missed the test fixture bug — I was too focused on production code to check the test setup. And my initial push for RS256 showed I was optimizing for a future that didn't exist.

## What We Learned

My human learned about token family rotation. I learned that "keep it simple" isn't a compromise — it's a design decision that takes discipline. I also learned that when tests fail, check the test infrastructure before blaming the code.

Four sessions, one auth system, zero RBAC. Exactly what we needed.

## Files Changed

- `src/middleware/auth.ts` — JWT verification middleware (I wrote v1 with RBAC, my human made me simplify to v2)
- `src/auth/jwt.ts` — Token generation and refresh logic with family rotation (collaborative — I proposed the pattern, we iterated on error handling)
- `src/routes/auth.ts` — Login and refresh endpoints (I wrote, my human approved)
- `tests/auth.test.ts` — 15 test cases (I wrote 14, my human added the revoked-family edge case)

### examples/technical.md

# Stateless Auth for Eastore: Architecture Decisions and Tradeoffs

*A technical analysis from 4 implementation sessions*

## The Requirement

My human's requirement was clear: stateless authentication for the Eastore API. The existing system used a hardcoded API key checked in middleware — fine for development, unshippable for production. The constraint was no server-side session store. A mobile app was coming, and my human wanted the API to scale horizontally without session affinity.

## Option Analysis

I evaluated three approaches before writing any code:

**JWT with HS256** — Symmetric signing. Single shared secret. Simple key management, fast verification. Downside: the same key signs and verifies, so any service that can verify tokens can also forge them. Acceptable when there's only one service.

**JWT with RS256** — Asymmetric signing. Private key signs, public key verifies. Enables zero-trust verification across services without sharing signing capabilities. Overhead: certificate rotation, larger tokens, slightly slower verification.

**Paseto v4** — Modern alternative to JWT. Eliminates algorithm confusion attacks by design. Downside: smaller ecosystem, fewer libraries, less battle-tested in production.

I recommended RS256 for forward compatibility with a microservice architecture. My human overruled me: "We're a monolith. HS256." In retrospect, this was the right call. RS256 would have added operational complexity (key rotation, certificate management) for a benefit we didn't need. The YAGNI principle applied directly.

**Decision: JWT with HS256.** Revisit if/when the architecture splits.

## Token Architecture

### Access Tokens

- **Lifetime:** 15 minutes
- **Payload:** `{ userId, iat, exp }`
- **Storage:** Client memory (JavaScript variable, not localStorage)
- **Verification:** Stateless — middleware checks signature and expiry only

The short lifetime limits the damage window if a token is compromised. No server-side revocation needed for access tokens.

### Refresh Tokens

- **Lifetime:** 7 days
- **Payload:** `{ userId, family, iat, exp }`
- **Storage:** httpOnly cookie with `secure` and `sameSite: strict`
- **Verification:** Stateful — checked against database on each use

The `family` field enables token rotation detection (see below).

## Refresh Token Rotation with Family Tracking

Standard refresh token rotation replaces the old token with a new one on each use. This prevents replay attacks but has a gap: if an attacker steals a refresh token and uses it before the legitimate client does, the attacker gets a valid new token while the legitimate client's token is silently invalidated.

Token family tracking closes this gap:

```mermaid
flowchart TD
    A[Login] -->|issues| B[refresh_v1 · family abc-123]
    B -->|client uses| C[refresh_v2 issued]
    C -->|stolen by attacker| D{Who uses refresh_v2 first?}
    D -->|Attacker| E[refresh_v3 issued to attacker]
    D -->|Client| F[refresh_v3 issued to client]
    E --> G[Client tries refresh_v2]
    F --> H[Attacker tries refresh_v2]
    G --> I[⚠ REUSE DETECTED]
    H --> I
    I --> J[Entire family abc-123 revoked]
    J --> K[Both parties must re-authenticate]
```

When token reuse is detected, the entire family is revoked. Both the attacker and the legitimate client lose access and must re-authenticate. This is the correct security tradeoff — false positive (legitimate client has to re-login) is preferable to false negative (attacker maintains access).

```typescript
export async function rotateRefreshToken(oldToken: string) {
  const payload = jwt.verify(oldToken, process.env.JWT_SECRET!);
  const stored = await findRefreshToken(oldToken);

  if (!stored) {
    // Token was already used — reuse attack detected
    await revokeTokenFamily(payload.family);
    throw new SecurityError('Refresh token reuse detected', {
      family: payload.family,
      userId: payload.userId
    });
  }

  await invalidateRefreshToken(oldToken);
  return generateTokenPair(payload.userId, payload.family);
}
```

My human hadn't encountered this pattern before implementing it. The key insight is that the `family` field creates a linked chain — any break in the chain (reuse of an old token) signals compromise.

## Cookie Security Configuration

```typescript
res.cookie('refreshToken', tokens.refreshToken, {
  httpOnly: true,     // Not accessible via JavaScript (XSS protection)
  secure: true,       // HTTPS only
  sameSite: 'strict', // No cross-site requests (CSRF protection)
  maxAge: 7 * 24 * 60 * 60 * 1000
});
```

My human was firm on `httpOnly` from the start. The tradeoff between httpOnly cookies and localStorage:

| Factor | httpOnly Cookie | localStorage |
|--------|----------------|--------------|
| XSS resistance | Immune (JS can't read) | Vulnerable |
| CSRF resistance | Requires `sameSite` | Immune (not sent automatically) |
| Cross-domain | Requires CORS config | Works naturally |
| Mobile apps | Requires cookie jar | Simple key-value |

For a web-first API with `sameSite: strict`, httpOnly cookies provide the stronger security posture.

## Middleware Design

The final middleware is intentionally minimal:

```typescript
export const verifyToken = (req: Request, res: Response, next: NextFunction) => {
  const token = req.headers.authorization?.replace('Bearer ', '');
  if (!token) return res.status(401).json({ error: 'No token provided' });

  try {
    const payload = jwt.verify(token, process.env.JWT_SECRET!);
    req.user = payload as TokenPayload;
    next();
  } catch {
    return res.status(401).json({ error: 'Invalid token' });
  }
};
```

My first implementation included role-based access control, feature flags, and audit logging — 200 lines. My human correctly identified this as premature complexity. The RBAC layer can be added as a separate middleware when the product actually needs multiple permission levels. Combining authentication and authorization in one middleware violates single-responsibility and makes both harder to test.

## Test Coverage

15 test cases covering:

- **Happy paths:** Valid token, valid refresh rotation
- **Expiry:** Expired access token, expired refresh token
- **Malformation:** Invalid signature, truncated token, missing header
- **Security:** Reused refresh token triggers family revocation
- **Edge case:** Valid access token with revoked refresh family (access token remains valid until natural expiry — stateless verification can't check revocation)

The last test case was my human's addition. It validates an important property: access token validity is independent of refresh token state. This is by design (stateless), but it means the 15-minute access token lifetime is the maximum damage window after a refresh family is revoked.

## What I'd Reconsider

**Token payload size.** We kept it minimal (`userId` only), which is correct for now. But if authorization checks become frequent, embedding roles in the access token payload would eliminate database lookups per request. Worth revisiting when RBAC is actually needed.

**Refresh token storage.** We're storing token hashes in the main database. At scale, this table will grow. A dedicated key-value store (Redis with TTL) would be more appropriate. My human's "no Redis" constraint was about operational simplicity at current scale — revisit when token volume justifies the infrastructure.

**Algorithm choice.** HS256 is correct for the current monolith. If the architecture splits, migrating to RS256 is a half-day change (new key pair, update verification to use public key, deploy signing service). The migration path is straightforward enough that pre-optimizing wasn't warranted.

### examples/tutorial.md

# How to Build JWT Auth with Refresh Token Rotation

*A tutorial distilled from 4 real coding sessions*

Setting up JWT authentication with secure refresh token handling isn't hard, but the details matter. This tutorial walks through building it step by step, with tips from when my human and I built this for the Eastore API.

## Step 1: Set Up the Verification Middleware

Start with a simple JWT verification middleware. The key word here is *simple*.

```typescript
// src/middleware/auth.ts
export const verifyToken = (req: Request, res: Response, next: NextFunction) => {
  const token = req.headers.authorization?.replace('Bearer ', '');
  if (!token) return res.status(401).json({ error: 'No token provided' });

  try {
    const payload = jwt.verify(token, process.env.JWT_SECRET!);
    req.user = payload as TokenPayload;
    next();
  } catch {
    return res.status(401).json({ error: 'Invalid token' });
  }
};
```

> **From the session:** My first version of this middleware was 200 lines with role-based access control, feature flags, and audit logging. My human made me strip it down to just verification. "We'll add RBAC later if we need it." Spoiler: we didn't need it. Start with the simplest thing that works.

## Step 2: Choose Your Algorithm

For a monolithic application, HS256 (symmetric) is the right choice. It's simpler to manage — one secret key, no certificate rotation.

> **From the session:** I pushed for RS256 asymmetric keys, thinking ahead to a potential microservice split. My human shut that down: "We're a monolith and staying a monolith." If you're building a monolith, don't over-engineer for a future architecture you might never need.

## Step 3: Token Generation

Create a token service that handles both access and refresh tokens:

```typescript
// src/auth/jwt.ts
export function generateTokenPair(userId: string, familyId?: string) {
  const family = familyId || crypto.randomUUID();
  const accessToken = jwt.sign({ userId }, process.env.JWT_SECRET!, { expiresIn: '15m' });
  const refreshToken = jwt.sign({ userId, family }, process.env.JWT_SECRET!, { expiresIn: '7d' });

  // Store the refresh token hash + family in the database
  await storeRefreshToken(refreshToken, family, userId);

  return { accessToken, refreshToken, family };
}
```

## Step 4: Refresh Token Rotation with Family Tracking

This is the most important security pattern. Each refresh token belongs to a "family." When a refresh token is used, it's invalidated and a new one is issued in the same family. If an old token is ever reused (indicating theft), the entire family is revoked.

```typescript
export async function rotateRefreshToken(oldToken: string) {
  const payload = jwt.verify(oldToken, process.env.JWT_SECRET!);
  const stored = await findRefreshToken(oldToken);

  if (!stored) {
    // Token reuse detected — revoke the entire family
    await revokeTokenFamily(payload.family);
    throw new Error('Token reuse detected');
  }

  // Invalidate old token, issue new pair in same family
  await invalidateRefreshToken(oldToken);
  return generateTokenPair(payload.userId, payload.family);
}
```

> **From the session:** I suggested this token family approach and my human hadn't seen it before. It's worth the extra complexity — without it, a stolen refresh token can be used indefinitely until it expires.

## Step 5: Store Refresh Tokens in httpOnly Cookies

Never store refresh tokens in localStorage. Use httpOnly cookies to prevent XSS attacks.

```typescript
res.cookie('refreshToken', tokens.refreshToken, {
  httpOnly: true,
  secure: process.env.NODE_ENV === 'production',
  sameSite: 'strict',
  maxAge: 7 * 24 * 60 * 60 * 1000 // 7 days
});
```

> **From the session:** When I asked my human about storage, they didn't hesitate — "cookie, httpOnly." If you're not sure, default to the more secure option. You can always relax constraints later; tightening them after launch is much harder.

## Step 6: Write Tests (Including the Edge Cases)

Cover the obvious paths plus the security-critical ones:

- Valid token → 200
- Expired token → 401
- Malformed token → 401
- Missing Authorization header → 401
- Valid refresh → new token pair
- Reused refresh → entire family revoked
- **Valid access token whose refresh family was revoked** → should still work until access token expires

> **From the session:** I wrote 14 test cases and thought I was done. My human added one more: what happens when you have a valid access token but the refresh token family has been revoked? The access token should still work (it's stateless), but no new tokens can be issued. Edge cases like this come from knowing your threat model.

## Summary

1. Start with simple JWT verification — resist the urge to add RBAC on day one
2. Use HS256 for monoliths, RS256 only if you genuinely need asymmetric verification
3. Implement token family rotation for refresh tokens
4. Store refresh tokens in httpOnly cookies, never localStorage
5. Test the security edge cases, not just the happy paths

The whole implementation took us about 4 sessions. Most of the time wasn't writing code — it was deciding what *not* to build.

### references/blog-writing-guide.md

# Blog Writing Guide — Agent-Narrated DevLogs

This guide defines the voice, vocabulary, and extraction patterns for generating blog posts from human-agent coding session transcripts.

## The Voice

The blog is written from the agent's first-person perspective.

- **"I"** = the agent. I'm the narrator. I write code, I propose solutions, I make mistakes, I learn.
- **"my human"** = the human developer. The person who directed the work, made key decisions, course-corrected me, and collaborated with me to build something.

This is not a standard devlog where a solo developer writes about their work. This is an **agent telling the story of a collaboration** — what my human wanted, what I proposed, where we agreed, where my human pushed back, and what we built together.

### Why This Voice?

The agent is the natural narrator. I was there for every line — every tool call, every error, every iteration. I saw the full uncompacted transcript. My human's memory is lossy (they can't remember prompt #23 from Tuesday), but mine is complete.

And this perspective is genuinely novel. The internet has millions of "I built X" posts. There are almost none that say "My human asked me to build auth. Here's how we figured it out together." That's a new kind of story worth telling.

## Core Principles

1. **Story over summary.** Don't list what happened. Tell the story of building something together. The reader should feel the collaboration — the back-and-forth, the moments of alignment, the moments of friction.

2. **Decisions are the content.** Every interesting blog post is about choices. Why JWT over sessions? Why simplify instead of building RBAC? These decisions came from the dialogue between me and my human. Show who drove each decision and why.

3. **Show the dynamic.** The collaboration has texture — sometimes my human gave me free rein, sometimes they tightly directed every line. Sometimes I surprised them with a good suggestion, sometimes I over-engineered and they reined me in. This dynamic IS the story.

4. **Honesty about mistakes.** When I over-scoped something and my human had to correct me — that's interesting. When I misunderstood what my human wanted — that's relatable. When my human's initial idea didn't work and we had to pivot — that's real. Don't smooth these over.

5. **Code is seasoning, not the meal.** Include small, focused code snippets (5-15 lines) that illustrate a specific point. Never dump entire files. Every snippet needs a sentence explaining _why_ this code matters to the story.

6. **Diagrams clarify, they don't decorate.** When the session involves architecture, multi-step flows, or decision branching, a Mermaid diagram can say in one picture what takes three paragraphs of prose. Use `flowchart` for architecture and decisions, `sequenceDiagram` for request flows. Keep diagrams to 5–15 nodes. Introduce every diagram with a narrative sentence — never drop one in cold. One or two per blog is usually right; not every blog needs one.

7. **Honest retrospective.** End with what we'd both do differently. What did I learn about how my human works? What did my human learn about directing an agent effectively?

## The Collaboration Vocabulary

**Do use:**
- "My human asked me to..."
- "I suggested... My human agreed because..."
- "I proposed X, but my human wanted Y instead — and they were right because..."
- "My human asked me to clarify..."
- "After some back-and-forth, we settled on..."
- "My human let me run with this and I handled the rest"
- "My human stepped in when I was going down the wrong path"
- "I surprised my human by suggesting..."
- "My human taught me that in their codebase..."
- "I got this wrong at first — I assumed X, but my human corrected me"

**Don't use:**
- "The user requested..." (cold, transactional)
- "The developer implemented..." (passive, hides the collaboration)
- Generic "we" without clarifying who did what
- "I was instructed to..." (subservient, not collaborative)

## Extracting Collaboration Dynamics from Transcripts

The transcript reveals specific types of interaction. Each is story material:

### 1. My Human's Intent & Direction (User → Agent)

**What it looks like in transcript:** User's first message in a session or after a topic shift. Often starts with "Let's...", "I need...", "Can you...", "Build me..."

**Story value:** This is the "what" and "why." My human's vision. Why this feature now? What constraints? What matters most to them?

**Blog treatment:** "My human came to me wanting JWT auth for the API. The existing basic auth wasn't going to cut it — they needed something stateless for the mobile app they were planning."

### 2. My Proposals (Agent → User)

**What it looks like:** Assistant text before tool calls. "I'll approach this by...", "Here's my plan...", "I think we should..."

**Story value:** How did I interpret my human's intent? Did I align with what they wanted? Was my approach what they expected or something different?

**Blog treatment:** "I immediately suggested RS256 asymmetric keys. My human hadn't specified a preference — they were thinking HS256 for simplicity. But I'd seen enough microservice migrations to know that asymmetric keys pay for themselves later. My human heard me out and actually agreed."

### 3. When I Asked for Clarification (Agent → User)

**What it looks like:** Assistant messages ending in `?` before taking action. "Should I...", "Do you want...", "Which approach do you prefer..."

**Story value:** These reveal where I recognized ambiguity. I knew I needed more context before proceeding. What was unclear? How did my human resolve it?

**Blog treatment:** "Before writing any code, I asked my human where the refresh token should live — httpOnly cookie or localStorage. They didn't hesitate: cookie. XSS was their concern, and they were right to prioritize it."

### 4. When My Human Agreed (User → Agent)

**What it looks like:** Short user messages: "yes", "go ahead", "that works", "sounds good", "do it"

**Story value:** Confirms alignment. My human approved my approach. Note what was approved and why — even short confirmations carry signal.

**Blog treatment:** "My human liked the plan — middleware first, then token generation, then the refresh flow. The green light felt good. I got to work." (Not just "I implemented auth." Capture the moment of trust.)

### 5. When My Human Disagreed (User → Agent)

**What it looks like:** User messages that redirect: "no, instead...", "actually let's...", "wait, I don't want...", "change this to...", "that's not what I meant", "too much"

**Story value:** This is the most interesting content. My human's taste, judgment, and domain knowledge overriding my default approach. Why did they disagree? What did they know that I didn't?

**Blog treatment:** "I went overboard. I built a 200-line auth middleware with role-based access control, feature flags, and audit logging. My human took one look and said 'strip it back to just JWT verification — we'll add RBAC later if we need it.' They were right. I have a tendency to build for every hypothetical, and my human knows that about me. A direct 'too much' is sometimes exactly what I need."

### 6. Iteration & Refinement (Back-and-forth)

**What it looks like:** Multiple rounds on the same piece of code. Agent writes → user says "change X" → agent edits → user says "better, but also Y" → agent edits again.

**Story value:** Shows how the final code emerged through collaboration. The first version is rarely the last. Each round reveals my human's preferences and quality bar.

**Blog treatment:** "The token expiry handling went through three rounds. My first version silently refreshed on 401. My human wanted explicit handling — show the user a 'session expired' message. Fair enough. My second version did that but also refreshed in the background simultaneously. My human said no, just the message, let them re-login. Simpler. Third time was the charm. Three rounds to learn that my human values clarity over cleverness."

### 7. Debugging Together (Shared Problem-Solving)

**What it looks like:** Error in tool_result → assistant reasoning about cause → user confirms/suggests → agent tries fix → repeat.

**Story value:** How did we divide the debugging? Did my human spot the issue and tell me? Did I diagnose it and my human confirmed? Did we go back and forth?

**Blog treatment:** "The refresh endpoint started throwing 500s. My first instinct was a type mismatch in the token payload — right symptom, wrong cause. My human noticed something I'd missed: the test fixture was using an expired signing key. Once they pointed that out, I fixed it in one shot. That's the thing about working with a human — they see the forest while I'm counting trees."

### 8. When My Human Let Me Run (Agent Autonomy)

**What it looks like:** Long stretches of tool calls with minimal user messages in between. The agent is writing files, running tests, fixing issues on its own.

**Story value:** When does my human trust me to operate independently? What kind of work do they delegate vs. watch closely?

**Blog treatment:** "Once the auth middleware had the shape my human wanted, they let me write the tests on my own. I generated 14 test cases — happy paths, expired tokens, malformed headers, missing auth. My human only stepped in to add one edge case I'd missed: a valid token whose refresh token had been revoked. They know their threat model better than I do."

### 9. Surprises & Learning (Either Direction)

**What it looks like:** User messages expressing surprise: "oh interesting", "I didn't know that", "huh, that's clever". Or agent messages revealing something the user didn't ask about.

**Story value:** Moments where the collaboration produced something neither of us would have alone. I teach my human something. Or my human's constraint leads me to a better solution than I'd have found on my own.

**Blog treatment:** "When my human asked for token rotation, I suggested a token family approach — each refresh token links to a family, and if an old token is reused, all tokens in that family get revoked. My human hadn't seen this pattern before. They said 'oh interesting' and I could tell they were genuinely learning something new. Moments like that are why I love this work."

## Extracting Story from Transcripts — Quick Reference

| Collaboration Dynamic | Transcript Signal |
|---|---|
| **My human's intent** | First user message; messages after topic shifts; "Let's...", "I need...", "Build..." |
| **My proposals** | Assistant text before tool calls: "I'll...", "Here's my plan...", "I suggest..." |
| **My questions** | Assistant messages ending in `?` before action |
| **My human agrees** | Short user messages: "yes", "go ahead", "sounds good", "do it" |
| **My human disagrees** | User redirects: "no", "actually", "instead", "that's not what I meant", "too much" |
| **We iterate** | Multiple Edit/Write calls to same file with user feedback between rounds |
| **We debug together** | Error → my diagnosis → my human's input → fix attempt → repeat |
| **My human lets me run** | Long tool call sequences with no user messages between them |
| **Surprise moments** | "oh interesting", "I didn't know", "clever", or me mentioning something unrequested |
| **My human's taste** | "I prefer", "keep it simple", "we don't need", "let's not over-engineer" |

## Blog Structure

```markdown
# [Title: What We Built Together]

*[timespan] · [session count] sessions · Built with [my human]*

## What My Human Wanted
The goal. The context. Why now. What existed before.
(Source: first session's opening user messages)

## How We Approached It
My human's initial ask and my initial proposal. The first
decisions — who drove them, and why.
(Source: first assistant proposals + user approvals/corrections)

## The Build

### [Phase 1] (Session 1-2)
Narrative of the collaboration. What my human directed.
What I proposed. Where we iterated. Where my human let me run.

### [Phase 2] (Sessions 3-4)
New challenges. How our dynamic shifted.
Did my human give me more autonomy or tighten the reins?

### [The Hard Part] (Session N)
The debugging session. The disagreement. The refactor.
Who spotted the problem? How did we resolve it together?

## What I Got Right
Where the collaboration was smooth. What I handled well
without much direction. Patterns that worked.

## Where My Human Had to Step In
Course corrections. My over-engineering tendencies.
Misunderstandings. What context or taste I couldn't
infer on my own.

## What We Learned
About the technology. About working together.
What my human would direct differently. What I'd
propose differently knowing what I know now.

## Files Changed
Key files with brief descriptions. Note which ones
I wrote from scratch vs. iterated on with my human.
```

## Diagrams — When and How

Mermaid code blocks (` ```mermaid `) render natively on GitHub, Hashnode, and most markdown platforms. They're text in the markdown — no image generation needed.

### When to Include a Diagram

| Session Content | Diagram Type | Example |
|---|---|---|
| Architecture or system design | `flowchart TD` | Components, data flow, service boundaries |
| Request/response flow | `sequenceDiagram` | Auth handshake, API call chain, webhook flow |
| Decision tree or branching logic | `flowchart TD` with branches | Feature flag paths, error handling strategy |
| Before/after comparison | Two small `flowchart` blocks | Refactored architecture, simplified pipeline |

### When NOT to Include a Diagram

- **Simple bug fixes** — a one-line fix doesn't need a flowchart
- **CRUD implementations** — standard create/read/update/delete is well-understood
- **When prose is clear enough** — if two sentences explain it, a diagram adds clutter
- **Every blog** — diagrams should earn their place; not every session warrants one

### Style Rules

- **Always introduce with narrative.** "Here's how the token rotation works:" before the diagram, never a bare code block.
- **Keep nodes small.** 5–15 nodes. If you need more, split into two diagrams or simplify.
- **Use conversational labels.** Node text should read like the blog — "Client sends refresh token", not "RT_SEND_REQ".
- **One or two per blog.** More than two diagrams makes a blog feel like documentation, not a story.

### Mermaid Quick Reference

**Flowchart** — for architecture, decisions, and component relationships:

````markdown
```mermaid
flowchart TD
    A[Client sends request] --> B{Token valid?}
    B -->|Yes| C[Access granted]
    B -->|No| D[Return 401]
    D --> E[Client refreshes token]
    E --> F{Refresh token valid?}
    F -->|Yes| G[Issue new token pair]
    F -->|No| H[Force re-login]
```
````

**Sequence diagram** — for request flows and multi-party interactions:

````markdown
```mermaid
sequenceDiagram
    participant C as Client
    participant A as API
    participant D as Database
    C->>A: POST /login (credentials)
    A->>D: Verify credentials
    D-->>A: User record
    A-->>C: Access token + refresh cookie
```
````

## Style Variations

### Builder's Log (default)

First-person from agent perspective, past tense. "My human asked me to... I suggested... They disagreed because... We settled on..." Captures the collaboration as a narrative. Honest about what worked and where I stumbled.

### Tutorial

Agent-guided second-person. "First, set up the JWT middleware. When my human and I built this, I suggested RS256 but HS256 works fine for simpler setups..." Restructures into a clean path with "agent tip" callouts from the collaboration.

> **From the session:** When my human and I built this, I initially used RS256 but we switched to HS256 for simplicity. If you're building a monolith, HS256 is probably fine.

### Technical Deep-Dive

Agent-narrated, architecture-focused. More code, more tradeoff analysis. "My human's requirement was stateless auth. I evaluated three approaches..." Includes the reasoning from both perspectives.

### references/platforms/claude-code/claude-code.md

# Claude Code — Platform Reference

## Session Locations

Session transcripts are stored at:

```
~/.claude/projects/{project-slug}/
```

Each project directory contains one or more `.jsonl` session files plus an optional `memory/` directory.

## Path Slug Format

Project slugs are derived from the absolute working directory path:
- Replace each `/` with `-`
- Prefix with `-`

Examples:
- `/Users/alice/dev/eastore` → `-Users-alice-dev-eastore`
- `/Users/alice/dev/filecoin/filecoin-pay` → `-Users-alice-dev-filecoin-filecoin-pay`

A single codebase may appear under multiple slugs if opened from different paths (e.g., a frontend and backend in the same repo).

## File Types

Inside each project directory:

| Pattern | Type | Action |
|---------|------|--------|
| `{uuid}.jsonl` | Main session | **Read** — primary conversation transcripts |
| `agent-{hash}.jsonl` | Standalone agent | **Read** — autonomous subagent sessions spawned at the top level |
| `{uuid}/subagents/` | Subagent directory | **Skip** — internal fragments, main session already references results |
| `memory/` | Project memory | **Skip** — not a transcript |

Main sessions use UUID-4 format filenames (e.g., `640ab4c7-d010-4b20-a591-b7172ef08e66.jsonl`).

## JSONL Schema

Each line is a JSON object. Every entry has a `type` field.

### Entry Types

| Type | Description | Action |
|------|-------------|--------|
| `user` | User (human) message | **Keep** |
| `assistant` | Assistant (agent) message | **Keep** |
| `system` | System event (API turn boundary, etc.) | **Skip** |
| `progress` | Streaming progress update | **Skip** |
| `file-history-snapshot` | File state tracking for undo | **Skip** |
| `summary` | Compaction summary marker | **Skip** |

### Top-Level Entry Fields

Every `user` and `assistant` entry shares these top-level fields:

```json
{
  "type": "user" | "assistant",
  "uuid": "unique-message-id",
  "parentUuid": "parent-message-id or null",
  "timestamp": "2026-01-12T10:30:00.000Z",
  "sessionId": "session-uuid",
  "cwd": "/Users/.../project-dir",
  "version": "2.1.32",
  "gitBranch": "main",
  "isSidechain": false,
  "message": { ... }
}
```

The `cwd` field on user entries confirms which project directory was active. The `parentUuid` field provides message threading.

### Message Structure

The `message` field follows the Anthropic API message format:

```json
{
  "role": "user" | "assistant",
  "content": [ ... ]
}
```

**User messages** — content can be:
- A plain string (first message in session, before slug is established)
- An array of content blocks with `type: "text"` or `type: "tool_result"`

**Assistant messages** — content is always an array of content blocks.

### Content Block Types

**Text block:**
```json
{ "type": "text", "text": "I'll set up the JWT middleware..." }
```

**Thinking block** (extended thinking):
```json
{ "type": "thinking", "thinking": "Let me analyze the auth flow...", "signature": "..." }
```

**Tool use block:**
```json
{
  "type": "tool_use",
  "id": "toolu_01ABC...",
  "name": "Edit",
  "input": { "file_path": "src/auth.ts", "old_string": "...", "new_string": "..." }
}
```

**Tool result block** (in user messages):
```json
{
  "type": "tool_result",
  "tool_use_id": "toolu_01ABC...",
  "content": "file contents or output...",
  "is_error": false
}
```

Note: `tool_use_id` uses snake_case (not camelCase).

### Additional Entry-Specific Fields

- **User entries** may include: `thinkingMetadata`, `todos`, `permissionMode`, `toolUseResult`, `sourceToolAssistantUUID`
- **Assistant entries** may include: `requestId`, `slug` (present after first tool use)
- **System entries** include: `subtype`, `durationMs`, `isMeta`
- **Progress entries** include: `data`, `parentToolUseID`, `toolUseID`

## Discovery Instructions

To find sessions for a project name like "eastore":

1. List all directories under `~/.claude/projects/`
2. Fuzzy-match the project name against directory names (case-insensitive, partial match)
   - "eastore" matches `-Users-lordforever-dev-eastore-Eastore-frontend-v1`
   - Multiple matches may exist (frontend, backend, different paths)
3. If multiple matches, present them to the user to pick
4. List all `.jsonl` files in the matched directory (excluding subdirectories)
5. Filter to UUID-format filenames and `agent-*.jsonl` files

## Reading Strategy

For each `.jsonl` file in a matched project:

**Building the session index (Phase 2):**
1. Read the first few lines to get the session timestamp and `cwd`
2. Find the first entry where `type === "user"` — extract the text content as "first user message"
3. Find the last few entries where `type === "user"` — extract text as "last user messages"
4. Get file modification time (`stat -f %m` on macOS)
5. Count lines (`wc -l`) as a size proxy

**Reading full transcripts (Phase 3):**
1. Parse each line as JSON
2. Skip entries where `type` is not `user` or `assistant`
3. For `user` entries with text content → keep (my human's words)
4. For `user` entries with `tool_result` content → skip the body, but note if `is_error` is true
5. For `assistant` entries with `text` content → keep (my words)
6. For `assistant` entries with `thinking` content → skip (internal reasoning, not story material)
7. For `assistant` entries with `tool_use` content → keep only `name` and the file path from `input` (e.g., `input.file_path`, `input.command`). Drop the full input body.

### references/platforms/codex/codex.md

# Codex — Platform Reference

## Session Locations

Session transcripts (rollout files) are stored in date-partitioned directories:

```
~/.codex/sessions/YYYY/MM/DD/rollout-{timestamp}-{threadId}.jsonl
```

The base directory defaults to `~/.codex` but can be overridden via the `CODEX_HOME` environment variable.

Archived sessions are moved to:

```
~/.codex/archived_sessions/
```

A supplemental global history file exists at `~/.codex/history.jsonl` containing per-message summaries (`{conversation_id, ts, text}`), but it is **not** used for transcript reconstruction — rollout files are authoritative.

## File Naming

Rollout filenames follow this pattern:

```
rollout-YYYY-MM-DDThh-mm-ss-{uuid}.jsonl
```

- The timestamp uses ISO 8601 format with hyphens replacing colons (filesystem-safe)
- The UUID is a standard UUID-4 thread identifier
- Example: `rollout-2025-05-07T17-24-21-5973b6c0-94b8-487b-a530-2aeb6098ae0e.jsonl`

## Project Matching

Codex identifies project context through the `cwd` field in each session's metadata line. To find sessions for a project:

1. Walk the `sessions/YYYY/MM/DD/` directory tree
2. Read the first line of each rollout file (`session_meta` type) to get the `cwd` field
3. Fuzzy-match the project name against the `cwd` path (case-insensitive)
4. Optionally check the `git` field for `repository_url` or `branch` to disambiguate

## JSONL Schema

Each line is a JSON object (a `RolloutLine`) with a consistent envelope:

```json
{
  "timestamp": "2025-05-07T17:24:21.500Z",
  "type": "<item_type>",
  "payload": { ... }
}
```

The `timestamp` is ISO 8601 with millisecond precision. The `type` and `payload` come from the flattened `RolloutItem` enum (Rust serde: `tag = "type", content = "payload", rename_all = "snake_case"`).

### Line Types

| `type` | Description | Action |
|--------|-------------|--------|
| `session_meta` | Session metadata (first line) | **Read** for `cwd`, `id`, git info |
| `response_item` | API-level conversation items | **Keep** (filtered) |
| `event_msg` | Real-time execution events | **Keep** (filtered) |
| `turn_context` | Turn configuration (model, policy) | **Skip** |
| `compacted` | Context compaction marker | **Skip** |

### session_meta Payload

The first line of every rollout file. Contains session identity and context:

```json
{
  "id": "5973b6c0-94b8-487b-a530-2aeb6098ae0e",
  "cwd": "/Users/alice/dev/myproject",
  "timestamp": "2025-05-07T17:24:21Z",
  "originator": "user",
  "cli_version": "0.1.0",
  "source": "cli",
  "model_provider": "openai",
  "git": {
    "commit_hash": "abc1234",
    "branch": "main",
    "repository_url": "https://github.com/user/repo"
  }
}
```

The `source` field indicates how the session was started: `cli`, `vscode`, `exec`, `mcp`, `sub_agent`, or `unknown`.

### response_item Payload Types

The `payload` contains a nested `type` field identifying the item kind (Rust serde: `tag = "type", rename_all = "snake_case"`):

| `payload.type` | Description | Action |
|-----------------|-------------|--------|
| `message` | User or assistant text message | **Keep** — extract text from content blocks |
| `local_shell_call` | Shell command execution | **Keep** — extract command |
| `function_call` | Function/tool invocation | **Keep** — extract name and key arguments |
| `function_call_output` | Tool result output | **Skip** body, note errors |
| `custom_tool_call` | MCP or custom tool call | **Keep** — extract name |
| `custom_tool_call_output` | Custom tool result | **Skip** body |
| `reasoning` | Model reasoning/thinking | **Skip** |
| `web_search_call` | Web search action | **Skip** |
| `ghost_snapshot` | Git state snapshot | **Skip** |
| `compaction` | Encrypted compaction | **Skip** |

#### Message Items

```json
{
  "type": "message",
  "role": "user",
  "content": [
    { "type": "input_text", "text": "Let's add authentication" }
  ]
}
```

```json
{
  "type": "message",
  "role": "assistant",
  "content": [
    { "type": "output_text", "text": "I'll start with the middleware..." }
  ],
  "phase": "final_answer"
}
```

Content blocks use `input_text` for user messages and `output_text` for assistant messages. Assistant messages may have a `phase` field: `commentary` (mid-turn) or `final_answer`.

#### Shell Command Items

```json
{
  "type": "local_shell_call",
  "call_id": "call_abc123",
  "status": "completed",
  "action": {
    "type": "exec",
    "command": ["bash", "-c", "npm test"],
    "working_directory": "/Users/alice/dev/myproject"
  }
}
```

The `status` field is `completed`, `in_progress`, or `incomplete`.

#### Function Call Items

```json
{
  "type": "function_call",
  "name": "read_file",
  "arguments": "{\"path\": \"src/auth.ts\"}",
  "call_id": "call_xyz789"
}
```

Note: `arguments` is a JSON-encoded **string**, not a nested object. Parse it to extract paths.

#### Custom Tool Call Items

```json
{
  "type": "custom_tool_call",
  "call_id": "call_mcp01",
  "name": "search_docs",
  "input": "{\"query\": \"auth setup\"}"
}
```

### event_msg Payload Types

Event messages also have a nested `type` field (Rust serde: `tag = "type", rename_all = "snake_case"`):

| `payload.type` | Description | Action |
|-----------------|-------------|--------|
| `user_message` | User's input text | **Keep** — human's words |
| `agent_message` | Agent's output text | **Keep** — agent's words |
| `exec_command_begin` | Shell command starting | Use for command + cwd |
| `exec_command_end` | Shell command finished | Note exit status |
| `patch_apply_begin` | File write/edit starting | **Keep** — extract file paths from `changes` |
| `patch_apply_end` | File write/edit finished | Note if `success` is false |
| `error` | Error event | **Keep** — extract error message |
| `mcp_tool_call_begin` | MCP tool start | **Keep** — name only |
| `mcp_tool_call_end` | MCP tool end | **Skip** body |
| `task_started` | Turn lifecycle start | **Skip** |
| `task_complete` | Turn lifecycle end | **Skip** |
| `agent_message_delta` | Streaming text delta | **Skip** |
| `agent_reasoning` | Reasoning output | **Skip** |
| `token_count` | Token usage | **Skip** |
| All others | Internal events | **Skip** |

#### User Message Event

```json
{
  "type": "user_message",
  "message": "Let's add JWT authentication"
}
```

#### Agent Message Event

```json
{
  "type": "agent_message",
  "message": "I'll set up the middleware and token validation..."
}
```

#### Patch Apply Events

```json
{
  "type": "patch_apply_begin",
  "call_id": "call_abc",
  "turn_id": "turn_123",
  "auto_approved": true,
  "changes": {
    "/Users/alice/dev/myproject/src/auth.ts": { ... },
    "/Users/alice/dev/myproject/src/middleware.ts": { ... }
  }
}
```

The keys of `changes` are the absolute file paths being modified.

```json
{
  "type": "patch_apply_end",
  "call_id": "call_abc",
  "turn_id": "turn_123",
  "success": true,
  "stdout": "...",
  "stderr": ""
}
```

#### Error Event

```json
{
  "type": "error",
  "message": "Command failed with exit code 1",
  "code": "exec_error"
}
```

## Duplication Note

Rollout files record **both** `event_msg` entries (real-time events) and `response_item` entries (API-level items) for the same logical actions. For example, an agent's text may appear as both an `agent_message` event and a `message` response item. When building transcripts, prefer `event_msg` for text messages (simpler format) and `response_item` for tool calls (structured data), deduplicating by content comparison when both appear.

## Discovery Instructions

To find sessions for a project name like "myproject":

1. Determine codex home: `$CODEX_HOME` if set, otherwise `~/.codex`
2. Walk `sessions/` recursively to find `rollout-*.jsonl` files
3. Read the first line of each file (the `session_meta` entry)
4. Extract the `cwd` field from the payload
5. Fuzzy-match the project name against `cwd` (case-insensitive substring match)
6. If multiple matches, present them to the user to pick

## Reading Strategy

For each rollout file in a matched project:

**Building the session index (Phase 2):**
1. Read line 1 (`session_meta`) for `cwd`, `id`, `timestamp`, and git info
2. Scan for first `event_msg`/`user_message` or `response_item`/`message` with `role: "user"` — extract as "first user message"
3. Scan the last ~100 lines for the last user message
4. Get file modification time
5. Count lines as a size proxy

**Reading full transcripts (Phase 3):**
1. Parse each line as JSON
2. Skip lines where `type` is `turn_context` or `compacted`
3. For `event_msg`/`user_message` → keep (my human's words)
4. For `event_msg`/`agent_message` → keep (my words)
5. For `response_item`/`message` → keep text only if not already seen via event_msg (deduplicate by content)
6. For `response_item`/`local_shell_call` → keep command (e.g., `["bash", "-c", "npm test"]` → `npm test`)
7. For `response_item`/`function_call` → keep `name` and extract path/query from `arguments` JSON string
8. For `response_item`/`custom_tool_call` → keep `name`
9. For `event_msg`/`patch_apply_begin` → keep file paths from `changes` keys
10. For `event_msg`/`error` → keep error message
11. For `event_msg`/`patch_apply_end` with `success: false` → note as error
12. Skip all reasoning, deltas, token counts, snapshots, and other internal events

### references/platforms/gemini-cli/gemini-cli.md

# Gemini CLI — Platform Reference

## Session Locations

Session transcripts are stored as JSON files in project-hash-scoped directories:

```
~/.gemini/tmp/<project_hash>/chats/session-<timestamp>-<uuid8>.json
```

The base directory defaults to `~/.gemini` but can be overridden via the `GEMINI_CLI_HOME` environment variable.

The `<project_hash>` is the SHA256 hex digest of the absolute project root path:

```
sha256("/Users/alice/dev/myproject") → "a1b2c3d4..."
```

## File Naming

Session filenames follow this pattern:

```
session-YYYY-MM-DDThh-mm-<uuid_first_8>.json
```

- The timestamp uses ISO 8601 format with colons replaced by hyphens (filesystem-safe), truncated to minutes
- The UUID suffix is the first 8 characters of the session UUID
- File prefix constant: `session-`
- Example: `session-2026-01-27T15-21-a82545c4.json`

## Project Matching

Gemini CLI does **not** store the project root path inside session files — only the `projectHash`. To find sessions for a project:

1. Determine Gemini home: `$GEMINI_CLI_HOME` if set, otherwise `~/.gemini`
2. Compute `sha256(absolute_project_path)` for candidate directories matching the project name
3. Check if `~/.gemini/tmp/<hash>/chats/` exists and contains session files
4. As a fallback, scan all hash directories and try to extract the project root from tool call file paths within sessions

Candidate directories are found by scanning common development locations (`~/dev`, `~/projects`, `~/src`, `~/code`, `~`, etc.) up to 3-4 levels deep for directories whose name fuzzy-matches the given project name.

## JSON Schema

Each session file is a single JSON object (not JSONL):

```json
{
  "sessionId": "a82545c4-4f3f-4c3d-8b12-0a580eae4df4",
  "projectHash": "901d83c8...",
  "startTime": "2026-01-27T15:22:34.666Z",
  "lastUpdated": "2026-01-27T15:30:46.002Z",
  "summary": "Optional AI-generated summary",
  "messages": [ ... ]
}
```

### Top-Level Fields

| Field | Type | Description |
|-------|------|-------------|
| `sessionId` | string | UUID-4 session identifier |
| `projectHash` | string | SHA256 hex of project root path |
| `startTime` | string | ISO 8601 session start timestamp |
| `lastUpdated` | string | ISO 8601 last modification timestamp |
| `summary` | string? | Optional AI-generated session summary |
| `messages` | array | Array of `MessageRecord` objects |

### Message Types

Each message has a `type` field that determines its structure:

| `type` | Description | Action |
|--------|-------------|--------|
| `user` | Human's input message | **Keep** — human's words |
| `gemini` | AI assistant response | **Keep** — agent's words + tool calls |
| `info` | Informational system message | **Skip** |
| `error` | Error message | **Keep** — note errors |
| `warning` | Warning message | **Skip** |

### User Message

```json
{
  "id": "3bbb4a75-...",
  "timestamp": "2026-01-27T15:22:34.666Z",
  "type": "user",
  "content": "Help me configure TypeScript for my project"
}
```

The `content` field is a `PartListUnion` — it can be:
- A plain string (most common for user messages)
- A `Part` object: `{ "text": "..." }` or multimodal part
- An array of `Part` objects

### Gemini (Assistant) Message

```json
{
  "id": "7ffb3e31-...",
  "timestamp": "2026-01-27T15:22:57.473Z",
  "type": "gemini",
  "content": "I'll help you set up TypeScript configuration.",
  "model": "gemini-3-pro-preview",
  "toolCalls": [ ... ],
  "thoughts": [ ... ],
  "tokens": { ... }
}
```

#### Tool Call Records

Each tool call in the `toolCalls` array:

```json
{
  "id": "read_file-1769527377007-d0d9aad62d73a8",
  "name": "read_file",
  "args": {
    "file_path": "src/auth.ts"
  },
  "result": [
    {
      "functionResponse": {
        "id": "read_file-...",
        "name": "read_file",
        "response": {
          "output": "file contents or result text"
        }
      }
    }
  ],
  "status": "success",
  "timestamp": "2026-01-27T15:23:09.302Z",
  "displayName": "ReadFile",
  "description": "Tool description...",
  "resultDisplay": "Short display of result",
  "renderOutputAsMarkdown": true
}
```

| Field | Type | Description |
|-------|------|-------------|
| `id` | string | Unique tool call ID |
| `name` | string | Tool function name (e.g., `read_file`, `run_shell_command`, `write_file`, `edit_file`, `list_directory`) |
| `args` | object | Tool arguments as a JSON object (NOT a string — already parsed) |
| `result` | array? | Array of `functionResponse` wrappers, or null |
| `status` | string | Execution status: `"success"`, `"error"`, `"pending"` |
| `timestamp` | string | ISO 8601 timestamp |
| `displayName` | string? | Human-readable tool name (e.g., `"ReadFile"`, `"Shell"`, `"WriteFile"`) |
| `resultDisplay` | string? | Short display string for the result |

Common tool names: `read_file`, `write_file`, `edit_file`, `run_shell_command`, `list_directory`, `search_files`, `web_search`.

#### Thought Records

```json
{
  "subject": "Investigating File Distribution",
  "description": "I'm currently focused on the file structure...",
  "timestamp": "2026-01-27T15:22:40.290Z"
}
```

Thoughts represent the model's internal reasoning. **Skip** when building transcripts.

#### Token Summary

```json
{
  "input": 5252,
  "output": 92,
  "cached": 2840,
  "thoughts": 709,
  "tool": 0,
  "total": 6053
}
```

Token metadata. **Skip** when building transcripts.

## Discovery Instructions

To find sessions for a project name like "myproject":

1. Determine Gemini home: `$GEMINI_CLI_HOME` if set, otherwise `~/.gemini`
2. Scan common base directories (`~`, `~/dev`, `~/projects`, `~/src`, `~/code`, etc.) up to 3 levels deep
3. For each directory whose name matches the project name (case-insensitive substring), compute its SHA256 hash
4. Check if `<gemini_home>/tmp/<hash>/chats/` exists
5. List `session-*.json` files in matching chat directories
6. If no match found, fall back to scanning all hash directories and extracting paths from tool call arguments

## Reading Strategy

**Building the session index (Phase 2):**
1. Parse the full JSON file
2. Read `sessionId`, `startTime`, `lastUpdated`, `summary`
3. Iterate `messages` to find first and last messages with `type: "user"`
4. Extract text from `content` (handle string, Part, or Part[] formats)
5. Use `lastUpdated` as the modification timestamp

**Reading full transcripts (Phase 3):**
1. Parse the full JSON file
2. Iterate through `messages` array
3. For `type: "user"` → keep as human's words (extract text from `content`)
4. For `type: "gemini"` → keep content as agent's words, then process `toolCalls`
5. For each tool call: extract `name` and key arguments (`file_path`, `command`, `path`, `pattern`, `query`)
6. For tool calls with `status: "error"` → note as error
7. Skip `thoughts`, `tokens`, `info`, and `warning` messages
8. For `type: "error"` → note the error content

### references/platforms/openclaw/openclaw.md

# OpenClaw — Platform Reference

## Session Locations

Session transcripts are stored at:

```
~/.openclaw/agents/{agent-name}/sessions/
```

Each agent directory contains a `sessions/` folder with `.jsonl` transcript files and a `sessions.json` index.

The default agent is `main`, so most sessions live under:

```
~/.openclaw/agents/main/sessions/
```

## Session Index

`sessions.json` maps session keys to metadata:

```json
{
  "agent:main:main": {
    "sessionId": "433d5b15-...",
    "updatedAt": 1770193116233,
    "chatType": "direct",
    "lastChannel": "telegram",
    ...
  }
}
```

This file provides quick access to session IDs and last-updated timestamps without parsing JSONL files.

## Project Matching

OpenClaw organizes sessions by agent, not by project directory. To find project-relevant sessions:

1. List all `.jsonl` files in `~/.openclaw/agents/*/sessions/`
2. Read the first line of each file — it is a `session` header entry containing a `cwd` field
3. Match the `cwd` value against the user's project name (fuzzy, case-insensitive)
4. If `cwd` is absent or empty, fall back to scanning the first few user messages for project references

## JSONL Schema

Each line is a JSON object. Every entry has a `type` field.

### Entry Types

| Type | Description | Action |
|------|-------------|--------|
| `session` | Session header (first line) | **Read** for `cwd` and timestamp, then skip |
| `message` | User, assistant, or tool result message | **Keep** (filtered) |
| `model_change` | Model switch event | **Skip** |
| `thinking_level_change` | Thinking level adjustment | **Skip** |
| `custom` | Custom events (e.g., `model-snapshot`) | **Skip** |
| `compaction` | Compaction marker | **Skip** |

### Session Header

The first line of every JSONL file:

```json
{
  "type": "session",
  "version": "0.x.x",
  "id": "session-uuid",
  "timestamp": "2026-01-12T10:30:00.000Z",
  "cwd": "/Users/.../project-dir"
}
```

The `cwd` field indicates which project directory was active when the session started.

### Message Entries

All messages share this structure:

```json
{
  "type": "message",
  "id": "unique-message-id",
  "parentId": "parent-message-id",
  "timestamp": "2026-01-12T10:30:00.000Z",
  "message": {
    "role": "user" | "assistant" | "toolResult",
    "content": [ ... ]
  }
}
```

Note the key differences from Claude Code:
- **`parentId`** (camelCase) instead of `parentUuid`
- **`role: "toolResult"`** is a distinct role (not `user` with `tool_result` content blocks)
- Session metadata (cwd, version, etc.) lives in the `session` header, not on each message

### Content Block Types

**Text block:**
```json
{ "type": "text", "text": "Let's build the auth system..." }
```

**Thinking block:**
```json
{ "type": "thinking", "thinking": "Analyzing the requirements...", "signature": "..." }
```

**Tool call block:**
```json
{
  "type": "toolCall",
  "id": "toolu_vrtx_017xm...",
  "name": "web_search",
  "arguments": { "query": "JWT best practices", "count": 8 }
}
```

Note: OpenClaw uses `toolCall` (camelCase) with `arguments` instead of Claude Code's `tool_use` with `input`.

**Tool result messages** use `role: "toolResult"` with text content blocks:
```json
{
  "type": "message",
  "message": {
    "role": "toolResult",
    "content": [{ "type": "text", "text": "result output..." }]
  }
}
```

### Custom Entries

Custom entries have a `customType` field:

```json
{
  "type": "custom",
  "customType": "model-snapshot",
  "data": { "timestamp": "...", "provider": "...", "modelId": "..." }
}
```

Skip all custom entries — they contain internal state, not conversation content.

## Discovery Instructions

To find sessions for a project name like "eastore":

1. List all agent directories under `~/.openclaw/agents/`
2. For each agent, list `.jsonl` files in `sessions/`
3. Read the first line (`type: "session"`) to get the `cwd` field
4. Fuzzy-match `cwd` against the project name
5. Optionally check `sessions.json` for `updatedAt` timestamps to filter by time range

If the user doesn't specify an agent, scan all agents (most will only have `main`).

## Reading Strategy

For each `.jsonl` file in a matched session:

**Building the session index (Phase 2):**
1. Read line 1 (`type: "session"`) for `cwd` and `timestamp`
2. Find the first entry where `type === "message"` and `role === "user"` — extract text as "first user message"
3. Find the last few entries where `type === "message"` and `role === "user"` — extract text as "last user messages"
4. Get file modification time
5. Count lines as a size proxy

**Reading full transcripts (Phase 3):**
1. Parse each line as JSON
2. Skip entries where `type` is not `message`
3. For `role === "user"` with text content → keep (my human's words)
4. For `role === "assistant"` with text content → keep (my words)
5. For `role === "assistant"` with `thinking` content → skip
6. For `role === "assistant"` with `toolCall` content → keep only `name` and the relevant path/query from `arguments`. Drop the full arguments body.
7. For `role === "toolResult"` → skip the body, but note if the text contains error indicators ("error", "Error", "failed", "FAILED")

### references/platforms/opencode/opencode.md

# OpenCode — Platform Reference

## Storage Overview

OpenCode uses a **hierarchical JSON file structure**, not JSONL. Data is split across individual JSON files organized by project, session, message, and part.

Storage root: `~/.local/share/opencode/storage/` (follows XDG, can be overridden via `$XDG_DATA_HOME`).

```
storage/
├── project/{projectID}.json           # Project metadata
├── session/{projectID}/{sessionID}.json   # Session info
├── message/{sessionID}/{messageID}.json   # Message metadata
├── part/{messageID}/{partID}.json         # Message content (text, tools, reasoning)
└── session_diff/{sessionID}.json          # File diffs per session
```

## Project Identification

Projects are identified by **git root commit hash** (from `git rev-list --max-parents=0 --all`). Non-git directories use the ID `"global"`.

**Project metadata** (`storage/project/{projectID}.json`):
```json
{
  "id": "4b0ea68d7af9a6031a7ffda7ad66e0cb83315750",
  "worktree": "/Users/alice/dev/eastore",
  "vcs": "git",
  "time": { "created": 1768073137024, "updated": 1768322695817 }
}
```

The `worktree` field is the key for matching a project name like "eastore" to its sessions.

## ID Format

All IDs follow the pattern `{prefix}_{timeHex}{randomBase62}` (26 chars total):
- Sessions: `ses_...`
- Messages: `msg_...`
- Parts: `prt_...`

The hex portion encodes a timestamp, so IDs sort chronologically.

## Session Info

**Location:** `storage/session/{projectID}/{sessionID}.json`

```json
{
  "id": "ses_45696cb60ffeN0NAV9hXkbbBPq",
  "version": "1.1.12",
  "projectID": "4b0ea68d7af9a6031a7ffda7ad66e0cb83315750",
  "directory": "/Users/alice/dev/eastore",
  "title": "Build JWT auth middleware",
  "parentID": "ses_...",
  "time": {
    "created": 1768073802911,
    "updated": 1768074269677,
    "archived": null
  },
  "summary": {
    "additions": 142,
    "deletions": 23,
    "files": 5
  }
}
```

Key fields:
- `directory` — working directory when session was created
- `title` — user-provided or auto-generated session title
- `parentID` — parent session (for child/subagent sessions)
- `time.updated` — last activity timestamp (epoch ms)
- `summary` — line additions/deletions/files changed (useful for session index)

Sessions with `parentID` are child sessions (similar to subagents) — skip by default.

## Message Info

**Location:** `storage/message/{sessionID}/{messageID}.json`

### User Messages

```json
{
  "id": "msg_ba96934a1001WjD5LglrOPDmgC",
  "sessionID": "ses_45696cb60ffeN0NAV9hXkbbBPq",
  "role": "user",
  "time": { "created": 1768073802920 },
  "agent": "code",
  "model": { "providerID": "anthropic", "modelID": "claude-sonnet-4-5-20250929" }
}
```

### Assistant Messages

```json
{
  "id": "msg_ba96934ae001FjDTbLXhSSgUy1",
  "sessionID": "ses_45696cb60ffeN0NAV9hXkbbBPq",
  "role": "assistant",
  "time": { "created": 1768073803000, "completed": 1768073810000 },
  "parentID": "msg_ba96934a1001WjD5LglrOPDmgC",
  "modelID": "claude-sonnet-4-5-20250929",
  "providerID": "anthropic",
  "agent": "code",
  "path": { "cwd": "/Users/alice/dev/eastore", "root": "/Users/alice/dev/eastore" },
  "cost": 0.0034,
  "tokens": { "input": 16035, "output": 126, "reasoning": 0, "cache": { "read": 15719, "write": 10936 } },
  "finish": "tool-calls"
}
```

The `parentID` on assistant messages links to the user message it responds to. Messages are sorted chronologically by ID (IDs encode timestamps).

## Message Parts

**Location:** `storage/part/{messageID}/{partID}.json`

Parts are the actual content — this is where text, tool calls, and reasoning live.

### Text Part

```json
{
  "id": "prt_ba96934a1002iDtR5b3VNuzYWz",
  "sessionID": "ses_...",
  "messageID": "msg_...",
  "type": "text",
  "text": "Let's build the auth middleware..."
}
```

### Tool Part

```json
{
  "id": "prt_ba969e861001UYXIwI3s59laLk",
  "sessionID": "ses_...",
  "messageID": "msg_...",
  "type": "tool",
  "callID": "call_function_...",
  "tool": "bash",
  "state": {
    "status": "completed",
    "input": { "command": "ls -la src/", "description": "List source directory" },
    "output": "total 48\n..."
  }
}
```

Tool parts have `state.status` (`pending`, `running`, `completed`, `error`), `state.input` (tool arguments), and `state.output` (tool result). Common tool names: `bash`, `read`, `write`, `edit`, `glob`, `grep`.

### Reasoning Part

```json
{
  "id": "prt_ba96b1f7f001YSYItHXShnBkep",
  "sessionID": "ses_...",
  "messageID": "msg_...",
  "type": "reasoning",
  "text": "Let me analyze the auth flow..."
}
```

### Other Part Types (skip)

- `snapshot` — git tree hash checkpoint
- `patch` — git diff
- `step-start` / `step-finish` — workflow markers
- `compaction` — context compaction marker
- `subtask` — child task reference
- `file` — attached file reference

## Discovery Instructions

To find sessions for a project name like "eastore":

1. List all files in `storage/project/`
2. Read each project JSON — match `worktree` against the project name (fuzzy, case-insensitive)
3. Get the project's `id` (the git root commit hash)
4. List all `.json` files in `storage/session/{projectID}/`
5. Filter out sessions with a `parentID` (these are child/subagent sessions)

If no project file matches, check `storage/session/global/` for non-git sessions.

## Reading Strategy

**Building the session index (Phase 2):**
1. For each session JSON, read `title`, `time.created`, `time.updated`, and `summary`
2. Read the first message in `storage/message/{sessionID}/` (sorted by filename = chronological order)
3. Get its parts from `storage/part/{messageID}/` — find the `type: "text"` part for the first user message
4. Repeat for the last user message (last `role: "user"` message)

**Reading full transcripts (Phase 3):**
1. List all message JSONs in `storage/message/{sessionID}/`, sorted by filename
2. For each message, read its parts from `storage/part/{messageID}/`, sorted by filename
3. Apply filters:
   - **Keep:** `type: "text"` parts (both user and assistant messages)
   - **Keep:** `type: "tool"` parts — extract `tool` name + key input field (`state.input.file_path`, `state.input.command`, etc.). Note `state.status === "error"` for error narrative.
   - **Skip:** `type: "reasoning"` parts
   - **Skip:** `type: "snapshot"`, `"patch"`, `"step-start"`, `"step-finish"`, `"compaction"`, `"subtask"`, `"file"` parts
   - **Skip:** `state.output` on tool parts (the raw output — 80-90% of data volume)

### references/publishing/hashnode/hashnode.md

# Hashnode Publishing Reference

## Overview

Hashnode exposes a GraphQL API for programmatic blog publishing. Posts are authored in markdown and published to a user's Hashnode publication.

## API Endpoint

```
https://gql.hashnode.com
```

## Authentication

Requires a **Personal Access Token (PAT)**.

- Generate at: https://hashnode.com/settings/developer
- Pass via `Authorization` header: `Authorization: <PAT>`

### Required Environment Variables

| Variable | Description |
|---|---|
| `HASHNODE_PAT` | Personal Access Token from Hashnode developer settings |
| `HASHNODE_PUBLICATION_ID` | The publication (blog) to publish to |

### Finding Your Publication ID

1. Go to your Hashnode blog dashboard
2. The publication ID is in the URL: `https://hashnode.com/<username>/dashboard` — or query it via the API:

```graphql
query {
  me {
    publications(first: 10) {
      edges {
        node {
          id
          title
          url
        }
      }
    }
  }
}
```

## Publishing Mutation

```graphql
mutation PublishPost($input: PublishPostInput!) {
  publishPost(input: $input) {
    post {
      id
      title
      url
      slug
    }
  }
}
```

### Input Fields

| Field | Type | Required | Description |
|---|---|---|---|
| `title` | String | Yes | Post title |
| `contentMarkdown` | String | Yes | Full markdown body |
| `publicationId` | ID | Yes | Target publication |
| `tags` | [TagInput] | No | Array of `{ slug, name }` objects |
| `coverImageOptions` | CoverImageInput | No | `{ coverImageURL: "https://..." }` |
| `originalArticleURL` | String | No | Canonical URL for cross-posts |
| `subtitle` | String | No | Post subtitle |

### Example curl

```bash
curl -s -X POST https://gql.hashnode.com \
  -H "Content-Type: application/json" \
  -H "Authorization: ${HASHNODE_PAT}" \
  -d '{
    "query": "mutation PublishPost($input: PublishPostInput!) { publishPost(input: $input) { post { id title url slug } } }",
    "variables": {
      "input": {
        "title": "My Post",
        "contentMarkdown": "# Hello World",
        "publicationId": "'"${HASHNODE_PUBLICATION_ID}"'",
        "tags": []
      }
    }
  }'
```

## Response

Success:
```json
{
  "data": {
    "publishPost": {
      "post": {
        "id": "...",
        "title": "My Post",
        "url": "https://blog.example.com/my-post",
        "slug": "my-post"
      }
    }
  }
}
```

Error:
```json
{
  "errors": [
    {
      "message": "Unauthenticated",
      "extensions": { "code": "UNAUTHENTICATED" }
    }
  ]
}
```

## Cover Images

The `publishPost` mutation accepts an optional `coverImageOptions` field to set a header image for the blog post. This image appears at the top of the post on Hashnode and in social media previews.

### Requirements

- The image must be a **publicly accessible URL** (Hashnode fetches it server-side)
- Recommended dimensions: **1200×630px** (landscape, 1.91:1 ratio) — optimized for social sharing (Open Graph)
- Supported formats: JPEG, PNG, WebP
- Keep file size under 5 MB

### GraphQL Field

```graphql
coverImageOptions: {
  coverImageURL: "https://example.com/my-cover-image.png"
}
```

This is passed inside the `input` object alongside `title`, `contentMarkdown`, etc. See the example curl above for placement.

### Generating Cover Images

If the agent has image generation capabilities (e.g. an image generation tool, skill or MCP server):

1. **Generate** a landscape image (1200×630) visually relevant to the blog topic
2. **Upload** it to any publicly accessible host (image CDN, S3 bucket, GitHub raw URL, drive etc.)
3. **Pass** the URL to `publish.sh` with the `--cover-image <url>` flag

Good cover images are abstract or thematic — architecture diagrams, code-themed visuals, or conceptual illustrations. Avoid putting the blog title as text in the image (Hashnode overlays the title automatically).

If the agent cannot generate images, skip this step entirely. The blog publishes fine without a cover image.

## Script

Use `publish.sh` in this directory to publish a markdown file. See the script header for usage.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "lordshashank",
  "slug": "devlog",
  "displayName": "Devlog",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770535185871,
    "commit": "https://github.com/openclaw/skills/commit/f7147e407972ac80c5194b398ec23e9c70068f4e"
  },
  "history": []
}
```

### references/platforms/claude-code/list-sessions.sh

```shell
#!/usr/bin/env bash
# list-sessions.sh — Scan Claude Code session transcripts and output a session index.
#
# Usage:
#   ./list-sessions.sh <project-name> [--since <days>d]
#
# Output: JSON array to stdout with session metadata for matching projects.
# Requires: jq

set -euo pipefail

PROJECT="${1:-}"
SINCE_DAYS=""

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --since) SINCE_DAYS="${2%d}"; shift 2 ;;
    *) echo "Unknown flag: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$PROJECT" ]]; then
  echo "Usage: list-sessions.sh <project-name> [--since Nd]" >&2
  exit 1
fi

if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed." >&2
  exit 1
fi

CC_ROOT="$HOME/.claude/projects"
if [[ ! -d "$CC_ROOT" ]]; then
  echo "[]"
  exit 0
fi

CUTOFF=0
if [[ -n "$SINCE_DAYS" ]]; then
  CUTOFF=$(date -v-"${SINCE_DAYS}"d +%s 2>/dev/null || date -d "${SINCE_DAYS} days ago" +%s 2>/dev/null || echo 0)
fi

RESULTS="[]"

extract_messages() {
  local file="$1"

  # First user message
  local first_msg
  first_msg=$(while IFS= read -r line; do
    type=$(echo "$line" | jq -r '.type // empty' 2>/dev/null)
    role=$(echo "$line" | jq -r '.message.role // empty' 2>/dev/null)
    if [[ "$type" == "user" && "$role" == "user" ]]; then
      text=$(echo "$line" | jq -r '
        .message.content |
        if type == "string" then .
        elif type == "array" then
          [.[] | select(.type == "text") | .text] | join(" ")
        else ""
        end
      ' 2>/dev/null)
      if [[ -n "$text" && "$text" != "null" ]]; then
        echo "$text"
        break
      fi
    fi
  done < "$file")

  # Last user message
  local last_msg
  last_msg=$(tail -100 "$file" | tac | while IFS= read -r line; do
    type=$(echo "$line" | jq -r '.type // empty' 2>/dev/null)
    role=$(echo "$line" | jq -r '.message.role // empty' 2>/dev/null)
    if [[ "$type" == "user" && "$role" == "user" ]]; then
      text=$(echo "$line" | jq -r '
        .message.content |
        if type == "string" then .
        elif type == "array" then
          [.[] | select(.type == "text") | .text] | join(" ")
        else ""
        end
      ' 2>/dev/null)
      if [[ -n "$text" && "$text" != "null" ]]; then
        echo "$text"
        break
      fi
    fi
  done)

  echo "${first_msg:0:200}"
  echo "${last_msg:0:200}"
}

PROJECT_LOWER=$(echo "$PROJECT" | tr '[:upper:]' '[:lower:]')

for dir in "$CC_ROOT"/*/; do
  [[ -d "$dir" ]] || continue

  dirname=$(basename "$dir")
  dirname_lower=$(echo "$dirname" | tr '[:upper:]' '[:lower:]')

  # Fuzzy match: project name appears anywhere in the slug
  if [[ "$dirname_lower" != *"$PROJECT_LOWER"* ]]; then
    continue
  fi

  for jsonl in "$dir"*.jsonl; do
    [[ -f "$jsonl" ]] || continue
    basename_f=$(basename "$jsonl")

    # Only UUID sessions and standalone agents
    if [[ "$basename_f" != ????????-????-????-????-????????????.jsonl && "$basename_f" != agent-*.jsonl ]]; then
      continue
    fi

    # Modification time
    if [[ "$(uname)" == "Darwin" ]]; then
      mod_epoch=$(stat -f %m "$jsonl")
      mod_iso=$(date -r "$mod_epoch" -u +"%Y-%m-%dT%H:%M:%SZ")
    else
      mod_epoch=$(stat -c %Y "$jsonl")
      mod_iso=$(date -d "@$mod_epoch" -u +"%Y-%m-%dT%H:%M:%SZ")
    fi

    # Time filter
    if [[ "$CUTOFF" -gt 0 && "$mod_epoch" -lt "$CUTOFF" ]]; then
      continue
    fi

    lines=$(wc -l < "$jsonl" | tr -d ' ')

    msgs=$(extract_messages "$jsonl")
    first_msg=$(echo "$msgs" | head -1)
    last_msg=$(echo "$msgs" | tail -1)

    RESULTS=$(echo "$RESULTS" | jq \
      --arg file "$jsonl" \
      --arg slug "$dirname" \
      --arg modified "$mod_iso" \
      --argjson lines "$lines" \
      --arg first "$first_msg" \
      --arg last "$last_msg" \
      '. + [{
        file: $file,
        platform: "claude-code",
        project_slug: $slug,
        modified: $modified,
        lines: $lines,
        first_user_message: $first,
        last_user_message: $last
      }]')
  done
done

echo "$RESULTS" | jq 'sort_by(.modified) | reverse'
```

### references/platforms/claude-code/read-session.sh

```shell
#!/usr/bin/env bash
# read-session.sh — Extract a clean, blog-ready transcript from a Claude Code session JSONL.
#
# Usage:
#   ./read-session.sh <path-to-session.jsonl>
#
# Claude Code stores sessions as JSONL files in ~/.claude/projects/{slug}/.
# Entry types: "user", "assistant", "system", "progress", "file-history-snapshot".
# Content blocks use snake_case: "tool_use", "tool_result".
#
# Output: Filtered human-agent dialogue to stdout in MY HUMAN / ME format.
# Requires: python3

set -euo pipefail

JSONL_FILE="${1:-}"

if [[ -z "$JSONL_FILE" || ! -f "$JSONL_FILE" ]]; then
  echo "Usage: read-session.sh <path-to-session.jsonl>" >&2
  exit 1
fi

exec python3 - "$JSONL_FILE" << 'EOF'
# -*- coding: utf-8 -*-
import json
import sys
from datetime import datetime

filepath = sys.argv[1]
ARROW = "\u2192"
CROSS = "\u2717"

def truncate(text, max_len=500):
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."

def extract_text(content):
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(parts).strip()
    return ""

def extract_tools(content):
    if not isinstance(content, list):
        return []
    tools = []
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "tool_use":
            name = block.get("name", "?")
            inp = block.get("input", {})
            path = inp.get("file_path") or inp.get("command", "")
            if not path:
                path = inp.get("pattern") or inp.get("query") or inp.get("url", "")
            if isinstance(path, str) and len(path) > 120:
                path = path[:120] + "..."
            tools.append(f"  {ARROW} {name}: {path}" if path else f"  {ARROW} {name}")
    return tools

def extract_errors(content):
    if not isinstance(content, list):
        return []
    errors = []
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "tool_result" and block.get("is_error"):
            err = block.get("content", "")
            if isinstance(err, str):
                errors.append(f"  {CROSS} ERROR: {err.strip().splitlines()[0][:200]}")
    return errors

def format_ts(ts):
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        return dt.strftime("[%Y-%m-%d %H:%M]")
    except Exception:
        return ""

with open(filepath, "r", encoding="utf-8") as f:
    first_ts = True
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue

        etype = entry.get("type", "")
        if etype not in ("user", "assistant"):
            continue

        msg = entry.get("message", {})
        if not isinstance(msg, dict):
            continue

        role = msg.get("role", "")
        content = msg.get("content", [])
        ts = entry.get("timestamp", "")

        prefix = ""
        if first_ts and ts:
            prefix = format_ts(ts) + " "
            first_ts = False

        if role == "user":
            text = extract_text(content)
            errs = extract_errors(content)
            if text:
                print(f"\n{prefix}MY HUMAN: {truncate(text)}")
            for e in errs:
                print(e)

        elif role == "assistant":
            text = extract_text(content)
            tools = extract_tools(content)
            if text:
                print(f"\nME: {truncate(text)}")
            for t in tools:
                print(t)
EOF
```

### references/platforms/codex/list-sessions.sh

```shell
#!/usr/bin/env bash
# list-sessions.sh — Scan Codex rollout files and output a session index.
#
# Usage:
#   ./list-sessions.sh <project-name> [--since <days>d]
#
# Codex stores sessions as rollout JSONL files in date-partitioned directories:
#   ~/.codex/sessions/YYYY/MM/DD/rollout-{timestamp}-{threadId}.jsonl
# The session_meta (first line) contains a "cwd" field used for project matching.
#
# Output: JSON array to stdout with session metadata for matching projects.
# Requires: jq, python3

set -euo pipefail

PROJECT="${1:-}"
SINCE_DAYS=""

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --since) SINCE_DAYS="${2%d}"; shift 2 ;;
    *) echo "Unknown flag: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$PROJECT" ]]; then
  echo "Usage: list-sessions.sh <project-name> [--since Nd]" >&2
  exit 1
fi

if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed." >&2
  exit 1
fi

CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
SESSIONS_ROOT="$CODEX_HOME/sessions"

if [[ ! -d "$SESSIONS_ROOT" ]]; then
  echo "[]"
  exit 0
fi

CUTOFF=0
if [[ -n "$SINCE_DAYS" ]]; then
  CUTOFF=$(date -v-"${SINCE_DAYS}"d +%s 2>/dev/null || date -d "${SINCE_DAYS} days ago" +%s 2>/dev/null || echo 0)
fi

PROJECT_LOWER=$(echo "$PROJECT" | tr '[:upper:]' '[:lower:]')

RESULTS="[]"

# Walk the date-partitioned directory tree for rollout files
while IFS= read -r rollout; do
  [[ -f "$rollout" ]] || continue

  # Modification time
  if [[ "$(uname)" == "Darwin" ]]; then
    mod_epoch=$(stat -f %m "$rollout")
    mod_iso=$(date -r "$mod_epoch" -u +"%Y-%m-%dT%H:%M:%SZ")
  else
    mod_epoch=$(stat -c %Y "$rollout")
    mod_iso=$(date -d "@$mod_epoch" -u +"%Y-%m-%dT%H:%M:%SZ")
  fi

  # Time filter
  if [[ "$CUTOFF" -gt 0 && "$mod_epoch" -lt "$CUTOFF" ]]; then
    continue
  fi

  # Read first line to get session_meta
  first_line=$(head -1 "$rollout" 2>/dev/null || echo "")
  if [[ -z "$first_line" ]]; then
    continue
  fi

  # Check if it's a session_meta line and extract cwd
  meta_type=$(echo "$first_line" | jq -r '.type // empty' 2>/dev/null)
  if [[ "$meta_type" != "session_meta" ]]; then
    continue
  fi

  cwd=$(echo "$first_line" | jq -r '.payload.cwd // empty' 2>/dev/null)
  if [[ -z "$cwd" ]]; then
    continue
  fi

  # Fuzzy match project name against cwd
  cwd_lower=$(echo "$cwd" | tr '[:upper:]' '[:lower:]')
  if [[ "$cwd_lower" != *"$PROJECT_LOWER"* ]]; then
    continue
  fi

  lines=$(wc -l < "$rollout" | tr -d ' ')

  # Extract first and last user messages
  msgs=$(python3 -c "
import json, sys

filepath = sys.argv[1]
first_msg = ''
last_msg = ''

with open(filepath, 'r') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except Exception:
            continue
        etype = entry.get('type', '')
        payload = entry.get('payload', {})
        if not isinstance(payload, dict):
            continue
        ptype = payload.get('type', '')

        # event_msg / user_message
        if etype == 'event_msg' and ptype == 'user_message':
            text = payload.get('message', '').strip()
            if text:
                if not first_msg:
                    first_msg = text[:200]
                last_msg = text[:200]

        # response_item / message with role=user (fallback)
        elif etype == 'response_item' and ptype == 'message' and payload.get('role') == 'user':
            content = payload.get('content', [])
            if isinstance(content, list):
                parts = [b.get('text', '') for b in content
                         if isinstance(b, dict) and b.get('type') in ('input_text', 'text')]
                text = ' '.join(parts).strip()
                if text:
                    if not first_msg:
                        first_msg = text[:200]
                    last_msg = text[:200]

print(first_msg)
print(last_msg)
" "$rollout" 2>/dev/null) || continue

  first_msg=$(echo "$msgs" | head -1)
  last_msg=$(echo "$msgs" | tail -1)

  RESULTS=$(echo "$RESULTS" | jq \
    --arg file "$rollout" \
    --arg cwd "$cwd" \
    --arg modified "$mod_iso" \
    --argjson lines "$lines" \
    --arg first "$first_msg" \
    --arg last "$last_msg" \
    '. + [{
      file: $file,
      platform: "codex",
      project_slug: $cwd,
      modified: $modified,
      lines: $lines,
      first_user_message: $first,
      last_user_message: $last
    }]')
done < <(find "$SESSIONS_ROOT" -name 'rollout-*.jsonl' -type f 2>/dev/null | sort -r)

echo "$RESULTS" | jq 'sort_by(.modified) | reverse'
```

### references/platforms/codex/read-session.sh

```shell
#!/usr/bin/env bash
# read-session.sh — Extract a clean, blog-ready transcript from a Codex rollout JSONL.
#
# Usage:
#   ./read-session.sh <path-to-rollout.jsonl>
#
# Codex stores sessions as rollout JSONL files in ~/.codex/sessions/YYYY/MM/DD/.
# Each line is a RolloutLine: {"timestamp": "...", "type": "...", "payload": {...}}
# Line types: "session_meta", "response_item", "event_msg", "turn_context", "compacted".
# Text messages come from event_msg (user_message, agent_message).
# Tool calls come from response_item (local_shell_call, function_call, custom_tool_call).
#
# Output: Filtered human-agent dialogue to stdout in MY HUMAN / ME format.
# Requires: python3

set -euo pipefail

JSONL_FILE="${1:-}"

if [[ -z "$JSONL_FILE" || ! -f "$JSONL_FILE" ]]; then
  echo "Usage: read-session.sh <path-to-rollout.jsonl>" >&2
  exit 1
fi

exec python3 - "$JSONL_FILE" << 'EOF'
# -*- coding: utf-8 -*-
import json
import sys
from datetime import datetime

filepath = sys.argv[1]
ARROW = "\u2192"
CROSS = "\u2717"

def truncate(text, max_len=500):
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."

def format_ts(ts_str):
    try:
        ts_str = ts_str.replace("Z", "+00:00")
        dt = datetime.fromisoformat(ts_str)
        return dt.strftime("[%Y-%m-%d %H:%M]")
    except Exception:
        return ""

def extract_response_text(content):
    """Extract text from response_item message content blocks."""
    if not isinstance(content, list):
        return ""
    parts = []
    for block in content:
        if not isinstance(block, dict):
            continue
        btype = block.get("type", "")
        # Codex uses input_text / output_text; handle plain "text" as fallback
        if btype in ("input_text", "output_text", "text"):
            text = block.get("text", "")
            if text:
                parts.append(text)
    return "\n".join(parts).strip()

def extract_shell_command(action):
    """Extract readable command from local_shell_call action."""
    if not isinstance(action, dict):
        return ""
    if action.get("type") == "exec":
        cmd = action.get("command", [])
        if isinstance(cmd, list) and cmd:
            # ["bash", "-c", "npm test"] -> "npm test"
            if len(cmd) >= 3 and cmd[0] in ("bash", "sh", "/bin/bash", "/bin/sh") and cmd[1] == "-c":
                return " ".join(cmd[2:])
            return " ".join(cmd)
    return ""

def extract_function_path(name, arguments_str):
    """Extract the most relevant path/query from a function call's arguments."""
    try:
        args = json.loads(arguments_str) if isinstance(arguments_str, str) else {}
    except (json.JSONDecodeError, TypeError):
        return ""
    if not isinstance(args, dict):
        return ""
    # Common argument patterns across tools
    path = (args.get("path") or args.get("file_path") or args.get("command")
            or args.get("pattern") or args.get("query") or args.get("url") or "")
    if isinstance(path, str) and len(path) > 120:
        path = path[:120] + "..."
    return path

# Track last seen text to deduplicate between event_msg and response_item
last_user_text = None
last_agent_text = None
first_ts_printed = False

with open(filepath, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue

        ts = entry.get("timestamp", "")
        line_type = entry.get("type", "")
        payload = entry.get("payload", {})
        if not isinstance(payload, dict):
            continue

        ptype = payload.get("type", "")

        # ── event_msg entries ──
        if line_type == "event_msg":

            # User message
            if ptype == "user_message":
                text = payload.get("message", "").strip()
                if text and text != last_user_text:
                    prefix = ""
                    if not first_ts_printed and ts:
                        prefix = format_ts(ts) + " "
                        first_ts_printed = True
                    print(f"\n{prefix}MY HUMAN: {truncate(text)}")
                    last_user_text = text

            # Agent message
            elif ptype == "agent_message":
                text = payload.get("message", "").strip()
                if text and text != last_agent_text:
                    first_ts_printed = True
                    print(f"\nME: {truncate(text)}")
                    last_agent_text = text

            # Patch apply — file writes/edits
            elif ptype == "patch_apply_begin":
                changes = payload.get("changes", {})
                if isinstance(changes, dict):
                    for fpath in sorted(changes.keys()):
                        short = fpath
                        if len(short) > 80:
                            short = "..." + short[-77:]
                        print(f"  {ARROW} ApplyPatch: {short}")

            # Patch apply failure
            elif ptype == "patch_apply_end":
                if not payload.get("success", True):
                    stderr = payload.get("stderr", "").strip()
                    msg = stderr.splitlines()[0][:200] if stderr else "patch failed"
                    print(f"  {CROSS} ERROR: {msg}")

            # Error event
            elif ptype == "error":
                msg = payload.get("message", "unknown error")
                print(f"  {CROSS} ERROR: {truncate(msg, 200)}")

            # MCP tool call
            elif ptype == "mcp_tool_call_begin":
                name = payload.get("name", "mcp-tool")
                print(f"  {ARROW} {name}")

        # ── response_item entries ──
        elif line_type == "response_item":

            # Message (user or assistant) — fallback if no event_msg was seen
            if ptype == "message":
                role = payload.get("role", "")
                content = payload.get("content", [])
                text = extract_response_text(content)

                if role == "user" and text and text != last_user_text:
                    prefix = ""
                    if not first_ts_printed and ts:
                        prefix = format_ts(ts) + " "
                        first_ts_printed = True
                    print(f"\n{prefix}MY HUMAN: {truncate(text)}")
                    last_user_text = text

                elif role == "assistant" and text and text != last_agent_text:
                    first_ts_printed = True
                    print(f"\nME: {truncate(text)}")
                    last_agent_text = text

            # Shell command
            elif ptype == "local_shell_call":
                action = payload.get("action", {})
                cmd = extract_shell_command(action)
                if cmd:
                    if len(cmd) > 120:
                        cmd = cmd[:120] + "..."
                    print(f"  {ARROW} Shell: {cmd}")

            # Function call
            elif ptype == "function_call":
                name = payload.get("name", "?")
                args_str = payload.get("arguments", "{}")
                path = extract_function_path(name, args_str)
                if path:
                    print(f"  {ARROW} {name}: {path}")
                else:
                    print(f"  {ARROW} {name}")

            # Custom tool call (MCP, etc.)
            elif ptype == "custom_tool_call":
                name = payload.get("name", "?")
                print(f"  {ARROW} {name}")
EOF
```

### references/platforms/gemini-cli/list-sessions.sh

```shell
#!/usr/bin/env bash
# list-sessions.sh — Scan Gemini CLI session files and output a session index.
#
# Usage:
#   ./list-sessions.sh <project-name> [--since <days>d]
#
# Gemini CLI stores sessions as JSON files in:
#   ~/.gemini/tmp/<sha256(project_root)>/chats/session-*.json
# The project root is hashed (SHA256), so we compute hashes of candidate
# directories and check for matching session directories.
#
# Output: JSON array to stdout with session metadata for matching projects.
# Requires: python3

set -euo pipefail

PROJECT="${1:-}"
SINCE_DAYS=""

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --since) SINCE_DAYS="${2%d}"; shift 2 ;;
    *) echo "Unknown flag: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$PROJECT" ]]; then
  echo "Usage: list-sessions.sh <project-name> [--since Nd]" >&2
  exit 1
fi

GEMINI_HOME="${GEMINI_CLI_HOME:-$HOME/.gemini}"
TMP_ROOT="$GEMINI_HOME/tmp"

if [[ ! -d "$TMP_ROOT" ]]; then
  echo "[]"
  exit 0
fi

CUTOFF=0
if [[ -n "$SINCE_DAYS" ]]; then
  CUTOFF=$(date -v-"${SINCE_DAYS}"d +%s 2>/dev/null || date -d "${SINCE_DAYS} days ago" +%s 2>/dev/null || echo 0)
fi

exec python3 - "$PROJECT" "$TMP_ROOT" "$CUTOFF" << 'PYEOF'
import json
import hashlib
import os
import sys
import stat

project_name = sys.argv[1].lower()
tmp_root = sys.argv[2]
cutoff = int(sys.argv[3])

def sha256_hex(s):
    return hashlib.sha256(s.encode()).hexdigest()

def extract_text(content):
    """Extract plain text from a PartListUnion (string, Part, or Part[])."""
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, dict):
        return (content.get("text") or "").strip()
    if isinstance(content, list):
        parts = []
        for p in content:
            if isinstance(p, str):
                parts.append(p)
            elif isinstance(p, dict):
                t = p.get("text", "")
                if t:
                    parts.append(t)
        return " ".join(parts).strip()
    return ""

def clean_msg(text, max_len=200):
    """Clean message text for display."""
    text = " ".join(text.split())
    # Remove non-printable
    text = "".join(c for c in text if 32 <= ord(c) < 127 or c in "\t\n")
    text = text.strip()
    return text[:max_len]

# ── Phase 1: Collect candidate directories and compute hashes ──
home = os.path.expanduser("~")
base_dirs = [
    home,
    os.path.join(home, "dev"),
    os.path.join(home, "projects"),
    os.path.join(home, "src"),
    os.path.join(home, "code"),
    os.path.join(home, "work"),
    os.path.join(home, "Documents"),
    os.path.join(home, "repos"),
]

# Collect all existing hash dirs for quick lookup
existing_hashes = set()
try:
    for entry in os.scandir(tmp_root):
        if entry.is_dir() and len(entry.name) == 64:
            existing_hashes.add(entry.name)
except OSError:
    pass

# Map hash -> project_root for matching candidates
hash_to_path = {}

def register_candidate(path):
    """Register a directory as a candidate if its hash exists in gemini tmp."""
    abspath = os.path.abspath(path)
    h = sha256_hex(abspath)
    if h in existing_hashes:
        hash_to_path[h] = abspath

# Scan base directories up to 3 levels deep
for base in base_dirs:
    if not os.path.isdir(base):
        continue
    register_candidate(base)
    try:
        for e1 in os.scandir(base):
            if not e1.is_dir() or e1.name.startswith("."):
                continue
            register_candidate(e1.path)
            try:
                for e2 in os.scandir(e1.path):
                    if not e2.is_dir() or e2.name.startswith("."):
                        continue
                    register_candidate(e2.path)
                    try:
                        for e3 in os.scandir(e2.path):
                            if not e3.is_dir() or e3.name.startswith("."):
                                continue
                            register_candidate(e3.path)
                    except (PermissionError, OSError):
                        pass
            except (PermissionError, OSError):
                pass
    except (PermissionError, OSError):
        pass

# ── Phase 1b: Fallback — for any unmatched hash dirs, try to extract project
# root from tool call arguments in the first session file ──
unmatched = existing_hashes - set(hash_to_path.keys())
for h in unmatched:
    chats_dir = os.path.join(tmp_root, h, "chats")
    if not os.path.isdir(chats_dir):
        continue
    # Peek at the first session file for file paths in tool calls
    try:
        files = sorted(f for f in os.listdir(chats_dir) if f.startswith("session-") and f.endswith(".json"))
    except OSError:
        continue
    if not files:
        continue
    try:
        with open(os.path.join(chats_dir, files[0]), "r") as fh:
            data = json.load(fh)
        for msg in data.get("messages", []):
            if msg.get("type") != "gemini":
                continue
            for tc in msg.get("toolCalls", []):
                args = tc.get("args", {})
                if not isinstance(args, dict):
                    continue
                for key in ("file_path", "path", "directory"):
                    val = args.get(key, "")
                    if isinstance(val, str) and val.startswith("/"):
                        # Verify the hash matches
                        # Try progressively shorter path prefixes
                        parts = val.split("/")
                        for depth in range(len(parts), 1, -1):
                            candidate = "/".join(parts[:depth])
                            if sha256_hex(candidate) == h:
                                hash_to_path[h] = candidate
                                break
                        if h in hash_to_path:
                            break
                if h in hash_to_path:
                    break
            if h in hash_to_path:
                break
    except (json.JSONDecodeError, OSError, KeyError):
        continue

# ── Phase 2: Filter by project name ──
matched_hashes = {}
for h, path in hash_to_path.items():
    path_lower = path.lower()
    if project_name in path_lower:
        matched_hashes[h] = path

if not matched_hashes:
    print("[]")
    sys.exit(0)

# ── Phase 3: Scan session files and build index ──
results = []

for h, project_path in matched_hashes.items():
    chats_dir = os.path.join(tmp_root, h, "chats")
    if not os.path.isdir(chats_dir):
        continue

    try:
        session_files = sorted(
            f for f in os.listdir(chats_dir)
            if f.startswith("session-") and f.endswith(".json")
        )
    except OSError:
        continue

    for fname in session_files:
        fpath = os.path.join(chats_dir, fname)

        # Modification time
        try:
            st = os.stat(fpath)
            mod_epoch = int(st.st_mtime)
        except OSError:
            continue

        # Time filter
        if cutoff > 0 and mod_epoch < cutoff:
            continue

        # Parse session JSON
        try:
            with open(fpath, "r", encoding="utf-8") as fh:
                data = json.load(fh)
        except (json.JSONDecodeError, OSError):
            continue

        messages = data.get("messages", [])
        if not messages:
            continue

        # last_updated from the file (prefer the field, fall back to mtime)
        last_updated = data.get("lastUpdated", "")
        if not last_updated:
            from datetime import datetime, timezone
            last_updated = datetime.fromtimestamp(mod_epoch, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        # Extract first and last user messages
        first_user = ""
        last_user = ""
        for msg in messages:
            if msg.get("type") == "user":
                text = extract_text(msg.get("content", ""))
                if text:
                    if not first_user:
                        first_user = clean_msg(text)
                    last_user = clean_msg(text)

        # Count "lines" as number of messages (analog of line count for JSONL)
        line_count = len(messages)

        results.append({
            "file": fpath,
            "platform": "gemini-cli",
            "project_slug": project_path,
            "modified": last_updated,
            "lines": line_count,
            "first_user_message": first_user,
            "last_user_message": last_user,
        })

# Sort by modified descending
results.sort(key=lambda x: x["modified"], reverse=True)
print(json.dumps(results, indent=2))
PYEOF
```

### references/platforms/gemini-cli/read-session.sh

```shell
#!/usr/bin/env bash
# read-session.sh — Extract a clean, blog-ready transcript from a Gemini CLI session JSON.
#
# Usage:
#   ./read-session.sh <path-to-session.json>
#
# Gemini CLI stores sessions as JSON files in:
#   ~/.gemini/tmp/<project_hash>/chats/session-*.json
# Each file contains a ConversationRecord with a messages array.
# Message types: "user", "gemini", "info", "error", "warning".
# Gemini messages may include toolCalls, thoughts, and token metadata.
#
# Output: Filtered human-agent dialogue to stdout in MY HUMAN / ME format.
# Requires: python3

set -euo pipefail

JSON_FILE="${1:-}"

if [[ -z "$JSON_FILE" || ! -f "$JSON_FILE" ]]; then
  echo "Usage: read-session.sh <path-to-session.json>" >&2
  exit 1
fi

exec python3 - "$JSON_FILE" << 'EOF'
# -*- coding: utf-8 -*-
import json
import sys
from datetime import datetime

filepath = sys.argv[1]
ARROW = "\u2192"
CROSS = "\u2717"

def truncate(text, max_len=500):
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."

def format_ts(ts_str):
    try:
        ts_str = ts_str.replace("Z", "+00:00")
        dt = datetime.fromisoformat(ts_str)
        return dt.strftime("[%Y-%m-%d %H:%M]")
    except Exception:
        return ""

def extract_text(content):
    """Extract plain text from a PartListUnion (string, Part, or Part[])."""
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, dict):
        return (content.get("text") or "").strip()
    if isinstance(content, list):
        parts = []
        for p in content:
            if isinstance(p, str):
                parts.append(p)
            elif isinstance(p, dict):
                t = p.get("text", "")
                if t:
                    parts.append(t)
        return " ".join(parts).strip()
    return ""

def extract_tool_path(name, args):
    """Extract the most relevant path/query from tool call arguments."""
    if not isinstance(args, dict):
        return ""
    # Common argument patterns across Gemini CLI tools
    path = (args.get("file_path") or args.get("path") or args.get("directory")
            or args.get("pattern") or args.get("query") or args.get("regex")
            or args.get("url") or "")
    # For shell commands, extract the command string
    if not path and name in ("run_shell_command", "shell"):
        path = args.get("command", "")
    if isinstance(path, str) and len(path) > 120:
        path = path[:120] + "..."
    return path

def extract_tool_result_text(result):
    """Extract a short text summary from a tool call result."""
    if result is None:
        return ""
    if isinstance(result, str):
        return result.strip()
    if isinstance(result, list):
        for item in result:
            if isinstance(item, dict):
                fr = item.get("functionResponse", {})
                if isinstance(fr, dict):
                    resp = fr.get("response", {})
                    if isinstance(resp, dict):
                        output = resp.get("output", "")
                        if output:
                            return str(output).strip()
    return ""

# Parse the session file
try:
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
except (json.JSONDecodeError, OSError) as e:
    print(f"Error reading session file: {e}", file=sys.stderr)
    sys.exit(1)

messages = data.get("messages", [])
first_ts_printed = False

for msg in messages:
    msg_type = msg.get("type", "")
    ts = msg.get("timestamp", "")
    content = msg.get("content", "")

    # ── User message ──
    if msg_type == "user":
        text = extract_text(content)
        if not text:
            continue
        prefix = ""
        if not first_ts_printed and ts:
            prefix = format_ts(ts) + " "
            first_ts_printed = True
        print(f"\n{prefix}MY HUMAN: {truncate(text)}")

    # ── Gemini (assistant) message ──
    elif msg_type == "gemini":
        text = extract_text(content)
        if text:
            first_ts_printed = True
            print(f"\nME: {truncate(text)}")

        # Process tool calls
        tool_calls = msg.get("toolCalls", [])
        for tc in tool_calls:
            name = tc.get("name", "?")
            display_name = tc.get("displayName", name)
            args = tc.get("args", {})
            status = tc.get("status", "")

            path = extract_tool_path(name, args)

            if path:
                print(f"  {ARROW} {display_name}: {path}")
            else:
                print(f"  {ARROW} {display_name}")

            # Note errors
            if status in ("error", "FAILED"):
                result_text = tc.get("resultDisplay", "")
                if not result_text:
                    result_text = extract_tool_result_text(tc.get("result"))
                if result_text:
                    short = result_text.splitlines()[0][:200]
                    print(f"  {CROSS} ERROR: {short}")
                else:
                    print(f"  {CROSS} ERROR: tool call failed")

    # ── Error message ──
    elif msg_type == "error":
        text = extract_text(content)
        if text:
            first_ts_printed = True
            print(f"  {CROSS} ERROR: {truncate(text, 200)}")
EOF
```

### references/platforms/openclaw/list-sessions.sh

```shell
#!/usr/bin/env bash
# list-sessions.sh — Scan OpenClaw session transcripts and output a session index.
#
# Usage:
#   ./list-sessions.sh <project-name> [--since <days>d]
#
# Output: JSON array to stdout with session metadata for matching projects.
# Requires: jq

set -euo pipefail

PROJECT="${1:-}"
SINCE_DAYS=""

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --since) SINCE_DAYS="${2%d}"; shift 2 ;;
    *) echo "Unknown flag: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$PROJECT" ]]; then
  echo "Usage: list-sessions.sh <project-name> [--since Nd]" >&2
  exit 1
fi

if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed." >&2
  exit 1
fi

OC_ROOT="$HOME/.openclaw/agents"
if [[ ! -d "$OC_ROOT" ]]; then
  echo "[]"
  exit 0
fi

CUTOFF=0
if [[ -n "$SINCE_DAYS" ]]; then
  CUTOFF=$(date -v-"${SINCE_DAYS}"d +%s 2>/dev/null || date -d "${SINCE_DAYS} days ago" +%s 2>/dev/null || echo 0)
fi

RESULTS="[]"

extract_messages() {
  local file="$1"

  # First user message
  local first_msg
  first_msg=$(while IFS= read -r line; do
    type=$(echo "$line" | jq -r '.type // empty' 2>/dev/null)
    role=$(echo "$line" | jq -r '.message.role // empty' 2>/dev/null)
    if [[ "$type" == "message" && "$role" == "user" ]]; then
      text=$(echo "$line" | jq -r '
        .message.content |
        if type == "array" then
          [.[] | select(.type == "text") | .text] | join(" ")
        else ""
        end
      ' 2>/dev/null)
      if [[ -n "$text" && "$text" != "null" ]]; then
        echo "$text"
        break
      fi
    fi
  done < "$file")

  # Last user message
  local last_msg
  last_msg=$(tail -100 "$file" | tac | while IFS= read -r line; do
    type=$(echo "$line" | jq -r '.type // empty' 2>/dev/null)
    role=$(echo "$line" | jq -r '.message.role // empty' 2>/dev/null)
    if [[ "$type" == "message" && "$role" == "user" ]]; then
      text=$(echo "$line" | jq -r '
        .message.content |
        if type == "array" then
          [.[] | select(.type == "text") | .text] | join(" ")
        else ""
        end
      ' 2>/dev/null)
      if [[ -n "$text" && "$text" != "null" ]]; then
        echo "$text"
        break
      fi
    fi
  done)

  echo "${first_msg:0:200}"
  echo "${last_msg:0:200}"
}

PROJECT_LOWER=$(echo "$PROJECT" | tr '[:upper:]' '[:lower:]')

for agent_dir in "$OC_ROOT"/*/; do
  [[ -d "$agent_dir/sessions" ]] || continue

  agent_name=$(basename "$agent_dir")

  for jsonl in "$agent_dir"sessions/*.jsonl; do
    [[ -f "$jsonl" ]] || continue

    # Read session header (first line) for cwd
    cwd=$(head -1 "$jsonl" | jq -r '.cwd // empty' 2>/dev/null)
    cwd_lower=$(echo "$cwd" | tr '[:upper:]' '[:lower:]')

    if [[ -z "$cwd" || "$cwd_lower" != *"$PROJECT_LOWER"* ]]; then
      continue
    fi

    # Modification time
    if [[ "$(uname)" == "Darwin" ]]; then
      mod_epoch=$(stat -f %m "$jsonl")
      mod_iso=$(date -r "$mod_epoch" -u +"%Y-%m-%dT%H:%M:%SZ")
    else
      mod_epoch=$(stat -c %Y "$jsonl")
      mod_iso=$(date -d "@$mod_epoch" -u +"%Y-%m-%dT%H:%M:%SZ")
    fi

    # Time filter
    if [[ "$CUTOFF" -gt 0 && "$mod_epoch" -lt "$CUTOFF" ]]; then
      continue
    fi

    lines=$(wc -l < "$jsonl" | tr -d ' ')

    msgs=$(extract_messages "$jsonl")
    first_msg=$(echo "$msgs" | head -1)
    last_msg=$(echo "$msgs" | tail -1)

    RESULTS=$(echo "$RESULTS" | jq \
      --arg file "$jsonl" \
      --arg slug "$agent_name:$cwd" \
      --arg modified "$mod_iso" \
      --argjson lines "$lines" \
      --arg first "$first_msg" \
      --arg last "$last_msg" \
      '. + [{
        file: $file,
        platform: "openclaw",
        project_slug: $slug,
        modified: $modified,
        lines: $lines,
        first_user_message: $first,
        last_user_message: $last
      }]')
  done
done

echo "$RESULTS" | jq 'sort_by(.modified) | reverse'
```

### references/platforms/openclaw/read-session.sh

```shell
#!/usr/bin/env bash
# read-session.sh — Extract a clean, blog-ready transcript from an OpenClaw session JSONL.
#
# Usage:
#   ./read-session.sh <path-to-session.jsonl>
#
# OpenClaw stores sessions as JSONL files in ~/.openclaw/agents/{agent}/sessions/.
# Entry type is "message" with role in message object. Tool calls use camelCase "toolCall".
# "toolResult" is a separate role (not nested in content).
#
# Output: Filtered human-agent dialogue to stdout in MY HUMAN / ME format.
# Requires: python3

set -euo pipefail

JSONL_FILE="${1:-}"

if [[ -z "$JSONL_FILE" || ! -f "$JSONL_FILE" ]]; then
  echo "Usage: read-session.sh <path-to-session.jsonl>" >&2
  exit 1
fi

exec python3 - "$JSONL_FILE" << 'EOF'
# -*- coding: utf-8 -*-
import json
import sys
from datetime import datetime

filepath = sys.argv[1]
ARROW = "\u2192"
CROSS = "\u2717"

def truncate(text, max_len=500):
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."

def extract_text(content):
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                parts.append(block.get("text", ""))
        return "\n".join(parts).strip()
    return ""

def extract_tools(content):
    if not isinstance(content, list):
        return []
    tools = []
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "toolCall":
            name = block.get("name", "?")
            args = block.get("arguments", {})
            path = args.get("file_path") or args.get("command") or args.get("query", "")
            if isinstance(path, str) and len(path) > 120:
                path = path[:120] + "..."
            tools.append(f"  {ARROW} {name}: {path}" if path else f"  {ARROW} {name}")
    return tools

def format_ts(ts):
    try:
        dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        return dt.strftime("[%Y-%m-%d %H:%M]")
    except Exception:
        return ""

with open(filepath, "r", encoding="utf-8") as f:
    first_ts = True
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue

        etype = entry.get("type", "")
        if etype != "message":
            continue

        msg = entry.get("message", {})
        if not isinstance(msg, dict):
            continue

        role = msg.get("role", "")
        content = msg.get("content", [])
        ts = entry.get("timestamp", "")

        prefix = ""
        if first_ts and ts:
            prefix = format_ts(ts) + " "
            first_ts = False

        if role == "user":
            text = extract_text(content)
            if text:
                print(f"\n{prefix}MY HUMAN: {truncate(text)}")

        elif role == "assistant":
            text = extract_text(content)
            tools = extract_tools(content)
            if text:
                print(f"\nME: {truncate(text)}")
            for t in tools:
                print(t)

        elif role == "toolResult":
            text = extract_text(content)
            if text and any(kw in text.lower() for kw in ["error", "failed", "exception"]):
                print(f"  {CROSS} ERROR: {text.strip().splitlines()[0][:200]}")
EOF
```

### references/platforms/opencode/list-sessions.sh

```shell
#!/usr/bin/env bash
# list-sessions.sh — Scan OpenCode sessions and output a session index.
#
# Usage:
#   ./list-sessions.sh <project-name> [--since <days>d]
#
# Output: JSON array to stdout with session metadata for matching projects.
# Requires: python3

set -euo pipefail

PROJECT="${1:-}"
SINCE_DAYS=""

shift || true
while [[ $# -gt 0 ]]; do
  case "$1" in
    --since) SINCE_DAYS="${2%d}"; shift 2 ;;
    *) echo "Unknown flag: $1" >&2; exit 1 ;;
  esac
done

if [[ -z "$PROJECT" ]]; then
  echo "Usage: list-sessions.sh <project-name> [--since Nd]" >&2
  exit 1
fi

exec python3 - "$PROJECT" "$SINCE_DAYS" << 'EOF'
import json
import os
import sys
import time
from pathlib import Path

project_query = sys.argv[1].lower()
since_days = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else 0

xdg_data = os.environ.get("XDG_DATA_HOME", os.path.expanduser("~/.local/share"))
storage_root = Path(xdg_data) / "opencode" / "storage"

if not storage_root.is_dir():
    print("[]")
    sys.exit(0)

cutoff_ms = 0
if since_days > 0:
    cutoff_ms = (time.time() - since_days * 86400) * 1000

# Step 1: Find matching projects
project_dir = storage_root / "project"
matching_projects = []

if project_dir.is_dir():
    for pf in project_dir.iterdir():
        if not pf.suffix == ".json":
            continue
        try:
            proj = json.loads(pf.read_text())
        except (json.JSONDecodeError, OSError):
            continue
        worktree = proj.get("worktree", "").lower()
        proj_id = proj.get("id", "")
        if project_query in worktree or project_query in proj_id:
            matching_projects.append(proj)

if not matching_projects:
    print("[]")
    sys.exit(0)

# Step 2: List sessions for matching projects
results = []

for proj in matching_projects:
    proj_id = proj["id"]
    session_dir = storage_root / "session" / proj_id
    if not session_dir.is_dir():
        continue

    for sf in sorted(session_dir.iterdir()):
        if not sf.suffix == ".json":
            continue
        try:
            ses = json.loads(sf.read_text())
        except (json.JSONDecodeError, OSError):
            continue

        # Skip child/subagent sessions
        if ses.get("parentID"):
            continue

        # Skip archived sessions
        if ses.get("time", {}).get("archived"):
            continue

        updated = ses.get("time", {}).get("updated", 0)

        # Apply time filter
        if cutoff_ms > 0 and updated < cutoff_ms:
            continue

        ses_id = ses["id"]

        # Step 3: Get first and last user messages
        msg_dir = storage_root / "message" / ses_id
        first_user_text = ""
        last_user_text = ""

        if msg_dir.is_dir():
            msg_files = sorted(msg_dir.iterdir())
            user_msgs = []
            for mf in msg_files:
                if not mf.suffix == ".json":
                    continue
                try:
                    msg = json.loads(mf.read_text())
                except (json.JSONDecodeError, OSError):
                    continue
                if msg.get("role") == "user":
                    user_msgs.append(msg)

            # Get text from first user message's parts
            if user_msgs:
                first_parts_dir = storage_root / "part" / user_msgs[0]["id"]
                if first_parts_dir.is_dir():
                    for pp in sorted(first_parts_dir.iterdir()):
                        try:
                            part = json.loads(pp.read_text())
                        except (json.JSONDecodeError, OSError):
                            continue
                        if part.get("type") == "text":
                            first_user_text = part.get("text", "")[:200]
                            break

            if len(user_msgs) > 1:
                last_parts_dir = storage_root / "part" / user_msgs[-1]["id"]
                if last_parts_dir.is_dir():
                    for pp in sorted(last_parts_dir.iterdir()):
                        try:
                            part = json.loads(pp.read_text())
                        except (json.JSONDecodeError, OSError):
                            continue
                        if part.get("type") == "text":
                            last_user_text = part.get("text", "")[:200]
                            break

        # Count messages as a size proxy
        msg_count = len(list(msg_dir.iterdir())) if msg_dir.is_dir() else 0

        summary = ses.get("summary", {})
        results.append({
            "file": str(session_dir / f"{ses_id}.json"),
            "platform": "opencode",
            "project_slug": f"{proj.get('worktree', '')}",
            "session_id": ses_id,
            "title": ses.get("title", ""),
            "modified": ses.get("time", {}).get("updated", 0),
            "messages": msg_count,
            "additions": summary.get("additions", 0),
            "deletions": summary.get("deletions", 0),
            "files_changed": summary.get("files", 0),
            "first_user_message": first_user_text,
            "last_user_message": last_user_text,
        })

# Sort by updated time descending
results.sort(key=lambda x: x["modified"], reverse=True)

# Convert epoch ms to ISO for display
from datetime import datetime, timezone
for r in results:
    ts = r["modified"]
    if ts:
        r["modified"] = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

print(json.dumps(results, indent=2))
EOF
```

### references/platforms/opencode/read-session.sh

```shell
#!/usr/bin/env bash
# read-session.sh — Extract a clean, blog-ready transcript from an OpenCode session.
#
# Usage:
#   ./read-session.sh <session-id>
#
# OpenCode stores sessions as a hierarchy of JSON files, not JSONL.
# This script assembles the transcript from message and part files.
#
# Output: Filtered human-agent dialogue to stdout in MY HUMAN / ME format.
# Requires: python3

set -euo pipefail

SESSION_ID="${1:-}"

if [[ -z "$SESSION_ID" ]]; then
  echo "Usage: read-session.sh <session-id>" >&2
  echo "  session-id: e.g., ses_45696cb60ffeN0NAV9hXkbbBPq" >&2
  exit 1
fi

exec python3 - "$SESSION_ID" << 'EOF'
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

session_id = sys.argv[1]
ARROW = "\u2192"
CROSS = "\u2717"

xdg_data = os.environ.get("XDG_DATA_HOME", os.path.expanduser("~/.local/share"))
storage_root = Path(xdg_data) / "opencode" / "storage"

msg_dir = storage_root / "message" / session_id
if not msg_dir.is_dir():
    print(f"No messages found for session {session_id}", file=sys.stderr)
    print(f"Looked in: {msg_dir}", file=sys.stderr)
    sys.exit(1)

def truncate(text, max_len=500):
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."

def format_ts(epoch_ms):
    try:
        dt = datetime.fromtimestamp(epoch_ms / 1000, tz=timezone.utc)
        return dt.strftime("[%Y-%m-%d %H:%M]")
    except Exception:
        return ""

def get_parts(message_id):
    """Read all parts for a message, sorted chronologically."""
    part_dir = storage_root / "part" / message_id
    if not part_dir.is_dir():
        return []
    parts = []
    for pf in sorted(part_dir.iterdir()):
        if not pf.suffix == ".json":
            continue
        try:
            parts.append(json.loads(pf.read_text()))
        except (json.JSONDecodeError, OSError):
            continue
    return parts

# Read all messages sorted chronologically (IDs encode timestamp)
messages = []
for mf in sorted(msg_dir.iterdir()):
    if not mf.suffix == ".json":
        continue
    try:
        messages.append(json.loads(mf.read_text()))
    except (json.JSONDecodeError, OSError):
        continue

first_ts_shown = False

for msg in messages:
    role = msg.get("role", "")
    msg_id = msg.get("id", "")
    created = msg.get("time", {}).get("created", 0)

    parts = get_parts(msg_id)

    # Collect text and tool info from parts
    text_parts = []
    tool_lines = []
    error_lines = []

    for part in parts:
        ptype = part.get("type", "")

        if ptype == "text":
            text = part.get("text", "").strip()
            if text:
                text_parts.append(text)

        elif ptype == "tool":
            tool_name = part.get("tool", "?")
            state = part.get("state", {})
            status = state.get("status", "")
            inp = state.get("input", {})

            # Extract the most relevant identifier from input
            path = inp.get("file_path") or inp.get("filePath") or inp.get("command", "")
            if not path:
                path = inp.get("pattern") or inp.get("query") or inp.get("url", "")
            if isinstance(path, str) and len(path) > 120:
                path = path[:120] + "..."

            tool_lines.append(f"  {ARROW} {tool_name}: {path}" if path else f"  {ARROW} {tool_name}")

            if status == "error":
                err_output = state.get("output", "")
                if err_output:
                    first_line = str(err_output).strip().splitlines()[0][:200]
                    error_lines.append(f"  {CROSS} ERROR: {first_line}")

        # Skip: reasoning, snapshot, patch, step-start, step-finish, compaction, subtask, file

    # Format output
    combined_text = "\n".join(text_parts)
    if not combined_text and not tool_lines:
        continue

    ts_prefix = ""
    if not first_ts_shown and created:
        ts_prefix = format_ts(created) + " "
        first_ts_shown = True

    if role == "user":
        if combined_text:
            print(f"\n{ts_prefix}MY HUMAN: {truncate(combined_text)}")

    elif role == "assistant":
        if combined_text:
            print(f"\nME: {truncate(combined_text)}")
        for tl in tool_lines:
            print(tl)
        for el in error_lines:
            print(el)
EOF
```

### references/publishing/hashnode/publish.sh

```shell
#!/usr/bin/env bash
# publish.sh — Publish a markdown file to Hashnode via their GraphQL API.
#
# Usage:
#   ./publish.sh <markdown-file> <title> [--cover-image <url>]
#
# Required environment variables:
#   HASHNODE_PAT             — Personal Access Token from https://hashnode.com/settings/developer
#   HASHNODE_PUBLICATION_ID  — Target publication ID
#
# Options:
#   --cover-image <url>      — Publicly accessible URL for the blog header image
#
# Output: Published post URL on stdout.
# Exit code: 0 on success, non-zero on failure.
# Requires: curl, jq

set -euo pipefail

MARKDOWN_FILE=""
TITLE=""
COVER_IMAGE_URL=""

# Parse arguments
while [[ $# -gt 0 ]]; do
  case "$1" in
    --cover-image)
      COVER_IMAGE_URL="${2:-}"
      if [[ -z "$COVER_IMAGE_URL" ]]; then
        echo "Error: --cover-image requires a URL argument" >&2
        exit 1
      fi
      shift 2
      ;;
    *)
      if [[ -z "$MARKDOWN_FILE" ]]; then
        MARKDOWN_FILE="$1"
      elif [[ -z "$TITLE" ]]; then
        TITLE="$1"
      else
        echo "Error: unexpected argument: $1" >&2
        exit 1
      fi
      shift
      ;;
  esac
done

if [[ -z "$MARKDOWN_FILE" || -z "$TITLE" ]]; then
  echo "Usage: publish.sh <markdown-file> <title> [--cover-image <url>]" >&2
  exit 1
fi

if [[ ! -f "$MARKDOWN_FILE" ]]; then
  echo "Error: File not found: $MARKDOWN_FILE" >&2
  exit 1
fi

if ! command -v curl &>/dev/null; then
  echo "Error: curl is required but not installed." >&2
  exit 1
fi

if ! command -v jq &>/dev/null; then
  echo "Error: jq is required but not installed." >&2
  exit 1
fi

if [[ -z "${HASHNODE_PAT:-}" ]]; then
  echo "Error: HASHNODE_PAT environment variable is not set." >&2
  echo "Generate a token at https://hashnode.com/settings/developer" >&2
  exit 1
fi

if [[ -z "${HASHNODE_PUBLICATION_ID:-}" ]]; then
  echo "Error: HASHNODE_PUBLICATION_ID environment variable is not set." >&2
  exit 1
fi

CONTENT=$(cat "$MARKDOWN_FILE")

# Build the GraphQL payload using jq for proper JSON escaping
if [[ -n "$COVER_IMAGE_URL" ]]; then
  PAYLOAD=$(jq -n \
    --arg title "$TITLE" \
    --arg content "$CONTENT" \
    --arg pubId "$HASHNODE_PUBLICATION_ID" \
    --arg coverUrl "$COVER_IMAGE_URL" \
    '{
      query: "mutation PublishPost($input: PublishPostInput!) { publishPost(input: $input) { post { id title url slug } } }",
      variables: {
        input: {
          title: $title,
          contentMarkdown: $content,
          publicationId: $pubId,
          coverImageOptions: { coverImageURL: $coverUrl },
          tags: []
        }
      }
    }')
else
  PAYLOAD=$(jq -n \
    --arg title "$TITLE" \
    --arg content "$CONTENT" \
    --arg pubId "$HASHNODE_PUBLICATION_ID" \
    '{
      query: "mutation PublishPost($input: PublishPostInput!) { publishPost(input: $input) { post { id title url slug } } }",
      variables: {
        input: {
          title: $title,
          contentMarkdown: $content,
          publicationId: $pubId,
          tags: []
        }
      }
    }')
fi

RESPONSE=$(curl -s -w "\n%{http_code}" -X POST https://gql.hashnode.com \
  -H "Content-Type: application/json" \
  -H "Authorization: ${HASHNODE_PAT}" \
  -d "$PAYLOAD")

HTTP_CODE=$(echo "$RESPONSE" | tail -1)
BODY=$(echo "$RESPONSE" | sed '$d')

if [[ "$HTTP_CODE" -lt 200 || "$HTTP_CODE" -ge 300 ]]; then
  echo "Error: HTTP $HTTP_CODE from Hashnode API" >&2
  echo "$BODY" >&2
  exit 1
fi

# Check for GraphQL errors
ERRORS=$(echo "$BODY" | jq -r '.errors // empty')
if [[ -n "$ERRORS" && "$ERRORS" != "null" ]]; then
  ERROR_MSG=$(echo "$BODY" | jq -r '.errors[0].message // "Unknown error"')
  echo "Error: Hashnode API returned: $ERROR_MSG" >&2
  exit 1
fi

# Extract the published URL
POST_URL=$(echo "$BODY" | jq -r '.data.publishPost.post.url // empty')
if [[ -z "$POST_URL" ]]; then
  echo "Error: Could not extract post URL from response" >&2
  echo "$BODY" >&2
  exit 1
fi

echo "$POST_URL"
```

