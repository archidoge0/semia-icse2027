---
name: blog-to-kindle
description: Scrape blogs/essay sites and compile into Kindle-friendly EPUB with AI-generated cover. Use for requests to download blogs for Kindle, compile essays into ebook, or send blog archives to Kindle. Supports Paul Graham, Kevin Kelly, Derek Sivers, Wait But Why, Astral Codex Ten, and custom sites.
---

# Blog to Kindle

Scrape blog/essay sites, compile into EPUB with cover art, and deliver to Kindle.

## Quick Start

```bash
# 1. Fetch essays from a supported site
uv run scripts/fetch_blog.py --site paulgraham --output ./pg-essays

# 2. Generate cover (uses Nano Banana Pro)
# See nano-banana-pro skill for cover generation

# 3. Compile to EPUB with cover
uv run scripts/compile_epub.py --input ./pg-essays --cover ./cover.png --output essays.epub

# 4. Send to Kindle
uv run scripts/send_to_kindle.py --file essays.epub --kindle-email user@kindle.com
```

## Workflow (MUST follow this order)

1. **Fetch** - Download all essays/posts from the blog
2. **Generate Cover** - Create cover art via Nano Banana Pro skill (DO NOT SKIP)
3. **Compile** - Combine into EPUB with cover embedded
4. **Send** - Email to Kindle address

⚠️ **Always generate and include cover before sending.** Never send without cover.

## Supported Sites

| Site | Key | URL Pattern |
|------|-----|-------------|
| Paul Graham | `paulgraham` | paulgraham.com/articles.html |
| Kevin Kelly | `kevinkelly` | kk.org/thetechnium |
| Derek Sivers | `sivers` | sive.rs/blog |
| Wait But Why | `waitbutwhy` | waitbutwhy.com/archive |
| Astral Codex Ten | `acx` | astralcodexten.com |

For unlisted sites, use `--site custom --url <archive-url>`.

## Cover Generation

Use the `nano-banana-pro` skill to generate covers. Prompt template:

```
Book cover for '[Author Name]: [Subtitle]'. 
Minimalist design with elegant typography. 
[Brand color] accent. Clean white/cream background. 
Simple geometric or abstract motif related to [topic].
Professional literary feel. No photos, no faces.
Portrait orientation book cover dimensions.
```

Generate at 2K resolution for good quality without huge file size.

## Kindle Delivery

Default Kindle address (Simon): `simonpilkington74_8oVjpj@kindle.com`

Uses Mail.app via AppleScript to send. Ensure:
- Sender email is on Kindle approved list
- File under 50MB (EPUB compresses well)

## State Tracking

State files stored in `~/.clawdbot/state/blog-kindle/`:
- `{site}-last-fetch.json` - Last fetch timestamp, article count
- `{site}-sent.json` - List of sent article IDs

Use for incremental updates (only fetch new posts).

## Manual Workflow (no scripts)

If scripts unavailable, follow this pattern:

1. **Fetch**: curl archive page → parse article links → fetch each → convert to markdown
2. **Combine**: Concatenate markdown with YAML frontmatter (title, author)
3. **Cover**: Generate via Nano Banana Pro
4. **Convert**: `pandoc combined.md -o output.epub --epub-cover-image=cover.png --toc`
5. **Send**: AppleScript Mail.app with attachment

See `references/manual-workflow.md` for detailed steps.

## [Additional Markdown]

### references/manual-workflow.md

# Manual Blog-to-Kindle Workflow

When scripts are unavailable or for custom sites, follow this workflow.

## Step 1: Fetch Articles

### Find the archive/index page
Most blogs have an archive page listing all posts:
- `/archives`, `/blog`, `/articles`, `/posts`, `/all`
- Look for "All Posts", "Archives", "Index" links

### Extract article URLs
```bash
# Fetch archive page
curl -s "https://example.com/archives" > archive.html

# Extract links (adjust selector)
grep -oP 'href="[^"]*\.html"' archive.html | sort -u > links.txt
```

### Fetch each article
```bash
mkdir -p essays
cat links.txt | while read url; do
  slug=$(echo "$url" | sed 's/.*\///' | sed 's/\.html//')
  curl -s "$url" > "essays/$slug.html"
  sleep 0.5
done
```

### Convert to markdown
```bash
for f in essays/*.html; do
  pandoc "$f" -o "${f%.html}.md" --from html --to markdown
done
```

## Step 2: Generate Cover

Use the nano-banana-pro skill with this prompt template:

```
Book cover for '[Author]: [Subtitle/Topic]'.
Minimalist design with elegant typography.
[Accent color] accent color.
Clean white/cream background.
Simple geometric or abstract [topic] motif.
Professional literary feel.
No photos, no faces.
Portrait orientation book cover dimensions.
```

Example for Paul Graham:
```bash
GEMINI_API_KEY=$(security find-generic-password -a "aineko" -s "api/gemini" -w) \
uv run ~/clawd/skills/nano-banana-pro/scripts/generate_image.py \
  --prompt "Book cover for 'Paul Graham: Essays on Startups, Programming, and Life'. Minimalist design with elegant typography. Y Combinator orange accent. Clean cream background. Abstract code/startup motif. Professional literary feel. No photos. Portrait book cover." \
  --filename "pg-cover.png" \
  --resolution 2K
```

## Step 3: Combine and Compile

### Create combined markdown
```bash
cat > combined.md << 'EOF'
---
title: Essays by [Author]
author: [Author Name]
lang: en
---

EOF

for f in essays/*.md; do
  cat "$f" >> combined.md
  echo -e "\n\n---\n\n" >> combined.md
done
```

### Convert to EPUB with cover
```bash
pandoc combined.md -o book.epub \
  --epub-cover-image=cover.png \
  --toc \
  --toc-depth=2 \
  --metadata title="Essays by Author" \
  --metadata author="Author Name"
```

## Step 4: Send to Kindle

### Via Mail.app (AppleScript)
```bash
osascript <<'EOF'
tell application "Mail"
    set newMessage to make new outgoing message with properties {subject:"Book Title", visible:false}
    tell newMessage
        make new to recipient at end of to recipients with properties {address:"simonpilkington74_8oVjpj@kindle.com"}
        set content to "Sent via blog-to-kindle."
        make new attachment with properties {file name:"/path/to/book.epub"} at after the last paragraph
    end tell
    send newMessage
end tell
EOF
```

### Via command line (if mutt/sendmail configured)
```bash
echo "Book attached" | mutt -s "Book Title" -a book.epub -- user@kindle.com
```

## Tips

### File size
- EPUB compresses well; 3MB markdown → ~1.5MB EPUB
- Kindle limit: 50MB
- If too large, split into volumes

### Kindle conversion
- Kindle converts EPUB to AZW automatically
- Tables and complex formatting may not survive
- Images are converted; vector graphics may blur

### Approved senders
- Kindle only accepts email from approved addresses
- Add sender to: Amazon → Manage Content & Devices → Preferences → Approved Personal Document E-mail List

### Cover dimensions
- Ideal: 1600x2560 pixels (1:1.6 ratio)
- Minimum: 625x1000 pixels
- 2K resolution from Nano Banana Pro works well


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ainekomacx",
  "slug": "blog-to-kindle",
  "displayName": "Blog to Kindle",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1769567421550,
    "commit": "https://github.com/clawdbot/skills/commit/eea3c48acf92d265e761de0a88471cf300d9e2cd"
  },
  "history": []
}
```

### scripts/compile_epub.py

```python
#!/usr/bin/env python3
"""Compile fetched essays into EPUB with cover."""

import argparse
import json
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Compile essays to EPUB")
    parser.add_argument("--input", required=True, help="Input directory with essays/")
    parser.add_argument("--output", required=True, help="Output EPUB path")
    parser.add_argument("--cover", help="Cover image path (required!)")
    parser.add_argument("--title", help="Book title")
    parser.add_argument("--author", help="Author name")
    args = parser.parse_args()
    
    input_dir = Path(args.input)
    essays_dir = input_dir / "essays"
    
    if not essays_dir.exists():
        print(f"Error: essays directory not found at {essays_dir}")
        return 1
    
    # Load manifest for metadata
    manifest_path = input_dir / "manifest.json"
    if manifest_path.exists():
        with open(manifest_path) as f:
            manifest = json.load(f)
        site = manifest.get("site", "unknown")
    else:
        site = "unknown"
        manifest = {}
    
    # Determine title and author
    title = args.title or f"Essays from {site.title()}"
    author = args.author or site.title()
    
    # Get all markdown files sorted
    essay_files = sorted(essays_dir.glob("*.md"))
    print(f"Found {len(essay_files)} essays")
    
    if not essay_files:
        print("Error: No essays found")
        return 1
    
    # Combine into single markdown
    combined_path = input_dir / "combined.md"
    with open(combined_path, "w") as out:
        # YAML frontmatter
        out.write("---\n")
        out.write(f"title: {title}\n")
        out.write(f"author: {author}\n")
        out.write("lang: en\n")
        out.write("---\n\n")
        
        for i, essay_file in enumerate(essay_files):
            content = essay_file.read_text()
            if i > 0:
                out.write("\n\n---\n\n")  # Page break
            out.write(content)
            out.write("\n")
    
    print(f"Combined essays written to {combined_path}")
    
    # Build pandoc command
    cmd = [
        "pandoc",
        str(combined_path),
        "-o", args.output,
        "--toc",
        "--toc-depth=2",
        f"--metadata=title:{title}",
        f"--metadata=author:{author}",
    ]
    
    if args.cover:
        cover_path = Path(args.cover)
        if not cover_path.exists():
            print(f"Warning: Cover not found at {cover_path}")
            print("⚠️  Proceeding without cover - consider generating one!")
        else:
            cmd.append(f"--epub-cover-image={args.cover}")
            print(f"Using cover: {args.cover}")
    else:
        print("⚠️  No cover specified! Use --cover to add one.")
    
    print(f"Running pandoc...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"pandoc error: {result.stderr}")
        return 1
    
    output_path = Path(args.output)
    size_mb = output_path.stat().st_size / (1024 * 1024)
    print(f"\n✅ EPUB created: {args.output} ({size_mb:.2f} MB)")
    print(f"   Title: {title}")
    print(f"   Author: {author}")
    print(f"   Essays: {len(essay_files)}")
    
    return 0


if __name__ == "__main__":
    exit(main())
```

### scripts/fetch_blog.py

```python
#!/usr/bin/env python3
"""Fetch essays/posts from supported blog sites."""

import argparse
import json
import os
import re
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup

SITES = {
    "paulgraham": {
        "archive_url": "https://paulgraham.com/articles.html",
        "base_url": "https://paulgraham.com/",
        "link_selector": "a[href$='.html']",
        "content_selector": "font",
        "title_selector": "title",
    },
    "kevinkelly": {
        "archive_url": "https://kk.org/thetechnium/",
        "base_url": "https://kk.org/thetechnium/",
        "link_selector": "article a",
        "content_selector": "article .entry-content",
        "title_selector": "h1.entry-title",
    },
    "sivers": {
        "archive_url": "https://sive.rs/blog",
        "base_url": "https://sive.rs/",
        "link_selector": "ul.posts a",
        "content_selector": "article",
        "title_selector": "h1",
    },
}


def fetch_page(url: str, retries: int = 3) -> str:
    """Fetch a page with retries."""
    for i in range(retries):
        try:
            resp = httpx.get(url, follow_redirects=True, timeout=30)
            resp.raise_for_status()
            return resp.text
        except Exception as e:
            if i == retries - 1:
                raise
            time.sleep(2 ** i)
    return ""


def get_article_links(archive_html: str, config: dict, base_url: str) -> list[str]:
    """Extract article links from archive page."""
    soup = BeautifulSoup(archive_html, "html.parser")
    links = []
    seen = set()
    
    for a in soup.select(config["link_selector"]):
        href = a.get("href", "")
        if not href or href.startswith("#"):
            continue
        full_url = urljoin(base_url, href)
        if full_url not in seen:
            seen.add(full_url)
            links.append(full_url)
    
    return links


def extract_article(html: str, url: str, config: dict) -> dict:
    """Extract article content from page."""
    soup = BeautifulSoup(html, "html.parser")
    
    # Get title
    title_elem = soup.select_one(config["title_selector"])
    title = title_elem.get_text(strip=True) if title_elem else urlparse(url).path.split("/")[-1]
    
    # Get content
    content_elem = soup.select_one(config["content_selector"])
    if not content_elem:
        content_elem = soup.find("body")
    
    # Convert to markdown-ish text
    content = content_elem.get_text("\n\n", strip=True) if content_elem else ""
    
    return {
        "url": url,
        "title": title,
        "content": content,
    }


def save_as_markdown(article: dict, output_dir: Path, index: int) -> Path:
    """Save article as markdown file."""
    # Clean title for filename
    clean_title = re.sub(r'[^\w\s-]', '', article["title"])[:50].strip()
    clean_title = re.sub(r'\s+', '-', clean_title).lower()
    filename = f"{index:03d}-{clean_title}.md"
    
    filepath = output_dir / filename
    with open(filepath, "w") as f:
        f.write(f"# {article['title']}\n\n")
        f.write(article["content"])
    
    return filepath


def main():
    parser = argparse.ArgumentParser(description="Fetch blog essays")
    parser.add_argument("--site", required=True, choices=list(SITES.keys()) + ["custom"])
    parser.add_argument("--url", help="Archive URL for custom sites")
    parser.add_argument("--output", required=True, help="Output directory")
    parser.add_argument("--limit", type=int, help="Limit number of articles")
    args = parser.parse_args()
    
    if args.site == "custom":
        if not args.url:
            print("Error: --url required for custom sites")
            return 1
        config = SITES["paulgraham"].copy()  # Use as template
        config["archive_url"] = args.url
        config["base_url"] = urljoin(args.url, "/")
    else:
        config = SITES[args.site]
    
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    essays_dir = output_dir / "essays"
    essays_dir.mkdir(exist_ok=True)
    
    print(f"Fetching archive from {config['archive_url']}...")
    archive_html = fetch_page(config["archive_url"])
    
    links = get_article_links(archive_html, config, config["base_url"])
    print(f"Found {len(links)} article links")
    
    if args.limit:
        links = links[:args.limit]
    
    articles = []
    for i, url in enumerate(links):
        print(f"[{i+1}/{len(links)}] Fetching {url}...")
        try:
            html = fetch_page(url)
            article = extract_article(html, url, config)
            if article["content"]:
                save_as_markdown(article, essays_dir, i)
                articles.append({"url": url, "title": article["title"]})
            time.sleep(0.5)  # Be polite
        except Exception as e:
            print(f"  Error: {e}")
    
    # Save manifest
    manifest = {
        "site": args.site,
        "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "article_count": len(articles),
        "articles": articles,
    }
    with open(output_dir / "manifest.json", "w") as f:
        json.dump(manifest, f, indent=2)
    
    print(f"\nFetched {len(articles)} articles to {output_dir}")
    return 0


if __name__ == "__main__":
    exit(main())
```

### scripts/send_to_kindle.py

```python
#!/usr/bin/env python3
"""Send EPUB to Kindle via Mail.app."""

import argparse
import subprocess
from pathlib import Path

DEFAULT_KINDLE_EMAIL = "simonpilkington74_8oVjpj@kindle.com"


def send_via_mail_app(file_path: str, kindle_email: str, subject: str) -> bool:
    """Send file to Kindle using Mail.app AppleScript."""
    
    applescript = f'''
    tell application "Mail"
        set newMessage to make new outgoing message with properties {{subject:"{subject}", visible:false}}
        tell newMessage
            make new to recipient at end of to recipients with properties {{address:"{kindle_email}"}}
            set content to "Sent from blog-to-kindle skill."
            make new attachment with properties {{file name:"{file_path}"}} at after the last paragraph
        end tell
        send newMessage
    end tell
    '''
    
    result = subprocess.run(
        ["osascript", "-e", applescript],
        capture_output=True,
        text=True
    )
    
    return result.returncode == 0


def main():
    parser = argparse.ArgumentParser(description="Send EPUB to Kindle")
    parser.add_argument("--file", required=True, help="EPUB file to send")
    parser.add_argument("--kindle-email", default=DEFAULT_KINDLE_EMAIL, help="Kindle email address")
    parser.add_argument("--subject", help="Email subject (default: filename)")
    args = parser.parse_args()
    
    file_path = Path(args.file).resolve()
    
    if not file_path.exists():
        print(f"Error: File not found: {file_path}")
        return 1
    
    if not file_path.suffix.lower() in [".epub", ".mobi", ".pdf"]:
        print(f"Warning: {file_path.suffix} may not be supported by Kindle")
    
    # Check file size
    size_mb = file_path.stat().st_size / (1024 * 1024)
    if size_mb > 50:
        print(f"Error: File too large ({size_mb:.1f} MB). Kindle limit is 50MB.")
        return 1
    
    subject = args.subject or file_path.stem.replace("_", " ").replace("-", " ").title()
    
    print(f"Sending to Kindle...")
    print(f"  File: {file_path}")
    print(f"  Size: {size_mb:.2f} MB")
    print(f"  To: {args.kindle_email}")
    print(f"  Subject: {subject}")
    
    success = send_via_mail_app(str(file_path), args.kindle_email, subject)
    
    if success:
        print(f"\n✅ Sent to Kindle!")
        print(f"   Should arrive in a few minutes.")
        return 0
    else:
        print(f"\n❌ Failed to send. Check Mail.app.")
        return 1


if __name__ == "__main__":
    exit(main())
```

