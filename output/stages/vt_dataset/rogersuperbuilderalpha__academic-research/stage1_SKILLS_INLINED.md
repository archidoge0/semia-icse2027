---
name: academic-research
version: 1.0.0
description: Search academic papers and conduct literature reviews using OpenAlex API (free, no key needed). Use when the user needs to find scholarly papers by topic/author/DOI, explore citation chains, get structured paper metadata (title, authors, abstract, citations, DOI, open access URL), fetch full text of open access papers, or conduct automated literature reviews with theme identification and synthesis. Triggers on requests involving academic search, paper lookup, citation analysis, literature review, research synthesis, or scholarly reference gathering.
---

# Academic Research

Search 250M+ academic works via OpenAlex. No API key required.

Built by [Topanga](https://topanga.ludwitt.com) — AI Research Consultant

## Quick Start

### Search papers by topic
```bash
python3 scripts/scholar-search.py search "transformer architectures" --limit 10
```

### Search by author
```bash
python3 scripts/scholar-search.py author "Yann LeCun" --limit 5
```

### Look up by DOI
```bash
python3 scripts/scholar-search.py doi "10.1038/s41586-021-03819-2"
```

### Get citation chain (papers that cite a work)
```bash
python3 scripts/scholar-search.py citations "10.1038/s41586-021-03819-2" --direction both
```

### Deep read (fetch abstract + full text when available)
```bash
python3 scripts/scholar-search.py deep "10.1038/s41586-021-03819-2"
```

### JSON output for programmatic use
```bash
python3 scripts/scholar-search.py search "CRISPR" --json
```

## Literature Review Workflow

Automated multi-step literature review:

```bash
python3 scripts/literature-review.py "algorithmic literacy in education" --papers 30 --output review.md
```

This will:
1. Search for papers across multiple query variations
2. Deduplicate and rank by relevance + citations
3. Identify thematic clusters
4. Generate a structured synthesis in markdown

Options:
- `--papers N` — Target number of papers (default: 20)
- `--output FILE` — Write review to file (default: stdout)
- `--years 2020-2025` — Restrict publication year range
- `--json` — Output structured JSON instead of markdown

## Output Format

All search commands return structured data per paper:
- **Title** and publication year
- **Authors** (up to 5)
- **Abstract** (when available)
- **Citation count**
- **DOI**
- **Open access URL** (when available)
- **Source journal/venue**

## Tips

- OpenAlex sorts by relevance by default; use `--sort citations` for most-cited
- Combine `search` + `deep` for quick triage: search first, deep-read promising hits
- The literature review script caches results in `/tmp/litreview_cache/` to avoid re-fetching
- For full-text PDFs, pipe DOIs to your PDF extraction tool

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rogersuperbuilderalpha",
  "slug": "academic-research",
  "displayName": "Academic Research",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771467688891,
    "commit": "https://github.com/openclaw/skills/commit/dfd3dba4ad9da76aad19fd713bf3248ae8b86593"
  },
  "history": []
}
```

### scripts/literature-review.py

```python
#!/usr/bin/env python3
"""
Automated literature review workflow using OpenAlex.
Searches, deduplicates, clusters by theme, and generates a synthesis.

Built by Topanga (topanga.ludwitt.com) — AI Research Consultant
"""
import argparse
import hashlib
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import requests

BASE = "https://api.openalex.org"
MAILTO = "topanga@ludwitt.com"
CACHE_DIR = Path("/tmp/litreview_cache")


def _get(url, params=None):
    params = params or {}
    params["mailto"] = MAILTO

    # Simple disk cache
    cache_key = hashlib.md5(f"{url}{json.dumps(params, sort_keys=True)}".encode()).hexdigest()
    CACHE_DIR.mkdir(exist_ok=True)
    cache_file = CACHE_DIR / f"{cache_key}.json"
    if cache_file.exists():
        age = time.time() - cache_file.stat().st_mtime
        if age < 86400:  # 24h cache
            return json.loads(cache_file.read_text())

    for attempt in range(3):
        try:
            r = requests.get(url, params=params, timeout=20)
            if r.status_code == 429:
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            data = r.json()
            cache_file.write_text(json.dumps(data))
            return data
        except Exception as e:
            if attempt == 2:
                print(f"  Warning: {e}", file=sys.stderr)
                return None
            time.sleep(1)
    return None


def _parse_work(w):
    loc = w.get("primary_location") or {}
    source = loc.get("source") or {}
    oa = w.get("open_access") or {}

    authors = [a.get("author", {}).get("display_name", "?") for a in w.get("authorships", [])[:5]]

    abstract = None
    inv = w.get("abstract_inverted_index")
    if inv:
        try:
            words = [""] * (max(max(pos) for pos in inv.values()) + 1)
            for word, positions in inv.items():
                for p in positions:
                    words[p] = word
            abstract = " ".join(words).strip()
        except (ValueError, IndexError):
            pass

    concepts = []
    for c in w.get("concepts", []):
        if c.get("score", 0) > 0.3:
            concepts.append(c.get("display_name", ""))

    return {
        "title": w.get("display_name", "N/A"),
        "year": w.get("publication_year"),
        "authors": authors,
        "abstract": abstract,
        "citations": w.get("cited_by_count", 0),
        "doi": (w.get("doi") or "").replace("https://doi.org/", "") or None,
        "open_access": oa.get("is_oa", False),
        "oa_url": oa.get("oa_url"),
        "source_journal": source.get("display_name"),
        "concepts": concepts,
        "openalex_id": w.get("id"),
    }


def _generate_query_variations(topic):
    """Generate search variations to broaden coverage."""
    queries = [topic]
    words = topic.lower().split()

    # Add quoted exact phrase
    if len(words) > 1:
        queries.append(f'"{topic}"')

    # Split long queries into sub-concepts
    if len(words) > 4:
        mid = len(words) // 2
        queries.append(" ".join(words[:mid]))
        queries.append(" ".join(words[mid:]))

    return queries[:4]  # Cap at 4 queries


def gather_papers(topic, target_count=20, year_range=None):
    """Search multiple query variations and deduplicate."""
    queries = _generate_query_variations(topic)
    all_papers = {}
    per_query = max(target_count // len(queries) + 5, 15)

    for q in queries:
        print(f"  Searching: {q}", file=sys.stderr)
        params = {"search": q, "per_page": min(per_query, 50)}
        if year_range:
            params["filter"] = f"publication_year:{year_range}"

        data = _get(f"{BASE}/works", params)
        if not data:
            continue

        for w in data.get("results", []):
            paper = _parse_work(w)
            key = paper.get("doi") or paper.get("openalex_id") or paper["title"]
            if key not in all_papers:
                all_papers[key] = paper

    # Sort by citations and take top N
    papers = sorted(all_papers.values(), key=lambda p: p.get("citations", 0), reverse=True)
    return papers[:target_count]


def identify_themes(papers):
    """Cluster papers by concept/keyword overlap."""
    concept_counts = Counter()
    paper_concepts = {}

    for p in papers:
        concepts = p.get("concepts", [])
        if not concepts and p.get("abstract"):
            # Fallback: extract key noun phrases from abstract
            concepts = _extract_keywords(p["abstract"])
        paper_concepts[p["title"]] = concepts
        for c in concepts:
            concept_counts[c] += 1

    # Top themes = concepts appearing in 3+ papers (or top 5)
    min_count = min(3, max(1, len(papers) // 5))
    themes = [c for c, n in concept_counts.most_common(10) if n >= min_count]
    if not themes:
        themes = [c for c, _ in concept_counts.most_common(5)]

    # Assign papers to themes
    theme_papers = defaultdict(list)
    for p in papers:
        concepts = paper_concepts.get(p["title"], [])
        assigned = False
        for t in themes:
            if t in concepts:
                theme_papers[t].append(p)
                assigned = True
        if not assigned:
            theme_papers["Other"].append(p)

    return dict(theme_papers)


def _extract_keywords(text, n=5):
    """Simple keyword extraction from abstract."""
    stop = {"the", "a", "an", "in", "of", "to", "and", "for", "is", "are", "was",
            "were", "on", "at", "by", "with", "from", "or", "that", "this", "it",
            "be", "as", "has", "have", "had", "not", "but", "can", "do", "will",
            "which", "their", "its", "our", "we", "they", "been", "more", "than",
            "also", "these", "those", "may", "such", "between", "through", "both",
            "into", "each", "other", "about", "using", "used", "based", "study",
            "results", "research", "paper", "however", "data", "analysis", "method"}
    words = re.findall(r'\b[a-z]{4,}\b', text.lower())
    counts = Counter(w for w in words if w not in stop)
    return [w for w, _ in counts.most_common(n)]


def generate_synthesis_md(topic, papers, themes, year_range=None):
    """Generate a markdown literature review."""
    lines = []
    lines.append(f"# Literature Review: {topic}\n")
    lines.append(f"*Generated by academic-research skill | "
                 f"Built by [Topanga](https://topanga.ludwitt.com)*\n")

    yr = f" ({year_range})" if year_range else ""
    lines.append(f"**Scope:** {len(papers)} papers{yr} | "
                 f"**Themes identified:** {len(themes)}\n")

    # Overview
    total_cites = sum(p.get("citations", 0) for p in papers)
    years = [p["year"] for p in papers if p.get("year")]
    oa_count = sum(1 for p in papers if p.get("open_access"))

    lines.append("## Overview\n")
    lines.append(f"- **Papers analyzed:** {len(papers)}")
    if years:
        lines.append(f"- **Year range:** {min(years)}–{max(years)}")
    lines.append(f"- **Total citations:** {total_cites:,}")
    lines.append(f"- **Open access:** {oa_count}/{len(papers)} ({100*oa_count//max(len(papers),1)}%)")

    # Most cited
    top = sorted(papers, key=lambda p: p.get("citations", 0), reverse=True)[:5]
    lines.append("\n### Most Cited Works\n")
    for i, p in enumerate(top, 1):
        authors = ", ".join(p.get("authors", [])[:2])
        if len(p.get("authors", [])) > 2:
            authors += " et al."
        yr = f" ({p['year']})" if p.get("year") else ""
        doi = f" — DOI: {p['doi']}" if p.get("doi") else ""
        lines.append(f"{i}. **{p['title']}** — {authors}{yr} [{p.get('citations', 0)} citations]{doi}")

    # Themes
    lines.append("\n## Thematic Analysis\n")
    for theme, tpapers in themes.items():
        lines.append(f"### {theme.title()} ({len(tpapers)} papers)\n")
        for p in tpapers[:5]:
            authors = ", ".join(p.get("authors", [])[:2])
            if len(p.get("authors", [])) > 2:
                authors += " et al."
            yr = f" ({p['year']})" if p.get("year") else ""
            oa = "🔓" if p.get("open_access") else "🔒"
            lines.append(f"- {oa} **{p['title']}** — {authors}{yr}")
            if p.get("abstract"):
                # First sentence of abstract
                first = p["abstract"].split(". ")[0] + "."
                if len(first) < 300:
                    lines.append(f"  > {first}")
        lines.append("")

    # Bibliography
    lines.append("## Full Bibliography\n")
    for i, p in enumerate(sorted(papers, key=lambda x: x.get("year") or 0, reverse=True), 1):
        authors = ", ".join(p.get("authors", [])[:3])
        if len(p.get("authors", [])) > 3:
            authors += " et al."
        yr = f" ({p['year']})" if p.get("year") else ""
        doi = f" https://doi.org/{p['doi']}" if p.get("doi") else ""
        lines.append(f"{i}. {authors}{yr}. *{p['title']}*.{doi}")

    lines.append(f"\n---\n*{len(papers)} papers reviewed.*")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Automated literature review")
    parser.add_argument("topic", help="Research topic")
    parser.add_argument("--papers", "-n", type=int, default=20, help="Target paper count")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    parser.add_argument("--years", help="Year range, e.g. 2020-2025")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    print(f"📚 Literature review: {args.topic}", file=sys.stderr)
    print(f"   Target: {args.papers} papers", file=sys.stderr)

    # Step 1: Gather
    print("\n1️⃣  Gathering papers...", file=sys.stderr)
    papers = gather_papers(args.topic, args.papers, args.years)
    print(f"   Found {len(papers)} unique papers", file=sys.stderr)

    if not papers:
        print("❌ No papers found", file=sys.stderr)
        sys.exit(1)

    # Step 2: Theme identification
    print("2️⃣  Identifying themes...", file=sys.stderr)
    themes = identify_themes(papers)
    print(f"   {len(themes)} themes identified", file=sys.stderr)

    # Step 3: Synthesis
    print("3️⃣  Generating synthesis...", file=sys.stderr)

    if args.json:
        output = json.dumps({
            "topic": args.topic,
            "paper_count": len(papers),
            "themes": {t: [p["title"] for p in ps] for t, ps in themes.items()},
            "papers": papers,
        }, indent=2)
    else:
        output = generate_synthesis_md(args.topic, papers, themes, args.years)

    if args.output:
        Path(args.output).write_text(output)
        print(f"\n✅ Review written to {args.output}", file=sys.stderr)
    else:
        print(output)

    print(f"\n📊 Summary: {len(papers)} papers, {len(themes)} themes", file=sys.stderr)


if __name__ == "__main__":
    main()
```

### scripts/scholar-search.py

```python
#!/usr/bin/env python3
"""
Academic paper search via OpenAlex API (free, no key needed).
Part of the academic-research skill for OpenClaw.

Built by Topanga (topanga.ludwitt.com) — AI Research Consultant
"""
import argparse
import json
import sys
import time
import requests

BASE = "https://api.openalex.org"
MAILTO = "topanga@ludwitt.com"  # polite pool (faster rate limits)


def _get(url, params=None):
    params = params or {}
    params["mailto"] = MAILTO
    for attempt in range(3):
        try:
            r = requests.get(url, params=params, timeout=20)
            if r.status_code == 429:
                time.sleep(2 ** attempt)
                continue
            r.raise_for_status()
            return r.json()
        except requests.exceptions.RequestException as e:
            if attempt == 2:
                print(f"Error: {e}", file=sys.stderr)
                return None
            time.sleep(1)
    return None


def _parse_work(w):
    """Extract structured data from an OpenAlex work object."""
    loc = w.get("primary_location") or {}
    source = loc.get("source") or {}
    oa = w.get("open_access") or {}

    authors = []
    for a in w.get("authorships", [])[:5]:
        auth = a.get("author") or {}
        authors.append(auth.get("display_name", "Unknown"))

    # Get abstract from inverted index
    abstract = None
    inv = w.get("abstract_inverted_index")
    if inv:
        words = [""] * (max(max(pos) for pos in inv.values()) + 1)
        for word, positions in inv.items():
            for p in positions:
                words[p] = word
        abstract = " ".join(words).strip()

    return {
        "title": w.get("display_name", "N/A"),
        "year": w.get("publication_year"),
        "authors": authors,
        "abstract": abstract,
        "citations": w.get("cited_by_count", 0),
        "doi": (w.get("doi") or "").replace("https://doi.org/", "") or None,
        "open_access": oa.get("is_oa", False),
        "oa_url": oa.get("oa_url"),
        "landing_url": loc.get("landing_page_url"),
        "source": source.get("display_name"),
        "type": w.get("type"),
        "openalex_id": w.get("id"),
    }


def search(query, limit=10, sort="relevance", year_range=None, oa_only=False):
    """Search works by topic."""
    params = {"search": query, "per_page": min(limit, 50)}
    if sort == "citations":
        params["sort"] = "cited_by_count:desc"
    if year_range:
        params["filter"] = f"publication_year:{year_range}"
    if oa_only:
        f = params.get("filter", "")
        params["filter"] = (f + "," if f else "") + "open_access.is_oa:true"

    data = _get(f"{BASE}/works", params)
    if not data:
        return []
    return [_parse_work(w) for w in data.get("results", [])]


def search_author(name, limit=5):
    """Search for papers by a specific author."""
    # First find the author
    data = _get(f"{BASE}/authors", {"search": name, "per_page": 1})
    if not data or not data.get("results"):
        print(f"Author '{name}' not found", file=sys.stderr)
        return []

    author = data["results"][0]
    author_id = author["id"]
    print(f"Found: {author['display_name']} ({author.get('works_count', '?')} works, "
          f"h-index: {author.get('summary_stats', {}).get('h_index', '?')})", file=sys.stderr)

    # Get their works
    works = _get(f"{BASE}/works", {
        "filter": f"authorships.author.id:{author_id}",
        "sort": "cited_by_count:desc",
        "per_page": min(limit, 50),
    })
    if not works:
        return []
    return [_parse_work(w) for w in works.get("results", [])]


def lookup_doi(doi):
    """Get paper details by DOI."""
    doi = doi.strip().removeprefix("https://doi.org/")
    data = _get(f"{BASE}/works/https://doi.org/{doi}")
    if not data:
        return None
    return _parse_work(data)


def get_citations(doi, direction="cited_by", limit=10):
    """Get citation chain for a paper.
    direction: 'cited_by' (papers citing this), 'references' (papers this cites), 'both'
    """
    doi = doi.strip().removeprefix("https://doi.org/")
    work = _get(f"{BASE}/works/https://doi.org/{doi}")
    if not work:
        return {"cited_by": [], "references": []}

    result = {}
    work_id = work.get("id", "").split("/")[-1]

    if direction in ("cited_by", "both"):
        cited = _get(f"{BASE}/works", {
            "filter": f"cites:{work_id}",
            "sort": "cited_by_count:desc",
            "per_page": min(limit, 50),
        })
        result["cited_by"] = [_parse_work(w) for w in (cited or {}).get("results", [])]

    if direction in ("references", "both"):
        refs = _get(f"{BASE}/works", {
            "filter": f"cited_by:{work_id}",
            "sort": "cited_by_count:desc",
            "per_page": min(limit, 50),
        })
        result["references"] = [_parse_work(w) for w in (refs or {}).get("results", [])]

    return result


def deep_read(doi):
    """Fetch detailed paper info including abstract and full text URL."""
    paper = lookup_doi(doi)
    if not paper:
        print("Paper not found", file=sys.stderr)
        return None

    # Try Unpaywall for better PDF URL
    try:
        r = requests.get(f"https://api.unpaywall.org/v2/{paper['doi']}?email={MAILTO}", timeout=10)
        if r.status_code == 200:
            up = r.json()
            best = up.get("best_oa_location") or {}
            if best.get("url_for_pdf"):
                paper["pdf_url"] = best["url_for_pdf"]
            elif best.get("url"):
                paper["pdf_url"] = best["url"]
    except Exception:
        pass

    return paper


def _format_paper(p, idx=None):
    prefix = f"{idx}. " if idx else ""
    oa = "🔓" if p.get("open_access") else "🔒"
    year = f"({p['year']})" if p.get("year") else ""
    cites = f"[{p['citations']} citations]" if p.get("citations") else ""
    authors = ", ".join(p.get("authors", [])[:3])
    if len(p.get("authors", [])) > 3:
        authors += " et al."

    lines = [f"{prefix}{oa} {p['title']} {year} {cites}"]
    if authors:
        lines.append(f"   Authors: {authors}")
    if p.get("source"):
        lines.append(f"   Source: {p['source']}")
    if p.get("doi"):
        lines.append(f"   DOI: {p['doi']}")
    if p.get("oa_url"):
        lines.append(f"   URL: {p['oa_url']}")
    if p.get("pdf_url"):
        lines.append(f"   PDF: {p['pdf_url']}")
    if p.get("abstract"):
        ab = p["abstract"][:300] + ("..." if len(p["abstract"]) > 300 else "")
        lines.append(f"   Abstract: {ab}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Academic paper search (OpenAlex)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    sub = parser.add_subparsers(dest="cmd")

    s = sub.add_parser("search", help="Search papers by topic")
    s.add_argument("query")
    s.add_argument("--limit", "-l", type=int, default=10)
    s.add_argument("--sort", choices=["relevance", "citations"], default="relevance")
    s.add_argument("--years", help="Year range, e.g. 2020-2025")
    s.add_argument("--oa", action="store_true", help="Open access only")
    s.add_argument("--json", action="store_true")

    a = sub.add_parser("author", help="Search by author name")
    a.add_argument("name")
    a.add_argument("--limit", "-l", type=int, default=5)
    a.add_argument("--json", action="store_true")

    d = sub.add_parser("doi", help="Look up paper by DOI")
    d.add_argument("doi")
    d.add_argument("--json", action="store_true")

    c = sub.add_parser("citations", help="Get citation chain")
    c.add_argument("doi")
    c.add_argument("--direction", "-d", choices=["cited_by", "references", "both"], default="cited_by")
    c.add_argument("--limit", "-l", type=int, default=10)
    c.add_argument("--json", action="store_true")

    dp = sub.add_parser("deep", help="Deep read — full details + PDF URL")
    dp.add_argument("doi")
    dp.add_argument("--json", action="store_true")

    args = parser.parse_args()
    use_json = getattr(args, "json", False) or parser.parse_known_args()[0].json

    if args.cmd == "search":
        year_range = None
        if args.years:
            parts = args.years.split("-")
            year_range = f"{parts[0]}-{parts[1]}" if len(parts) == 2 else args.years
        results = search(args.query, args.limit, args.sort, year_range, args.oa)
        if use_json:
            print(json.dumps(results, indent=2))
        else:
            print(f"🔍 Found {len(results)} results for: {args.query}\n")
            for i, p in enumerate(results, 1):
                print(_format_paper(p, i))
                print()

    elif args.cmd == "author":
        results = search_author(args.name, args.limit)
        if use_json:
            print(json.dumps(results, indent=2))
        else:
            for i, p in enumerate(results, 1):
                print(_format_paper(p, i))
                print()

    elif args.cmd == "doi":
        paper = lookup_doi(args.doi)
        if use_json:
            print(json.dumps(paper, indent=2))
        elif paper:
            print(_format_paper(paper))
        else:
            print("❌ Not found")

    elif args.cmd == "citations":
        result = get_citations(args.doi, args.direction, args.limit)
        if use_json:
            print(json.dumps(result, indent=2))
        else:
            for dir_name, papers in result.items():
                print(f"\n{'📥' if dir_name == 'cited_by' else '📤'} {dir_name.replace('_', ' ').title()} ({len(papers)}):\n")
                for i, p in enumerate(papers, 1):
                    print(_format_paper(p, i))
                    print()

    elif args.cmd == "deep":
        paper = deep_read(args.doi)
        if use_json:
            print(json.dumps(paper, indent=2))
        elif paper:
            print(_format_paper(paper))
        else:
            print("❌ Not found")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
```

