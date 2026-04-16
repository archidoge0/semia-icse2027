---
name: githunt
description: Find and rank GitHub developers by location, technology, and role. Search for candidates, get scored profiles with tech stack matches, activity, and contact info.
version: 1.0.0
author: mordka
---

# GitHunt - GitHub Developer Discovery

Find top developers on GitHub by location, tech stack, and role. Get scored, ranked candidates with detailed profiles.

**Website:** https://githunt.ai

## When to Use

- Finding developers/candidates in a specific location
- Searching for developers with specific tech stacks
- Recruiting/sourcing engineers
- Building talent pipelines

## API Endpoints

Base URL: `https://api.githunt.ai/v1`

### Search Developers (Streaming) - Main Endpoint

Real-time streaming search that returns candidates as they're found. Returns **top 10 sample results** for free.

```bash
curl -N -X POST "https://api.githunt.ai/v1/rank/users/stream" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{
    "location": "berlin",
    "role": "frontend",
    "skills": ["react", "typescript"],
    "maxUsers": 100
  }'
```

**Body Parameters:**
| Param | Required | Description |
|-------|----------|-------------|
| `location` | Yes | City, country, or region (e.g., "berlin", "germany", "san francisco") |
| `role` | No | Role type (see Supported Roles below) |
| `skills` | No | Array of technology keywords to match |
| `maxUsers` | No | Max users to search (default: 100) |

### Supported Roles

| Role | Technologies Included |
|------|----------------------|
| `frontend` | react, vue, angular, svelte, typescript, css, tailwind, nextjs |
| `backend` | nodejs, python, django, flask, go, rust, java, spring, postgresql |
| `fullstack` | react, nodejs, nextjs, postgresql, typescript, graphql |
| `mobile` | react-native, flutter, swift, kotlin, ios, android |
| `devops` | docker, kubernetes, terraform, aws, azure, jenkins, github-actions |
| `data` | python, pandas, tensorflow, pytorch, spark, sql, jupyter |
| `security` | penetration, owasp, cryptography, ethical-hacking, forensics |
| `blockchain` | ethereum, solidity, web3, smart-contract, defi, nft |
| `ai` | machine-learning, pytorch, tensorflow, llm, langchain, huggingface |
| `gaming` | unity, unreal, godot, opengl, vulkan, game-engine |

### Rank Single User

Get detailed score for a specific GitHub user.

```bash
curl -X POST "https://api.githunt.ai/v1/rank/user" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "torvalds",
    "skills": ["c", "linux"]
  }'
```

## Stream Response Format

The streaming endpoint returns Server-Sent Events (SSE):

```
data: {"type": "connected", "timestamp": 1234567890}

data: {"type": "user", "data": {"login": "developer1", "name": "...", "score": 85, ...}}

data: {"type": "user", "data": {"login": "developer2", "name": "...", "score": 82, ...}}

data: {"type": "progress", "data": {"found": 10, "searched": 50}}

data: {"type": "complete", "data": {"totalCount": 150, "previewLimitReached": true, "previewLimit": 10}}
```

## User Data Fields

Each user result includes:
```json
{
  "login": "username",
  "name": "Full Name",
  "bio": "Developer bio",
  "location": "Berlin, Germany",
  "company": "@company",
  "email": "dev@example.com",
  "websiteUrl": "https://...",
  "twitterUsername": "handle",
  "isHireable": true,
  "score": 85,
  "avatarUrl": "https://avatars.githubusercontent.com/...",
  "followers": 1234,
  "repositories": 45,
  "primaryLanguage": "TypeScript",
  "languages": ["TypeScript", "Python", "Go"],
  "matchingKeywords": ["react", "typescript", "node"]
}
```

## Free vs Paid

| Feature | Free (via API) | Full Report ($19) |
|---------|----------------|-------------------|
| Results | Top 10 sample | All matched developers |
| Export | — | Excel/CSV download |
| Contact info | Limited | Full (emails, websites, socials) |
| Scoring details | Basic | Detailed breakdown |

### 💰 Get Full Report

For the complete list of all matched developers with full contact info:

1. Go to **https://githunt.ai**
2. Run your search with location + role
3. Click **"Buy Full Report"** ($19 one-time)
4. Get Excel report with all candidates

## Usage Examples

### Find React Developers in Berlin (Streaming)
```bash
curl -N -X POST "https://api.githunt.ai/v1/rank/users/stream" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{"location": "berlin", "role": "frontend"}' 2>/dev/null | \
  grep -o '{"type":"user"[^}]*}' | head -5
```

### Score a Specific Candidate
```bash
curl -s -X POST "https://api.githunt.ai/v1/rank/user" \
  -H "Content-Type: application/json" \
  -d '{"username": "sindresorhus", "skills": ["javascript", "typescript"]}' | jq
```

## Tips

1. **Be specific with location** - "san francisco" works better than "usa"
2. **Use role OR skills** - role auto-includes relevant tech keywords
3. **Streaming is real-time** - results appear as they're found
4. **Free preview = top 10** - buy full report for complete list

## [Additional Markdown]

### skill/SKILL.md

---
name: githunt
description: Find and rank GitHub developers by location, technology, and role. Search for candidates, get scored profiles with tech stack matches, activity, and contact info.
version: 1.0.0
author: mordka
---

# GitHunt - GitHub Developer Discovery

Find top developers on GitHub by location, tech stack, and role. Get scored, ranked candidates with detailed profiles.

**Website:** https://githunt.ai

## When to Use

- Finding developers/candidates in a specific location
- Searching for developers with specific tech stacks
- Recruiting/sourcing engineers
- Building talent pipelines

## API Endpoints

Base URL: `https://api.githunt.ai/v1`

### Rank Users (Main Endpoint)

Search and rank GitHub developers by location and tech stack.

```bash
curl -X POST "https://api.githunt.ai/v1/rank/users" \
  -H "Content-Type: application/json" \
  -d '{
    "location": "berlin",
    "role": "frontend",
    "skills": ["react", "typescript"],
    "maxUsers": 50
  }'
```

**Body Parameters:**
| Param | Required | Description |
|-------|----------|-------------|
| `location` | Yes | City, country, or region (e.g., "berlin", "germany", "san francisco") |
| `role` | No | Role type: "frontend", "backend", "fullstack", "devops", "mobile", "data" |
| `skills` | No | Array of technology keywords to match |
| `maxUsers` | No | Max users to return (default: 100, max: 1000) |

### Rank Users Streaming

Same as above but returns results via Server-Sent Events for real-time updates.

```bash
curl -X POST "https://api.githunt.ai/v1/rank/users/stream" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -d '{
    "location": "london",
    "skills": ["python", "django"],
    "maxUsers": 100
  }'
```

### Rank Single User

Get detailed score for a specific GitHub user.

```bash
curl -X POST "https://api.githunt.ai/v1/rank/user" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "torvalds",
    "skills": ["c", "linux"]
  }'
```

## Usage Examples

### Find React Developers in Berlin
```bash
curl -s -X POST "https://api.githunt.ai/v1/rank/users" \
  -H "Content-Type: application/json" \
  -d '{"location": "berlin", "skills": ["react", "typescript"], "maxUsers": 10}' \
  | gunzip | jq '.results[:5] | .[] | {login, name, score, location}'
```

### Find Backend Engineers in Europe
```bash
curl -s -X POST "https://api.githunt.ai/v1/rank/users" \
  -H "Content-Type: application/json" \
  -d '{"location": "europe", "role": "backend", "skills": ["go", "kubernetes"], "maxUsers": 20}' \
  | gunzip | jq '.results'
```

### Score a Specific Candidate
```bash
curl -s -X POST "https://api.githunt.ai/v1/rank/user" \
  -H "Content-Type: application/json" \
  -d '{"username": "DHH", "skills": ["ruby", "rails"]}' | jq
```

## Response Format

Results include:
```json
{
  "results": [
    {
      "login": "username",
      "name": "Full Name",
      "bio": "Developer bio",
      "location": "Berlin, Germany",
      "company": "@company",
      "email": "dev@example.com",
      "websiteUrl": "https://...",
      "twitterUsername": "handle",
      "isHireable": true,
      "score": 85,
      "followers": 1234,
      "repositories": 45,
      "primaryLanguage": "TypeScript",
      "languages": ["TypeScript", "Python", "Go"],
      "technologies": ["react", "node", "aws"],
      "avatarUrl": "https://avatars.githubusercontent.com/...",
      "scoreDetails": {
        "totalScore": 85,
        "activityScore": 9,
        "techStackScore": 8,
        "profileScore": 7,
        "matchedTechnologies": ["react", "typescript"]
      }
    }
  ],
  "totalCount": 150,
  "dataSource": "github-api"
}
```

## Scoring System

Candidates are scored 0-100 based on:

1. **Tech Stack Match** (weighted highest)
   - Languages in repos match requested skills
   - Bio/readme mentions relevant technologies
   - Smart keyword matching (e.g., "k8s" → "kubernetes")

2. **Activity Score**
   - Recent commits and contributions
   - PR and issue activity
   - Contribution calendar analysis

3. **Repository Quality**
   - Stars and forks on repos
   - Number of public repositories
   - Code quality indicators

4. **Profile Completeness**
   - Bio present
   - Hireable flag set
   - Contact info available (email, website, Twitter)

## Role Presets

Use `role` parameter for pre-configured skill sets:

| Role | Auto-includes |
|------|---------------|
| `frontend` | react, vue, angular, typescript, css |
| `backend` | node, python, java, go, rust |
| `fullstack` | react, node, typescript, postgresql |
| `devops` | kubernetes, docker, terraform, aws |
| `mobile` | swift, kotlin, react-native, flutter |
| `data` | python, sql, spark, tensorflow |

## Tips

1. **Combine location + skills** for best results
2. **Response is gzipped** - pipe through `gunzip` or use `--compressed` with curl
3. **Use streaming endpoint** for large searches (100+ users)
4. **Be specific with location** - "san francisco" works better than "usa"

## Rate Limits

- Free tier: Limited preview (first 15 results)
- Paid: Full results via githunt.ai checkout

## Integration Ideas

- **Recruiting pipeline**: Search → Filter by score → Export contacts
- **Talent mapping**: Analyze developer density by location/tech
- **Competitive intel**: Track where top talent is concentrated
- **Outreach automation**: Get emails for high-score hireable candidates


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mordka",
  "slug": "githunt",
  "displayName": "GitHunt",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769902852274,
    "commit": "https://github.com/clawdbot/skills/commit/fcd189e72fbf1effdd17bcc43a3c763b5e9c0d76"
  },
  "history": []
}
```

### scripts/githunt-search.sh

```shell
#!/bin/bash
# GitHunt Streaming Search - Find GitHub developers
# Usage: githunt-search.sh <location> [role] [skills]
#
# Roles: frontend, backend, fullstack, mobile, devops, data, security, blockchain, ai, gaming

API_URL="${GITHUNT_API_URL:-https://api.githunt.ai/v1}"

location="${1:-}"
role="${2:-}"
skills="${3:-}"

if [ -z "$location" ]; then
  echo "🔍 GitHunt - Find GitHub Developers"
  echo ""
  echo "Usage: githunt-search.sh <location> [role] [skills]"
  echo ""
  echo "Roles: frontend, backend, fullstack, mobile, devops, data, security, blockchain, ai, gaming"
  echo ""
  echo "Examples:"
  echo "  githunt-search.sh berlin frontend"
  echo "  githunt-search.sh 'san francisco' backend"
  echo "  githunt-search.sh london ai 'pytorch,transformers'"
  echo ""
  echo "Free preview shows top matches."
  echo "Full report: https://githunt.ai (\$19)"
  exit 1
fi

# Build JSON payload properly
payload="{\"location\": \"$location\", \"maxUsers\": 100"

if [ -n "$role" ]; then
  payload="$payload, \"role\": \"$role\""
fi

if [ -n "$skills" ]; then
  skills_json=$(echo "$skills" | sed 's/,/","/g' | sed 's/^/["/' | sed 's/$/"]/')
  payload="$payload, \"skills\": $skills_json"
fi

payload="$payload}"

echo "🔍 Searching for developers in '$location'..."
[ -n "$role" ] && echo "   Role: $role"
[ -n "$skills" ] && echo "   Skills: $skills"
echo ""

# Make streaming request and parse SSE
curl -s -N -X POST "$API_URL/rank/users/stream" \
  -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" \
  -H "User-Agent: OpenClaw/1.0 (githunt-skill)" \
  -d "$payload" 2>/dev/null | while IFS= read -r line; do
  
  # Skip empty lines and "data: " prefix
  if [[ "$line" == data:* ]]; then
    json="${line#data: }"
    
    type=$(echo "$json" | jq -r '.type // empty' 2>/dev/null)
    
    case "$type" in
      "user")
        echo "$json" | jq -r '
          .data | 
          "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
          "👤 \(.name // .login) (@\(.login))",
          "   📍 \(.location // "Unknown") | 🏢 \(.company // "—")",
          "   💼 Hireable: \(if .isHireable then "Yes ✓" else "No" end) | 👥 \(.followers // 0) followers",
          "",
          "   ⭐ SCORE: \(.score // 0)/100",
          "      Profile: \(.profile_score // 0) | Tech: \(.tech_stack_score // 0) | Activity: \(.activity_score // 0)",
          "      Matched: \(.matching_keywords // "—")",
          "",
          "   📊 COMMIT STATS:",
          "      Commits: \(.total_commits // 0) | PRs: \(.total_prs // 0) | Issues: \(.total_issues // 0)",
          "      Frequency: \(.commit_frequency_label // "Unknown") (\(.commits_per_month // 0)/month)",
          "      Message Quality: \(.commit_message_quality_label // "Unknown") (\(.semantic_commit_percentage // 0)% semantic)",
          "",
          "   📦 TOP REPOS:",
          ((.topRepositories // [])[:3] | to_entries | .[] |
            "      \(.value.name) ⭐\(.value.stars // 0) 🍴\(.value.forks // 0) [\(.value.language // "—")]"
          ),
          "",
          "   🔗 https://github.com/\(.login)",
          "   📧 \(.email // "—") | 🐦 \(if .twitter_username and .twitter_username != "" then "@" + .twitter_username else "—" end)",
          ""
        ' 2>/dev/null
        ;;
      "complete")
        total=$(echo "$json" | jq -r '.data.totalCount // 0' 2>/dev/null)
        preview=$(echo "$json" | jq -r '.data.previewLimit // 10' 2>/dev/null)
        echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        echo ""
        echo "📊 Found ~$total total matches (showing top $preview)"
        echo ""
        echo "💰 Want ALL candidates with full contact info?"
        echo "   Get the full report for \$19: https://githunt.ai"
        echo ""
        ;;
      "error")
        msg=$(echo "$json" | jq -r '.data.message // "Unknown error"' 2>/dev/null)
        echo "❌ Error: $msg"
        ;;
    esac
  fi
done
```

### skill/_meta.json

```json
{
  "name": "githunt",
  "version": "1.0.0",
  "description": "Find and rank GitHub developers by location, technology, and role. Search for candidates, get scored profiles with tech stack matches, activity, and contact info.",
  "author": "mordka",
  "repository": "https://github.com/mordka/githunt",
  "website": "https://githunt.ai",
  "keywords": [
    "github",
    "recruiting",
    "hr",
    "developers",
    "talent",
    "search",
    "candidates",
    "hiring",
    "sourcing"
  ],
  "category": "marketing-sales"
}
```

### skill/scripts/githunt-search.sh

```shell
#!/bin/bash
# GitHunt Search - Find GitHub developers
# Usage: githunt-search.sh <location> [skills] [limit]
#
# Examples:
#   githunt-search.sh berlin "react,typescript" 10
#   githunt-search.sh "san francisco" python
#   githunt-search.sh germany "go,kubernetes" 50

API_URL="${GITHUNT_API_URL:-https://api.githunt.ai/v1}"

location="${1:-}"
skills="${2:-}"
limit="${3:-20}"

if [ -z "$location" ]; then
  echo "Usage: githunt-search.sh <location> [skills] [limit]"
  echo ""
  echo "Examples:"
  echo "  githunt-search.sh berlin 'react,typescript' 10"
  echo "  githunt-search.sh 'san francisco' python"
  echo "  githunt-search.sh germany 'go,kubernetes' 50"
  exit 1
fi

# Build skills array for JSON
if [ -n "$skills" ]; then
  skills_json=$(echo "$skills" | sed 's/,/","/g' | sed 's/^/["/' | sed 's/$/"]/')
else
  skills_json="[]"
fi

# Build JSON payload
payload=$(cat <<EOF
{
  "location": "$location",
  "skills": $skills_json,
  "maxUsers": $limit
}
EOF
)

echo "🔍 Searching for developers in '$location'..."
[ -n "$skills" ] && echo "   Skills: $skills"
echo ""

# Make request
response=$(curl -s -X POST "$API_URL/rank/users" \
  -H "Content-Type: application/json" \
  -H "Accept-Encoding: gzip" \
  -d "$payload" --compressed 2>/dev/null)

# Check if response is valid JSON
if ! echo "$response" | jq . >/dev/null 2>&1; then
  echo "❌ API error or invalid response"
  echo "$response"
  exit 1
fi

# Pretty print results
echo "$response" | jq -r '
  "Found \(.totalCount // .results | length) developers:\n",
  (.results[:20] | .[] | 
    "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
    "👤 \(.name // .login) (@\(.login))",
    "📍 \(.location // "Unknown")",
    "⭐ Score: \(.score // "N/A")/100",
    "🏢 \(.company // "—")",
    "📧 \(.email // "—")",
    "💼 Hireable: \(if .isHireable then "Yes ✓" else "—" end)",
    "🔧 \((.technologies // .languages // [])[:5] | join(", "))",
    "🔗 https://github.com/\(.login)",
    ""
  )
'
```

