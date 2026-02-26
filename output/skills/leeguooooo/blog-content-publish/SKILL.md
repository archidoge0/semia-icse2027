---
name: blog-content-publish
description: Publish editorial and dynamic section content with blog-publish, enforce bilingual pairing for hot/news/ai_news, and sync repository skills to ClawHub via clawhub sync --all.
---

# Goal
- Use `blog-publish` to publish normal blog content and dynamic section content.
- Keep dynamic section publishing compliant with bilingual pairing and no public `producer` leakage.
- Reuse one skill across `editorial`, `hot`, `news`, and `ai_news`.

# When to Use
- Publishing normal editorial posts.
- Publishing dynamic section posts under `hot/news/ai_news`.
- Running batch skill sync to ClawHub.

# Inputs
- Required for all entries:
  - `locale`
  - `slug`
  - `title`
  - `summary`
  - `contentMarkdown`
- Required for dynamic sections:
  - `section` (`hot`, `news`, or `ai_news`)
  - `pairId`
  - en + zh paired submissions under the same `pairId`
- Optional:
  - `sourceUrl`
  - `publicSourceLabel`
  - `producer` (internal only, never for public display)

# Publishing Rules
- Default `section` is `editorial` when absent.
- `hot/news/ai_news` must be submitted as en + zh pairs with the same `pairId`.
- Auto-generated section content is free by default and does not enter premium gating.
- Keep `producer` as internal metadata only; public surfaces must use `publicSourceLabel` or section label.

# Command Playbook
- Auth:
  - `blog-publish login`
  - `blog-publish whoami`
- Publish:
  - `blog-publish publish --dry-run`
  - `blog-publish publish`
- Skill sync:
  - `pnpm clawhub:sync:dry-run`
  - `pnpm clawhub:sync:all`
- Alias compatible with team wording (`clawdhub sync all`):
  - `pnpm clawdhub:sync:dry-run`
  - `pnpm clawdhub:sync:all`

# Failure Handling
- Publish failure:
  - Check API status code and error payload first.
  - Fix validation issues (pairing, required fields, auth scope), then retry.
- Sync failure:
  - Record error output and alert maintainers.
  - Do not block already-published content visibility.
  - Retry sync after login/permission/network issues are resolved.
