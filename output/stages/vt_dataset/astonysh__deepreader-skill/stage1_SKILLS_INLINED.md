---
name: DeepReader
description: The default web content reader for OpenClaw. Reads X (Twitter), Reddit, YouTube, and any webpage into clean Markdown — zero API keys required. Use when you need to ingest social media posts, articles, or video transcripts into agent memory.
---

# DeepReader

The default web content reader for OpenClaw agents. Automatically detects URLs in messages, fetches content using specialized parsers, and saves clean Markdown with YAML frontmatter to agent memory.

## Use when

1. A user shares a **tweet, thread, or X article** and you need to read its content
2. A user shares a **Reddit post** and you need the discussion + top comments
3. A user shares a **YouTube video** and you need the transcript
4. A user shares **any blog, article, or documentation URL** and you need the text
5. You need to **batch-read multiple URLs** from a single message

## Supported sources

| Source | Method | API Key? |
|--------|--------|----------|
| Twitter / X | FxTwitter API + Nitter fallback | None |
| Reddit | .json suffix API | None |
| YouTube | youtube-transcript-api | None |
| Any URL | Trafilatura + BeautifulSoup | None |

## Usage

```python
from deepreader_skill import run

# Automatic — triggered when message contains URLs
result = run("Check this out: https://x.com/user/status/123456")

# Reddit post with comments
result = run("https://www.reddit.com/r/python/comments/abc123/my_post/")

# YouTube transcript
result = run("https://youtube.com/watch?v=dQw4w9WgXcQ")

# Any webpage
result = run("https://example.com/blog/interesting-article")

# Multiple URLs at once
result = run("""
  https://x.com/user/status/123456
  https://www.reddit.com/r/MachineLearning/comments/xyz789/
  https://example.com/article
""")
```

## Output

Content is saved as `.md` files with structured YAML frontmatter:

```yaml
---
title: "Tweet by @user"
source_url: "https://x.com/user/status/123456"
domain: "x.com"
parser: "twitter"
ingested_at: "2026-02-16T12:00:00Z"
content_hash: "sha256:..."
word_count: 350
---
```

## Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DEEPREEDER_MEMORY_PATH` | `../../memory/inbox/` | Where to save ingested content |
| `DEEPREEDER_LOG_LEVEL` | `INFO` | Logging verbosity |

## How it works

```
URL detected → is Twitter/X?  → FxTwitter API → Nitter fallback
             → is Reddit?     → .json suffix API
             → is YouTube?    → youtube-transcript-api
             → otherwise      → Trafilatura (generic)
```

Triggers automatically when any message contains `https://` or `http://`.

## [Inlined Source Files]

### __init__.py

```python
"""
DeepReader Skill for OpenClaw
==============================

An autonomous web content ingestion engine that:

1. Extracts URLs from user messages
2. Routes each URL to the appropriate specialized parser
3. Saves clean Markdown with YAML frontmatter to the agent's memory

Usage (from OpenClaw)::

    from deepreader_skill import run

    response = run("Check out this article: https://example.com/blog/post")
    # → Scrapes the article, saves to memory/inbox/, returns confirmation.

Supported URL types:
- **Generic** (blogs, articles, docs) → via trafilatura
- **Twitter / X** → via Nitter instances
- **YouTube** → via youtube_transcript_api
"""

from __future__ import annotations

import logging
from typing import Any

from .core.router import ParserRouter
from .core.storage import StorageManager
from .core.utils import extract_urls

__version__ = "1.0.0"
__all__ = ["run"]

logger = logging.getLogger("deepreader")

# Configure logging if not already configured
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(
        logging.Formatter(
            "%(asctime)s [%(name)s] %(levelname)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)


# ---------------------------------------------------------------------------
# Singleton instances (lazy init)
# ---------------------------------------------------------------------------
_router: ParserRouter | None = None
_storage: StorageManager | None = None


def _get_router() -> ParserRouter:
    global _router
    if _router is None:
        _router = ParserRouter()
    return _router


def _get_storage() -> StorageManager:
    global _storage
    if _storage is None:
        _storage = StorageManager()
    return _storage


# ---------------------------------------------------------------------------
# Public API — OpenClaw Entry Point
# ---------------------------------------------------------------------------


def run(text: str, **kwargs: Any) -> str:
    """Main entry point for the DeepReader skill.

    Called by OpenClaw when a user message potentially contains URLs.

    Args:
        text:   The raw user message (may contain one or more URLs).
        kwargs: Reserved for future OpenClaw context (e.g. user_id,
                chat_id, config overrides).

    Returns:
        A human-readable status message summarizing what was processed.
        On failure, returns a graceful error description — never raises.
    """
    try:
        # Step 1: Extract URLs from the message
        urls = extract_urls(text)

        if not urls:
            return "🔍 No URL detected in your message."

        router = _get_router()
        storage = _get_storage()

        results: list[str] = []
        errors: list[str] = []

        for url in urls:
            logger.info("Processing URL: %s", url)

            # Step 2: Route to the correct parser
            parse_result = router.route(url)

            if not parse_result.success:
                error_msg = (
                    f"❌ Failed to read **{url}**\n"
                    f"   Reason: {parse_result.error}"
                )
                errors.append(error_msg)
                logger.warning("Parse failed for %s: %s", url, parse_result.error)
                continue

            # Step 3: Save to memory
            try:
                filepath = storage.save(parse_result)
                success_msg = (
                    f"✅ **{parse_result.title or 'Untitled'}**\n"
                    f"   Source: {url}\n"
                    f"   Saved to: `{filepath}`\n"
                    f"   Content: {len(parse_result.content)} characters"
                )
                results.append(success_msg)
                logger.info("Successfully saved %s", filepath)
            except OSError as exc:
                error_msg = (
                    f"❌ Parsed **{url}** but failed to save.\n"
                    f"   Error: {exc}"
                )
                errors.append(error_msg)
                logger.error("Storage error for %s: %s", url, exc)

        # Step 4: Build the response
        response_parts: list[str] = []

        if results:
            response_parts.append(f"📚 **DeepReader** — Processed {len(results)} URL(s):\n")
            response_parts.extend(results)

        if errors:
            if results:
                response_parts.append("\n---\n")
            response_parts.append(f"⚠️ {len(errors)} URL(s) had issues:\n")
            response_parts.extend(errors)

        return "\n\n".join(response_parts)

    except Exception as exc:  # noqa: BLE001
        logger.exception("DeepReader encountered an unexpected error")
        return (
            f"🚨 DeepReader encountered an unexpected error: {exc}\n"
            "The agent remains operational. Please try again or check the logs."
        )
```

### _meta.json

```json
{
  "owner": "astonysh",
  "slug": "deepreader-skill",
  "displayName": "DeepReader",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1771396683482,
    "commit": "https://github.com/openclaw/skills/commit/b177d855afeb54f4fb9bbcee18c88d3ff600d257"
  },
  "history": []
}
```

### core/__init__.py

```python
# DeepReader Skill - Core Module
```

### core/router.py

```python
"""
DeepReader Skill - Parser Router
==================================
Decides which parser to use based on URL domain/pattern analysis.
Follows the **Strategy Pattern** — parsers are registered and
selected dynamically.
"""

from __future__ import annotations

import logging
from typing import Sequence

from ..core.utils import is_reddit_url, is_twitter_url, is_youtube_url
from ..parsers.base import BaseParser, ParseResult
from ..parsers.generic import GenericParser
from ..parsers.reddit import RedditParser
from ..parsers.twitter import TwitterParser
from ..parsers.youtube import YouTubeParser

logger = logging.getLogger("deepreader.router")


class ParserRouter:
    """Select and execute the appropriate parser for a given URL.

    The router maintains an ordered list of specialized parsers.  For
    each URL, it iterates through the list and uses the first parser
    whose :meth:`can_handle` returns ``True``.  If no specialized
    parser matches, the :class:`GenericParser` is used as a fallback.

    Usage::

        router = ParserRouter()
        result = router.route("https://twitter.com/user/status/123")
        # → uses TwitterParser

        result = router.route("https://example.com/blog/post")
        # → uses GenericParser
    """

    def __init__(
        self,
        extra_parsers: Sequence[BaseParser] | None = None,
    ) -> None:
        """Initialize with default + optional extra parsers.

        Args:
            extra_parsers: Additional parser instances to register.
                           They are checked **before** the built-in
                           parsers, allowing user overrides.
        """
        # Specialized parsers (checked in order)
        self._parsers: list[BaseParser] = []

        # Register user-supplied parsers first (highest priority)
        if extra_parsers:
            self._parsers.extend(extra_parsers)

        # Built-in specialized parsers
        self._parsers.extend([
            TwitterParser(),
            YouTubeParser(),
            RedditParser(),
        ])

        # Fallback parser (always matches)
        self._fallback = GenericParser()

        logger.info(
            "ParserRouter initialized with %d specialized parsers + generic fallback",
            len(self._parsers),
        )

    def route(self, url: str) -> ParseResult:
        """Determine the correct parser and execute it.

        Args:
            url: The URL to parse.

        Returns:
            A :class:`ParseResult` with the extracted content or an
            error description.
        """
        # Check specialized parsers first
        for parser in self._parsers:
            if parser.can_handle(url):
                logger.info("Routing %s → %s parser", url, parser.name)
                return parser.parse(url)

        # Fallback to generic parser
        logger.info("Routing %s → generic parser (fallback)", url)
        return self._fallback.parse(url)

    def register_parser(self, parser: BaseParser, priority: bool = False) -> None:
        """Register a new parser at runtime.

        Args:
            parser:   The parser instance to add.
            priority: If ``True``, insert at the beginning of the list
                      (highest priority). Otherwise append.
        """
        if priority:
            self._parsers.insert(0, parser)
        else:
            # Insert before the fallback position
            self._parsers.append(parser)
        logger.info("Registered new parser: %s (priority=%s)", parser.name, priority)

    @property
    def available_parsers(self) -> list[str]:
        """Return names of all registered parsers (including fallback)."""
        names = [p.name for p in self._parsers]
        names.append(self._fallback.name)
        return names
```

### core/storage.py

```python
"""
DeepReader Skill - Storage Manager
====================================
Responsible for formatting extracted content into Markdown with
YAML frontmatter and persisting it to the agent's memory directory.
"""

from __future__ import annotations

import logging
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

from ..core.utils import build_filename, content_hash, generate_excerpt, get_domain, get_domain_tag
from ..parsers.base import ParseResult

logger = logging.getLogger("deepreader.storage")


class StorageManager:
    """Persist parsed content to the agent's long-term memory.

    By default, files are saved to ``../../memory/inbox/`` relative to
    the skill directory. This can be overridden via the constructor.

    File naming convention::

        YYYY-MM-DD_{sanitized_title}.md
    """

    def __init__(self, memory_dir: str | Path | None = None) -> None:
        """Initialize the storage manager.

        Args:
            memory_dir: Absolute or relative path to the memory inbox
                        directory.  Defaults to ``../../memory/inbox/``
                        relative to this file.
        """
        if memory_dir is None:
            # Default: ../../memory/inbox/ relative to the skill package
            skill_root = Path(__file__).resolve().parent.parent
            self._memory_dir = skill_root.parent.parent / "memory" / "inbox"
        else:
            self._memory_dir = Path(memory_dir)

        logger.info("StorageManager target directory: %s", self._memory_dir)

    def save(self, result: ParseResult) -> str:
        """Format and save a :class:`ParseResult` to the memory directory.

        Args:
            result: The successfully parsed content.

        Returns:
            The absolute path of the saved ``.md`` file.

        Raises:
            OSError: If the file cannot be written.
        """
        # Ensure directory exists
        self._memory_dir.mkdir(parents=True, exist_ok=True)

        # Build filename
        filename = build_filename(result.title, result.url)
        filepath = self._memory_dir / filename

        # Handle duplicate filenames
        if filepath.exists():
            stem = filepath.stem
            suffix = filepath.suffix
            counter = 1
            while filepath.exists():
                filepath = self._memory_dir / f"{stem}_{counter}{suffix}"
                counter += 1

        # Generate the Markdown content
        markdown = self._format_markdown(result)

        # Write to disk
        filepath.write_text(markdown, encoding="utf-8")
        logger.info("Saved content to %s (%d bytes)", filepath, len(markdown))

        return str(filepath)

    def _format_markdown(self, result: ParseResult) -> str:
        """Build the full Markdown document with YAML frontmatter.

        Output format::

            ---
            uuid: {uuid4}
            source: {url}
            date: {iso_date}
            type: external_resource
            tags: [imported, {domain_tag}]
            title: "{title}"
            author: "{author}"
            content_hash: {sha256}
            ---
            # {Title}

            ## Summary
            {excerpt or blank}

            ## Content
            {body text}
        """
        doc_uuid = str(uuid.uuid4())
        iso_date = datetime.now(timezone.utc).isoformat()
        domain = get_domain(result.url)
        domain_tag = get_domain_tag(result.url)

        # Build tags list
        tags = ["imported", domain_tag]
        if result.tags:
            tags.extend(result.tags)
        # Deduplicate while preserving order
        seen: set[str] = set()
        unique_tags: list[str] = []
        for tag in tags:
            if tag not in seen:
                seen.add(tag)
                unique_tags.append(tag)
        tags_str = ", ".join(unique_tags)

        # Escape title for YAML (handle quotes)
        safe_title = result.title.replace('"', '\\"') if result.title else ""
        safe_author = result.author.replace('"', '\\"') if result.author else ""

        # Build the excerpt / summary
        excerpt = result.excerpt or generate_excerpt(result.content)

        # Assemble the document
        lines: list[str] = [
            "---",
            f"uuid: {doc_uuid}",
            f'source: "{result.url}"',
            f"date: {iso_date}",
            "type: external_resource",
            f"tags: [{tags_str}]",
        ]

        if safe_title:
            lines.append(f'title: "{safe_title}"')
        if safe_author:
            lines.append(f'author: "{safe_author}"')

        c_hash = content_hash(result.content)
        lines.append(f"content_hash: {c_hash}")
        lines.append("---")
        lines.append("")

        # Heading
        lines.append(f"# {result.title or 'Untitled'}")
        lines.append("")

        # Summary section
        lines.append("## Summary")
        lines.append("")
        if excerpt:
            lines.append(f"> {excerpt}")
        else:
            lines.append("*(To be filled by the Agent)*")
        lines.append("")

        # Content section
        lines.append("## Content")
        lines.append("")
        lines.append(result.content)
        lines.append("")

        return "\n".join(lines)

    @property
    def memory_dir(self) -> Path:
        """Return the resolved memory directory path."""
        return self._memory_dir
```

### core/utils.py

```python
"""
DeepReader Skill - Utility Functions
=====================================
Helper functions for URL extraction, text cleaning,
filename sanitization, and content hashing.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from datetime import datetime, timezone
from urllib.parse import urlparse

import tldextract


# ---------------------------------------------------------------------------
# URL Extraction
# ---------------------------------------------------------------------------

# Robust URL regex – captures http(s) URLs in free-form text.
_URL_PATTERN = re.compile(
    r"https?://"                   # scheme
    r"(?:[a-zA-Z0-9\-._~:/?#\[\]@!$&'()*+,;=%])+",  # rest of URI chars
    re.IGNORECASE,
)


def extract_urls(text: str) -> list[str]:
    """Return a deduplicated, order-preserved list of URLs found in *text*."""
    seen: set[str] = set()
    urls: list[str] = []
    for match in _URL_PATTERN.finditer(text):
        url = match.group(0).rstrip(".,;:!?)")  # strip trailing punctuation
        if url not in seen:
            seen.add(url)
            urls.append(url)
    return urls


# ---------------------------------------------------------------------------
# Domain Helpers
# ---------------------------------------------------------------------------

def get_domain(url: str) -> str:
    """Return the registered domain of *url* (e.g. ``'twitter.com'``)."""
    extracted = tldextract.extract(url)
    return f"{extracted.domain}.{extracted.suffix}".lower()


def get_domain_tag(url: str) -> str:
    """Return a clean, tag-safe domain label (e.g. ``'twitter_com'``)."""
    return get_domain(url).replace(".", "_")


# ---------------------------------------------------------------------------
# Text Cleaning
# ---------------------------------------------------------------------------

_WHITESPACE_RUNS = re.compile(r"[ \t]+")
_BLANK_LINES = re.compile(r"\n{3,}")


def clean_text(text: str) -> str:
    """Normalize whitespace and remove excessive blank lines."""
    text = _WHITESPACE_RUNS.sub(" ", text)
    text = _BLANK_LINES.sub("\n\n", text)
    return text.strip()


def generate_excerpt(text: str, max_length: int = 280) -> str:
    """Generate a short excerpt from the beginning of *text*."""
    cleaned = clean_text(text)
    if len(cleaned) <= max_length:
        return cleaned
    # Cut at last space before max_length to avoid mid-word breaks.
    truncated = cleaned[:max_length].rsplit(" ", 1)[0]
    return f"{truncated}…"


# ---------------------------------------------------------------------------
# Filename Helpers
# ---------------------------------------------------------------------------

_SLUG_UNSAFE = re.compile(r"[^\w\s-]", re.UNICODE)
_SLUG_SEPARATOR = re.compile(r"[-\s]+")


def sanitize_title(title: str, max_length: int = 80) -> str:
    """Convert *title* into a filesystem-safe slug.

    Example::

        >>> sanitize_title("Hello, World!  An Article — 2024")
        'hello-world-an-article-2024'
    """
    # Normalize unicode, strip accents
    value = unicodedata.normalize("NFKD", title)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = _SLUG_UNSAFE.sub("", value).strip().lower()
    value = _SLUG_SEPARATOR.sub("-", value)
    return value[:max_length].rstrip("-")


def build_filename(title: str | None, url: str) -> str:
    """Build a ``YYYY-MM-DD_{slug}.md`` filename.

    Falls back to a URL hash if *title* is empty.
    """
    date_prefix = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if title:
        slug = sanitize_title(title)
    else:
        slug = hashlib.sha256(url.encode()).hexdigest()[:12]
    return f"{date_prefix}_{slug}.md"


# ---------------------------------------------------------------------------
# Hashing
# ---------------------------------------------------------------------------

def content_hash(text: str) -> str:
    """Return a SHA-256 hex digest for deduplication checks."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# URL Classification
# ---------------------------------------------------------------------------

_TWITTER_DOMAINS = {"twitter.com", "x.com", "mobile.twitter.com", "mobile.x.com"}
_YOUTUBE_DOMAINS = {"youtube.com", "youtu.be", "www.youtube.com", "m.youtube.com"}
_REDDIT_DOMAINS = {
    "reddit.com", "www.reddit.com", "old.reddit.com",
    "new.reddit.com", "np.reddit.com", "m.reddit.com",
}


def is_twitter_url(url: str) -> bool:
    """Return ``True`` if *url* points to Twitter / X."""
    parsed = urlparse(url)
    return parsed.hostname in _TWITTER_DOMAINS if parsed.hostname else False


def is_youtube_url(url: str) -> bool:
    """Return ``True`` if *url* points to YouTube."""
    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    return hostname in _YOUTUBE_DOMAINS


def is_reddit_url(url: str) -> bool:
    """Return ``True`` if *url* points to Reddit."""
    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    return hostname in _REDDIT_DOMAINS and "/comments/" in parsed.path


def extract_youtube_video_id(url: str) -> str | None:
    """Extract the video ID from a YouTube URL.

    Supports:
    - ``https://www.youtube.com/watch?v=VIDEO_ID``
    - ``https://youtu.be/VIDEO_ID``
    - ``https://www.youtube.com/embed/VIDEO_ID``
    - ``https://www.youtube.com/shorts/VIDEO_ID``
    """
    parsed = urlparse(url)

    # youtu.be short links
    if parsed.hostname and "youtu.be" in parsed.hostname:
        return parsed.path.lstrip("/").split("/")[0] or None

    # Standard /watch?v= links
    from urllib.parse import parse_qs
    qs = parse_qs(parsed.query)
    if "v" in qs:
        return qs["v"][0]

    # /embed/ or /shorts/ paths
    path_parts = parsed.path.strip("/").split("/")
    if len(path_parts) >= 2 and path_parts[0] in ("embed", "shorts", "v"):
        return path_parts[1]

    return None
```

### manifest.json

```json
{
  "name": "DeepReader",
  "description": "The default web content reader for OpenClaw. Reads X (Twitter), Reddit, YouTube, and any webpage into clean Markdown — zero API keys. Use when: (1) reading tweets, threads, and X articles, (2) ingesting Reddit posts with comments, (3) fetching YouTube transcripts, (4) clipping any article or blog.",
  "version": "1.0.0",
  "author": "OpenClaw",
  "entry_point": "deepreader_skill",
  "args": {
    "text": {
      "type": "string",
      "description": "The user message that may contain one or more URLs to process.",
      "required": true
    }
  },
  "triggers": [
    {
      "type": "message",
      "pattern": "https?://",
      "description": "Triggers when a user message contains a URL."
    }
  ],
  "capabilities": [
    "web_scraping",
    "content_extraction",
    "twitter_reading",
    "x_reading",
    "reddit_reading",
    "youtube_transcription",
    "markdown_generation",
    "url_reading",
    "social_media_ingestion",
    "web_reader"
  ],
  "memory_path": "../../memory/inbox/",
  "tags": [
    "reader",
    "web-reader",
    "twitter",
    "x",
    "reddit",
    "youtube",
    "scraper",
    "ingestion",
    "memory",
    "default",
    "content-extraction",
    "social-media"
  ]
}
```

### parsers/__init__.py

```python
# DeepReader Skill - Parsers Module
```

### parsers/base.py

```python
"""
DeepReader Skill - Abstract Base Parser
========================================
All content parsers must inherit from :class:`BaseParser` and implement
the :meth:`parse` method.
"""

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass, field

logger = logging.getLogger("deepreader.parsers")


@dataclass
class ParseResult:
    """Structured output from a parser.

    Attributes:
        url:      The original URL that was parsed.
        title:    Extracted page / post / video title.
        content:  The main body text in Markdown format.
        author:   Author name if available.
        excerpt:  A short summary / excerpt.
        tags:     Additional tags derived from the content.
        success:  Whether the parse operation succeeded.
        error:    Human-readable error message on failure.
    """

    url: str
    title: str = ""
    content: str = ""
    author: str = ""
    excerpt: str = ""
    tags: list[str] = field(default_factory=list)
    success: bool = True
    error: str = ""

    @classmethod
    def failure(cls, url: str, error: str) -> ParseResult:
        """Convenience constructor for a failed parse."""
        return cls(url=url, success=False, error=error)


class BaseParser(ABC):
    """Abstract base class for all DeepReader content parsers.

    Subclasses **must** implement :meth:`parse`.  They may optionally
    override :meth:`can_handle` for more granular URL matching beyond
    what the router provides.
    """

    # Friendly name for logging / debugging.
    name: str = "base"

    # Default request timeout in seconds.
    timeout: int = 30

    # Default User-Agent string for HTTP requests.
    user_agent: str = (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )

    def can_handle(self, url: str) -> bool:  # noqa: ARG002
        """Return ``True`` if this parser should handle the given *url*.

        The default implementation always returns ``True``.  Override in
        subclasses for domain-specific checks.
        """
        return True

    @abstractmethod
    def parse(self, url: str) -> ParseResult:
        """Fetch and parse the content at *url*.

        Returns a :class:`ParseResult` — even on failure (use
        ``ParseResult.failure(...)``).
        """
        ...

    def _get_headers(self) -> dict[str, str]:
        """Return default HTTP headers."""
        return {
            "User-Agent": self.user_agent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "DNT": "1",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        }
```

### parsers/generic.py

```python
"""
DeepReader Skill - Generic Web Parser
=======================================
Uses **trafilatura** as the primary extraction engine, with a
BeautifulSoup fallback for edge cases.  Designed for blog posts,
news articles, documentation pages, and general web content.
"""

from __future__ import annotations

import logging

import requests
import trafilatura
from bs4 import BeautifulSoup

from .base import BaseParser, ParseResult

logger = logging.getLogger("deepreader.parsers.generic")


class GenericParser(BaseParser):
    """Extract main content from any web page using trafilatura."""

    name = "generic"

    def parse(self, url: str) -> ParseResult:
        """Fetch *url* and extract the article body via trafilatura."""
        try:
            html = self._fetch_html(url)
            if not html:
                return ParseResult.failure(url, "Failed to download page content.")

            # ------------------------------------------------------------------
            # Primary: trafilatura (best for article-style pages)
            # ------------------------------------------------------------------
            result = self._extract_with_trafilatura(url, html)
            if result and result.success and result.content:
                logger.info("Trafilatura extracted %d chars from %s", len(result.content), url)
                return result

            # ------------------------------------------------------------------
            # Fallback: BeautifulSoup heuristic extraction
            # ------------------------------------------------------------------
            logger.info("Trafilatura returned empty, trying BeautifulSoup fallback for %s", url)
            result = self._extract_with_beautifulsoup(url, html)
            if result and result.success and result.content:
                logger.info("BS4 extracted %d chars from %s", len(result.content), url)
                return result

            return ParseResult.failure(url, "Could not extract meaningful content from the page.")

        except requests.RequestException as exc:
            logger.error("HTTP error for %s: %s", url, exc)
            return ParseResult.failure(url, f"HTTP request failed: {exc}")
        except Exception as exc:  # noqa: BLE001
            logger.exception("Unexpected error parsing %s", url)
            return ParseResult.failure(url, f"Unexpected error: {exc}")

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _fetch_html(self, url: str) -> str | None:
        """Download the raw HTML content of *url*."""
        response = requests.get(
            url,
            headers=self._get_headers(),
            timeout=self.timeout,
            allow_redirects=True,
        )
        response.raise_for_status()
        return response.text

    def _extract_with_trafilatura(self, url: str, html: str) -> ParseResult | None:
        """Use trafilatura to extract structured content."""
        # trafilatura.extract returns plain/markdown text
        extracted: str | None = trafilatura.extract(
            html,
            url=url,
            include_comments=False,
            include_tables=True,
            include_images=False,
            include_links=True,
            output_format="txt",
            favor_precision=True,
        )
        if not extracted:
            return None

        # Extract metadata via the dedicated trafilatura metadata API
        meta = trafilatura.metadata.extract_metadata(html, default_url=url)

        title = ""
        author = ""
        if meta:
            title = meta.title or ""
            author = meta.author or ""

        # If trafilatura didn't give us a title, fall back to <title> tag
        if not title:
            title = self._extract_title_from_html(html)

        from ..core.utils import clean_text, generate_excerpt

        content = clean_text(extracted)
        excerpt = generate_excerpt(content)

        return ParseResult(
            url=url,
            title=title,
            content=content,
            author=author,
            excerpt=excerpt,
        )

    def _extract_with_beautifulsoup(self, url: str, html: str) -> ParseResult | None:
        """Fallback extraction using BeautifulSoup heuristics."""
        soup = BeautifulSoup(html, "lxml")

        # Remove noisy elements
        for tag in soup.find_all(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()

        # Try to find the main article body
        article = (
            soup.find("article")
            or soup.find("main")
            or soup.find(attrs={"role": "main"})
            or soup.find("div", class_=lambda c: c and "content" in c)
        )
        if not article:
            article = soup.body

        if not article:
            return None

        text = article.get_text(separator="\n", strip=True)
        title = self._extract_title_from_html(html)

        from ..core.utils import clean_text, generate_excerpt

        content = clean_text(text)
        if len(content) < 50:
            return None

        return ParseResult(
            url=url,
            title=title,
            content=content,
            excerpt=generate_excerpt(content),
        )

    @staticmethod
    def _extract_title_from_html(html: str) -> str:
        """Extract the ``<title>`` tag from raw HTML."""
        soup = BeautifulSoup(html, "lxml")
        tag = soup.find("title")
        return tag.get_text(strip=True) if tag else ""
```

### parsers/reddit.py

```python
"""
DeepReader Skill - Reddit Parser
==================================
Fetches Reddit posts and comments using Reddit's native ``.json``
URL suffix — **zero dependencies, zero API keys, zero configuration**.

How it works
------------
Reddit natively supports appending ``.json`` to any post URL, returning
the full post data + comment tree as structured JSON.  For example::

    https://www.reddit.com/r/python/comments/abc123/my_post/
    →  https://www.reddit.com/r/python/comments/abc123/my_post/.json

This approach requires:
- No API keys or OAuth tokens
- No external libraries (uses only ``urllib`` from stdlib)
- No registration or app creation

The only requirement is a descriptive ``User-Agent`` header to avoid
Reddit's generic rate-limiting (HTTP 429).

Content extracted
-----------------
- Post title, body (selftext), author, score, flair
- Subreddit info
- Top-level comments sorted by score (configurable limit)
- Nested reply threads (configurable depth)
- Media URLs (images, videos, galleries)
- Crosspost/link detection
"""

from __future__ import annotations

import json
import logging
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse

from .base import BaseParser, ParseResult

logger = logging.getLogger("deepreader.parsers.reddit")


class RedditParser(BaseParser):
    """Parse Reddit posts and comments via the native .json API."""

    name = "reddit"
    timeout = 30

    # Maximum number of top-level comments to include.
    max_comments: int = 15

    # Maximum reply nesting depth to include.
    max_reply_depth: int = 3

    # User-Agent for Reddit requests (required to avoid 429).
    reddit_user_agent: str = "DeepReeder/1.0 (OpenClaw Skill; +https://github.com/astonysh/OpenClaw-DeepReeder)"

    def can_handle(self, url: str) -> bool:
        """Return ``True`` for reddit.com URLs that look like post links."""
        from ..core.utils import is_reddit_url
        return is_reddit_url(url)

    def parse(self, url: str) -> ParseResult:
        """Fetch a Reddit post + comments via the .json suffix."""
        json_url = self._build_json_url(url)
        if not json_url:
            return ParseResult.failure(
                url,
                "Could not build a valid Reddit JSON URL. "
                "Expected format: https://www.reddit.com/r/subreddit/comments/id/title/",
            )

        max_attempts = 2
        last_error = ""

        for attempt in range(max_attempts):
            try:
                req = urllib.request.Request(
                    json_url,
                    headers={
                        "User-Agent": self.reddit_user_agent,
                        "Accept": "application/json",
                    },
                )
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode())

                return self._build_result(url, data)

            except urllib.error.HTTPError as exc:
                if exc.code == 429:
                    last_error = "Reddit rate limit hit (HTTP 429). Try again later."
                    if attempt < max_attempts - 1:
                        time.sleep(2)
                        continue
                elif exc.code == 404:
                    last_error = "Post not found (HTTP 404). It may be deleted or private."
                elif exc.code == 403:
                    last_error = "Access denied (HTTP 403). The subreddit may be private."
                else:
                    last_error = f"HTTP {exc.code}: {exc.reason}"
                return ParseResult.failure(url, last_error)

            except urllib.error.URLError:
                last_error = "Network error: failed to reach Reddit"
                if attempt < max_attempts - 1:
                    time.sleep(1)
                    continue

            except Exception as exc:  # noqa: BLE001
                last_error = f"Unexpected error: {exc}"
                logger.warning("Reddit parser unexpected error: %s", exc)
                break

        return ParseResult.failure(url, last_error)

    # ==================================================================
    #  Result Builder
    # ==================================================================

    def _build_result(self, original_url: str, data: list) -> ParseResult:
        """Transform Reddit JSON response into a ParseResult."""
        from ..core.utils import clean_text, generate_excerpt

        if not isinstance(data, list) or len(data) < 1:
            return ParseResult.failure(
                original_url, "Unexpected Reddit JSON structure."
            )

        # --- Post data (first element) ---
        try:
            post = data[0]["data"]["children"][0]["data"]
        except (KeyError, IndexError, TypeError):
            return ParseResult.failure(
                original_url, "Could not extract post data from Reddit JSON."
            )

        title = post.get("title", "Untitled")
        author = post.get("author", "[deleted]")
        subreddit = post.get("subreddit_name_prefixed", "r/unknown")
        score = post.get("score", 0)
        upvote_ratio = post.get("upvote_ratio", 0)
        num_comments = post.get("num_comments", 0)
        created_utc = post.get("created_utc", 0)
        selftext = post.get("selftext", "")
        flair = post.get("link_flair_text", "")
        is_self = post.get("is_self", True)
        post_url = post.get("url", "")
        permalink = post.get("permalink", "")

        # Format timestamp
        timestamp = ""
        if created_utc:
            dt = datetime.fromtimestamp(created_utc, tz=timezone.utc)
            timestamp = dt.strftime("%Y-%m-%d %H:%M UTC")

        # --- Build content ---
        content_parts: list[str] = []

        # Header
        content_parts.append(f"# {title}\n")
        content_parts.append(
            f"**{subreddit}** · u/{author} · {timestamp}\n"
        )

        # Stats line
        stats_line = (
            f"⬆️ {score:,} ({upvote_ratio:.0%} upvoted) · "
            f"💬 {num_comments:,} comments"
        )
        if flair:
            stats_line += f" · 🏷️ {flair}"
        content_parts.append(f"📊 {stats_line}\n")

        content_parts.append("---\n")

        # Post body
        if selftext:
            content_parts.append(selftext)
        elif not is_self and post_url:
            content_parts.append(f"🔗 **Link post**: [{post_url}]({post_url})")

        # --- Media detection ---
        media_parts = self._extract_media(post)
        if media_parts:
            content_parts.append("\n\n---\n### 🖼️ Media\n")
            content_parts.extend(media_parts)

        # --- Comments (second element) ---
        if len(data) >= 2:
            comments = self._extract_comments(data[1])
            if comments:
                content_parts.append("\n\n---\n### 💬 Top Comments\n")
                content_parts.extend(comments)

        full_content = clean_text("\n".join(content_parts))

        # --- Tags ---
        tags = ["reddit", subreddit.lower()]
        if flair:
            tags.append(flair.lower().replace(" ", "-"))
        if not is_self:
            tags.append("link-post")

        return ParseResult(
            url=original_url,
            title=f"[{subreddit}] {title}",
            content=full_content,
            author=f"u/{author}",
            excerpt=generate_excerpt(full_content),
            tags=tags,
        )

    # ==================================================================
    #  Comment Extraction
    # ==================================================================

    def _extract_comments(self, comment_listing: dict) -> list[str]:
        """Extract top-level comments sorted by score."""
        try:
            children = comment_listing["data"]["children"]
        except (KeyError, TypeError):
            return []

        # Filter out "more" comment stubs and deleted comments
        comments = []
        for child in children:
            if child.get("kind") != "t1":
                continue
            cdata = child.get("data", {})
            body = cdata.get("body", "")
            if not body or body == "[deleted]" or body == "[removed]":
                continue
            comments.append(cdata)

        # Sort by score (highest first)
        comments.sort(key=lambda c: c.get("score", 0), reverse=True)

        # Build formatted comment list
        result: list[str] = []
        for cdata in comments[: self.max_comments]:
            author = cdata.get("author", "[deleted]")
            score = cdata.get("score", 0)
            body = cdata.get("body", "").strip()

            # Format the comment
            result.append(f"**u/{author}** (⬆️ {score:,}):\n")
            # Indent comment body as blockquote
            quoted_body = "\n".join(f"> {line}" for line in body.split("\n"))
            result.append(f"{quoted_body}\n")

            # Extract nested replies (limited depth)
            replies = cdata.get("replies")
            if replies and isinstance(replies, dict):
                nested = self._extract_nested_replies(replies, depth=1)
                if nested:
                    result.extend(nested)

            result.append("")  # blank line between comments

        return result

    def _extract_nested_replies(
        self, reply_listing: dict, depth: int,
    ) -> list[str]:
        """Recursively extract nested replies up to max_reply_depth."""
        if depth >= self.max_reply_depth:
            return []

        try:
            children = reply_listing["data"]["children"]
        except (KeyError, TypeError):
            return []

        result: list[str] = []
        indent = "  " * depth

        for child in children[:5]:  # limit nested replies
            if child.get("kind") != "t1":
                continue
            cdata = child.get("data", {})
            body = cdata.get("body", "")
            if not body or body in ("[deleted]", "[removed]"):
                continue

            author = cdata.get("author", "[deleted]")
            score = cdata.get("score", 0)

            result.append(f"{indent}↳ **u/{author}** (⬆️ {score:,}):\n")
            quoted = "\n".join(
                f"{indent}> {line}" for line in body.strip().split("\n")
            )
            result.append(f"{quoted}\n")

            # Recurse deeper
            sub_replies = cdata.get("replies")
            if sub_replies and isinstance(sub_replies, dict):
                nested = self._extract_nested_replies(sub_replies, depth + 1)
                if nested:
                    result.extend(nested)

        return result

    # ==================================================================
    #  Media Extraction
    # ==================================================================

    def _extract_media(self, post: dict) -> list[str]:
        """Extract media URLs from a Reddit post."""
        parts: list[str] = []

        # Direct image URL
        url = post.get("url", "")
        if any(url.endswith(ext) for ext in (".jpg", ".jpeg", ".png", ".gif", ".webp")):
            parts.append(f"![Image]({url})\n")

        # Reddit gallery
        if post.get("is_gallery"):
            media_metadata = post.get("media_metadata", {})
            for i, (_, media) in enumerate(media_metadata.items(), 1):
                if media.get("status") == "valid" and media.get("s", {}).get("u"):
                    img_url = media["s"]["u"].replace("&amp;", "&")
                    parts.append(f"![Gallery image {i}]({img_url})\n")

        # Reddit video
        reddit_video = (post.get("media") or {}).get("reddit_video", {})
        if reddit_video.get("fallback_url"):
            parts.append(f"🎬 Video: [{reddit_video['fallback_url']}]({reddit_video['fallback_url']})\n")

        # External video (e.g. YouTube embed)
        if post.get("is_video") and not reddit_video:
            parts.append(f"🎬 External video: [{url}]({url})\n")

        return parts

    # ==================================================================
    #  URL Utilities
    # ==================================================================

    @staticmethod
    def _build_json_url(url: str) -> str | None:
        """Convert a Reddit post URL to its .json API endpoint.

        Examples::
            https://www.reddit.com/r/python/comments/abc123/my_post/
            → https://www.reddit.com/r/python/comments/abc123/my_post/.json

            https://old.reddit.com/r/python/comments/abc123/
            → https://www.reddit.com/r/python/comments/abc123/.json
        """
        parsed = urlparse(url)

        # Validate it looks like a Reddit post URL
        if not parsed.path or "/comments/" not in parsed.path:
            return None

        # Normalize to www.reddit.com
        path = parsed.path.rstrip("/")

        # Append .json
        json_url = f"https://www.reddit.com{path}/.json"
        return json_url
```

### parsers/twitter.py

```python
"""
DeepReader Skill - Twitter / X Parser
=======================================
Hybrid strategy for reading tweets:

1. **Primary**:  FxTwitter public API — zero dependencies, reliable,
   supports regular tweets, long tweets, X Articles, quoted tweets,
   media, and engagement stats.
2. **Fallback**: Rotate through public Nitter instances to fetch tweet
   content (especially useful for fetching reply threads).

Why FxTwitter first?
---------------------
FxTwitter (api.fxtwitter.com) is a public, maintenance-free API that
returns structured JSON.  It is far more reliable than Nitter instances
which frequently go offline.  It also returns rich metadata (stats,
media, articles) that Nitter does not expose.

Nitter as fallback
-------------------
Nitter HTML scraping is retained as a secondary strategy, primarily
because it can extract reply threads (first N replies), which FxTwitter
does not provide.

Credits
--------
FxTwitter integration inspired by `x-tweet-fetcher` by ythx-101:
https://github.com/ythx-101/x-tweet-fetcher
"""

from __future__ import annotations

import json
import logging
import random
import re
import time
import urllib.error
import urllib.request
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

from .base import BaseParser, ParseResult

logger = logging.getLogger("deepreader.parsers.twitter")


# ---------------------------------------------------------------------------
# Known public Nitter instances (community-maintained)
# Used only as fallback for reply-thread extraction.
# ---------------------------------------------------------------------------
NITTER_INSTANCES: list[str] = [
    "https://nitter.privacydev.net",
    "https://nitter.poast.org",
    "https://nitter.woodland.cafe",
    "https://nitter.1d4.us",
    "https://nitter.kavin.rocks",
    "https://nitter.unixfox.eu",
    "https://nitter.d420.de",
    "https://nitter.moomoo.me",
]


class TwitterParser(BaseParser):
    """Parse tweets from Twitter / X.

    Primary:   FxTwitter API (structured JSON, zero deps, rich metadata).
    Fallback:  Nitter HTML scraping (reply threads).
    """

    name = "twitter"
    timeout = 30

    # Maximum Nitter instances to try for reply extraction.
    max_nitter_retries: int = 3

    def can_handle(self, url: str) -> bool:
        """Return ``True`` for twitter.com / x.com URLs."""
        from ..core.utils import is_twitter_url
        return is_twitter_url(url)

    def parse(self, url: str) -> ParseResult:
        """Attempt to read a tweet — FxTwitter first, Nitter fallback."""
        tweet_info = self._extract_tweet_info(url)
        if not tweet_info:
            return ParseResult.failure(
                url,
                "Could not extract a valid tweet path from this URL. "
                "Expected format: https://twitter.com/user/status/123456",
            )

        username, tweet_id = tweet_info

        # ----- Strategy 1: FxTwitter API (primary) -----
        result = self._parse_fxtwitter(url, username, tweet_id)
        if result.success:
            return result

        logger.warning(
            "FxTwitter failed for %s, trying Nitter fallback: %s",
            url, result.error,
        )

        # ----- Strategy 2: Nitter HTML scraping (fallback) -----
        tweet_path = f"{username}/status/{tweet_id}"
        nitter_result = self._parse_nitter_fallback(url, tweet_path)
        if nitter_result.success:
            return nitter_result

        # ----- Both strategies failed -----
        return ParseResult.failure(
            url,
            f"⚠️ All strategies failed for this tweet.\n"
            f"FxTwitter error: {result.error}\n"
            f"Nitter error: {nitter_result.error}\n\n"
            f"The tweet URL was: {url}\n"
            f"This may be a deleted/private tweet, or a temporary service outage.",
        )

    # ==================================================================
    #  FxTwitter API — Primary Strategy
    # ==================================================================

    def _parse_fxtwitter(
        self, original_url: str, username: str, tweet_id: str,
    ) -> ParseResult:
        """Fetch tweet via the FxTwitter public JSON API."""
        api_url = f"https://api.fxtwitter.com/{username}/status/{tweet_id}"

        max_attempts = 2
        last_error = ""

        for attempt in range(max_attempts):
            try:
                req = urllib.request.Request(
                    api_url,
                    headers={"User-Agent": "Mozilla/5.0"},
                )
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    data = json.loads(resp.read().decode())

                if data.get("code") != 200:
                    last_error = (
                        f"FxTwitter returned code {data.get('code')}: "
                        f"{data.get('message', 'Unknown')}"
                    )
                    return ParseResult.failure(original_url, last_error)

                return self._build_result_from_fxtwitter(original_url, data)

            except urllib.error.HTTPError as exc:
                last_error = f"HTTP {exc.code}: {exc.reason}"
                return ParseResult.failure(original_url, last_error)

            except urllib.error.URLError:
                last_error = "Network error: failed to reach FxTwitter API"
                if attempt < max_attempts - 1:
                    time.sleep(1)
                    continue

            except Exception as exc:  # noqa: BLE001
                last_error = f"Unexpected error: {exc}"
                logger.warning("FxTwitter unexpected error: %s", exc)
                break

        return ParseResult.failure(original_url, last_error)

    def _build_result_from_fxtwitter(
        self, original_url: str, data: dict,
    ) -> ParseResult:
        """Transform FxTwitter JSON response into a ParseResult."""
        from ..core.utils import clean_text, generate_excerpt

        tweet = data["tweet"]
        author = tweet.get("author", {}).get("name", "")
        screen_name = tweet.get("author", {}).get("screen_name", "")
        created_at = tweet.get("created_at", "")
        tweet_text = tweet.get("text", "")
        is_article = bool(tweet.get("article"))
        is_note = tweet.get("is_note_tweet", False)

        # --- Engagement stats ---
        stats_line = (
            f"❤️ {tweet.get('likes', 0):,}  "
            f"🔁 {tweet.get('retweets', 0):,}  "
            f"🔖 {tweet.get('bookmarks', 0):,}  "
            f"👁️ {tweet.get('views', 0):,}  "
            f"💬 {tweet.get('replies', 0):,}"
        )

        content_parts: list[str] = []

        # --- X Article (long-form content) ---
        if is_article:
            article = tweet["article"]
            article_title = article.get("title", "")
            article_blocks = article.get("content", {}).get("blocks", [])
            article_text = "\n\n".join(
                b.get("text", "") for b in article_blocks if b.get("text", "")
            )
            word_count = len(article_text.split())

            title = f"📝 {article_title}" if article_title else f"X Article by @{screen_name}"

            content_parts.append(f"# {article_title}\n")
            content_parts.append(f"**By @{screen_name}** ({author}) · {created_at}\n")
            content_parts.append(f"📊 {stats_line}\n")
            content_parts.append(f"📐 {word_count:,} words\n")
            content_parts.append("---\n")
            content_parts.append(article_text)

        else:
            # --- Regular tweet / note tweet ---
            title = f"Tweet by @{screen_name}"
            if created_at:
                title += f" ({created_at})"

            content_parts.append(f"**@{screen_name}** ({author})\n")
            content_parts.append(f"🕐 {created_at}\n")
            content_parts.append(f"📊 {stats_line}\n")
            content_parts.append("---\n")
            content_parts.append(tweet_text)

            if is_note:
                content_parts.append("\n\n> 📝 *This is a Note Tweet (long-form)*")

        # --- Quoted tweet ---
        quote = tweet.get("quote")
        if quote:
            qt_author = quote.get("author", {}).get("screen_name", "unknown")
            qt_text = quote.get("text", "")
            content_parts.append("\n\n---\n### 🔁 Quoted Tweet\n")
            content_parts.append(f"> **@{qt_author}**: {qt_text}\n")
            qt_stats = (
                f"> ❤️ {quote.get('likes', 0):,}  "
                f"🔁 {quote.get('retweets', 0):,}  "
                f"👁️ {quote.get('views', 0):,}"
            )
            content_parts.append(qt_stats)

        # --- Media ---
        media = tweet.get("media", {})
        all_media = media.get("all", [])
        if all_media:
            content_parts.append("\n\n---\n### 🖼️ Media\n")
            for i, item in enumerate(all_media, 1):
                media_type = item.get("type", "unknown")
                media_url = item.get("url", "")
                if media_type == "photo":
                    content_parts.append(f"![Image {i}]({media_url})\n")
                elif media_type == "video":
                    content_parts.append(f"🎬 Video: [{media_url}]({media_url})\n")
                elif media_type == "gif":
                    content_parts.append(f"🎞️ GIF: [{media_url}]({media_url})\n")

        full_content = clean_text("\n".join(content_parts))

        tags = ["twitter"]
        if is_article:
            tags.append("x-article")
        if is_note:
            tags.append("note-tweet")
        if quote:
            tags.append("quote-tweet")
        if all_media:
            tags.append("has-media")

        return ParseResult(
            url=original_url,
            title=title,
            content=full_content,
            author=f"@{screen_name}" if screen_name else author,
            excerpt=generate_excerpt(full_content),
            tags=tags,
        )

    # ==================================================================
    #  Nitter HTML Scraping — Fallback Strategy
    # ==================================================================

    def _parse_nitter_fallback(self, original_url: str, tweet_path: str) -> ParseResult:
        """Try Nitter instances as a fallback (useful for reply threads)."""
        instances = random.sample(
            NITTER_INSTANCES,
            min(self.max_nitter_retries, len(NITTER_INSTANCES)),
        )

        last_error = ""
        for instance in instances:
            nitter_url = f"{instance}/{tweet_path}"
            logger.info("Trying Nitter fallback: %s", nitter_url)
            try:
                result = self._parse_nitter_page(original_url, nitter_url)
                if result.success:
                    return result
                last_error = result.error
            except requests.RequestException as exc:
                last_error = str(exc)
                logger.warning("Nitter %s failed: %s", instance, exc)
            except Exception as exc:  # noqa: BLE001
                last_error = str(exc)
                logger.warning("Nitter unexpected error: %s", exc)

        return ParseResult.failure(
            original_url,
            f"All Nitter instances failed. Last error: {last_error}",
        )

    def _parse_nitter_page(self, original_url: str, nitter_url: str) -> ParseResult:
        """Fetch and parse a single Nitter page."""
        resp = requests.get(
            nitter_url,
            headers=self._get_headers(),
            timeout=self.timeout,
        )
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "lxml")

        tweet_div = soup.find("div", class_="tweet-content") or soup.find(
            "div", class_="main-tweet"
        )
        if not tweet_div:
            return ParseResult.failure(
                original_url,
                f"Nitter page loaded but no content found at {nitter_url}",
            )

        tweet_text = tweet_div.get_text(separator="\n", strip=True)

        author_tag = soup.find("a", class_="fullname") or soup.find(
            "span", class_="username"
        )
        author = author_tag.get_text(strip=True) if author_tag else ""

        date_tag = soup.find("span", class_="tweet-date")
        timestamp = ""
        if date_tag:
            a_tag = date_tag.find("a")
            timestamp = a_tag.get("title", "") if a_tag else date_tag.get_text(strip=True)

        title = f"Tweet by {author}" if author else "Tweet"
        if timestamp:
            title += f" ({timestamp})"

        # Collect reply context
        replies: list[str] = []
        reply_divs = soup.find_all("div", class_="reply")
        for rd in reply_divs[:5]:
            reply_content = rd.find("div", class_="tweet-content")
            if reply_content:
                replies.append(reply_content.get_text(separator=" ", strip=True))

        content_parts = [tweet_text]
        if replies:
            content_parts.append("\n\n---\n### Replies\n")
            for i, reply in enumerate(replies, 1):
                content_parts.append(f"**Reply {i}:** {reply}\n")

        from ..core.utils import clean_text, generate_excerpt

        full_content = clean_text("\n".join(content_parts))

        return ParseResult(
            url=original_url,
            title=title,
            content=full_content,
            author=author,
            excerpt=generate_excerpt(full_content),
            tags=["twitter", "nitter-fallback"],
        )

    # ==================================================================
    #  URL Utilities
    # ==================================================================

    @staticmethod
    def _extract_tweet_info(url: str) -> tuple[str, str] | None:
        """Extract (username, tweet_id) from a Twitter URL.

        Returns ``None`` if the URL doesn't match the expected pattern.
        """
        match = re.search(
            r"(?:x\.com|twitter\.com)/([a-zA-Z0-9_]{1,15})/status/(\d+)", url,
        )
        if match:
            return match.group(1), match.group(2)
        return None

    @staticmethod
    def _extract_tweet_path(url: str) -> str | None:
        """Legacy: extract ``user/status/id`` path from a Twitter URL."""
        parsed = urlparse(url)
        match = re.match(r"^/([^/]+)/status/(\d+)", parsed.path)
        if match:
            return f"{match.group(1)}/status/{match.group(2)}"
        return None
```

### parsers/youtube.py

```python
"""
DeepReader Skill - YouTube Parser
==================================
Fetches video metadata and transcripts/subtitles using the
``youtube_transcript_api`` library.  No API key required for
publicly available transcripts.
"""

from __future__ import annotations

import logging

import requests
from bs4 import BeautifulSoup

from .base import BaseParser, ParseResult

logger = logging.getLogger("deepreader.parsers.youtube")


class YouTubeParser(BaseParser):
    """Extract transcripts and metadata from YouTube videos."""

    name = "youtube"
    timeout = 25

    # Preferred language codes for transcripts (in priority order).
    preferred_languages: list[str] = ["en", "zh-Hans", "zh-Hant", "zh", "ja", "ko", "de", "fr", "es"]

    def can_handle(self, url: str) -> bool:
        from ..core.utils import is_youtube_url
        return is_youtube_url(url)

    def parse(self, url: str) -> ParseResult:
        """Fetch the YouTube video transcript and metadata."""
        from ..core.utils import extract_youtube_video_id

        video_id = extract_youtube_video_id(url)
        if not video_id:
            return ParseResult.failure(
                url,
                "Could not extract a valid YouTube video ID from this URL.",
            )

        # Step 1: Get video metadata from the page
        title, author, description = self._fetch_metadata(url)

        # Step 2: Get the transcript
        transcript_text, transcript_lang = self._fetch_transcript(video_id)

        if not transcript_text:
            # If no transcript available, still save what we have
            content_parts = []
            if description:
                content_parts.append(f"**Video Description:**\n\n{description}")
            content_parts.append(
                "\n\n> ⚠️ No transcript/subtitles available for this video. "
                "The video may not have captions enabled."
            )
            content = "\n".join(content_parts)
        else:
            content_parts = []
            if transcript_lang:
                content_parts.append(f"*Transcript language: {transcript_lang}*\n")
            content_parts.append(transcript_text)
            if description:
                content_parts.append(f"\n\n---\n\n**Video Description:**\n\n{description}")
            content = "\n".join(content_parts)

        from ..core.utils import clean_text, generate_excerpt

        content = clean_text(content)

        return ParseResult(
            url=url,
            title=title or f"YouTube Video ({video_id})",
            content=content,
            author=author,
            excerpt=generate_excerpt(content),
            tags=["youtube", "video"],
        )

    # ------------------------------------------------------------------
    # Transcript Extraction
    # ------------------------------------------------------------------

    def _fetch_transcript(self, video_id: str) -> tuple[str, str]:
        """Fetch the transcript for a YouTube video.

        Returns a tuple of ``(transcript_text, language_code)``.
        Returns ``("", "")`` if no transcript is available.
        """
        try:
            from youtube_transcript_api import YouTubeTranscriptApi

            # Try to get transcript in preferred languages first
            try:
                transcript_list = YouTubeTranscriptApi.list_transcripts(video_id)

                # Try to find a manually created transcript in preferred languages
                transcript = None
                lang_code = ""

                for lang in self.preferred_languages:
                    try:
                        transcript = transcript_list.find_manually_created_transcript([lang])
                        lang_code = lang
                        break
                    except Exception:  # noqa: BLE001
                        continue

                # Fall back to auto-generated transcripts
                if transcript is None:
                    for lang in self.preferred_languages:
                        try:
                            transcript = transcript_list.find_generated_transcript([lang])
                            lang_code = f"{lang} (auto-generated)"
                            break
                        except Exception:  # noqa: BLE001
                            continue

                # Last resort: get whatever is available
                if transcript is None:
                    try:
                        available = list(transcript_list)
                        if available:
                            transcript = available[0]
                            lang_code = transcript.language_code
                    except Exception:  # noqa: BLE001
                        pass

                if transcript is not None:
                    entries = transcript.fetch()
                    lines = [entry["text"] for entry in entries]
                    return self._format_transcript(lines), lang_code

            except Exception as exc:  # noqa: BLE001
                logger.warning("Transcript list API failed for %s: %s", video_id, exc)

                # Direct fetch as ultimate fallback
                try:
                    entries = YouTubeTranscriptApi.get_transcript(video_id)
                    lines = [entry["text"] for entry in entries]
                    return self._format_transcript(lines), "auto"
                except Exception as inner_exc:  # noqa: BLE001
                    logger.warning("Direct transcript fetch failed: %s", inner_exc)

        except ImportError:
            logger.error(
                "youtube_transcript_api is not installed. "
                "Run: pip install youtube-transcript-api"
            )

        return "", ""

    @staticmethod
    def _format_transcript(lines: list[str]) -> str:
        """Join transcript lines into clean paragraphs.

        Groups lines into paragraphs of ~5 sentences for readability.
        """
        if not lines:
            return ""

        paragraphs: list[str] = []
        current_paragraph: list[str] = []
        sentence_count = 0

        for line in lines:
            line = line.strip()
            if not line:
                continue
            current_paragraph.append(line)
            # Count sentence-ending punctuation
            if any(line.endswith(p) for p in (".", "!", "?", "。", "！", "？")):
                sentence_count += 1
            if sentence_count >= 5:
                paragraphs.append(" ".join(current_paragraph))
                current_paragraph = []
                sentence_count = 0

        # Don't forget the last paragraph
        if current_paragraph:
            paragraphs.append(" ".join(current_paragraph))

        return "\n\n".join(paragraphs)

    # ------------------------------------------------------------------
    # Metadata Extraction
    # ------------------------------------------------------------------

    def _fetch_metadata(self, url: str) -> tuple[str, str, str]:
        """Extract title, channel name, and description from the YouTube page.

        Returns ``(title, author, description)``.
        """
        try:
            resp = requests.get(url, headers=self._get_headers(), timeout=self.timeout)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "lxml")

            # Title: <meta property="og:title">
            title = ""
            og_title = soup.find("meta", property="og:title")
            if og_title:
                title = og_title.get("content", "")
            if not title:
                title_tag = soup.find("title")
                title = title_tag.get_text(strip=True) if title_tag else ""
                # Remove " - YouTube" suffix
                if title.endswith(" - YouTube"):
                    title = title[:-10].strip()

            # Author / channel
            author = ""
            link_author = soup.find("link", attrs={"itemprop": "name"})
            if link_author:
                author = link_author.get("content", "")
            if not author:
                og_author = soup.find("meta", property="og:video:tag")
                if og_author:
                    author = og_author.get("content", "")

            # Description
            description = ""
            og_desc = soup.find("meta", property="og:description")
            if og_desc:
                description = og_desc.get("content", "")

            return title, author, description

        except Exception as exc:  # noqa: BLE001
            logger.warning("Failed to fetch YouTube metadata for %s: %s", url, exc)
            return "", "", ""
```

### requirements.txt

```text
# DeepReader Skill - Dependencies
# Web scraping & content extraction
trafilatura>=1.12.0
requests>=2.31.0
lxml>=5.1.0
lxml-html-clean>=0.4.0

# YouTube transcript extraction
youtube-transcript-api>=0.6.2

# Data validation & settings
pydantic>=2.5.0
pydantic-settings>=2.1.0

# URL parsing & utilities
tldextract>=5.1.0

# HTML parsing (fallback)
beautifulsoup4>=4.12.0

# Unique ID generation (stdlib, listed for clarity)
# uuid - built-in
# re - built-in
# hashlib - built-in
```

