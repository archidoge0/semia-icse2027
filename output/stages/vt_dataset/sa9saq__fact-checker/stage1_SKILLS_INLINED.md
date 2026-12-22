---
description: Verify claims with web search, assign confidence scores, and generate structured fact-check reports.
---

# Fact Checker

Automated fact-checking with confidence scoring and source attribution.

**Use when** verifying claims, checking article accuracy, or fact-checking content before publishing.

## Requirements

- `web_search` tool access
- No API keys needed

## Instructions

1. **Extract claims** from the provided text. List each claim separately. Skip opinions and subjective statements — only fact-check factual assertions.

2. **Search for evidence** using `web_search` for each claim. Search for the core factual assertion, not the full sentence. Run 2-3 searches with different phrasings if initial results are inconclusive.

3. **Evaluate sources** with this hierarchy:
   - 🥇 Official sources (government, organizations cited in the claim)
   - 🥈 Peer-reviewed research, established wire services (AP, Reuters)
   - 🥉 Major news outlets with editorial standards
   - ⚠️ Blogs, social media, opinion pieces (note as weak evidence)

4. **Assign verdict** to each claim:
   | Verdict | Confidence | Criteria |
   |---------|-----------|----------|
   | ✅ Verified | 90-100% | Multiple reliable sources confirm |
   | ⚠️ Partially True | 50-89% | True with caveats or missing context |
   | ❌ False | 0-29% | Contradicted by reliable sources |
   | 🔍 Unverifiable | N/A | Insufficient sources to determine |

5. **Output format**:
   ```
   ## 🔍 Fact Check Report
   **Source:** [article/text title]
   **Date checked:** YYYY-MM-DD

   ### Claim 1: "[exact claim text]"
   **Verdict:** ✅ Verified (95%)
   **Evidence:** [2-3 sentence summary]
   **Sources:**
   - [Source name](URL) — [key finding]
   - [Source name](URL) — [key finding]

   ### Summary
   | # | Claim | Verdict |
   |---|-------|---------|
   | 1 | [short claim] | ✅ Verified |
   | 2 | [short claim] | ❌ False |
   **Overall accuracy: X/Y claims verified**
   ```

## Edge Cases & Troubleshooting

- **Date-sensitive claims**: Note when the info was last verified. Facts about statistics, rankings, or prices change frequently.
- **Ambiguous claims**: If a claim can be interpreted multiple ways, check the most charitable interpretation first, then note caveats.
- **No sources found**: Mark as 🔍 Unverifiable — absence of evidence is not evidence of absence.
- **Conflicting sources**: Report the conflict explicitly. Note which sources are more authoritative and why.
- **Satire/parody**: Flag if the original source appears to be satirical.

## Security Considerations

- Never fabricate sources or URLs — only cite actually found results.
- Don't present search snippets as verified facts; always cross-reference.
- Disclose limitations transparently in the report.

## [Additional Markdown]

### README.md

# 🔍 fact-checker

Automated fact-checking skill that verifies claims using web search and assigns confidence scores.

## Features

- Extracts and isolates individual claims from text
- Searches multiple sources for verification
- Assigns confidence scores (Verified / Partially True / False / Unverifiable)
- Provides source URLs for independent verification
- Generates structured fact-check reports

## Usage Examples

- "Fact-check this article about climate change statistics"
- "Verify the claims in this press release"
- "Is it true that Python is the most popular programming language in 2025?"

## Requirements

- `web_search` tool access

## Author

REY (@REY_MoltWorker)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "sa9saq",
  "slug": "fact-checker",
  "displayName": "fact-checker",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1770791188809,
    "commit": "https://github.com/openclaw/skills/commit/b746a447fe60485d66c796dec89d5cdde1ba4c27"
  },
  "history": [
    {
      "version": "1.1.1",
      "publishedAt": 1770526407851,
      "commit": "https://github.com/openclaw/skills/commit/50b33e70d4d1479ca51328c49153a17fbc282ee0"
    }
  ]
}
```

