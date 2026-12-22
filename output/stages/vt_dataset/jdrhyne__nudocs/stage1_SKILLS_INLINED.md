---
name: nudocs
description: Upload, edit, and export documents via Nudocs.ai. Use when creating shareable document links for collaborative editing, uploading markdown/docs to Nudocs for rich editing, or pulling back edited content. Triggers on "send to nudocs", "upload to nudocs", "edit in nudocs", "pull from nudocs", "get the nudocs link", "show my nudocs documents".
homepage: https://nudocs.ai
metadata:
  {
    "openclaw":
      {
        "emoji": "📄",
        "requires":
          {
            "bins": ["nudocs"],
            "env": ["NUDOCS_API_KEY"],
            "config": ["~/.config/nudocs/api_key"],
          },
        "install":
          [
            {
              "id": "npm",
              "kind": "node",
              "package": "@nutrient-sdk/nudocs-cli",
              "repo": "https://github.com/PSPDFKit/nudocs-cli",
              "bins": ["nudocs"],
              "label": "Install Nudocs CLI (npm)",
            },
          ],
      },
  }
---

# Nudocs

Upload documents to Nudocs.ai for rich editing, get shareable links, and pull back the results.

## Setup

1. Install the CLI:
```bash
npm install -g @nutrient-sdk/nudocs-cli
```

2. Get your API key from https://nudocs.ai (click "Integration" after signing in)

3. Configure the key:
```bash
# Option 1: Environment variable
export NUDOCS_API_KEY="nudocs_your_key_here"

# Option 2: Config file
mkdir -p ~/.config/nudocs
echo "nudocs_your_key_here" > ~/.config/nudocs/api_key
```

## Commands

```bash
nudocs upload <file>              # Upload and get edit link
nudocs list                       # List all documents
nudocs link [ulid]                # Get edit link (last upload if no ULID)
nudocs pull [ulid] [--format fmt] # Download document (default: docx)
nudocs delete <ulid>              # Delete a document
nudocs config                     # Show configuration
```

## Workflow

### Upload Flow
1. Create/write document content
2. Save as markdown (or other supported format)
3. Run: `nudocs upload <file>`
4. Share the returned edit link with user

### Pull Flow
1. User requests document back
2. Run: `nudocs pull [ulid] --format <fmt>`
3. Read and present the downloaded file

### Format Selection

| Scenario | Recommended Format |
|----------|-------------------|
| User edited with rich formatting | `docx` (default) |
| Simple text/code content | `md` |
| Final delivery/sharing | `pdf` |

See `references/formats.md` for full format support.

## Natural Language Triggers

Recognize these user intents:

**Upload/Send:**
- "send to nudocs"
- "upload to nudocs"  
- "open in nudocs"
- "edit this in nudocs"
- "let me edit this in nudocs"
- "put this in nudocs"

**Pull/Fetch:**
- "pull it back"
- "pull from nudocs"
- "get that doc"
- "fetch from nudocs"
- "download from nudocs"
- "grab the updated version"
- "what did I change"
- "get my edits"

**Link:**
- "get the nudocs link"
- "share link"
- "where's that doc"
- "nudocs url"

**List:**
- "show my nudocs"
- "list my documents"
- "what docs do I have"
- "my nudocs documents"

## Document Best Practices

Before uploading, ensure good structure:
- Clear heading hierarchy (H1 → H2 → H3)
- Consistent spacing
- Appropriate list formatting
- Concise paragraphs (3-5 sentences)

See `references/document-design.md` for templates and guidelines.

## Example Session

```
User: Write me a blog post about remote work and send it to Nudocs

Agent:
1. Writes blog-remote-work.md with proper structure
2. Runs: nudocs upload blog-remote-work.md
3. Returns: "Here's your Nudocs link: https://nudocs.ai/file/01ABC..."

User: *edits in Nudocs, adds formatting, images*
User: Pull that back

Agent:
1. Runs: nudocs pull --format docx
2. Reads the downloaded file
3. Returns: "Got your updated document! Here's what changed..."
```

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| "No API key found" | Missing credentials | Set NUDOCS_API_KEY or create config file |
| "DOCUMENT_LIMIT_REACHED" | Free tier limit (10 docs) | Delete old docs or upgrade to Pro |
| "Unauthorized" | Invalid API key | Regenerate key in Nudocs settings |
| "No ULID provided" | Missing document ID | Specify ULID or upload a doc first |

## Links

- CLI: https://github.com/PSPDFKit/nudocs-cli (`@nutrient-sdk/nudocs-cli` on npm)
- MCP Server: https://github.com/PSPDFKit/nudocs-mcp-server
- Nudocs: https://nudocs.ai

## [Additional Markdown]

### references/document-design.md

# Document Design Reference

Practical guide for creating well-formatted documents for Nudocs.

---

## Structure Planning

### ASCII Outline Technique

Before writing, sketch your document structure:

```
# Title
  ## Section A
    - Point 1
    - Point 2
  ## Section B
    ### Subsection
    - Details
  ## Conclusion
```

This reveals hierarchy problems before you write content.

### Document Type Quick Patterns

| Type | Structure |
|------|-----------|
| Blog | Hook → Problem → Solution → CTA |
| Report | Summary → Findings → Analysis → Recommendations |
| How-to | Intro → Prerequisites → Steps → Conclusion |
| Analysis | Context → Data → Insights → Implications |

---

## Typography Hierarchy

### Heading Levels

| Level | Use For |
|-------|---------|
| H1 | Document title only (one per doc) |
| H2 | Major sections |
| H3 | Subsections within H2 |
| H4 | Minor divisions (use sparingly) |

**Rule**: Never skip levels. H2 → H4 is wrong; use H2 → H3.

### Text Emphasis

| Style | Purpose | Example |
|-------|---------|---------|
| **Bold** | Key terms, important points | **Required** field |
| *Italic* | Titles, new concepts, subtle emphasis | The *cascade* effect |
| `Code` | Technical terms, commands, values | Set `timeout` to `30` |

**Avoid**: Bold italic, ALL CAPS, excessive emphasis.

### Paragraph Guidelines

- **Ideal length**: 2-4 sentences
- **Max length**: 6 sentences (break up long paragraphs)
- **One idea per paragraph**
- Lead with the main point, then support

---

## Spacing Rules

### Between Elements

| Element Pair | Spacing |
|--------------|---------|
| Paragraph → Paragraph | Single blank line |
| Paragraph → Heading | Single blank line |
| Heading → Content | No blank line |
| List → Paragraph | Single blank line |
| Code block → Text | Single blank line |

### Example (Correct)

```markdown
Introduction paragraph here.

## Section Title
Content starts immediately after heading.

Another paragraph with space before it.
```

### Example (Wrong)

```markdown
Introduction paragraph here.
## Section Title

Content with wrong spacing.
```

---

## List Best Practices

### When to Use Each Type

| Type | Use When |
|------|----------|
| Bullets | Items have no sequence/priority |
| Numbers | Order matters, steps, rankings |
| Checklists | Task tracking, requirements |

### Nesting Rules

- **Max depth**: 2 levels (main + one sub)
- **Deeper nesting**: Restructure as separate sections
- **Consistency**: Same punctuation style within a list

### Formatting Consistency

**Do this**:
- Start each item with capital letter
- Use same grammatical structure (all verbs, all nouns)
- End with periods if items are sentences

**Not this**:
- some items lowercase
- Others Are Capitalized
- punctuation varies;

---

## Visual Elements

### Block Quotes

Use for:
- Callouts and important notes
- Definitions
- Quotes from sources

```markdown
> **Note**: This highlights critical information that readers shouldn't miss.
```

> **Tip**: Keep callouts brief—one to three sentences max.

### Horizontal Rules

Use to separate:
- Major document sections
- Unrelated content blocks
- Header/footer from body

```markdown
Content above.

---

Content below (distinctly different topic).
```

**Avoid**: Multiple consecutive rules, rules within sections.

### Tables

**Good for**:
- Comparisons
- Reference data
- Structured information

**Structure tips**:
- Keep columns under 5 when possible
- Left-align text, right-align numbers
- Use header row always

```markdown
| Feature | Free | Pro |
|---------|------|-----|
| Storage | 5GB | 50GB |
| Support | Email | Priority |
```

### Code Blocks

**Inline code**: Single commands, values, short references
```markdown
Run `npm install` to begin.
```

**Fenced blocks**: Multi-line code, examples, configs
```markdown
```javascript
function example() {
  return true;
}
```
```

Always specify the language for syntax highlighting.

---

## Document Templates

### Blog Post

```markdown
# [Compelling Title]

[Hook: One sentence that grabs attention]

[Problem: 1-2 paragraphs on the issue/question]

## [Solution/Main Point]

[Core content: 3-5 paragraphs with examples]

## Key Takeaways

- Point 1
- Point 2
- Point 3

## What's Next

[Call to action: What should reader do now?]
```

### Report

```markdown
# [Report Title]

## Executive Summary

[2-3 paragraph overview of findings and recommendations]

## Findings

### [Finding 1]
[Details and evidence]

### [Finding 2]
[Details and evidence]

## Analysis

[Interpretation of findings, patterns, implications]

## Recommendations

1. [Action item 1]
2. [Action item 2]
3. [Action item 3]

## Appendix

[Supporting data, methodology, references]
```

### How-To Guide

```markdown
# How to [Accomplish Task]

[Brief intro: What this guide covers and who it's for]

## Prerequisites

- Requirement 1
- Requirement 2

## Steps

### Step 1: [Action]
[Instructions]

### Step 2: [Action]
[Instructions]

### Step 3: [Action]
[Instructions]

## Troubleshooting

**Problem**: [Common issue]
**Solution**: [Fix]

## Summary

[Recap what was accomplished, next steps]
```

### Analysis Document

```markdown
# [Analysis Title]

## Context

[Background: Why this analysis, what prompted it]

## Data

[Sources, methodology, key metrics]

| Metric | Value | Change |
|--------|-------|--------|
| [X] | [Y] | [Z] |

## Insights

### [Insight 1]
[Explanation and evidence]

### [Insight 2]
[Explanation and evidence]

## Implications

[What this means, recommended actions]

## Limitations

[Caveats, data gaps, assumptions]
```

---

## Quick Reference Checklist

Before uploading to Nudocs:

- [ ] Single H1 title at top
- [ ] Logical heading hierarchy (no skipped levels)
- [ ] Consistent list formatting
- [ ] Paragraphs under 6 sentences
- [ ] Single blank lines between elements
- [ ] Code blocks have language specified
- [ ] Tables have header rows
- [ ] No excessive emphasis (bold/italic)
- [ ] Callouts used sparingly

### references/formats.md

# Nudocs Format Reference

Supported document formats for upload (input) and download/export (output).

---

## Input Formats (Upload)

| Format | Extensions | Notes |
|--------|------------|-------|
| Markdown | `.md` | Full CommonMark + GFM tables, footnotes |
| HTML | `.html`, `.xhtml` | Inline styles preserved |
| LaTeX | `.latex`, `.tex` | Math, bibliographies supported |
| reStructuredText | `.rst` | Sphinx directives supported |
| Org mode | `.org` | Emacs org-mode syntax |
| Textile | `.textile` | Legacy markup format |
| DocBook XML | `.xml`, `.dbk` | Technical documentation standard |
| EPUB | `.epub` | E-book format (extracts content) |
| MediaWiki | `.wiki` | Wikipedia-style markup |
| Jupyter Notebook | `.ipynb` | Code cells + markdown cells |
| OpenDocument | `.odt` | LibreOffice/OpenOffice native |
| Microsoft Word | `.doc`, `.docx` | Full formatting support |
| Rich Text | `.rtf` | Cross-platform rich text |
| Plain Text | `.txt` | No formatting |
| PDF | `.pdf` | Text extraction (formatting limited) |

### Input Format Details

**Best fidelity:** Markdown, HTML, LaTeX, DOCX, ODT
**Limited fidelity:** PDF (layout-based, text extraction only)

---

## Output Formats (Download/Export)

| Format | Extensions | Best For |
|--------|------------|----------|
| Markdown | `.md` | Version control, plain text editing |
| HTML | `.html`, `.xhtml` | Web publishing, email |
| LaTeX | `.latex`, `.tex` | Academic papers, typesetting |
| PDF | `.pdf` | Final distribution, printing |
| reStructuredText | `.rst` | Python docs, Sphinx projects |
| Org mode | `.org` | Emacs users, literate programming |
| Textile | `.textile` | Legacy systems |
| DocBook XML | `.xml`, `.dbk` | Technical manuals |
| EPUB | `.epub` | E-readers, digital books |
| Microsoft Word | `.doc`, `.docx` | Business documents, collaboration |
| OpenDocument | `.odt` | Open-source office suites |
| Rich Text | `.rtf` | Cross-platform compatibility |
| Plain Text | `.txt` | Maximum compatibility |
| MediaWiki | `.wiki` | Wiki publishing |
| AsciiDoc | `.adoc`, `.asciidoc` | Technical docs, O'Reilly books |
| Jupyter Notebook | `.ipynb` | Data science, reproducible research |

---

## Format Selection Guide

### Quick Decision Matrix

| Use Case | Recommended Format |
|----------|-------------------|
| Git/version control | Markdown |
| Academic paper | LaTeX → PDF |
| Business report | DOCX or PDF |
| Web publishing | HTML |
| E-book | EPUB |
| Technical docs | AsciiDoc or RST |
| Data science | Jupyter Notebook |
| Universal sharing | PDF |
| Editing collaboration | DOCX |

### Markdown vs DOCX vs PDF

| Aspect | Markdown | DOCX | PDF |
|--------|----------|------|-----|
| Editable | ✅ Plain text | ✅ Rich editor | ❌ Limited |
| Version control | ✅ Excellent | ⚠️ Binary diffs | ❌ Binary |
| Formatting | ⚠️ Basic | ✅ Rich | ✅ Preserved |
| Collaboration | ✅ Git workflows | ✅ Track changes | ❌ Comments only |
| Universal viewing | ⚠️ Needs render | ⚠️ Needs Word | ✅ Any device |
| File size | ✅ Tiny | ⚠️ Medium | ⚠️ Medium-large |

**Use Markdown when:** Source control matters, plain text preferred, technical docs
**Use DOCX when:** Business collaboration, rich formatting needed, non-technical users
**Use PDF when:** Final distribution, print-ready, legal/archival purposes

---

## Round-Trip Considerations

### What Survives Conversion

| Feature | MD↔HTML | MD↔DOCX | DOCX↔PDF | LaTeX↔PDF |
|---------|---------|---------|----------|-----------|
| Headings | ✅ | ✅ | ✅ | ✅ |
| Bold/Italic | ✅ | ✅ | ✅ | ✅ |
| Lists | ✅ | ✅ | ✅ | ✅ |
| Tables | ✅ | ✅ | ✅ | ✅ |
| Images | ✅ | ✅ | ✅ | ✅ |
| Links | ✅ | ✅ | ✅ | ✅ |
| Footnotes | ✅ | ⚠️ | ✅ | ✅ |
| Math equations | ⚠️ | ⚠️ | ✅ | ✅ |
| Custom styles | ❌ | ⚠️ | ✅ | ✅ |
| Page layout | ❌ | ⚠️ | ✅ | ✅ |
| Comments | ❌ | ✅ | ❌ | ❌ |
| Track changes | ❌ | ✅ | ❌ | ❌ |

✅ = Preserved | ⚠️ = Partial/degraded | ❌ = Lost

### Lossless Round-Trips

These conversions preserve content reliably:
- Markdown ↔ HTML ↔ Markdown
- DOCX ↔ ODT ↔ DOCX
- LaTeX → PDF (one-way, high fidelity)
- Markdown → PDF (one-way)

### Lossy Conversions (Avoid for Editing)

- PDF → anything (layout information lost)
- DOCX → Markdown (complex formatting stripped)
- HTML with CSS → Markdown (styling lost)

---

## Best Practices

### For Technical Documentation
```
Source: Markdown or AsciiDoc
Output: HTML (web), PDF (download)
```

### For Academic Writing
```
Source: LaTeX
Output: PDF
Collaboration: Overleaf or Git
```

### For Business Documents
```
Source: DOCX (if collaboration needed)
Output: PDF (for distribution)
```

### For Publishing
```
Source: Markdown or DOCX
Output: EPUB (e-books), HTML (web), PDF (print)
```

---

## gimme Format Examples

```bash
# Upload with explicit format
gimme up paper.tex --format latex

# Download to specific format  
gimme dl abc123 --format pdf
gimme dl abc123 --format docx
gimme dl abc123 --format epub

# Convert between formats
gimme dl abc123 --format md      # Get as Markdown
gimme dl abc123 --format html    # Get as HTML
```

### Format Aliases

| Alias | Resolves To |
|-------|-------------|
| `md` | `markdown` |
| `tex` | `latex` |
| `word` | `docx` |
| `odf` | `odt` |
| `ascii` | `asciidoc` |
| `rst` | `rst` |
| `notebook` | `ipynb` |


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jdrhyne",
  "slug": "nudocs",
  "displayName": "Nudocs",
  "latest": {
    "version": "1.2.0",
    "publishedAt": 1770997849960,
    "commit": "https://github.com/openclaw/skills/commit/84b8b2cef9cf88a302c0b23266effa9c6daca4da"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1768279469774,
      "commit": "https://github.com/clawdbot/skills/commit/acf39fb2e477a6266a5441c1bd05417d8eb36dac"
    }
  ]
}
```

