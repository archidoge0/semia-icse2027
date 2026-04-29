---
name: zoomin-scraper
description: Scrape documentation content from Zoomin Software portals using Playwright browser automation to handle dynamic content loading. Use when standard web fetching (requests/BeautifulSoup) returns generic content or fails to capture the main documentation body.
---

# Zoomin Scraper Skill

This skill provides a mechanism to robustly scrape content from documentation portals powered by Zoomin Software. It leverages Playwright to launch a headless Chromium browser, execute JavaScript, wait for dynamic content to load, and then extract the rendered text from the main article body.

## Usage

To use this skill, you need to provide a file containing a list of URLs, one URL per line. The skill will then process each URL, saving the extracted content to a specified output directory.

### Prerequisites (Manual Setup)

This skill relies on Playwright. Before using this skill for the first time on a new system, you *must* manually install Playwright and its browser binaries by running the following commands in your terminal:

```bash
pip install playwright
playwright install chromium
```
These commands should be executed within the virtual environment you intend to use for this skill.

### Running the Scraper

To run the scraper, you will invoke the `run_scraper.sh` script, which is located within this skill's `scripts/` directory. This wrapper script will activate your specified Python virtual environment before executing the main Python Playwright script.

**Parameters for `run_scraper.sh`:**

*   **`urls_file`**: The path to a text file containing the URLs to scrape, one URL per line.
*   **`output_directory`** (optional): The directory where the scraped content will be saved. If not provided, it defaults to `scraped_docs_output`.
*   **`venv_path`**: The absolute path to your Python virtual environment (e.g., `/home/justin/scraper/.env`).

**Example:**

Assuming your list of URLs is in `path/to/urls.txt`, you want to save the output to `my_scraped_docs/`, and your virtual environment is at `path/to/my_venv`:

```bash
zoomin-scraper urls_file="path/to/urls.txt" output_directory="my_scraped_docs" venv_path="path/to/my_venv"
```

The script will launch a headless Chromium browser, navigate to each URL, wait for the main content to load (specifically targeting `<article id="zDocsContent">`), and then save the extracted text. It includes a user agent to mimic a regular browser and a small delay between requests to be polite to the server.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "recklessop",
  "slug": "zoomin-scraper-recklessop",
  "displayName": "Zoomin Docs Portal Scraper Tool",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771289349323,
    "commit": "https://github.com/openclaw/skills/commit/02b65b0bf13024a7fc0c6d0fd23adf431f3fd32a"
  },
  "history": [
    {
      "version": "1.0.1",
      "publishedAt": 1771288931064,
      "commit": "https://github.com/openclaw/skills/commit/28de8d615229f2ccdac76b2a42f54ec0a59e60d4"
    }
  ]
}
```

### scripts/analyze_docs_batch.py

```python
import os
import json

def analyze_docs_batch(file_paths):
    results = []
    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract topic from filename
            filename = os.path.basename(file_path)
            # Remove hash and .txt extension, replace underscores with spaces
            topic = filename.split('_', 1)[1].replace('.txt', '').replace('_', ' ').strip()
            # Further clean up common suffixes like 'htm'
            topic = topic.replace('htm', '').strip()
            topic = topic.replace('Admin HV HTML page', '').strip()
            topic = topic.replace('Install HV HTML page', '').strip()
            topic = topic.replace('Scale Bench Guide HTML page', '').strip()
            topic = topic.replace('Scale Bench Guide HTML 97 page', '').strip()
            topic = topic.replace('z kb articles zertokbs page', '').strip()


            # Simple summarization and categorization (can be refined with LLM if needed for deeper analysis)
            summary = content[:500].strip() + "..." if len(content) > 500 else content.strip()

            category = "General/Overview" # Default
            if "install" in topic.lower() or "installation" in topic.lower() or "deploy" in topic.lower() or "setup" in topic.lower():
                category = "Installation/Setup"
            elif "configure" in topic.lower() or "setting" in topic.lower() or "pair" in topic.lower() or "routing" in topic.lower():
                category = "Configuration"
            elif "monitor" in topic.lower() or "performance" in topic.lower() or "report" in topic.lower():
                category = "Monitoring/Reporting"
            elif "troubleshoot" in topic.lower() or "error" in topic.lower() or "log" in topic.lower() or "diagnostic" in topic.lower():
                category = "Troubleshooting"
            elif "recovery" in topic.lower() or "failover" in topic.lower() or "restore" in topic.lower() or "migration" in topic.lower() or "clone" in topic.lower() or "move" in topic.lower():
                category = "Recovery/Migration"
            elif "vpg" in topic.lower() or "protection" in topic.lower() or "vm" in topic.lower() or "journal" in topic.lower() or "replication" in topic.lower() or "usage" in topic.lower():
                category = "Usage/Protection"
            elif "prereq" in topic.lower() or "requirement" in topic.lower() or "consideration" in topic.lower():
                category = "Prerequisites/Planning"
            elif "ltr" in topic.lower() or "advanced" in topic.lower() or "policy" in topic.lower():
                category = "Advanced Features"
            
            results.append({
                'file_path': file_path,
                'topic': topic,
                'summary': summary,
                'category': category
            })
        except Exception as e:
            results.append({
                'file_path': file_path,
                'error': str(e)
            })
    print(json.dumps(results)) # Print to stdout for OpenClaw to capture

if __name__ == "__main__":
    import sys
    # Expecting: python analyze_docs_batch.py <file_path_1> <file_path_2> ...
    file_paths = sys.argv[1:]
    analyze_docs_batch(file_paths)
```

### scripts/run_scraper.sh

```shell
#!/bin/bash
set -x

# Exit immediately if a command exits with a non-zero status.
set -e

# Arguments: urls_file_path output_dir venv_path
URLS_FILE="$1"
OUTPUT_DIR="$2"
VENV_PATH="$3"

# Check if virtual environment path is provided
if [ -z "$VENV_PATH" ]; then
    echo "Error: Virtual environment path not provided."
    exit 1
fi

# Activate the virtual environment
if [ -f "$VENV_PATH/bin/activate" ]; then
    source "$VENV_PATH/bin/activate"
    echo "Activated virtual environment: $VENV_PATH"
else
    echo "Error: Virtual environment activation script not found at $VENV_PATH/bin/activate"
    exit 1
fi

# Run the Python scraper script
mkdir -p "$OUTPUT_DIR"
echo "DEBUG: Ensured output directory exists: $OUTPUT_DIR"
python "$(dirname "$0")/scrape_zoomin.py" "$URLS_FILE" "$OUTPUT_DIR"

# Deactivate is not strictly necessary in a sub-agent context as the shell exits,
# but it's good practice for general purpose scripts.
deactivate

echo "Scraping script finished."
```

### scripts/scrape_zoomin.py

```python
import os
import hashlib
import time
import sys
from playwright.sync_api import sync_playwright

def scrape_zoomin_docs_playwright(urls_file_path, output_dir="zerto_hyperv_docs_playwright_scrape"):
    """
    Scrapes Zerto documentation URLs using Playwright to handle dynamic content.
    """
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    all_urls = []
    try:
        with open(urls_file_path, 'r', encoding='utf-8') as f:
            all_urls = [line.strip() for line in f if line.strip()]
        print(f"DEBUG: Successfully read {len(all_urls)} URLs from {urls_file_path}")
    except FileNotFoundError:
        print(f"ERROR: URLs file not found at {urls_file_path}")
        return

    results = {'success_files': [], 'failed_urls': {}}

    print(f"DEBUG: Attempting to scrape {len(all_urls)} URLs using Playwright into {output_dir}...")

    with sync_playwright() as p:
        # Launch a headless Chromium browser instance
        # Set headless=False if you want to see the browser opening (for debugging)
        browser = p.chromium.launch(headless=True) 
        
        # Create a new browser context with a custom user agent to mimic a regular browser
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        for i, url in enumerate(all_urls):
            print(f"[{i+1}/{len(all_urls)}] Scraping: {url}")
            try:
                # Navigate to the URL and wait until the DOM is fully loaded
                page.goto(url, wait_until="domcontentloaded", timeout=30000) # 30 second timeout for navigation
                
                # Wait for the main content element to appear on the page
                # This is crucial for dynamically loaded content
                page.wait_for_selector('article#zDocsContent', timeout=15000) # Wait up to 15 seconds for the content div
                
                # Extract the text content from the identified main article
                # inner_text() gets the rendered text, including text from child elements
                extracted_text = page.locator('article#zDocsContent').inner_text()
                # Remove version dropdown and associated metadata if present
                import re
                # This pattern targets the "Version:" header and all content until the start
                # of the actual feature request submission instructions, using a lookahead.
                version_pattern = r"Version:.*?(?=From the Zerto User Interface)"
                extracted_text = re.sub(version_pattern, "", extracted_text, flags=re.DOTALL)
                # Also remove any leading whitespace/newlines that might remain from the substitution
                extracted_text = extracted_text.strip()


                
                # Basic check to ensure content is not empty or generic portal text
                if extracted_text.strip() and "Powered by Zoomin Software" not in extracted_text[:500]:
                    # Create a unique filename using a hash of the URL
                    filename_hash = hashlib.md5(url.encode('utf-8')).hexdigest()
                    # Sanitize URL for filename, keeping only alphanumeric and replacing others with underscore
                    safe_filename_part = ''.join(c if c.isalnum() else '_' for c in url).replace('https___help_zerto_com_bundle_', '')
                    final_filename = f"{filename_hash}_{safe_filename_part[:50]}.txt" # Use hash + sanitized part, truncate for length
                    file_path = os.path.join(output_dir, final_filename)
                    print(f"DEBUG: Attempting to write to {file_path}")
                    try:
                        os.makedirs(output_dir, exist_ok=True) # Ensure directory exists
                        with open(file_path, 'w', encoding='utf-8') as outfile:
                            outfile.write(extracted_text)
                        print(f"DEBUG: Successfully wrote {len(extracted_text)} bytes to {file_path}")
                        
                        results['success_files'].append({
                            'original_url': url,
                            'file_path': file_path
                        })
                    except Exception as e:
                        results['failed_urls'][url] = f"File write error: {e}"
                        print(f"ERROR: File write error for {url}: {e}")
                else:
                    results['failed_urls'][url] = "Extracted text was empty, contained only whitespace, or looked like generic portal content."
                    print(f"DEBUG: Skipping write for {url}: {results['failed_urls'][url]}")
            except Exception as e:
                results['failed_urls'][url] = f"Scraping/parsing failed: {e}"
                print(f"ERROR: Scraping/parsing failed for {url}: {e}")
            
            time.sleep(1) # Be polite, add a small delay between requests to avoid overwhelming the server

        browser.close() # Close the browser when all URLs are processed

    print("\n--- Scraping Summary ---")
    print(f"Successfully scraped {len(results['success_files'])} URLs.")
    if results['failed_urls']:
        print(f"Failed to scrape {len(results['failed_urls'])} URLs:")
        for url, error in results['failed_urls'].items():
            print(f"- {url}: {error}")
    else:
        print("All URLs scraped successfully!")

    print("Scraping script finished.")

if __name__ == "__main__":
    # Default values for arguments (can be overridden by command line)
    default_urls_file = 'zerto_hyperv_urls.txt'
    default_output_dir = 'zerto_hyperv_docs_playwright_scrape'

    # Parse command line arguments. Expecting: python scrape_zoomin.py <urls_file_path> <output_dir>
    # sys.argv[0] is the script name itself
    urls_file = sys.argv[1] if len(sys.argv) > 1 else default_urls_file
    output_dir = sys.argv[2] if len(sys.argv) > 2 else default_output_dir

    scrape_zoomin_docs_playwright(urls_file, output_dir)
```

