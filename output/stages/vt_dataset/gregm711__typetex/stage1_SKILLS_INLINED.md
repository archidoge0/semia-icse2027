---
name: Typst & LaTeX Compiler
description: Compile Typst and LaTeX documents to PDF via API. Send source code, get back a PDF.
metadata:
  clawdbot:
    config:
      requiredEnv: []
      stateDirs: []
---

# Typst & LaTeX Compiler

Compile Typst (.typ) and LaTeX (.tex) documents to PDF using the TypeTex compilation API.

## API Endpoint

**Base URL:** `https://studio-intrinsic--typetex-compile-app.modal.run`

## Endpoints

### Compile Typst

```
POST /public/compile/typst
Content-Type: application/json
```

**Request Body:**
```json
{
  "content": "#set page(paper: \"a4\")\n\n= Hello World\n\nThis is a Typst document.",
  "main_filename": "main.typ",
  "auxiliary_files": {}
}
```

**Response (Success):**
```json
{
  "success": true,
  "pdf_base64": "JVBERi0xLjQK..."
}
```

**Response (Failure):**
```json
{
  "success": false,
  "error": "error: file not found: missing.typ"
}
```

### Compile LaTeX

```
POST /public/compile/latex
Content-Type: application/json
```

**Request Body:**
```json
{
  "content": "\\documentclass{article}\n\\begin{document}\nHello World\n\\end{document}",
  "main_filename": "main.tex",
  "auxiliary_files": {}
}
```

**Response (Success):**
```json
{
  "success": true,
  "pdf_base64": "JVBERi0xLjQK..."
}
```

**Response (Failure):**
```json
{
  "success": false,
  "error": "! LaTeX Error: Missing \\begin{document}.",
  "log_output": "This is pdfTeX..."
}
```

### Health Check

```
GET /public/compile/health
```

Returns `{"status": "ok", "service": "public-compile"}` if the service is running.

## Usage Examples

### Simple Typst Document

```python
import requests
import base64

response = requests.post(
    "https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/typst",
    json={
        "content": """
#set page(paper: "a4", margin: 2cm)
#set text(font: "New Computer Modern", size: 11pt)

= My Document

This is a paragraph with *bold* and _italic_ text.

== Section 1

- Item 1
- Item 2
- Item 3
""",
        "main_filename": "main.typ"
    }
)

result = response.json()
if result["success"]:
    pdf_bytes = base64.b64decode(result["pdf_base64"])
    with open("output.pdf", "wb") as f:
        f.write(pdf_bytes)
    print("PDF saved to output.pdf")
else:
    print(f"Compilation failed: {result['error']}")
```

### Simple LaTeX Document

```python
import requests
import base64

response = requests.post(
    "https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/latex",
    json={
        "content": r"""
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath}

\title{My Document}
\author{Author Name}

\begin{document}
\maketitle

\section{Introduction}

This is a LaTeX document with math: $E = mc^2$

\end{document}
""",
        "main_filename": "main.tex"
    }
)

result = response.json()
if result["success"]:
    pdf_bytes = base64.b64decode(result["pdf_base64"])
    with open("output.pdf", "wb") as f:
        f.write(pdf_bytes)
else:
    print(f"Compilation failed: {result['error']}")
    if result.get("log_output"):
        print(f"Log: {result['log_output']}")
```

### Multi-File Project (Typst)

```python
import requests
import base64

response = requests.post(
    "https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/typst",
    json={
        "content": """
#import "template.typ": *

#show: project.with(title: "My Report")

= Introduction

#include "chapter1.typ"
""",
        "main_filename": "main.typ",
        "auxiliary_files": {
            "template.typ": """
#let project(title: none, body) = {
  set page(paper: "a4")
  set text(font: "New Computer Modern")

  align(center)[
    #text(size: 24pt, weight: "bold")[#title]
  ]

  body
}
""",
            "chapter1.typ": """
== Chapter 1

This is the first chapter.
"""
        }
    }
)

result = response.json()
if result["success"]:
    pdf_bytes = base64.b64decode(result["pdf_base64"])
    with open("report.pdf", "wb") as f:
        f.write(pdf_bytes)
```

### Including Images

For binary files like images, base64-encode them:

```python
import requests
import base64

# Read and encode an image
with open("figure.png", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode("utf-8")

response = requests.post(
    "https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/typst",
    json={
        "content": """
#set page(paper: "a4")

= Document with Image

#figure(
  image("figure.png", width: 80%),
  caption: [A sample figure]
)
""",
        "main_filename": "main.typ",
        "auxiliary_files": {
            "figure.png": image_base64
        }
    }
)
```

### Using curl

```bash
# Typst compilation
curl -X POST https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/typst \
  -H "Content-Type: application/json" \
  -d '{
    "content": "#set page(paper: \"a4\")\n\n= Hello World\n\nThis is Typst.",
    "main_filename": "main.typ"
  }' | jq -r '.pdf_base64' | base64 -d > output.pdf

# LaTeX compilation
curl -X POST https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/latex \
  -H "Content-Type: application/json" \
  -d '{
    "content": "\\documentclass{article}\n\\begin{document}\nHello World\n\\end{document}",
    "main_filename": "main.tex"
  }' | jq -r '.pdf_base64' | base64 -d > output.pdf
```

## Supported Features

### Typst
- Full Typst language support
- Multi-file projects with imports
- Images (PNG, JPG, SVG)
- Custom fonts (New Computer Modern, etc.)
- Math equations
- Tables and figures
- Bibliography (using Hayagriva format)

### LaTeX
- Full TeX Live distribution via Tectonic
- Multi-file projects (\input, \include)
- BibTeX/BibLaTeX bibliography
- Custom style files (.sty, .cls)
- All standard packages (amsmath, graphicx, etc.)
- TikZ/PGFPlots graphics
- Images (PNG, JPG, PDF, EPS)

## Error Handling

When compilation fails, the response includes:
- `success: false`
- `error`: Human-readable error message
- `log_output` (LaTeX only): Full compilation log for debugging

Common errors:
- **Syntax errors**: Check your source code for typos
- **Missing files**: Ensure all imported/included files are in `auxiliary_files`
- **Package not found**: Most common packages are available; contact support for additions
- **Timeout**: Complex documents may timeout after 60 seconds

## Rate Limits

- No authentication required
- Please be respectful of shared resources
- For high-volume usage, contact support

## Tips for Agents

1. **Always check `success`** before accessing `pdf_base64`
2. **Parse errors** to provide helpful feedback to users
3. **Use minimal documents** when testing - complex documents take longer
4. **Cache results** if compiling the same content multiple times
5. **Include all dependencies** in `auxiliary_files` for multi-file projects

## Related Resources

- [Typst Documentation](https://typst.app/docs/)
- [LaTeX Wikibook](https://en.wikibooks.org/wiki/LaTeX)
- [TypeTex](https://typetex.app) - Full document editor with AI assistance

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "gregm711",
  "slug": "typetex",
  "displayName": "Compile LaTex & Typst into PDF with TypeTex",
  "latest": {
    "version": "1.5.0",
    "publishedAt": 1769987507833,
    "commit": "https://github.com/clawdbot/skills/commit/1481d10f2a443a7b1d47455522854bd81798c7a5"
  },
  "history": []
}
```

### examples/compile_latex.py

```python
#!/usr/bin/env python3
"""Example: Compile a LaTeX document to PDF."""

import requests
import base64
import sys

API_URL = "https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/latex"


def compile_latex(content: str, output_path: str = "output.pdf") -> bool:
    """
    Compile LaTeX content to PDF.

    Args:
        content: LaTeX source code
        output_path: Path to save the output PDF

    Returns:
        True if successful, False otherwise
    """
    response = requests.post(
        API_URL,
        json={
            "content": content,
            "main_filename": "main.tex",
        },
        timeout=120,
    )

    result = response.json()

    if result["success"]:
        pdf_bytes = base64.b64decode(result["pdf_base64"])
        with open(output_path, "wb") as f:
            f.write(pdf_bytes)
        print(f"PDF saved to {output_path} ({len(pdf_bytes)} bytes)")
        return True
    else:
        print(f"Compilation failed: {result['error']}")
        if result.get("log_output"):
            print(f"\nLog output:\n{result['log_output'][:2000]}")
        return False


# Example LaTeX document
EXAMPLE_DOCUMENT = r"""
\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{amsmath, amssymb}
\usepackage{graphicx}
\usepackage{hyperref}
\usepackage{listings}
\usepackage{xcolor}

\lstset{
    basicstyle=\ttfamily\small,
    keywordstyle=\color{blue},
    commentstyle=\color{green!60!black},
    stringstyle=\color{orange},
    frame=single,
    breaklines=true
}

\title{Sample Document}
\author{TypeTex Compile API}
\date{\today}

\begin{document}

\maketitle

\begin{abstract}
This document demonstrates the LaTeX compilation API provided by TypeTex.
\end{abstract}

\section{Introduction}

This document showcases the capabilities of the TypeTex LaTeX compilation API.
LaTeX is a powerful typesetting system widely used for scientific and technical documents.

\section{Features}

\subsection{Mathematical Equations}

LaTeX excels at typesetting mathematics:

\begin{equation}
    \int_0^\infty e^{-x^2} \, dx = \frac{\sqrt{\pi}}{2}
\end{equation}

The famous Euler's identity:
\begin{equation}
    e^{i\pi} + 1 = 0
\end{equation}

\subsection{Lists}

\begin{itemize}
    \item First item
    \item Second item
    \begin{itemize}
        \item Nested item
        \item Another nested item
    \end{itemize}
    \item Third item
\end{itemize}

\subsection{Tables}

\begin{table}[h]
\centering
\begin{tabular}{|l|l|l|}
\hline
\textbf{Name} & \textbf{Type} & \textbf{Description} \\
\hline
Typst & Markup & Modern typesetting \\
LaTeX & Markup & Classic typesetting \\
Word & WYSIWYG & Office suite \\
\hline
\end{tabular}
\caption{Comparison of document systems}
\end{table}

\subsection{Code Listings}

\begin{lstlisting}[language=Python]
def hello():
    print("Hello, World!")
\end{lstlisting}

\section{Conclusion}

This PDF was compiled using the TypeTex public API with Tectonic.

\end{document}
"""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Compile a file passed as argument
        with open(sys.argv[1], "r") as f:
            content = f.read()
        output = sys.argv[2] if len(sys.argv) > 2 else "output.pdf"
    else:
        # Use example document
        content = EXAMPLE_DOCUMENT
        output = "example.pdf"

    compile_latex(content, output)
```

### examples/compile_typst.py

```python
#!/usr/bin/env python3
"""Example: Compile a Typst document to PDF."""

import requests
import base64
import sys

API_URL = "https://studio-intrinsic--typetex-compile-app.modal.run/public/compile/typst"


def compile_typst(content: str, output_path: str = "output.pdf") -> bool:
    """
    Compile Typst content to PDF.

    Args:
        content: Typst source code
        output_path: Path to save the output PDF

    Returns:
        True if successful, False otherwise
    """
    response = requests.post(
        API_URL,
        json={
            "content": content,
            "main_filename": "main.typ",
        },
        timeout=120,
    )

    result = response.json()

    if result["success"]:
        pdf_bytes = base64.b64decode(result["pdf_base64"])
        with open(output_path, "wb") as f:
            f.write(pdf_bytes)
        print(f"PDF saved to {output_path} ({len(pdf_bytes)} bytes)")
        return True
    else:
        print(f"Compilation failed: {result['error']}")
        return False


# Example Typst document
EXAMPLE_DOCUMENT = r"""
#set page(paper: "a4", margin: 2cm)
#set text(font: "New Computer Modern", size: 11pt)
#set heading(numbering: "1.")

#align(center)[
  #text(size: 24pt, weight: "bold")[
    Sample Document
  ]

  #v(1em)

  _Generated by TypeTex Compile API_
]

#v(2em)

= Introduction

This document demonstrates the Typst compilation API. Typst is a modern
typesetting system that combines the power of LaTeX with a friendlier syntax.

= Features

== Math Support

Typst supports beautiful mathematics:

$ integral_0^infinity e^(-x^2) dif x = sqrt(pi) / 2 $

== Lists

- First item
- Second item
  - Nested item
  - Another nested item
- Third item

== Tables

#table(
  columns: 3,
  [*Name*], [*Type*], [*Description*],
  [Typst], [Markup], [Modern typesetting],
  [LaTeX], [Markup], [Classic typesetting],
  [Word], [WYSIWYG], [Office suite],
)

== Code

```python
def hello():
    print("Hello, World!")
```

= Conclusion

This PDF was compiled using the TypeTex public API.
"""

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Compile a file passed as argument
        with open(sys.argv[1], "r") as f:
            content = f.read()
        output = sys.argv[2] if len(sys.argv) > 2 else "output.pdf"
    else:
        # Use example document
        content = EXAMPLE_DOCUMENT
        output = "example.pdf"

    compile_typst(content, output)
```

### openapi.yaml

```yaml
openapi: 3.0.3
info:
  title: TypeTex Public Compile API
  description: |
    Public API for compiling Typst and LaTeX documents to PDF.
    No authentication required.
  version: 1.0.0
  contact:
    name: TypeTex Support
    url: https://typetex.app

servers:
  - url: https://studio-intrinsic--typetex-compile-app.modal.run
    description: Production server

paths:
  /public/compile/health:
    get:
      summary: Health check
      operationId: healthCheck
      tags:
        - Health
      responses:
        '200':
          description: Service is healthy
          content:
            application/json:
              schema:
                type: object
                properties:
                  status:
                    type: string
                    example: ok
                  service:
                    type: string
                    example: public-compile

  /public/compile/typst:
    post:
      summary: Compile Typst to PDF
      operationId: compileTypst
      tags:
        - Compilation
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/TypstCompileRequest'
            examples:
              simple:
                summary: Simple document
                value:
                  content: |
                    #set page(paper: "a4")

                    = Hello World

                    This is a Typst document.
                  main_filename: main.typ
              multifile:
                summary: Multi-file project
                value:
                  content: |
                    #import "template.typ": *
                    #show: doc
                    = Title
                  main_filename: main.typ
                  auxiliary_files:
                    template.typ: |
                      #let doc(body) = { body }
      responses:
        '200':
          description: Compilation result
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CompileResponse'

  /public/compile/latex:
    post:
      summary: Compile LaTeX to PDF
      operationId: compileLatex
      tags:
        - Compilation
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/LatexCompileRequest'
            examples:
              simple:
                summary: Simple document
                value:
                  content: |
                    \documentclass{article}
                    \begin{document}
                    Hello World
                    \end{document}
                  main_filename: main.tex
      responses:
        '200':
          description: Compilation result
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CompileResponse'

components:
  schemas:
    TypstCompileRequest:
      type: object
      required:
        - content
      properties:
        content:
          type: string
          description: Main Typst source code content
        main_filename:
          type: string
          default: main.typ
          description: Name of the main Typst file
        auxiliary_files:
          type: object
          additionalProperties:
            type: string
          description: |
            Additional files needed for compilation.
            Keys are filenames, values are content (text) or base64-encoded (binary).

    LatexCompileRequest:
      type: object
      required:
        - content
      properties:
        content:
          type: string
          description: Main LaTeX source code content
        main_filename:
          type: string
          default: main.tex
          description: Name of the main LaTeX file
        auxiliary_files:
          type: object
          additionalProperties:
            type: string
          description: |
            Additional files needed for compilation.
            Keys are filenames, values are content or base64-encoded binary.

    CompileResponse:
      type: object
      required:
        - success
      properties:
        success:
          type: boolean
          description: Whether compilation succeeded
        pdf_base64:
          type: string
          description: Base64-encoded PDF content (only present on success)
        error:
          type: string
          description: Error message (only present on failure)
        log_output:
          type: string
          description: Compilation log output (may be present on failure)
```

