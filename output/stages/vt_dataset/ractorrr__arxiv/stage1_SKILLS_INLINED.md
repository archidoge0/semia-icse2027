---
name: arxiv
description: Search, download, and summarize academic papers from arXiv. Built for AI/ML researchers.
---

# arXiv Research Assistant

Search, fetch, and analyze academic papers from arXiv.org directly from your AI assistant.

## Description

This skill enables Claude to search arXiv for academic papers, fetch paper details, download PDFs, and help you stay updated with the latest research in any field.

**Perfect for:**
- Researchers staying current with literature
- Students doing literature reviews  
- Content creators finding authoritative sources
- Interview prep with cutting-edge knowledge
- Anyone building expertise in a technical field

## Usage

### Search Papers
```
"Search arXiv for LLM security attacks"
"Find recent papers on prompt injection"
"arXiv papers about transformer architecture from 2024"
```

### Get Paper Details
```
"Get arXiv paper 2401.12345"
"Summarize this arXiv paper: [URL]"
```

### Download Papers
```
"Download the PDF for arXiv 2401.12345"
```

### Track Reading List
```
"Add this paper to my reading list"
"Show my saved papers"
"Mark paper 2401.12345 as read"
```

## Examples

**Research Query:**
> "Find the top 5 papers on LLM jailbreaking from 2025"

**Response includes:**
- Paper titles with authors
- Publication dates
- Abstracts (summarized)
- Direct PDF links
- Citation counts (if available)

**Interview Prep:**
> "What are the latest papers on AI red teaming?"

**Content Creation:**
> "Find a paper I can break down for a LinkedIn post about prompt injection"

## Configuration

No API key required - arXiv API is free and open.

Optional MongoDB integration for paper tracking:
```yaml
# In your .env
MONGODB_URI=your_connection_string
MONGODB_DB_NAME=your_database
```

## Author

Created by [Ractor](https://github.com/Ractorrr)

## [Additional Markdown]

### README.md

# arXiv Research Assistant

> **Search, download, and summarize academic papers from arXiv.org — directly from your AI assistant.**

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/ClawHub-skill-purple.svg" alt="ClawHub">
  <img src="https://img.shields.io/badge/version-1.0.1-orange.svg" alt="Version">
</p>

---

## What It Does

Your AI gains the power to explore academic research. Ask naturally, get papers instantly.

| Feature | Description |
|---------|-------------|
| **Smart Search** | Natural language queries across all arXiv categories |
| **Paper Details** | Full abstracts, authors, dates, and metadata |
| **PDF Download** | Save papers locally for offline reading |
| **Categories** | Browse by field (cs.AI, cs.CR, stat.ML, etc.) |
| **Recent Papers** | Stay updated with latest research |

---

## Quick Start

### Installation
```bash
clawhub install Ractorrr/arxiv
```

### Just Ask Your AI
```
"Search arXiv for prompt injection attacks"
"Find papers by Goodfellow on adversarial examples"
"Get details for arXiv 2403.04957"
"Download the latest LLM security papers"
"What's new in cs.CR this week?"
```

---

## Command Line Usage

```bash
# Search papers by query
python arxiv_tool.py search "LLM jailbreaking" --max 10

# Get paper details by ID
python arxiv_tool.py get 2403.04957

# Download PDF to local folder
python arxiv_tool.py download 2403.04957

# List recent papers in a category
python arxiv_tool.py recent cs.CR --days 7

# Search by author
python arxiv_tool.py search --author "Hinton" --max 5
```

---

## Example Output

```
Found 5 papers for: "prompt injection attack LLM"

┌─────────────────────────────────────────────────────────────────┐
│ Automatic and Universal Prompt Injection Attacks               │
├─────────────────────────────────────────────────────────────────┤
│ ID:        2403.04957v1                                         │
│ Authors:   Xiaogeng Liu, Zhiyuan Yu, Yizhe Zhang (+2)          │
│ Published: 2024-03-07                                           │
│ Category:  cs.AI, cs.CR                                         │
│ PDF:       https://arxiv.org/pdf/2403.04957v1                  │
└─────────────────────────────────────────────────────────────────┘

Abstract: We present a novel approach to automatic prompt 
injection that achieves universal transfer across multiple 
LLM architectures...
```

---

## Use Cases

| Who | How They Use It |
|-----|-----------------|
| **Researchers** | Literature review, finding related work |
| **Job Seekers** | Interview prep with cutting-edge papers |
| **Content Creators** | Source material for technical articles |
| **Learners** | Deep dive into any ML/AI topic |
| **Security Pros** | Track latest adversarial ML research |

---

## Configuration

### Environment Variables (Optional)
```bash
# MongoDB for paper tracking (optional)
export MONGODB_URI="mongodb+srv://..."
export MONGODB_DB_NAME="research_papers"

# Custom download directory
export ARXIV_PAPERS_DIR="./papers"
```

---

## Files

| File | Purpose |
|------|---------|
| `arxiv_tool.py` | Main CLI tool |
| `SKILL.md` | AI instructions |
| `requirements.txt` | Python dependencies |

---

## Links

- **GitHub**: [Ractorrr/arxiv-mcp](https://github.com/Ractorrr/arxiv-mcp)
- **arXiv API**: [arxiv.org/help/api](https://arxiv.org/help/api)

---

## License

MIT License — Free to use, modify, and distribute.

---

<p align="center">
  <b>Built by <a href="https://github.com/Ractorrr">Ractor</a></b>
  <br>
  <i>AI Security Researcher</i>
</p>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ractorrr",
  "slug": "arxiv",
  "displayName": "arXiv Research Assistant",
  "latest": {
    "version": "1.0.4",
    "publishedAt": 1770397716359,
    "commit": "https://github.com/openclaw/skills/commit/7e1cffb9ec148ae740f60858f027b6f39a1fbfc4"
  },
  "history": []
}
```

### arxiv_tool.py

```python
#!/usr/bin/env python3
"""
arXiv Research Assistant
Search, fetch, and analyze academic papers from arXiv.org

Usage:
    python arxiv_tool.py search "query" [--max 5] [--sort relevance|date]
    python arxiv_tool.py get <arxiv_id>
    python arxiv_tool.py download <arxiv_id> [--output ./papers/]
    python arxiv_tool.py list-saved
    python arxiv_tool.py save <arxiv_id>
"""

import arxiv
import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# Optional MongoDB integration
try:
    from pymongo import MongoClient
    MONGO_AVAILABLE = True
except ImportError:
    MONGO_AVAILABLE = False

# Configuration
MONGO_URI = os.getenv('MONGODB_URI', '')
MONGO_DB = os.getenv('MONGODB_DB_NAME', 'garud_brain')
PAPERS_DIR = os.getenv('ARXIV_PAPERS_DIR', './papers')


class ArxivAssistant:
    def __init__(self):
        self.client = arxiv.Client()
        self.db = None
        if MONGO_AVAILABLE and MONGO_URI:
            try:
                mongo_client = MongoClient(MONGO_URI)
                self.db = mongo_client[MONGO_DB]
            except Exception as e:
                print(f"Warning: MongoDB connection failed: {e}", file=sys.stderr)

    def search(self, query: str, max_results: int = 5, sort_by: str = "relevance") -> list:
        """Search arXiv for papers matching query"""
        
        sort_criterion = arxiv.SortCriterion.Relevance
        if sort_by == "date":
            sort_criterion = arxiv.SortCriterion.SubmittedDate
        
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=sort_criterion
        )
        
        results = []
        for paper in self.client.results(search):
            results.append(self._paper_to_dict(paper))
        
        return results
    
    def get_paper(self, arxiv_id: str) -> dict:
        """Get details for a specific paper by arXiv ID"""
        
        # Clean the ID
        arxiv_id = arxiv_id.replace("arXiv:", "").replace("arxiv:", "")
        if "/" not in arxiv_id and "." in arxiv_id:
            # New format: 2401.12345
            pass
        
        search = arxiv.Search(id_list=[arxiv_id])
        
        for paper in self.client.results(search):
            return self._paper_to_dict(paper, full=True)
        
        return {"error": f"Paper {arxiv_id} not found"}
    
    def download_pdf(self, arxiv_id: str, output_dir: str = None) -> str:
        """Download PDF for a paper"""
        
        output_dir = output_dir or PAPERS_DIR
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        arxiv_id = arxiv_id.replace("arXiv:", "").replace("arxiv:", "")
        search = arxiv.Search(id_list=[arxiv_id])
        
        for paper in self.client.results(search):
            filename = f"{arxiv_id.replace('/', '_')}.pdf"
            filepath = os.path.join(output_dir, filename)
            paper.download_pdf(dirpath=output_dir, filename=filename)
            return filepath
        
        return None
    
    def save_paper(self, arxiv_id: str, status: str = "to-read") -> bool:
        """Save paper to MongoDB reading list"""
        
        if self.db is None:
            print("MongoDB not configured. Paper not saved.", file=sys.stderr)
            return False
        
        paper = self.get_paper(arxiv_id)
        if "error" in paper:
            return False
        
        paper["status"] = status
        paper["saved_at"] = datetime.utcnow()
        
        self.db.papers.update_one(
            {"arxiv_id": paper["arxiv_id"]},
            {"$set": paper},
            upsert=True
        )
        return True
    
    def list_saved(self, status: str = None) -> list:
        """List saved papers from MongoDB"""
        
        if self.db is None:
            return []
        
        query = {}
        if status:
            query["status"] = status
        
        return list(self.db.papers.find(query, {"_id": 0}))
    
    def update_status(self, arxiv_id: str, status: str) -> bool:
        """Update paper status (to-read, reading, read, cited)"""
        
        if self.db is None:
            return False
        
        result = self.db.papers.update_one(
            {"arxiv_id": arxiv_id},
            {"$set": {"status": status, "updated_at": datetime.utcnow()}}
        )
        return result.modified_count > 0
    
    def _paper_to_dict(self, paper, full: bool = False) -> dict:
        """Convert arxiv.Result to dictionary"""
        
        data = {
            "arxiv_id": paper.entry_id.split("/")[-1],
            "title": paper.title,
            "authors": [str(a) for a in paper.authors[:5]],  # Limit authors
            "published": paper.published.isoformat() if paper.published else None,
            "updated": paper.updated.isoformat() if paper.updated else None,
            "categories": paper.categories,
            "primary_category": paper.primary_category,
            "pdf_url": paper.pdf_url,
            "abstract": paper.summary[:500] + "..." if len(paper.summary) > 500 else paper.summary,
        }
        
        if full:
            data["abstract"] = paper.summary
            data["authors"] = [str(a) for a in paper.authors]
            data["comment"] = paper.comment
            data["journal_ref"] = paper.journal_ref
            data["doi"] = paper.doi
            data["links"] = [{"href": l.href, "title": l.title} for l in paper.links]
        
        return data


def format_paper(paper: dict, verbose: bool = False) -> str:
    """Format paper for display"""
    
    lines = []
    lines.append(f"📄 {paper['title']}")
    lines.append(f"   ID: {paper['arxiv_id']}")
    lines.append(f"   Authors: {', '.join(paper['authors'][:3])}" + 
                 (f" (+{len(paper['authors'])-3} more)" if len(paper['authors']) > 3 else ""))
    lines.append(f"   Published: {paper['published'][:10] if paper['published'] else 'N/A'}")
    lines.append(f"   Category: {paper['primary_category']}")
    lines.append(f"   PDF: {paper['pdf_url']}")
    
    if verbose:
        lines.append(f"\n   Abstract:\n   {paper['abstract']}")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="arXiv Research Assistant")
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search for papers")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--max", type=int, default=5, help="Max results")
    search_parser.add_argument("--sort", choices=["relevance", "date"], default="relevance")
    search_parser.add_argument("--json", action="store_true", help="Output as JSON")
    search_parser.add_argument("-v", "--verbose", action="store_true", help="Show abstracts")
    
    # Get command
    get_parser = subparsers.add_parser("get", help="Get paper details")
    get_parser.add_argument("arxiv_id", help="arXiv paper ID")
    get_parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    # Download command
    dl_parser = subparsers.add_parser("download", help="Download PDF")
    dl_parser.add_argument("arxiv_id", help="arXiv paper ID")
    dl_parser.add_argument("--output", default="./papers", help="Output directory")
    
    # Save command
    save_parser = subparsers.add_parser("save", help="Save paper to reading list")
    save_parser.add_argument("arxiv_id", help="arXiv paper ID")
    save_parser.add_argument("--status", default="to-read", choices=["to-read", "reading", "read", "cited"])
    
    # List command
    list_parser = subparsers.add_parser("list", help="List saved papers")
    list_parser.add_argument("--status", help="Filter by status")
    list_parser.add_argument("--json", action="store_true", help="Output as JSON")
    
    # Update command
    update_parser = subparsers.add_parser("update", help="Update paper status")
    update_parser.add_argument("arxiv_id", help="arXiv paper ID")
    update_parser.add_argument("status", choices=["to-read", "reading", "read", "cited"])
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    assistant = ArxivAssistant()
    
    if args.command == "search":
        results = assistant.search(args.query, args.max, args.sort)
        if args.json:
            print(json.dumps(results, indent=2))
        else:
            print(f"\n🔍 Found {len(results)} papers for: \"{args.query}\"\n")
            for paper in results:
                print(format_paper(paper, args.verbose))
                print()
    
    elif args.command == "get":
        paper = assistant.get_paper(args.arxiv_id)
        if args.json:
            print(json.dumps(paper, indent=2))
        else:
            if "error" in paper:
                print(f"❌ {paper['error']}")
            else:
                print(format_paper(paper, verbose=True))
    
    elif args.command == "download":
        filepath = assistant.download_pdf(args.arxiv_id, args.output)
        if filepath:
            print(f"✅ Downloaded: {filepath}")
        else:
            print(f"❌ Failed to download paper {args.arxiv_id}")
    
    elif args.command == "save":
        if assistant.save_paper(args.arxiv_id, args.status):
            print(f"✅ Paper {args.arxiv_id} saved as '{args.status}'")
        else:
            print(f"❌ Failed to save paper")
    
    elif args.command == "list":
        papers = assistant.list_saved(args.status)
        if args.json:
            print(json.dumps(papers, indent=2, default=str))
        else:
            print(f"\n📚 Saved Papers: {len(papers)}\n")
            for paper in papers:
                status_emoji = {"to-read": "📖", "reading": "📚", "read": "✅", "cited": "📝"}.get(paper.get("status"), "📄")
                print(f"{status_emoji} [{paper.get('status', 'N/A')}] {paper.get('title', 'N/A')}")
                print(f"   ID: {paper.get('arxiv_id', 'N/A')}")
                print()
    
    elif args.command == "update":
        if assistant.update_status(args.arxiv_id, args.status):
            print(f"✅ Updated {args.arxiv_id} to '{args.status}'")
        else:
            print(f"❌ Failed to update paper")


if __name__ == "__main__":
    main()
```

### package.json

```json
{
  "name": "arxiv",
  "version": "1.0.3",
  "summary": "Search, download, and summarize academic papers from arXiv. Built for AI/ML researchers. Find papers by query, author, or category.",
  "description": "Search, download, and summarize academic papers from arXiv. Built for AI/ML researchers. Find papers by query, author, or category.",
  "shortDescription": "Search, download, and summarize academic papers from arXiv. Built for AI/ML researchers.",
  "author": "Ractor <ractor.alpha@gmail.com>",
  "repository": "https://github.com/Ractorrr/openclaw-skills",
  "keywords": [
    "arxiv",
    "research",
    "papers",
    "academic",
    "science",
    "ai",
    "machine-learning"
  ],
  "dependencies": {
    "python": ">=3.8",
    "arxiv": ">=2.0.0"
  },
  "optional_dependencies": {
    "pymongo": ">=4.0.0"
  },
  "triggers": [
    "arxiv",
    "paper",
    "research paper",
    "academic paper",
    "find papers",
    "search papers",
    "literature review"
  ]
}
```

### requirements.txt

```text
arxiv>=2.0.0
pymongo>=4.0.0
```

