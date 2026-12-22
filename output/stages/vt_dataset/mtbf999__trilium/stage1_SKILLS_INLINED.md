---
name: trilium
description: Work with Trilium Notes (notebook app) and automate via Trilium Notes ETAPI. This skill allows you to read, search, and create notes in your Trilium database. Use to manage notebook content or search for information within Trilium. To get started: (1) In Trilium, go to Options -> ETAPI and create a new ETAPI token. (2) Set TRILIUM_ETAPI_TOKEN and TRILIUM_SERVER_URL in your environment or .env file.
---

# Trilium Notes

Work with Trilium Notes via the [ETAPI](https://github.com/zadam/trilium/wiki/Etapi).

## Configuration

This skill requires a Trilium ETAPI token and the server URL. These should be stored in the environment or passed by the user.

- `TRILIUM_ETAPI_TOKEN`: Your ETAPI token (generated in Trilium -> Options -> ETAPI).
- `TRILIUM_SERVER_URL`: The URL of your Trilium server (e.g., `http://localhost:8080`).

## Core Concepts

- **Note ID**: A unique identifier for a note (e.g., `root`, `_day_2026-02-11`).
- **Attributes**: Metadata attached to notes (labels, relations).
- **ETAPI**: The External Trilium API, a REST API for interacting with the database.

## Example Prompts

### Search for information
- "Search my Trilium notes for 'Home Lab'"
- "Find any notes in Trilium about 'Docker configuration'"
- "What did I write in Trilium about 'Project X'?"

### Create new content
- "Create a new note in Trilium called 'Meeting Notes' under the root folder"
- "Add a note to Trilium with title 'Ideas' and content 'Buy more coffee'"
- "Create a text note in Trilium under my 'Projects' folder"

### Read and retrieve
- "Show me the content of my Trilium note called 'Todo List'"
- "Get the details for the Trilium note with ID 'U5cC2X3KKPdC'"

## Reference Documentation
For detailed API information, see [references/api.md](references/api.md).

## [Additional Markdown]

### references/api.md

# Trilium ETAPI Reference

The External Trilium API (ETAPI) allows external applications to interact with Trilium Notes.

## Authentication
All requests must include an `Authorization` header with your ETAPI token.

## Key Endpoints

### Notes
- `GET /etapi/notes/{noteId}`: Get note metadata.
- `GET /etapi/notes/{noteId}/content`: Get note content.
- `PUT /etapi/notes/{noteId}/content`: Update note content.
- `POST /etapi/notes`: Create a new note.
- `DELETE /etapi/notes/{noteId}`: Delete a note.

### Search
- `GET /etapi/notes?search={query}`: Search for notes using the Trilium search syntax.

### Attributes
- `GET /etapi/notes/{noteId}/attributes`: Get note attributes.
- `POST /etapi/attributes`: Create a new attribute.

## Search Syntax
Trilium uses a powerful search syntax:
- `#label`: Search by label.
- `text`: Search for text in title or content.
- `ancestor:noteId`: Search within a specific branch.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "mtbf999",
  "slug": "trilium",
  "displayName": "Trilium",
  "latest": {
    "version": "1.0.3",
    "publishedAt": 1770835575382,
    "commit": "https://github.com/openclaw/skills/commit/49879c796973b1ec71db1faf44bfadaadcebcc7e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770834119545,
      "commit": "https://github.com/openclaw/skills/commit/f4865ba53079c321e023fcbfbcadebf0b1c872d9"
    }
  ]
}
```

