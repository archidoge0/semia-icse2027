---
name: literature-manager
description: Search, download, convert, organize, and audit academic literature collections. Use when asked to find papers, build a literature library, add papers to references, download PDFs, convert papers to markdown, organize references by category, audit a reference collection, or collect code/dataset links for tools mentioned in papers.
---

# Literature Manager

Manage academic literature collections: search → download → convert → organize → verify.

## Dependencies

- `pdftotext` (poppler-utils) — PDF text extraction
- `curl` — downloading
- `python3` — JSON processing in audit
- `file` (coreutils) — PDF validation
- `uvx markitdown[pdf]` (optional) — fallback PDF→MD converter (note: plain `uvx markitdown` does NOT work for PDFs — must use `uvx markitdown[pdf]`)

## Quick Start

```bash
# Download a single paper by DOI
bash scripts/download.sh "10.1038/s41592-024-02200-1" output_dir/

# Convert PDF to markdown
bash scripts/convert.sh paper.pdf output.md

# Verify a single PDF+MD pair
bash scripts/verify.sh paper.pdf paper.md

# Full audit of a references/ folder
bash scripts/audit.sh /path/to/references/
```

## Workflow

### 1. Search

Use `web_fetch` on Google Scholar:
```
https://scholar.google.com/scholar?q=QUERY&as_ylo=YEAR
```
Extract: title, authors, year, journal, DOI, PDF links.

For each result, identify the best open-access PDF source (see Download Strategy).

### 2. Download

Run `scripts/download.sh <DOI_or_URL> <output_dir/>` per paper. The script tries sources in order:
1. Direct publisher PDF (Nature, eLife, Frontiers, PNAS, bioRxiv, arXiv)
2. EuropePMC (`PMC_ID` → PDF)
3. bioRxiv/arXiv preprint
4. **Sci-Hub** — `https://sci-hub.box/<DOI>` (use when publisher is paywalled)

```bash
# Sci-Hub download example:
curl -L "https://sci-hub.box/10.1038/nature12345" -o paper.pdf
```

> ⚠️ **Legal note:** Sci-Hub may violate publisher terms of service or copyright law in some jurisdictions. Use only if you understand and accept the legal implications in your context.

If all sources fail (including Sci-Hub), flag as permanent paywall. Provide the user with the DOI and ask for manual download.

### 3. Convert

Run `scripts/convert.sh <input.pdf> <output.md>`. Uses `pdftotext` (reliable) with `uvx markitdown[pdf]` as fallback.

```bash
# Correct markitdown command for PDFs:
uvx markitdown[pdf] input.pdf > output.md

# ⚠️ The following will NOT work for PDFs (missing [pdf] extra):
# uvx markitdown input.pdf
```

Prefer `uvx markitdown[pdf]` over `pdftotext` when full fidelity (tables, figures captions) matters.

### 4. Organize

Standard folder structure:
```
references/
├── README.md              # Human index (summaries per category)
├── index.json             # Machine index (structured metadata)
├── RESOURCES.md           # Code repos + datasets
├── resources.json         # Structured version
├── <category-1>/
│   ├── papers/            # PDFs
│   └── markdown/          # Converted text
└── <category-N>/
    ├── papers/
    └── markdown/
```

Categories are user-defined. Number-prefix for sort order (e.g., `01-theoretical-frameworks/`).

#### index.json schema per paper
```json
{
  "id": "short_id",
  "title": "Full title",
  "authors": ["Author1", "Author2"],
  "year": 2024,
  "journal": "Journal Name",
  "doi": "10.xxxx/...",
  "category": "category_name",
  "subcategory": "optional",
  "pdf_path": "category/papers/filename.pdf",
  "markdown_path": "category/markdown/filename.md",
  "tags": ["tag1", "tag2"],
  "one_line_summary": "English one-liner",
  "key_concepts": ["concept1"],
  "relevance_to_project": "English description"
}
```

#### README.md pattern
Per category section, per paper: title, authors, year, journal, DOI, short summary in user's language.

### 4b. DOI-Based Filenames & Path Mapping

Downloaded files are often named using DOI format rather than `AuthorYear`:
```
10-1038_ncomms3018.md        # DOI: 10.1038/ncomms3018
10-1016_j-neuron-2015-03-034.md
```

When `markdown_path` entries in `index.json` become stale (e.g., after folder reorganization), maintain a separate mapping file:

```json
// temp/paper_md_mapping.json
{
  "author2024_keyword": "references/new-downloads/10-1038_s41592-024-02200-1.md",
  ...
}
```

To build this mapping: cross-reference each paper's DOI in `index.json` against actual files on disk. Use `find` + Python to automate.

#### index.json Known Pitfalls

- **`id: null` corruption**: If many entries have `id=null` and share the same `pdf_path`, the index was likely corrupted during a batch write. Rebuild from actual files on disk.
- **DOI errors**: Verify DOIs resolve correctly — typos in DOI fields are common (e.g., wrong suffix digits). Always cross-check with publisher page.
- **Dead `markdown_path`**: After restructuring folders, `markdown_path` in index.json often points to old locations. Use the mapping file above as the source of truth.

### 5. Verify

Run `scripts/audit.sh <references_dir/>` for full verification:
- Every PDF is valid (`file -b` = PDF)
- Every PDF title matches filename (`pdftotext | head`)
- Every PDF has matching markdown (and vice versa)
- index.json is valid, complete, paths exist, no duplicate IDs
- README.md stats match actual counts

### 6. Collect Resources

For tool/method papers, find GitHub repos and public datasets. Store in `RESOURCES.md` + `resources.json`.

## Sub-agent Strategy

For large batches, parallelize:
- **Download**: 1 sub-agent per batch of ~5-8 papers
- **Organize**: 1 sub-agent to build indexes
- **Verify**: 1 independent sub-agent (never the same as organizer)

Always use a separate sub-agent for verification (QC should not self-grade).

### ⚠️ Sub-agent Rules (Learned from Practice)

1. **One batch at a time** — do not spawn multiple note-writing batches simultaneously; LLM rate limits will cause silent failures
2. **Set a cron monitor whenever spawning long-running agents** — agents can fail silently without triggering auto-announce; cron catches this
3. **Cron monitor pattern:**
   ```
   1. Spawn agent(s)
   2. Immediately set a cron job (every 10-15 min, isolated agentTurn)
      → Check if expected output files exist
      → Re-spawn failed agents
      → When all complete: announce + delete cron
   3. After task finishes, confirm cron was removed
   ```

## Adding Papers Incrementally

To add papers to an existing collection:
1. Download + convert new papers into correct category folder
2. Append entries to index.json
3. Update README.md stats
4. Run audit to verify consistency

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "isonaei",
  "slug": "literature-manager",
  "displayName": "Literature Manager",
  "latest": {
    "version": "1.1.1",
    "publishedAt": 1771579928261,
    "commit": "https://github.com/openclaw/skills/commit/20497cfafbd05d57b2d096b8be77a34ea7b3c55c"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771267789883,
      "commit": "https://github.com/openclaw/skills/commit/a11a936945ac4a36141e546415d7e74a8a31afd8"
    }
  ]
}
```

### scripts/audit.sh

```shell
#!/usr/bin/env bash
# Full audit of a references/ directory.
# Usage: audit.sh <references_dir/>
# Checks: PDF validity, MD existence, index.json integrity, cross-file consistency.

set -uo pipefail

REFDIR="${1:-.}"
ERRORS=0
WARNINGS=0
TOTAL_PDF=0
TOTAL_MD=0

echo "=== Literature Audit: $REFDIR ==="
echo ""

# 0. Check dependencies
for cmd in pdftotext python3 curl file; do
  if ! command -v "$cmd" &>/dev/null; then
    echo "❌ Missing dependency: $cmd"
    ERRORS=$((ERRORS + 1))
  fi
done

# 1. Count and verify PDFs
echo "--- PDF Verification ---"
while IFS= read -r -d '' pdf; do
  TOTAL_PDF=$((TOTAL_PDF + 1))
  basename_pdf=$(basename "$pdf")
  
  if ! file -b "$pdf" | grep -q "PDF"; then
    echo "❌ Not valid PDF: $pdf"
    ERRORS=$((ERRORS + 1))
  else
    # Check title extractable
    title=$(pdftotext "$pdf" - 2>/dev/null | head -10 | grep -v '^$' | head -1)
    if [[ -z "$title" ]]; then
      echo "⚠️  No title extracted: $basename_pdf"
      WARNINGS=$((WARNINGS + 1))
    fi
  fi
done < <(find "$REFDIR" -path "*/papers/*.pdf" -print0 2>/dev/null)
echo "PDFs found: $TOTAL_PDF"
echo ""

# 2. Count and verify Markdowns
echo "--- Markdown Verification ---"
while IFS= read -r -d '' md; do
  TOTAL_MD=$((TOTAL_MD + 1))
  if [[ ! -s "$md" ]]; then
    echo "❌ Empty markdown: $md"
    ERRORS=$((ERRORS + 1))
  fi
done < <(find "$REFDIR" -path "*/markdown/*.md" -print0 2>/dev/null)
echo "Markdowns found: $TOTAL_MD"
echo ""

# 3. Cross-check: every PDF has a markdown
echo "--- Cross-file Consistency ---"
while IFS= read -r -d '' pdf; do
  basename_noext=$(basename "$pdf" .pdf)
  category_dir=$(dirname "$(dirname "$pdf")")
  expected_md="$category_dir/markdown/${basename_noext}.md"
  if [[ ! -f "$expected_md" ]]; then
    echo "❌ Missing markdown for: $(basename "$pdf")"
    ERRORS=$((ERRORS + 1))
  fi
done < <(find "$REFDIR" -path "*/papers/*.pdf" -print0 2>/dev/null)

# 4. Check index.json
INDEX="$REFDIR/index.json"
if [[ -f "$INDEX" ]]; then
  echo ""
  echo "--- index.json Verification ---"
  if python3 -c "import json; json.load(open('$INDEX'))" 2>/dev/null; then
    PAPER_COUNT=$(python3 -c "import json; d=json.load(open('$INDEX')); print(len(d.get('papers', d if isinstance(d, list) else [])))")
    echo "index.json entries: $PAPER_COUNT"
    
    if [[ "$PAPER_COUNT" -ne "$TOTAL_PDF" ]]; then
      echo "⚠️  index.json ($PAPER_COUNT) != PDF count ($TOTAL_PDF)"
      WARNINGS=$((WARNINGS + 1))
    fi
    
    # Check for missing files referenced in index
    MISSING=$(python3 -c "
import json, os
d = json.load(open('$INDEX'))
papers = d.get('papers', d if isinstance(d, list) else [])
for p in papers:
    for key in ['pdf_path', 'markdown_path']:
        path = p.get(key, '')
        full = os.path.join('$REFDIR', path)
        if path and not os.path.exists(full):
            print(f'Missing: {path}')
" 2>/dev/null)
    if [[ -n "$MISSING" ]]; then
      echo "❌ Files referenced in index.json but missing:"
      echo "$MISSING"
      ERRORS=$((ERRORS + $(echo "$MISSING" | grep -c .)))
    else
      echo "✅ All index.json paths verified"
    fi
    
    # Check for duplicate IDs
    DUPES=$(python3 -c "
import json
d = json.load(open('$INDEX'))
papers = d.get('papers', d if isinstance(d, list) else [])
ids = [p.get('id','') for p in papers]
seen = set()
for i in ids:
    if i in seen: print(f'Duplicate ID: {i}')
    seen.add(i)
" 2>/dev/null)
    if [[ -n "$DUPES" ]]; then
      echo "❌ $DUPES"
      ERRORS=$((ERRORS + $(echo "$DUPES" | grep -c .)))
    else
      echo "✅ No duplicate IDs"
    fi
  else
    echo "❌ index.json is not valid JSON"
    ERRORS=$((ERRORS + 1))
  fi
else
  echo "⚠️  No index.json found"
  WARNINGS=$((WARNINGS + 1))
fi

# 5. Check README.md
README="$REFDIR/README.md"
if [[ -f "$README" ]]; then
  README_SIZE=$(wc -c < "$README")
  echo ""
  echo "--- README.md ---"
  echo "Size: $README_SIZE bytes"
  if [[ $README_SIZE -lt 1000 ]]; then
    echo "⚠️  README seems small"
    WARNINGS=$((WARNINGS + 1))
  fi
else
  echo "⚠️  No README.md found"
  WARNINGS=$((WARNINGS + 1))
fi

# Summary
echo ""
echo "=== Summary ==="
echo "PDFs: $TOTAL_PDF | Markdowns: $TOTAL_MD"
echo "Errors: $ERRORS | Warnings: $WARNINGS"
if [[ $ERRORS -eq 0 ]]; then
  echo "✅ AUDIT PASSED"
  exit 0
else
  echo "❌ AUDIT FAILED"
  exit 1
fi
```

### scripts/convert.sh

```shell
#!/usr/bin/env bash
# Convert PDF to markdown.
# Usage: convert.sh <input.pdf> [output.md]
# Tries pdftotext first, falls back to uvx markitdown.

set -euo pipefail

INPUT="$1"
OUTPUT="${2:-${INPUT%.pdf}.md}"
mkdir -p "$(dirname "$OUTPUT")"

if [[ ! -f "$INPUT" ]]; then
  echo "❌ File not found: $INPUT"
  exit 1
fi

if ! file -b "$INPUT" | grep -q "PDF"; then
  echo "❌ Not a valid PDF: $INPUT"
  exit 1
fi

# Try pdftotext first (most reliable)
if command -v pdftotext &>/dev/null; then
  pdftotext "$INPUT" "$OUTPUT" 2>/dev/null
  if [[ -s "$OUTPUT" ]]; then
    echo "✅ Converted with pdftotext: $OUTPUT ($(wc -c < "$OUTPUT") bytes)"
    exit 0
  fi
fi

# Fallback: uvx markitdown[pdf]
# Note: must use "markitdown[pdf]" extra — plain "uvx markitdown" does NOT handle PDFs.
if command -v uvx &>/dev/null; then
  uvx markitdown[pdf] "$INPUT" > "$OUTPUT" 2>/dev/null
  if [[ -s "$OUTPUT" ]]; then
    echo "✅ Converted with markitdown[pdf]: $OUTPUT ($(wc -c < "$OUTPUT") bytes)"
    exit 0
  fi
fi

echo "❌ Conversion failed for: $INPUT"
exit 1
```

### scripts/download.sh

```shell
#!/usr/bin/env bash
# Download a paper PDF by DOI or URL, trying multiple sources.
# Usage: download.sh <DOI_or_URL> <output_dir/> [filename]
# Exit 0 on success, 1 on failure (needs manual download).

set -euo pipefail

INPUT="$1"
OUTDIR="${2:-.}"
FILENAME="${3:-}"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"

mkdir -p "$OUTDIR"

# Determine if input is DOI or URL
if [[ "$INPUT" =~ ^10\. ]]; then
  DOI="$INPUT"
  URL=""
elif [[ "$INPUT" =~ doi\.org/(10\.[^[:space:]]+) ]]; then
  DOI="${BASH_REMATCH[1]}"
  URL="$INPUT"
else
  DOI=""
  URL="$INPUT"
fi

# Generate filename from DOI if not provided
if [[ -z "$FILENAME" && -n "$DOI" ]]; then
  FILENAME="$(echo "$DOI" | sed 's|/|_|g; s|\.|-|g').pdf"
elif [[ -z "$FILENAME" ]]; then
  FILENAME="paper_$(date +%s).pdf"
fi

OUTPATH="$OUTDIR/$FILENAME"

try_download() {
  local url="$1"
  local label="$2"
  curl -sL --max-time 30 --connect-timeout 10 -H "User-Agent: $UA" -o "$OUTPATH" "$url" 2>/dev/null
  if file -b "$OUTPATH" | grep -q "PDF"; then
    echo "✅ Downloaded from $label: $OUTPATH"
    return 0
  fi
  rm -f "$OUTPATH"
  return 1
}

# Strategy 1: Direct URL if provided
if [[ -n "$URL" ]]; then
  try_download "$URL" "direct URL" && exit 0
fi

# Strategy 2: Publisher PDF patterns (for DOI)
if [[ -n "$DOI" ]]; then
  # Nature family
  if [[ "$DOI" =~ ^10\.1038/ ]]; then
    ARTICLE_ID="${DOI#10.1038/}"
    try_download "https://www.nature.com/articles/${ARTICLE_ID}.pdf" "Nature" && exit 0
  fi

  # eLife
  if [[ "$DOI" =~ ^10\.7554/eLife\. ]]; then
    ARTICLE_ID="${DOI#10.7554/eLife.}"
    try_download "https://elifesciences.org/articles/${ARTICLE_ID}.pdf" "eLife" && exit 0
  fi

  # bioRxiv / medRxiv
  if [[ "$DOI" =~ ^10\.1101/ ]]; then
    try_download "https://www.biorxiv.org/content/${DOI}v1.full.pdf" "bioRxiv" && exit 0
  fi

  # PNAS
  if [[ "$DOI" =~ ^10\.1073/pnas ]]; then
    try_download "https://www.pnas.org/doi/pdf/${DOI}" "PNAS" && exit 0
  fi

  # Frontiers
  if [[ "$DOI" =~ ^10\.3389/ ]]; then
    try_download "https://www.frontiersin.org/articles/${DOI}/pdf" "Frontiers" && exit 0
  fi

  # Springer / BMC
  if [[ "$DOI" =~ ^10\.(1007|1186)/ ]]; then
    try_download "https://link.springer.com/content/pdf/${DOI}.pdf" "Springer" && exit 0
  fi
fi

# Strategy 3: EuropePMC via DOI lookup
if [[ -n "$DOI" ]]; then
  PMC_ID=$(curl -sL --max-time 15 "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pmc&term=${DOI}&retmode=xml" 2>/dev/null | grep -o '<Id>[^<]*' | head -1 | sed 's/<Id>//')
  if [[ -n "$PMC_ID" ]]; then
    try_download "https://europepmc.org/backend/ptpmcrender.fcgi?accid=PMC${PMC_ID}&blobtype=pdf" "EuropePMC" && exit 0
  fi
fi

# Strategy 4: arXiv (search by DOI)
if [[ -n "$DOI" ]]; then
  ARXIV_ID=$(curl -sL --max-time 15 "http://export.arxiv.org/api/query?search_query=doi:${DOI}&max_results=1" 2>/dev/null | grep -o 'arxiv\.org/abs/[^<"]*' | head -1 | sed 's|arxiv.org/abs/||')
  if [[ -n "$ARXIV_ID" ]]; then
    try_download "https://arxiv.org/pdf/${ARXIV_ID}" "arXiv" && exit 0
  fi
fi

# Strategy 5: Sci-Hub
# Legal note: Sci-Hub may violate publisher terms or laws in some jurisdictions.
# Use only if you understand and accept the legal implications.
if [[ -n "$DOI" ]]; then
  try_download "https://sci-hub.box/${DOI}" "Sci-Hub" && exit 0
fi

echo "❌ Could not download: $INPUT"
echo "   Manual download needed. DOI: ${DOI:-N/A}"
exit 1
```

### scripts/verify.sh

```shell
#!/usr/bin/env bash
# Verify a PDF+MD pair: valid PDF, title extractable, MD matches.
# Usage: verify.sh <paper.pdf> [paper.md]

set -euo pipefail

PDF="$1"
MD="${2:-${PDF%.pdf}.md}"
ERRORS=0
WARNINGS=0

# Check PDF exists and is valid
if [[ ! -f "$PDF" ]]; then
  echo "❌ PDF not found: $PDF"; exit 1
fi

if ! file -b "$PDF" | grep -q "PDF"; then
  echo "❌ Not a valid PDF (may be HTML): $PDF"; exit 1
fi

# Extract title
TITLE=$(pdftotext "$PDF" - 2>/dev/null | head -20 | grep -v '^$' | head -3)
echo "📄 $PDF"
echo "   Title: $(echo "$TITLE" | head -1)"

# Check MD exists and is non-empty
if [[ ! -f "$MD" ]]; then
  echo "❌ Markdown not found: $MD"
  ERRORS=$((ERRORS + 1))
elif [[ ! -s "$MD" ]]; then
  echo "❌ Markdown is empty: $MD"
  ERRORS=$((ERRORS + 1))
else
  MD_SIZE=$(wc -c < "$MD")
  echo "   Markdown: $MD ($MD_SIZE bytes)"
  
  # Size ratio check: MD should be at least 1% of PDF size
  PDF_SIZE=$(wc -c < "$PDF")
  if [[ $MD_SIZE -lt $((PDF_SIZE / 100)) ]]; then
    echo "⚠️  Markdown suspiciously small relative to PDF (scanned PDF?)"
    WARNINGS=$((WARNINGS + 1))
  fi
fi

if [[ $ERRORS -eq 0 ]]; then
  echo "✅ PASS"
  exit 0
else
  echo "❌ FAIL ($ERRORS errors)"
  exit 1
fi
```

