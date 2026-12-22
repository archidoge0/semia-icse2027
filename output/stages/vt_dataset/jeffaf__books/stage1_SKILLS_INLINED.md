---
name: books
version: 1.0.0
description: "CLI for AI agents to search and lookup books for their humans. Uses Open Library API. No auth required."
homepage: https://openlibrary.org
metadata:
  openclaw:
    emoji: "📚"
    requires:
      bins: ["bash", "curl", "jq"]
    tags: ["books", "reading", "open-library", "literature", "cli"]
---

# Book Lookup

CLI for AI agents to search and lookup books for their humans. "What's that fantasy series about the magic university?" — now your agent can answer.

Uses Open Library API. No account or API key needed.

## Usage

```
"Search for books called The Name of the Wind"
"Find books by Patrick Rothfuss"
"Tell me about work ID OL27448W"
"Who is author OL23919A?"
```

## Commands

| Action | Command |
|--------|---------|
| Search | `books search "query"` |
| Get book details | `books info <work_id>` |
| Get author info | `books author <author_id>` |

### Examples

```bash
books search "the name of the wind"     # Find books by title
books search "author:brandon sanderson" # Search by author
books info OL27448W                     # Get full details by work ID
books author OL23919A                   # Get author bio and works
```

## Output

**Search output:**
```
[OL27448W] The Name of the Wind — Patrick Rothfuss, 2007, ⭐ 4.5
```

**Info output:**
```
📚 The Name of the Wind
   Work ID: OL27448W
   First Published: March 27, 2007
   Subjects: Fantasy, Magic, Coming of Age

📖 Description:
[Full description text]

🖼️ Cover: https://covers.openlibrary.org/b/id/12345-L.jpg
```

**Author output:**
```
👤 Patrick Rothfuss
   Born: June 6, 1973
   Author ID: OL23919A

📖 Bio:
[Author biography]

=== Works ===
[OL27448W] The Name of the Wind, 2007
[OL16313124W] The Wise Man's Fear, 2011
```

## Notes

- Uses Open Library API (openlibrary.org)
- No authentication required
- Work IDs look like: OL27448W
- Author IDs look like: OL23919A
- Search supports `author:`, `title:`, `subject:` prefixes
- Cover images available in S, M, L sizes

---

## Agent Implementation Notes

**Script location:** `{skill_folder}/books` (wrapper to `scripts/books`)

**When user asks about books:**
1. Run `./books search "title or author"` to find work ID
2. Run `./books info <work_id>` for full details
3. Run `./books author <author_id>` for author info and bibliography

**Search tips:**
- Use `author:name` to search specifically by author
- Use `title:name` to search specifically by title
- Use `subject:topic` to search by genre/subject

**Don't use for:** E-books, audiobooks, purchasing, or reading the actual content.

## [Additional Markdown]

### README.md

# 📚 books-skill

CLI for AI agents to search and lookup books for their humans. Uses [Open Library API](https://openlibrary.org). No auth required.

## Installation

```bash
git clone https://github.com/jeffaf/books-skill.git
cd books-skill
chmod +x books scripts/books
```

## Requirements

- bash
- curl
- jq

## Usage

```bash
# Search for books
./books search "the name of the wind"
./books search "author:patrick rothfuss"

# Get book details by work ID
./books info OL27448W

# Get author info and their works
./books author OL23919A
```

## Output Examples

**Search:**
```
[OL27448W] The Name of the Wind — Patrick Rothfuss, 2007, ⭐ 4.5
[OL16313124W] The Wise Man's Fear — Patrick Rothfuss, 2011, ⭐ 4.3
```

**Info:**
```
📚 The Name of the Wind
   Work ID: OL27448W
   First Published: March 27, 2007
   Subjects: Fantasy, Fiction, Magic

📖 Description:
Told in Kvothe's own voice, this is the tale of the magically gifted young man...

🖼️ Cover: https://covers.openlibrary.org/b/id/8259447-L.jpg
```

**Author:**
```
👤 Patrick Rothfuss
   Born: June 6, 1973
   Author ID: OL23919A

📖 Bio:
Patrick James Rothfuss is an American writer of epic fantasy...

=== Works ===
[OL27448W] The Name of the Wind, 2007
[OL16313124W] The Wise Man's Fear, 2011
```

## API Reference

This tool wraps the [Open Library API](https://openlibrary.org/developers/api):

- Search: `/search.json?q={query}`
- Work: `/works/{id}.json`
- Author: `/authors/{id}.json`

No API key required.

## For AI Agents

See [SKILL.md](./SKILL.md) for OpenClaw skill metadata and agent implementation notes.

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jeffaf",
  "slug": "books",
  "displayName": "Books",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770258658457,
    "commit": "https://github.com/clawdbot/skills/commit/8140166c36061a0325034ee36336b6458b668c12"
  },
  "history": []
}
```

