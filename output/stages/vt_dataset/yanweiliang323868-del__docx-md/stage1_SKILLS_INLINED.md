---
name: docx-md
description: |
  Low-level docx format tool for AI document review. Three operations: (1) read docx → output compact Markdown or JSON; (2) apply edits JSON back to docx (tracked revisions and comments); (3) finalize (accept revisions, remove comments). Markdown output saves tokens vs full JSON. Use when raw .docx read/write is needed. For full contract review workflow, use contract-review-workflow which invokes this tool.
---

# Word DOCX (OOXML) – docx-md

## Overview

Three entry points: **Read** – output compact Markdown (default, token-efficient) or full JSON; **Modify** – apply AI-returned edits to the docx; **Finalize** – accept all revisions and remove all comments. Implemented via OOXML (ZIP + XML). No commercial Word libraries required.

## Workflow

| Goal | Action |
|------|--------|
| **Get document for AI** | **Read**: run read script → Markdown (default) or JSON. Markdown includes `<!-- b:N -->` blockIndex markers for edit targeting. |
| **Apply AI edits to docx** | **Modify**: run apply script with docx + edits JSON → new docx with track changes and comments. |
| **Deliver final version** | **Finalize**: run finalize script → new docx with no revisions/comments. |

## LLM-oriented pipeline

1. **Read** – Parse docx; output **Markdown** (default) or JSON. Markdown uses `<!-- b:N -->` prefix per block; revisions: `{+inserted+}` `{-deleted-}`; comments: `[comment: text]`.
2. Send the output + task prompt to the model; **require the model to output only the edit JSON**: `blockIndex`, `originalContent`, `content`, `basis` .
3. **Modify** – Script infers op from `blockIndex`, `originalContent`, `content`, `basis`; converts to OOXML (`w:ins` / `w:del` / comment anchors), then write back to Word.
4. **Finalize** – When the user confirms, run finalize to accept all revisions and remove all comments.

See [references/llm-pipeline.md](references/llm-pipeline.md) for the Markdown format, JSON schema, and edit format.

## 1. Read

- Parse `word/document.xml` (`w:body` only) and `word/comments.xml`.
- Output **Markdown** (default) or **JSON**. Markdown is compact and token-efficient.

**Script**: `scripts/read_docx.py`

```bash
# Default: Markdown output (token-efficient)
python3 skills/docx-md/scripts/read_docx.py document.docx
python3 skills/docx-md/scripts/read_docx.py document.docx -o result.md

# JSON output (full structure)
python3 skills/docx-md/scripts/read_docx.py document.docx -f json -o result.json
```

**Options**:
- `-o`, `--output` – Output path (default: stdout)
- `-f`, `--format` – `md` (default) or `json`

## 2. Modify

- **Input**: docx path + edit JSON `{ modifications: [{ blockIndex, originalContent, content, basis }] }` (same `blockIndex` as read output).
- **Flow**: Convert JSON to OOXML (`w:ins` / `w:del` / comments), then write back to Word.

**Script**: `scripts/apply_edits_docx.py`. Use `-` as edits file to read JSON from stdin.

```bash
python3 skills/docx-md/scripts/apply_edits_docx.py document.docx edits.json -o output.docx
python3 skills/docx-md/scripts/apply_edits_docx.py document.docx - -o output.docx  # stdin
```

**Options**: `--author` (default: "Review")

## 3. Finalize

- Accept all revisions (flatten to final text), remove all comments. Save as new docx.
- Uses `docx-revisions` to accept revisions (preserves encoding), then removes comment markup via regex on raw bytes.

**Script**: `scripts/finalize_docx.py`

**Requires**: `pip install docx-revisions` (see `requirements.txt`)

```bash
python3 skills/docx-md/scripts/finalize_docx.py input.docx -o output.docx
```

## Resources

### scripts/

- **read_docx.py** – Read: `python3 scripts/read_docx.py document.docx [-o out.md] [-f md|json]`
- **apply_edits_docx.py** – Modify: `python3 scripts/apply_edits_docx.py document.docx edits.json -o output.docx`
- **finalize_docx.py** – Finalize: `python3 scripts/finalize_docx.py input.docx -o output.docx`

### references/

- **ooxml.md** – OOXML layout (document.xml, comments.xml, revisions, comments)
- **llm-pipeline.md** – Pipeline: read → Markdown/JSON → model edits → modify; defines Markdown format, JSON shape (blockIndex, originalContent, content, basis)

## [Additional Markdown]

### README.md

# docx-md

Low-level DOCX format tool for AI document review. Converts Word documents to compact Markdown or JSON, applies AI edits back to DOCX with tracked revisions and comments, and finalizes documents.

**License**: [GPL-3.0](LICENSE) — See [License](#license) below.

---

## Overview

| Operation | Description |
|-----------|-------------|
| **Read** | Parse DOCX → output Markdown (default, token-efficient) or JSON |
| **Modify** | Apply AI-returned edit JSON → DOCX with track changes and comments |
| **Finalize** | Accept all revisions, remove comments → clean DOCX |

---

## docx-md vs Raw XML Modification

| Aspect | **Raw XML (OOXML) modification** | **docx-md** |
|--------|----------------------------------|-------------|
| **AI input** | Raw `word/document.xml`, namespaces, `w:p`/`w:r`/`w:t` structure | Structured Markdown or JSON with `blockIndex` |
| **AI output** | Python/XML snippets, `w:ins`/`w:del` tags, RSID, run splitting | Edit JSON: `{ blockIndex, originalContent, content, basis }` |
| **AI knowledge required** | OOXML schema, RSID, run boundaries, comment anchors | Only compare original vs new text; script infers op |
| **Token cost** | High (XML markup, long code) | Lower (compact Markdown, small JSON) |
| **Error surface** | High (XML structure, RSID, namespaces) | Lower (schema-driven, script validates) |
| **Format preservation** | Manual (must preserve pPr, rPr when editing) | Automatic (apply script preserves pPr, rPr) |
| **Workflow** | Unpack → edit XML/Python → pack | Read → AI edits JSON → apply |

**Summary**: Raw XML requires the AI to understand OOXML internals. docx-md hides OOXML complexity: the AI reads structured content, outputs simple edit JSON, and the apply script handles OOXML generation and format preservation (pPr, rPr).

---

## AI Output Format (Apply / 回填 Input)

The AI outputs **only** `blockIndex`, `originalContent`, `content`, `basis`. The apply script infers the operation (replace / delete / add_comment) from these fields — the AI does **not** choose `op`.

### JSON Shape

```json
{
  "modifications": [
    { "blockIndex": 5, "originalContent": "原文本", "content": "修改后文本", "basis": "修改依据" }
  ]
}
```

| Field | Required | Meaning |
|-------|----------|---------|
| `blockIndex` | ✅ | Paragraph index (from `<!-- b:N -->` or `body[].blockIndex`) |
| `originalContent` | — | Original text for diff / delete. Empty or omit for pure comment. |
| `content` | — | New text. Empty = delete or pure comment. |
| `basis` | — | Reason / legal basis → Word comment |

### Op Inference (Script Logic)

The script infers the operation:

| Condition | Operation |
|-----------|-----------|
| `content` non-empty, `originalContent` non-empty | **replace** — diff 段内替换 (w:ins/w:del) |
| `content` non-empty, `originalContent` empty | **insert_paragraph_after** — 在 block 后新增段落 (w:ins) |
| `content` empty, `originalContent` non-empty | **delete** — mark block as w:del |
| Both empty, `basis` non-empty | **add_comment** — add Word comment |

### Rules

- `blockIndex` must match the `<!-- b:N -->` or `body[].blockIndex` from the read output.
- Only `w:p` (paragraph) blocks are editable; table blocks are skipped.
- The apply script preserves paragraph (`pPr`) and run (`rPr`) formatting automatically.

---

## Usage

```bash
# Read → Markdown (default)
python3 scripts/read_docx.py document.docx -o output.md

# Read → JSON
python3 scripts/read_docx.py document.docx -f json -o output.json

# Apply edits
python3 scripts/apply_edits_docx.py document.docx edits.json -o reviewed.docx

# Finalize
python3 scripts/finalize_docx.py reviewed.docx -o final.docx
```

---

## Markdown Format (Read Output)

Each block is prefixed with `<!-- b:N -->` (N = blockIndex):

- **Insertion**: `{+text+}`
- **Deletion**: `{-text-}`
- **Comment**: `[comment: text]`

Example:

```markdown
<!-- b:0 --># Chapter 1
<!-- b:1 -->Payment in {-30-}{+60+} days. [comment: Confirm period]
```

---

## Requirements

- Python 3.10+
- `lxml`: `pip install lxml`

---

## License

This skill is licensed under **GNU General Public License v3.0 (GPL-3.0)**.

- Copyright (c) 2025 yanweiliang
- You may use, modify, and distribute this code under the terms of GPL-3.0.
- Using this skill and all derivative works (modifications, forks, integrations) must comply with GPL-3.0.
- See [LICENSE](LICENSE) for the full text.

**Note**: OpenClaw core is MIT-licensed. Using OpenClaw itself does not require GPL. However, **using this skill** and **all derivative works of this skill** (modifications, forks, integrations that include or build upon this skill) must comply with GPL-3.0.

### references/llm-pipeline.md

# LLM-Oriented DOCX Pipeline

For long documents (e.g. contracts) sent to an LLM for edits, use **compact read → structured representation → LLM → edit JSON → write-back**. Markdown output is token-efficient compared to full JSON.

---

## 1. Overall flow

```
docx → [read] → Markdown (or JSON)
                    ↓
         + prompt → LLM
                    ↓
         edit JSON (blockIndex, originalContent, content, basis)
                    ↓
         [apply_edits_docx] → OOXML → write back to docx
```

- **Read**: Output Markdown (default) or JSON. Markdown uses `<!-- b:N -->` blockIndex markers; revisions: `{+inserted+}` `{-deleted-}`; comments: `[comment: text]`.
- **LLM output**: The model outputs only **edit JSON** with `blockIndex`, `originalContent`, `content`, `basis`. No `op` — the script infers replace/delete/add_comment from these fields.
- **Apply**: Convert JSON to OOXML (`w:ins` / `w:del` / comment anchors) and write back.

---

## 2. Markdown format (default, token-efficient)

Each block is prefixed with `<!-- b:N -->` where N is the blockIndex. The LLM uses this to reference blocks when producing edits.

### Block types

- **Headings**: `<!-- b:0 --># Chapter 1` (level 1–6)
- **Paragraphs**: `<!-- b:1 -->Plain text content.`
- **Tables**: `<!-- b:3 -->| A | B |\n| C | D |`

### Revisions and comments

- **Insertion**: `{+inserted text+}`
- **Deletion**: `{-deleted text-}`
- **Comment**: `[comment: Comment text here]` (inline) or comment ID reference

### Example

```markdown
<!-- b:0 --># Chapter 1 General
<!-- b:1 -->This contract is entered into by the {+following+} parties.
<!-- b:2 -->## Article 2
<!-- b:3 -->| Party A | Party B |
| Company A | Company B |
<!-- b:4 -->Payment terms: 30 days. [comment: Please confirm 30 or 60 days]
```

Use `blockIndex` from the `<!-- b:N -->` markers when outputting edits.

---

## 3. JSON format (full structure)

Use `-f json` when you need the full structure. Schema: `{ body, comments, path }`. Each block: `type`, `blockIndex`, `segments`.

**Segment types**:
- `{"type": "text", "value": "..."}`
- `{"type": "insert", "text": "...", "author", "date"}`
- `{"type": "delete", "text": "...", "author", "date"}`
- `{"type": "comment", "id": "..."}` (full content in top-level `comments`)

---

## 4. Edit JSON (LLM output)

The model outputs **only** this JSON shape. No `op` field — the apply script infers the operation from the fields.

```json
{
  "modifications": [
    { "blockIndex": 5, "originalContent": "原文本", "content": "修改后文本", "basis": "修改依据" }
  ]
}
```

| Field | Meaning |
|-------|---------|
| `blockIndex` | Paragraph index (from `<!-- b:N -->`) |
| `originalContent` | Original text for diff or delete |
| `content` | New text; empty = delete or pure comment |
| `basis` | Reason / legal basis → Word comment |

**Op inference** (script logic):  
`content` non-empty → replace (diff 段内替换); `content` empty + `originalContent` → delete; both empty + `basis` → add_comment.

---

## 5. Scripts

| Script | Purpose |
|--------|---------|
| `read_docx.py` | Read docx → Markdown (default) or JSON |
| `apply_edits_docx.py` | Apply edits JSON → docx with track changes and comments |
| `finalize_docx.py` | Accept all revisions, remove comments → clean docx |

### references/ooxml.md

# OOXML Reference for DOCX (Word)

DOCX is a ZIP archive. This skill’s **modify** flow: the AI returns **standard edit JSON** (insert / delete / comments + positions) → the program **converts JSON to OOXML** (`w:ins` / `w:del` / comment anchors) → writes back to the docx. Below is the OOXML structure reference used for reading and writing.

Key parts:

- `word/document.xml` – main body (paragraphs, tables, runs, revisions, comment references)
- `word/comments.xml` – comment content (id, author, date, text)
- `word/_rels/document.xml.rels` – relationships (e.g. comments part)
- `[Content_Types].xml` – part types

Namespace used below: `w` = `http://schemas.openxmlformats.org/wordprocessingml/2006/main`.

## Reading

### Body and text

- Body: `w:body` in `word/document.xml`.
- Paragraphs: `w:p`; runs: `w:r`; inline text: `w:t`.
- **Insertions**: `w:ins` contains runs that are “tracked insertions”; take `w:t` inside for the inserted text.
- **Deletions**: `w:del` contains runs that are “tracked deletions”; take `w:t` inside for the deleted text.
- Final view (accept all): concatenate text from normal runs and from `w:ins`; ignore `w:del`.

### Comments

- In `word/comments.xml`: root `w:comments`, each comment is `w:comment` with attributes e.g. `w:id`, `w:author`, `w:date`, `w:initials`. Text is in child `w:p`/`w:r`/`w:t`.
- In `word/document.xml`: a comment is linked by:
  - `w:commentRangeStart w:id="…"` (start of range)
  - optional content (the range the comment refers to)
  - `w:commentRangeEnd w:id="…"`
  - `w:commentReference w:id="…"` (reference to the comment)
- Match `w:id` in document to `w:id` in comments to associate comment text with position.

## Writing (edit JSON → OOXML mapping)

- **insert** (or replace): At the corresponding block position, write `w:ins` containing the new text.
- **delete**: Wrap the original text at that position in `w:del` (requires script support).
- **comments**: Add a new `w:comment` in `word/comments.xml` and insert commentRangeStart/End and commentReference in the document.

### Adding revisions (tracked changes)

- Ensure tracking is on (e.g. in `word/settings.xml`: `w:trackRevisions` or equivalent).
- For new text: wrap the run(s) in `w:ins` with attributes e.g. `w:id`, `w:author`, `w:date`.
- For removed text: wrap the run(s) in `w:del` with the same kind of attributes.
- Use unique `w:id` values and consistent author/date so Word shows revisions correctly.

### Adding comments

1. In `word/comments.xml`: add a new `w:comment` with a new `w:id`, `w:author`, `w:date`, and body (`w:p`/`w:r`/`w:t`).
2. In `word/document.xml` at the desired position, insert in order:
   - `w:commentRangeStart w:id="<same id>"`
   - (optional) the range of content the comment refers to
   - `w:commentRangeEnd w:id="<same id>"`
   - `w:commentReference w:id="<same id>"`
3. If the comments part is new or changed, update `word/_rels/document.xml.rels` and `[Content_Types].xml` so the package is valid.

### Finalize (accept all, remove comments)

- **Accept all revisions**: Build a new body that contains only the final text (include content from `w:ins`, omit content from `w:del`), with no `w:ins` or `w:del` elements. Replace `w:body` in `word/document.xml` with this.
- **Remove all comments**: Delete every `w:commentRangeStart`, `w:commentRangeEnd`, and `w:commentReference` from `word/document.xml`. Remove or empty `word/comments.xml`, and remove its relationship and Content Type entry if the part is removed.

## Tools

- Python: `zipfile` + `lxml` (or `xml.etree`) to unzip, parse, and modify XML; then re-zip.
- Node: `jszip` + `fast-xml-parser` (or similar) to do the same. No language-specific OOXML limitation.


## [Inlined Source Files]

### LICENSE.txt

```text
docx-md skill
Copyright (C) 2026 yanweiliang
Version 1.0.1 · Released: 2026-02-23

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.

---

GNU GENERAL PUBLIC LICENSE
Version 3, 29 June 2007

Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
Everyone is permitted to copy and distribute verbatim copies
of this license document, but changing it is not allowed.

Preamble

The GNU General Public License is a free, copyleft license for
software and other kinds of works.

The licenses for most software and other practical works are designed
to take away your freedom to share and change the works. By contrast,
the GNU General Public License is intended to guarantee your freedom to
share and change all versions of a program--to make sure it remains free
software for all its users. We, the Free Software Foundation, use the
GNU General Public License for most of our software; it applies also to
any other work released this way by its authors. You can apply it to
your programs, too.

For the complete GNU GPL v3 terms and conditions, see:
https://www.gnu.org/licenses/gpl-3.0.html
```

### _meta.json

```json
{
  "owner": "yanweiliang323868-del",
  "slug": "docx-md",
  "displayName": "docx-md",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771855383332,
    "commit": "https://github.com/openclaw/skills/commit/7acb0722e0c3d398219f4e1576352dc9d811947f"
  },
  "history": []
}
```

### requirements.txt

```text
lxml>=4.9.0
docx-revisions>=0.1.3
```

### scripts/apply_edits_docx.py

```python
#!/usr/bin/env python3
"""
Apply structured edits to a .docx (revision function).
Input: docx path + standard edit JSON (array of edits).
Output: new .docx with proper OOXML tracked changes and inline diff comments.

Diff strategy (op="replace"):
  - Run difflib.SequenceMatcher on characters between original paragraph text
    and new text.
  - Emit inline runs:  plain w:r (equal) / w:del (delete) / w:ins (insert)
  - Minimal change: only touched segments get tracked-change markup.
  - basis → Word comment anchored to the paragraph.

Requires: pip install lxml
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
import zipfile
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

try:
    from lxml import etree
except ImportError:
    import xml.etree.ElementTree as etree  # type: ignore

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def _local(el) -> str:
    return el.tag.split("}")[-1] if "}" in str(el.tag) else el.tag


def _body_blocks(body_el) -> list[tuple[Any, str]]:
    blocks = []
    for child in body_el:
        tag = _local(child)
        if tag == "p":
            blocks.append((child, "p"))
        elif tag == "tbl":
            blocks.append((child, "tbl"))
    return blocks


def _next_revision_id(root_el) -> int:
    max_id = 0
    for el in root_el.iter():
        if _local(el) in ("ins", "del"):
            vid = el.get(_tag("id")) or el.get("id")
            if vid:
                try:
                    max_id = max(max_id, int(vid))
                except ValueError:
                    pass
    return max_id + 1


def _iso_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------------------
# Paragraph scanning
# ---------------------------------------------------------------------------

def _scan_paragraph(p_el) -> tuple[str, Any]:
    """
    Read paragraph without modifying it.
    Returns (full_plain_text, deepcopy_of_first_rPr_or_None).
    Handles plain runs, existing w:ins, w:del.
    """
    text_parts: list[str] = []
    rep_rPr = None

    for child in p_el:
        local = _local(child)
        if local in ("pPr", "commentRangeStart", "commentRangeEnd",
                     "bookmarkStart", "bookmarkEnd"):
            continue
        if local == "r":
            for sub in child:
                sl = _local(sub)
                if sl == "rPr" and rep_rPr is None:
                    rep_rPr = copy.deepcopy(sub)
                elif sl == "t":
                    text_parts.append(sub.text or "")
        elif local == "ins":
            for r in child:
                if _local(r) == "r":
                    for sub in r:
                        sl = _local(sub)
                        if sl == "rPr" and rep_rPr is None:
                            rep_rPr = copy.deepcopy(sub)
                        elif sl == "t":
                            text_parts.append(sub.text or "")
        elif local == "del":
            for r in child:
                if _local(r) == "r":
                    for sub in r:
                        sl = _local(sub)
                        if sl == "rPr" and rep_rPr is None:
                            rep_rPr = copy.deepcopy(sub)
                        elif sl == "delText":
                            text_parts.append(sub.text or "")

    return "".join(text_parts), rep_rPr


def _clear_paragraph_content(p_el):
    """Remove all children except pPr; return the pPr element (or None)."""
    pPr = None
    for child in p_el:
        if _local(child) == "pPr":
            pPr = child
    for child in list(p_el):
        p_el.remove(child)
    if pPr is not None:
        p_el.insert(0, pPr)
    return pPr


# ---------------------------------------------------------------------------
# Run builders (inline helpers)
# ---------------------------------------------------------------------------

def _make_plain_run(text: str, rPr) -> Any:
    r = etree.Element(_tag("r"))
    if rPr is not None:
        r.append(copy.deepcopy(rPr))
    t = etree.SubElement(r, _tag("t"))
    t.set(XML_SPACE, "preserve")
    t.text = text
    return r


def _make_del_run(text: str, rPr, rev_id: int, author: str, date: str) -> tuple[Any, int]:
    del_el = etree.Element(_tag("del"), attrib={
        _tag("id"): str(rev_id),
        _tag("author"): author,
        _tag("date"): date,
    })
    del_r = etree.SubElement(del_el, _tag("r"))
    if rPr is not None:
        del_r.append(copy.deepcopy(rPr))
    del_t = etree.SubElement(del_r, _tag("delText"))
    del_t.set(XML_SPACE, "preserve")
    del_t.text = text
    return del_el, rev_id + 1


def _make_ins_run(text: str, rPr, rev_id: int, author: str, date: str) -> tuple[Any, int]:
    ins_el = etree.Element(_tag("ins"), attrib={
        _tag("id"): str(rev_id),
        _tag("author"): author,
        _tag("date"): date,
    })
    ins_r = etree.SubElement(ins_el, _tag("r"))
    if rPr is not None:
        ins_r.append(copy.deepcopy(rPr))
    ins_t = etree.SubElement(ins_r, _tag("t"))
    ins_t.set(XML_SPACE, "preserve")
    ins_t.text = text
    return ins_el, rev_id + 1


def _get_paragraph_properties(p_el) -> Any:
    """Get pPr (paragraph properties) from a paragraph element, or None."""
    for child in p_el:
        if _local(child) == "pPr":
            return copy.deepcopy(child)
    return None


def _insert_paragraph_after(ref_p_el, content: str, author: str, date: str, rev_id: int,
                            comment_text: str, comments_root, comments_bytes,
                            next_cid: int) -> tuple[Any, Any, int, int]:
    """
    Insert a new paragraph after ref_p_el. New paragraph format matches ref (pPr, rPr).
    Entire content is wrapped in w:ins (tracked insertion).
    Returns (comments_root, comments_bytes, new_rev_id, new_next_cid).
    """
    _, rep_rPr = _scan_paragraph(ref_p_el)
    pPr = _get_paragraph_properties(ref_p_el)

    new_p = etree.Element(_tag("p"))
    if pPr is not None:
        new_p.append(pPr)

    ins_node, rev_id = _make_ins_run(content, rep_rPr, rev_id, author, date)
    new_p.append(ins_node)

    parent = ref_p_el.getparent()
    idx = list(parent).index(ref_p_el)
    parent.insert(idx + 1, new_p)

    if comment_text:
        comments_root, comments_bytes = _ensure_comments_root(comments_root, comments_bytes)
        _add_comment_to_paragraph(new_p, str(next_cid), author, date,
                                  comment_text, comments_root)
        next_cid += 1

    return comments_root, comments_bytes, rev_id, next_cid


# ---------------------------------------------------------------------------
# Core tracked-change functions
# ---------------------------------------------------------------------------

def _build_diff_runs(orig: str, new: str, rep_rPr, rev_id: int, author: str, date: str
                     ) -> tuple[list, int]:
    """
    Build run elements from diff(orig, new). Returns (list of elements, updated rev_id).
    """
    result = []
    matcher = SequenceMatcher(None, orig, new, autojunk=False)
    for opcode, i1, i2, j1, j2 in matcher.get_opcodes():
        if opcode == "equal":
            seg = orig[i1:i2]
            if seg:
                result.append(_make_plain_run(seg, rep_rPr))
        elif opcode == "delete":
            seg = orig[i1:i2]
            if seg:
                node, rev_id = _make_del_run(seg, rep_rPr, rev_id, author, date)
                result.append(node)
        elif opcode == "insert":
            seg = new[j1:j2]
            if seg:
                node, rev_id = _make_ins_run(seg, rep_rPr, rev_id, author, date)
                result.append(node)
        elif opcode == "replace":
            old_seg, new_seg = orig[i1:i2], new[j1:j2]
            if old_seg:
                node, rev_id = _make_del_run(old_seg, rep_rPr, rev_id, author, date)
                result.append(node)
            if new_seg:
                node, rev_id = _make_ins_run(new_seg, rep_rPr, rev_id, author, date)
                result.append(node)
    return result, rev_id


def _replace_paragraph_tracked(p_el, new_text: str | None, author: str, date: str, rev_id: int,
                               original_content: str | None = None) -> int:
    """
    Apply tracked changes using originalContent vs content (段内替换).

    Strategy:
      - Prefer diff(original_content, new_text) when original_content is provided and
        found in the paragraph → 段内替换 (segment replace).
      - Fallback: diff(docx_paragraph_text, new_text) when original_content is empty,
        not found, or not provided.

    Cases:
      new_text non-empty  →  inline diff with equal/del/ins
      new_text None/empty →  mark entire paragraph as w:del (delete-only)

    Preserves pPr and rPr. Returns updated rev_id.
    """
    orig_text, rep_rPr = _scan_paragraph(p_el)
    _clear_paragraph_content(p_el)

    if new_text:
        # ── 段内替换：优先用 original_content 与 content 做 diff ─────
        orig_for_diff = orig_text
        before, after = "", ""

        if original_content and original_content.strip():
            oc = original_content.strip()
            pos = orig_text.find(oc)
            if pos >= 0:
                before = orig_text[:pos]
                after = orig_text[pos + len(oc):]
                orig_for_diff = oc

        # diff(orig_for_diff, new_text) 生成 runs
        runs, rev_id = _build_diff_runs(
            orig_for_diff, new_text, rep_rPr, rev_id, author, date
        )
        # 插入 before + 段内 runs + after
        if before:
            p_el.append(_make_plain_run(before, rep_rPr))
        for r in runs:
            p_el.append(r)
        if after:
            p_el.append(_make_plain_run(after, rep_rPr))

    else:
        # ── Delete-only mode ───────────────────────────────────────────────
        if orig_text:
            node, rev_id = _make_del_run(orig_text, rep_rPr, rev_id, author, date)
            p_el.append(node)

    return rev_id


def _flatten_paragraph_content(p_el) -> list:
    """Accept ins, drop del, skip comment nodes — for accept_revision."""
    parts = []

    def walk(e):
        tag = _local(e)
        if tag in ("commentRangeStart", "commentRangeEnd", "commentReference"):
            return
        if tag == "ins":
            parts.append(("text", "".join(e.itertext()).strip()))
            return
        if tag == "del":
            return
        if tag == "t":
            if (e.text or "").strip():
                parts.append(("text", (e.text or "").strip()))
            return
        for c in e:
            walk(c)

    for c in p_el:
        walk(c)
    return parts


def _accept_revision_paragraph(p_el) -> None:
    parts = _flatten_paragraph_content(p_el)
    final_text = "".join(t for _, t in parts)
    pPr = None
    for child in list(p_el):
        if _local(child) == "pPr":
            pPr = child
        p_el.remove(child)
    if pPr is not None:
        p_el.insert(0, pPr)
    if final_text:
        r = etree.SubElement(p_el, _tag("r"))
        t = etree.SubElement(r, _tag("t"))
        t.text = final_text


# ---------------------------------------------------------------------------
# Comments
# ---------------------------------------------------------------------------

def _max_comment_id(comments_root) -> int:
    m = 0
    for c in comments_root.findall(f".//{{{W_NS}}}comment"):
        vid = c.get(_tag("id")) or c.get("id")
        if vid:
            try:
                m = max(m, int(vid))
            except ValueError:
                pass
    return m


def _add_comment_to_paragraph(p_el, comment_id: str, comment_author: str,
                               comment_date: str, comment_text: str, comments_root) -> None:
    """Anchor a Word comment to the whole paragraph."""
    comm = etree.SubElement(comments_root, _tag("comment"), attrib={
        _tag("id"): comment_id,
        _tag("author"): comment_author,
        _tag("date"): comment_date,
    })
    cp = etree.SubElement(comm, _tag("p"))
    cr = etree.SubElement(cp, _tag("r"))
    ct = etree.SubElement(cr, _tag("t"))
    ct.set(XML_SPACE, "preserve")
    ct.text = comment_text or ""

    start_anchor = etree.Element(_tag("commentRangeStart"), attrib={_tag("id"): comment_id})
    end_anchor = etree.Element(_tag("commentRangeEnd"), attrib={_tag("id"): comment_id})
    ref_r = etree.Element(_tag("r"))
    etree.SubElement(ref_r, _tag("commentReference"), attrib={_tag("id"): comment_id})

    p_el.insert(0, start_anchor)
    p_el.append(end_anchor)
    p_el.append(ref_r)


def _ensure_comments_root(comments_root, comments_bytes):
    if comments_root is None:
        comments_root = etree.Element(f"{{{W_NS}}}comments", nsmap={"w": W_NS})
        comments_bytes = None
    return comments_root, comments_bytes


# ---------------------------------------------------------------------------
# Main apply function
# ---------------------------------------------------------------------------

def apply_edits_docx(docx_path: Path, edits: list[dict[str, Any]],
                     out_path: Path, author: str = "Review",
                     date: str | None = None) -> None:
    date = date or _iso_now()
    docx_path = Path(docx_path)
    out_path = Path(out_path)

    with zipfile.ZipFile(docx_path, "r") as z_in:
        doc_bytes = z_in.read("word/document.xml")
        try:
            comments_bytes = z_in.read("word/comments.xml")
            comments_root = etree.fromstring(comments_bytes)
        except KeyError:
            comments_root = None
            comments_bytes = None

    doc_root = etree.fromstring(doc_bytes)
    body = doc_root.find(f".//{{{W_NS}}}body")
    if body is None:
        raise ValueError("No w:body in document.xml")

    blocks = _body_blocks(body)
    rev_id = _next_revision_id(doc_root)
    next_cid = _max_comment_id(comments_root) + 1 if comments_root is not None else 0

    regular_edits = [e for e in edits if e.get("op") != "insert_paragraph_after"]
    insert_edits = [e for e in edits if e.get("op") == "insert_paragraph_after"]

    for edit in regular_edits:
        op = edit.get("op")
        block_index = edit.get("blockIndex", -1)
        if block_index < 0 or block_index >= len(blocks):
            continue
        el, kind = blocks[block_index]
        if kind != "p":
            continue

        edit_author = edit.get("author", author)
        edit_date = edit.get("date", date)
        comment_text = edit.get("comment_text", "")

        if op == "replace":
            rev_id = _replace_paragraph_tracked(
                el, edit.get("text") or "", edit_author, edit_date, rev_id,
                original_content=edit.get("original_content") or edit.get("originalContent"),
            )
            if comment_text:
                comments_root, comments_bytes = _ensure_comments_root(comments_root, comments_bytes)
                _add_comment_to_paragraph(el, str(next_cid), edit_author, edit_date,
                                          comment_text, comments_root)
                next_cid += 1

        elif op == "delete":
            rev_id = _replace_paragraph_tracked(
                el, None, edit_author, edit_date, rev_id
            )
            if comment_text:
                comments_root, comments_bytes = _ensure_comments_root(comments_root, comments_bytes)
                _add_comment_to_paragraph(el, str(next_cid), edit_author, edit_date,
                                          comment_text, comments_root)
                next_cid += 1

        elif op in ("add_comment", "comment"):
            text = comment_text or edit.get("text", "")
            if text:
                comments_root, comments_bytes = _ensure_comments_root(comments_root, comments_bytes)
                _add_comment_to_paragraph(el, str(next_cid), edit_author, edit_date,
                                          text, comments_root)
                next_cid += 1

        elif op == "accept_revision":
            _accept_revision_paragraph(el)

    for edit in insert_edits:
        block_index = edit.get("blockIndex", -1)
        if block_index < 0 or block_index >= len(blocks):
            continue
        el, kind = blocks[block_index]
        if kind != "p":
            continue
        edit_author = edit.get("author", author)
        edit_date = edit.get("date", date)
        comment_text = edit.get("comment_text", "")
        comments_root, comments_bytes, rev_id, next_cid = _insert_paragraph_after(
            el, edit.get("text") or "", edit_author, edit_date, rev_id,
            comment_text, comments_root, comments_bytes, next_cid
        )

    # Serialize
    doc_xml = etree.tostring(doc_root, encoding="utf-8", xml_declaration=True, standalone=True)
    comments_xml = (
        etree.tostring(comments_root, encoding="utf-8", xml_declaration=True, standalone=True)
        if comments_root is not None else None
    )

    orig_names = set(zipfile.ZipFile(docx_path, "r").namelist())

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z_out:
        with zipfile.ZipFile(docx_path, "r") as z_in:
            for name in z_in.namelist():
                if name == "word/document.xml":
                    z_out.writestr(name, doc_xml)
                elif name == "word/comments.xml":
                    z_out.writestr(name, comments_xml if comments_xml is not None else z_in.read(name))
                elif name == "word/_rels/document.xml.rels" and comments_bytes is None and comments_xml is not None:
                    rels = z_in.read(name).decode("utf-8")
                    if "comments.xml" not in rels:
                        rels = rels.replace(
                            "</Relationships>",
                            '\r\n  <Relationship Id="rIdComments"'
                            ' Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/comments"'
                            ' Target="comments.xml"/></Relationships>',
                        )
                    z_out.writestr(name, rels)
                elif name == "[Content_Types].xml" and comments_bytes is None and comments_xml is not None:
                    ct = z_in.read(name).decode("utf-8")
                    if "comments" not in ct.lower():
                        ct = ct.replace(
                            "</Types>",
                            '  <Override PartName="/word/comments.xml"'
                            ' ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml"/>\n</Types>',
                        )
                    z_out.writestr(name, ct)
                else:
                    z_out.writestr(name, z_in.read(name))

    if comments_xml is not None and "word/comments.xml" not in orig_names:
        with zipfile.ZipFile(out_path, "a", zipfile.ZIP_DEFLATED) as z_out:
            z_out.writestr("word/comments.xml", comments_xml)


# ---------------------------------------------------------------------------
# Edit normalizer
# ---------------------------------------------------------------------------

def _normalize_edits(raw: Any) -> list[dict[str, Any]]:
    """
    Parse edits.json (4-field format) into internal op-list.

    AI only outputs: blockIndex, originalContent, content, basis.
    Script infers op from fields (no op field required):

    Field semantics:
      blockIndex       — paragraph index (required)
      originalContent  — original text for diff / delete / reference
      content          — new text; empty = delete or pure annotation
      basis            — reason / legal basis → Word comment

    Op inference:
      content non-empty, originalContent non-empty → replace  (diff 段内替换)
      content non-empty, originalContent empty     → insert_paragraph_after (在 block 后新增段落)
      content empty, originalContent non-empty     → delete   (w:del + comment)
      content empty, originalContent empty         → add_comment (pure annotation)
    """
    if isinstance(raw, dict) and "modifications" in raw:
        items = raw["modifications"]
    elif isinstance(raw, list):
        items = raw
    else:
        return []

    result = []
    for item in items:
        if not isinstance(item, dict):
            continue

        block_index = item.get("blockIndex")
        if block_index is None or not isinstance(block_index, int) or block_index < 0:
            continue

        content = (item.get("content") or "").strip()
        original = (item.get("originalContent") or "").strip()
        basis = (item.get("basis") or "").strip()

        if content:
            if original:
                result.append({
                    "op": "replace",
                    "blockIndex": block_index,
                    "text": content,
                    "original_content": original,
                    "comment_text": basis,
                })
            else:
                result.append({
                    "op": "insert_paragraph_after",
                    "blockIndex": block_index,
                    "text": content,
                    "comment_text": basis,
                })
        elif original:
            # content="" but originalContent present → delete
            result.append({
                "op": "delete",
                "blockIndex": block_index,
                "comment_text": basis,
            })
        elif basis:
            # both empty → pure annotation
            result.append({
                "op": "add_comment",
                "blockIndex": block_index,
                "comment_text": basis,
            })

    return result


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(
        description="Apply contract-review edits with inline diff tracked changes and comments"
    )
    ap.add_argument("docx", help="Input .docx path")
    ap.add_argument("edits", help="JSON file with modifications array, or - for stdin")
    ap.add_argument("-o", "--output", required=True, help="Output .docx path")
    ap.add_argument("--author", default="Review", help="Author name for revisions/comments")
    args = ap.parse_args()

    raw = json.load(sys.stdin) if args.edits == "-" else json.loads(Path(args.edits).read_text(encoding="utf-8"))
    edits = _normalize_edits(raw)
    apply_edits_docx(Path(args.docx), edits, Path(args.output), author=args.author)
    print(f"Written {args.output}")


if __name__ == "__main__":
    main()
```

### scripts/finalize_docx.py

```python
#!/usr/bin/env python3
"""
Finalize .docx: accept all revisions, then remove all comments.
Step 1 — accept revisions: use docx-revisions (python-docx) to avoid XML re-serialization issues.
Step 2 — remove comments: use regex on raw document.xml bytes, no XML parse/serialize.
Requires: pip install docx-revisions
"""
from __future__ import annotations

import argparse
import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from io import BytesIO

from docx_revisions import RevisionDocument

# Regex patterns for comment markup only (operate on UTF-8 string)
_RE_COMMENT = re.compile(
    r"<w:(?:commentRangeStart|commentRangeEnd|commentReference)\b[^>]*/>"
)


_RE_RELS_COMMENT = re.compile(r'<Relationship\b[^>]*comments[^>]*/>', re.IGNORECASE)
_RE_CT_COMMENT = re.compile(r'<Override\b[^>]*/word/comments[^>]*/>', re.IGNORECASE)


def _remove_comments_raw(zip_bytes: bytes) -> bytes:
    """Remove comment markup from document.xml using regex; no XML parse."""
    out = BytesIO()
    with zipfile.ZipFile(BytesIO(zip_bytes), "r") as z_in:
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z_out:
            for info in z_in.infolist():
                name = info.filename
                if name == "word/comments.xml":
                    continue
                if name == "word/document.xml":
                    text = z_in.read(name).decode("utf-8")
                    text = _RE_COMMENT.sub("", text)
                    z_out.writestr(info, text.encode("utf-8"))
                elif name == "word/_rels/document.xml.rels":
                    text = z_in.read(name).decode("utf-8")
                    text = _RE_RELS_COMMENT.sub("", text)
                    z_out.writestr(info, text.encode("utf-8"))
                elif name == "[Content_Types].xml":
                    text = z_in.read(name).decode("utf-8")
                    text = _RE_CT_COMMENT.sub("", text)
                    z_out.writestr(info, text.encode("utf-8"))
                else:
                    z_out.writestr(info, z_in.read(name))
    return out.getvalue()


def finalize_docx(src_path: Path, out_path: Path) -> None:
    src_path = Path(src_path)
    out_path = Path(out_path)

    # Step 1: accept all revisions via docx-revisions (preserves encoding)
    with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as tmp:
        tmp_path = Path(tmp.name)
    try:
        rdoc = RevisionDocument(str(src_path))
        rdoc.accept_all()
        rdoc.document.save(str(tmp_path))

        # Step 2: remove comment markup via regex on raw bytes
        cleaned = _remove_comments_raw(tmp_path.read_bytes())
        out_path.write_bytes(cleaned)
    finally:
        tmp_path.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser(description="Finalize docx: accept all revisions, remove all comments")
    ap.add_argument("docx", help="Input .docx path")
    ap.add_argument("-o", "--output", required=True, help="Output .docx path")
    args = ap.parse_args()
    finalize_docx(args.docx, args.output)
    print(f"Written {args.output}")


if __name__ == "__main__":
    main()
```

### scripts/read_docx.py

```python
#!/usr/bin/env python3
"""
Read .docx and output structured content for AI consumption.
Supports JSON (full structure) and Markdown (compact, token-efficient).
Body only (no headers/footers). Requires: pip install lxml
"""
from __future__ import annotations

import argparse
import json
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Any

try:
    from lxml import etree
except ImportError:
    import xml.etree.ElementTree as etree

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _tag(name: str) -> str:
    return f"{{{W_NS}}}{name}"


def _local(el) -> str:
    return el.tag.split("}")[-1] if "}" in str(el.tag) else el.tag


def _text(el) -> str:
    if el is None:
        return ""
    return "".join(el.itertext()) if hasattr(el, "itertext") else (el.text or "") + "".join((e.tail or "") for e in el.iter())


def _attr(el, name: str, default: str = "") -> str:
    if el is None:
        return default
    for k, v in (el.attrib if hasattr(el, "attrib") else {}).items():
        if k.endswith("}" + name) or k == name:
            return v or default
    return default


def _is_heading(p_el) -> tuple[bool, int]:
    pPr = p_el.find(_tag("pPr"))
    if pPr is None:
        return False, 0
    outline = pPr.find(_tag("outlineLvl"))
    if outline is not None:
        val = _attr(outline, "val", "0")
        try:
            level = int(val) + 1
            if 1 <= level <= 9:
                return True, level
        except ValueError:
            pass
    style = pPr.find(_tag("pStyle"))
    if style is None:
        return False, 0
    val = _attr(style, "val", "")
    if val in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
        return True, int(val)
    if "eading" in val or "Title" in val:
        level = 1
        if "2" in val:
            level = 2
        elif "3" in val:
            level = 3
        return True, level
    return False, 0


def _block_segments(
    el: "etree._Element",
    row_index: int | None = None,
    cell_index: int | None = None,
) -> list[dict[str, Any]]:
    segments: list[dict[str, Any]] = []
    cell_pos = row_index is not None and cell_index is not None

    def add(s: dict[str, Any]) -> None:
        if cell_pos:
            s = {**s, "rowIndex": row_index, "cellIndex": cell_index}
        segments.append(s)

    def walk(e):
        tag = _local(e)
        if tag == "commentRangeStart":
            cid = _attr(e, "id")
            if cid:
                add({"type": "comment", "id": cid})
            return
        if tag == "ins":
            t = _text(e).strip()
            if t:
                add({"type": "insert", "text": t, "author": _attr(e, "author"), "date": _attr(e, "date")})
            return
        if tag == "del":
            t = _text(e).strip()
            if t:
                add({"type": "delete", "text": t, "author": _attr(e, "author"), "date": _attr(e, "date")})
            return
        if tag == "t":
            if (e.text or "").strip():
                add({"type": "text", "value": (e.text or "").strip()})
            if (e.tail or "").strip():
                add({"type": "text", "value": (e.tail or "").strip()})
            return
        for c in e:
            walk(c)
        if getattr(e, "tail", None) and (e.tail or "").strip():
            add({"type": "text", "value": (e.tail or "").strip()})

    walk(el)
    return segments


def _parse_date(s: str | None) -> datetime | None:
    if not s or not s.strip():
        return None
    s = s.strip().replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(s)
    except (ValueError, TypeError):
        return None


def _same_author_and_near_time(
    author1: str | None, date1: str | None,
    author2: str | None, date2: str | None,
    max_seconds: int = 60,
) -> bool:
    if author1 != author2:
        return False
    if date1 == date2:
        return True
    t1, t2 = _parse_date(date1), _parse_date(date2)
    if t1 is None or t2 is None:
        return date1 == date2
    return abs((t1 - t2).total_seconds()) <= max_seconds


def _merge_segments(segments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if not segments:
        return []
    result: list[dict[str, Any]] = []
    for s in segments:
        if not result:
            result.append(dict(s))
            continue
        prev = result[-1]
        if prev.get("type") != s.get("type"):
            result.append(dict(s))
            continue
        if prev.get("rowIndex") != s.get("rowIndex") or prev.get("cellIndex") != s.get("cellIndex"):
            result.append(dict(s))
            continue
        t = prev["type"]
        if t == "text":
            prev["value"] = prev.get("value", "") + s.get("value", "")
        elif t == "insert":
            if _same_author_and_near_time(prev.get("author"), prev.get("date"), s.get("author"), s.get("date")):
                prev["text"] = prev.get("text", "") + s.get("text", "")
            else:
                result.append(dict(s))
        elif t == "delete":
            if _same_author_and_near_time(prev.get("author"), prev.get("date"), s.get("author"), s.get("date")):
                prev["text"] = prev.get("text", "") + s.get("text", "")
            else:
                result.append(dict(s))
    return result


def _paragraph_block(p_el) -> dict[str, Any]:
    is_h, level = _is_heading(p_el)
    segments = _merge_segments(_block_segments(p_el))
    block_type = f"title{level}" if (is_h and 1 <= level <= 9) else "paragraph"
    out: dict[str, Any] = {"type": block_type, "segments": segments}
    if is_h:
        out["level"] = level
    return out


def _table_block(tbl_el) -> dict[str, Any]:
    segments: list[dict[str, Any]] = []
    for row_idx, tr in enumerate(tbl_el.findall(_tag("tr"))):
        for cell_idx, tc in enumerate(tr.findall(_tag("tc"))):
            segments.extend(_block_segments(tc, row_index=row_idx, cell_index=cell_idx))
    return {"type": "table", "segments": _merge_segments(segments)}


def _parse_comments(zipf: zipfile.ZipFile) -> list[dict[str, Any]]:
    try:
        data = zipf.read("word/comments.xml")
    except KeyError:
        return []
    root = etree.fromstring(data)
    out = []
    for c in root.findall(f".//{{{W_NS}}}comment"):
        out.append({
            "id": _attr(c, "id"),
            "author": _attr(c, "author"),
            "date": _attr(c, "date"),
            "text": _text(c).strip(),
        })
    return out


def read_docx(path: str | Path) -> dict[str, Any]:
    """Read docx and return standard structure: { body, comments, path }. Body blocks have type, segments, blockIndex."""
    path = Path(path)
    if not path.exists():
        return {"error": f"File not found: {path}"}
    try:
        with zipfile.ZipFile(path, "r") as z:
            doc = z.read("word/document.xml")
            comments = _parse_comments(z)
    except Exception as e:
        return {"error": str(e)}

    root = etree.fromstring(doc)
    body = root.find(f".//{{{W_NS}}}body")
    if body is None:
        return {"body": [], "comments": comments, "path": str(path.resolve())}

    blocks: list[dict[str, Any]] = []
    for child in body:
        tag = _local(child)
        if tag == "p":
            blocks.append(_paragraph_block(child))
        elif tag == "tbl":
            blocks.append(_table_block(child))

    for i, b in enumerate(blocks):
        b["blockIndex"] = i

    return {"body": blocks, "comments": comments, "path": str(path.resolve())}


def _segments_to_md_text(segments: list[dict[str, Any]], comments_by_id: dict[str, str]) -> str:
    """Render segments to compact inline text with {+ins+} {-del-} [comment:text] markers."""
    parts: list[str] = []
    for s in segments:
        t = s.get("type")
        if t == "text":
            parts.append(s.get("value", ""))
        elif t == "insert":
            parts.append("{+" + s.get("text", "") + "+}")
        elif t == "delete":
            parts.append("{-" + s.get("text", "") + "-}")
        elif t == "comment":
            cid = s.get("id", "")
            txt = comments_by_id.get(cid, "")
            parts.append("[comment:" + (txt or cid) + "]")
    return "".join(parts)


def _blocks_to_md(data: dict[str, Any]) -> str:
    """Convert body + comments to compact Markdown with blockIndex markers. Saves tokens vs JSON."""
    body = data.get("body", [])
    comments = data.get("comments", [])
    comments_by_id = {str(c.get("id", "")): c.get("text", "") for c in comments}

    lines: list[str] = []
    for b in body:
        idx = b.get("blockIndex", 0)
        block_type = b.get("type", "paragraph")
        segments = b.get("segments", [])

        prefix = f"<!-- b:{idx} -->"
        if block_type.startswith("title"):
            level = b.get("level", 1)
            hashes = "#" * min(level, 6)
            text = _segments_to_md_text(segments, comments_by_id).strip()
            lines.append(f"{prefix}{hashes} {text}")
        elif block_type == "table":
            cells: dict[tuple[int, int], list[dict]] = {}
            for s in segments:
                ri = s.get("rowIndex", 0)
                ci = s.get("cellIndex", 0)
                key = (ri, ci)
                if key not in cells:
                    cells[key] = []
                cells[key].append(s)
            if cells:
                max_row = max(k[0] for k in cells)
                max_col = max(k[1] for k in cells)
                for r in range(max_row + 1):
                    row_cells = [
                        _segments_to_md_text(cells.get((r, c), []), comments_by_id).strip()
                        for c in range(max_col + 1)
                    ]
                    lines.append(f"{prefix}| " + " | ".join(row_cells) + " |")
        else:
            text = _segments_to_md_text(segments, comments_by_id)
            lines.append(f"{prefix}{text}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Read docx and output JSON or compact Markdown (default: md for token efficiency)"
    )
    ap.add_argument("docx", help="Path to .docx")
    ap.add_argument("-o", "--output", help="Output path (default: stdout)")
    ap.add_argument(
        "-f", "--format",
        choices=["json", "md"],
        default="md",
        help="Output format: md (compact, token-efficient) or json (full structure). Default: md",
    )
    args = ap.parse_args()
    out = read_docx(args.docx)
    if "error" in out:
        print(json.dumps(out, ensure_ascii=False), file=__import__("sys").stderr)
        __import__("sys").exit(1)

    if args.format == "json":
        s = json.dumps(out, ensure_ascii=False, indent=2)
    else:
        s = _blocks_to_md(out)

    if args.output:
        Path(args.output).write_text(s, encoding="utf-8")
    else:
        print(s)


if __name__ == "__main__":
    main()
```

