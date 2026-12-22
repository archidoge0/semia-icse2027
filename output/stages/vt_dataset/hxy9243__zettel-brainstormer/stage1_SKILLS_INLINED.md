---
name: zettel-brainstormer
description: It reads from your local zettelkasten notes, find a random idea, and find references by links or tags, then expand the idea with the references.
---

# Zettel Brainstormer 🧠

This skill formalizes the process of taking a rough idea or draft and enriching it with deep research, diverse perspectives, and structured brainstorming.

The configuration file is `config/models.json`, which can be edited manually or using the `setup.py` script.

## New 3-Stage Workflow

This skill now supports a 3-stage pipeline to balance cost and quality:

1) Find References (with `find_links.py`)

- Run `scripts/find_links.py` to identify relevant existing notes.
  - **Wikilinked documents** (follows [[wikilinks]] N levels deep, up to M total docs)
  - **Tag-similar documents** (finds notes with overlapping tags)
- Output: A JSON list of absolute file paths to relevant notes.

2) Subagent: Preprocess contents (with `preprocess_model`)

- The agent iterates through the list of files found in Stage 1.
- For each file:
  - Read the file content.
  - Apply `templates/preprocess.md` using the `preprocess_model`, pass the seed note keypoints and file content as context.
  - Extract: Relevance score, Summary, Key Points, and Quotes.
  - Output: A structured markdown summary of the note.

3) Draft & Humanize (with `pro_model`)

- Gather all preprocessed markdown outputs from Stage 2.
- Apply `templates/draft.md` using the `pro_model`.
- Synthesize points, add proper Obsidian properties, tags, and links.
- Uses the `obsidian` skill if available to match style.

## Files & Scripts

This skill includes the following resources under the skill folder:

- `scripts/find_links.py`  -- finds relevant note paths (linked + tag similar)
- `scripts/draft_prompt.py` -- (Deprecated) generate prompt for agent
- `scripts/obsidian_utils.py` -- shared utilities for wikilink extraction
- `templates/preprocess.md` -- Instructions for subagent to extract info from single note
- `templates/draft.md` -- Instructions for final draft generation
- `config/models.example.json`  -- example configuration file

## Configuration & Setup

**First Run Setup**:
Before using this skill, you must run the setup script to configure models and directories.

```bash
python scripts/setup.py
```

This will create `config/models.json` with your preferences. You can press ENTER to accept defaults.

**Configuration Fields**:
- `pro_model`: The model used for drafting (defaults to agent's current model)
- `preprocess_model`: Cheap model for extraction (defaults to agent's current model)
- `zettel_dir`: Path to your Zettelkasten notes
- `output_dir`: Path where drafts should be saved
- `search_skill`: Which search skill to use for web/X research (web_search, brave_search, or none)
- `link_depth`: How many levels deep to follow [[wikilinks]] (N levels, default: 2)
- `max_links`: Maximum total linked notes to include (M links, default: 10)

## Usage

- Trigger when user asks: "brainstorm X", "expand this draft", "research and add notes to <path>".
- Example workflow (pseudo):
  1. Pick a seed note.
  2. Find Links: `python scripts/find_links.py --input <seed_note> --output /tmp/paths.json`
  3. Preprocess Subagent Loop:
     - Load `/tmp/paths.json`.
     - For each path, read content.
     - Prompt `preprocess_model` with `templates/preprocess.md` + content.
     - Store result.
  4. Final Draft:
     - Concatenate seed note + all preprocess results.
     - Prompt `pro_model` with `templates/draft.md` + concatenated context.
  5. Save result to note.

## Notes for maintainers

- Keep preprocess outputs small (200-600 tokens) to save cost.
- Ensure all external links are included in the `References` section with full titles and URLs.
- When appending, always include a timestamp and short provenance line.

## [Additional Markdown]

### CHANGELOG.md

# Changelog

## 0.1.0 - Initial public release
- Exported writing-brainstormer skill from private workspace
- Added safe-mode scripts, README, LICENSE, and examples
- Scripts default to stubbed behavior unless REAL_API=1 and api keys are provided

### examples/Example Note A.md

---
tags: [example, zettel]
---
# Example Note A

This is an example note about the **Zettelkasten method**.
It focuses on the idea of linking atomic notes together to form a web of knowledge.
One key concept is the "entry point" or index note.

See also [[Example Note B]] for benefits.

### examples/Example Note B.md

---
tags: [example, benefits]
---
# Example Note B

This note discusses the **benefits of linking**.
Linking allows for serendipitous discovery of ideas.
It mimics how the human brain works, by association rather than hierarchy.

See [[Example Note C]] for a counter-argument.

### examples/Example Note C.md

---
tags: [example, critique]
---
# Example Note C

some critics argue that Zettelkasten can become a **time sink**.
Maintaining the connections requires significant effort.
If the notes are not high quality, the network becomes noisy.

### examples/Seed Note.md

---
tags: [seed, example]
---
# Seed Note: The Power of Connected Thought

I want to explore how connecting ideas leads to better thinking.
I have some notes on [[Example Note A]] and [[Example Note B]].
I fundamentally believe that writing is thinking.

### examples/sample-output.md

# PROMPT FOR AGENT

**System**:
You are an expert writer and researcher.

Use the following templates and style guide:
# Templates & Tone Guide

## Headline examples
- "Digital Entropy and the Case for the New Commons"
- "Why Agent Social Networks Break the Old Rules"

## Lead paragraph patterns
- Problem lead: Start with a concrete failure or paradox, then zoom out to systemic causes.
- Anecdotal lead: Begin with a small story, then connect to the thesis.

## Tone
- Concise, slightly irreverent, curious.
- Prioritize clarity over rhetorical flourish.

## Append format
Always append under `## 🧠 Brainstorming (YYYY-MM-DD)` with a provenance line.


IMPORTANT: Focus on the core idea presented in the outline.
Filter out irrelevant or tangential information from the context notes.
It is okay to not include everything. Your goal is a coherent, focused draft.

**User**:

    Please write a comprehensive draft based on the following outline and context.

    # Title: ---

    # Key Points to Cover:
    [
  "# Seed Note: The Power of Connected Thought",
  "I want to explore how connecting ideas leads to better thinking.",
  "I have some notes on [[Example Note A]] and [[Example Note B]].",
  "I fundamentally believe that writing is thinking."
]

    # Context Material:
    ## Referenced Notes
### Note: Seed Note
---
tags: [seed, example]
---
# Seed Note: The Power of Connected Thought

I want to explore how connecting ideas leads to better thinking.
I have some notes on [[Example Note A]] and [[Example Note B]].
I fundamentally believe that writing is thinking.

...

### Note: Example Note A
---
tags: [example, zettel]
---
# Example Note A

This is an example note about the **Zettelkasten method**.
It focuses on the idea of linking atomic notes together to form a web of knowledge.
One key concept is the "entry point" or index note.

See also [[Example Note B]] for benefits.

...

### Note: Example Note B
---
tags: [example, benefits]
---
# Example Note B

This note discusses the **benefits of linking**.
Linking allows for serendipitous discovery of ideas.
It mimics how the human brain works, by association rather than hierarchy.

See [[Example Note C]] for a counter-argument.

...

### Note: Example Note C
---
tags: [example, critique]
---
# Example Note C

some critics argue that Zettelkasten can become a **time sink**.
Maintaining the connections requires significant effort.
If the notes are not high quality, the network becomes noisy.

...

## Related Ideas (Context)
### Note: Example Note A
---
tags: [example, zettel]
---
# Example Note A

This is an example note about the **Zettelkasten method**.
It focuses on the idea of linking atomic notes together to form a web of knowledge.
One key concept is the "entry point" or index note.

See also [[Example Note B]] for benefits.

...

### Note: Example Note C
---
tags: [example, critique]
---
# Example Note C

some critics argue that Zettelkasten can become a **time sink**.
Maintaining the connections requires significant effort.
If the notes are not high quality, the network becomes noisy.

...

### Note: Example Note B
---
tags: [example, benefits]
---
# Example Note B

This note discusses the **benefits of linking**.
Linking allows for serendipitous discovery of ideas.
It mimics how the human brain works, by association rather than hierarchy.

See [[Example Note C]] for a counter-argument.

...



    Output Format: Markdown.
    

---
*Generated by writing-brainstormer (model: openai/gpt-5.2)*

### examples/sample-seed-note.md

# The Documentation Paradox

Quick observation: Projects with comprehensive docs often have less adoption than projects with minimal "just works" examples.

Why?

- Comprehensive docs signal complexity
- People want to copy-paste and go
- Reading is harder than doing
- Good defaults beat configuration options

Counter-intuitive but observable in the wild.

Tags: #engineering #ux #docs

### templates/draft.md

# Templates & Tone Guide

## Goal
Create a comprehensive, detailed draft that captures **ALL key insights** from the provided references. Do not summarize briefly; expand on each point with evidence and context from the source material.

## Structure & Format
Organize the draft with clear, descriptive headlines for each major keypoint or theme found in the references.

### Headline Usage
- Use `## Headline` for main sections.
- Use `### Sub-headline` for detailed breakdowns within a section.
- Headlines should be active and descriptive (e.g., "The Paradox of Digital Entropy" instead of just "Entropy").

## Content Requirements
1.  **Comprehensive Coverage**: Ensure every distinct point, argument, and piece of evidence from the references is included.
2.  **Detail Optimization**: Be detailed but not verbose. Use precise language to explain complex ideas fully without fluff.
3.  **Synthesis**: Connect ideas between different references where applicable, but maintain the integrity of the original points. When writing a keypoint that is derived from a note, always include use the format `[[note_title]]`. This is **very important** for a brainstorming note to trace ideas back to original references.
4.  **Reflections**: Add your own reflections on the topic.
5.  **References**: Always include a `## References` section at the end of the draft, listing all the notes that were referenced in the draft.

## Tone
- **Authoritative yet Curious**: Write with confidence but remain open to the nuances of the topics.
- **Clarity First**: Prioritize clear explanation of concepts over stylistic flourishes, but maintain a flow that is engaging to read.

## Append format
Always append under `## 🧠 Brainstorming (YYYY-MM-DD)` with a provenance line.

## References
**Always** include a `## References` section at the end of the draft, listing all the notes that were referenced in the draft.
This is **very important** and is the whole point of the zettelkasten exercise.

### templates/preprocess.md

# Role
You are an expert researcher and editor.

# Task
Read the provided document and extract the following information relevant to the user's "Seed Note" or topic.

# Seed Idea
- The keypoints from the seed notes (provided here)

# Input
- Document content (provided above)

# Output Format
Return a markdown block with:
1. **Relevance Score**: 0-10 (10 = crucial, 0 = irrelevant)
2. **Title**: The title of the document.
3. **Filepath**: The filepath for building references.
4. **Summary**: A concise summary of the document's main point (1-2 sentences).
5. **Key Points**: A list of key points, arguments, or facts that differ from or add to the seed note.
6. **Quotes**: 1-2 short, impactful quotes if applicable.

If the document is irrelevant (Score < 3), just return "Relevance: [Score] - Irrelevant".


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "hxy9243",
  "slug": "zettel-brainstormer",
  "displayName": "Zettel Brainstormer",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771194912314,
    "commit": "https://github.com/openclaw/skills/commit/f9b3a6f0764e352dacc68cad47fd429e907d375c"
  },
  "history": []
}
```

### config/models.example.json

```json
{
  "pro_model": "openai/gpt-5.2",
  "preprocess_model": "openrouter/x-ai/kimi-k2.5",
  "zettel_dir": "~/Documents/Obsidian/Zettelkasten",
  "output_dir": "~/Documents/Obsidian/Inbox",
  "search_skill": "web_search",
  "link_depth": 2,
  "max_links": 10
}
```

### config/models.json

```json
{
  "pro_model": "google/gemini-3-flash-preview",
  "preprocess_model": "openai/gpt-5.2",
  "zettel_dir": "/home/kevin/Documents/kevinhusnotes/40_Zettelkasten",
  "output_dir": "/home/kevin/Documents/kevinhusnotes/00_Inbox",
  "search_skill": "web_search",
  "link_depth": 2,
  "max_links": 10
}
```

### scripts/config_manager.py

```python
#!/usr/bin/env python3
import json
import sys
import os
from pathlib import Path

CONFIG_FILE = Path(__file__).parent.parent / "config" / "models.json"
EXAMPLE_CONFIG = Path(__file__).parent.parent / "config" / "models.example.json"

class ConfigManager:
    @staticmethod
    def get_default_model():
        """Get a sensible default model, checking common env vars"""
        # Check common environment variables used by different agent systems
        return (
            os.environ.get('DEFAULT_MODEL') or
            os.environ.get('MODEL') or
            'google/gemini-3-flash-preview'  # Fallback to a widely available model
        )

    @staticmethod
    def load():
        # If config file doesn't exist, use sensible defaults
        if not CONFIG_FILE.exists():
            default_model = ConfigManager.get_default_model()
            return {
                "pro_model": default_model,
                "preprocess_model": default_model,
                "zettel_dir": "~/Documents/Obsidian/Zettelkasten",
                "output_dir": "~/Documents/Obsidian/Inbox",
                "search_skill": "web_search",
                "link_depth": 2,
                "max_links": 10
            }

        try:
            config = json.loads(CONFIG_FILE.read_text(encoding='utf-8'))
            # Fallback to default model if specific models aren't configured
            default_model = ConfigManager.get_default_model()
            if not config.get('pro_model'):
                config['pro_model'] = default_model
            if not config.get('preprocess_model'):
                config['preprocess_model'] = default_model
            # Fallback for research settings
            if not config.get('search_skill'):
                config['search_skill'] = 'web_search'
            if not config.get('link_depth'):
                config['link_depth'] = 2
            if not config.get('max_links'):
                config['max_links'] = 10
            return config
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in configuration file at {CONFIG_FILE}")
            sys.exit(1)

    @staticmethod
    def save(config):
        # Ensure config directory exists
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        CONFIG_FILE.write_text(json.dumps(config, indent=2), encoding='utf-8')
        print(f"Configuration saved to {CONFIG_FILE}")

    @staticmethod
    def load_defaults():
        if EXAMPLE_CONFIG.exists():
            return json.loads(EXAMPLE_CONFIG.read_text(encoding='utf-8'))
        return {
            "pro_model": "openai/gpt-5.2",
            "preprocess_model": "openrouter/x-ai/kimi-k2.5",
            "zettel_dir": "~/Documents/Obsidian/Zettelkasten",
            "output_dir": "~/Documents/Obsidian/Inbox",
            "search_skill": "web_search",
            "link_depth": 2,
            "max_links": 10
        }


    @staticmethod
    def save(config):
        # Ensure config directory exists
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        CONFIG_FILE.write_text(json.dumps(config, indent=2), encoding='utf-8')
        print(f"Configuration saved to {CONFIG_FILE}")

    @staticmethod
    def load_defaults():
        if EXAMPLE_CONFIG.exists():
            return json.loads(EXAMPLE_CONFIG.read_text(encoding='utf-8'))
        return {
            "pro_model": "openai/gpt-5.2",
            "preprocess_model": "openrouter/x-ai/kimi-k2.5",
            "zettel_dir": "~/Documents/Obsidian/Zettelkasten",
            "output_dir": "~/Documents/Obsidian/Inbox"
        }
```

### scripts/draft_prompt.py

```python
#!/usr/bin/env python3
"""
Draft script: expand outline into a Markdown draft using a pro model.
Usage: draft.py --outline outline.json --out draft.md
"""
import sys
import json
import argparse
from pathlib import Path
from config_manager import ConfigManager

def read_json(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def generate_prompt(outline, templates_content=None):
    """
    Generate a prompt for an agent using the outline and context.
    """

    title = outline.get('headlines', ["Untitled"])[0]
    points = outline.get('points', [])
    linked_docs = outline.get('linked_docs', [])
    tag_similar = outline.get('tag_similar_docs', [])

    seen_paths = set()

    # Construct context from linked docs
    context_str = ""
    if linked_docs:
        context_str += "## Referenced Notes\n"
        for doc in linked_docs:
            path = doc.get('path', 'unknown')
            if path in seen_paths:
                continue
            seen_paths.add(path)

            # Simple truncation to avoid blowing up context
            content_snippet = doc.get('content', '')[:1000]
            context_str += f"### Note: {Path(path).stem}\n{content_snippet}\n...\n\n"

    if tag_similar:
        context_str += "## Related Ideas (Context)\n"
        for doc in tag_similar:
            path = doc.get('path', 'unknown')
            if path in seen_paths:
                continue
            seen_paths.add(path)

            content_snippet = doc.get('content', '')[:500]
            context_str += f"### Note: {Path(path).stem}\n{content_snippet}\n...\n\n"

    # Construct system prompt
    system_prompt = "You are an expert writer and researcher."
    if templates_content:
        system_prompt += f"\n\nUse the following templates and style guide:\n{templates_content}"

    system_prompt += """\n\nIMPORTANT:
1. Synthesize ALL relevant information from the context notes.
2. Follow the structure and formatting defined in the templates.
3. Your goal is a comprehensive, detailed draft that leaves no key insight behind."""

    # Construct user prompt
    user_prompt = f"""
    Please write a comprehensive draft based on the following outline and context.

    # Title: {title}

    # Key Points to Cover:
    {json.dumps(points, indent=2)}

    # Context Material:
    {context_str}

    Output Format: Markdown.
    """

    return f"# PROMPT FOR AGENT\n\n**System**:\n{system_prompt}\n\n**User**:\n{user_prompt}"

if __name__ == '__main__':
    # Load configuration
    config = ConfigManager.load()
    # default_model is no longer used for generation in this script

    p = argparse.ArgumentParser()
    p.add_argument('--outline', required=True)
    p.add_argument('--out')
    p.add_argument('--templates', help="Path to templates.md", default="references/templates.md")
    # Removed --model argument as it's not used by this script anymore
    args = p.parse_args()

    outline = read_json(args.outline)

    templates_content = None
    if args.templates and Path(args.templates).exists():
        templates_content = Path(args.templates).read_text(encoding='utf-8')

    prompt_content = generate_prompt(outline, templates_content)

    if args.out:
        Path(args.out).write_text(prompt_content, encoding='utf-8')
        print(f'Wrote prompt to file: {args.out}')
    else:
        print(prompt_content)
```

### scripts/find_links.py

```python
#!/usr/bin/env python3
"""
Find Links script for zettel-brainstormer.
Extracts paths of wikilinked docs and tag-similar docs.
Writes JSON list of file paths: ["/path/to/doc1.md", "/path/to/doc2.md", ...]

Usage: find_links.py --input note.md --output paths.json
"""
import sys, json, argparse
from pathlib import Path
from typing import Set, List, Dict

from config_manager import ConfigManager
from obsidian_utils import extract_links_recursive, extract_tags

def simple_read(path):
    try:
        return Path(path).read_text(encoding='utf-8')
    except Exception:
        return ""

def write_json(path, data):
    Path(path).write_text(json.dumps(data, indent=2), encoding='utf-8')

def find_tag_similar_docs(
    seed_tags: Set[str],
    zettel_dir: Path,
    seed_path: Path,
    max_similar: int = 5
) -> List[str]:
    """
    Find notes with overlapping tags.
    Returns list of paths: ['/path/to/doc1.md']
    """
    similar = []

    for note_path in zettel_dir.rglob("*.md"):
        if note_path.resolve() == seed_path.resolve():
            continue

        try:
            content = note_path.read_text(encoding='utf-8')
            note_tags = extract_tags(content)
            overlap = len(seed_tags & note_tags)

            if overlap > 0:
                similar.append({
                    'path': str(note_path.resolve()),
                    'overlap': overlap
                })
        except Exception as e:
            continue

    # Sort by overlap descending, take top max_similar
    similar.sort(key=lambda x: x['overlap'], reverse=True)
    return [s['path'] for s in similar[:max_similar]]

def find_links(args):
    # Load configuration
    config = ConfigManager.load()
    if args.zettel_dir:
        zettel_dir = Path(args.zettel_dir).expanduser()
    else:
        zettel_dir_str = config.get('zettel_dir')
        if not zettel_dir_str:
             print("Error: zettel_dir not configured.", file=sys.stderr)
             sys.exit(1)
        zettel_dir = Path(zettel_dir_str).expanduser()

    link_depth = config.get('link_depth', 2)
    max_links = config.get('max_links', 10)

    seed_path = Path(args.input).expanduser().resolve()
    if not seed_path.exists():
        print(f"Error: Input note not found: {seed_path}", file=sys.stderr)
        sys.exit(1)

    text = simple_read(seed_path)

    # Extract wikilinked documents
    linked_paths = set()
    if zettel_dir.exists():
        # extract_links_recursive returns dict {path: {level, content}}
        raw_linked_docs = extract_links_recursive(seed_path, zettel_dir, link_depth, max_links)
        for path in raw_linked_docs.keys():
             linked_paths.add(str(path))
        print(f"Extracted {len(linked_paths)} linked documents (depth={link_depth}, max={max_links})", file=sys.stderr)
    else:
        print(f"Warning: Zettelkasten directory not found: {zettel_dir}", file=sys.stderr)

    # Extract tag-similar documents
    tag_similar_paths = []
    if zettel_dir.exists():
        seed_tags = extract_tags(text)
        if seed_tags:
            tag_similar_paths = find_tag_similar_docs(seed_tags, zettel_dir, seed_path, max_similar=5)
            print(f"Found {len(tag_similar_paths)} tag-similar documents (seed tags: {sorted(seed_tags)})", file=sys.stderr)

    # Combine all paths, keeping seed note out (it's implicit context)
    all_paths = set(linked_paths)
    for p in tag_similar_paths:
        all_paths.add(p)

    # Ensure seed path is not in the list (if it somehow got linked)
    if str(seed_path) in all_paths:
        all_paths.remove(str(seed_path))

    # Output as JSON list
    output_list = list(all_paths)
    write_json(args.output, output_list)
    print(f'Wrote {len(output_list)} paths to {args.output}', file=sys.stderr)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--input', required=True, help='Input note path')
    p.add_argument('--output', required=True, help='Output JSON path')
    p.add_argument('--zettel-dir', help='Override Zettelkasten directory')

    args = p.parse_args()

    find_links(args)
```

### scripts/obsidian_utils.py

```python
import re
import sys
from pathlib import Path
from typing import Set, List, Dict, Optional

def extract_wikilinks(content: str) -> List[str]:
    """Extract all [[wikilinks]] from markdown content"""
    pattern = r'\[\[([^\]]+)\]\]'
    return re.findall(pattern, content)

def find_note_path(link_name: str, zettel_dir: Path) -> Optional[Path]:
    """Find the actual file path for a wikilink name"""
    # Try exact match first
    exact = zettel_dir / f"{link_name}.md"

    print('exact is:', exact)
    if exact.exists():
        return exact

    # Try case-insensitive search
    for note in zettel_dir.rglob("*.md"):
        if note.stem.lower() == link_name.lower():
            return note

    return None

def extract_tags(content: str) -> Set[str]:
    """
    Extract tags from markdown content.
    Supports: #tag, tags: [tag1, tag2], and YAML frontmatter tags.
    """
    tags = set()

    # Inline #tags
    inline_tags = re.findall(r'#([\w\-]+)', content)
    tags.update(inline_tags)

    # YAML frontmatter tags
    frontmatter_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if frontmatter_match:
        fm = frontmatter_match.group(1)
        # Look for tags: [...] or tags: tag1, tag2
        tags_match = re.search(r'tags:\s*\[([^\]]+)\]', fm)
        if tags_match:
            yaml_tags = [t.strip().strip('"\'') for t in tags_match.group(1).split(',')]
            tags.update(yaml_tags)
        else:
            tags_match = re.search(r'tags:\s*(.+)', fm)
            if tags_match:
                yaml_tags = [t.strip() for t in tags_match.group(1).split(',')]
                tags.update(yaml_tags)

    return tags

def extract_links_recursive(
    seed_path: Path,
    zettel_dir: Path,
    max_depth: int,
    max_links: int
) -> Dict[Path, dict]:
    """
    Recursively extract wikilinks up to max_depth levels, collecting up to max_links total.
    Returns dict: {note_path: {'level': int, 'links': [str], 'content': str}}
    """
    visited = {}
    to_process = [(seed_path, 0)]  # (path, current_depth)

    while to_process and len(visited) < max_links:
        current_path, depth = to_process.pop(0)

        if current_path in visited or depth > max_depth:
            continue

        # Read content
        try:
            content = current_path.read_text(encoding='utf-8')
        except Exception as e:
            print(f"Warning: Could not read {current_path}: {e}", file=sys.stderr)
            continue

        # Extract links
        links = extract_wikilinks(content)

        visited[current_path] = {
            'level': depth,
            'links': links,
            'content': content
        }

        # Add linked notes to process queue (if we haven't hit max depth)
        if depth < max_depth and len(visited) < max_links:
            for link in links:
                linked_path = find_note_path(link, zettel_dir)
                if linked_path and linked_path not in visited:
                    to_process.append((linked_path, depth + 1))

    return visited
```

### scripts/setup.py

```python
#!/usr/bin/env python3
import json
import os
from pathlib import Path
from config_manager import ConfigManager

def get_input(prompt, default):
    response = input(f"{prompt} [{default}]: ").strip()
    return response if response else default

def main():
    print("🧠 Zettel Brainstormer Setup 🧠")
    print("--------------------------------")

    defaults = ConfigManager.load_defaults()
    config = {}

    # Models
    print("\n--- Model Configuration ---")
    config['pro_model'] = get_input(
        "Pro Model (for drafting)",
        defaults.get('pro_model', 'openai/gpt-5.2')
    )
    config['preprocess_model'] = get_input(
        "Preprocess Model (cheap/fast)",
        defaults.get('preprocess_model', 'openrouter/x-ai/kimi-k2.5')
    )

    # Directories
    print("\n--- Directory Configuration ---")
    # Expand user path for default display if it starts with ~
    default_zettel = defaults.get('zettel_dir', '~/Documents/Obsidian/Zettelkasten')
    config['zettel_dir'] = get_input(
        "Zettelkasten Directory",
        default_zettel
    )

    default_output = defaults.get('output_dir', '~/Documents/Obsidian/Inbox')
    config['output_dir'] = get_input(
        "Output/Inbox Directory",
        default_output
    )

    # Search & Research
    print("\n--- Research Configuration ---")
    config['search_skill'] = get_input(
        "Search skill (web_search, brave_search, or none)",
        defaults.get('search_skill', 'web_search')
    )

    # Wikilink extraction settings
    print("\n--- Wikilink Extraction ---")
    config['link_depth'] = int(get_input(
        "Link depth (N levels deep to follow wikilinks)",
        str(defaults.get('link_depth', 2))
    ))
    config['max_links'] = int(get_input(
        "Max links (M total linked notes to include)",
        str(defaults.get('max_links', 10))
    ))

    # Save
    print("\nSaving configuration...")
    ConfigManager.save(config)
    print("Setup complete! You can now use the skill.")

if __name__ == "__main__":
    main()
```

### tests/test_obsidian_utils.py

```python
import unittest
from pathlib import Path
import tempfile
import shutil
import sys
import os

# Add scripts directory to path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from obsidian_utils import extract_wikilinks, find_note_path, extract_links_recursive

class TestObsidianUtils(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for zettelkasten
        self.test_dir = tempfile.mkdtemp()
        self.zettel_dir = Path(self.test_dir)

        # Create some dummy notes
        (self.zettel_dir / "Note A.md").write_text("Links to [[Note B]] and [[Note C]]", encoding='utf-8')
        (self.zettel_dir / "Note B.md").write_text("Links to [[Note A]]", encoding='utf-8')
        (self.zettel_dir / "Note C.md").write_text("No links here", encoding='utf-8')
        (self.zettel_dir / "isolated.md").write_text("Just text", encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_extract_wikilinks(self):
        content = "This has a [[Link]] and [[Another Link]] and a [[Link|Alias]]."
        links = extract_wikilinks(content)
        # Regex in obsidian_utils might capture 'Link|Alias' as is or just 'Link'.
        # The current regex is r'\[\[([^\]]+)\]\]', so it captures everything inside [[ ]].
        self.assertIn("Link", links)
        self.assertIn("Another Link", links)
        self.assertIn("Link|Alias", links)
        self.assertEqual(len(links), 3)

    def test_find_note_path_exact(self):
        path = find_note_path("Note A", self.zettel_dir)
        self.assertIsNotNone(path)
        self.assertEqual(path.name, "Note A.md")

    def test_find_note_path_case_insensitive(self):
        path = find_note_path("note a", self.zettel_dir)
        self.assertIsNotNone(path)
        self.assertEqual(path.name, "Note A.md")

    def test_find_note_path_nonexistent(self):
        path = find_note_path("NonExistent", self.zettel_dir)
        self.assertIsNone(path)

    def test_extract_links_recursive(self):
        seed_path = self.zettel_dir / "Note A.md"
        # Depth 1: Should get Note A, Note B, Note C
        results = extract_links_recursive(seed_path, self.zettel_dir, max_depth=1, max_links=10)

        self.assertIn(seed_path, results)

        note_b_path = self.zettel_dir / "Note B.md"
        note_c_path = self.zettel_dir / "Note C.md"

        self.assertIn(note_b_path, results)
        self.assertIn(note_c_path, results)

        # Check levels
        self.assertEqual(results[seed_path]['level'], 0)
        self.assertEqual(results[note_b_path]['level'], 1)
        self.assertEqual(results[note_c_path]['level'], 1)

    def test_extract_links_limit(self):
        seed_path = self.zettel_dir / "Note A.md"
        # Max links 2: Should get Note A and one other
        results = extract_links_recursive(seed_path, self.zettel_dir, max_depth=2, max_links=2)
        self.assertEqual(len(results), 2)

if __name__ == '__main__':
    unittest.main()
```

### tests/test_preprocess.py

```python
import unittest
import sys
import os
from pathlib import Path
import tempfile
import shutil

# Add scripts directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from preprocess import extract_tags, find_tag_similar_docs

class TestPreprocess(unittest.TestCase):
    def setUp(self):
        # Create a temporary directory for zettelkasten
        self.test_dir = tempfile.mkdtemp()
        self.zettel_dir = Path(self.test_dir)

        # Create notes with tags
        (self.zettel_dir / "Note1.md").write_text("---\ntags: [apple, banana]\n---\nContent", encoding='utf-8')
        (self.zettel_dir / "Note2.md").write_text("Text with #apple tag", encoding='utf-8')
        (self.zettel_dir / "Note3.md").write_text("---\ntags: [cherry]\n---\nNo overlap", encoding='utf-8')

    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_extract_tags_inline(self):
        content = "This has #tag1 and #tag-2 embedded."
        tags = extract_tags(content)
        self.assertIn("tag1", tags)
        self.assertIn("tag-2", tags)

    def test_extract_tags_frontmatter_list(self):
        content = "---\ntags: [foo, bar]\n---\nContent"
        tags = extract_tags(content)
        self.assertIn("foo", tags)
        self.assertIn("bar", tags)

    def test_extract_tags_frontmatter_comma(self):
        content = "---\ntags: foo, bar\n---\nContent"
        tags = extract_tags(content)
        self.assertIn("foo", tags)
        self.assertIn("bar", tags)

    def test_find_tag_similar_docs(self):
        seed_path = self.zettel_dir / "seed.md"
        seed_path.write_text("Query tag #apple", encoding='utf-8')

        seed_tags = {"apple"}
        similar = find_tag_similar_docs(seed_tags, self.zettel_dir, seed_path)

        # Note1 and Note2 have 'apple', Note3 does not
        # Note1: tags [apple, banana] -> overlap 1
        # Note2: #apple -> overlap 1

        paths = [s['path'] for s in similar]
        self.assertTrue(any("Note1.md" in p for p in paths))
        self.assertTrue(any("Note2.md" in p for p in paths))
        self.assertFalse(any("Note3.md" in p for p in paths))

if __name__ == '__main__':
    unittest.main()
```

