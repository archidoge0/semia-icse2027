# Mermaid Diagrams Skill

Generate diagrams from text using [Mermaid](https://mermaid.js.org/).

## Requirements

- `@mermaid-js/mermaid-cli` (`npm install -g @mermaid-js/mermaid-cli`)

## Usage

1. Write Mermaid syntax to a `.mmd` file
2. Run `mmdc` to render PNG/SVG
3. Return the image to the user

### Basic Command

```bash
mmdc -i input.mmd -o output.png -t dark -b transparent
```

### Options

| Flag | Description |
|---|---|
| `-i` | Input `.mmd` file |
| `-o` | Output file (`.png`, `.svg`, `.pdf`) |
| `-t` | Theme: `default`, `dark`, `forest`, `neutral` |
| `-b` | Background color (`transparent`, hex) |
| `-w` | Width in pixels (default: 800) |
| `-H` | Height in pixels |
| `-s` | Scale factor (default: 1, use 2-3 for high-res) |
| `-c` | Config JSON file for advanced theming |

### Supported Diagram Types

- **Flowchart**: `graph TD` / `graph LR`
- **Sequence**: `sequenceDiagram`
- **Class**: `classDiagram`
- **State**: `stateDiagram-v2`
- **ER**: `erDiagram`
- **Gantt**: `gantt`
- **Pie**: `pie`
- **Mindmap**: `mindmap`
- **Timeline**: `timeline`
- **Git graph**: `gitGraph`
- **Quadrant**: `quadrantChart`
- **Block**: `block-beta`

### Workflow

1. Determine the best diagram type for what the user wants
2. Write the `.mmd` file to `/tmp/mermaid-<name>.mmd`
3. Render: `mmdc -i /tmp/mermaid-<name>.mmd -o /tmp/mermaid-<name>.png -t dark -b transparent -s 2`
4. Show the image to the user via `Read` tool
5. Clean up temp files if not needed

### Example: Architecture Diagram

```mermaid
graph TD
    A[Client] -->|HTTPS| B[API Gateway]
    B --> C[Auth Service]
    B --> D[App Server]
    D --> E[(PostgreSQL)]
    D --> F[(Redis Cache)]
```

### Example: Sequence Diagram

```mermaid
sequenceDiagram
    participant U as User
    participant A as API
    participant DB as Database
    U->>A: POST /login
    A->>DB: Validate credentials
    DB-->>A: User record
    A-->>U: JWT token
```

### Tips

- Use `graph LR` for left-to-right flow, `graph TD` for top-down
- Keep node labels short — detail goes in tooltips or notes
- Use subgraphs to group related components
- For dark backgrounds, use `-t dark -b transparent`
- Scale `-s 2` or `-s 3` for sharp images on retina displays
- **Always use `pty: false`** when calling `mmdc`

### Theming

For custom colors, create a config JSON:

```json
{
  "theme": "base",
  "themeVariables": {
    "primaryColor": "#f59e0b",
    "primaryTextColor": "#1a1a1a",
    "primaryBorderColor": "#d97706",
    "lineColor": "#6b7280",
    "secondaryColor": "#10b981",
    "tertiaryColor": "#3b82f6"
  }
}
```

Then: `mmdc -i input.mmd -o output.png -c config.json`

## [Additional Markdown]

### README.md

# Mermaid Diagrams Skill

Generate beautiful diagrams from text using [Mermaid](https://mermaid.js.org/). Perfect for flowcharts, sequence diagrams, Gantt charts, and more.

## Quick Start

### Prerequisites

Install the Mermaid CLI globally:

```bash
npm install -g @mermaid-js/mermaid-cli
```

### Installation

```bash
clawhub install mermaid
```

### Usage

The skill uses the `mmdc` command to convert `.mmd` text files into images:

```bash
mmdc -i diagram.mmd -o diagram.png -t dark -b transparent -s 2
```

## Example Diagrams

### 1. Flowchart - Decision Tree

```mermaid
graph TD
    A[User Request] --> B{Authenticated?}
    B -->|Yes| C[Check Permissions]
    B -->|No| D[Show Login]
    C --> E{Has Access?}
    E -->|Yes| F[Process Request]
    E -->|No| G[403 Forbidden]
    D --> H[Redirect to OAuth]
    F --> I[Return Response]
```

**Use case:** System architecture, decision logic, user flows

### 2. Sequence Diagram - API Interaction

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Auth
    participant DB
    
    User->>API: POST /api/data
    API->>Auth: Verify Token
    Auth-->>API: Token Valid
    API->>DB: Query Data
    DB-->>API: Result Set
    API-->>User: JSON Response
```

**Use case:** API documentation, debugging async flows, microservice interactions

### 3. Gantt Chart - Project Timeline

```mermaid
gantt
    title Project Development Timeline
    dateFormat YYYY-MM-DD
    section Planning
    Requirements     :done, req, 2024-01-01, 2024-01-14
    Design          :done, des, 2024-01-15, 2024-01-28
    section Development
    Backend API     :active, dev1, 2024-01-29, 2024-02-25
    Frontend UI     :dev2, 2024-02-12, 2024-03-10
    section Testing
    Integration     :test1, 2024-03-11, 2024-03-24
    User Acceptance :test2, 2024-03-25, 2024-04-07
```

**Use case:** Project planning, sprint visualization, milestone tracking

### 4. Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ ORDER : places
    USER {
        int id PK
        string email
        string name
    }
    ORDER ||--|{ ORDER_ITEM : contains
    ORDER {
        int id PK
        int user_id FK
        date created_at
    }
    ORDER_ITEM {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
    }
    PRODUCT ||--o{ ORDER_ITEM : "ordered in"
    PRODUCT {
        int id PK
        string name
        decimal price
    }
```

**Use case:** Database schema design, understanding data relationships

## Common Options

| Flag | Description | Example |
|------|-------------|---------|
| `-i` | Input `.mmd` file | `-i diagram.mmd` |
| `-o` | Output file (PNG/SVG/PDF) | `-o output.png` |
| `-t` | Theme | `-t dark` (default, dark, forest, neutral) |
| `-b` | Background | `-b transparent` |
| `-s` | Scale factor | `-s 2` (for retina displays) |
| `-w` | Width in pixels | `-w 1200` |

## Supported Diagram Types

- **Flowchart** (`graph TD` / `graph LR`) - Process flows, decision trees
- **Sequence** (`sequenceDiagram`) - API calls, async interactions
- **Class** (`classDiagram`) - Object-oriented design
- **State** (`stateDiagram-v2`) - State machines, workflows
- **ER** (`erDiagram`) - Database schemas
- **Gantt** (`gantt`) - Project timelines
- **Pie** (`pie`) - Data visualization
- **Mindmap** (`mindmap`) - Brainstorming, concept maps
- **Git Graph** (`gitGraph`) - Branch visualization
- **Timeline** (`timeline`) - Historical events

## Tips

1. **Use dark theme with transparency** for best results: `-t dark -b transparent`
2. **Scale for retina displays**: `-s 2` or `-s 3` for sharp images
3. **Keep labels concise** - Detail belongs in documentation, not the diagram
4. **Use subgraphs** to group related nodes in flowcharts
5. **Always use `pty: false`** when calling `mmdc` in scripts

## Testing

Run the included test script:

```bash
./generate-test.sh
```

This creates a sample flowchart and verifies the Mermaid CLI is working correctly.

## Documentation

- [Official Mermaid Docs](https://mermaid.js.org/)
- [Live Editor](https://mermaid.live/) - Test diagrams in your browser
- [Syntax Reference](https://mermaid.js.org/intro/syntax-reference.html)

## Troubleshooting

**Issue:** `mmdc: command not found`  
**Solution:** Install globally: `npm install -g @mermaid-js/mermaid-cli`

**Issue:** Diagram renders but text is cut off  
**Solution:** Increase width with `-w 1200` or use `-s 2` for better scaling

**Issue:** Colors look wrong  
**Solution:** Try different themes with `-t` flag or create custom theme config

## License

This skill is a wrapper around the open-source Mermaid project. See [Mermaid's license](https://github.com/mermaid-js/mermaid/blob/develop/LICENSE) for details.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "jarekbird",
  "slug": "mermaid",
  "displayName": "Mermaid Diagrams",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771050601377,
    "commit": "https://github.com/openclaw/skills/commit/da0a99f2e59c4b967345cffe7c3b350543332578"
  },
  "history": []
}
```

### generate-test.sh

```shell
#!/bin/bash
# Test script for Mermaid skill

set -e

echo "🎨 Testing Mermaid diagram generation..."

# Create test directory
TEST_DIR=$(mktemp -d)
echo "📁 Test directory: $TEST_DIR"

# Create sample flowchart
cat > "$TEST_DIR/test.mmd" << 'EOF'
graph TD
    A[Start] --> B{Is it working?}
    B -->|Yes| C[Success!]
    B -->|No| D[Debug]
    D --> A
    C --> E[End]
EOF

echo "📝 Created test diagram definition"

# Generate PNG
mmdc -i "$TEST_DIR/test.mmd" -o "$TEST_DIR/test.png" -t dark -b transparent -s 2

# Check if output exists
if [ -f "$TEST_DIR/test.png" ]; then
    echo "✅ Diagram generated successfully!"
    echo "📍 Output: $TEST_DIR/test.png"
    ls -lh "$TEST_DIR/test.png"
    exit 0
else
    echo "❌ Failed to generate diagram"
    exit 1
fi
```

### package.json

```json
{
  "name": "mermaid",
  "version": "1.0.0",
  "description": "Generate diagrams from text using Mermaid",
  "keywords": [
    "mermaid",
    "diagram",
    "flowchart",
    "visualization",
    "sequence-diagram",
    "gantt",
    "chart"
  ],
  "peerDependencies": {
    "@mermaid-js/mermaid-cli": ">=10.0.0"
  }
}
```

