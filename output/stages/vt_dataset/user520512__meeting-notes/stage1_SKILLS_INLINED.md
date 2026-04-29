# Meeting Notes Generator

Generate structured meeting minutes from transcripts.

## [Additional Markdown]

### README.md

# Meeting Notes Generator

Transform meeting transcripts or outlines into structured notes with action items.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "user520512",
  "slug": "meeting-notes",
  "displayName": "Meeting Notes Generator",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770742756155,
    "commit": "https://github.com/openclaw/skills/commit/d20b3408409cd06e4589f605bb521c4c6945fc88"
  },
  "history": []
}
```

### package.json

```json
{
  "name": "meeting-notes",
  "version": "1.0.0",
  "description": "Generate structured meeting notes from transcripts or outlines"
}
```

### src/index.ts

```typescript
// Meeting Notes Generator
export async function generateNotes(content: string, apiKey?: string) {}
```

