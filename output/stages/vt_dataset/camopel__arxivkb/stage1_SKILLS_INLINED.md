---
name: arxivkb
description: "Local arXiv paper manager with semantic search. Crawls arXiv categories, downloads PDFs, chunks content, and indexes with FAISS + Ollama embeddings. No cloud API keys required — everything runs locally."
metadata: {"openclaw":{"requires":{"bins":["python3","ollama"]}}}
---

# ArXivKB — Science Knowledge Base

## Why This Skill?

🏠 **100% local** — crawls arXiv's free API, embeds with Ollama (nomic-embed-text), indexes in FAISS + SQLite. No cloud cost.

🔍 **Semantic search on paper content** — FAISS indexes PDF chunks (not just abstracts), so you find papers by what they contain.

📂 **arXiv category-based** — tracks official arXiv categories (155 available, 8 groups). No free-text queries.

🧹 **Auto-cleanup** — configurable expiry deletes old papers, PDFs, and chunks.

## Install

```bash
python3 scripts/install.py
```

Works on **macOS and Linux**. Installs Python deps (`faiss-cpu`, `pdfplumber`, `tiktoken`, `arxiv`, `numpy`), pulls `nomic-embed-text` via Ollama, creates data directories and DB.

### Prerequisites

- **Ollama** — must be installed and running (`ollama serve`)
- **Python 3.10+**

## Quick Start

```bash
# 1. Add arXiv categories to track
akb categories add cs.AI cs.CV cs.LG

# 2. Browse all available categories
akb categories browse

# 3. Ingest recent papers (last 7 days)
akb ingest

# 4. Check stats
akb stats
```

## Categories

```bash
akb categories list                    # Show enabled categories
akb categories browse                  # Browse all 155 arXiv categories
akb categories browse robotics         # Filter by keyword
akb categories add cs.AI cs.RO         # Enable categories
akb categories delete cs.AI            # Disable a category
```

Categories are official arXiv codes (e.g. `cs.AI`, `eess.IV`, `q-fin.ST`). The full taxonomy is built in.

## Ingestion

```bash
akb ingest                    # Crawl, download PDFs, chunk, embed
akb ingest --days 14          # Look back 14 days
akb ingest --dry-run          # Preview only
akb ingest --no-pdf           # Index abstracts only (faster)
```

Pipeline: arXiv API → PDF download → text extraction (pdfplumber) → chunking (tiktoken, 500 tokens, 50 overlap) → embedding (Ollama nomic-embed-text) → FAISS + SQLite.

## Paper Details

```bash
akb paper 2401.12345    # Show title, abstract, categories, PDF status
```

## Statistics

```bash
akb stats   # Papers, chunks, categories, DB size
```

## Expiry & Cleanup

```bash
akb expire               # Delete papers older than 90 days (default)
akb expire --days 30     # Override: delete papers older than 30 days
akb expire --days 30 -y  # Skip confirmation
```

## Configuration

No config file needed. Defaults:

| Setting | Default | Override |
|---------|---------|----------|
| Data directory | `~/workspace/arxivkb` | `ARXIVKB_DATA_DIR` env or `--data-dir` |
| Ollama endpoint | `http://localhost:11434` | — (hardcoded) |
| Embedding model | `nomic-embed-text` (768d) | — (hardcoded) |
| Chunk size | 500 tokens, 50 overlap | — |
| Expiry | 90 days | `--days` flag |

## Data Layout

```
~/workspace/arxivkb/
├── arxivkb.db           # SQLite: papers, chunks, translations, categories
├── pdfs/                  # Downloaded PDF files ({arxiv_id}.pdf)
└── faiss/
    └── arxivkb.faiss    # FAISS IndexFlatIP (chunk embeddings)
```

## DB Schema

- **papers**: id, arxiv_id, title, abstract, categories, published, status, created_at
- **chunks**: id, paper_id, section, chunk_index, text, faiss_id, created_at
- **translations**: paper_id, language, abstract, created_at (PK: paper_id+language)
- **categories**: code, description, group_name, enabled, added_at (155 entries)

## 💬 Chat Commands (OpenClaw Agent)

When this skill is installed, the agent recognizes `/akb` as a shortcut:

| Command | Action |
|---------|--------|
| `/akb list` | Show enabled categories |
| `/akb add cs.AI cs.RO` | Enable categories for crawling |
| `/akb remove cs.AI` | Disable a category |
| `/akb browse` | Browse all 155 arXiv categories |
| `/akb browse robotics` | Filter categories by keyword |
| `/akb stats` | Show paper/chunk/category counts |
| `/akb help` | Show available commands |

The agent runs these via the `akb` CLI internally.

## 📱 PrivateApp Dashboard

A companion PWA dashboard is available. Provides:
- Semantic search across paper content
- Paper detail with abstract translation (on-demand via LLM)
- Inline PDF viewing
- Category browser
- Stats (papers, chunks, categories)

## Architecture

```
scripts/
├── cli.py             # CLI — categories, ingest, paper, stats, expire
├── db.py              # SQLite schema + CRUD
├── arxiv_crawler.py   # arXiv API search + PDF download
├── arxiv_taxonomy.py  # Full arXiv category taxonomy (155 categories)
├── pdf_processor.py   # PDF text extraction + tiktoken chunking
├── embed.py           # Ollama nomic-embed-text (768d, normalized)
├── faiss_index.py     # FAISS IndexFlatIP manager
├── search.py          # Semantic search: query → FAISS → group by paper
└── install.py         # One-command installer
```

## [Additional Markdown]

### README.md

# arxivkb

An arXiv paper crawler with local semantic search (FAISS), topic management, and optional LLM summarization. All embedding is done locally — no cloud APIs required.

Powers the **🔬 ArXiv** app in [PrivateApp](https://github.com/camopel/PrivateApp).

## Install

```bash
python3 scripts/install.py
```

This will:
- Install Python dependencies (`faiss-cpu`, `pdfplumber`, `arxiv`, `numpy`, `tiktoken`)
- Pull the default embedding model via Ollama (`nomic-embed-text`)
- Create the data directory at `~/workspace/arxivkb/`
- Set up a SQLite database with default arXiv categories
- Schedule a daily ingest cron (systemd timer on Linux, launchd on macOS)

## Usage

### Manage topics (arXiv categories)

```bash
# Browse available categories
akb topics browse
akb topics browse "machine learning"

# List enabled categories
akb topics list

# Enable categories
akb topics add cs.AI cs.CV cs.RO stat.ML

# Disable a category
akb topics delete cs.AI
```

### Ingest papers

```bash
# Ingest papers from the last 7 days
akb ingest --days 7

# Dry run (show what would be fetched)
akb ingest --days 3 --dry-run

# Expire old papers
akb expire --days 30
```

### Search papers

```bash
# Semantic search (requires embedding model)
python3 scripts/search.py "transformer attention mechanism" --top 10

# Paper details
akb paper 2310.00001
```

### Stats

```bash
akb stats
```

## Data Directory

Papers are stored in `~/workspace/arxivkb/`:
- `arxivkb.db` — SQLite database (papers, chunks, categories)
- `pdfs/` — Downloaded PDF files
- `faiss/` — FAISS vector index files
- `config.json` — Per-user configuration

## Embedding Models

By default, ArXivKB uses `nomic-embed-text` via [Ollama](https://ollama.ai). Make sure Ollama is running:

```bash
ollama serve
ollama pull nomic-embed-text
```

Alternative models can be configured in `~/workspace/arxivkb/config.json`.

## Background Service

The installer schedules daily paper ingestion:

```bash
# Linux — systemd timer
systemctl --user status akb-crawler.timer
systemctl --user start akb-crawler.service   # run now

# macOS — launchd
launchctl list | grep arxivkb
```

## Requirements

- Python 3.10+
- [Ollama](https://ollama.ai) for local embeddings
- ~2GB RAM during ingest/search
- ~500MB disk base + ~1.5KB per chunk
- macOS or Linux

## License

MIT


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "camopel",
  "slug": "arxivkb",
  "displayName": "arxivkb",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771800245339,
    "commit": "https://github.com/openclaw/skills/commit/ef9ec0ac896d6889f17c0a5126805b25551deb04"
  },
  "history": []
}
```

### scripts/arxiv_crawler.py

```python
"""
arxiv_crawler.py — arXiv API search and PDF download for ArXivKB.

Uses the `arxiv` Python package (free API, no key required).
"""

import os
import time
import urllib.request
import urllib.error
from datetime import datetime, timedelta, timezone
from typing import Optional


def _extract_arxiv_id(entry_id: str) -> str:
    """Extract clean arXiv ID from entry URL. Strips version suffix."""
    # e.g. http://arxiv.org/abs/2401.12345v2 → 2401.12345
    aid = entry_id.split("/abs/")[-1] if "/abs/" in entry_id else entry_id
    if "v" in aid and aid.index("v") > 4:
        aid = aid.rsplit("v", 1)[0]
    return aid.strip()


def search_arxiv(
    query: str,
    max_results: int = 50,
    days_back: int = 7,
) -> list[dict]:
    """
    Search arXiv for papers matching a query.

    Args:
        query:       Natural language or arXiv query syntax.
        max_results: Maximum number of results to fetch.
        days_back:   Only return papers published in the last N days (0 = no filter).

    Returns:
        List of paper metadata dicts.
    """
    import arxiv

    cutoff = (
        datetime.now(timezone.utc) - timedelta(days=days_back)
        if days_back > 0
        else None
    )

    # Build arXiv query
    q = query.strip()

    # If query looks like a category code (e.g., cs.AI, math.OC), use cat: prefix
    if "." in q and len(q) < 30 and " " not in q:
        arxiv_query = f"cat:{q}"
    elif q.startswith("cat:"):
        arxiv_query = q
    else:
        # Free-text: phrase match in title or abstract
        words = q.split()
        if len(words) <= 4:
            arxiv_query = f'ti:"{q}" OR abs:"{q}"'
        else:
            ti_parts = " AND ".join(f"ti:{w}" for w in words[:6])
            abs_parts = " AND ".join(f"abs:{w}" for w in words[:6])
            arxiv_query = f"({ti_parts}) OR ({abs_parts})"

    client = arxiv.Client(
        page_size=min(max_results, 100),
        delay_seconds=3.0,
        num_retries=3,
    )
    search = arxiv.Search(
        query=arxiv_query,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate,
        sort_order=arxiv.SortOrder.Descending,
    )

    papers = []
    try:
        for result in client.results(search):
            pub = result.published
            if pub.tzinfo is None:
                pub = pub.replace(tzinfo=timezone.utc)
            if cutoff and pub < cutoff:
                continue

            arxiv_id = _extract_arxiv_id(result.entry_id)
            papers.append({
                "arxiv_id": arxiv_id,
                "title": result.title.replace("\n", " ").strip(),
                "authors": [a.name for a in result.authors],
                "abstract": result.summary.replace("\n", " ").strip(),
                "categories": list(result.categories),
                "published": result.published.strftime("%Y-%m-%d"),
                "updated": result.updated.strftime("%Y-%m-%d") if result.updated else None,
                "pdf_url": result.pdf_url,
            })
    except Exception as e:
        print(f"[arxiv] Search error for '{query}': {e}")

    return papers


def download_pdf(arxiv_id: str, pdf_dir: str, pdf_url: Optional[str] = None) -> Optional[str]:
    """
    Download the PDF for an arXiv paper.

    Args:
        arxiv_id: Clean arXiv ID (e.g. '2401.12345').
        pdf_dir:  Directory to save PDFs.
        pdf_url:  Direct PDF URL (constructed from ID if not provided).

    Returns:
        Path to the downloaded PDF, or None on failure.
    """
    os.makedirs(pdf_dir, exist_ok=True)
    safe_id = arxiv_id.replace("/", "_").replace(":", "_")
    pdf_path = os.path.join(pdf_dir, f"{safe_id}.pdf")

    if os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 1024:
        return pdf_path

    url = pdf_url or f"https://arxiv.org/pdf/{arxiv_id}.pdf"

    try:
        print(f"[arxiv] Downloading {arxiv_id}.pdf ...")
        # Add a user-agent to avoid 403s
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()

        if len(data) < 1024:
            print(f"[arxiv] PDF too small ({len(data)}B), skipping")
            return None

        with open(pdf_path, "wb") as f:
            f.write(data)

        print(f"[arxiv] Saved {safe_id}.pdf ({len(data) // 1024}KB)")
        return pdf_path

    except Exception as e:
        print(f"[arxiv] Download failed for {arxiv_id}: {e}")
        if os.path.exists(pdf_path):
            os.remove(pdf_path)
        return None


def crawl_topics(
    topics: list[str],
    pdf_dir: str,
    max_results: int = 50,
    days_back: int = 7,
    download_pdfs: bool = True,
    dry_run: bool = False,
) -> list[dict]:
    """
    Crawl all topics and return deduplicated list of paper metadata.

    Args:
        topics:       List of search queries.
        pdf_dir:      Directory to save PDFs.
        max_results:  Max results per topic.
        days_back:    Look back N days.
        download_pdfs: If True, download PDFs after crawling.
        dry_run:      If True, skip downloads.

    Returns:
        Deduplicated list of paper metadata dicts.
    """
    seen: set[str] = set()
    all_papers: list[dict] = []

    for i, topic in enumerate(topics):
        print(f"[arxiv] [{i+1}/{len(topics)}] Searching: {topic}")
        papers = search_arxiv(topic, max_results=max_results, days_back=days_back)

        new = []
        for p in papers:
            if p["arxiv_id"] not in seen:
                seen.add(p["arxiv_id"])
                all_papers.append(p)
                new.append(p)

        print(f"[arxiv]   {len(papers)} results, {len(new)} new")

        if not dry_run and download_pdfs:
            for p in new:
                pdf_path = download_pdf(p["arxiv_id"], pdf_dir, p.get("pdf_url"))
                if pdf_path:
                    p["pdf_path"] = pdf_path
                time.sleep(1)  # Be polite

        if i < len(topics) - 1:
            time.sleep(3)

    print(f"[arxiv] Total unique papers: {len(all_papers)}")
    return all_papers
```

### scripts/arxiv_taxonomy.py

```python
"""arXiv category taxonomy for ArXivKB.

Full list of arXiv categories organized by group.
Source: https://arxiv.org/category_taxonomy (fetched 2026-02-21)
"""

ARXIV_TAXONOMY: dict[str, dict[str, str]] = {
    "Computer Science": {
        "cs.AI": "Artificial Intelligence",
        "cs.AR": "Hardware Architecture",
        "cs.CC": "Computational Complexity",
        "cs.CE": "Computational Engineering, Finance, and Science",
        "cs.CG": "Computational Geometry",
        "cs.CL": "Computation and Language (NLP)",
        "cs.CR": "Cryptography and Security",
        "cs.CV": "Computer Vision and Pattern Recognition",
        "cs.CY": "Computers and Society",
        "cs.DB": "Databases",
        "cs.DC": "Distributed, Parallel, and Cluster Computing",
        "cs.DL": "Digital Libraries",
        "cs.DM": "Discrete Mathematics",
        "cs.DS": "Data Structures and Algorithms",
        "cs.ET": "Emerging Technologies",
        "cs.FL": "Formal Languages and Automata Theory",
        "cs.GL": "General Literature",
        "cs.GR": "Graphics",
        "cs.GT": "Computer Science and Game Theory",
        "cs.HC": "Human-Computer Interaction",
        "cs.IR": "Information Retrieval",
        "cs.IT": "Information Theory",
        "cs.LG": "Machine Learning",
        "cs.LO": "Logic in Computer Science",
        "cs.MA": "Multiagent Systems",
        "cs.MM": "Multimedia",
        "cs.MS": "Mathematical Software",
        "cs.NA": "Numerical Analysis",
        "cs.NE": "Neural and Evolutionary Computing",
        "cs.NI": "Networking and Internet Architecture",
        "cs.OH": "Other Computer Science",
        "cs.OS": "Operating Systems",
        "cs.PF": "Performance",
        "cs.PL": "Programming Languages",
        "cs.RO": "Robotics",
        "cs.SC": "Symbolic Computation",
        "cs.SD": "Sound",
        "cs.SE": "Software Engineering",
        "cs.SI": "Social and Information Networks",
        "cs.SY": "Systems and Control",
    },
    "Economics": {
        "econ.EM": "Econometrics",
        "econ.GN": "General Economics",
        "econ.TH": "Theoretical Economics",
    },
    "Electrical Engineering and Systems Science": {
        "eess.AS": "Audio and Speech Processing",
        "eess.IV": "Image and Video Processing",
        "eess.SP": "Signal Processing",
        "eess.SY": "Systems and Control",
    },
    "Mathematics": {
        "math.AC": "Commutative Algebra",
        "math.AG": "Algebraic Geometry",
        "math.AP": "Analysis of PDEs",
        "math.AT": "Algebraic Topology",
        "math.CA": "Classical Analysis and ODEs",
        "math.CO": "Combinatorics",
        "math.CT": "Category Theory",
        "math.CV": "Complex Variables",
        "math.DG": "Differential Geometry",
        "math.DS": "Dynamical Systems",
        "math.FA": "Functional Analysis",
        "math.GM": "General Mathematics",
        "math.GN": "General Topology",
        "math.GR": "Group Theory",
        "math.GT": "Geometric Topology",
        "math.HO": "History and Overview",
        "math.IT": "Information Theory",
        "math.KT": "K-Theory and Homology",
        "math.LO": "Logic",
        "math.MG": "Metric Geometry",
        "math.MP": "Mathematical Physics",
        "math.NA": "Numerical Analysis",
        "math.NT": "Number Theory",
        "math.OA": "Operator Algebras",
        "math.OC": "Optimization and Control",
        "math.PR": "Probability",
        "math.QA": "Quantum Algebra",
        "math.RA": "Rings and Algebras",
        "math.RT": "Representation Theory",
        "math.SG": "Symplectic Geometry",
        "math.SP": "Spectral Theory",
        "math.ST": "Statistics Theory",
    },
    "Physics": {
        "astro-ph.CO": "Cosmology and Nongalactic Astrophysics",
        "astro-ph.EP": "Earth and Planetary Astrophysics",
        "astro-ph.GA": "Astrophysics of Galaxies",
        "astro-ph.HE": "High Energy Astrophysical Phenomena",
        "astro-ph.IM": "Instrumentation and Methods for Astrophysics",
        "astro-ph.SR": "Solar and Stellar Astrophysics",
        "cond-mat.dis-nn": "Disordered Systems and Neural Networks",
        "cond-mat.mes-hall": "Mesoscale and Nanoscale Physics",
        "cond-mat.mtrl-sci": "Materials Science",
        "cond-mat.other": "Other Condensed Matter",
        "cond-mat.quant-gas": "Quantum Gases",
        "cond-mat.soft": "Soft Condensed Matter",
        "cond-mat.stat-mech": "Statistical Mechanics",
        "cond-mat.str-el": "Strongly Correlated Electrons",
        "cond-mat.supr-con": "Superconductivity",
        "gr-qc": "General Relativity and Quantum Cosmology",
        "hep-ex": "High Energy Physics - Experiment",
        "hep-lat": "High Energy Physics - Lattice",
        "hep-ph": "High Energy Physics - Phenomenology",
        "hep-th": "High Energy Physics - Theory",
        "math-ph": "Mathematical Physics",
        "nlin.AO": "Adaptation and Self-Organizing Systems",
        "nlin.CD": "Chaotic Dynamics",
        "nlin.CG": "Cellular Automata and Lattice Gases",
        "nlin.PS": "Pattern Formation and Solitons",
        "nlin.SI": "Exactly Solvable and Integrable Systems",
        "nucl-ex": "Nuclear Experiment",
        "nucl-th": "Nuclear Theory",
        "physics.acc-ph": "Accelerator Physics",
        "physics.ao-ph": "Atmospheric and Oceanic Physics",
        "physics.app-ph": "Applied Physics",
        "physics.atm-clus": "Atomic and Molecular Clusters",
        "physics.atom-ph": "Atomic Physics",
        "physics.bio-ph": "Biological Physics",
        "physics.chem-ph": "Chemical Physics",
        "physics.class-ph": "Classical Physics",
        "physics.comp-ph": "Computational Physics",
        "physics.data-an": "Data Analysis, Statistics and Probability",
        "physics.ed-ph": "Physics Education",
        "physics.flu-dyn": "Fluid Dynamics",
        "physics.gen-ph": "General Physics",
        "physics.geo-ph": "Geophysics",
        "physics.hist-ph": "History and Philosophy of Physics",
        "physics.ins-det": "Instrumentation and Detectors",
        "physics.med-ph": "Medical Physics",
        "physics.optics": "Optics",
        "physics.plasm-ph": "Plasma Physics",
        "physics.pop-ph": "Popular Physics",
        "physics.soc-ph": "Physics and Society",
        "physics.space-ph": "Space Physics",
        "quant-ph": "Quantum Physics",
    },
    "Quantitative Biology": {
        "q-bio.BM": "Biomolecules",
        "q-bio.CB": "Cell Behavior",
        "q-bio.GN": "Genomics",
        "q-bio.MN": "Molecular Networks",
        "q-bio.NC": "Neurons and Cognition",
        "q-bio.OT": "Other Quantitative Biology",
        "q-bio.PE": "Populations and Evolution",
        "q-bio.QM": "Quantitative Methods",
        "q-bio.SC": "Subcellular Processes",
        "q-bio.TO": "Tissues and Organs",
    },
    "Quantitative Finance": {
        "q-fin.CP": "Computational Finance",
        "q-fin.EC": "Economics",
        "q-fin.GN": "General Finance",
        "q-fin.MF": "Mathematical Finance",
        "q-fin.PM": "Portfolio Management",
        "q-fin.PR": "Pricing of Securities",
        "q-fin.RM": "Risk Management",
        "q-fin.ST": "Statistical Finance",
        "q-fin.TR": "Trading and Market Microstructure",
    },
    "Statistics": {
        "stat.AP": "Applications",
        "stat.CO": "Computation",
        "stat.ME": "Methodology",
        "stat.ML": "Machine Learning",
        "stat.OT": "Other Statistics",
        "stat.TH": "Statistics Theory",
    },
}

# Flat lookup: category code → description
ALL_CATEGORIES: dict[str, str] = {}
for _group, _cats in ARXIV_TAXONOMY.items():
    ALL_CATEGORIES.update(_cats)

# Group lookup: category code → group name
CATEGORY_GROUP: dict[str, str] = {}
for _group, _cats in ARXIV_TAXONOMY.items():
    for _cat in _cats:
        CATEGORY_GROUP[_cat] = _group


def is_valid_category(cat: str) -> bool:
    """Check if a string is a valid arXiv category code."""
    return cat in ALL_CATEGORIES


def search_categories(query: str) -> list[tuple[str, str, str]]:
    """Search categories by keyword. Returns (code, description, group) tuples."""
    q = query.lower()
    results = []
    for group, cats in ARXIV_TAXONOMY.items():
        for code, desc in cats.items():
            if q in code.lower() or q in desc.lower() or q in group.lower():
                results.append((code, desc, group))
    return results
```

### scripts/cli.py

```python
#!/usr/bin/env python3
"""
cli.py — ArXivKB command-line interface.

Usage:
    akb topics browse [filter]
    akb topics list
    akb topics add cs.AI cs.CV cs.LG
    akb topics delete cs.AI
    akb ingest [--days 7] [--dry-run]
    akb paper <arxiv_id>
    akb stats
    akb expire [--days 30]
"""

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DEFAULT_DATA_DIR = os.path.expanduser("~/Downloads/ArXivKB")


def _data_dir(args) -> str:
    if hasattr(args, "data_dir") and args.data_dir:
        return os.path.expanduser(args.data_dir)
    return os.environ.get("ARXIVKB_DATA_DIR", DEFAULT_DATA_DIR)


def _db_path(args) -> str:
    d = _data_dir(args)
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, "arxivkb.db")


def _pdf_dir(args) -> str:
    d = os.path.join(_data_dir(args), "pdfs")
    os.makedirs(d, exist_ok=True)
    return d


# ---------------------------------------------------------------------------
# topics
# ---------------------------------------------------------------------------

from arxiv_taxonomy import ALL_CATEGORIES, CATEGORY_GROUP


def is_valid_category(code: str) -> bool:
    return code in ALL_CATEGORIES


def search_categories(query: str) -> list[tuple[str, str, str]]:
    query = query.lower()
    matches = []
    for code, desc in ALL_CATEGORIES.items():
        if query in code.lower() or query in desc.lower():
            matches.append((code, desc, CATEGORY_GROUP.get(code, "")))
    return sorted(matches)


def cmd_topics(args):
    db_path = _db_path(args)

    from db import init_db, get_categories, add_categories, remove_categories, seed_taxonomy
    init_db(db_path)
    seed_taxonomy(db_path)

    categories = get_categories(db_path, enabled_only=True)

    if args.topics_cmd == "add":
        to_add = [c.strip() for c in args.categories]
        valid, invalid = [], []
        for cat in to_add:
            if not is_valid_category(cat):
                invalid.append(cat)
            else:
                valid.append(cat)
        descs = {cat: ALL_CATEGORIES.get(cat, "") for cat in valid}
        added, existed = add_categories(valid, descs, db_path) if valid else ([], [])
        for c in added:
            print(f"  ✅ Enabled: {c} ({ALL_CATEGORIES.get(c, '')})")
        for c in existed:
            print(f"  ℹ️  Already enabled: {c}")
        for c in invalid:
            print(f"  ❌ Invalid category: {c}")
            matches = search_categories(c)
            if matches:
                print(f"     Did you mean: {', '.join(m[0] for m in matches[:5])}")

    elif args.topics_cmd == "list":
        if not categories:
            print("  No categories enabled.")
            print("  Browse:  akb topics browse")
            print("  Add:     akb topics add cs.AI cs.CV cs.LG")
        else:
            print(f"  {len(categories)} category(ies) enabled:\n")
            for cat in categories:
                desc = cat["description"] or ALL_CATEGORIES.get(cat["code"], "")
                group = cat["group_name"] or CATEGORY_GROUP.get(cat["code"], "")
                print(f"    {cat['code']:<22} {desc}  [{group}]")

    elif args.topics_cmd == "delete":
        to_del = [c.strip() for c in args.categories]
        removed, not_found = remove_categories(to_del, db_path)
        for c in removed:
            print(f"  ✅ Disabled: {c}")
        for c in not_found:
            print(f"  ❌ Not enabled: {c}")

    elif args.topics_cmd == "browse":
        query = (args.filter or "").strip().lower()
        all_cats = get_categories(db_path, enabled_only=False)
        enabled_set = set(c["code"] for c in all_cats if c["enabled"])

        if query:
            matches = [c for c in all_cats if query in c["code"].lower() or query in c["description"].lower() or query in c["group_name"].lower()]
            if not matches:
                print(f"  No categories match '{query}'")
                return
            print(f"  Categories matching '{query}':\n")
            cur_group = ""
            for c in matches:
                if c["group_name"] != cur_group:
                    print(f"\n  {c['group_name']}")
                    cur_group = c["group_name"]
                marker = " ✅" if c["code"] in enabled_set else ""
                print(f"    {c['code']:<22} {c['description']}{marker}")
        else:
            cur_group = ""
            for c in all_cats:
                if c["group_name"] != cur_group:
                    print(f"\n  {c['group_name']}")
                    cur_group = c["group_name"]
                marker = " ✅" if c["code"] in enabled_set else ""
                print(f"    {c['code']:<22} {c['description']}{marker}")

        n = len(enabled_set)
        print(f"\n  {n} enabled / {len(all_cats)} total")
        print("  Enable:  akb categories add <code>")
        print("  Disable: akb categories delete <code>")


# ---------------------------------------------------------------------------
# ingest
# ---------------------------------------------------------------------------

def cmd_ingest(args):
    db_path = _db_path(args)
    pdf_dir = _pdf_dir(args)
    data_dir = _data_dir(args)

    from db import (init_db, insert_paper, update_paper_status, insert_chunk,
                    update_chunk_faiss_id, get_categories, get_chunks_for_paper,
                    get_unembedded_chunks, pdf_path_for)
    from arxiv_crawler import crawl_topics
    from pdf_processor import process_pdf
    from embed import embed_texts, DIM
    from faiss_index import FaissIndex

    init_db(db_path)

    categories = get_categories(db_path)
    if not categories:
        print("❌ No categories enabled. Run: akb topics add cs.AI cs.CV")
        sys.exit(1)
    category_codes = [c["code"] for c in categories]

    days_back = args.days if args.days is not None else 7
    max_results = 50

    print(f"🔍 Crawling {len(category_codes)} category(ies) for papers from the last {days_back} day(s)...")
    if args.dry_run:
        print("  [dry-run]")

    papers = crawl_topics(
        topics=category_codes,
        pdf_dir=pdf_dir,
        max_results=max_results,
        days_back=days_back,
        download_pdfs=not args.dry_run and not args.no_pdf,
        dry_run=args.dry_run,
    )

    if not papers:
        print("  No new papers found.")
    elif args.dry_run:
        print(f"\n[dry-run] Would ingest {len(papers)} papers")
        return
    else:
        ingested = 0
        for p in papers:
            arxiv_id = p["arxiv_id"]
            paper_id = insert_paper(
                db_path=db_path, arxiv_id=arxiv_id, title=p["title"],
                abstract=p.get("abstract"), categories=p.get("categories"),
                published=p.get("published"),
            )

            # Skip if already chunked
            if get_chunks_for_paper(db_path, paper_id):
                continue

            # Process PDF into chunks
            pdf = pdf_path_for(arxiv_id, data_dir)
            chunks_data = []
            if os.path.exists(pdf):
                try:
                    chunks_data = process_pdf(pdf, max_tokens=500, overlap_tokens=50)
                except Exception as e:
                    print(f"  ⚠️ PDF error {arxiv_id}: {e}")

            # Fallback to abstract
            if not chunks_data and p.get("abstract"):
                chunks_data = [{"section": "Abstract", "text": p["abstract"], "chunk_index": 0}]

            if not chunks_data:
                continue

            for c in chunks_data:
                insert_chunk(db_path, paper_id, c.get("section", ""), c.get("chunk_index", 0), c["text"])

            update_paper_status(db_path, arxiv_id, "chunked")
            ingested += 1

        print(f"  📥 {ingested} papers chunked")

    # Embed unembedded chunks
    unembedded = get_unembedded_chunks(db_path)
    if not unembedded:
        print("  ✅ All chunks embedded")
        return

    if args.dry_run:
        print(f"  [dry-run] Would embed {len(unembedded)} chunks")
        return

    print(f"  🔄 Embedding {len(unembedded)} chunks...")
    index = FaissIndex(data_dir, dim=DIM)
    index.load()

    BATCH = 100
    for i in range(0, len(unembedded), BATCH):
        batch = unembedded[i:i + BATCH]
        texts = [c["text"] for c in batch]
        vectors = embed_texts(texts)
        faiss_ids = index.add(vectors)
        for chunk, fid in zip(batch, faiss_ids):
            update_chunk_faiss_id(db_path, chunk["id"], fid)

    index.save()
    print(f"  ✅ Embedded {len(unembedded)} chunks (FAISS: {index.size} total)")


# ---------------------------------------------------------------------------
# paper
# ---------------------------------------------------------------------------

def cmd_paper(args):
    db_path = _db_path(args)
    data_dir = _data_dir(args)

    from db import init_db, get_paper, pdf_path_for
    init_db(db_path)

    paper = get_paper(db_path, args.arxiv_id)
    if not paper:
        print(f"❌ Paper not found: {args.arxiv_id}")
        sys.exit(1)

    pdf = pdf_path_for(paper["arxiv_id"], data_dir)
    has_pdf = os.path.exists(pdf)

    print(f"\n  📄 {paper['title']}")
    print(f"  ID:         {paper['arxiv_id']}")
    print(f"  Categories: {paper.get('categories', [])}")
    print(f"  Published:  {paper.get('published', '?')}")
    print(f"  Status:     {paper.get('status', '?')}")
    print(f"  PDF:        {'✅ ' + pdf if has_pdf else 'Not downloaded'}")
    print(f"  arXiv:      https://arxiv.org/abs/{paper['arxiv_id']}")

    if paper.get("abstract"):
        print(f"\n  Abstract:\n  {paper['abstract'][:500]}...")


# ---------------------------------------------------------------------------
# stats
# ---------------------------------------------------------------------------

def cmd_stats(args):
    db_path = _db_path(args)

    from db import init_db, get_stats
    init_db(db_path)

    stats = get_stats(db_path)

    print("\n  📊 ArXivKB Statistics")
    print("  ─────────────────────")
    print(f"  Papers:       {stats['papers']}")
    print(f"  Chunks:       {stats['chunks']}")
    print(f"  Categories:   {stats['categories']} enabled")


# ---------------------------------------------------------------------------
# expire
# ---------------------------------------------------------------------------

def cmd_expire(args):
    db_path = _db_path(args)
    data_dir = _data_dir(args)

    from db import init_db, get_papers_older_than, delete_paper, pdf_path_for
    init_db(db_path)

    days = args.days if args.days is not None else 90
    if days == 0:
        print("  Expiry disabled (expiry_days=0).")
        return

    old_papers = get_papers_older_than(db_path, days)
    if not old_papers:
        print(f"  No papers older than {days} days.")
        return

    print(f"  Found {len(old_papers)} paper(s) older than {days} days:")
    for p in old_papers:
        print(f"    - {p['arxiv_id']}: {p['title'][:50]} ({p.get('created_at', '?')[:10]})")

    if not args.yes and not _confirm(f"  Delete {len(old_papers)} papers?"):
        print("  Cancelled.")
        return

    deleted_pdfs = 0
    for p in old_papers:
        pdf = pdf_path_for(p["arxiv_id"], data_dir)
        if os.path.exists(pdf):
            os.remove(pdf)
            deleted_pdfs += 1
        delete_paper(db_path, p["id"])

    print(f"  ✅ Deleted {len(old_papers)} papers, {deleted_pdfs} PDFs")


def _confirm(msg: str) -> bool:
    try:
        return input(f"{msg} [y/N] ").strip().lower() == "y"
    except (EOFError, KeyboardInterrupt):
        return False


# ---------------------------------------------------------------------------
# CLI parser
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="akb", description="ArXivKB — arXiv paper manager")
    parser.add_argument("--data-dir", dest="data_dir", help="Data directory (default: ~/Downloads/ArXivKB)")

    sub = parser.add_subparsers(dest="command", help="Command")

    # topics
    tp = sub.add_parser("topics", help="Manage arXiv categories")
    tp_sub = tp.add_subparsers(dest="topics_cmd")
    tp_sub.add_parser("list", help="List enabled categories")
    browse_p = tp_sub.add_parser("browse", help="Browse all arXiv categories")
    browse_p.add_argument("filter", nargs="?", help="Filter by keyword")
    add_p = tp_sub.add_parser("add", help="Enable categories")
    add_p.add_argument("categories", nargs="+")
    del_p = tp_sub.add_parser("delete", help="Disable categories")
    del_p.add_argument("categories", nargs="+")

    # ingest
    ing = sub.add_parser("ingest", help="Crawl arXiv and download papers")
    ing.add_argument("--days", type=int, help="Days back to crawl")
    ing.add_argument("--dry-run", action="store_true")
    ing.add_argument("--no-pdf", action="store_true", help="Skip PDF downloads")

    # paper
    pp = sub.add_parser("paper", help="Show paper details")
    pp.add_argument("arxiv_id", help="arXiv ID")

    # stats
    sub.add_parser("stats", help="Show database statistics")

    # expire
    exp = sub.add_parser("expire", help="Delete old papers")
    exp.add_argument("--days", type=int, help="Delete papers older than N days")
    exp.add_argument("--yes", "-y", action="store_true", help="Skip confirmation")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    cmd_map = {
        "topics": cmd_topics,
        "ingest": cmd_ingest,
        "paper": cmd_paper,
        "stats": cmd_stats,
        "expire": cmd_expire,
    }

    fn = cmd_map.get(args.command)
    if fn:
        fn(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

### scripts/db.py

```python
"""
db.py — SQLite schema and operations for ArXivKB.

All timestamps UTC. WAL mode for concurrent reads.
Array columns (categories) stored as JSON text.
"""

import json
import os
import sqlite3
from typing import Any, Optional


DEFAULT_DATA_DIR = os.path.expanduser("~/Downloads/ArXivKB")


# ---------------------------------------------------------------------------
# Connection management
# ---------------------------------------------------------------------------

def open_db(db_path: Optional[str] = None, **kwargs) -> sqlite3.Connection:
    if db_path is None:
        db_path = os.path.join(
            os.environ.get("ARXIVKB_DATA_DIR", DEFAULT_DATA_DIR), "arxivkb.db"
        )
    conn = sqlite3.connect(db_path, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA busy_timeout=10000")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


# ---------------------------------------------------------------------------
# Schema
# ---------------------------------------------------------------------------

_SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS papers (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    arxiv_id    TEXT    UNIQUE NOT NULL,
    title       TEXT    NOT NULL,
    abstract    TEXT,
    categories  TEXT,
    published   TEXT,
    status      TEXT    DEFAULT 'new',
    created_at  TEXT    DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS chunks (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    paper_id    INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
    section     TEXT,
    chunk_index INTEGER,
    text        TEXT NOT NULL,
    faiss_id    INTEGER,
    created_at  TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE TABLE IF NOT EXISTS translations (
    paper_id    INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
    language    TEXT NOT NULL,
    abstract    TEXT NOT NULL,
    created_at  TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
    PRIMARY KEY (paper_id, language)
);

CREATE TABLE IF NOT EXISTS categories (
    code        TEXT PRIMARY KEY,
    description TEXT,
    group_name  TEXT,
    enabled     INTEGER DEFAULT 0,
    added_at    TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
);

CREATE INDEX IF NOT EXISTS idx_papers_status    ON papers(status);
CREATE INDEX IF NOT EXISTS idx_papers_published ON papers(published);
CREATE INDEX IF NOT EXISTS idx_papers_created   ON papers(created_at);
CREATE INDEX IF NOT EXISTS idx_chunks_paper_id  ON chunks(paper_id);
CREATE INDEX IF NOT EXISTS idx_chunks_faiss_id  ON chunks(faiss_id);
"""


def init_db(db_path: Optional[str] = None, **kwargs) -> None:
    conn = open_db(db_path)
    try:
        for stmt in _SCHEMA_SQL.strip().split(";"):
            stmt = stmt.strip()
            if stmt:
                conn.execute(stmt)
        conn.commit()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# JSON helpers
# ---------------------------------------------------------------------------

def _to_json(val) -> Optional[str]:
    if val is None:
        return None
    if isinstance(val, list):
        return json.dumps(val)
    return val if isinstance(val, str) else json.dumps(val)


def _from_json(val) -> Optional[list]:
    if val is None:
        return None
    if isinstance(val, list):
        return val
    try:
        parsed = json.loads(val)
        return parsed if isinstance(parsed, list) else [parsed]
    except (json.JSONDecodeError, TypeError):
        return None


def _row_to_dict(row: sqlite3.Row) -> dict:
    d = dict(row)
    for col in ("categories",):
        if col in d:
            d[col] = _from_json(d[col])
    return d


def _rows_to_dicts(rows) -> list[dict]:
    return [_row_to_dict(r) for r in rows]


# ---------------------------------------------------------------------------
# Categories
# ---------------------------------------------------------------------------

def get_categories(db_path: Optional[str] = None, enabled_only: bool = True) -> list[dict]:
    conn = open_db(db_path)
    try:
        if enabled_only:
            rows = conn.execute("SELECT code, description, group_name, enabled FROM categories WHERE enabled = 1 ORDER BY code").fetchall()
        else:
            rows = conn.execute("SELECT code, description, group_name, enabled FROM categories ORDER BY group_name, code").fetchall()
        return [{"code": r[0], "description": r[1] or "", "group_name": r[2] or "", "enabled": bool(r[3])} for r in rows]
    finally:
        conn.close()


def add_categories(codes: list[str], descriptions: dict[str, str] | None = None,
                   db_path: Optional[str] = None) -> tuple[list[str], list[str]]:
    conn = open_db(db_path)
    descs = descriptions or {}
    enabled, already = [], []
    try:
        for code in codes:
            row = conn.execute("SELECT enabled FROM categories WHERE code = ?", (code,)).fetchone()
            if row:
                if row[0]:
                    already.append(code)
                else:
                    conn.execute("UPDATE categories SET enabled = 1 WHERE code = ?", (code,))
                    enabled.append(code)
            else:
                desc = descs.get(code, "")
                conn.execute("INSERT INTO categories (code, description, enabled) VALUES (?, ?, 1)", (code, desc))
                enabled.append(code)
        conn.commit()
    finally:
        conn.close()
    return enabled, already


def remove_categories(codes: list[str], db_path: Optional[str] = None) -> tuple[list[str], list[str]]:
    conn = open_db(db_path)
    removed, not_found = [], []
    try:
        for code in codes:
            cur = conn.execute("UPDATE categories SET enabled = 0 WHERE code = ? AND enabled = 1", (code,))
            if cur.rowcount:
                removed.append(code)
            else:
                not_found.append(code)
        conn.commit()
    finally:
        conn.close()
    return removed, not_found


def seed_taxonomy(db_path: Optional[str] = None) -> int:
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from arxiv_taxonomy import ARXIV_TAXONOMY
    conn = open_db(db_path)
    inserted = 0
    try:
        for group, cats in ARXIV_TAXONOMY.items():
            for code, desc in cats.items():
                try:
                    conn.execute(
                        "INSERT INTO categories (code, description, group_name, enabled) VALUES (?, ?, ?, 0)",
                        (code, desc, group))
                    inserted += 1
                except sqlite3.IntegrityError:
                    conn.execute(
                        "UPDATE categories SET description = COALESCE(NULLIF(description,''), ?), group_name = COALESCE(NULLIF(group_name,''), ?) WHERE code = ?",
                        (desc, group, code))
        conn.commit()
    finally:
        conn.close()
    return inserted


# ---------------------------------------------------------------------------
# Papers
# ---------------------------------------------------------------------------

def insert_paper(
    db_path: str,
    arxiv_id: str,
    title: str,
    abstract: Optional[str] = None,
    categories: Optional[list[str]] = None,
    published: Optional[str] = None,
    status: str = "new",
    **kwargs,
) -> int:
    """Insert a paper. Returns existing ID if arxiv_id already present."""
    conn = open_db(db_path)
    try:
        row = conn.execute("SELECT id FROM papers WHERE arxiv_id = ?", (arxiv_id,)).fetchone()
        if row:
            return row["id"]
        conn.execute(
            "INSERT INTO papers (arxiv_id, title, abstract, categories, published, status) VALUES (?, ?, ?, ?, ?, ?)",
            (arxiv_id, title, abstract, _to_json(categories), published, status),
        )
        conn.commit()
        return conn.execute("SELECT id FROM papers WHERE arxiv_id = ?", (arxiv_id,)).fetchone()["id"]
    finally:
        conn.close()


def get_paper(db_path: str, arxiv_id: str) -> Optional[dict]:
    conn = open_db(db_path)
    try:
        row = conn.execute("SELECT * FROM papers WHERE arxiv_id = ?", (arxiv_id,)).fetchone()
        return _row_to_dict(row) if row else None
    finally:
        conn.close()


def pdf_path_for(arxiv_id: str, data_dir: str) -> str:
    """Derive PDF path: {data_dir}/pdfs/{arxiv_id}.pdf"""
    return os.path.join(os.path.expanduser(data_dir), "pdfs", f"{arxiv_id}.pdf")


def update_paper_status(db_path: str, arxiv_id: str, status: str) -> None:
    conn = open_db(db_path)
    try:
        conn.execute("UPDATE papers SET status=? WHERE arxiv_id=?", (status, arxiv_id))
        conn.commit()
    finally:
        conn.close()


def list_papers(db_path: str, status: Optional[str] = None, limit: int = 50, order_by: str = "published DESC") -> list[dict]:
    conn = open_db(db_path)
    try:
        where = "WHERE status = ?" if status else ""
        params: list[Any] = [status] if status else []
        params.append(limit)
        rows = conn.execute(f"SELECT * FROM papers {where} ORDER BY {order_by} LIMIT ?", params).fetchall()
        return _rows_to_dicts(rows)
    finally:
        conn.close()


def get_papers_older_than(db_path: str, days: int) -> list[dict]:
    conn = open_db(db_path)
    try:
        rows = conn.execute(
            "SELECT * FROM papers WHERE created_at < strftime('%Y-%m-%dT%H:%M:%SZ', 'now', ?)",
            (f"-{days} days",),
        ).fetchall()
        return _rows_to_dicts(rows)
    finally:
        conn.close()


def delete_paper(db_path: str, paper_id: int) -> None:
    conn = open_db(db_path)
    try:
        conn.execute("DELETE FROM papers WHERE id = ?", (paper_id,))
        conn.commit()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Stats
# ---------------------------------------------------------------------------

def get_stats(db_path: Optional[str] = None) -> dict:
    conn = open_db(db_path)
    try:
        papers = conn.execute("SELECT COUNT(*) FROM papers").fetchone()[0]
        chunks = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        embedded = conn.execute("SELECT COUNT(*) FROM chunks WHERE faiss_id IS NOT NULL").fetchone()[0]
        categories = conn.execute("SELECT COUNT(*) FROM categories WHERE enabled = 1").fetchone()[0]
        return {"papers": papers, "chunks": chunks, "embedded": embedded, "categories": categories}
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Chunks
# ---------------------------------------------------------------------------

def insert_chunk(db_path: str, paper_id: int, section: str, chunk_index: int, text: str, **kwargs) -> int:
    conn = open_db(db_path)
    try:
        cursor = conn.execute(
            "INSERT INTO chunks (paper_id, section, chunk_index, text) VALUES (?, ?, ?, ?)",
            (paper_id, section, chunk_index, text),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


def get_chunks_for_paper(db_path: str, paper_id: int) -> list[dict]:
    conn = open_db(db_path)
    try:
        rows = conn.execute(
            "SELECT * FROM chunks WHERE paper_id = ? ORDER BY chunk_index", (paper_id,)
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_unembedded_chunks(db_path: str) -> list[dict]:
    conn = open_db(db_path)
    try:
        rows = conn.execute(
            "SELECT c.id, c.text, p.arxiv_id, p.title FROM chunks c JOIN papers p ON c.paper_id = p.id WHERE c.faiss_id IS NULL"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def update_chunk_faiss_id(db_path: str, chunk_id: int, faiss_id: int) -> None:
    conn = open_db(db_path)
    try:
        conn.execute("UPDATE chunks SET faiss_id = ? WHERE id = ?", (faiss_id, chunk_id))
        conn.commit()
    finally:
        conn.close()


def get_chunks_by_faiss_ids(db_path: str, faiss_ids: list[int]) -> list[dict]:
    if not faiss_ids:
        return []
    conn = open_db(db_path)
    try:
        placeholders = ",".join("?" * len(faiss_ids))
        rows = conn.execute(
            f"""SELECT c.*, p.arxiv_id, p.title AS paper_title, p.published
                FROM chunks c JOIN papers p ON c.paper_id = p.id
                WHERE c.faiss_id IN ({placeholders})""",
            faiss_ids,
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()
```

### scripts/embed.py

```python
"""
embed.py — Embedding via Ollama (nomic-embed-text, 768 dimensions).

Uses the Ollama API at localhost:11434. The model is fixed —
nomic-embed-text is installed during `akb install`.
"""

import json
import time
import urllib.request

import numpy as np

OLLAMA_ENDPOINT = "http://localhost:11434/v1/embeddings"
MODEL = "nomic-embed-text"
DIM = 768


def _get_endpoint() -> str:
    return OLLAMA_ENDPOINT


def embed_texts(texts: list[str], batch_size: int = 32) -> np.ndarray:
    """Embed texts via Ollama. Returns (N, DIM) L2-normalized float32 array."""
    if not texts:
        return np.zeros((0, DIM), dtype=np.float32)

    url = _get_endpoint()
    if not url.endswith("/embeddings"):
        url += "/embeddings"

    all_vecs = []
    for i in range(0, len(texts), batch_size):
        batch = [t.replace("\x00", "")[:2500] for t in texts[i:i + batch_size]]
        payload = json.dumps({"input": batch, "model": MODEL}).encode()

        for attempt in range(5):
            try:
                req = urllib.request.Request(url, data=payload, headers={
                    "Content-Type": "application/json",
                })
                with urllib.request.urlopen(req, timeout=120) as resp:
                    data = json.loads(resp.read())
                break
            except (urllib.error.HTTPError, urllib.error.URLError, OSError) as e:
                if attempt < 4:
                    wait = 2 ** attempt
                    print(f"  [embed] Retry {attempt+1}/5: {e} (wait {wait}s)")
                    time.sleep(wait)
                else:
                    raise

        for emb in sorted(data["data"], key=lambda x: x["index"]):
            all_vecs.append(emb["embedding"])

    vecs = np.array(all_vecs, dtype=np.float32)
    # L2 normalize
    norms = np.linalg.norm(vecs, axis=1, keepdims=True)
    norms = np.where(norms == 0, 1.0, norms)
    return vecs / norms


def embed_query(query: str) -> np.ndarray:
    """Embed a single query. Returns (dim,) float32 vector."""
    return embed_texts([query])[0]


def get_dim() -> int:
    """Return embedding dimension (fixed: 768 for nomic-embed-text)."""
    return DIM
```

### scripts/faiss_index.py

```python
"""
faiss_index.py — FAISS index manager for ArXivKB.

Uses IndexFlatIP (inner product = cosine similarity on normalized vectors).
"""

import os
import numpy as np

try:
    import faiss
except ImportError:
    faiss = None


class FaissIndex:
    def __init__(self, data_dir: str, dim: int = 768):
        self.path = os.path.join(os.path.expanduser(data_dir), "faiss", "arxivkb.faiss")
        self.dim = dim
        self.index = None
        os.makedirs(os.path.dirname(self.path), exist_ok=True)

    def load(self):
        if faiss is None:
            raise ImportError("faiss-cpu required: pip install faiss-cpu")
        if os.path.exists(self.path):
            self.index = faiss.read_index(self.path)
            self.dim = self.index.d
        else:
            self.index = faiss.IndexFlatIP(self.dim)

    def add(self, vectors: np.ndarray) -> list[int]:
        """Add vectors. Returns list of FAISS IDs (sequential from current ntotal)."""
        start = self.index.ntotal
        self.index.add(vectors.astype(np.float32))
        return list(range(start, self.index.ntotal))

    def search(self, query_vec: np.ndarray, top_k: int = 10) -> list[tuple[int, float]]:
        """Search. Returns [(faiss_id, score), ...]."""
        if self.index is None or self.index.ntotal == 0:
            return []
        q = query_vec.reshape(1, -1).astype(np.float32)
        scores, ids = self.index.search(q, min(top_k, self.index.ntotal))
        return [(int(ids[0][i]), float(scores[0][i])) for i in range(len(ids[0])) if ids[0][i] >= 0]

    def save(self):
        if self.index is not None:
            faiss.write_index(self.index, self.path)

    @property
    def size(self) -> int:
        return self.index.ntotal if self.index else 0
```

### scripts/install.py

```python
#!/usr/bin/env python3
"""
install.py — Cross-platform installer for ArXivKB.

Creates data directories, SQLite DB with categories table,
installs Python dependencies, and sets up a daily cron/service
for paper ingestion.

Works on macOS and Linux. Python 3.10+ required.
"""
import subprocess
import sys
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

SCRIPT_DIR = Path(__file__).parent
DEFAULT_DATA_DIR = Path("~/Downloads/ArXivKB").expanduser()

DEFAULT_CATEGORIES = {
    "cs.AI": "Artificial Intelligence",
    "cs.CV": "Computer Vision and Pattern Recognition",
    "cs.RO": "Robotics",
    "stat.ML": "Machine Learning",
}


def run(cmd, check=True):
    print(f"  → {' '.join(cmd)}")
    return subprocess.run(cmd, check=check, capture_output=True, text=True)


def pip_install(packages):
    """Install packages using pip."""
    pip_cmd = [sys.executable, "-m", "pip", "install", "--upgrade"]
    in_venv = hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    )
    if not in_venv:
        pip_cmd.append("--user")
    pip_cmd.extend(packages)
    result = run(pip_cmd, check=False)
    if result.returncode != 0:
        # Retry without --user
        run([sys.executable, "-m", "pip", "install", "--upgrade"] + packages)


def setup_db(data_dir: Path):
    """Create SQLite DB with tables and seed default categories."""
    db_path = data_dir / "arxivkb.db"
    conn = sqlite3.connect(str(db_path))

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS papers (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            arxiv_id    TEXT    UNIQUE NOT NULL,
            title       TEXT    NOT NULL,
            abstract    TEXT,
            categories  TEXT,
            published   TEXT,
            status      TEXT    DEFAULT 'new',
            created_at  TEXT    DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
        );
        CREATE TABLE IF NOT EXISTS chunks (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            paper_id    INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
            section     TEXT,
            chunk_index INTEGER,
            text        TEXT NOT NULL,
            faiss_id    INTEGER,
            created_at  TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
        );
        CREATE TABLE IF NOT EXISTS translations (
            paper_id    INTEGER NOT NULL REFERENCES papers(id) ON DELETE CASCADE,
            language    TEXT NOT NULL,
            abstract    TEXT NOT NULL,
            created_at  TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now')),
            PRIMARY KEY (paper_id, language)
        );
        CREATE TABLE IF NOT EXISTS categories (
            code        TEXT PRIMARY KEY,
            description TEXT,
            group_name  TEXT,
            enabled     INTEGER DEFAULT 0,
            added_at    TEXT DEFAULT (strftime('%Y-%m-%dT%H:%M:%SZ', 'now'))
        );
        CREATE INDEX IF NOT EXISTS idx_papers_status    ON papers(status);
        CREATE INDEX IF NOT EXISTS idx_papers_published ON papers(published);
        CREATE INDEX IF NOT EXISTS idx_chunks_paper_id  ON chunks(paper_id);
        CREATE INDEX IF NOT EXISTS idx_chunks_faiss_id  ON chunks(faiss_id);
    """)

    # Seed default categories
    now = datetime.now(timezone.utc).isoformat()
    added = []
    for cat, desc in DEFAULT_CATEGORIES.items():
        try:
            conn.execute("INSERT INTO categories (code, description, added_at) VALUES (?, ?, ?)", (cat, desc, now))
            added.append(cat)
        except sqlite3.IntegrityError:
            pass
    conn.commit()

    total = conn.execute("SELECT COUNT(*) FROM categories").fetchone()[0]
    conn.close()

    if added:
        print(f"  Added default categories: {', '.join(added)}")
    print(f"  📊 DB: {db_path} ({total} categories)")
    return db_path


def setup_systemd_timer(script_dir: Path, python_exe: str, data_dir: Path):
    """Create systemd timer for daily crawl (Linux only)."""
    service_dir = Path("~/.config/systemd/user").expanduser()
    service_dir.mkdir(parents=True, exist_ok=True)

    cli_path = script_dir / "cli.py"
    cfg_path = data_dir / "config.json"

    service = f"""[Unit]
Description=ArXivKB daily paper ingest
After=network-online.target

[Service]
Type=oneshot
ExecStart={python_exe} {cli_path} --config {cfg_path} ingest
Environment=PYTHONUNBUFFERED=1
TimeoutStartSec=1800
"""
    timer = """[Unit]
Description=ArXivKB daily ingest timer

[Timer]
OnCalendar=*-*-* 03:00:00
Persistent=true

[Install]
WantedBy=timers.target
"""
    (service_dir / "akb-crawler.service").write_text(service)
    (service_dir / "akb-crawler.timer").write_text(timer)

    run(["systemctl", "--user", "daemon-reload"], check=False)
    run(["systemctl", "--user", "enable", "akb-crawler.timer"], check=False)
    print("  ✅ Timer enabled (daily 3 AM)")
    print("  Start now: systemctl --user start akb-crawler.service")


def setup_launchd_plist(script_dir: Path, python_exe: str, data_dir: Path):
    """Create launchd plist for daily crawl (macOS only)."""
    plist_dir = Path("~/Library/LaunchAgents").expanduser()
    plist_dir.mkdir(parents=True, exist_ok=True)

    cli_path = script_dir / "cli.py"
    cfg_path = data_dir / "config.json"
    log_path = Path("~/Library/Logs/akb-crawler.log").expanduser()

    plist = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.arxivkb.crawler</string>
    <key>ProgramArguments</key>
    <array>
        <string>{python_exe}</string>
        <string>{cli_path}</string>
        <string>--config</string>
        <string>{cfg_path}</string>
        <string>ingest</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key><integer>3</integer>
        <key>Minute</key><integer>0</integer>
    </dict>
    <key>StandardOutPath</key><string>{log_path}</string>
    <key>StandardErrorPath</key><string>{log_path}</string>
</dict>
</plist>"""
    plist_path = plist_dir / "com.arxivkb.crawler.plist"
    plist_path.write_text(plist)
    print(f"  📝 Plist: {plist_path}")
    print("  Load: launchctl load ~/Library/LaunchAgents/com.arxivkb.crawler.plist")


def main():
    print("🔧 Installing ArXivKB...\n")

    v = sys.version_info
    if v < (3, 10):
        print("❌ Python 3.10+ required")
        sys.exit(1)
    print(f"  ✅ Python {v.major}.{v.minor}\n")

    # 1. Install deps
    print("Installing Python packages...")
    pip_install(["faiss-cpu", "pdfplumber", "arxiv", "numpy", "requests", "tiktoken"])

    # 2. Create data directories
    print("\n📁 Setting up data directory...")
    DEFAULT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DEFAULT_DATA_DIR / "pdfs").mkdir(exist_ok=True)
    (DEFAULT_DATA_DIR / "faiss").mkdir(exist_ok=True)
    print(f"  📁 {DEFAULT_DATA_DIR}")

    # 3. Pull embedding model via Ollama
    print("\n🤖 Pulling embedding model (nomic-embed-text)...")
    result = run(["ollama", "pull", "nomic-embed-text"], check=False)
    if result.returncode == 0:
        print("  ✅ nomic-embed-text ready")
    else:
        print("  ⚠️  Ollama not found or pull failed — install Ollama and run: ollama pull nomic-embed-text")

    # 4. Create DB with categories
    print("\n🗄️  Database...")
    setup_db(DEFAULT_DATA_DIR)

    # 5. Set up cron
    print("\n⏰ Setting up daily crawl...")
    if sys.platform == "linux":
        setup_systemd_timer(SCRIPT_DIR, sys.executable, DEFAULT_DATA_DIR)
    elif sys.platform == "darwin":
        setup_launchd_plist(SCRIPT_DIR, sys.executable, DEFAULT_DATA_DIR)
    else:
        print("  ⚠️  Manual cron setup needed on this platform")

    # 6. Verify
    print("\n🔍 Verifying...")
    errors = []
    for mod, label in [("faiss", "faiss-cpu"), ("pdfplumber", "pdfplumber"),
                       ("arxiv", "arxiv"), ("numpy", "numpy"), ("tiktoken", "tiktoken")]:
        try:
            __import__(mod)
            print(f"  ✅ {label}")
        except ImportError:
            errors.append(label)
            print(f"  ❌ {label}")

    if errors:
        print(f"\n❌ Missing: {', '.join(errors)}")
        sys.exit(1)

    print("\n✅ ArXivKB installed!")
    print("\nManage categories:")
    print("  akb categories list")
    print("  akb categories add cs.AI cs.CV")
    print("  akb categories browse")
    print("\nRun first ingest:")
    print("  akb ingest --days 7")


if __name__ == "__main__":
    main()
```

### scripts/pdf_processor.py

```python
"""
pdf_processor.py — PDF text extraction and chunking for ArXivKB.

Uses pdfplumber for text extraction. Chunks text with configurable
token size and overlap using tiktoken for accurate token counting.
"""

import re
from typing import Optional

import pdfplumber
import tiktoken


# ---------------------------------------------------------------------------
# Token counting
# ---------------------------------------------------------------------------

_enc = None


def _get_encoder() -> tiktoken.Encoding:
    global _enc
    if _enc is None:
        _enc = tiktoken.get_encoding("cl100k_base")
    return _enc


def count_tokens(text: str) -> int:
    return len(_get_encoder().encode(text))


# ---------------------------------------------------------------------------
# Section detection
# ---------------------------------------------------------------------------

_SECTION_PATTERNS = [
    (r"^\s*abstract\s*$", "Abstract"),
    (r"^\s*\d*\.?\s*introduction\s*$", "Introduction"),
    (r"^\s*\d*\.?\s*related\s+work\s*$", "Related Work"),
    (r"^\s*\d*\.?\s*background\s*$", "Background"),
    (r"^\s*\d*\.?\s*method(?:s|ology)?\s*$", "Method"),
    (r"^\s*\d*\.?\s*(?:our\s+)?approach\s*$", "Method"),
    (r"^\s*\d*\.?\s*(?:proposed\s+)?(?:model|system|architecture|framework)\s*$", "Method"),
    (r"^\s*\d*\.?\s*experiment(?:s|al)?\s*(?:setup|results?)?\s*$", "Experiments"),
    (r"^\s*\d*\.?\s*(?:results?|evaluation)\s*(?:and\s+discussion)?\s*$", "Results"),
    (r"^\s*\d*\.?\s*discussion\s*$", "Discussion"),
    (r"^\s*\d*\.?\s*conclusion(?:s)?\s*$", "Conclusion"),
    (r"^\s*\d*\.?\s*(?:future\s+work|limitations)\s*$", "Conclusion"),
    (r"^\s*references\s*$", "References"),
    (r"^\s*\d*\.?\s*appendix\s*", "Appendix"),
]

_SKIP_SECTIONS = frozenset({"References", "Appendix", "Acknowledgements"})


def _detect_section(line: str) -> Optional[str]:
    stripped = line.strip()
    if len(stripped) < 3 or len(stripped) > 80:
        return None
    low = stripped.lower()
    for pattern, name in _SECTION_PATTERNS:
        if re.match(pattern, low):
            return name
    return None


# ---------------------------------------------------------------------------
# PDF text extraction
# ---------------------------------------------------------------------------

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract all text from a PDF using pdfplumber."""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            pages = []
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    pages.append(text)
        return "\n".join(pages)
    except Exception as e:
        print(f"[pdf] Error extracting text from {pdf_path}: {e}")
        return ""


def extract_sections(pdf_path: str) -> list[dict]:
    """
    Extract text and split into labelled sections.

    Returns:
        List of {'section': str, 'text': str}
    """
    full_text = extract_text_from_pdf(pdf_path)
    if not full_text.strip():
        return []

    sections: list[dict] = []
    current_section = "Header"
    current_lines: list[str] = []

    for line in full_text.split("\n"):
        detected = _detect_section(line)
        if detected:
            text = "\n".join(current_lines).strip()
            if text:
                sections.append({"section": current_section, "text": text})
            current_section = detected
            current_lines = []
        else:
            current_lines.append(line)

    text = "\n".join(current_lines).strip()
    if text:
        sections.append({"section": current_section, "text": text})

    return sections


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------

def chunk_text(
    text: str,
    max_tokens: int = 500,
    overlap_tokens: int = 50,
) -> list[dict]:
    """
    Split text into overlapping token-based chunks.

    Returns:
        List of {'text': str, 'token_count': int, 'chunk_index': int}
    """
    enc = _get_encoder()
    tokens = enc.encode(text)
    if not tokens:
        return []

    step = max(max_tokens - overlap_tokens, 1)
    chunks = []
    idx = 0
    start = 0

    while start < len(tokens):
        end = min(start + max_tokens, len(tokens))
        chunk_tokens = tokens[start:end]
        chunk_text = enc.decode(chunk_tokens)
        chunks.append({
            "text": chunk_text,
            "token_count": len(chunk_tokens),
            "chunk_index": idx,
        })
        idx += 1
        start += step
        if end >= len(tokens):
            break

    return chunks


def process_pdf(
    pdf_path: str,
    max_tokens: int = 500,
    overlap_tokens: int = 50,
) -> list[dict]:
    """
    Full pipeline: extract sections → skip boilerplate → chunk each section.

    Returns:
        List of {'section': str, 'text': str, 'token_count': int, 'chunk_index': int}
    """
    sections = extract_sections(pdf_path)
    if not sections:
        # Fallback: chunk the whole text
        text = extract_text_from_pdf(pdf_path)
        if not text.strip():
            print(f"[pdf] No text extracted from {pdf_path}")
            return []
        sections = [{"section": "Full Text", "text": text}]

    all_chunks: list[dict] = []
    global_idx = 0

    for sec in sections:
        if sec["section"] in _SKIP_SECTIONS:
            continue
        for chunk in chunk_text(sec["text"], max_tokens, overlap_tokens):
            all_chunks.append({
                "section": sec["section"],
                "text": chunk["text"],
                "token_count": chunk["token_count"],
                "chunk_index": global_idx,
            })
            global_idx += 1

    print(f"[pdf] {pdf_path}: {len(sections)} sections → {len(all_chunks)} chunks")
    return all_chunks
```

### scripts/search.py

```python
"""
search.py — Semantic search for ArXivKB.

Embeds query → FAISS search on chunks → group by paper → return ranked papers.
"""

from embed import embed_query, DIM
from faiss_index import FaissIndex


def search(query: str, db_path: str, data_dir: str, top_k: int = 10) -> list[dict]:
    """Semantic search over paper chunks. Returns papers ranked by best chunk score."""
    import sqlite3

    q_vec = embed_query(query)

    index = FaissIndex(data_dir, dim=DIM)
    index.load()

    if index.size == 0:
        return []

    # Search more chunks than needed, then deduplicate by paper
    results = index.search(q_vec, top_k=top_k * 5)
    if not results:
        return []

    faiss_ids = [r[0] for r in results]
    scores = {r[0]: r[1] for r in results}

    # Look up chunks → papers
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    placeholders = ",".join("?" * len(faiss_ids))
    rows = conn.execute(
        f"""SELECT c.faiss_id, p.arxiv_id, p.title, p.published
            FROM chunks c JOIN papers p ON c.paper_id = p.id
            WHERE c.faiss_id IN ({placeholders})""",
        faiss_ids,
    ).fetchall()
    conn.close()

    # Best score per paper
    paper_scores: dict[str, dict] = {}
    for r in rows:
        aid = r["arxiv_id"]
        score = scores.get(r["faiss_id"], 0)
        if aid not in paper_scores or score > paper_scores[aid]["score"]:
            paper_scores[aid] = {
                "arxiv_id": aid,
                "title": r["title"],
                "published": r["published"],
                "score": round(score, 4),
            }

    papers = sorted(paper_scores.values(), key=lambda x: x["score"], reverse=True)
    return papers[:top_k]
```

