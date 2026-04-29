---
name: foam-notes
description: Work with Foam note repositories. Create, edit, link, and tag notes. Get intelligent wikilink and tag suggestions. Skill supports backlinks discovery, daily notes, templates, graph visualization, note deletion, and renaming. Full Foam documentation included for easy querying.
---

# Foam Notes

Work with Foam note-taking workspaces in VS Code. [Foam](https://foamnotes.com) is a free, open-source personal knowledge management system using standard Markdown files with wikilinks.

## Quick Reference

- **Wikilinks**: `[[note-name]]` — connect notes bidirectionally
- **Embeds**: `![[note-name]]` — include content from other notes
- **Backlinks**: Automatically discovered connections to current note
- **Tags**: `#tag` or frontmatter `tags: [tag1, tag2]`
- **Daily Notes**: `Alt+D` or command "Foam: Open Daily Note"

## Configuration

Copy `config.json.template` to `config.json` and edit to taste:

```json
{
  "foam_root": "/path/to/your/foam-workspace",
  "default_template": "new-note",
  "default_notes_folder": "notes",
  "daily_note_folder": "journals",
  "author": "Your Name",
  "wikilinks": {
    "title_stopwords": ["home", "index", "readme", "draft", "template"],
    "suffixes": ["-hub"],
    "min_length": 3
  },
  "tags": {
    "editorial_stopwords": ["notes", "note", "foam", "markdown", "file", "page", "section"]
  }
}
```

**Location**: `config.json` in the skill directory (next to `SKILL.md`).

### Config keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `foam_root` | string | `""` (auto-detect) | Path to your Foam workspace |
| `default_template` | string | `"new-note"` | Template for new notes |
| `default_notes_folder` | string | `"notes"` | Subfolder for new notes |
| `daily_note_folder` | string | `"journals"` | Subfolder for daily notes |
| `author` | string | `""` | Author name for note creation |
| `wikilinks.title_stopwords` | list | `[]` | Note titles to never match as wikilinks (e.g. `"home"`, `"index"`, `"todo"`). Add any generic filenames from your workspace that produce false positives. |
| `wikilinks.suffixes` | list | `[]` | Filename suffixes whose base stem should also register as a match key. For example, if you name your hub/MOC notes `docker-hub.md`, add `"-hub"` here so that "docker" in prose matches `docker-hub.md`. |
| `wikilinks.min_length` | int | `3` | Minimum key length to consider for wikilink matching |
| `tags.editorial_stopwords` | list | `[]` | Domain-specific words to exclude from tag suggestions (in addition to standard English stopwords). |

### Foam root priority order (highest to lowest)

1. `--foam-root` CLI argument
2. `FOAM_WORKSPACE` environment variable
3. `foam_root` in config.json
4. Auto-detect by finding `.foam` or `.vscode` directory
5. Current working directory

See references/configuration.md for complete documentation.

## Scripts

All scripts support `--foam-root` to override the workspace path.

### init_templates.py

Initialize `.foam/templates/` with starter templates from the official Foam template:

```bash
python3 scripts/init_templates.py              # Copy to current workspace
python3 scripts/init_templates.py --foam-root ~/notes
python3 scripts/init_templates.py --list      # Show available templates
python3 scripts/init_templates.py --force     # Overwrite existing
python3 scripts/init_templates.py --dry-run   # Preview what would be copied
```

**Templates included:**
- `new-note.md` — Default template for new notes
- `daily-note.md` — Template for daily notes
- `your-first-template.md` — Example template demonstrating VS Code snippets

### create_note.py

Create a new note from template:

```bash
python3 scripts/create_note.py "My New Idea"
python3 scripts/create_note.py "Meeting Notes" --template meeting
python3 scripts/create_note.py "Research Topic" --dir research/
```

### find_backlinks.py

Find all notes that link to a given note:

```bash
python3 scripts/find_backlinks.py "Machine Learning"
python3 scripts/find_backlinks.py "ml-basics" --format json
```

### search_tags.py

Find notes by tag:

```bash
python3 scripts/search_tags.py "#research"
python3 scripts/search_tags.py machine-learning --include-frontmatter
```

### list_tags.py

List all tags with usage counts:

```bash
python3 scripts/list_tags.py
python3 scripts/list_tags.py --hierarchy --min-count 3
```

### graph_summary.py

Analyze the knowledge graph:

```bash
python3 scripts/graph_summary.py
python3 scripts/graph_summary.py --format json
```

### daily_note.py

Create daily notes:

```bash
python3 scripts/daily_note.py
python3 scripts/daily_note.py --yesterday
python3 scripts/daily_note.py --template custom-daily
python3 scripts/daily_note.py --print-path   # Just output the path
```

### suggest_wikilinks.py

Suggest wikilinks by finding text in a note that matches existing note titles:

```bash
python3 scripts/suggest_wikilinks.py my-note.md              # Interactive mode
python3 scripts/suggest_wikilinks.py my-note.md --apply 1,3,5  # Auto-apply
python3 scripts/suggest_wikilinks.py my-note.md --auto-apply   # Apply all
python3 scripts/suggest_wikilinks.py my-note.md --dry-run      # Preview only
python3 scripts/suggest_wikilinks.py my-note.md --with-aliases # Create [[target|text]] format
```

The script scans the note content and identifies words/phrases that match existing note titles in the archive. It presents them as a numbered list:

```
1. Line 12, col 8
   Text: "machine learning"
   Link to: [[machine-learning]]
   Context: ...working on machine learning projects...
```

**Wikilink formats:**
- **Default**: `[[target]]` — clean, simple links
- **With `--with-aliases`**: `[[target|display text]]` — preserves original text as alias

Respond with:
- Numbers to implement (e.g., `1 3 5`)
- `all` to apply all suggestions
- `none` to cancel

### suggest_tags.py

Suggest tags for a note based on content and existing tags in the archive:

```bash
python3 scripts/suggest_tags.py my-note.md              # Interactive mode
python3 scripts/suggest_tags.py my-note.md --apply all  # Add all suggested
python3 scripts/suggest_tags.py my-note.md --apply existing  # Only existing tags
python3 scripts/suggest_tags.py my-note.md --frontmatter     # Add to frontmatter
```

The script:
1. Extracts keywords from note content
2. Finds matching existing tags (with usage counts)
3. Suggests new tags based on content analysis

Presented as numbered list with two sections:
- **Existing Tags** — Already used in your archive
- **New Suggestions** — Extracted from current note content

Respond with:
- Numbers (e.g., `1 3 5`)
- `all` — all suggestions
- `existing` — only existing tags
- `new` — only new suggestions
- `none` — cancel
- Or type custom tags: `#mytag #project`

### delete_note.py

Delete notes with optional backup and automatic backlink handling:

```bash
python3 scripts/delete_note.py "Old Note"                    # Interactive deletion
python3 scripts/delete_note.py "Old Note" --force          # Skip confirmation
python3 scripts/delete_note.py "Old Note" --backup         # Move to .foam/trash/
python3 scripts/delete_note.py "Old Note" --fix-links      # Remove wikilinks from other notes
```

**Features:**
- **Backup mode**: Moves note to `.foam/trash/` instead of permanent deletion
- **Backlink detection**: Shows which notes link to the one being deleted
- **Link fixing**: Automatically removes wikilinks from other notes
- **Confirmation**: Prompts before deletion (skip with `--force`)

### rename_note.py

Rename notes and automatically update all wikilinks:

```bash
python3 scripts/rename_note.py "Old Name" "New Name"       # Interactive rename
python3 scripts/rename_note.py "Old Name" "New Name" --force  # Skip confirmation
```

**Features:**
- **Automatic wikilink updates**: Finds and updates all `[[old-name]]` references
- **File rename**: Changes filename from `old-name.md` to `new-name.md`
- **Title preservation**: Keeps note content intact, only updates links
- **Confirmation**: Shows affected notes before proceeding

## When to Use This Skill

Use this skill when:
- Creating or editing notes in a Foam workspace
- Working with wikilinks, backlinks, or the knowledge graph
- Analyzing note relationships and connections
- Setting up or configuring Foam templates
- Working with daily notes or tags
- Publishing Foam workspaces to static sites

## Foam Workspace Structure

```
foam-workspace/
├── .vscode/
│   ├── extensions.json      # Recommended extensions
│   └── settings.json        # VS Code settings
├── .foam/
│   └── templates/           # Note templates (.md and .js)
├── journals/                # Daily notes (default location)
├── attachments/             # Images and files
├── *.md                     # Your notes
└── foam.json (optional)     # Foam configuration
```

## Core Concepts

### Wikilinks

Create connections between notes using double brackets:

```markdown
See also [[related-concept]] for more information.
```

- Autocomplete with `[[` + type note name
- Navigate with `Ctrl+Click` (or `Cmd+Click` on Mac)
- Create new notes by clicking non-existent links
- Link to sections: `[[note-name#Section Title]]`

See references/wikilinks.md for complete documentation.

### Backlinks

Backlinks show which notes reference the current note — discovered automatically by Foam.

Access via:
- Command palette: "Explorer: Focus on Connections"
- Shows forward links, backlinks, or both

Use backlinks for:
- Finding unexpected connections between ideas
- Identifying hub concepts (notes with many backlinks)
- Building context around ideas across domains

See references/backlinks.md for complete documentation.

### Tags

Organize notes beyond wikilinks:

```markdown
# Inline tags
#machine-learning #research #in-progress

# Frontmatter tags
---
tags: [machine-learning, research, in-progress]
---
```

- Hierarchical: `#programming/python`
- Browse in Tag Explorer panel
- Search: "Foam: Search Tag"

See references/tags.md for complete documentation.

### Daily Notes

Quick daily journaling:

- **Shortcut**: `Alt+D`
- **Command**: "Foam: Open Daily Note"
- **Snippets**: `/today`, `/yesterday`, `/tomorrow`

Template: `.foam/templates/daily-note.md`

See references/daily-notes.md for complete documentation.

### Templates

Customize note creation. Foam looks for templates in `.foam/templates/`.

**To initialize starter templates:**

```bash
python3 scripts/init_templates.py
```

This copies official Foam templates to your workspace:
- `new-note.md` — Default template
- `daily-note.md` — Daily notes template
- `your-first-template.md` — Example with VS Code snippets

**Markdown templates** (`.md`):
```markdown
---
foam_template:
  filepath: '$FOAM_CURRENT_DIR/$FOAM_SLUG.md'
---

# $FOAM_TITLE

Created: $FOAM_DATE_YEAR-$FOAM_DATE_MONTH-$FOAM_DATE_DATE

$FOAM_SELECTED_TEXT
```

**JavaScript templates** (`.js`) — for smart, context-aware templates.

See references/templates.md for complete documentation.

## Common Tasks

### Creating a New Note

When creating notes programmatically (not via VS Code), always read the workspace template in `.foam/templates/new-note.md` first and follow its structure exactly.

In VS Code:
1. Use "Foam: Create New Note" for default template
2. Use "Foam: Create New Note From Template" to choose template
3. Or click a non-existent wikilink `[[new-note]]`

### Finding Note Relationships

1. **Backlinks**: Check Connections panel for linked notes
2. **Graph View**: Command "Foam: Show Graph" for visual network
3. **Tag Explorer**: Browse notes by tag

### Working with Embeds

Include content from other notes:

```markdown
![[glossary]]

See the full definition above.
```

### Publishing

Foam can publish to static sites:
- GitHub Pages (built-in template)
- Netlify
- Vercel
- GitLab Pages
- Custom static site generators (Gatsby, MkDocs, etc.)

See recipes in Foam documentation for publishing options.

## Foam vs Obsidian

| Feature | Foam | Obsidian |
|---------|------|----------|
| Wikilinks | `[[note]]` | `[[note]]` |
| Embeds | `![[note]]` | `![[note]]` |
| Platform | VS Code | Dedicated app |
| Plugin ecosystem | Minimal (VS Code extensions) | Extensive |
| File format | Standard Markdown | Markdown with extensions |
| Configuration | `.vscode/settings.json` | `.obsidian/` folder |
| Price | Free | Freemium |

Both use the same core linking syntax. Foam prioritizes simplicity and standard formats.

## Configuration

Key `.vscode/settings.json` options:

```json
{
  "foam.openDailyNote.onStartup": true,
  "foam.dateSnippets.format": "yyyy-mm-dd",
  "markdown.styles": [".foam/css/custom.css"]
}
```

## Foam CLI Commands

Key VS Code commands:

- `Foam: Open Daily Note` — Create/open today's note
- `Foam: Create New Note` — Create from default template
- `Foam: Create New Note From Template` — Choose template
- `Foam: Create New Template` — Create new template
- `Foam: Show Graph` — Visualize knowledge graph
- `Foam: Search Tag` — Search for tagged notes
- `Explorer: Focus on Connections` — Show backlinks panel

## Reference Documentation

- **foam-overview.md** — General Foam introduction and philosophy
- **wikilinks.md** — Complete wikilinks guide
- **backlinks.md** — Backlinks and knowledge discovery
- **tags.md** — Tag organization and filtering
- **daily-notes.md** — Daily note workflows
- **templates.md** — Template creation (Markdown and JavaScript)

Read these files for detailed information on specific features.

## External Resources

- **Official site**: https://foamnotes.com
- **GitHub**: https://github.com/foambubble/foam
- **Discord**: https://foambubble.github.io/join-discord/w

## Tips

1. **Start small**: Foam works best with consistent note-taking habits
2. **Link liberally**: Create wikilinks even to non-existent notes (placeholders)
3. **Use the graph**: Visualize your knowledge network to find gaps
4. **Trust the process**: Backlinks reveal connections you didn't plan
5. **Keep it standard**: Foam uses standard Markdown — your notes remain portable

## [Additional Markdown]

### assets/templates/daily-note.md

---
foam_template:
  filepath: "/journal/${FOAM_DATE_YEAR}-${FOAM_DATE_MONTH}-${FOAM_DATE_DATE}.md"
  description: "Daily note"
---
# ${FOAM_DATE_YEAR}-${FOAM_DATE_MONTH}-${FOAM_DATE_DATE}

### assets/templates/new-note.md

---
foam_template:
  filepath: "$FOAM_CURRENT_DIR/$FOAM_TITLE_SAFE.md"
  description: "New note"
---
# ${FOAM_TITLE}


### references/backlinks.md

# Backlinks in Foam

Source: https://foamnotes.com/user/features/backlinking

Backlinks are one of Foam's most powerful features for knowledge discovery. They automatically show you which notes reference your current note, creating a web of interconnected knowledge that reveals surprising relationships between your ideas.

## What Are Backlinks?

A backlink is a connection from another note that points to the note you're currently viewing. While you create forward links intentionally with wikilinks, backlinks are discovered automatically by Foam.

## Forward Links vs Backlinks

### Forward Links (what you create):

```markdown
# Machine Learning Note

I'm studying [[Neural Networks]] and [[Deep Learning]] concepts.
```

### Backlinks (what Foam discovers):

If you're viewing the "Neural Networks" note, Foam shows you that "Machine Learning Note" links to it, even though you didn't explicitly create that reverse connection.

This bidirectional linking creates a richer knowledge network than traditional hierarchical folders.

## Accessing Backlinks - Connections Panel

The Connections panel shows both forward links and backlinks:

1. Open Command Palette (Ctrl+Shift+P / Cmd+Shift+P)
2. Type "connections" and select "Explorer: Focus on Connections"
3. Use the filter buttons to show only backlinks, forward links, or all connections

## Using Backlinks for Knowledge Discovery

### 1. Finding Unexpected Connections

Backlinks often reveal relationships you didn't consciously create.

Example: While reviewing a "Productivity" note, backlinks might show connections from:
- A cooking recipe (time management for meal prep)
- A fitness routine (efficient workout planning)
- A work project (team productivity strategies)

These diverse connections can spark new insights and cross-domain learning.

### 2. Identifying Important Concepts

Notes with many backlinks are often central to your thinking:
- Hub concepts that connect many ideas
- Frequently referenced resources or definitions
- Bridge topics that span multiple domains

### 3. Building Context Around Ideas

Backlinks provide context for how you use concepts across different areas:
- How you apply the same principle in various projects
- Evolution of your thinking about a topic over time
- Different perspectives you've encountered on the same idea

## Using Backlinks for Reference Lists

You can use backlinks to create reference lists:

1. Create a tag note like `[[book]]`
2. In notes about books, link to `[[book]]`
3. The `book` note will show all linked books in its backlinks

This is an alternative to using #book tags for categorization.

## Related

- graph-view.md - Visualize your knowledge network
- tags.md - Alternative organization method

### references/configuration.md

# Foam Notes Configuration

The foam-notes skill can be configured via `config.json` in the skill directory.

## Config Location

`~/.openclaw/workspace/skills/foam-notes/config.json`

## Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `foam_root` | string | `""` | Path to your Foam workspace root. If empty, auto-detects by looking for `.foam` or `.vscode` directories. |
| `default_template` | string | `""` | Default template name for new notes (e.g., `"new-note"`). |
| `default_notes_folder` | string | `""` | Default folder for new notes (e.g., `"notes"`, `"pages"`). Empty means create in `foam_root`. |
| `daily_note_folder` | string | `"journals"` | Subdirectory for daily notes, relative to `foam_root`. |

## Example Config

```json
{
  "foam_root": "/home/thomas/foam-notes",
  "default_template": "new-note",
  "default_notes_folder": "notes",
  "daily_note_folder": "journals"
}
```

With this config:
- `create_note.py "My Idea"` → creates in `/home/thomas/foam-notes/notes/`
- `daily_note.py` → creates in `/home/thomas/foam-notes/journals/`

## Folder Structure Example

Many users organize with separate folders:

```
foam-workspace/
├── journals/          # Daily notes (daily_note_folder)
├── notes/             # Regular notes (default_notes_folder)
├── literature-notes/  # Reference notes
└── .foam/
    └── templates/
```

## Environment Variables

Config options can be overridden via environment variable:

- `FOAM_WORKSPACE` — sets `foam_root`

## How Scripts Find Your Foam Workspace

Scripts use this priority order:

1. `--foam-root` CLI argument (highest priority)
2. `FOAM_WORKSPACE` environment variable
3. `foam_root` in config.json
4. Auto-detect by looking for `.foam` or `.vscode` directories
5. Current working directory (fallback)

## Multiple Foam Workspaces

If you have multiple Foam workspaces:

- Use the `--foam-root` argument: `python3 create_note.py "Title" --foam-root ~/work-notes`
- Or set `FOAM_WORKSPACE` environment variable per session
- Keep config.json empty (or set your most-used workspace as default)

## Per-Command Overrides

Even with `default_notes_folder` set, you can always override:

```bash
# Uses default_notes_folder from config
python3 create_note.py "My Idea"

# Override with --dir
python3 create_note.py "My Idea" --dir literature-notes/

# Create in root (bypass default_notes_folder)
python3 create_note.py "My Idea" --dir .
```

## Recommended Setup

1. Set `foam_root` to your primary Foam workspace
2. Set `default_notes_folder` to your preferred notes subdirectory (or leave empty for root)
3. Set `daily_note_folder` to where you keep daily notes (default: `journals`)
4. Create your preferred default template at `.foam/templates/new-note.md`
5. Run `init_templates.py` to get started with official Foam templates

### references/daily-notes.md

# Daily Notes in Foam

Source: https://foamnotes.com/user/features/daily-notes

Daily notes allow you to quickly create and access a note file for each day.

## Creating Daily Notes

- **Command**: Ctrl+Shift+P → "Foam: Open Daily Note"
- **Shortcut**: Alt+D
- **Snippets**: Type /today, /yesterday, /tomorrow in any note

## Automatic Daily Notes

Open daily note automatically on VS Code startup:

```json
{
  "foam.openDailyNote.onStartup": true
}
```

## Daily Note Templates

Create `.foam/templates/daily-note.md` to customize the structure:

```markdown
---
type: daily-note
---

# Daily Note - $FOAM_DATE_YEAR-$FOAM_DATE_MONTH-$FOAM_DATE_DATE

## Tasks

- [ ]

## Notes

```

## Date Snippets

Create links to recent daily notes using snippets:

| Snippet    | Date           |
|------------|----------------|
| /today     | today          |
| /tomorrow  | tomorrow       |
| /yesterday | yesterday      |
| /monday    | next Monday    |
| /+1d       | tomorrow       |
| /-3d       | 3 days ago     |
| /+1w       | in a week      |
| /-1m       | one month ago  |
| /+1y       | in one year    |

## Configuration

By default, daily notes are created as `yyyy-mm-dd.md` in the workspace's journals folder.

To customize your daily note location and format, create a `.foam/templates/daily-note.md` template. See templates.md for more information.

**Note**: Some settings for customizing daily notes behavior are deprecated and will be removed. Use the daily-note.md template instead.

## Related

- templates.md - Customizing note templates

### references/foam-overview.md

# Foam Documentation Overview

Source: https://foamnotes.com

## What is Foam?

Foam is a personal knowledge management system built on Visual Studio Code and GitHub. It helps you organize research, create discoverable notes, and publish your knowledge.

## Key Features

- **Wikilinks** - Connect thoughts with [[double bracket]] syntax
- **Embeds** - Include content from other notes with ![[note]] syntax
- **Backlinks** - Automatically discover connections between notes
- **Graph visualization** - See your knowledge network visually
- **Daily notes** - Capture timestamped thoughts
- **Templates** - Standardize note creation
- **Tags** - Organize and filter content

## Why Choose Foam?

- **Free and open source** - No subscriptions or vendor lock-in
- **Own your data** - Notes stored as standard Markdown files
- **VS Code integration** - Leverage powerful editing and extensions
- **Git-based** - Version control and collaboration built-in

## Core Philosophy

Foam is like a bathtub: What you get out of it depends on what you put into it.

## What's in a Foam?

Foam combines existing tools:

- **VS Code** - Enhanced with recommended extensions optimized for knowledge management
- **GitHub** - Version control, backup, and collaboration
- **Static site generators** - Publish to GitHub Pages, Netlify, or Vercel

## Getting Started

Requirements: GitHub account and Visual Studio Code

1. **Create repository** - Use the foam-template to generate a new repository
2. **Clone and open** - Clone locally and open the folder in VS Code
3. **Install extensions** - Click "Install all" when prompted for recommended extensions
4. **Configure** - Edit .vscode/settings.json for your preferences

## Foam File Structure

```
foam-workspace/
├── .vscode/
│   ├── extensions.json    # Recommended extensions
│   └── settings.json      # VS Code settings
├── .foam/
│   └── templates/         # Note templates
├── journals/              # Daily notes (optional)
├── attachments/           # Images and files
└── *.md                   # Your notes
```

## Recommended Extensions (Core)

- **Foam for VSCode** - Core Foam functionality
- **Markdown All In One** - Enhanced markdown editing
- **Prettier** - Code formatting

## Additional Recommended Extensions

- **Emojisense** - Emoji autocomplete
- **Markdown Emoji** - :smile: syntax support
- **Mermaid diagrams Support** - Diagram rendering
- **Excalidraw** - Whiteboard integration
- **VSCode PDF Viewing** - PDF viewing
- **Project Manager** - Workspace switching
- **Markdown Extended** - Extended syntax
- **GitDoc** - Automatic git commits
- **Markdown Footnotes** - Footnote support
- **Todo Tree** - TODO scanning

## Foam vs Obsidian

Similarities:
- Same wikilink syntax [[note]]
- Same embed syntax ![[note]]
- Same markdown base

Differences:
- Foam uses VS Code instead of dedicated app
- Foam has fewer plugins but more robust core
- Foam is Git-native from the start
- Foam uses standard markdown files
- Foam's configuration is in .vscode/settings.json

## Inspiration

Foam was inspired by Roam Research and Zettelkasten methodology.

Foam builds on Visual Studio Code, GitHub, and recommended extensions.

License: MIT

### references/tags.md

# Tags in Foam

Source: https://foamnotes.com/user/features/tags

Tags provide flexible categorization and organization for your notes beyond wikilinks and folders.

## Inline Tags

Add tags directly in note content:

```markdown
# Machine Learning Fundamentals

This covers basic algorithms and applications.

#machine-learning #data-science #algorithms #beginner
```

## Front Matter Tags

Add tags in YAML front matter:

```markdown
---
tags: [machine-learning, data-science, algorithms, beginner]
---
```

## Hierarchical Tags

Create tag hierarchies using forward slashes:

```markdown
#programming/languages/python
#programming/frameworks/react
#work/projects/website-redesign
#personal/health/exercise
```

## Autocompletion

Typing # shows existing tags. In front matter, use Ctrl+Space for tag suggestions.

## Tag Explorer

Use the Tag Explorer panel in VS Code's sidebar to:

- Browse hierarchical tag structure
- Filter by tag names
- Click tags to see all associated notes
- View tag usage counts
- Search for tags (click the search icon or use "Foam: Search Tag" command)

Tags also appear in the graph-view with customizable colors.

## Tag Search

Search for all occurrences of a tag across your workspace:

- Use the command palette: "Foam: Search Tag"
- Or click the search icon next to a tag in the Tag Explorer panel

Results appear in VS Code's search panel where you can navigate between matches.

**Known limitation**: This command leverages VS Code's search capability, so it's constrained by its use of regular expressions. The search is best-effort and some false search results might show up.

## Custom Tag Styling

Customize tag appearance in markdown preview by adding CSS:

1. Create `.foam/css/custom-tag-style.css`
2. Add CSS targeting `.foam-tag` class:

```css
.foam-tag {
  color: #ffffff;
  background-color: #000000;
}
```

3. Update `.vscode/settings.json`:

```json
{
  "markdown.styles": [".foam/css/custom-tag-style.css"]
}
```

## Tags vs Backlinks

Some users prefer `[[book]]` backlinks instead of `#book` tags for categorization. Both approaches work - choose what fits your workflow.

- **Tags**: Good for lightweight categorization, filtering, and quick organization
- **Backlinks**: Good for building conceptual relationships and hub notes

## Related

- backlinks.md - Using backlinks for reference lists
- graph-view.md - Visualizing tags

### references/templates.md

# Templates in Foam

Source: https://foamnotes.com/user/features/templates

Foam supports note templates which let you customize the starting content of your notes instead of always starting from an empty note.

## Quickstart

### Getting Starter Templates

The foam-notes skill includes official Foam starter templates:

```bash
python3 scripts/init_templates.py
```

This copies these templates to your workspace's `.foam/templates/`:

- **new-note.md** — Default template for new notes
- **daily-note.md** — Daily notes template (saves to journal/)
- **your-first-template.md** — Example demonstrating VS Code snippet syntax

See `init_templates.py --list` for details on each template.

### Creating Templates Manually

For simple templates:
- Run the "Foam: Create New Template" command from the command palette
- OR manually create a regular .md file in the `.foam/templates` directory

For smart templates:
- Create a .js file in the `.foam/templates` directory (see JavaScript Templates section)

### Using Templates

To create a note from a template:
- Run the "Foam: Create New Note From Template" command and follow the instructions. Don't worry if you've not created a template yet! You'll be prompted to create a new simple template if none exist.
- OR run the "Foam: Create New Note" command, which uses the special default template (`.foam/templates/new-note.md` or `.foam/templates/new-note.js`, if it exists)

## Special templates

### Default template

The default template is used by the "Foam: Create New Note" command. Foam will look for these templates in order:

- `.foam/templates/new-note.js` (JavaScript template)
- `.foam/templates/new-note.md` (Markdown template)

Customize this template to contain content that you want included every time you create a note.

### Default daily note template

The daily note template is used when creating daily notes (e.g. by using "Foam: Open Daily Note"). Foam will look for these templates in order:

- `.foam/templates/daily-note.js` (JavaScript template)
- `.foam/templates/daily-note.md` (Markdown template)

For a simple markdown template, it is recommended to define the YAML Front-Matter similar to the following:

```yaml
---
type: daily-note
---
```

## Markdown Templates

### Variables

Markdown templates can use all VS Code Snippet variables plus Foam-specific ones:

| Variable | Description |
|----------|-------------|
| `FOAM_SELECTED_TEXT` | Text selected when creating note (replaced with wikilink) |
| `FOAM_TITLE` | Note title (prompts if used) |
| `FOAM_TITLE_SAFE` | File-safe title |
| `FOAM_SLUG` | Sluggified title |
| `FOAM_CURRENT_DIR` | Current editor's directory |

### FOAM_DATE_* Variables

Prefer these over VS Code's datetime variables:

| Variable | Description |
|----------|-------------|
| `FOAM_DATE_YEAR` | 4-digit year (e.g., 2025) |
| `FOAM_DATE_MONTH` | 2-digit month (e.g., 09) |
| `FOAM_DATE_WEEK` | ISO 8601 week number |
| `FOAM_DATE_WEEK_YEAR` | Year of ISO week |
| `FOAM_DATE_DAY_ISO` | ISO weekday (1=Monday, 7=Sunday) |
| `FOAM_DATE_DATE` | Day of month (e.g., 15) |
| `FOAM_DATE_DAY_NAME` | Full weekday name |
| `FOAM_DATE_DAY_NAME_SHORT` | Short weekday name |
| `FOAM_DATE_HOUR`, `MINUTE`, `SECOND` | Time components |
| `FOAM_DATE_SECONDS_UNIX` | Unix timestamp |

### Template Metadata

Add metadata in YAML frontmatter:

```markdown
---
foam_template:
  name: My Note Template
  description: This is my note template
  filepath: 'journal/$FOAM_TITLE.md'
---
```

**filepath patterns:**
- `$FOAM_CURRENT_DIR/$FOAM_SLUG.md` - Current directory
- `/$FOAM_SLUG.md` - Workspace root
- `$FOAM_CURRENT_DIR/meetings/$FOAM_SLUG.md` - Subdirectory

## JavaScript Templates

JavaScript templates create smart, context-aware notes.

### When to Use

- Create different structures based on date/time
- Adapt based on creation context
- Automatically find and link related notes
- Generate content based on workspace structure
- Implement complex logic

### Basic Structure

```javascript
async function createNote({ trigger, foam, resolver, foamDate }) {
  const today = dayjs();
  const formattedDay = today.format('YYYY-MM-DD');

  let content = `# Daily Note - ${formattedDay}

## Today's focus
-

## Notes
-
`;

  return {
    content,
    filepath: `/daily-notes/${formattedDay}.md`,
  };
}

module.exports = createNote;
```

### Result Format

```javascript
return {
  content: '# My Note\n\nContent here...',  // Required
  filepath: 'custom-folder/my-note.md',       // Required
};
```

### Security

- ✅ Can only run from trusted VS Code workspaces
- ✅ Can access Foam workspace and utilities
- ✅ Can use standard JavaScript features
- ✅ Have a 30-second execution timeout
- ❌ Cannot access file system directly
- ❌ Cannot make network requests
- ❌ Cannot access Node.js modules

### Example: Smart Meeting Notes

```javascript
async function createNote({ trigger, foam, resolver }) {
  const title = (await resolver.resolveFromName('FOAM_TITLE')) || 'Meeting';
  const today = dayjs();
  const isStandup = title.toLowerCase().includes('standup');
  const isReview = title.toLowerCase().includes('review');

  let template = `# ${title} - ${today.format('YYYY-MM-DD')}\n\n`;

  if (isStandup) {
    template += `## What I did yesterday\n-\n\n## What I'm doing today\n-\n\n## Blockers\n-\n`;
  } else if (isReview) {
    template += `## What went well\n-\n\n## What could be improved\n-\n\n## Action items\n- [ ]\n`;
  } else {
    template += `## Agenda\n-\n\n## Notes\n-\n\n## Action items\n- [ ]\n`;
  }

  return {
    content: template,
    filepath: `/meetings/${title}.md`,
  };
}
```

## Related

- daily-notes.md - Daily note templates

### references/wikilinks.md

# Wikilinks in Foam

Source: https://foamnotes.com/user/features/wikilinks

Wikilinks are internal links that connect files in your knowledge base using [[double bracket]] syntax.

## Creating Wikilinks

- Type [[ and start typing a note name
- Select from autocomplete and press Tab
- Navigate with Ctrl+Click (Cmd+Click on Mac) or F12
- Create new notes by clicking on non-existent wikilinks

Example: `[[graph-view]]`

## Placeholders

Wikilinks to non-existent files create [[placeholder]] links, styled differently to show they need files created. They're useful for planning your knowledge structure.

View placeholders in the graph with Foam: Show Graph command or in the Placeholders panel.

## Section Links

Link to specific sections using `[[note-name#Section Title]]` syntax. Foam provides autocomplete for section titles.

Examples:

- External file: `[link text](other-file.md#section-name)`
- Same document: `[link text](#section-name)`

## Markdown Compatibility

Foam can automatically generate link-reference-definitions at the bottom of files to make wikilinks compatible with standard Markdown processors.

## Embeds

Include content from other notes using the embed syntax:

```markdown
![[note-name]]
```

This embeds the full content of another note within the current note.

## Technical Details

See foam-file-format.md for technical details on how Foam processes wikilinks.

## Related

- templates.md - Creating new notes
- link-reference-definition-improvements.md - Current limitations


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hegghammer",
  "slug": "foam-notes",
  "displayName": "Foam Notes",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1771882254632,
    "commit": "https://github.com/openclaw/skills/commit/2cf6229cef9c587a10637f1645390611ce61f80c"
  },
  "history": [
    {
      "version": "1.0.2",
      "publishedAt": 1770855121903,
      "commit": "https://github.com/openclaw/skills/commit/f48599ee3fb2fb4e25ec603bb1b4c92b189cacfd"
    }
  ]
}
```

### config.json

```json
{
  "foam_root": "",
  "default_template": "new-note",
  "default_notes_folder": "notes",
  "daily_note_folder": "journals",
  "author": "",
  "wikilinks": {
    "title_stopwords": [],
    "suffixes": [],
    "min_length": 3
  },
  "tags": {
    "editorial_stopwords": ["notes", "note", "foam", "markdown", "file", "page", "section"]
  }
}
```

### scripts/create_note.py

```python
#!/usr/bin/env python3
"""
Create a new Foam note from a template.

Usage:
    python3 create_note.py <title> [--template TEMPLATE] [--dir DIRECTORY]

Examples:
    python3 create_note.py "My New Idea"
    python3 create_note.py "Meeting Notes" --template meeting
    python3 create_note.py "Research Topic" --dir research/
"""

import argparse
import os
import re
import sys
from datetime import datetime
from pathlib import Path

from foam_config import (
    load_config,
    get_foam_root,
    get_default_template,
    get_default_notes_folder,
    slugify,
)


def get_default_template_content() -> str:
    """Return default note template content with Foam-compliant YAML frontmatter."""
    return """---
title: {title}
date: {date}
tags: []
---

# {title}

"""


def get_daily_template() -> str:
    """Return daily note template with Foam-compliant YAML frontmatter."""
    return """---
title: Daily Note - {date}
date: {date}
tags: [daily]
---

# {date}

## Tasks

- [ ]

## Notes

"""


def extract_template_content(template_text: str) -> str:
    """
    Extract note content from a template file, stripping only foam_template metadata.

    Template files have a foam_template: section that should not appear in
    generated notes, but all other frontmatter should be preserved.
    This function removes only the foam_template section and keeps the rest.
    """
    lines = template_text.split("\n")

    # Check if this is a template file with frontmatter
    if len(lines) >= 3 and lines[0] == "---":
        # Find the end of the frontmatter section
        end_idx = -1
        has_foam_template = False

        for i, line in enumerate(lines[1:], start=1):
            if line == "---":
                end_idx = i
                break
            if line.strip().startswith("foam_template:"):
                has_foam_template = True

        # If we found foam_template in the frontmatter, rebuild without it
        if has_foam_template and end_idx > 0:
            # Extract the frontmatter lines (excluding --- markers)
            frontmatter_lines = lines[1:end_idx]
            # Filter out foam_template and its nested content
            filtered_frontmatter = []
            in_foam_template = False

            for line in frontmatter_lines:
                if line.strip().startswith("foam_template:"):
                    in_foam_template = True
                    continue
                if in_foam_template:
                    # Check if this line is still part of foam_template (indented)
                    if (
                        line.strip()
                        and not line.startswith(" ")
                        and not line.startswith("\t")
                    ):
                        # This is a new top-level key, not part of foam_template
                        in_foam_template = False
                        filtered_frontmatter.append(line)
                    # Otherwise skip (it's part of foam_template)
                    continue
                filtered_frontmatter.append(line)

            # Get the content after frontmatter
            content_lines = lines[end_idx + 1 :]
            content = "\n".join(content_lines).strip()

            # Rebuild the note with filtered frontmatter
            if filtered_frontmatter:
                result = (
                    "---\n" + "\n".join(filtered_frontmatter) + "\n---\n\n" + content
                )
            else:
                result = content
            return result

    # No foam_template metadata or no frontmatter, return as-is
    return template_text


def add_frontmatter_if_missing(content: str, title: str, date_str: str) -> str:
    """
    Add Foam-compliant YAML frontmatter if the content doesn't already have it.

    Args:
        content: The note content
        title: The note title
        date_str: The date string

    Returns:
        Content with proper frontmatter
    """
    # Check if content already has frontmatter
    if content.strip().startswith("---"):
        return content

    # Add frontmatter
    frontmatter = f"""---
title: {title}
date: {date_str}
tags: []
---

"""
    return frontmatter + content


def create_note(
    title: str,
    template: str = None,
    output_dir: Path = None,
    foam_root: Path = None,
    config: dict = None,
):
    """Create a new Foam note."""
    if config is None:
        config = load_config()

    if foam_root is None:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print(
            "Error: Not in a Foam workspace. Could not find .foam directory.",
            file=sys.stderr,
        )
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    # Determine output directory
    if output_dir is None:
        output_dir = foam_root
    elif not output_dir.is_absolute():
        output_dir = foam_root / output_dir

    output_dir.mkdir(parents=True, exist_ok=True)

    # Generate filename
    slug = slugify(title)
    date_str = datetime.now().strftime("%Y-%m-%d")
    filename = f"{slug}.md"
    filepath = output_dir / filename

    # Check for existing file
    counter = 1
    original_filepath = filepath
    while filepath.exists():
        filename = f"{slug}-{counter}.md"
        filepath = output_dir / filename
        counter += 1

    # Prepare template content
    if template == "daily":
        content = get_daily_template().format(date=date_str, title=title)
    elif template:
        # Try to load custom template
        template_path = foam_root / ".foam" / "templates" / f"{template}.md"
        if template_path.exists():
            raw_content = template_path.read_text()
            # Extract actual content (strip template metadata)
            content = extract_template_content(raw_content)
            # Replace variables
            content = content.replace("$FOAM_TITLE", title)
            content = content.replace("${FOAM_TITLE}", title)
            content = content.replace("$FOAM_SLUG", slug)
            content = content.replace("$FOAM_DATE_YEAR", datetime.now().strftime("%Y"))
            content = content.replace(
                "${FOAM_DATE_YEAR}", datetime.now().strftime("%Y")
            )
            content = content.replace("$FOAM_DATE_MONTH", datetime.now().strftime("%m"))
            content = content.replace(
                "${FOAM_DATE_MONTH}", datetime.now().strftime("%m")
            )
            content = content.replace("$FOAM_DATE_DATE", datetime.now().strftime("%d"))
            content = content.replace(
                "${FOAM_DATE_DATE}", datetime.now().strftime("%d")
            )
            # Replace time variables
            now = datetime.now()
            content = content.replace("$CURRENT_HOUR", now.strftime("%H"))
            content = content.replace("$CURRENT_MINUTE", now.strftime("%M"))
            content = content.replace("$CURRENT_SECOND", now.strftime("%S"))
            # Handle shell-style variables like $1, $2, etc. - replace with empty
            content = re.sub(r"\$\d+", "", content)
            # Ensure proper frontmatter
            content = add_frontmatter_if_missing(content, title, date_str)
        else:
            print(
                f"Warning: Template '{template}' not found. Using default.",
                file=sys.stderr,
            )
            content = get_default_template_content().format(title=title, date=date_str)
    else:
        # No template specified - check for default template first
        default_template_path = foam_root / ".foam" / "templates" / "new-note.md"
        if default_template_path.exists():
            raw_content = default_template_path.read_text()
            # Extract actual content (strip template metadata)
            content = extract_template_content(raw_content)
            # Replace variables
            content = content.replace("$FOAM_TITLE", title)
            content = content.replace("${FOAM_TITLE}", title)
            content = content.replace("$FOAM_SLUG", slug)
            content = content.replace("$FOAM_DATE_YEAR", datetime.now().strftime("%Y"))
            content = content.replace(
                "${FOAM_DATE_YEAR}", datetime.now().strftime("%Y")
            )
            content = content.replace("$FOAM_DATE_MONTH", datetime.now().strftime("%m"))
            content = content.replace(
                "${FOAM_DATE_MONTH}", datetime.now().strftime("%m")
            )
            content = content.replace("$FOAM_DATE_DATE", datetime.now().strftime("%d"))
            content = content.replace(
                "${FOAM_DATE_DATE}", datetime.now().strftime("%d")
            )
            # Replace time variables
            now = datetime.now()
            content = content.replace("$CURRENT_HOUR", now.strftime("%H"))
            content = content.replace("$CURRENT_MINUTE", now.strftime("%M"))
            content = content.replace("$CURRENT_SECOND", now.strftime("%S"))
            # Handle shell-style variables like $1, $2, etc. - replace with empty
            content = re.sub(r"\$\d+", "", content)
            # Ensure proper frontmatter
            content = add_frontmatter_if_missing(content, title, date_str)
        else:
            # Fall back to hardcoded default
            content = get_default_template_content().format(title=title, date=date_str)

    # Write the file
    filepath.write_text(content)
    print(f"Created: {filepath.relative_to(foam_root)}")
    return filepath


def main():
    parser = argparse.ArgumentParser(description="Create a new Foam note")
    parser.add_argument("title", help="Note title")
    parser.add_argument(
        "--template", "-t", help="Template name (from .foam/templates/)"
    )
    parser.add_argument("--dir", "-d", help="Output directory (relative to Foam root)")
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    config = load_config()

    # Get foam root with priority: CLI arg > config > auto-detect
    foam_root = None
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    # Use default template from config if not specified
    template = args.template
    if not template:
        template = get_default_template(config)

    # Use default notes folder from config if --dir not specified
    output_dir = None
    if args.dir:
        output_dir = Path(args.dir)
    else:
        notes_folder = get_default_notes_folder(config)
        if notes_folder:
            output_dir = Path(notes_folder)

    create_note(args.title, template, output_dir, foam_root, config)


if __name__ == "__main__":
    main()
```

### scripts/daily_note.py

```python
#!/usr/bin/env python3
"""
Create daily notes in Foam.

Usage:
    python3 daily_note.py
    python3 daily_note.py --template custom-template
    python3 daily_note.py --date 2024-01-15

Examples:
    python3 daily_note.py              # Create/open today's note
    python3 daily_note.py --yesterday   # Create yesterday's note
    python3 daily_note.py --tomorrow    # Create tomorrow's note
    python3 daily_note.py --print-path  # Print path without creating
"""

import argparse
import sys
from datetime import datetime, timedelta
from pathlib import Path

from foam_config import load_config, get_foam_root, get_daily_note_folder


def extract_template_content(template_text: str) -> str:
    """
    Extract note content from a template file, stripping template metadata.

    Template files have a foam_template: section that should not appear in
    generated notes. This function removes that section and returns the
    actual content with proper YAML frontmatter.
    """
    lines = template_text.split("\n")

    # Check if this is a template file with foam_template metadata
    if len(lines) >= 3 and lines[0] == "---":
        # Find the end of the foam_template section
        end_idx = -1
        in_foam_template = False

        for i, line in enumerate(lines[1:], start=1):
            if line == "---":
                end_idx = i
                break
            if line.strip().startswith("foam_template:"):
                in_foam_template = True

        # If we found a foam_template section, extract content after it
        if in_foam_template and end_idx > 0:
            content = "\n".join(lines[end_idx + 1 :]).strip()
            return content

    # No foam_template metadata, return as-is
    return template_text


def get_daily_note_path(
    foam_root: Path, date: datetime, daily_folder: str = "journals"
) -> Path:
    """Get the path for a daily note."""
    # Default: journals/yyyy-mm-dd.md or custom folder from config
    journals_dir = foam_root / daily_folder
    if not journals_dir.exists():
        journals_dir = foam_root  # Fallback to root

    filename = date.strftime("%Y-%m-%d") + ".md"
    return journals_dir / filename


def get_default_daily_template(date: datetime) -> str:
    """Return default daily note template."""
    date_str = date.strftime("%Y-%m-%d")
    day_name = date.strftime("%A")

    return f"""# {date_str} - {day_name}

## Tasks

- [ ]

## Notes

## Journal

"""


def create_daily_note(
    filepath: Path, date: datetime, template: str = None, foam_root: Path = None
):
    """Create a daily note if it doesn't exist."""
    if filepath.exists():
        return False

    # Try to load custom template
    if template and foam_root:
        template_path = foam_root / ".foam" / "templates" / f"{template}.md"
        if template_path.exists():
            content = template_path.read_text()
            # Replace variables
            content = content.replace("$FOAM_DATE_YEAR", date.strftime("%Y"))
            content = content.replace("$FOAM_DATE_MONTH", date.strftime("%m"))
            content = content.replace("$FOAM_DATE_DATE", date.strftime("%d"))
            content = content.replace("$FOAM_DATE_DAY_NAME", date.strftime("%A"))
            content = content.replace("$FOAM_DATE_DAY_NAME_SHORT", date.strftime("%a"))
        else:
            print(
                f"Warning: Template '{template}' not found. Using default.",
                file=sys.stderr,
            )
            content = get_default_daily_template(date)
    else:
        # No template specified - check for default daily template first
        default_template_path = foam_root / ".foam" / "templates" / "daily-note.md"
        if default_template_path.exists():
            raw_content = default_template_path.read_text()
            # Extract actual content (strip template metadata)
            content = extract_template_content(raw_content)
            # Replace variables
            content = content.replace("$FOAM_DATE_YEAR", date.strftime("%Y"))
            content = content.replace("${FOAM_DATE_YEAR}", date.strftime("%Y"))
            content = content.replace("$FOAM_DATE_MONTH", date.strftime("%m"))
            content = content.replace("${FOAM_DATE_MONTH}", date.strftime("%m"))
            content = content.replace("$FOAM_DATE_DATE", date.strftime("%d"))
            content = content.replace("${FOAM_DATE_DATE}", date.strftime("%d"))
            content = content.replace("$FOAM_DATE_DAY_NAME", date.strftime("%A"))
            content = content.replace("$FOAM_DATE_DAY_NAME_SHORT", date.strftime("%a"))
        else:
            # Fall back to hardcoded default
            content = get_default_daily_template(date)

    # Ensure directory exists
    filepath.parent.mkdir(parents=True, exist_ok=True)

    # Write file
    filepath.write_text(content)
    return True


def main():
    parser = argparse.ArgumentParser(description="Create daily notes")
    parser.add_argument("--date", "-d", help="Specific date (YYYY-MM-DD)")
    parser.add_argument(
        "--template", "-t", help="Template name (from .foam/templates/)"
    )
    parser.add_argument(
        "--yesterday", "-y", action="store_true", help="Create yesterday's note"
    )
    parser.add_argument(
        "--tomorrow", "-T", action="store_true", help="Create tomorrow's note"
    )
    parser.add_argument(
        "--print-path", "-p", action="store_true", help="Print path and exit"
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    config = load_config()

    # Get foam root with priority: CLI arg > config > auto-detect
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    # Determine date
    if args.yesterday:
        date = datetime.now() - timedelta(days=1)
    elif args.tomorrow:
        date = datetime.now() + timedelta(days=1)
    elif args.date:
        try:
            date = datetime.strptime(args.date, "%Y-%m-%d")
        except ValueError:
            print("Error: Date must be in YYYY-MM-DD format", file=sys.stderr)
            sys.exit(1)
    else:
        date = datetime.now()

    # Get daily note folder from config
    daily_folder = get_daily_note_folder(config)

    # Get filepath
    filepath = get_daily_note_path(foam_root, date, daily_folder)

    # Print path and exit if requested
    if args.print_path:
        print(filepath)
        return

    # Create if needed
    created = create_daily_note(filepath, date, args.template, foam_root)

    if created:
        print(f"Created: {filepath.relative_to(foam_root)}")
    elif filepath.exists():
        print(f"Exists: {filepath.relative_to(foam_root)}")
    else:
        print(
            f"Error: Could not create {filepath.relative_to(foam_root)}",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
```

### scripts/delete_note.py

```python
#!/usr/bin/env python3
"""
Delete a note from a Foam workspace with optional backup and backlink handling.

Usage:
    python3 delete_note.py <note-name>
    python3 delete_note.py "My Note" --backup
    python3 delete_note.py "My Note" --fix-links --force

Examples:
    python3 delete_note.py "Old Note"                    # Interactive deletion
    python3 delete_note.py "Old Note" --force              # Skip confirmation
    python3 delete_note.py "Old Note" --backup             # Move to .foam/trash/
    python3 delete_note.py "Old Note" --fix-links          # Remove wikilinks from other notes
"""

import argparse
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

from foam_config import load_config, get_foam_root, slugify


def find_note(target: str, foam_root: Path) -> Path:
    """Find a note by name or filename."""
    target_stem = target.replace(".md", "")
    target_slug = slugify(target_stem)

    # Try exact match first
    exact_path = foam_root / f"{target_stem}.md"
    if exact_path.exists():
        return exact_path

    # Try slugified match
    slug_path = foam_root / f"{target_slug}.md"
    if slug_path.exists():
        return slug_path

    # Search all markdown files (case-insensitive and slugified)
    for md_file in foam_root.rglob("*.md"):
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        # Match by original stem or slugified stem
        if md_file.stem.lower() == target_stem.lower():
            return md_file
        if slugify(md_file.stem) == target_slug:
            return md_file

    return None


def find_backlinks(target: str, foam_root: Path) -> list:
    """Find all notes that link to the target note."""
    target_stem = target.replace(".md", "").lower()
    backlinks = []

    # Pattern to match wikilinks to this note
    patterns = [
        rf"\[\[{re.escape(target_stem)}\]\]",
        rf"\[\[{re.escape(target_stem)}#[^\]]+\]\]",
        rf"\[\[{re.escape(target_stem)}\|[^\]]+\]\]",
    ]

    for md_file in foam_root.rglob("*.md"):
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        try:
            content = md_file.read_text()
            for pattern in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    backlinks.append(md_file)
                    break
        except Exception:
            continue

    return backlinks


def remove_wikilinks(target: str, foam_root: Path, backlinks: list) -> int:
    """Remove all wikilinks to the target note from other notes."""
    target_stem = target.replace(".md", "").lower()
    removed_count = 0

    # Pattern to match wikilinks with optional section or alias
    pattern = rf"\[\[{re.escape(target_stem)}(?:#[^\]]+)?(?:\|[^\]]+)?\]\]"

    for backlink_file in backlinks:
        try:
            content = backlink_file.read_text()
            original_content = content

            # Remove the wikilinks (keep the surrounding text)
            content = re.sub(
                pattern, target_stem.replace("-", " "), content, flags=re.IGNORECASE
            )

            if content != original_content:
                backlink_file.write_text(content)
                removed_count += 1
        except Exception as e:
            print(f"Warning: Could not update {backlink_file}: {e}", file=sys.stderr)

    return removed_count


def backup_note(note_path: Path, foam_root: Path) -> Path:
    """Move note to .foam/trash/ with timestamp."""
    trash_dir = foam_root / ".foam" / "trash"
    trash_dir.mkdir(parents=True, exist_ok=True)

    # Create timestamped filename to avoid collisions
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"{note_path.stem}_{timestamp}.md"
    backup_path = trash_dir / backup_name

    shutil.move(str(note_path), str(backup_path))
    return backup_path


def delete_note(
    target: str,
    foam_root: Path,
    backup: bool = False,
    fix_links: bool = False,
    force: bool = False,
) -> bool:
    """Delete a note with optional backup and backlink handling."""

    # Find the note
    note_path = find_note(target, foam_root)
    if note_path is None:
        print(f"Error: Note '{target}' not found.", file=sys.stderr)
        return False

    # Check for backlinks
    backlinks = find_backlinks(note_path.stem, foam_root)

    # Show info and confirm unless --force
    if not force:
        print(f"Note to delete: {note_path.relative_to(foam_root)}")
        print(f"Backlinks found: {len(backlinks)} note(s) link to this note")

        if backlinks:
            print("\nNotes that will be affected:")
            for bl in backlinks[:10]:
                print(f"  - {bl.relative_to(foam_root)}")
            if len(backlinks) > 10:
                print(f"  ... and {len(backlinks) - 10} more")

        print(
            f"\nBackup: {'Yes (.foam/trash/)' if backup else 'No (permanent deletion)'}"
        )
        print(
            f"Fix links: {'Yes (remove wikilinks)' if fix_links else 'No (leave links as-is)'}"
        )

        response = input("\nProceed with deletion? [y/N]: ").strip().lower()
        if response not in ("y", "yes"):
            print("Deletion cancelled.")
            return False

    # Fix links if requested
    if fix_links and backlinks:
        count = remove_wikilinks(note_path.stem, foam_root, backlinks)
        print(f"Removed wikilinks from {count} note(s).")

    # Delete or backup
    if backup:
        backup_path = backup_note(note_path, foam_root)
        print(f"Backed up to: {backup_path.relative_to(foam_root)}")
    else:
        note_path.unlink()

    print(f"Deleted: {note_path.relative_to(foam_root)}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Delete a note from a Foam workspace")
    parser.add_argument("target", help="Note name or filename to delete")
    parser.add_argument(
        "--backup",
        "-b",
        action="store_true",
        help="Move to .foam/trash/ instead of permanent deletion",
    )
    parser.add_argument(
        "--fix-links",
        "-f",
        action="store_true",
        help="Remove wikilinks from other notes that point to this one",
    )
    parser.add_argument("--force", action="store_true", help="Skip confirmation prompt")
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    # Get foam root
    config = load_config()
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    # Delete the note
    success = delete_note(
        args.target, foam_root, args.backup, args.fix_links, args.force
    )

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

### scripts/find_backlinks.py

```python
#!/usr/bin/env python3
"""
Find all notes that link to a given note (backlinks).

Usage:
    python3 find_backlinks.py <note-name>
    python3 find_backlinks.py "My Note" --format json

Examples:
    python3 find_backlinks.py "Machine Learning"
    python3 find_backlinks.py ml-basics --format markdown
"""

import argparse
import json
import re
import sys
from pathlib import Path

from foam_config import load_config, get_foam_root


def find_backlinks(target: str, foam_root: Path) -> list:
    """Find all notes that link to the target note."""
    target = target.replace(".md", "")  # Remove extension if present

    # Wikilink patterns to match
    patterns = [
        rf"\[\[{re.escape(target)}\]\]",  # [[Target]]
        rf"\[\[{re.escape(target)}#[^\]]+\]\]",  # [[Target#Section]]
        rf"\[([^\]]+)\]\({re.escape(target)}\.md\)",  # [text](Target.md)
    ]

    backlinks = []

    # Scan all markdown files
    for md_file in foam_root.rglob("*.md"):
        # Skip certain directories
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        try:
            content = md_file.read_text()
            for pattern in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    backlinks.append(
                        {
                            "file": str(md_file.relative_to(foam_root)),
                            "title": extract_title(content) or md_file.stem,
                        }
                    )
                    break
        except Exception as e:
            print(f"Warning: Could not read {md_file}: {e}", file=sys.stderr)

    return backlinks


def extract_title(content: str) -> str:
    """Extract title from markdown content."""
    lines = content.split("\n")
    for line in lines[:10]:  # Check first 10 lines
        if line.startswith("# "):
            return line[2:].strip()
    return None


def format_markdown(backlinks: list, target: str) -> str:
    """Format backlinks as markdown list."""
    if not backlinks:
        return f"No backlinks found for '[[{target}]]'"

    lines = [f"# Backlinks to [[{target}]]", ""]
    lines.append(f"Found {len(backlinks)} note(s) that link to this:")
    lines.append("")

    for link in backlinks:
        lines.append(f"- [[{link['file'].replace('.md', '')}]] — {link['title']}")

    return "\n".join(lines)


def format_json(backlinks: list) -> str:
    """Format backlinks as JSON."""
    return json.dumps(backlinks, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Find backlinks to a note")
    parser.add_argument("target", help="Target note name (without .md)")
    parser.add_argument(
        "--format",
        "-f",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format",
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    config = load_config()

    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    backlinks = find_backlinks(args.target, foam_root)

    if args.format == "json":
        print(format_json(backlinks))
    else:
        print(format_markdown(backlinks, args.target))


if __name__ == "__main__":
    main()
```

### scripts/foam_config.py

```python
#!/usr/bin/env python3
"""
Configuration loader for Foam notes skill.

Usage:
    from foam_config import load_config, get_foam_root

    config = load_config()
    foam_root = get_foam_root(cli_path=None, config=config)
"""

import json
import os
import re
import unicodedata
from pathlib import Path


def slugify(text: str) -> str:
    """
    Convert title to file-safe slug.

    Rules:
    - Unicode characters transliterated to ASCII (e.g., café → cafe)
    - Lowercase only
    - Spaces replaced with dashes
    - Special characters removed (', &, etc.)
    - Multiple dashes/spaces collapsed to single dash
    """
    # First, transliterate Unicode to ASCII using NFKD normalization
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")

    text = text.lower().strip()
    text = re.sub(
        r"[^\w\s-]", "", text
    )  # Remove special chars except word chars, whitespace, and dashes
    text = re.sub(
        r"[-\s]+", "-", text
    )  # Replace spaces and multiple dashes with single dash
    text = text.strip("-")  # Remove leading/trailing dashes
    return text


def get_skill_dir() -> Path:
    """Get the skill directory path."""
    # This script is in scripts/, skill root is parent
    return Path(__file__).parent.parent


def load_config() -> dict:
    """Load config.json from skill directory."""
    skill_dir = get_skill_dir()
    config_path = skill_dir / "config.json"

    default_config = {
        "foam_root": "",
        "default_template": "",
        "default_notes_folder": "",
        "daily_note_folder": "journals",
        "author": "",
        "editor": "code",
        "wikilinks": {
            "title_stopwords": [],
            "suffixes": [],
            "min_length": 3,
        },
        "tags": {
            "editorial_stopwords": [],
        },
    }

    if config_path.exists():
        try:
            with open(config_path) as f:
                user_config = json.load(f)
            # Deep merge: nested dicts are merged, not replaced
            merged = {**default_config}
            for k, v in user_config.items():
                if isinstance(v, dict) and isinstance(merged.get(k), dict):
                    merged[k] = {**merged[k], **v}
                else:
                    merged[k] = v
            return merged
        except (json.JSONDecodeError, IOError) as e:
            print(
                f"Warning: Could not load config.json: {e}",
                file=__import__("sys").stderr,
            )
            return default_config

    return default_config


def save_config(config: dict) -> None:
    """Save config to config.json."""
    skill_dir = get_skill_dir()
    config_path = skill_dir / "config.json"

    try:
        with open(config_path, "w") as f:
            json.dump(config, f, indent=2)
    except IOError as e:
        print(f"Error: Could not save config.json: {e}", file=__import__("sys").stderr)


def find_foam_root_auto(start_dir: Path = None) -> Path:
    """Auto-detect Foam workspace by looking for .foam or .vscode."""
    if start_dir is None:
        start_dir = Path.cwd()

    current = start_dir.resolve()
    while current != current.parent:
        if (current / ".foam").exists() or (current / ".vscode").exists():
            return current
        current = current.parent

    return None


def get_foam_root(cli_path: str = None, config: dict = None) -> Path:
    """
    Get Foam workspace root using priority order:
    1. CLI argument
    2. FOAM_WORKSPACE env var
    3. config.json foam_root
    4. Auto-detect
    5. Current directory (fallback)
    """
    # 1. CLI argument
    if cli_path:
        path = Path(cli_path).expanduser().resolve()
        if path.exists():
            return path
        else:
            print(
                f"Warning: Specified foam_root does not exist: {path}",
                file=__import__("sys").stderr,
            )

    # 2. Environment variable
    env_path = os.environ.get("FOAM_WORKSPACE")
    if env_path:
        path = Path(env_path).expanduser().resolve()
        if path.exists():
            return path

    # 3. Config file
    if config is None:
        config = load_config()

    if config.get("foam_root"):
        path = Path(config["foam_root"]).expanduser().resolve()
        if path.exists():
            return path

    # 4. Auto-detect
    auto = find_foam_root_auto()
    if auto:
        return auto

    # 5. Current directory
    return Path.cwd()


def get_daily_note_folder(config: dict = None) -> str:
    """Get daily notes folder name."""
    if config is None:
        config = load_config()

    return config.get("daily_note_folder", "journals")


def get_default_notes_folder(config: dict = None) -> str:
    """Get default notes folder for new notes (empty = root)."""
    if config is None:
        config = load_config()

    return config.get("default_notes_folder", "")


def get_default_template(config: dict = None) -> str:
    """Get default template name."""
    if config is None:
        config = load_config()

    return config.get("default_template", "")


def get_author(config: dict = None) -> str:
    """Get author name for note creation."""
    if config is None:
        config = load_config()

    return config.get("author", "")


def get_wikilink_config(config: dict = None) -> dict:
    """Get wikilink-related configuration.

    Returns dict with keys:
        title_stopwords: list[str] — note titles to never match as wikilinks
        suffixes: list[str] — filename suffixes whose base stem should also
            be registered as a match key (e.g. ["-hub"] means icedrive-hub.md
            also matches "icedrive" in prose)
        min_length: int — minimum key length to consider
    """
    if config is None:
        config = load_config()

    wl = config.get("wikilinks", {})
    return {
        "title_stopwords": wl.get("title_stopwords", []),
        "suffixes": wl.get("suffixes", []),
        "min_length": wl.get("min_length", 3),
    }


def get_tags_config(config: dict = None) -> dict:
    """Get tag-related configuration.

    Returns dict with keys:
        editorial_stopwords: list[str] — domain-specific words to exclude
            from tag suggestions (in addition to NLP stopwords)
    """
    if config is None:
        config = load_config()

    tc = config.get("tags", {})
    return {
        "editorial_stopwords": tc.get("editorial_stopwords", []),
    }


# ============================================================================
# Error Handling and YAML Validation Helpers
# ============================================================================


def validate_yaml(content: str) -> tuple[bool, str]:
    """
    Validate YAML syntax without loading it.

    Args:
        content: YAML content to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    try:
        import yaml

        yaml.safe_load(content)
        return True, ""
    except yaml.YAMLError as e:
        return False, str(e)
    except ImportError:
        # yaml not installed, skip validation
        return True, ""


def safe_extract_frontmatter(content: str) -> tuple[dict, str]:
    """
    Safely extract YAML frontmatter from markdown content.

    Args:
        content: Markdown content

    Returns:
        Tuple of (frontmatter_dict, error_message)
        If error occurs, returns ({}, error_message)
    """
    if not content.startswith("---"):
        return {}, "No frontmatter found"

    try:
        # Find the end of frontmatter
        end_idx = content.find("---", 3)
        if end_idx == -1:
            return {}, "Invalid frontmatter: no closing '---'"

        fm_content = content[3:end_idx].strip()

        # Validate YAML syntax first
        is_valid, error = validate_yaml(fm_content)
        if not is_valid:
            return {}, f"Invalid YAML syntax: {error}"

        # Parse the YAML
        import yaml

        data = yaml.safe_load(fm_content)

        if data is None:
            return {}, ""

        if not isinstance(data, dict):
            return {}, f"Frontmatter must be a dictionary, got {type(data).__name__}"

        return data, ""

    except Exception as e:
        return {}, f"Error extracting frontmatter: {e}"


def log_error(msg: str, verbose: bool = False) -> None:
    """
    Log an error message to stderr.

    Args:
        msg: Error message
        verbose: If True, include stack trace info
    """
    import sys

    print(f"Error: {msg}", file=sys.stderr)

    if verbose:
        import traceback

        traceback.print_exc()


def safe_read_file(filepath: Path, verbose: bool = False) -> tuple[str, str]:
    """
    Safely read a file with error handling.

    Args:
        filepath: Path to file
        verbose: If True, print detailed error info

    Returns:
        Tuple of (content, error_message)
        If error occurs, returns ("", error_message)
    """
    try:
        content = filepath.read_text(encoding="utf-8")
        return content, ""
    except FileNotFoundError:
        error = f"File not found: {filepath}"
        if verbose:
            log_error(error, verbose)
        return "", error
    except PermissionError:
        error = f"Permission denied: {filepath}"
        if verbose:
            log_error(error, verbose)
        return "", error
    except Exception as e:
        error = f"Error reading {filepath}: {e}"
        if verbose:
            log_error(error, verbose)
        return "", error


def safe_write_file(
    filepath: Path, content: str, verbose: bool = False
) -> tuple[bool, str]:
    """
    Safely write a file with error handling.

    Args:
        filepath: Path to file
        content: Content to write
        verbose: If True, print detailed error info

    Returns:
        Tuple of (success, error_message)
    """
    try:
        filepath.write_text(content, encoding="utf-8")
        return True, ""
    except PermissionError:
        error = f"Permission denied: {filepath}"
        if verbose:
            log_error(error, verbose)
        return False, error
    except Exception as e:
        error = f"Error writing {filepath}: {e}"
        if verbose:
            log_error(error, verbose)
        return False, error


if __name__ == "__main__":
    # Test config loading
    config = load_config()
    print(f"Config loaded from: {get_skill_dir() / 'config.json'}")
    print(f"foam_root: {config.get('foam_root') or '(auto-detect)'}")
    print(f"daily_note_folder: {config.get('daily_note_folder')}")
    print(f"default_notes_folder: {config.get('default_notes_folder') or '(root)'}")

    foam_root = get_foam_root(config=config)
    print(f"Resolved foam_root: {foam_root}")
```

### scripts/graph_summary.py

```python
#!/usr/bin/env python3
"""
Generate a summary report of a Foam knowledge graph.

Usage:
    python3 graph_summary.py
    python3 graph_summary.py --orphans --hubs

Examples:
    python3 graph_summary.py --format json
    python3 graph_summary.py --unlinked
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from foam_config import load_config, get_foam_root


def extract_wikilinks(content: str) -> set:
    """Extract wikilinks from content."""
    # Pattern: [[note]] or [[note#section]]
    pattern = r"\[\[([^\]#|]+)(?:#[^\]]+)?(?:\|[^\]]+)?\]\]"
    matches = re.findall(pattern, content)
    return set(m.strip() for m in matches)


def extract_title(content: str, filename: str) -> str:
    """Extract title from markdown content."""
    lines = content.split("\n")
    for line in lines[:10]:
        if line.startswith("# "):
            return line[2:].strip()
    return filename.replace(".md", "")


def analyze_graph(foam_root: Path) -> dict:
    """Analyze the knowledge graph."""
    notes = {}
    all_links = Counter()

    for md_file in foam_root.rglob("*.md"):
        # Skip hidden directories
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        try:
            content = md_file.read_text()
            rel_path = str(md_file.relative_to(foam_root))
            filename = md_file.name

            # Extract info
            title = extract_title(content, filename)
            wikilinks = extract_wikilinks(content)

            notes[rel_path] = {
                "title": title,
                "filename": filename,
                "links": list(wikilinks),
                "link_count": len(wikilinks),
            }

            # Count links
            for link in wikilinks:
                all_links[link.lower()] += 1

        except Exception as e:
            print(f"Warning: Could not read {md_file}: {e}", file=sys.stderr)

    # Find orphaned notes (no links to or from)
    orphans = []
    for path, info in notes.items():
        # Check if any other note links to this one
        is_linked = False
        basename = path.replace(".md", "").lower()
        for other_path, other_info in notes.items():
            if other_path == path:
                continue
            for link in other_info["links"]:
                if link.lower() == basename:
                    is_linked = True
                    break
            if is_linked:
                break

        # Orphan = no outgoing links AND no incoming links
        if not info["links"] and not is_linked:
            orphans.append(path)

    # Find placeholder notes (referenced but don't exist)
    existing = set(n.replace(".md", "").lower() for n in notes.keys())
    placeholders = []
    for link, count in all_links.items():
        if link not in existing:
            placeholders.append({"name": link, "references": count})

    # Find hub notes (most linked to)
    hub_scores = Counter()
    for path, info in notes.items():
        basename = path.replace(".md", "").lower()
        for other_path, other_info in notes.items():
            if other_path == path:
                continue
            for link in other_info["links"]:
                if link.lower() == basename:
                    hub_scores[path] += 1

    return {
        "total_notes": len(notes),
        "total_links": sum(info["link_count"] for info in notes.values()),
        "orphans": orphans,
        "placeholders": placeholders,
        "hubs": hub_scores.most_common(20),
        "top_linkers": sorted(
            [(p, i["link_count"]) for p, i in notes.items()], key=lambda x: -x[1]
        )[:20],
        "notes": notes,
    }


def format_markdown(summary: dict) -> str:
    """Format summary as markdown."""
    lines = [
        "# Foam Knowledge Graph Summary",
        "",
        "## Overview",
        f"- Total notes: {summary['total_notes']}",
        f"- Total links: {summary['total_links']}",
        f"- Average links per note: {summary['total_links'] / summary['total_notes']:.1f}"
        if summary["total_notes"] > 0
        else "- Average links per note: 0",
        "",
        "## Hub Notes (Most Referenced)",
        "",
    ]

    if summary["hubs"]:
        for path, count in summary["hubs"][:10]:
            note_name = path.replace(".md", "")
            lines.append(f"- [[{note_name}]] — {count} backlink(s)")
    else:
        lines.append("_No hub notes found_")

    lines.extend(["", "## Most Prolific Linkers", ""])
    if summary["top_linkers"]:
        for path, count in summary["top_linkers"][:10]:
            note_name = path.replace(".md", "")
            lines.append(f"- [[{note_name}]] — {count} outgoing link(s)")
    else:
        lines.append("_No notes with links found_")

    lines.extend(["", "## Orphaned Notes", "_Notes with no connections_", ""])
    if summary["orphans"]:
        for path in summary["orphans"][:20]:
            note_name = path.replace(".md", "")
            lines.append(f"- [[{note_name}]]")
    else:
        lines.append("_No orphan notes found_")

    lines.extend(["", "## Placeholder Notes", "_Referenced but not yet created_", ""])
    if summary["placeholders"]:
        for ph in sorted(summary["placeholders"], key=lambda x: -x["references"])[:20]:
            lines.append(f"- [[{ph['name']}]] — referenced {ph['references']} time(s)")
    else:
        lines.append("_No placeholders found_")

    return "\n".join(lines)


def format_json(summary: dict) -> str:
    """Format summary as JSON."""
    return json.dumps(summary, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Analyze Foam knowledge graph")
    parser.add_argument(
        "--format",
        "-f",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format",
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    config = load_config()

    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    summary = analyze_graph(foam_root)

    if args.format == "json":
        print(format_json(summary))
    else:
        print(format_markdown(summary))


if __name__ == "__main__":
    main()
```

### scripts/init_templates.py

```python
#!/usr/bin/env python3
"""
Initialize .foam/templates directory with starter templates.

Copies starter templates from the skill's assets/ directory to the
Foam workspace's .foam/templates/ directory.

Usage:
    python3 init_templates.py
    python3 init_templates.py --foam-root /path/to/workspace
    python3 init_templates.py --list
    python3 init_templates.py --force

Examples:
    python3 init_templates.py                    # Copy to current workspace
    python3 init_templates.py --foam-root ~/notes
    python3 init_templates.py --list            # Show available templates
    python3 init_templates.py --force           # Overwrite existing templates
"""

import argparse
import shutil
import sys
from pathlib import Path

from foam_config import load_config, get_foam_root


def get_skill_dir() -> Path:
    """Get the skill directory path."""
    return Path(__file__).parent.parent


def get_starter_templates() -> list:
    """Get list of available starter templates."""
    skill_dir = get_skill_dir()
    templates_dir = skill_dir / 'assets' / 'templates'
    
    if not templates_dir.exists():
        return []
    
    return list(templates_dir.glob('*.md'))


def list_templates():
    """Print available starter templates."""
    templates = get_starter_templates()
    
    if not templates:
        print("No starter templates found in assets/templates/")
        return
    
    print("Available starter templates:")
    print()
    for template in sorted(templates):
        print(f"  - {template.name}")
        # Show first few lines of description
        try:
            content = template.read_text()
            lines = content.split('\n')[:5]
            for line in lines:
                if line.strip() and not line.startswith('---'):
                    print(f"    {line[:60]}")
                    break
        except Exception:
            pass
        print()


def init_templates(foam_root: Path, force: bool = False) -> None:
    """Copy starter templates to Foam workspace."""
    # Create .foam/templates directory
    templates_dir = foam_root / '.foam' / 'templates'
    templates_dir.mkdir(parents=True, exist_ok=True)
    
    # Get starter templates from assets
    skill_dir = get_skill_dir()
    assets_dir = skill_dir / 'assets' / 'templates'
    
    if not assets_dir.exists():
        print(f"Error: Starter templates not found at {assets_dir}", file=sys.stderr)
        sys.exit(1)
    
    starter_templates = list(assets_dir.glob('*.md'))
    
    if not starter_templates:
        print("Error: No starter templates found.", file=sys.stderr)
        sys.exit(1)
    
    copied = []
    skipped = []
    
    for template in starter_templates:
        dest = templates_dir / template.name
        
        if dest.exists() and not force:
            skipped.append(template.name)
            continue
        
        shutil.copy2(template, dest)
        copied.append(template.name)
    
    # Report results
    print(f"Initialized .foam/templates/ in: {foam_root}")
    print()
    
    if copied:
        print(f"Created {len(copied)} template(s):")
        for name in copied:
            print(f"  ✓ {name}")
    
    if skipped:
        print()
        print(f"Skipped {len(skipped)} existing template(s) (use --force to overwrite):")
        for name in skipped:
            print(f"  - {name}")
    
    print()
    print("Next steps:")
    print("  1. Open VS Code in your Foam workspace")
    print("  2. Use 'Foam: Create New Note From Template' to use templates")
    print("  3. Customize templates in .foam/templates/")


def main():
    parser = argparse.ArgumentParser(
        description='Initialize .foam/templates with starter templates'
    )
    parser.add_argument(
        '--foam-root',
        help='Foam workspace root directory (overrides config)'
    )
    parser.add_argument(
        '--list', '-l',
        action='store_true',
        help='List available starter templates'
    )
    parser.add_argument(
        '--force', '-f',
        action='store_true',
        help='Overwrite existing templates'
    )
    parser.add_argument(
        '--dry-run', '-n',
        action='store_true',
        help='Show what would be copied without actually copying'
    )
    
    args = parser.parse_args()
    
    # Just list templates
    if args.list:
        list_templates()
        return
    
    # Get foam root
    config = load_config()
    
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)
    
    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)
    
    # Check if it's actually a Foam workspace
    if not (foam_root / '.vscode').exists() and not (foam_root / '.foam').exists():
        print(f"Warning: {foam_root} doesn't look like a Foam workspace.", file=sys.stderr)
        print("Expected to find .vscode/ or .foam/ directory.", file=sys.stderr)
        response = input("Continue anyway? [y/N]: ")
        if response.lower() not in ('y', 'yes'):
            sys.exit(0)
    
    # Dry run
    if args.dry_run:
        print(f"Would initialize .foam/templates/ in: {foam_root}")
        print()
        templates = get_starter_templates()
        print(f"Would copy {len(templates)} template(s):")
        for template in sorted(templates):
            dest = foam_root / '.foam' / 'templates' / template.name
            exists = "[EXISTS]" if dest.exists() else "[NEW]"
            print(f"  {exists} {template.name}")
        return
    
    # Initialize templates
    init_templates(foam_root, force=args.force)


if __name__ == '__main__':
    main()
```

### scripts/list_tags.py

```python
#!/usr/bin/env python3
"""
List all tags in a Foam workspace.

Usage:
    python3 list_tags.py
    python3 list_tags.py --format json --sorted

Examples:
    python3 list_tags.py --min-count 3
    python3 list_tags.py --include-frontmatter --hierarchy
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from foam_config import load_config, get_foam_root


def extract_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter from markdown content."""
    if not content.startswith("---"):
        return {}

    try:
        end = content.find("---", 3)
        if end == -1:
            return {}

        import yaml

        fm_content = content[3:end].strip()
        return yaml.safe_load(fm_content) or {}
    except Exception:
        return {}


def extract_inline_tags(content: str) -> set:
    """Extract inline tags from content."""
    # Pattern: #tag (not in code blocks, not part of URL)
    tags = set()

    # Remove code blocks first
    lines = content.split("\n")
    in_code_block = False
    clean_lines = []

    for line in lines:
        if line.strip().startswith("```"):
            in_code_block = not in_code_block
            continue
        if not in_code_block:
            clean_lines.append(line)

    clean_content = "\n".join(clean_lines)

    # Find tags
    pattern = r"#([a-zA-Z][\w/-]*)"
    for match in re.finditer(pattern, clean_content):
        tag = match.group(1)
        # Filter out hex colors and URLs
        if not re.match(r"^[0-9a-fA-F]{6}$", tag):
            tags.add(tag.lower())

    return tags


def extract_fm_tags(content: str) -> set:
    """Extract frontmatter tags."""
    try:
        fm = extract_frontmatter(content)
        tags = fm.get("tags", [])
        if isinstance(tags, str):
            return {tags.lower()}
        return {t.lower() for t in tags}
    except Exception:
        return set()


def analyze_tags(foam_root: Path, include_frontmatter: bool = True) -> dict:
    """Analyze all tags in the workspace."""
    all_inline_tags = Counter()
    all_fm_tags = Counter()
    tag_files = {}

    for md_file in foam_root.rglob("*.md"):
        # Skip hidden directories
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        try:
            content = md_file.read_text()
            rel_path = str(md_file.relative_to(foam_root))

            # Inline tags
            inline = extract_inline_tags(content)
            for tag in inline:
                all_inline_tags[tag] += 1
                if tag not in tag_files:
                    tag_files[tag] = []
                tag_files[tag].append(rel_path)

            # Frontmatter tags
            if include_frontmatter:
                fm = extract_fm_tags(content)
                for tag in fm:
                    all_fm_tags[tag] += 1
                    if tag not in tag_files:
                        tag_files[tag] = []
                    if rel_path not in tag_files[tag]:
                        tag_files[tag].append(rel_path)

        except Exception as e:
            print(f"Warning: Could not read {md_file}: {e}", file=sys.stderr)

    return {
        "inline": dict(all_inline_tags),
        "frontmatter": dict(all_fm_tags) if include_frontmatter else {},
        "files": tag_files,
        "total": dict(all_inline_tags + all_fm_tags),
    }


def build_hierarchy(tags: list) -> dict:
    """Build hierarchical tag structure."""
    hierarchy = {}

    for tag in tags:
        parts = tag.split("/")
        current = hierarchy
        for part in parts:
            if part not in current:
                current[part] = {}
            current = current[part]

    return hierarchy


def format_hierarchy(hierarchy: dict, indent: int = 0) -> str:
    """Format hierarchy as indented text."""
    lines = []
    for key in sorted(hierarchy.keys()):
        lines.append("  " * indent + f"- {key}")
        if hierarchy[key]:
            lines.append(format_hierarchy(hierarchy[key], indent + 1))
    return "\n".join(lines)


def format_markdown(results: dict, args) -> str:
    """Format results as markdown."""
    lines = ["# Tag Analysis", ""]

    # Summary
    total_inline = sum(results["inline"].values())
    total_fm = sum(results["frontmatter"].values())
    unique_tags = len(results["total"])

    lines.append(f"## Summary")
    lines.append(f"- Unique tags: {unique_tags}")
    lines.append(f"- Inline tag instances: {total_inline}")
    if args.include_frontmatter:
        lines.append(f"- Frontmatter tag instances: {total_fm}")
    lines.append("")

    # Filter by min-count
    tags = [(tag, count) for tag, count in results["total"].items()]
    if args.min_count:
        tags = [(t, c) for t, c in tags if c >= args.min_count]

    # Sort
    if args.sorted:
        tags = sorted(tags, key=lambda x: (-x[1], x[0]))
    else:
        tags = sorted(tags, key=lambda x: x[0])

    # Display
    if args.hierarchy:
        lines.append("## Tag Hierarchy")
        hierarchy = build_hierarchy([t for t, _ in tags])
        lines.append(format_hierarchy(hierarchy))
    else:
        lines.append("## All Tags")
        lines.append("")
        for tag, count in tags:
            lines.append(f"- **{tag}** — {count} occurrence(s)")

    return "\n".join(lines)


def format_json(results: dict) -> str:
    """Format results as JSON."""
    return json.dumps(results, indent=2)


def main():
    parser = argparse.ArgumentParser(description="List all tags in Foam workspace")
    parser.add_argument(
        "--format",
        "-f",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format",
    )
    parser.add_argument(
        "--include-frontmatter",
        "-F",
        action="store_true",
        default=True,
        help="Include frontmatter tags",
    )
    parser.add_argument("--min-count", "-m", type=int, help="Minimum count to include")
    parser.add_argument(
        "--sorted", "-s", action="store_true", help="Sort by count (descending)"
    )
    parser.add_argument(
        "--hierarchy", action="store_true", help="Show hierarchical structure"
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    config = load_config()

    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    results = analyze_tags(foam_root, args.include_frontmatter)

    if args.format == "json":
        print(format_json(results))
    else:
        print(format_markdown(results, args))


if __name__ == "__main__":
    main()
```

### scripts/rename_note.py

```python
#!/usr/bin/env python3
"""
Rename a note in a Foam workspace and update all wikilinks.

Usage:
    python3 rename_note.py <old-name> <new-name>
    python3 rename_note.py "Old Note" "New Note" --force

Examples:
    python3 rename_note.py "My Note" "My Better Note"     # Interactive rename
    python3 rename_note.py "My Note" "My Better Note" --force  # Skip confirmation
"""

import argparse
import re
import sys
from pathlib import Path

from foam_config import load_config, get_foam_root, slugify


def find_note(target: str, foam_root: Path) -> Path:
    """Find a note by name or filename."""
    target_stem = target.replace(".md", "")

    # Try exact match first
    exact_path = foam_root / f"{target_stem}.md"
    if exact_path.exists():
        return exact_path

    # Search all markdown files
    for md_file in foam_root.rglob("*.md"):
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        if md_file.stem.lower() == target_stem.lower():
            return md_file

    return None


def find_backlinks(old_stem: str, foam_root: Path) -> list:
    """Find all notes that link to the old note name."""
    backlinks = []
    old_stem_lower = old_stem.lower()

    # Pattern to match wikilinks to this note
    patterns = [
        rf"\[\[{re.escape(old_stem_lower)}\]\]",
        rf"\[\[{re.escape(old_stem_lower)}#[^\]]+\]\]",
        rf"\[\[{re.escape(old_stem_lower)}\|[^\]]+\]\]",
    ]

    for md_file in foam_root.rglob("*.md"):
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        try:
            content = md_file.read_text()
            for pattern in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    backlinks.append(md_file)
                    break
        except Exception:
            continue

    return backlinks


def update_wikilinks(
    old_stem: str, new_stem: str, foam_root: Path, backlinks: list
) -> int:
    """Update all wikilinks from old name to new name."""
    updated_count = 0

    # Pattern to match wikilinks with optional section or alias
    # This captures: [[old-stem]], [[old-stem#section]], [[old-stem|alias]]
    pattern = rf"\[\[{re.escape(old_stem)}((?:#[^\]]+)?(?:\|[^\]]+)?)\]\]"

    def replace_link(match):
        suffix = match.group(1) or ""
        return f"[[{new_stem}{suffix}]]"

    for backlink_file in backlinks:
        try:
            content = backlink_file.read_text()
            original_content = content

            # Replace all wikilinks to the old note
            content = re.sub(pattern, replace_link, content, flags=re.IGNORECASE)

            if content != original_content:
                backlink_file.write_text(content)
                updated_count += 1
        except Exception as e:
            print(f"Warning: Could not update {backlink_file}: {e}", file=sys.stderr)

    return updated_count


def rename_note(
    old_name: str, new_name: str, foam_root: Path, force: bool = False
) -> bool:
    """Rename a note and update all wikilinks."""

    # Find the old note
    old_path = find_note(old_name, foam_root)
    if old_path is None:
        print(f"Error: Note '{old_name}' not found.", file=sys.stderr)
        return False

    old_stem = old_path.stem
    new_stem = slugify(new_name)
    new_path = old_path.parent / f"{new_stem}.md"

    # Check if new name already exists
    if new_path.exists():
        print(
            f"Error: Note '{new_name}' already exists at {new_path.relative_to(foam_root)}",
            file=sys.stderr,
        )
        return False

    # Check for backlinks
    backlinks = find_backlinks(old_stem, foam_root)

    # Show info and confirm unless --force
    if not force:
        print(f"Note to rename: {old_path.relative_to(foam_root)}")
        print(f"New name: {new_path.relative_to(foam_root)}")
        print(f"Notes that will be updated: {len(backlinks)}")

        if backlinks:
            print("\nNotes with wikilinks to update:")
            for bl in backlinks[:10]:
                print(f"  - {bl.relative_to(foam_root)}")
            if len(backlinks) > 10:
                print(f"  ... and {len(backlinks) - 10} more")

        response = input("\nProceed with rename? [y/N]: ").strip().lower()
        if response not in ("y", "yes"):
            print("Rename cancelled.")
            return False

    # Update wikilinks in other notes
    if backlinks:
        count = update_wikilinks(old_stem, new_stem, foam_root, backlinks)
        print(f"Updated wikilinks in {count} note(s).")

    # Rename the file
    old_path.rename(new_path)
    print(
        f"Renamed: {old_path.relative_to(foam_root)} → {new_path.relative_to(foam_root)}"
    )

    return True


def main():
    parser = argparse.ArgumentParser(
        description="Rename a note and update all wikilinks"
    )
    parser.add_argument("old_name", help="Current note name or filename")
    parser.add_argument("new_name", help="New note name")
    parser.add_argument(
        "--force", "-f", action="store_true", help="Skip confirmation prompt"
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    # Get foam root
    config = load_config()
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    # Rename the note
    success = rename_note(args.old_name, args.new_name, foam_root, args.force)

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
```

### scripts/search_tags.py

```python
#!/usr/bin/env python3
"""
Search for notes by tag in a Foam workspace.

Usage:
    python3 search_tags.py <tag>
    python3 search_tags.py machine-learning --format json

Examples:
    python3 search_tags.py "#research"
    python3 search_tags.py research --include-frontmatter
"""

import argparse
import json
import re
import sys
from pathlib import Path

from foam_config import load_config, get_foam_root


def extract_frontmatter(content: str) -> dict:
    """Extract YAML frontmatter from markdown content."""
    if not content.startswith("---"):
        return {}

    try:
        end = content.find("---", 3)
        if end == -1:
            return {}

        import yaml

        fm_content = content[3:end].strip()
        return yaml.safe_load(fm_content) or {}
    except Exception:
        return {}


def find_by_tag(tag: str, foam_root: Path, include_frontmatter: bool = True) -> list:
    """Find all notes with a given tag."""
    # Normalize tag (remove # if present)
    tag = tag.lstrip("#")

    results = []
    tag_pattern = rf"#{re.escape(tag)}(?!\w)"  # Match #tag but not #tagged

    for md_file in foam_root.rglob("*.md"):
        # Skip certain directories
        if any(part.startswith(".") for part in md_file.relative_to(foam_root).parts):
            continue

        try:
            content = md_file.read_text()
            found = False
            match_context = None

            # Check inline tags
            if re.search(tag_pattern, content):
                found = True
                # Get context
                for line in content.split("\n"):
                    if f"#{tag}" in line:
                        match_context = line.strip()
                        break

            # Check frontmatter tags
            if include_frontmatter and not found:
                try:
                    fm = extract_frontmatter(content)
                    fm_tags = fm.get("tags", [])
                    if isinstance(fm_tags, str):
                        fm_tags = [fm_tags]
                    if tag in fm_tags:
                        found = True
                        match_context = f"Frontmatter tags: {fm_tags}"
                except Exception:
                    pass

            if found:
                results.append(
                    {
                        "file": str(md_file.relative_to(foam_root)),
                        "title": extract_title(content) or md_file.stem,
                        "context": match_context,
                    }
                )

        except Exception as e:
            print(f"Warning: Could not read {md_file}: {e}", file=sys.stderr)

    return results


def extract_title(content: str) -> str:
    """Extract title from markdown content."""
    lines = content.split("\n")
    for line in lines[:10]:
        if line.startswith("# "):
            return line[2:].strip()
    return None


def format_markdown(results: list, tag: str) -> str:
    """Format results as markdown."""
    if not results:
        return f"No notes found with tag '#{tag}'"

    lines = [f"# Notes tagged with #{tag}", ""]
    lines.append(f"Found {len(results)} note(s):")
    lines.append("")

    for result in results:
        note_link = result["file"].replace(".md", "")
        lines.append(f"- [[{note_link}]] — {result['title']}")
        if result["context"]:
            lines.append(f"  - {result['context']}")

    return "\n".join(lines)


def format_json(results: list) -> str:
    """Format results as JSON."""
    return json.dumps(results, indent=2)


def main():
    parser = argparse.ArgumentParser(description="Search for notes by tag")
    parser.add_argument("tag", help="Tag to search for (with or without #)")
    parser.add_argument(
        "--format",
        "-f",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format",
    )
    parser.add_argument(
        "--include-frontmatter",
        "-F",
        action="store_true",
        help="Include frontmatter tags in search",
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )

    args = parser.parse_args()

    config = load_config()

    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    results = find_by_tag(args.tag, foam_root, args.include_frontmatter)

    if args.format == "json":
        print(format_json(results))
    else:
        print(format_markdown(results, args.tag.lstrip("#")))


if __name__ == "__main__":
    main()
```

### scripts/suggest_tags.py

```python
#!/usr/bin/env python3
"""
Suggest tags for a note based on its content and existing tags in the archive.

Analyzes note content and existing tags to suggest relevant tags.

Usage:
    python3 suggest_tags.py <note-file>
    python3 suggest_tags.py my-note.md
    python3 suggest_tags.py my-note.md --min-count 2

Examples:
    python3 suggest_tags.py meeting-notes.md
    python3 suggest_tags.py research/paper.md --foam-root ~/notes
    python3 suggest_tags.py idea.md --apply 1,3,5  # Auto-apply selections
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from foam_config import load_config, get_foam_root, get_tags_config


def extract_existing_tags(foam_root: Path) -> dict:
    """Extract all existing tags from the archive."""
    tags_counter = Counter()
    tag_locations = {}

    for md_file in foam_root.rglob("*.md"):
        rel_path = md_file.relative_to(foam_root)
        if any(part.startswith(".") for part in rel_path.parts):
            continue

        try:
            content = md_file.read_text()

            # Find inline tags
            inline_pattern = r"#([a-zA-Z][\w/-]*)"
            for match in re.finditer(inline_pattern, content):
                tag = match.group(1).lower()
                # Filter out hex colors
                if not re.match(r"^[0-9a-fA-F]{6}$", tag):
                    tags_counter[tag] += 1
                    if tag not in tag_locations:
                        tag_locations[tag] = []
                    tag_locations[tag].append(str(rel_path))

            # Find frontmatter tags
            if content.startswith("---"):
                end = content.find("---", 3)
                if end > 0:
                    fm = content[3:end]
                    # Look for tags: [...]
                    fm_tags = re.findall(r"tags:\s*\[([^\]]+)\]", fm)
                    for tag_list in fm_tags:
                        for tag in re.findall(r"[\'\"]?([^\s,\'\"]+)[\'\"]?", tag_list):
                            tag = tag.lower().strip()
                            if tag:
                                tags_counter[tag] += 1
                                if tag not in tag_locations:
                                    tag_locations[tag] = []
                                tag_locations[tag].append(str(rel_path))

        except Exception:
            continue

    return {"counts": dict(tags_counter), "locations": tag_locations}


def extract_content_tags(content: str, editorial_stopwords: set = None) -> set:
    """Extract potential tags from note content.

    Args:
        content: The note's markdown content.
        editorial_stopwords: Additional domain-specific words to exclude,
            loaded from config.json tags.editorial_stopwords.
    """
    # Remove code blocks and frontmatter
    clean_content = content
    if clean_content.startswith("---"):
        end = clean_content.find("---", 3)
        if end > 0:
            clean_content = clean_content[end + 3 :]

    # Remove code blocks
    clean_content = re.sub(r"```[\s\S]*?```", "", clean_content)
    clean_content = re.sub(r"`[^`]+`", "", clean_content)

    # Remove existing wikilinks and markdown links
    clean_content = re.sub(r"\[\[[^\]]+\]\]", "", clean_content)
    clean_content = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean_content)

    # Remove punctuation except hyphens
    clean_content = re.sub(r"[^\w\s-]", " ", clean_content)

    # Extract words
    words = clean_content.lower().split()

    # NLP stopwords: common English function words
    stop_words = {
        "the",
        "a",
        "an",
        "and",
        "or",
        "but",
        "in",
        "on",
        "at",
        "to",
        "for",
        "of",
        "with",
        "by",
        "is",
        "are",
        "was",
        "were",
        "be",
        "been",
        "have",
        "has",
        "had",
        "do",
        "does",
        "did",
        "will",
        "would",
        "could",
        "should",
        "this",
        "that",
        "these",
        "those",
        "i",
        "you",
        "he",
        "she",
        "it",
        "we",
        "they",
        "my",
        "your",
        "his",
        "her",
        "its",
        "our",
        "their",
        "what",
        "which",
        "who",
        "when",
        "where",
        "why",
        "how",
        "all",
        "any",
        "both",
        "each",
        "few",
        "more",
        "most",
        "other",
        "some",
        "such",
        "no",
        "nor",
        "not",
        "only",
        "own",
        "same",
        "so",
        "than",
        "too",
        "very",
        "just",
        "now",
        "then",
        "here",
        "there",
        "up",
        "down",
        "out",
        "off",
        "over",
        "under",
        "again",
        "further",
        "once",
        "me",
        "him",
        "them",
        "us",
        "can",
        "may",
        "might",
        "must",
        "shall",
        "should",
        "from",
        "as",
        "about",
        "into",
        "through",
        "during",
        "before",
        "after",
        "above",
        "below",
        "between",
        "among",
        "within",
        "without",
        "against",
    }

    # Merge in editorial stopwords from config
    if editorial_stopwords:
        stop_words |= editorial_stopwords

    potential = set()
    for word in words:
        word = word.strip("-")
        if len(word) >= 3 and word not in stop_words and not word.isdigit():
            potential.add(word)

    # Also look for multi-word phrases (2-3 words that appear together)
    lines = clean_content.split("\n")
    for line in lines:
        # Find phrases like "machine learning", "project management", etc.
        phrase_pattern = r"([a-z]{3,}(?:\s+[a-z]{3,}){1,2})"
        for match in re.finditer(phrase_pattern, line):
            phrase = match.group(1)
            words_in_phrase = phrase.split()
            if all(w not in stop_words for w in words_in_phrase):
                potential.add(phrase.replace(" ", "-"))

    return potential


def suggest_tags(
    note_content: str,
    existing_tags: dict,
    min_count: int = 1,
    editorial_stopwords: set = None,
) -> dict:
    """Suggest tags for a note."""
    content_tags = extract_content_tags(note_content, editorial_stopwords)
    existing = set(existing_tags["counts"].keys())

    suggestions = {"existing": [], "new": [], "content_keywords": []}

    # Find content words that match existing tags
    for tag in content_tags:
        if tag in existing:
            count = existing_tags["counts"][tag]
            if count >= min_count:
                suggestions["existing"].append(
                    {"tag": tag, "usage_count": count, "match_type": "content"}
                )
        else:
            # New tag suggestion
            suggestions["new"].append({"tag": tag, "match_type": "extracted"})

    # Sort existing by usage count
    suggestions["existing"].sort(key=lambda x: -x["usage_count"])

    # Sort new by tag length (prefer compound tags)
    suggestions["new"].sort(key=lambda x: len(x["tag"]), reverse=True)

    # Also suggest popular existing tags that might be relevant
    # based on similarity to content
    for tag, count in existing_tags["counts"].items():
        if count >= min_count and tag not in content_tags:
            # Check if any content word is similar
            for word in content_tags:
                if similarity(tag, word) > 0.7:
                    if tag not in [e["tag"] for e in suggestions["existing"]]:
                        suggestions["existing"].append(
                            {"tag": tag, "usage_count": count, "match_type": "similar"}
                        )
                    break

    return suggestions


def similarity(a: str, b: str) -> float:
    """Calculate string similarity."""
    if a == b:
        return 1.0
    # Simple similarity: common substring ratio
    shorter = min(len(a), len(b))
    matches = sum(1 for i in range(shorter) if a[i] == b[i])
    return matches / max(len(a), len(b))


def format_suggestions(suggestions: dict, existing_tags: dict) -> str:
    """Format tag suggestions as numbered list."""
    lines = []
    all_suggestions = []

    # Section 1: Existing tags found in content
    if suggestions["existing"]:
        lines.append("## Existing Tags (found in your content)")
        lines.append("")
        for i, s in enumerate(suggestions["existing"], 1):
            lines.append(f"{i}. #{s['tag']}")
            lines.append(f"   Used {s['usage_count']} time(s) in archive")
            if s["match_type"] == "content":
                lines.append(f"   ✓ Found in note content")
            elif s["match_type"] == "similar":
                lines.append(f"   ~ Similar to content")
            lines.append("")
            all_suggestions.append(s["tag"])
        start_new = len(suggestions["existing"]) + 1
    else:
        start_new = 1
        lines.append("No existing tags found in note content.")
        lines.append("")

    # Section 2: New tag suggestions
    if suggestions["new"]:
        lines.append("## New Tag Suggestions")
        lines.append("")
        # Show top 15 new suggestions
        for i, s in enumerate(suggestions["new"][:15], start_new):
            lines.append(f"{i}. #{s['tag']}")
            lines.append(f"   Extracted from content")
            lines.append("")
            all_suggestions.append(s["tag"])
    else:
        lines.append("No new tag suggestions from content.")

    lines.append("")
    lines.append(
        "Respond with numbers to add (e.g., '1 3 5'), 'all', 'existing', 'new', or 'none'"
    )
    lines.append("Or type custom tags to add (e.g., '#mytag #project')")

    return "\n".join(lines), all_suggestions


def apply_tags(note_path: Path, tags_to_add: list, mode: str = "inline") -> bool:
    """Add tags to note."""
    if not tags_to_add:
        return False

    content = note_path.read_text()

    # Clean up tags (remove # if present)
    clean_tags = [t.lstrip("#") for t in tags_to_add]

    if mode == "frontmatter":
        # Add to frontmatter
        if content.startswith("---"):
            # Has frontmatter
            end = content.find("---", 3)
            if end > 0:
                # Check if tags field exists
                fm = content[3:end]
                if "tags:" in fm:
                    # Append to existing tags
                    # This is tricky - need to parse YAML properly
                    # For now, add inline instead
                    mode = "inline"
                else:
                    # Add tags field
                    new_fm = fm.rstrip() + f"\ntags: [{', '.join(clean_tags)}]\n"
                    content = "---" + new_fm + content[end:]
        else:
            # No frontmatter, add one
            fm = f"---\ntags: [{', '.join(clean_tags)}]\n---\n\n"
            content = fm + content

    if mode == "inline":
        # Add tags at top of content (after frontmatter if present)
        if content.startswith("---"):
            end = content.find("---", 3)
            if end > 0:
                insert_pos = end + 3
                if not content[insert_pos:].startswith("\n"):
                    insert_pos = content.find("\n", insert_pos) + 1
            else:
                insert_pos = 0
        else:
            insert_pos = 0

        tag_line = " ".join(f"#{t}" for t in clean_tags) + "\n\n"
        content = content[:insert_pos] + tag_line + content[insert_pos:]

    note_path.write_text(content)
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Suggest tags for a note based on content and existing tags"
    )
    parser.add_argument(
        "note", help="Path to note file (relative to foam_root or absolute)"
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )
    parser.add_argument(
        "--min-count",
        "-m",
        type=int,
        default=1,
        help="Minimum usage count for existing tags (default: 1)",
    )
    parser.add_argument(
        "--apply", "-a", help='Comma-separated numbers to apply (e.g., "1,3,5")'
    )
    parser.add_argument(
        "--frontmatter",
        "-f",
        action="store_true",
        help="Add tags to frontmatter instead of inline",
    )
    parser.add_argument(
        "--dry-run", "-n", action="store_true", help="Show suggestions without applying"
    )

    args = parser.parse_args()

    # Get foam root
    config = load_config()
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    # Resolve note path
    note_path = Path(args.note)
    if not note_path.is_absolute():
        note_path = foam_root / note_path

    if not note_path.exists():
        print(f"Error: Note not found: {note_path}", file=sys.stderr)
        sys.exit(1)

    # Load editorial stopwords from config
    tags_config = get_tags_config(config)
    editorial_stopwords = set(tags_config["editorial_stopwords"])

    # Extract existing tags
    print("Scanning archive for existing tags...")
    existing_tags = extract_existing_tags(foam_root)
    print(f"Found {len(existing_tags['counts'])} unique tags in archive.")

    # Read note content
    content = note_path.read_text()

    # Generate suggestions
    suggestions = suggest_tags(
        content, existing_tags, args.min_count, editorial_stopwords
    )

    if not suggestions["existing"] and not suggestions["new"]:
        print("\nNo tag suggestions found.")
        print("The note content didn't yield extractable keywords.")
        return

    # Format and show
    formatted, all_tags = format_suggestions(suggestions, existing_tags)
    print(formatted)

    # Dry run
    if args.dry_run:
        return

    # Auto-apply
    if args.apply:
        try:
            if args.apply.lower() == "all":
                selections = list(range(1, len(all_tags) + 1))
            elif args.apply.lower() == "existing":
                selections = list(range(1, len(suggestions["existing"]) + 1))
            elif args.apply.lower() == "new":
                start = len(suggestions["existing"]) + 1
                selections = list(range(start, len(all_tags) + 1))
            else:
                selections = [int(x.strip()) for x in args.apply.split(",")]

            tags_to_add = [
                all_tags[i - 1] for i in selections if 1 <= i <= len(all_tags)
            ]
            mode = "frontmatter" if args.frontmatter else "inline"
            apply_tags(note_path, tags_to_add, mode)
            print(
                f"\nAdded {len(tags_to_add)} tag(s) to {note_path.relative_to(foam_root)}"
            )
        except ValueError:
            print("Error: Invalid selection format", file=sys.stderr)
            sys.exit(1)
        return

    # Interactive mode
    print("\nEnter selections:")
    try:
        response = input("> ").strip()

        if response.lower() in ("none", "n", ""):
            print("No changes made.")
            return

        if response.lower() == "all":
            tags_to_add = all_tags
        elif response.lower() == "existing":
            tags_to_add = [s["tag"] for s in suggestions["existing"]]
        elif response.lower() == "new":
            tags_to_add = [s["tag"] for s in suggestions["new"]]
        elif response.startswith("#"):
            # Custom tags
            tags_to_add = [t.strip() for t in response.split()]
        else:
            # Numbers
            try:
                selections = [int(x.strip()) for x in response.split()]
                tags_to_add = [
                    all_tags[i - 1] for i in selections if 1 <= i <= len(all_tags)
                ]
            except ValueError:
                print("Invalid input. No changes made.")
                return

        mode = "frontmatter" if args.frontmatter else "inline"
        apply_tags(note_path, tags_to_add, mode)
        print(
            f"\nAdded {len(tags_to_add)} tag(s) to {note_path.relative_to(foam_root)}"
        )

    except (ValueError, KeyboardInterrupt):
        print("\nNo changes made.")
        return


if __name__ == "__main__":
    main()
```

### scripts/suggest_wikilinks.py

```python
#!/usr/bin/env python3
"""
Suggest wikilinks for a note based on existing notes in the archive.

Analyzes note content and identifies words/phrases that match existing note titles,
suggesting them as potential wikilinks.

Usage:
    python3 suggest_wikilinks.py <note-file>
    python3 suggest_wikilinks.py my-note.md
    python3 suggest_wikilinks.py my-note.md --min-length 4

Examples:
    python3 suggest_wikilinks.py meeting-notes.md
    python3 suggest_wikilinks.py research/paper.md --foam-root ~/notes
    python3 suggest_wikilinks.py idea.md --auto-apply  # Apply all non-conflicting
"""

import argparse
import re
import sys
from pathlib import Path
from difflib import SequenceMatcher

from foam_config import load_config, get_foam_root, get_wikilink_config


def similarity(a: str, b: str) -> float:
    """Calculate string similarity (0-1)."""
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def _stem_matches_title(stem: str, title: str, suffixes: tuple = ()) -> bool:
    """Check whether an H1 title is close enough to the filename stem to be
    used as an independent match key.

    We normalise hyphens/underscores to spaces and compare.  If the title is
    just a cleaned-up version of the stem (e.g. "Docker Networking" from
    "docker-networking") it passes.  Wildly different pairs like "Home" from
    "index" do not.
    """
    norm_stem = stem.lower().replace("-", " ").replace("_", " ")
    norm_title = title.lower()
    # Exact (after normalisation)
    if norm_stem == norm_title:
        return True
    # One contains the other
    if norm_stem in norm_title or norm_title in norm_stem:
        return True
    # Also allow suffix-stripped stem
    for suffix in suffixes:
        if norm_stem.endswith(suffix.replace("-", " ")):
            stripped = norm_stem[: -len(suffix.replace("-", " "))].strip()
            if (
                stripped == norm_title
                or norm_title in stripped
                or stripped in norm_title
            ):
                return True
    # Fuzzy similarity (catches minor differences like plurals, typos)
    if similarity(norm_stem, norm_title) >= 0.7:
        return True
    return False


def get_all_note_titles(
    foam_root: Path,
    title_stopwords: frozenset = frozenset(),
    suffixes: tuple = (),
) -> dict:
    """Get all note titles and their file paths.

    Keys are lowercased strings that will be matched against note content.
    Each note can register multiple keys:
      - filename stem  (always)
      - stem without configured suffix  (if applicable, lower priority than a
        note whose stem matches exactly)
      - H1 title  (only if it resembles the stem or is multi-word)

    Args:
        foam_root: Path to the Foam workspace root.
        title_stopwords: Words that should never be used as match keys
            (too generic / ambiguous). Loaded from config.json wikilinks.title_stopwords.
        suffixes: Filename suffixes whose base stem should also be registered
            as a match key. Loaded from config.json wikilinks.suffixes.
    """
    titles = {}
    suffix_keys = set()  # keys registered via suffix stripping (protected)

    for md_file in foam_root.rglob("*.md"):
        # Skip hidden directories and journals
        rel_path = md_file.relative_to(foam_root)
        if any(part.startswith(".") for part in rel_path.parts):
            continue

        try:
            content = md_file.read_text()
            # Get title from first h1 or filename
            title = None
            for line in content.split("\n")[:10]:
                if line.startswith("# "):
                    title = line[2:].strip()
                    break

            if not title:
                title = md_file.stem.replace("-", " ").replace("_", " ")

            info = {
                "path": str(rel_path),
                "title": title,
                "stem": md_file.stem,
            }

            # 1) Register the full filename stem (unless it's a stopword)
            if md_file.stem.lower() not in title_stopwords:
                titles[md_file.stem.lower()] = info

            # 2) Register stem without configured suffix (don't overwrite an
            #    existing exact-stem entry — e.g. if both icedrive.md and
            #    icedrive-hub.md exist, icedrive.md wins)
            for suffix in suffixes:
                if md_file.stem.lower().endswith(suffix):
                    base = md_file.stem[: -len(suffix)]
                    base_key = base.lower()
                    if base_key not in titles:
                        titles[base_key] = info
                        suffix_keys.add(base_key)

            # 3) Register H1 title as a key only when safe:
            #    - skip stopwords
            #    - single-word titles must resemble the stem
            #    - multi-word titles are always registered (low collision risk)
            #    - never overwrite a suffix-derived key (suffix notes are the
            #      canonical target for bare topic words like "Foam")
            title_key = title.lower()
            if title_key not in title_stopwords and title_key not in suffix_keys:
                words = title.split()
                if len(words) >= 2:
                    # Multi-word title: always register
                    titles[title_key] = info
                elif _stem_matches_title(md_file.stem, title, suffixes):
                    # Single-word title that matches the stem: register
                    titles[title_key] = info
                # else: single-word title that doesn't match stem — skip

        except Exception:
            continue

    return titles


def _get_exclusion_zones(line: str) -> list:
    """Return list of (start, end) character ranges where wikilinks must not be inserted.

    Covers: inline code, existing wikilinks, markdown links/images, URLs, file paths,
    HTML tags/comments.
    """
    zones = []

    # Inline code: `...` (handles double-backtick too)
    for m in re.finditer(r"``[^`]+``|`[^`]+`", line):
        zones.append((m.start(), m.end()))

    # Existing wikilinks: [[...]]
    for m in re.finditer(r"\[\[[^\]]+\]\]", line):
        zones.append((m.start(), m.end()))

    # Markdown images and links: ![alt](url) and [text](url)
    for m in re.finditer(r"!?\[[^\]]*\]\([^)]*\)", line):
        zones.append((m.start(), m.end()))

    # Reference-style link definitions: [label]: url
    for m in re.finditer(r"^\s*\[[^\]]+\]:\s+\S+", line):
        zones.append((m.start(), m.end()))

    # URLs: http(s)://... or www.... (extend through spaces for broken URLs on bare lines)
    for m in re.finditer(r"https?://\S+|www\.\S+", line):
        zones.append((m.start(), m.end()))
    # Bare-URL line: if the line is basically just a URL (possibly with spaces in path),
    # exclude the entire line
    if re.match(r"^\s*https?://", line.strip()):
        zones.append((0, len(line)))

    # File paths: things like /foo/bar, ./foo, ../foo, or bare paths with slashes
    # that aren't URLs (already caught above)
    for m in re.finditer(r"(?<!\w)(?:\.{0,2}/[\w./_-]+)", line):
        zones.append((m.start(), m.end()))

    # Filename-like tokens: word.ext where ext is a common file extension
    for m in re.finditer(
        r"\b\w+\.(?:md|py|js|ts|json|yaml|yml|toml|html|css|sh|bash|txt|csv|pdf|png|jpg|xml|conf|cfg|ini|log|sql|r|R|qmd|rmd|bib|tex)\b",
        line,
    ):
        zones.append((m.start(), m.end()))

    # HTML tags and comments
    for m in re.finditer(r"<!--.*?-->|<[^>]+>", line):
        zones.append((m.start(), m.end()))

    # Quoted strings: "..." and '...' (don't linkify inside quotes)
    for m in re.finditer(r'"[^"]*"', line):
        zones.append((m.start(), m.end()))
    for m in re.finditer(r"'[^']*'", line):
        zones.append((m.start(), m.end()))

    return zones


def _in_exclusion_zone(start: int, end: int, zones: list) -> bool:
    """Check if range [start, end) overlaps any exclusion zone."""
    for zs, ze in zones:
        if start < ze and end > zs:
            return True
    return False


def find_wikilink_candidates(content: str, titles: dict, min_length: int = 3) -> list:
    """Find potential wikilink candidates in content."""
    candidates = []
    lines = content.split("\n")

    # Build regex patterns for multi-word titles
    title_patterns = []
    for key, info in titles.items():
        # Skip very short keys
        if len(key) < min_length:
            continue
        # Escape special regex chars but keep spaces
        pattern = re.escape(key)
        # Allow hyphens in stems to match spaces in prose
        # e.g. "agentic-coder" matches "agentic coder"
        pattern = pattern.replace(r"\-", r"[\- ]")
        # Allow optional trailing 's' for simple plural matching
        # e.g. "agentic coder" also matches "agentic coders"
        pattern = pattern + r"s?"
        title_patterns.append((pattern, info))

    # Sort by length (longest first) to prefer multi-word matches
    title_patterns.sort(key=lambda x: len(x[0]), reverse=True)

    # Track what we've already matched to avoid duplicates
    matched_positions = set()
    in_frontmatter = False
    frontmatter_seen = False  # only the first --- pair is frontmatter
    in_code_block = False

    for line_idx, line in enumerate(lines):
        stripped = line.strip()

        # Track YAML frontmatter (must start at line 0)
        if stripped == "---":
            if line_idx == 0 and not frontmatter_seen:
                in_frontmatter = True
                frontmatter_seen = True
                continue
            elif in_frontmatter:
                in_frontmatter = False
                continue

        if in_frontmatter:
            continue

        # Track fenced code blocks (``` or ~~~, possibly with language tag)
        if re.match(r"^(\s*)(```|~~~)", line):
            in_code_block = not in_code_block
            continue

        if in_code_block:
            continue

        # Skip Markdown headings
        if stripped.startswith("#"):
            continue

        # Compute per-line exclusion zones
        zones = _get_exclusion_zones(line)

        for pattern, info in title_patterns:
            # Look for whole word matches
            # Use word boundaries for single words, allow flexible matching for multi-word
            if " " in pattern:
                regex = re.compile(pattern, re.IGNORECASE)
            else:
                regex = re.compile(r"\b" + pattern + r"\b", re.IGNORECASE)

            for match in regex.finditer(line):
                start = match.start()
                end = match.end()

                # Skip if already matched at this position
                pos = (line_idx, start)
                if pos in matched_positions:
                    continue

                # Skip if match overlaps any exclusion zone
                if _in_exclusion_zone(start, end, zones):
                    continue

                matched_positions.add(pos)

                candidates.append(
                    {
                        "line": line_idx + 1,
                        "column": start + 1,
                        "text": match.group(),
                        "target": info["stem"],
                        "target_title": info["title"],
                        "context": line.strip(),
                    }
                )

    # Collect targets already wikilinked in the content, so we don't
    # suggest a second link to the same note.
    already_linked = set()
    for m in re.finditer(r"\[\[([^\]|]+)\]\]", content):
        already_linked.add(m.group(1).lower())

    # First mention only: keep only the earliest occurrence per target note,
    # and skip targets that are already wikilinked elsewhere in the note.
    seen_targets = set()
    unique = []
    for c in candidates:
        target = c["target"].lower()
        if target in already_linked:
            continue
        if target not in seen_targets:
            seen_targets.add(target)
            unique.append(c)

    # Sort by line number
    unique.sort(key=lambda x: (x["line"], x["column"]))

    return unique


def format_suggestions(candidates: list) -> str:
    """Format candidates as numbered list."""
    if not candidates:
        return "No wikilink suggestions found."

    lines = [f"Found {len(candidates)} potential wikilink(s):\n"]

    for i, c in enumerate(candidates, 1):
        lines.append(f"{i}. Line {c['line']}, col {c['column']}")
        lines.append(f'   Text: "{c["text"]}"')
        lines.append(f"   Link to: [[{c['target']}]]")
        lines.append(f"   Context: ...{c['context'][:60]}...")
        lines.append("")

    lines.append("Respond with numbers to implement (e.g., '1 3 5'), 'all', or 'none'")
    return "\n".join(lines)


def apply_wikilinks(
    note_path: Path, candidates: list, selections: list, with_aliases: bool = False
) -> bool:
    """Apply selected wikilinks to the note."""
    if not selections:
        return False

    content = note_path.read_text()
    lines = content.split("\n")

    # Sort selections in reverse order (by line, then column) to apply from end to start
    # This preserves line/column positions as we modify
    to_apply = sorted(
        [(i, candidates[i - 1]) for i in selections if 1 <= i <= len(candidates)],
        key=lambda x: (-x[1]["line"], -x[1]["column"]),
    )

    for _, candidate in to_apply:
        line_idx = candidate["line"] - 1
        col_idx = candidate["column"] - 1
        text = candidate["text"]
        target = candidate["target"]

        line = lines[line_idx]
        # Replace the text with wikilink
        # Find the exact match at that position
        before = line[:col_idx]
        after = line[col_idx + len(text) :]

        # Create wikilink with or without alias
        if with_aliases:
            lines[line_idx] = before + f"[[{target}|{text}]]" + after
        else:
            lines[line_idx] = before + f"[[{target}]]" + after

    # Write back
    note_path.write_text("\n".join(lines))
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Suggest wikilinks for a note based on existing notes"
    )
    parser.add_argument(
        "note", help="Path to note file (relative to foam_root or absolute)"
    )
    parser.add_argument(
        "--foam-root", help="Foam workspace root directory (overrides config)"
    )
    parser.add_argument(
        "--min-length",
        "-m",
        type=int,
        default=3,
        help="Minimum word length to consider (default: 3)",
    )
    parser.add_argument(
        "--apply", "-a", help='Comma-separated list of numbers to apply (e.g., "1,3,5")'
    )
    parser.add_argument(
        "--auto-apply",
        action="store_true",
        help="Apply all non-conflicting suggestions without prompting",
    )
    parser.add_argument(
        "--dry-run", "-n", action="store_true", help="Show suggestions without applying"
    )
    parser.add_argument(
        "--with-aliases",
        action="store_true",
        help="Create wikilinks with aliases (e.g., [[target|text]]) instead of plain links",
    )

    args = parser.parse_args()

    # Get foam root
    config = load_config()
    if args.foam_root:
        foam_root = Path(args.foam_root).expanduser().resolve()
    else:
        foam_root = get_foam_root(config=config)

    if foam_root is None:
        print("Error: Not in a Foam workspace.", file=sys.stderr)
        print("Set foam_root in config.json or use --foam-root", file=sys.stderr)
        sys.exit(1)

    # Resolve note path
    note_path = Path(args.note)
    if not note_path.is_absolute():
        note_path = foam_root / note_path

    if not note_path.exists():
        print(f"Error: Note not found: {note_path}", file=sys.stderr)
        sys.exit(1)

    # Load wikilink config
    wl_config = get_wikilink_config(config)
    title_stopwords = frozenset(wl_config["title_stopwords"])
    suffixes = tuple(wl_config["suffixes"])
    min_length = args.min_length or wl_config["min_length"]

    # Get all note titles
    print("Scanning archive for note titles...")
    titles = get_all_note_titles(foam_root, title_stopwords, suffixes)
    print(f"Found {len(titles) // 2} unique notes.")

    # Read note content
    content = note_path.read_text()

    # Find candidates
    candidates = find_wikilink_candidates(content, titles, min_length)

    if not candidates:
        print("\nNo wikilink suggestions found.")
        print("The note doesn't contain text matching other note titles.")
        return

    # Show suggestions
    print(format_suggestions(candidates))

    # Dry run - stop here
    if args.dry_run:
        return

    # Auto-apply
    if args.auto_apply:
        selections = list(range(1, len(candidates) + 1))
        apply_wikilinks(note_path, candidates, selections, args.with_aliases)
        print(
            f"\nApplied {len(selections)} wikilink(s) to {note_path.relative_to(foam_root)}"
        )
        return

    # Apply specific selections
    if args.apply:
        try:
            selections = [int(x.strip()) for x in args.apply.split(",")]
            apply_wikilinks(note_path, candidates, selections, args.with_aliases)
            print(
                f"\nApplied {len(selections)} wikilink(s) to {note_path.relative_to(foam_root)}"
            )
        except ValueError:
            print("Error: --apply should be comma-separated numbers", file=sys.stderr)
            sys.exit(1)
        return

    # Interactive mode - prompt for input
    print("\nEnter selections (or 'all' for all, 'none' to cancel):")
    try:
        response = input("> ").strip()

        if response.lower() in ("none", "n", ""):
            print("No changes made.")
            return

        if response.lower() == "all":
            selections = list(range(1, len(candidates) + 1))
        else:
            selections = [int(x.strip()) for x in response.split()]

        apply_wikilinks(note_path, candidates, selections, args.with_aliases)
        print(
            f"\nApplied {len(selections)} wikilink(s) to {note_path.relative_to(foam_root)}"
        )

    except (ValueError, KeyboardInterrupt):
        print("\nNo changes made.")
        return


if __name__ == "__main__":
    main()
```

