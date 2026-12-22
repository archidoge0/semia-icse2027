---
name: "Skill Update"
description: "Safely update skills with preview, migration support, and user validation. Never lose data or break workflows."
---

## Safe Skill Updates

**Core principle:** Never update without user understanding and approval.

Updates can break things:
- Changed file locations → data loss
- Removed features → broken workflows
- New requirements → unexpected behavior
- Changed data formats → incompatible state

**References:**
- Read `preview.md` — Diff and impact analysis
- Read `migrate.md` — Data migration strategies

---

### Update Flow

1. **Check** — Are updates available?
2. **Preview** — What changes? How does it affect user?
3. **Explain** — Present changes step-by-step
4. **Confirm** — User explicitly approves
5. **Backup** — Save current state
6. **Update** — Apply new version
7. **Verify** — Confirm everything works

---

### Checking for Updates

```bash
npx clawhub outdated           # List skills with updates
npx clawhub info <slug>        # Show available versions
```

**Proactive notification:** When user mentions a skill, check if update exists. Mention it once, don't nag.

---

### Preview Before Update

⚠️ Never update without showing impact first.

**For each changed file:**
1. Show what's different (added/removed/modified)
2. Explain how it affects user's workflow
3. Flag breaking changes prominently

**Breaking change indicators:**
- File/folder structure changes
- Removed instructions or features
- New required setup steps
- Changed data format expectations

---

### User Validation

Present changes in digestible format:

> "Skill X has v2.0.0 available. Changes:
> 
> **⚠️ Breaking:** Config now in `config.md` (was in SKILL.md)
> **Added:** New `templates/` folder with examples
> **Removed:** Old `legacy.md` no longer needed
> 
> **Migration needed:** Your saved preferences need to move.
> I can help migrate. Proceed?"

Only update after explicit "yes".

---

### Backup Strategy

Before ANY update:
1. Copy current skill folder to `~/.clawhub/backups/<slug>-<version>-<timestamp>/`
2. Note the backup location in response
3. If update fails → offer restore

---

### Handling Migrations

When data format changes:
1. Detect user's current data (preferences, saved state)
2. Explain what needs to migrate
3. Propose migration steps
4. Execute only with approval
5. Verify migrated data works

See `migrate.md` for patterns.

---

### Rollback

If update causes problems:
```
"Something's not working? I have a backup from before the update.
Want me to restore skill X to v1.2.3?"
```

Keep backups for at least 7 days or until user confirms new version works.

---

*Updates should feel safe, not scary. User stays in control.*

## [Additional Markdown]

### migrate.md

# Migration Strategies

How to handle data and state migrations during updates.

## What Needs Migration

Skills may store:
- **Preferences** — User settings in SKILL.md sections
- **State files** — Saved data in skill folder
- **External references** — Paths, URLs, configurations
- **Learned patterns** — Auto-adaptive skills with accumulated knowledge

## Migration Patterns

### Pattern 1: File Rename

Old: `config.md` → New: `settings.md`

```
1. Read content from old file
2. Show user the content: "These preferences will move"
3. Write to new location
4. Verify content matches
5. Remove old file (or keep as backup)
```

### Pattern 2: Structure Change

Old format:
```
## Preferences
- theme: dark
- lang: es
```

New format:
```
## User Settings
theme: dark
language: es
notifications: true  # new field
```

```
1. Parse old format
2. Map to new format
3. Add defaults for new fields
4. Show user: "These settings will migrate, new options added"
5. Apply with confirmation
```

### Pattern 3: Folder Reorganization

Old: `skill/data/` → New: `skill/storage/data/`

```
1. Identify all files in old location
2. Create new folder structure
3. Move files preserving names
4. Update any internal references
5. Remove empty old folders
```

### Pattern 4: Auto-Adaptive Skill

Old learned preferences → New preference format

```
1. Export current preferences (JSON or structured)
2. Map to new schema
3. Import into new version
4. Verify preferences still work
5. Run test to confirm behavior matches
```

## Migration Script Template

```markdown
## Migrating skill-name v1 → v2

**What's moving:**
- Preferences from `old.md` → `new.md`
- Data folder from `/data` → `/storage`

**New defaults added:**
- `feature_x: enabled`
- `timeout: 30s`

**Steps:**
1. Backup current state ✓
2. Copy preferences [waiting approval]
3. Move data files [waiting approval]
4. Update references [waiting approval]
5. Verify [after migration]

**Proceed with migration?**
```

## Handling Failures

If migration fails mid-way:
1. Stop immediately
2. Report what succeeded and what failed
3. Offer to restore from backup
4. Do NOT leave in partial state

## Verification

After migration:
1. Check all files exist in new locations
2. Verify content is readable
3. Run a simple test with the skill
4. Ask user to confirm everything works

Only delete backups after user confirms success.

### preview.md

# Preview Changes

How to analyze updates before applying.

## Fetching New Version

```bash
# Download without installing
npx clawhub fetch <slug>@<version> --dir /tmp/preview-<slug>
```

Compare against current:
```bash
diff -r ~/.clawhub/skills/<slug> /tmp/preview-<slug>
```

## Change Categories

### Additions (usually safe)
- New auxiliary files
- New features in SKILL.md
- New templates or examples

**User impact:** Minimal. New capabilities, existing workflows intact.

### Modifications (review carefully)
- Changed instructions
- Updated references
- Different approaches

**User impact:** Behavior may change. Check if user relies on old behavior.

### Deletions (⚠️ breaking)
- Removed files
- Removed sections
- Removed features

**User impact:** High. Workflows depending on removed content will break.

### Structural changes (⚠️ breaking)
- Renamed files
- Moved content between files
- Changed folder organization

**User impact:** High. References, muscle memory, and automations break.

## Generating Impact Report

For each change, answer:
1. What exactly changed?
2. Does user currently use this?
3. Will their workflow break?
4. Is migration needed?

## Presenting to User

**Format:**
```
## Update Preview: skill-name v1.2.3 → v2.0.0

### ⚠️ Breaking Changes
- `config.md` renamed to `settings.md`
- Section "Quick Deploy" removed

### Modifications
- New approach for authentication
- Updated examples

### Additions
- `templates/` folder with 5 templates
- Troubleshooting section

### Migration Required
- Your preferences in old config.md need to move to settings.md
```

## When to Recommend Update

✅ **Recommend:** Bug fixes, security patches, minor improvements
⚠️ **Cautious:** New major version, structural changes
❌ **Defer:** If user has active work depending on current behavior


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "skill-update",
  "displayName": "Skill Update",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770829883842,
    "commit": "https://github.com/openclaw/skills/commit/ec712d5179f90f30d4e57ac40b4161b8ea5f4c92"
  },
  "history": []
}
```

