---
name: pharmaclaw-literature-agent
description: Literature mining agent v2.0.0 for novel drug discovery: PubMed/Semantic Scholar + ClinicalTrials Phase II/III + bioRxiv preprints. Novelty scoring, phase/FDA query boosts. Best for latest breakthroughs. Searches PubMed (NCBI E-utilities) and Semantic Scholar for papers related to compounds, targets, diseases, mechanisms, reactions, and catalysts. Returns structured results with titles, authors, abstracts, DOIs, MeSH terms, citation counts, TLDR summaries, and open-access PDFs. Supports paper lookup by DOI/PMID, citation tracking, and related paper discovery. Chains from any PharmaClaw agent (compound name, target, disease) and recommends next agents based on findings. No API keys required. Triggers on literature, papers, publications, PubMed, search papers, citations, references, what's published, research on, studies about, review articles, recent papers, state of the art.
---

# Literature Agent v1.0.0

## Overview

Dual-source literature search combining PubMed (biomedical focus) and Semantic Scholar (broader CS/ML/AI coverage). Deduplicates across sources, enriches with citation metrics and TLDR summaries.

**Key capabilities:**
- PubMed search with MeSH terms, abstracts, publication types
- Semantic Scholar search with citation counts, influential citations, TLDR
- Paper lookup by DOI or PMID
- Citation tracking (who cited this paper?)
- Related paper discovery (what did this paper reference?)
- Automatic query construction from compound/target/disease inputs
- Cross-source deduplication and enrichment

## Quick Start

```bash
# Search by topic
python scripts/pubmed_search.py --query "KRAS G12C inhibitor" --max-results 5

# Search Semantic Scholar (includes ML/AI papers)
python scripts/semantic_scholar.py --query "graph neural network drug discovery"

# Full chain: compound + disease context
python scripts/chain_entry.py --input-json '{"compound": "sotorasib", "disease": "lung cancer"}'

# Look up a specific paper and find who cited it
python scripts/semantic_scholar.py --paper-id "DOI:10.1038/s41586-021-03819-2" --citations

# Recent papers only (last 3 years)
python scripts/pubmed_search.py --query "organometallic catalyst drug synthesis" --years 3
```

## Scripts

### `scripts/pubmed_search.py`
PubMed via NCBI E-utilities (public, no key required, rate limit: 3 req/sec).

```
--query <text>          Required. Search query
--max-results <N>       1-50 (default: 10)
--sort <type>           relevance | date (default: relevance)
--years <N>             Limit to last N years
```

Returns: PMID, title, authors, journal, year, DOI, abstract, MeSH terms, keywords, publication types.

### `scripts/semantic_scholar.py`
Semantic Scholar API (public, no key required, rate limit: 100 req/5 min).

```
--query <text>          Search query
--paper-id <id>         Paper ID (DOI:xxx, PMID:xxx, ArXiv:xxx)
--related               Get references of a paper (requires --paper-id)
--citations             Get papers citing a paper (requires --paper-id)
--max-results <N>       1-50 (default: 10)
--year-range <range>    e.g., "2020-2026" or "2023-"
```

Returns: title, authors, year, abstract, TLDR, citation count, influential citations, DOI, ArXiv ID, open-access PDF URL.

### `scripts/chain_entry.py`
Standard PharmaClaw chain interface. Searches both PubMed and Semantic Scholar, deduplicates, and sorts by citation impact.

Input keys: `query`, `compound`/`name`, `target`, `disease`, `mechanism`, `reaction`, `topic`, `doi`, `pmid`, `max_results`, `years`, `context`

Automatic query building: `{"compound": "aspirin", "disease": "colorectal cancer"}` → searches "aspirin colorectal cancer"

## Chaining

| From | Input | To |
|------|-------|----|
| Chemistry Query | Compound name/SMILES | **Literature** → find published studies |
| Catalyst Design | Reaction type | **Literature** → find catalyst optimization papers |
| **Literature** | Key findings | Pharmacology → validate claims |
| **Literature** | Synthesis references | Chemistry Query → retrosynthesis |
| **Literature** | Patent mentions | IP Expansion → FTO analysis |

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "cheminem",
  "slug": "pharmaclaw-literature-agent",
  "displayName": "Pharmaclaw Literature Agent",
  "latest": {
    "version": "2.0.0",
    "publishedAt": 1771989069343,
    "commit": "https://github.com/openclaw/skills/commit/c8949af4a67a1a9c3ededad0e1bba071908085ea"
  },
  "history": []
}
```

### scripts/biorxiv_search.py

```python
#!/usr/bin/env python3
&quot;&quot;&quot;bioRxiv/medRxiv Preprint Search for Latest Drug Research.

Fetches recent preprints - crucial for novel drugs ahead of peer-review.

API: https://api.biorxiv.org (public).

Usage:
    python biorxiv_search.py --query &quot;KRAS inhibitor&quot; --repo biorxiv --max-results 5
&quot;&quot;&quot;

import argparse
import json
import sys
from datetime import datetime
from urllib.parse import quote

try:
    import requests
except ImportError:
    print(json.dumps({&quot;status&quot;: &quot;error&quot;, &quot;error&quot;: &quot;requests not installed&quot;}))
    sys.exit(1)

BASE_URL = &quot;https://api.biorxiv.org&quot;
TIMEOUT = 15


def search_preprints(query: str, repo: str = &quot;biorxiv&quot;, max_results: int = 10, date_range: str = None) -> dict:
    &quot;&quot;&quot;Search bioRxiv or medRxiv.&quot;&quot;&quot;
    params = {
        &quot;query.term&quot;: query,
        &quot;format&quot;: &quot;json&quot;,
        &quot;count&quot;: min(max_results, 50),
    }
    if date_range:
        params[&quot;query.date&quot;] = date_range  # e.g., &quot;2024-01-01/2026-12-31&quot;

    try:
        resp = requests.get(f&quot;{BASE_URL}/search/{repo}/latest/0/50&quot;, params=params, timeout=TIMEOUT)
        resp.raise_for_status()
        data = resp.json()

        papers = []
        for p in data.get(&quot;collection&quot;, [])[:max_results]:
            paper = {
                &quot;title&quot;: p.get(&quot;title&quot;, &quot;&quot;),
                &quot;authors&quot;: [a.get(&quot;creator&quot;, &quot;&quot;) for a in p.get(&quot;authors&quot;, [])[:5]],
                &quot;date&quot;: p.get(&quot;date&quot;, &quot;&quot;),
                &quot;abstract&quot;: p.get(&quot;text&quot;, &quot;&quot;)[:2000],
                &quot;doi&quot;: p.get(&quot;doi&quot;, &quot;&quot;),
                &quot;doi_url&quot;: f&quot;https://doi.org/{p.get(&#x27;doi&#x27;, &#x27;&#x27;)}&quot;,
                &quot;pdf_url&quot;: f&quot;https://www.biorxiv.org/content/10.1101/{p.get(&#x27;doi&#x27;, &#x27;&#x27;).split(&#x27;.&#x27;)[-1]}.full.pdf&quot;,
                &quot;repo&quot;: repo,
            }
            papers.append(paper)

        return {
            &quot;agent&quot;: &quot;literature&quot;,
            &quot;subagent&quot;: &quot;preprints&quot;,
            &quot;version&quot;: &quot;2.0.0&quot;,
            &quot;source&quot;: f&quot;{repo.capitalize()}Xiv&quot;,
            &quot;query&quot;: query,
            &quot;total_found&quot;: len(data.get(&quot;collection&quot;, [])),
            &quot;returned&quot;: len(papers),
            &quot;papers&quot;: papers,
            &quot;status&quot;: &quot;success&quot; if papers else &quot;no_results&quot;,
        }
    except Exception as e:
        return {
            &quot;agent&quot;: &quot;literature&quot;,
            &quot;version&quot;: &quot;2.0.0&quot;,
            &quot;source&quot;: f&quot;{repo.capitalize()}Xiv&quot;,
            &quot;query&quot;: query,
            &quot;status&quot;: &quot;error&quot;,
            &quot;error&quot;: str(e),
        }


def main():
    parser = argparse.ArgumentParser(description=&quot;bioRxiv/medRxiv Search&quot;)
    parser.add_argument(&quot;--query&quot;, required=True)
    parser.add_argument(&quot;--repo&quot;, choices=[&quot;biorxiv&quot;, &quot;medrxiv&quot;], default=&quot;biorxiv&quot;)
    parser.add_argument(&quot;--max-results&quot;, type=int, default=10)
    args = parser.parse_args()

    result = search_preprints(args.query, args.repo, args.max_results)
    print(json.dumps(result, indent=2))


if __name__ == &quot;__main__&quot;:
    main()
```

### scripts/chain_entry.py

```python
#!/usr/bin/env python3
"""Chain Entry Point for Literature Agent.

Standard PharmaClaw chain interface. Accepts JSON input and searches both
PubMed and Semantic Scholar, merging results with deduplication.

Usage:
    python chain_entry.py --input-json '{"compound": "sotorasib", "context": "drug_discovery"}'
    python chain_entry.py --input-json '{"query": "KRAS G12C inhibitor resistance mechanisms", "context": "user"}'
    python chain_entry.py --input-json '{"compound": "aspirin", "target": "COX-2", "disease": "colorectal cancer"}'
    python chain_entry.py --input-json '{"doi": "10.1038/s41586-021-03819-2", "action": "citations"}'
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from pubmed_search import search_and_fetch as pubmed_search
from semantic_scholar import search_papers as s2_search, get_paper, get_related, get_citations


def build_query(input_data: dict) -> str:
    """Build a search query from structured input."""
    parts = []

    if input_data.get("query"):
        return input_data["query"]

    if input_data.get("compound") or input_data.get("name"):
        parts.append(input_data.get("compound") or input_data.get("name"))
    if input_data.get("smiles"):
        # SMILES aren't great for text search, but compound name should be provided too
        pass
    if input_data.get("target"):
        parts.append(input_data["target"])
    if input_data.get("disease"):
        parts.append(input_data["disease"])
    if input_data.get("mechanism"):
        parts.append(input_data["mechanism"])
    if input_data.get("reaction"):
        parts.append(input_data["reaction"] + " catalyst")
    if input_data.get("topic"):
        parts.append(input_data["topic"])

    return " ".join(parts) if parts else ""


def deduplicate(pubmed_papers: list, s2_papers: list) -> list:
    """Merge and deduplicate papers from both sources."""
    seen_dois = set()
    seen_pmids = set()
    seen_titles = set()
    merged = []

    # PubMed papers first (more reliable metadata)
    for p in pubmed_papers:
        doi = p.get("doi", "").lower()
        pmid = p.get("pmid", "")
        title_key = p.get("title", "").lower()[:80]

        if doi and doi in seen_dois:
            continue
        if pmid and pmid in seen_pmids:
            continue
        if title_key in seen_titles:
            continue

        p["sources"] = ["pubmed"]
        if doi:
            seen_dois.add(doi)
        if pmid:
            seen_pmids.add(pmid)
        seen_titles.add(title_key)
        merged.append(p)

    # Add S2 papers that aren't already present
    for p in s2_papers:
        doi = p.get("doi", "").lower()
        pmid = p.get("pmid", "")
        title_key = p.get("title", "").lower()[:80]

        if doi and doi in seen_dois:
            # Enrich existing entry with S2 data
            for m in merged:
                if m.get("doi", "").lower() == doi:
                    m["sources"].append("semantic_scholar")
                    m["citation_count"] = p.get("citation_count", 0)
                    m["influential_citations"] = p.get("influential_citations", 0)
                    m["tldr"] = p.get("tldr", "")
                    m["pdf_url"] = p.get("pdf_url", "")
                    break
            continue

        if pmid and pmid in seen_pmids:
            continue
        if title_key in seen_titles:
            continue

        p["sources"] = ["semantic_scholar"]
        if doi:
            seen_dois.add(doi)
        if pmid:
            seen_pmids.add(pmid)
        seen_titles.add(title_key)
        merged.append(p)

    return merged


def chain_run(input_data: dict) -> dict:
    """Route input to appropriate literature search workflow."""
    context = input_data.get("context", "user")
    max_results = input_data.get("max_results", 10)
    years = input_data.get("years")

    # Handle specific paper lookups
    if input_data.get("doi"):
        paper_id = f"DOI:{input_data['doi']}"
        action = input_data.get("action", "details")
        if action == "citations":
            return get_citations(paper_id, max_results)
        elif action == "related":
            return get_related(paper_id, max_results)
        else:
            return get_paper(paper_id)

    if input_data.get("pmid"):
        paper_id = f"PMID:{input_data['pmid']}"
        return get_paper(paper_id)

    # Build search query
    query = build_query(input_data)
    if not query:
        return {
            "agent": "literature",
            "version": "1.0.0",
            "status": "error",
            "error": "No search query could be constructed. Provide 'query', 'compound', 'target', 'disease', or 'topic'.",
        }

    # Search both sources
    pubmed_results = pubmed_search(query, max_results, "relevance", years)
    s2_results = s2_search(query, max_results)

    pubmed_papers = pubmed_results.get("papers", [])
    s2_papers = s2_results.get("papers", [])

    # Merge and deduplicate
    merged = deduplicate(pubmed_papers, s2_papers)

    # Sort by citation count (if available), then year
    merged.sort(key=lambda p: (p.get("citation_count", 0), p.get("year", "0")), reverse=True)

    # Determine recommended next agents
    recommend_next = set()
    if any("drug" in (p.get("title", "") + " " + " ".join(p.get("mesh_terms", []))).lower() for p in merged[:5]):
        recommend_next.add("pharmacology")
    if any("synth" in (p.get("title", "") + " " + p.get("abstract", "")).lower() for p in merged[:5]):
        recommend_next.update(["chemistry-query", "catalyst-design"])
    if any("patent" in (p.get("title", "") + " " + p.get("abstract", "")).lower() for p in merged[:5]):
        recommend_next.add("ip-expansion")
    if any("adverse" in (p.get("title", "") + " " + p.get("abstract", "")).lower() for p in merged[:5]):
        recommend_next.add("market-intel")

    return {
        "agent": "literature",
        "version": "1.0.0",
        "context": context,
        "query": query,
        "status": "success" if merged else "no_results",
        "pubmed_total": pubmed_results.get("total_found", 0),
        "s2_total": s2_results.get("total_found", 0),
        "returned": len(merged),
        "papers": merged[:max_results],
        "recommend_next": sorted(recommend_next) if recommend_next else ["chemistry-query", "pharmacology"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def main():
    parser = argparse.ArgumentParser(description="Literature Agent - Chain Entry")
    parser.add_argument("--input-json", required=True, help="JSON input string")
    args = parser.parse_args()

    try:
        input_data = json.loads(args.input_json)
    except json.JSONDecodeError as e:
        print(json.dumps({"agent": "literature", "status": "error", "error": f"Invalid JSON: {e}"}))
        sys.exit(1)

    result = chain_run(input_data)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/chain_entry_v2.py

```python
#!/usr/bin/env python3
&quot;&quot;&quot;Chain Entry Point for Literature Agent v2.0.0 - Novel Drug Focus.

Fuses PubMed, Semantic Scholar, ClinicalTrials.gov, bioRxiv.
Novelty scoring, auto-query boosts for phase/FDA/novel.

Usage same as v1.
&quot;&quot;&quot;

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from pubmed_search import search_and_fetch as pubmed_search
from semantic_scholar import search_papers as s2_search, get_paper, get_related, get_citations
from clinicaltrials_search import search_trials as clinical_search
from biorxiv_search import search_preprints as preprint_search


def build_query(input_data: dict) -> str:
    parts = []

    if input_data.get(&quot;query&quot;):
        query = input_data[&quot;query&quot;]
    else:
        if input_data.get(&quot;compound&quot;) or input_data.get(&quot;name&quot;):
            parts.append(input_data.get(&quot;compound&quot;) or input_data.get(&quot;name&quot;))
        if input_data.get(&quot;target&quot;):
            parts.append(input_data[&quot;target&quot;])
        if input_data.get(&quot;disease&quot;):
            parts.append(input_data[&quot;disease&quot;])
        if input_data.get(&quot;mechanism&quot;):
            parts.append(input_data[&quot;mechanism&quot;])
        if input_data.get(&quot;reaction&quot;):
            parts.append(input_data[&quot;reaction&quot;] + &quot; catalyst&quot;)
        if input_data.get(&quot;topic&quot;):
            parts.append(input_data[&quot;topic&quot;])
        query = &quot; &quot;.join(parts)

    # Novel drug boosts
    novel_boost = &quot; (novel OR \&quot;first-in-class\&quot; OR \&quot;phase II\&quot; OR \&quot;phase III\&quot; OR \&quot;FDA approved\&quot;)&quot;
    if input_data.get(&quot;focus&quot;) == &quot;novel&quot; or any(word in query.lower() for word in [&quot;novel&quot;, &quot;latest&quot;, &quot;new drug&quot;]):
        query += novel_boost

    return query.strip()


def calculate_novelty(p: dict, current_year: int = 2026) -> float:
    year = int(p.get(&quot;year&quot;, 1900) or p.get(&quot;date&quot;, &quot;&quot;)[:4] or 1900)
    recency = max(0, (current_year - year) / 5.0)
    recency_score = 10 * (1 - recency / 10)  # Favor recent
    cites = p.get(&quot;citation_count&quot;, p.get(&quot;influential_citations&quot;, 0))
    age = max(1, current_year - year)
    velocity_score = min(50, (cites / age) * 10)
    text = (p.get(&quot;title&quot;, &quot;&quot;) + &quot; &quot; + p.get(&quot;abstract&quot;, &quot;&quot;)).lower()
    keyword_boost = 20 if any(word in text for word in [&quot;phase ii&quot;, &quot;phase iii&quot;, &quot;fda&quot;, &quot;novel&quot;, &quot;first-in-class&quot;]) else 0
    trial_boost = 20 if p.get(&quot;nct&quot;) else 0
    preprint_boost = 10 if p.get(&quot;repo&quot;) else 0
    return recency_score + velocity_score + keyword_boost + trial_boost + preprint_boost


def deduplicate(all_papers: list) -> list:
    seen = set()
    merged = []
    for p in all_papers:
        key = (p.get(&quot;doi&quot;, &quot;&quot;).lower(), p.get(&quot;pmid&quot;, &quot;&quot;), p.get(&quot;nct&quot;, &quot;&quot;), p.get(&quot;title&quot;, &quot;&quot;)[:80].lower())
        tkey = key[-1]
        if any(tkey in s for s in seen):
            continue
        seen.add(tkey)
        merged.append(p)
    return merged


def chain_run(input_data: dict) -> dict:
    context = input_data.get(&quot;context&quot;, &quot;user&quot;)
    max_results = input_data.get(&quot;max_results&quot;, 10)
    years = input_data.get(&quot;years&quot;, 3)  # Default recency

    # Specific lookups
    if input_data.get(&quot;doi&quot;):
        return get_paper(f&quot;DOI:{input_data[&#x27;doi&#x27;]}&quot;)
    if input_data.get(&quot;pmid&quot;):
        return get_paper(f&quot;PMID:{input_data[&#x27;pmid&#x27;]}&quot;)

    query = build_query(input_data)
    if not query:
        return {&quot;agent&quot;: &quot;literature&quot;, &quot;version&quot;: &quot;2.0.0&quot;, &quot;status&quot;: &quot;error&quot;, &quot;error&quot;: &quot;No query.&quot;}

    # Multi-source search
    pubmed_res = pubmed_search(query, max_results//2, &quot;relevance&quot;, years)
    s2_res = s2_search(query, max_results//2)
    trials_res = clinical_search(query, max_results//4, &quot;2,3,4&quot;)
    preprints_res = preprint_search(query, &quot;biorxiv&quot;, max_results//4)

    all_papers = (pubmed_res.get(&quot;papers&quot;, []) + 
                  s2_res.get(&quot;papers&quot;, []) + 
                  trials_res.get(&quot;trials&quot;, []) + 
                  preprints_res.get(&quot;papers&quot;, []))

    merged = deduplicate(all_papers)

    # Novelty scoring & sort
    for p in merged:
        p[&quot;novelty_score&quot;] = calculate_novelty(p)
    merged.sort(key=lambda p: p[&quot;novelty_score&quot;], reverse=True)
    merged = merged[:max_results]

    # Recs
    recommend_next = [&quot;pharmacology&quot;, &quot;chemistry-query&quot;]
    if any(p.get(&quot;nct&quot;) for p in merged):
        recommend_next.append(&quot;market-intel&quot;)
    if any(&quot;patent&quot; in p.get(&quot;title&quot;, &quot;&quot;).lower() for p in merged):
        recommend_next.append(&quot;ip-expansion&quot;)

    return {
        &quot;agent&quot;: &quot;literature&quot;,
        &quot;version&quot;: &quot;2.0.0&quot;,
        &quot;context&quot;: context,
        &quot;query&quot;: query,
        &quot;status&quot;: &quot;success&quot;,
        &quot;pubmed_total&quot;: pubmed_res.get(&quot;total_found&quot;, 0),
        &quot;s2_total&quot;: s2_res.get(&quot;total_found&quot;, 0),
        &quot;trials_total&quot;: trials_res.get(&quot;total_found&quot;, 0),
        &quot;preprints_total&quot;: preprints_res.get(&quot;total_found&quot;, 0),
        &quot;returned&quot;: len(merged),
        &quot;papers&quot;: merged,
        &quot;recommend_next&quot;: list(set(recommend_next)),
        &quot;timestamp&quot;: datetime.now(timezone.utc).isoformat(),
    }


def main():
    parser = argparse.ArgumentParser(description=&quot;Literature Agent v2 Chain Entry&quot;)
    parser.add_argument(&quot;--input-json&quot;, required=True)
    args = parser.parse_args()

    try:
        input_data = json.loads(args.input_json)
    except json.JSONDecodeError as e:
        print(json.dumps({&quot;agent&quot;: &quot;literature&quot;, &quot;status&quot;: &quot;error&quot;, &quot;error&quot;: str(e)}))
        sys.exit(1)

    result = chain_run(input_data)
    print(json.dumps(result, indent=2))


if __name__ == &quot;__main__&quot;:
    main()
```

### scripts/clinicaltrials_search.py

```python
#!/usr/bin/env python3
\"\"\"ClinicalTrials.gov Search for Novel Drugs.

Fetches ongoing/late-phase trials for compounds, targets, diseases. Key for novel drugs.

API: https://clinicaltrials.gov/data-api/v2/studies (public JSON).

Usage:
    python clinicaltrials_search.py --query \\\"KRAS lung cancer\\\"
    python clinicaltrials_search.py --query \\\"sotorasib\\\" --filter-phase \\\"2,3\\\"
\"\"\"

import argparse
import json
import sys
from urllib.parse import quote_plus

try:
    import requests
except ImportError:
    print(json.dumps({&quot;status&quot;: &quot;error&quot;, &quot;error&quot;: &quot;requests not installed&quot;}))
    sys.exit(1)

BASE_URL = &quot;https://clinicaltrials.gov/api/v2/studies&quot;
TIMEOUT = 15


def search_trials(query: str, max_results: int = 10, phase_filter: str = None, status_filter: str = None) -> dict:
    params = {
        &quot;query.cond&quot;: query,
        &quot;limit&quot;: min(max_results * 2, 100),  # Overfetch for filtering
        &quot;format&quot;: &quot;json&quot;,
    }
    if phase_filter:
        params[&quot;filter.phase&quot;] = phase_filter
    if status_filter:
        params[&quot;filter.overallStatus&quot;] = status_filter

    try:
        resp = requests.get(BASE_URL, params=params, timeout=TIMEOUT)
        resp.raise_for_status()
        data = resp.json()

        trials = []
        for study in data.get(&quot;studies&quot;, [])[:max_results]:
            trial = {
                &quot;nct&quot;: study.get(&quot;nctId&quot;, &quot;&quot;),
                &quot;title&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;statusSection&quot;, {}).get(&quot;briefTitle&quot;, &quot;&quot;),
                &quot;conditions&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;diseasesSection&quot;, {}).get(&quot;conditions&quot;, []),
                &quot;interventions&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;interventionsSection&quot;, {}).get(&quot;interventionNames&quot;, []),
                &quot;phase&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;designSection&quot;, {}).get(&quot;phaseCode&quot;, &quot;&quot;).title(),
                &quot;status&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;statusSection&quot;, {}).get(&quot;overallStatus&quot;, &quot;&quot;),
                &quot;sponsors&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;sponsorsSection&quot;, {}).get(&quot;leadSponsor&quot;, {}).get(&quot;name&quot;, &quot;&quot;),
                &quot;start_date&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;statusSection&quot;, {}).get(&quot;initiationDateStruct&quot;, {}).get(&quot;firstPostDateStruct&quot;, {}).get(&quot;date&quot;, &quot;&quot;),
                &quot;completion_date&quot;: study.get(&quot;protocolSection&quot;, {}).get(&quot;statusSection&quot;, {}).get(&quot;completionDateStruct&quot;, {}).get(&quot;date&quot;, &quot;&quot;),
                &quot;nct_url&quot;: f&quot;https://clinicaltrials.gov/study/{study.get(&#x27;nctId&#x27;, &#x27;&#x27;)}&quot;,
            }
            trials.append(trial)

        return {
            &quot;agent&quot;: &quot;literature&quot;,
            &quot;subagent&quot;: &quot;clinicaltrials&quot;,
            &quot;version&quot;: &quot;2.0.0&quot;,
            &quot;source&quot;: &quot;clinicaltrials.gov&quot;,
            &quot;query&quot;: query,
            &quot;total_found&quot;: len(data.get(&quot;studies&quot;, [])),
            &quot;returned&quot;: len(trials),
            &quot;trials&quot;: trials,
            &quot;status&quot;: &quot;success&quot; if trials else &quot;no_results&quot;,
        }
    except Exception as e:
        return {
            &quot;agent&quot;: &quot;literature&quot;,
            &quot;version&quot;: &quot;2.0.0&quot;,
            &quot;source&quot;: &quot;clinicaltrials.gov&quot;,
            &quot;query&quot;: query,
            &quot;status&quot;: &quot;error&quot;,
            &quot;error&quot;: str(e),
        }


def main():
    parser = argparse.ArgumentParser(description=&quot;ClinicalTrials.gov Search&quot;)
    parser.add_argument(&quot;--query&quot;, required=True, help=&quot;Search query (condition or drug)&quot;)
    parser.add_argument(&quot;--max-results&quot;, type=int, default=10)
    parser.add_argument(&quot;--filter-phase&quot;, help=&quot;Phases, e.g. &#x27;2,3&#x27;&quot;)
    parser.add_argument(&quot;--filter-status&quot;, help=&quot;Status, e.g. &#x27;RECRUITING,ACTIVE&#x27;&quot;)
    args = parser.parse_args()

    result = search_trials(args.query, args.max_results, args.filter_phase, args.filter_status)
    print(json.dumps(result, indent=2))


if __name__ == &quot;__main__&quot;:
    main()
```

### scripts/pubmed_search.py

```python
#!/usr/bin/env python3
"""PubMed Literature Search via NCBI E-utilities.

Searches PubMed for papers related to compounds, targets, diseases, or general queries.
Returns structured JSON with titles, authors, abstracts, DOIs, and MeSH terms.

Usage:
    python pubmed_search.py --query "sotorasib KRAS lung cancer"
    python pubmed_search.py --query "aspirin colorectal cancer prevention" --max-results 10
    python pubmed_search.py --query "EGFR inhibitor resistance" --sort relevance --years 5
"""

import argparse
import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from urllib.parse import quote_plus

try:
    import requests
except ImportError:
    print(json.dumps({"status": "error", "error": "requests not installed"}))
    sys.exit(1)

BASE_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
TIMEOUT = 15


def search_pubmed(query: str, max_results: int = 10, sort: str = "relevance", years: int = None) -> dict:
    """Search PubMed and return PMIDs."""
    params = {
        "db": "pubmed",
        "term": query,
        "retmax": min(max_results, 50),
        "sort": sort,
        "retmode": "json",
    }
    if years:
        params["datetype"] = "pdat"
        params["reldate"] = years * 365

    try:
        resp = requests.get(f"{BASE_URL}/esearch.fcgi", params=params, timeout=TIMEOUT)
        resp.raise_for_status()
        data = resp.json()
        result = data.get("esearchresult", {})
        return {
            "pmids": result.get("idlist", []),
            "total_found": int(result.get("count", 0)),
            "query_translation": result.get("querytranslation", query),
        }
    except Exception as e:
        return {"pmids": [], "total_found": 0, "error": str(e)}


def fetch_details(pmids: list[str]) -> list[dict]:
    """Fetch paper details for a list of PMIDs."""
    if not pmids:
        return []

    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml",
    }

    try:
        resp = requests.get(f"{BASE_URL}/efetch.fcgi", params=params, timeout=TIMEOUT)
        resp.raise_for_status()
        root = ET.fromstring(resp.text)
    except Exception as e:
        return [{"error": str(e)}]

    papers = []
    for article in root.findall(".//PubmedArticle"):
        paper = parse_article(article)
        if paper:
            papers.append(paper)

    return papers


def parse_article(article) -> dict:
    """Parse a PubmedArticle XML element into structured dict."""
    try:
        medline = article.find(".//MedlineCitation")
        art = medline.find(".//Article")

        # PMID
        pmid = medline.findtext(".//PMID", "")

        # Title
        title = art.findtext(".//ArticleTitle", "")

        # Abstract
        abstract_parts = []
        for abs_text in art.findall(".//Abstract/AbstractText"):
            label = abs_text.get("Label", "")
            text = abs_text.text or ""
            # Handle mixed content
            if abs_text.tail:
                text += abs_text.tail
            # Get all inner text
            full_text = ET.tostring(abs_text, encoding="unicode", method="text").strip()
            if label:
                abstract_parts.append(f"{label}: {full_text}")
            else:
                abstract_parts.append(full_text)
        abstract = " ".join(abstract_parts)

        # Authors
        authors = []
        for author in art.findall(".//AuthorList/Author"):
            last = author.findtext("LastName", "")
            fore = author.findtext("ForeName", "")
            if last:
                authors.append(f"{last} {fore}".strip())

        # Journal
        journal = art.findtext(".//Journal/Title", "")
        journal_abbr = art.findtext(".//Journal/ISOAbbreviation", "")

        # Date
        year = art.findtext(".//Journal/JournalIssue/PubDate/Year", "")
        month = art.findtext(".//Journal/JournalIssue/PubDate/Month", "")

        # DOI
        doi = ""
        for aid in art.findall(".//ELocationID"):
            if aid.get("EIdType") == "doi":
                doi = aid.text or ""
                break
        if not doi:
            for aid in medline.findall(".//PubmedData/ArticleIdList/ArticleId"):
                if aid.get("IdType") == "doi":
                    doi = aid.text or ""
                    break

        # MeSH terms
        mesh_terms = []
        for mesh in medline.findall(".//MeshHeadingList/MeshHeading/DescriptorName"):
            mesh_terms.append(mesh.text or "")

        # Keywords
        keywords = []
        for kw in medline.findall(".//KeywordList/Keyword"):
            keywords.append(kw.text or "")

        # Publication type
        pub_types = []
        for pt in art.findall(".//PublicationTypeList/PublicationType"):
            pub_types.append(pt.text or "")

        return {
            "pmid": pmid,
            "title": title,
            "authors": authors[:5],  # First 5 authors
            "author_count": len(authors),
            "journal": journal,
            "journal_abbr": journal_abbr,
            "year": year,
            "month": month,
            "doi": doi,
            "doi_url": f"https://doi.org/{doi}" if doi else "",
            "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "abstract": abstract[:2000],  # Truncate long abstracts
            "mesh_terms": mesh_terms[:10],
            "keywords": keywords[:10],
            "pub_types": pub_types,
        }
    except Exception as e:
        return {"error": str(e)}


def search_and_fetch(query: str, max_results: int = 10, sort: str = "relevance", years: int = None) -> dict:
    """Full search: find PMIDs then fetch details."""
    search_result = search_pubmed(query, max_results, sort, years)

    if not search_result["pmids"]:
        return {
            "agent": "literature",
            "version": "1.0.0",
            "source": "pubmed",
            "query": query,
            "total_found": search_result["total_found"],
            "papers": [],
            "status": "no_results" if not search_result.get("error") else "error",
            "error": search_result.get("error"),
        }

    papers = fetch_details(search_result["pmids"])

    return {
        "agent": "literature",
        "version": "1.0.0",
        "source": "pubmed",
        "query": query,
        "query_translation": search_result.get("query_translation"),
        "total_found": search_result["total_found"],
        "returned": len(papers),
        "papers": papers,
        "status": "success",
    }


def main():
    parser = argparse.ArgumentParser(description="PubMed Literature Search")
    parser.add_argument("--query", required=True, help="Search query")
    parser.add_argument("--max-results", type=int, default=10, help="Max papers to return (1-50)")
    parser.add_argument("--sort", choices=["relevance", "date"], default="relevance")
    parser.add_argument("--years", type=int, help="Limit to last N years")
    args = parser.parse_args()

    result = search_and_fetch(args.query, args.max_results, args.sort, args.years)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

### scripts/semantic_scholar.py

```python
#!/usr/bin/env python3
"""Semantic Scholar API Search.

Searches Semantic Scholar for papers with citation counts, influential citations,
TLDR summaries, and related papers. Complements PubMed with CS/ML/AI coverage.

No API key required (rate limit: 100 req/5 min).

Usage:
    python semantic_scholar.py --query "machine learning drug discovery"
    python semantic_scholar.py --query "graph neural networks molecular property prediction" --max-results 5
    python semantic_scholar.py --paper-id "DOI:10.1038/s41586-021-03819-2" --related
"""

import argparse
import json
import sys

try:
    import requests
except ImportError:
    print(json.dumps({"status": "error", "error": "requests not installed"}))
    sys.exit(1)

BASE_URL = "https://api.semanticscholar.org/graph/v1"
TIMEOUT = 15
FIELDS = "title,authors,year,abstract,citationCount,influentialCitationCount,publicationTypes,journal,externalIds,tldr,url,openAccessPdf"


def search_papers(query: str, max_results: int = 10, year_range: str = None) -> dict:
    """Search Semantic Scholar for papers."""
    params = {
        "query": query,
        "limit": min(max_results, 50),
        "fields": FIELDS,
    }
    if year_range:
        params["year"] = year_range

    try:
        resp = requests.get(f"{BASE_URL}/paper/search", params=params, timeout=TIMEOUT)
        resp.raise_for_status()
        data = resp.json()

        papers = []
        for p in data.get("data", []):
            papers.append(format_paper(p))

        return {
            "agent": "literature",
            "version": "1.0.0",
            "source": "semantic_scholar",
            "query": query,
            "total_found": data.get("total", 0),
            "returned": len(papers),
            "papers": papers,
            "status": "success" if papers else "no_results",
        }
    except Exception as e:
        return {
            "agent": "literature",
            "version": "1.0.0",
            "source": "semantic_scholar",
            "query": query,
            "status": "error",
            "error": str(e),
        }


def get_paper(paper_id: str) -> dict:
    """Get details for a specific paper by DOI, PMID, ArXiv ID, or S2 ID."""
    try:
        resp = requests.get(
            f"{BASE_URL}/paper/{paper_id}",
            params={"fields": FIELDS},
            timeout=TIMEOUT
        )
        resp.raise_for_status()
        return {"status": "success", "paper": format_paper(resp.json())}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def get_related(paper_id: str, max_results: int = 5) -> dict:
    """Get papers related to a given paper."""
    try:
        resp = requests.get(
            f"{BASE_URL}/paper/{paper_id}/references",
            params={"fields": FIELDS, "limit": max_results},
            timeout=TIMEOUT
        )
        resp.raise_for_status()
        data = resp.json()

        papers = []
        for item in data.get("data", []):
            cited = item.get("citedPaper", {})
            if cited and cited.get("title"):
                papers.append(format_paper(cited))

        return {
            "agent": "literature",
            "version": "1.0.0",
            "source": "semantic_scholar",
            "action": "related",
            "paper_id": paper_id,
            "papers": papers,
            "status": "success" if papers else "no_results",
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}


def get_citations(paper_id: str, max_results: int = 10) -> dict:
    """Get papers that cite a given paper."""
    try:
        resp = requests.get(
            f"{BASE_URL}/paper/{paper_id}/citations",
            params={"fields": FIELDS, "limit": max_results},
            timeout=TIMEOUT
        )
        resp.raise_for_status()
        data = resp.json()

        papers = []
        for item in data.get("data", []):
            citing = item.get("citingPaper", {})
            if citing and citing.get("title"):
                papers.append(format_paper(citing))

        return {
            "agent": "literature",
            "version": "1.0.0",
            "source": "semantic_scholar",
            "action": "citations",
            "paper_id": paper_id,
            "papers": papers,
            "status": "success" if papers else "no_results",
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}


def format_paper(p: dict) -> dict:
    """Format a Semantic Scholar paper object."""
    authors = []
    for a in (p.get("authors") or [])[:5]:
        authors.append(a.get("name", ""))

    external_ids = p.get("externalIds") or {}
    doi = external_ids.get("DOI", "")
    pmid = external_ids.get("PubMed", "")
    arxiv = external_ids.get("ArXiv", "")

    tldr = p.get("tldr")
    tldr_text = tldr.get("text", "") if isinstance(tldr, dict) else ""

    pdf = p.get("openAccessPdf")
    pdf_url = pdf.get("url", "") if isinstance(pdf, dict) else ""

    journal = p.get("journal")
    journal_name = journal.get("name", "") if isinstance(journal, dict) else ""

    return {
        "title": p.get("title", ""),
        "authors": authors,
        "author_count": len(p.get("authors") or []),
        "year": p.get("year"),
        "journal": journal_name,
        "abstract": (p.get("abstract") or "")[:2000],
        "tldr": tldr_text,
        "citation_count": p.get("citationCount", 0),
        "influential_citations": p.get("influentialCitationCount", 0),
        "doi": doi,
        "doi_url": f"https://doi.org/{doi}" if doi else "",
        "pmid": pmid,
        "pubmed_url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else "",
        "arxiv_id": arxiv,
        "arxiv_url": f"https://arxiv.org/abs/{arxiv}" if arxiv else "",
        "s2_url": p.get("url", ""),
        "pdf_url": pdf_url,
        "pub_types": p.get("publicationTypes") or [],
    }


def main():
    parser = argparse.ArgumentParser(description="Semantic Scholar Search")
    parser.add_argument("--query", help="Search query")
    parser.add_argument("--paper-id", help="Paper ID (DOI:xxx, PMID:xxx, ArXiv:xxx, or S2 ID)")
    parser.add_argument("--related", action="store_true", help="Get related papers (requires --paper-id)")
    parser.add_argument("--citations", action="store_true", help="Get citing papers (requires --paper-id)")
    parser.add_argument("--max-results", type=int, default=10)
    parser.add_argument("--year-range", help="Year range, e.g. '2020-2026' or '2023-'")
    args = parser.parse_args()

    if args.paper_id and args.related:
        result = get_related(args.paper_id, args.max_results)
    elif args.paper_id and args.citations:
        result = get_citations(args.paper_id, args.max_results)
    elif args.paper_id:
        result = get_paper(args.paper_id)
    elif args.query:
        result = search_papers(args.query, args.max_results, args.year_range)
    else:
        result = {"status": "error", "error": "Provide --query or --paper-id"}

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

