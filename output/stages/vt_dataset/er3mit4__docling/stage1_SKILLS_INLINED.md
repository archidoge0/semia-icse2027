---
name: docling
description: Extract and parse content from web pages, PDFs, documents (docx, pptx), and images using the docling CLI with GPU acceleration. Use INSTEAD of web_fetch for extracting content from specific URLs when you need clean, structured text. Use Brave (web_search) for searching/discovering pages. Use docling when you HAVE a URL and need its content parsed.
version: 1.0.2
metadata:
  requires:
    bins: ["docling"]
---

# Docling - Document & Web Content Extraction

CLI tool for parsing documents and web pages into clean, structured text. Uses GPU acceleration for OCR and ML models.

## Prerequisites

- `docling` CLI must be installed (e.g., via `pipx install docling`)
- For GPU support: NVIDIA GPU with CUDA drivers

## When to Use

- **Extract content from a URL** → Use docling (not web_fetch)
- **Search for information** → Use web_search (Brave)
- **Parse PDFs, DOCX, PPTX** → Use docling
- **OCR on images** → Use docling

## Quick Commands

### Web Page → Markdown (default)
```bash
docling "<URL>" --from html --to md
```
Output: creates a `.md` file in current directory (or use `--output`)

### Web Page → Plain Text
```bash
docling "<URL>" --from html --to text --output /tmp/docling_out
```

### PDF with OCR
```bash
docling "/path/to/file.pdf" --ocr --device cuda --output /tmp/docling_out
```

## Key Options

| Option | Values | Description |
|--------|--------|-------------|
| `--from` | html, pdf, docx, pptx, image, md, csv, xlsx | Input format |
| `--to` | md, text, json, yaml, html | Output format |
| `--device` | auto, cuda, cpu | Accelerator (default: auto) |
| `--output` | path | Output directory (recommended: use controlled temp dir) |
| `--ocr` | flag | Enable OCR for images/scanned PDFs |
| `--tables` | flag | Extract tables (default: on) |

## Security Notes

⚠️ **Avoid these flags unless you trust the source:**
- `--enable-remote-services` - can send data to remote endpoints
- `--allow-external-plugins` - loads third-party code
- Custom `--headers` with untrusted values - can redirect requests

## Workflow

1. **For web content extraction**: Use `docling "<URL>" --from html --to text --output /tmp/docling_out`
2. **Read the output file** from the specified output directory
3. **Clean up** the output directory after reading

## GPU Support

Docling supports GPU acceleration via CUDA (NVIDIA). Verify CUDA is available:
```bash
python -c "import torch; print(torch.cuda.is_available())"
```

## Full CLI Reference

See [references/cli-reference.md](references/cli-reference.md) for complete option list.

## [Additional Markdown]

### references/cli-reference.md

# Docling CLI Reference

Complete CLI options for docling.

## Input/Output Formats

### `--from`
Input format. Options: `docx`, `pptx`, `html`, `image`, `pdf`, `asciidoc`, `md`, `csv`, `xlsx`, `xml_uspto`, `xml_jats`, `mets_gbs`, `json_docling`, `audio`, `vtt`, `latex`

Default: all formats (auto-detect)

### `--to`
Output format. Options: `md`, `json`, `yaml`, `html`, `html_split_page`, `text`, `doctags`

Default: `md` (Markdown)

### `--output`
Output directory path.

Default: current directory (`.`)

## Processing Options

### `--device`
Accelerator device. Options: `auto`, `cpu`, `cuda`, `mps`, `xpu`

Default: `auto`

### `--ocr` / `--no-ocr`
Enable OCR for bitmap content.

Default: `True`

### `--force-ocr` / `--no-force-ocr`
Replace existing text with OCR.

Default: `False`

### `--tables` / `--no-tables`
Extract table structure.

Default: `True`

### `--table-mode`
Table extraction mode: `fast` or `accurate`

Default: `accurate`

### `--ocr-engine`
OCR engine: `auto`, `easyocr`, `ocrmac`, `rapidocr`, `tesserocr`, `tesseract`

Default: `auto`

### `--ocr-lang`
Comma-separated language codes for OCR.

Example: `--ocr-lang en,pt`

## PDF Options

### `--pdf-backend`
PDF backend: `pypdfium2`, `dlparse_v1`, `dlparse_v2`, `dlparse_v4`

Default: `dlparse_v4`

### `--pdf-password`
Password for protected PDFs.

### `--page-batch-size`
Pages processed per batch.

Default: `4`

## Pipeline Options

### `--pipeline`
Processing pipeline: `legacy`, `standard`, `vlm`, `asr`

Default: `standard`

### `--vlm-model`
Vision-Language Model preset for PDFs/images. Options: `smoldocling`, `granite_docling`, `deepseek_ocr`, `granite_vision`, `pixtral`, `got_ocr`, `phi4`, `qwen`, `gemma_12b`, `gemma_27b`, `dolphin`

Default: `granite_docling`

### `--asr-model`
ASR model for audio/video. Options: `whisper_tiny`, `whisper_small`, `whisper_medium`, `whisper_base`, `whisper_large`, `whisper_turbo`, and `_mlx`/`_native` variants.

Default: `whisper_tiny`

## Enrichment Options

### `--enrich-code`
Enable code enrichment model.

Default: `False`

### `--enrich-formula`
Enable formula enrichment model.

Default: `False`

### `--enrich-picture-classes`
Enable picture classification.

Default: `False`

### `--enrich-picture-description`
Enable picture description model.

Default: `False`

### `--enrich-chart-extraction`
Convert bar/pie/line charts to tables.

Default: `False`

## HTTP Options

### `--headers`
JSON string of HTTP headers for URL fetching.

Example: `--headers '{"User-Agent": "Mozilla/5.0"}'`

## Output Options

### `--image-export-mode`
Image handling: `placeholder`, `embedded`, `referenced`

Default: `embedded`

### `--show-layout`
Show bounding boxes on page images.

Default: `False`

## Debug Options

### `--verbose` / `-v`
Verbosity level. `-v` for info, `-vv` for debug.

### `--debug-visualize-cells`
Visualize PDF cells.

### `--debug-visualize-ocr`
Visualize OCR cells.

### `--debug-visualize-layout`
Visualize layout clusters.

### `--debug-visualize-tables`
Visualize table cells.

### `--profiling`
Summarize profiling details.

### `--save-profiling`
Save profiling to JSON.

## Other Options

### `--document-timeout`
Timeout per document (seconds).

### `--num-threads`
Number of threads.

Default: `4`

### `--abort-on-error`
Abort on first error.

Default: `False`

### `--artifacts-path`
Location of model artifacts.

### `--enable-remote-services`
Enable remote model services.

Default: `False`

### `--allow-external-plugins`
Load third-party plugins.

Default: `False`

### `--version`
Show version info.

### `--help`
Show help message.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "er3mit4",
  "slug": "docling",
  "displayName": "Docling",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770869894663,
    "commit": "https://github.com/openclaw/skills/commit/42c76240ba41c447178d5ee49d587ed8e742b28c"
  },
  "history": []
}
```

