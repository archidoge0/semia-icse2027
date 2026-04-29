# attio-cli

Interact with your Attio CRM workspace via the attio-cli.

## Install

1. Clone and install the CLI:
```bash
git clone https://github.com/FroeMic/attio-cli
cd attio-cli
npm install
npm link
```

2. Set `ATTIO_API_KEY` environment variable (get it from Attio Settings > Developers > API Keys):
   - **Recommended:** Add to `~/.claude/.env` for Claude Code
   - **Alternative:** Add to `~/.bashrc` or `~/.zshrc`: `export ATTIO_API_KEY="your-api-key"`

**Repository:** https://github.com/FroeMic/attio-cli

## Commands

List objects and records:
```bash
attio object list                      # List all objects
attio record list people               # List people records
attio record list companies            # List company records
```

Work with lists (pipelines):
```bash
attio list list-all                    # List all lists
attio entry list <list-slug>           # List entries in a list
```

Get detailed info:
```bash
attio object get <object-slug>         # Get object details
attio object attributes <object-slug>  # Get object attributes
attio list attributes <list-slug>      # Get list entry attributes
```

## Generate Workspace Schema

Generate a markdown schema of your workspace for context:
```bash
bash {baseDir}/scripts/generate-schema.sh > {baseDir}/workspace.schema.md
```

This creates a reference file documenting all objects, attributes, lists, and field options in your workspace.

## Key Concepts

| Concept | Purpose | Example |
|---------|---------|---------|
| **Objects** | Base record types | People, Companies, Deals |
| **Lists** | Pipeline/workflow management | Sales Pipeline, Hiring |
| **Records** | Individual items in objects | A specific person or company |
| **Entries** | Records added to a list | A deal in the Sales Pipeline |

## API Reference

- **Base URL:** `https://api.attio.com/v2`
- **Auth:** `Authorization: Bearer $ATTIO_API_KEY`
- **Rate Limits:** 100 requests per 10 seconds per workspace

## Common API Operations

Search for a person:
```bash
curl -X POST https://api.attio.com/v2/objects/people/records/query \
  -H "Authorization: Bearer $ATTIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"filter": {"email_addresses": {"contains": "john@example.com"}}}'
```

Create a record:
```bash
curl -X POST https://api.attio.com/v2/objects/<object-slug>/records \
  -H "Authorization: Bearer $ATTIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"data": {"values": {"name": [{"value": "Record Name"}]}}}'
```

Add entry to a list:
```bash
curl -X POST https://api.attio.com/v2/lists/<list-slug>/entries \
  -H "Authorization: Bearer $ATTIO_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"data": {"parent_record_id": "<record-id>"}}'
```

## Notes

- Run `generate-schema.sh` after installing to create a workspace schema file with all your objects, lists, and field options.
- Lists are commonly used to manage pipelines (sales stages, hiring workflows, etc.).
- The CLI requires `jq` for JSON processing in schema generation.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "froemic",
  "slug": "attio-cli",
  "displayName": "Attio CRM CLI",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770230784504,
    "commit": "https://github.com/clawdbot/skills/commit/a6f517c1b1c5e4ee0cd61b137c3ee11f5b85a39c"
  },
  "history": []
}
```

### scripts/generate-schema.sh

```shell
#!/bin/bash
# Generate Attio Workspace Schema using attio-cli
# Requires: attio-cli (https://github.com/FroeMic/attio-cli), jq

set -e

# Get workspace info
workspace_slug=$(attio workspace get 2>/dev/null | jq -r '.slug // "your-workspace"')

echo "# Attio Workspace Schema"
echo ""
echo "**Workspace:** \`$workspace_slug\`"
echo "**App URL:** https://app.attio.com/$workspace_slug"
echo ""
echo "> Auto-generated workspace configuration. Use this as a reference for objects, lists, and their attributes."
echo ""
echo "---"
echo ""

echo "## Objects (Base Records)"
echo ""

# Get all objects and iterate
attio object list 2>/dev/null | jq -r '.[].api_slug' | while read -r obj; do
  [ -z "$obj" ] && continue

  title=$(attio object get "$obj" 2>/dev/null | jq -r '.singular_noun // empty')
  [ -z "$title" ] && continue

  echo "### $title (\`$obj\`)"
  echo ""
  echo "**Attributes:**"
  echo ""

  attio object attributes-with-values "$obj" 2>/dev/null | jq -r '
    .[] | select(.is_archived == false) |
    "- **\(.title)** (`\(.api_slug)`): \(.type)" +
    (if .is_required then "\n  - Required" else "" end) +
    (if .is_unique then "\n  - Unique" else "" end) +
    (if .select_options and (.select_options | length) > 0 then "\n  - Options: " + ([.select_options[] | select(.is_archived == false) | "`\(.title)`"] | join(", ")) else "" end) +
    (if .statuses and (.statuses | length) > 0 then "\n  - Statuses: " + ([.statuses[] | select(.is_archived == false) | "`\(.title)`"] | join(", ")) else "" end)
  '
  echo ""
done

echo "---"
echo ""
echo "## Lists (Pipeline Management)"
echo ""
echo "> Lists are used to manage pipelines and workflows. Each list contains entries linked to base records (People, Companies, Deals, etc.)."
echo ""

attio list list-all 2>/dev/null | jq -r '
  .[] | select(.api_slug | startswith("test_") | not) |
  "### \(.name) (`\(.api_slug)`)\n\n- **ID:** `\(.id.list_id)`\n- **Parent Object:** `\(.parent_object)`"
' | while IFS= read -r line; do
  echo "$line"

  # Extract list slug from the line
  if [[ "$line" =~ \`([a-z_0-9]+)\`\)$ ]]; then
    slug="${BASH_REMATCH[1]}"

    echo ""
    echo "**Entry Attributes:**"
    echo ""

    attio list attributes-with-values "$slug" 2>/dev/null | jq -r '
      .[] | select(.is_archived == false) | select(.api_slug | startswith("test_") | not) |
      "- **\(.title)** (`\(.api_slug)`): \(.type)" +
      (if .is_required then "\n  - Required" else "" end) +
      (if .select_options and (.select_options | length) > 0 then "\n  - Options: " + ([.select_options[] | select(.is_archived == false) | "`\(.title)`"] | join(", ")) else "" end) +
      (if .statuses and (.statuses | length) > 0 then "\n  - Statuses: " + ([.statuses[] | select(.is_archived == false) | "`\(.title)`"] | join(", ")) else "" end)
    '
    echo ""
  fi
done

echo "---"
echo ""
echo "*Generated: $(date +%Y-%m-%d)*"
```

