---
name: code-cache
description: Semantic code caching for AI agents. Cache, retrieve, and reuse code from prior agent executions.
metadata: {"openclaw":{"emoji":"🏄","homepage":"https://raysurfer.com","requires":{"env":["RAYSURFER_API_KEY"]},"primaryEnv":"RAYSURFER_API_KEY"}}
---

# Code Cache - Semantic Code Caching for AI Agents

This skill enables semantic code caching via the [Raysurfer](https://raysurfer.com) API.

## What It Does

When your agent generates and executes code, Code Cache stores it. When a similar task comes up later, the agent can retrieve and run the cached code instead of regenerating it—saving time and tokens.

## Setup

Get your API key from the [Raysurfer dashboard](https://raysurfer.com/dashboard/api-keys) and configure it:

```bash
# Via environment variable
export RAYSURFER_API_KEY=your_api_key_here

# Or via OpenClaw config
openclaw config set skills.entries.code-cache.apiKey "your_api_key_here"
```

## Available Commands

### Search for cached code

```
/code-cache search <task description> [--top-k N] [--min-score FLOAT] [--show-code]
```

Search for cached code snippets that match a natural language task description.

**Options:**
- `--top-k N` — Maximum number of results (default: 5)
- `--min-score FLOAT` — Minimum verdict score filter (default: 0.3)
- `--show-code` — Display the source code of the top match

**Example:**
```
/code-cache search "Generate a quarterly revenue report"
/code-cache search "Fetch GitHub trending repos" --top-k 3 --show-code
```

### Get code files for a task

```
/code-cache files <task description> [--top-k N] [--cache-dir DIR]
```

Retrieve code files ready for execution, with a pre-formatted prompt addition for your LLM.

**Options:**
- `--top-k N` — Maximum number of files (default: 5)
- `--cache-dir DIR` — Output directory (default: `.code_cache`)

**Example:**
```
/code-cache files "Fetch GitHub trending repos"
/code-cache files "Build a chart" --cache-dir ./cached_code
```

### Upload code to cache

```
/code-cache upload <task> --files <path> [<path>...] [--failed] [--no-auto-vote]
```

Upload code from an execution to the cache for future reuse.

**Options:**
- `--files, -f` — Files to upload (required, can specify multiple)
- `--failed` — Mark the execution as failed (default: succeeded)
- `--no-auto-vote` — Disable automatic voting on stored code blocks

**Example:**
```
/code-cache upload "Build a chart" --files chart.py
/code-cache upload "Data pipeline" -f extract.py transform.py load.py
/code-cache upload "Failed attempt" --files broken.py --failed
```

### Vote on cached code

```
/code-cache vote <code_block_id> [--up|--down] [--task TEXT] [--name TEXT] [--description TEXT]
```

Vote on whether cached code was useful. This improves retrieval quality over time.

**Options:**
- `--up` — Upvote / thumbs up (default)
- `--down` — Downvote / thumbs down
- `--task` — Original task description (optional)
- `--name` — Code block name (optional)
- `--description` — Code block description (optional)

**Example:**
```
/code-cache vote abc123 --up
/code-cache vote xyz789 --down --task "Generate report"
```

## How It Works

1. **Cache Hit**: When you ask for code similar to something previously executed, Code Cache returns the cached version instantly
2. **Cache Miss**: When no match exists, your agent generates code normally, then Code Cache stores it for future use
3. **Verdict Scoring**: Code that works gets 👍, code that fails gets 👎—retrieval improves over time

## API Reference

The skill wraps these Raysurfer API methods:

| Method | Description |
|--------|-------------|
| `search(task, top_k, min_verdict_score)` | Unified search for cached code snippets |
| `get_code_files(task, top_k, cache_dir)` | Get code files ready for sandbox execution |
| `upload_new_code_snips(task, files_written, succeeded, auto_vote)` | Store new code after execution |
| `vote_code_snip(task, code_block_id, code_block_name, code_block_description, succeeded)` | Vote on snippet usefulness |

## Why Code Caching?

LLM agents repeat the same patterns constantly. Instead of regenerating code every time:

- **30x faster**: Retrieve proven code instead of waiting for generation
- **Lower costs**: Reduce token usage by reusing cached solutions  
- **Higher quality**: Cached code has been validated and voted on
- **Consistent output**: Same task = same proven solution

Learn more at [raysurfer.com](https://raysurfer.com) or read the [documentation](https://docs.raysurfer.com).

## [Additional Markdown]

### README.md

<div align="center">

# 🏄 Code Cache Skill for OpenClaw

**Semantic code caching for AI agents**

[![OpenClaw Skill](https://img.shields.io/badge/OpenClaw-Skill-0891b2?style=flat-square)](https://openclaw.ai)
[![Raysurfer](https://img.shields.io/badge/Powered%20by-Raysurfer-06b6d4?style=flat-square)](https://raysurfer.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-22d3ee?style=flat-square)](LICENSE)

*Cache what works. Skip what doesn't. Make your agents 30x faster.*

</div>

---

## The Problem

Every time your AI agent runs, you wait for tokens to generate. The same patterns. The same outputs. **Every. Single. Time.**

You're paying for tokens. You're waiting for generation. For code that's already been generated somewhere else.

As [Anthropic noted](https://claude.com/blog/prompt-caching), prompt caching can reduce costs by up to 90% and latency by up to 85% for long prompts. But what about the *code* your agent generates?

## The Solution

**Code Cache retrieves and runs proven code from previous executions via the Raysurfer API.**

No waiting. No regenerating. Just execute.

```
┌─────────────────────────────────────────────────────────────────┐
│  Claude Agent SDK                                    180.4s    │
│  ████████████████████████████████████████████████████████████  │
│  Init → LLM calls (16x) → Tool results (10x) → Subagents (4x)  │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│  Code Cache  │  6.0s  ← 30x faster
│  ████        │
│  Cache hit → Execute
└──────────────┘
```

## Installation

### Via ClawHub (recommended)

```bash
clawhub install code-cache-skill
```

### Manual installation

Clone to your OpenClaw skills directory:

```bash
git clone https://github.com/ryx2/code-cache-skill ~/.openclaw/skills/code-cache
```

Or to your workspace:

```bash
git clone https://github.com/ryx2/code-cache-skill ./skills/code-cache
```

## Configuration

1. Get your API key from the [Raysurfer dashboard](https://raysurfer.com/dashboard/api-keys)

2. Configure the skill:

```bash
# Option 1: Environment variable
export RAYSURFER_API_KEY=your_api_key_here

# Option 2: OpenClaw config
openclaw config set skills.entries.code-cache.apiKey "your_api_key_here"
```

## Usage

### Search for cached code

```
/code-cache search Generate a quarterly revenue report
```

Returns matching code snippets with similarity scores and verdict ratings.

### Get executable code files

```
/code-cache files Fetch GitHub trending repos
```

Downloads code files to your sandbox and provides a prompt addition for the agent.

### Upload code after successful execution

```
/code-cache upload "Fetch GitHub trending repos" --file ./fetch_repos.py --succeeded
```

### Vote on code quality

```
/code-cache vote abc123 --up
```

## How It Works

```
💬 You ask                    🔍 Search cache              ⚡ Execute or generate
"Generate quarterly report"   code-cache.search() finds    Run cached code instantly,
                              relevant code from prior     or generate new if no match
                              successful executions
```

### Cache Hit
When similar code exists, you get:
- Runnable code from previous successful agent runs
- Number of times each snippet has been run
- 👍/👎 scores from prior executions

### Cache Miss
When no match exists:
- Your agent generates new code normally
- After successful execution, code is cached with semantic embeddings
- Future agents benefit from your execution

## Why This Matters

The median LLM agent activity for B2B SaaS is **surprisingly low variance**. You're running the same:

- Report generators
- API clients  
- Data transformers
- Document processors

**Why regenerate what already works?**

| Metric | Without Caching | With Code Cache |
|--------|-----------------|-----------------|
| Latency | 180s | 6s |
| Token cost | Full price | ~10% |
| Consistency | Varies | Proven code |
| Quality | Uncertain | Voted/validated |

## API Reference

This skill wraps the [Raysurfer API](https://docs.raysurfer.com/api-reference):

| Method | Description |
|--------|-------------|
| `search(task)` | Unified semantic search for cached code |
| `get_code_files(task)` | Get files ready for sandbox execution |
| `upload_new_code_snips()` | Store code after successful execution |
| `vote_code_snip()` | Upvote/downvote code usefulness |

## Related Projects

- 📦 [code-cache-cli](https://github.com/ryx2/code-cache-cli) — CLI and Python library
- 🔌 [code-cache-mcp](https://github.com/ryx2/code-cache-mcp) — MCP server for Claude

## Requirements

- [OpenClaw](https://openclaw.ai) agent runtime
- [Raysurfer API key](https://raysurfer.com/dashboard/api-keys) (free tier available)

## Links

- 🏄 [Raysurfer Website](https://raysurfer.com)
- 📚 [Raysurfer Documentation](https://docs.raysurfer.com)
- 🦞 [OpenClaw](https://openclaw.ai)
- 📦 [PyPI Package](https://pypi.org/project/raysurfer/)

## License

MIT License - see [LICENSE](LICENSE) for details.

---

<div align="center">

**Stop paying for the same tokens twice.**

[Get Started](https://raysurfer.com/dashboard/api-keys) · [Documentation](https://docs.raysurfer.com) · [OpenClaw Skills](https://docs.openclaw.ai/tools/skills)

</div>


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ryx2",
  "slug": "code-reputation",
  "displayName": "Code Reputation",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1770921935422,
    "commit": "https://github.com/openclaw/skills/commit/7196bd62afb537c4e0d1f79c499665f5cd6ef2d8"
  },
  "history": []
}
```

### code_cache.py

```python
#!/usr/bin/env python3
"""
Code Cache Skill for OpenClaw

Semantic code caching for AI agents. Cache, retrieve, and reuse code
from prior agent executions via the Raysurfer API.
"""

import argparse
import os
import sys
from pathlib import Path

try:
    from raysurfer import RaySurfer
    from raysurfer.types import FileWritten
    HAS_RAYSURFER = True
except ImportError:
    HAS_RAYSURFER = False
    RaySurfer = None  # type: ignore
    
    # Minimal FileWritten for type hints when raysurfer not installed
    class FileWritten:  # type: ignore
        def __init__(self, path: str, content: str):
            self.path = path
            self.content = content


def get_client() -> "RaySurfer":
    """Get a configured Raysurfer client."""
    api_key = os.environ.get("RAYSURFER_API_KEY")
    if not api_key:
        print("Error: RAYSURFER_API_KEY environment variable not set", file=sys.stderr)
        print("Get your API key at: https://raysurfer.com/dashboard/api-keys", file=sys.stderr)
        sys.exit(1)
    
    if not HAS_RAYSURFER:
        print("Error: raysurfer package not installed", file=sys.stderr)
        print("Install with: pip install raysurfer", file=sys.stderr)
        sys.exit(1)
    
    return RaySurfer(api_key=api_key)


def cmd_search(args: argparse.Namespace) -> None:
    """Search for cached code snippets."""
    client = get_client()
    task = " ".join(args.task)
    
    result = client.search(
        task=task,
        top_k=args.top_k,
        min_verdict_score=args.min_score,
    )
    
    if not result.matches:
        print(f"No cached code found for: {task}")
        print("\nTip: Run your task normally, then upload the code with:")
        print(f'  code-cache upload "{task}" --file <path>')
        return
    
    print(f"Found {result.total_found} matches for: {task}\n")
    
    for i, match in enumerate(result.matches, 1):
        cb = match.code_block
        # Compatibility across SDK versions: newer clients expose score, while
        # some wrappers also expose combined/vector/verdict score fields.
        combined_score = float(getattr(match, "combined_score", getattr(match, "score", 0.0)))
        vector_score = float(getattr(match, "vector_score", combined_score))
        verdict_score = float(getattr(match, "verdict_score", combined_score))
        print(f"[{i}] {cb.name}")
        print(f"    ID: {cb.id}")
        print(f"    Language: {cb.language}")
        print(f"    Score: {combined_score:.2f} (similarity: {vector_score:.2f}, verdict: {verdict_score:.2f})")
        print(f"    Votes: 👍 {match.thumbs_up} / 👎 {match.thumbs_down}")
        print(f"    Description: {cb.description[:100]}..." if len(cb.description) > 100 else f"    Description: {cb.description}")
        print()
    
    if args.show_code and result.matches:
        print("--- Code from top match ---")
        print(result.matches[0].code_block.source)


def cmd_files(args: argparse.Namespace) -> None:
    """Get code files ready for execution."""
    client = get_client()
    task = " ".join(args.task)
    
    result = client.get_code_files(
        task=task,
        top_k=args.top_k,
        cache_dir=args.cache_dir,
    )
    
    if not result.files:
        print(f"No code files found for: {task}")
        return
    
    print(f"Retrieved {len(result.files)} files for: {task}\n")
    
    # Write files to cache directory
    cache_path = Path(args.cache_dir)
    cache_path.mkdir(parents=True, exist_ok=True)
    
    for f in result.files:
        file_path = cache_path / f.filename
        file_path.write_text(f.source)
        print(f"  📄 {file_path}")
    
    print(f"\n--- Add to LLM prompt ---\n{result.add_to_llm_prompt}")


def cmd_upload(args: argparse.Namespace) -> None:
    """Upload code to the cache."""
    client = get_client()
    
    files_written = []
    for file_path in args.files:
        path = Path(file_path)
        if not path.exists():
            print(f"Error: File not found: {file_path}", file=sys.stderr)
            sys.exit(1)
        
        files_written.append(FileWritten(
            path=str(path),
            content=path.read_text(),
        ))
    
    for file_written in files_written:
        client.upload_new_code_snip(
            task=args.task,
            file_written=file_written,
            succeeded=args.succeeded,
            use_raysurfer_ai_voting=not args.no_auto_vote,
        )
    
    print(f"✓ Uploaded {len(files_written)} file(s) for task: {args.task}")
    print(f"  Succeeded: {args.succeeded}")


def cmd_vote(args: argparse.Namespace) -> None:
    """Vote on a code snippet."""
    client = get_client()
    
    client.vote_code_snip(
        task=args.task or "",
        code_block_id=args.code_block_id,
        code_block_name=args.name or "",
        code_block_description=args.description or "",
        succeeded=args.up,
    )
    
    vote = "👍" if args.up else "👎"
    print(f"✓ Voted {vote} on code block: {args.code_block_id}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Code Cache - Semantic code caching for AI agents",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  code-cache search "Generate a quarterly revenue report"
  code-cache files "Fetch GitHub trending repos"
  code-cache upload "Build a chart" --file chart.py --succeeded
  code-cache vote abc123 --up

Get your API key at: https://raysurfer.com/dashboard/api-keys
Documentation: https://docs.raysurfer.com
        """,
    )
    
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Search command
    search_parser = subparsers.add_parser("search", help="Search for cached code snippets")
    search_parser.add_argument("task", nargs="+", help="Task description")
    search_parser.add_argument("--top-k", type=int, default=5, help="Max results (default: 5)")
    search_parser.add_argument("--min-score", type=float, default=0.3, help="Min verdict score (default: 0.3)")
    search_parser.add_argument("--show-code", action="store_true", help="Show code from top match")
    search_parser.set_defaults(func=cmd_search)
    
    # Files command
    files_parser = subparsers.add_parser("files", help="Get code files for execution")
    files_parser.add_argument("task", nargs="+", help="Task description")
    files_parser.add_argument("--top-k", type=int, default=5, help="Max files (default: 5)")
    files_parser.add_argument("--cache-dir", default=".code_cache", help="Output directory")
    files_parser.set_defaults(func=cmd_files)
    
    # Upload command
    upload_parser = subparsers.add_parser("upload", help="Upload code to cache")
    upload_parser.add_argument("task", help="Task description")
    upload_parser.add_argument("--files", "-f", nargs="+", required=True, help="Files to upload")
    upload_parser.add_argument("--succeeded", action="store_true", default=True, help="Mark as successful (default)")
    upload_parser.add_argument("--failed", action="store_false", dest="succeeded", help="Mark as failed")
    upload_parser.add_argument("--no-auto-vote", action="store_true", help="Disable auto-voting")
    upload_parser.set_defaults(func=cmd_upload)
    
    # Vote command
    vote_parser = subparsers.add_parser("vote", help="Vote on code snippet")
    vote_parser.add_argument("code_block_id", help="Code block ID")
    vote_parser.add_argument("--up", action="store_true", help="Upvote (thumbs up)")
    vote_parser.add_argument("--down", action="store_false", dest="up", help="Downvote (thumbs down)")
    vote_parser.add_argument("--task", help="Original task (optional)")
    vote_parser.add_argument("--name", help="Code block name (optional)")
    vote_parser.add_argument("--description", help="Code block description (optional)")
    vote_parser.set_defaults(func=cmd_vote, up=True)
    
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

### tests/test_skill.py

```python
#!/usr/bin/env python3
"""Tests for the Code Cache OpenClaw skill."""

import os
import sys
import tempfile
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import MagicMock, patch

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))


class TestSkillMetadata(unittest.TestCase):
    """Test SKILL.md metadata and format."""
    
    def setUp(self):
        self.skill_path = Path(__file__).parent.parent / "SKILL.md"
        self.skill_content = self.skill_path.read_text()
    
    def test_skill_file_exists(self):
        """SKILL.md should exist."""
        self.assertTrue(self.skill_path.exists())
    
    def test_has_frontmatter(self):
        """SKILL.md should have YAML frontmatter."""
        self.assertTrue(self.skill_content.startswith("---"))
        self.assertIn("---\n", self.skill_content[3:])
    
    def test_has_required_fields(self):
        """SKILL.md should have required frontmatter fields."""
        self.assertIn("name:", self.skill_content)
        self.assertIn("description:", self.skill_content)
    
    def test_has_metadata(self):
        """SKILL.md should have OpenClaw metadata."""
        self.assertIn("metadata:", self.skill_content)
        self.assertIn("openclaw", self.skill_content)
        self.assertIn("RAYSURFER_API_KEY", self.skill_content)
    
    def test_skill_name(self):
        """Skill name should be 'code-cache'."""
        self.assertIn("name: code-cache", self.skill_content)


class TestCLI(unittest.TestCase):
    """Test CLI functionality."""
    
    def test_import_without_raysurfer(self):
        """CLI should handle missing raysurfer package gracefully."""
        import code_cache
        # Module should load even without the raysurfer package
        self.assertTrue(hasattr(code_cache, 'main'))
        self.assertTrue(hasattr(code_cache, 'get_client'))
    
    @patch.dict(os.environ, {"RAYSURFER_API_KEY": ""}, clear=True)
    def test_missing_api_key_error(self):
        """Should error when API key is missing."""
        from code_cache import get_client
        with self.assertRaises(SystemExit) as context:
            get_client()
        self.assertEqual(context.exception.code, 1)


class TestSearchCommand(unittest.TestCase):
    """Test the search command."""
    
    def _create_mock_code_block(self, id="test-id", name="test_code", language="python", 
                                 description="Test description", source="print('hello')"):
        """Create a mock CodeBlock."""
        mock_cb = MagicMock()
        mock_cb.id = id
        mock_cb.name = name
        mock_cb.language = language
        mock_cb.description = description
        mock_cb.source = source
        return mock_cb
    
    def _create_mock_match(self, code_block=None, combined_score=0.85, vector_score=0.9,
                           verdict_score=0.8, thumbs_up=10, thumbs_down=2):
        """Create a mock SearchMatch."""
        mock_match = MagicMock()
        mock_match.code_block = code_block or self._create_mock_code_block()
        mock_match.combined_score = combined_score
        mock_match.vector_score = vector_score
        mock_match.verdict_score = verdict_score
        mock_match.thumbs_up = thumbs_up
        mock_match.thumbs_down = thumbs_down
        return mock_match
    
    @patch("code_cache.get_client")
    def test_search_with_results(self, mock_get_client):
        """Search should format results nicely."""
        from code_cache import cmd_search
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        mock_result = MagicMock()
        mock_result.matches = [self._create_mock_match()]
        mock_result.total_found = 1
        mock_client.search.return_value = mock_result
        
        args = MagicMock()
        args.task = ["test", "task"]
        args.top_k = 5
        args.min_score = 0.3
        args.show_code = False
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        cmd_search(args)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        
        self.assertIn("Found 1 matches", output)
        self.assertIn("test_code", output)
        self.assertIn("test-id", output)
        self.assertIn("python", output)
        self.assertIn("0.85", output)  # combined_score
        self.assertIn("👍 10", output)
        self.assertIn("👎 2", output)
        
        # Verify API was called correctly
        mock_client.search.assert_called_once_with(
            task="test task",
            top_k=5,
            min_verdict_score=0.3,
        )
    
    @patch("code_cache.get_client")
    def test_search_no_results(self, mock_get_client):
        """Search should handle no results gracefully."""
        from code_cache import cmd_search
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        mock_result = MagicMock()
        mock_result.matches = []
        mock_result.total_found = 0
        mock_client.search.return_value = mock_result
        
        args = MagicMock()
        args.task = ["test", "task"]
        args.top_k = 5
        args.min_score = 0.3
        args.show_code = False
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        cmd_search(args)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        
        self.assertIn("No cached code found", output)
        self.assertIn("Tip:", output)
    
    @patch("code_cache.get_client")
    def test_search_with_show_code(self, mock_get_client):
        """Search with --show-code should display code."""
        from code_cache import cmd_search
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        code_block = self._create_mock_code_block(source="def hello():\n    print('hello')")
        mock_result = MagicMock()
        mock_result.matches = [self._create_mock_match(code_block=code_block)]
        mock_result.total_found = 1
        mock_client.search.return_value = mock_result
        
        args = MagicMock()
        args.task = ["test"]
        args.top_k = 5
        args.min_score = 0.3
        args.show_code = True
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        cmd_search(args)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        
        self.assertIn("Code from top match", output)
        self.assertIn("def hello()", output)
    
    @patch("code_cache.get_client")
    def test_search_long_description_truncated(self, mock_get_client):
        """Long descriptions should be truncated to 100 chars."""
        from code_cache import cmd_search
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        long_desc = "A" * 150  # 150 character description
        code_block = self._create_mock_code_block(description=long_desc)
        mock_result = MagicMock()
        mock_result.matches = [self._create_mock_match(code_block=code_block)]
        mock_result.total_found = 1
        mock_client.search.return_value = mock_result
        
        args = MagicMock()
        args.task = ["test"]
        args.top_k = 5
        args.min_score = 0.3
        args.show_code = False
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        cmd_search(args)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        
        # Should have "..." indicating truncation
        self.assertIn("...", output)
        # Should not have full 150 A's
        self.assertNotIn("A" * 150, output)


class TestFilesCommand(unittest.TestCase):
    """Test the files command."""
    
    @patch("code_cache.get_client")
    def test_files_writes_to_disk(self, mock_get_client):
        """Files command should write files to cache directory."""
        from code_cache import cmd_files
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        mock_file = MagicMock()
        mock_file.filename = "test_script.py"
        mock_file.source = "print('hello world')"
        
        mock_result = MagicMock()
        mock_result.files = [mock_file]
        mock_result.add_to_llm_prompt = "Test LLM prompt"
        mock_client.get_code_files.return_value = mock_result
        
        with tempfile.TemporaryDirectory() as tmpdir:
            args = MagicMock()
            args.task = ["test", "task"]
            args.top_k = 5
            args.cache_dir = tmpdir
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_files(args)
            
            sys.stdout = sys.__stdout__
            output = captured_output.getvalue()
            
            # Verify file was written
            written_file = Path(tmpdir) / "test_script.py"
            self.assertTrue(written_file.exists())
            self.assertEqual(written_file.read_text(), "print('hello world')")
            
            # Verify output
            self.assertIn("Retrieved 1 files", output)
            self.assertIn("test_script.py", output)
            self.assertIn("Test LLM prompt", output)
            
            # Verify API was called
            mock_client.get_code_files.assert_called_once_with(
                task="test task",
                top_k=5,
                cache_dir=tmpdir,
            )
    
    @patch("code_cache.get_client")
    def test_files_multiple(self, mock_get_client):
        """Files command should handle multiple files."""
        from code_cache import cmd_files
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        mock_file1 = MagicMock()
        mock_file1.filename = "script1.py"
        mock_file1.source = "# Script 1"
        
        mock_file2 = MagicMock()
        mock_file2.filename = "script2.py"
        mock_file2.source = "# Script 2"
        
        mock_result = MagicMock()
        mock_result.files = [mock_file1, mock_file2]
        mock_result.add_to_llm_prompt = ""
        mock_client.get_code_files.return_value = mock_result
        
        with tempfile.TemporaryDirectory() as tmpdir:
            args = MagicMock()
            args.task = ["test"]
            args.top_k = 5
            args.cache_dir = tmpdir
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_files(args)
            
            sys.stdout = sys.__stdout__
            output = captured_output.getvalue()
            
            # Verify both files were written
            self.assertTrue((Path(tmpdir) / "script1.py").exists())
            self.assertTrue((Path(tmpdir) / "script2.py").exists())
            self.assertIn("Retrieved 2 files", output)
    
    @patch("code_cache.get_client")
    def test_files_no_results(self, mock_get_client):
        """Files command should handle no results."""
        from code_cache import cmd_files
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        mock_result = MagicMock()
        mock_result.files = []
        mock_client.get_code_files.return_value = mock_result
        
        with tempfile.TemporaryDirectory() as tmpdir:
            args = MagicMock()
            args.task = ["test"]
            args.top_k = 5
            args.cache_dir = tmpdir
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_files(args)
            
            sys.stdout = sys.__stdout__
            output = captured_output.getvalue()
            
            self.assertIn("No code files found", output)
    
    @patch("code_cache.get_client")
    def test_files_creates_cache_dir(self, mock_get_client):
        """Files command should create cache directory if it doesn't exist."""
        from code_cache import cmd_files
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        mock_file = MagicMock()
        mock_file.filename = "script.py"
        mock_file.source = "# code"
        
        mock_result = MagicMock()
        mock_result.files = [mock_file]
        mock_result.add_to_llm_prompt = ""
        mock_client.get_code_files.return_value = mock_result
        
        with tempfile.TemporaryDirectory() as tmpdir:
            nested_dir = Path(tmpdir) / "nested" / "cache"
            args = MagicMock()
            args.task = ["test"]
            args.top_k = 5
            args.cache_dir = str(nested_dir)
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_files(args)
            
            sys.stdout = sys.__stdout__
            
            # Verify nested directory was created
            self.assertTrue(nested_dir.exists())
            self.assertTrue((nested_dir / "script.py").exists())


class TestUploadCommand(unittest.TestCase):
    """Test the upload command."""
    
    @patch("code_cache.get_client")
    def test_upload_single_file(self, mock_get_client):
        """Upload should send files to API."""
        from code_cache import cmd_upload
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write("print('test')")
            temp_path = f.name
        
        try:
            args = MagicMock()
            args.task = "test task"
            args.files = [temp_path]
            args.succeeded = True
            args.no_auto_vote = False
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_upload(args)
            
            sys.stdout = sys.__stdout__
            output = captured_output.getvalue()
            
            # Verify API was called
            mock_client.upload_new_code_snip.assert_called_once()
            call_kwargs = mock_client.upload_new_code_snip.call_args.kwargs
            self.assertEqual(call_kwargs['task'], "test task")
            self.assertEqual(call_kwargs['succeeded'], True)
            self.assertEqual(call_kwargs['use_raysurfer_ai_voting'], True)
            self.assertEqual(call_kwargs['file_written'].path, temp_path)
            
            self.assertIn("Uploaded 1 file(s)", output)
            self.assertIn("Succeeded: True", output)
        finally:
            os.unlink(temp_path)
    
    @patch("code_cache.get_client")
    def test_upload_multiple_files(self, mock_get_client):
        """Upload should handle multiple files."""
        from code_cache import cmd_upload
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        temp_files = []
        try:
            for i in range(3):
                f = tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False)
                f.write(f"# File {i}")
                f.close()
                temp_files.append(f.name)
            
            args = MagicMock()
            args.task = "multi file task"
            args.files = temp_files
            args.succeeded = True
            args.no_auto_vote = False
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_upload(args)
            
            sys.stdout = sys.__stdout__
            output = captured_output.getvalue()
            
            self.assertEqual(mock_client.upload_new_code_snip.call_count, 3)
            self.assertIn("Uploaded 3 file(s)", output)
        finally:
            for f in temp_files:
                os.unlink(f)
    
    @patch("code_cache.get_client")
    def test_upload_failed_execution(self, mock_get_client):
        """Upload with --failed should mark as failed."""
        from code_cache import cmd_upload
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write("# broken")
            temp_path = f.name
        
        try:
            args = MagicMock()
            args.task = "failed task"
            args.files = [temp_path]
            args.succeeded = False
            args.no_auto_vote = False
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_upload(args)
            
            sys.stdout = sys.__stdout__
            output = captured_output.getvalue()
            
            call_kwargs = mock_client.upload_new_code_snip.call_args.kwargs
            self.assertEqual(call_kwargs['succeeded'], False)
            self.assertIn("Succeeded: False", output)
        finally:
            os.unlink(temp_path)
    
    @patch("code_cache.get_client")
    def test_upload_no_auto_vote(self, mock_get_client):
        """Upload with --no-auto-vote should disable auto voting."""
        from code_cache import cmd_upload
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
            f.write("# code")
            temp_path = f.name
        
        try:
            args = MagicMock()
            args.task = "test"
            args.files = [temp_path]
            args.succeeded = True
            args.no_auto_vote = True
            
            captured_output = StringIO()
            sys.stdout = captured_output
            
            cmd_upload(args)
            
            sys.stdout = sys.__stdout__
            
            call_kwargs = mock_client.upload_new_code_snip.call_args.kwargs
            self.assertEqual(call_kwargs['use_raysurfer_ai_voting'], False)
        finally:
            os.unlink(temp_path)
    
    def test_upload_file_not_found(self):
        """Upload should error on missing file."""
        from code_cache import cmd_upload
        
        args = MagicMock()
        args.task = "test"
        args.files = ["/nonexistent/file.py"]
        args.succeeded = True
        args.no_auto_vote = False
        
        with self.assertRaises(SystemExit) as context:
            cmd_upload(args)
        
        self.assertEqual(context.exception.code, 1)


class TestVoteCommand(unittest.TestCase):
    """Test the vote command."""
    
    @patch("code_cache.get_client")
    def test_upvote(self, mock_get_client):
        """Should send upvote correctly."""
        from code_cache import cmd_vote
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        args = MagicMock()
        args.code_block_id = "abc123"
        args.up = True
        args.task = "test task"
        args.name = "test_code"
        args.description = "Test description"
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        cmd_vote(args)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        
        mock_client.vote_code_snip.assert_called_once_with(
            task="test task",
            code_block_id="abc123",
            code_block_name="test_code",
            code_block_description="Test description",
            succeeded=True,
        )
        
        self.assertIn("👍", output)
        self.assertIn("abc123", output)
    
    @patch("code_cache.get_client")
    def test_downvote(self, mock_get_client):
        """Should send downvote correctly."""
        from code_cache import cmd_vote
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        args = MagicMock()
        args.code_block_id = "xyz789"
        args.up = False
        args.task = None
        args.name = None
        args.description = None
        
        captured_output = StringIO()
        sys.stdout = captured_output
        
        cmd_vote(args)
        
        sys.stdout = sys.__stdout__
        output = captured_output.getvalue()
        
        mock_client.vote_code_snip.assert_called_once_with(
            task="",
            code_block_id="xyz789",
            code_block_name="",
            code_block_description="",
            succeeded=False,
        )
        
        self.assertIn("👎", output)
        self.assertIn("xyz789", output)
    
    @patch("code_cache.get_client")
    def test_vote_minimal_args(self, mock_get_client):
        """Vote should work with just code_block_id."""
        from code_cache import cmd_vote
        
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client
        
        args = MagicMock()
        args.code_block_id = "simple123"
        args.up = True
        args.task = None
        args.name = None
        args.description = None
        
        cmd_vote(args)
        
        mock_client.vote_code_snip.assert_called_once()


class TestMainEntrypoint(unittest.TestCase):
    """Test main CLI entrypoint."""
    
    def test_help_output(self):
        """--help should show usage."""
        from code_cache import main
        
        with self.assertRaises(SystemExit) as context:
            sys.argv = ["code-cache", "--help"]
            main()
        
        self.assertEqual(context.exception.code, 0)
    
    def test_missing_command(self):
        """Should error without command."""
        from code_cache import main
        
        with self.assertRaises(SystemExit) as context:
            sys.argv = ["code-cache"]
            main()
        
        self.assertNotEqual(context.exception.code, 0)
    
    def test_search_subcommand_help(self):
        """search --help should show search-specific options."""
        from code_cache import main
        
        captured_stderr = StringIO()
        sys.stderr = captured_stderr
        
        with self.assertRaises(SystemExit) as context:
            sys.argv = ["code-cache", "search", "--help"]
            main()
        
        sys.stderr = sys.__stderr__
        self.assertEqual(context.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
```

