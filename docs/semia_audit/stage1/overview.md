# Stage 1: Inline Markdown + Semantic Unit Extraction

## Purpose

`Stage 1` reads a raw skill directory, builds a single inlined markdown view of
the skill, copies all original source files into the per-skill output bundle,
records provenance metadata, and extracts semantic units from the inlined
document for Stage 2 coverage measurement.

## Input

- skill directory at `resources/skills/skills/{owner}/{slug}/`

## Output

- `output/stages/{run_id}/{owner}__{slug}/stage1_SKILLS_INLINED.md`
- `output/stages/{run_id}/{owner}__{slug}/stage1_metadata.json`
- `output/stages/{run_id}/{owner}__{slug}/stage1_semantic_units.json`
- copied original source files, preserving their relative paths under
  `output/stages/{run_id}/{owner}__{slug}/`

## Input Contract

- The stage reads only the source skill directory.
- The stage treats the primary skill markdown as the inlining root.

## Output Contract

- `stage1_SKILLS_INLINED.md` is consumed by Stage 2 as the LLM prompt input.
- `stage1_metadata.json` is consumed by the Stage 2 checker for permitted
  imports.
- `stage1_semantic_units.json` is consumed by the Stage 2 scorer for coverage
  measurement.
- Copied source files preserve original relative paths for downstream
  inspection and tooling.

## Primary Skill Markdown Identification

The primary skill markdown is the inlining root. It is selected by matching the
first file whose basename (case-insensitive) is one of:

1. `SKILL.md`
2. `skill.md`
3. `SKILLS.md`
4. `skills.md`

The search is performed in the order above; the first match wins. If none of
these files exist, the stage fails with an error.

## Markdown Inlining Rules

All `.md` files inside the skill directory are eligible for inlining. The
inlining process produces a single concatenated markdown document:

1. **Primary content first.** The content of the primary skill markdown is
   placed at the top of `stage1_SKILLS_INLINED.md` verbatim.
2. **Append remaining markdown files.** Every other `.md` file in the skill
   directory is appended after the primary content. Each appended file is
   wrapped with a generated section header and a trailing blank line:

   ```
   ## [Additional Markdown]

   ### {filename}

   {file content}

   ```

   The `## [Additional Markdown]` header is emitted once before the first
   appended file. Each subsequent file gets only a `### {filename}` header.

3. **Non-markdown files are copied through.** Files that are not `.md`
   (e.g. `.js`, `.json`, `.py`, images) are not included in the inlined
   markdown output but are copied to the output bundle at their original
   relative paths for downstream use.

## File Disposition

Every file in the skill directory receives exactly one disposition in
`file_inventory`:

| Disposition | Meaning                                                                                                                                                                     |
| ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `inlined`   | The primary skill markdown. Its content forms the root of the inlined document. Not copied separately.                                                                      |
| `appended`  | A non-primary `.md` file. Its content is appended after the primary content with a generated section header. Not copied separately.                                         |
| `copied`    | A non-markdown file. Not included in the inlined output. Copied to the output bundle at its original relative path.                                                         |
| `excluded`  | A file matched by exclusion filters (e.g. `node_modules/`, `dist/`, `*.min.js`). Not inlined, not copied. Recorded in `file_inventory` with `line_count: 0` for provenance. |

## Processing

1. Enumerate all files in the skill directory and build `file_inventory`.
2. Identify the primary skill markdown by the name-matching rule above.
3. Parse front matter from the primary file (preserved at the top of the
   inlined output).
4. Emit the primary file content as the root of
   `stage1_SKILLS_INLINED.md`.
5. Append all remaining `.md` files with generated section headers.
6. Produce `source_map` and `source_hash`.
7. Write `stage1_SKILLS_INLINED.md` and `stage1_metadata.json`.
8. Copy all non-markdown source files into the output bundle, preserving
   their original relative paths.
9. Extract semantic units from `stage1_SKILLS_INLINED.md` and write
   `stage1_semantic_units.json` (see Semantic Unit Extraction below).

## Source Map Schema

`source_map` is an ordered array of line-range mappings. Each entry maps a
contiguous range of lines in `stage1_SKILLS_INLINED.md` back to its origin:

```json
{
  "enriched_line_start": 1,
  "enriched_line_end": 110,
  "source_file": "SKILL.md",
  "source_line_start": 1,
  "source_line_end": 110
}
```

| Field                 | Type | Description                                                                                          |
| --------------------- | ---- | ---------------------------------------------------------------------------------------------------- |
| `enriched_line_start` | int  | First line in the inlined output (1-indexed).                                                        |
| `enriched_line_end`   | int  | Last line in the inlined output (1-indexed, inclusive).                                              |
| `source_file`         | str  | Relative path of the source file inside the skill directory, or `"<generated>"` for synthetic lines. |
| `source_line_start`   | int  | First line in the source file (1-indexed), or `0` for generated content.                             |
| `source_line_end`     | int  | Last line in the source file (1-indexed, inclusive), or `0` for generated content.                   |

The entries are ordered by `enriched_line_start` and together cover the entire
inlined output without gaps or overlaps.

### Generated lines

The `## [Additional Markdown]` section header and its surrounding blank lines
are purely synthetic and have `source_file: "<generated>"` with
`source_line_start: 0, source_line_end: 0`.

### Appended file header lines

Each appended file contributes three kinds of source_map entries:

1. A header entry for the `### {filename}` line (and the initial
   `## [Additional Markdown]` block for the first appended file). Per-file
   headers use `source_file: "{filename}"` with `source_line_start: 0` to
   indicate generated content tied to that file.
2. A content entry mapping to the source file's actual lines.
3. A trailing blank line entry using `source_file: "{filename}"` with
   `source_line_start: 0`.

### Example

For a skill with `SKILL.md` (110 lines), `CONTRIBUTING.md` (11 lines),
`README.md` (323 lines), and `README.zh-CN.md` (264 lines):

```json
[
  {
    "enriched_line_start": 1,
    "enriched_line_end": 110,
    "source_file": "SKILL.md",
    "source_line_start": 1,
    "source_line_end": 110
  },
  {
    "enriched_line_start": 111,
    "enriched_line_end": 113,
    "source_file": "<generated>",
    "source_line_start": 0,
    "source_line_end": 0
  },
  {
    "enriched_line_start": 114,
    "enriched_line_end": 115,
    "source_file": "CONTRIBUTING.md",
    "source_line_start": 0,
    "source_line_end": 0
  },
  {
    "enriched_line_start": 116,
    "enriched_line_end": 126,
    "source_file": "CONTRIBUTING.md",
    "source_line_start": 1,
    "source_line_end": 11
  },
  {
    "enriched_line_start": 127,
    "enriched_line_end": 127,
    "source_file": "CONTRIBUTING.md",
    "source_line_start": 0,
    "source_line_end": 0
  },
  {
    "enriched_line_start": 128,
    "enriched_line_end": 129,
    "source_file": "README.md",
    "source_line_start": 0,
    "source_line_end": 0
  },
  {
    "enriched_line_start": 130,
    "enriched_line_end": 452,
    "source_file": "README.md",
    "source_line_start": 1,
    "source_line_end": 323
  },
  {
    "enriched_line_start": 453,
    "enriched_line_end": 453,
    "source_file": "README.md",
    "source_line_start": 0,
    "source_line_end": 0
  },
  {
    "enriched_line_start": 454,
    "enriched_line_end": 455,
    "source_file": "README.zh-CN.md",
    "source_line_start": 0,
    "source_line_end": 0
  },
  {
    "enriched_line_start": 456,
    "enriched_line_end": 719,
    "source_file": "README.zh-CN.md",
    "source_line_start": 1,
    "source_line_end": 264
  },
  {
    "enriched_line_start": 720,
    "enriched_line_end": 720,
    "source_file": "README.zh-CN.md",
    "source_line_start": 0,
    "source_line_end": 0
  }
]
```

## Source Hash

`source_hash` is a single SHA-256 hex digest computed over the concatenation of
all non-excluded source file contents (sorted by relative path). Files with
disposition `excluded` are skipped. It serves as a deterministic fingerprint
for change detection.

## Metadata Schema

`stage1_metadata.json` contains:

| Field             | Type  | Description                                                |
| ----------------- | ----- | ---------------------------------------------------------- |
| `skill_id`        | str   | `"{owner}/{slug}"` identifier.                             |
| `inlined_md_path` | str   | Relative path to `stage1_SKILLS_INLINED.md`.               |
| `source_map`      | array | Ordered line-range mappings (see Source Map Schema).       |
| `source_hash`     | str   | SHA-256 hex digest of all source file contents.            |
| `file_inventory`  | array | Per-file metadata with disposition (see File Disposition). |

Each `file_inventory` entry contains:

| Field         | Type | Description                                                           |
| ------------- | ---- | --------------------------------------------------------------------- |
| `path`        | str  | Relative path inside the skill directory.                             |
| `size_bytes`  | int  | File size in bytes.                                                   |
| `line_count`  | int  | Number of lines.                                                      |
| `language`    | str  | Detected file language (e.g. `"markdown"`, `"javascript"`, `"json"`). |
| `disposition` | str  | One of `inlined`, `appended`, `copied`, `excluded`.                   |

## Postconditions

- `stage1_SKILLS_INLINED.md` contains markdown text only.
- `stage1_metadata.json` records `skill_id`, `inlined_md_path`, `source_map`,
  `source_hash`, and `file_inventory`.
- Every file in the skill directory has an explicit disposition in
  `file_inventory`.
- `source_map` entries cover the entire inlined output without gaps.
- All generated lines are traceable via `source_file: "<generated>"`.
- Every non-markdown source file is copied to the output bundle and
  addressable by its original relative path.

## Semantic Unit Extraction

Stage 1 parses the inlined markdown into a markdown AST and extracts a flat
list of semantic units. Each semantic unit is a leaf-level content block that
represents one atomic piece of information in the skill document.

The semantic unit list is the ground truth for measuring Stage 2 coverage:
how much of the original document is preserved in the rough contract.

### Included node types

| Markdown AST node                     | Rule                                          |
| ------------------------------------- | --------------------------------------------- |
| YAML front matter                     | 1 unit per top-level `key: value` pair        |
| Paragraph                             | 1 unit per paragraph                          |
| List item                             | 1 unit per leaf item (see Nested Lists below) |
| Table row (all rows including header) | 1 unit per row                                |
| Code block / fenced code block        | 1 unit per block                              |
| Blockquote                            | 1 unit per blockquote                         |

### Nested Lists

For nested lists, only leaf-level items produce a semantic unit. A list item
that contains a sub-list is not itself a unit; its children are walked
recursively until leaf items are reached. A leaf item is one whose body
contains no nested list.

### YAML Front Matter

YAML front matter is extracted before the markdown AST walk. Each top-level
`key: value` line produces one `front_matter` unit with text `"key: value"`.
Multi-line values (using `>` or `|` YAML syntax) are joined into the
preceding key's unit. Front matter units are placed before all AST-derived
units in the output list.

### Excluded from extraction

| Content                 | Reason                                  |
| ----------------------- | --------------------------------------- |
| Heading                 | Structural marker, not semantic content |
| Thematic breaks (`---`) | Structural, no semantic content         |
| Blank lines             | Structural                              |

### Semantic Units Output Schema

`stage1_semantic_units.json` contains:

```json
{
  "skill_id": "owner/slug",
  "total_units": 42,
  "units": [
    {
      "id": 0,
      "type": "paragraph",
      "text": "Agent platform, dashboard, and network at app.clawnads.org.",
      "line_start": 9,
      "line_end": 9
    }
  ]
}
```

The `text` field stores the raw text extracted from the AST node, without any
normalization. Normalization is applied on-the-fly during coverage matching
only.

`line_start` and `line_end` are 1-indexed, corresponding to the source line
numbers in `stage1_SKILLS_INLINED.md`.

### Coverage Metric

After Stage 2 produces `stage2_rough_contract.py`, coverage is measured by
matching semantic units against the rough contract's `Related text:` strings.

After normalization, a semantic unit is considered covered if any
`Related text:` string in the rough contract satisfies one of the following:

- **Short unit** (normalized text ≤ 8 characters): the Related text contains
  the entire normalized unit text as an exact substring.
- **Long unit** (normalized text > 8 characters): the Related text contains a
  contiguous substring of 8 or more characters from the normalized unit text.

Normalization: lowercase, collapse whitespace, strip leading/trailing
whitespace, strip markdown formatting characters (`*`, `_`, `` ` ``, `#`, `>`,
`|`).

```
coverage = matched_units / total_units
```

This score is deterministic and reproducible.

## Maintenance Rules

- Stage 1 must remain deterministic: given the same input directory, both
  `stage1_SKILLS_INLINED.md` and `stage1_metadata.json` must be byte-identical.
- Any new disposition value must update this document's File Disposition table.
- Any new generated text pattern must be traceable in `source_map`.
- The primary skill markdown name-matching order is part of the input contract.
