---
name: edstem
description: Fetch, sync, and organize EdStem discussion threads for any course or institution. Use when checking for new EdStem posts, syncing course discussion forums, reviewing student/staff questions and answers, or when the user asks to check EdStem, review course discussions, or stay updated on class forums.
---

# EdStem

Fetch and organize EdStem discussion threads from any course or institution with automatic staff/student differentiation.

## Quick Start

Fetch recent threads for any course:

```bash
cd /home/axel/.openclaw/workspace/skills/edstem/scripts
python3 fetch-edstem.py <course_id> [output_dir] [--course-name "Course Name"]
```

**Examples:**
```bash
# Fetch to default directory (./edstem-<course_id>)
python3 fetch-edstem.py 92041

# Fetch to specific directory
python3 fetch-edstem.py 92041 ./machine-learning

# Specify course name for clearer output
python3 fetch-edstem.py 92041 --course-name "Machine Learning"

# Combine directory and course name
python3 fetch-edstem.py 92041 ./ml-course --course-name "Machine Learning"

# Fetch more threads (default is 10)
python3 fetch-edstem.py 92041 --limit 25
```

## Finding Your Course ID

To find your EdStem course ID:

1. Log into EdStem and navigate to your course
2. Look at the URL: `https://edstem.org/us/courses/<course_id>/`
3. The number in the URL is your course ID

Alternatively, use the API to list your courses:
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" https://us.edstem.org/api/user | jq '.courses[] | {id: .course.id, name: .course.name}'
```

## What Gets Fetched

For each course:
- **threads.json** - Full thread list with metadata
- **thread-XXX.md** - Individual threads formatted as markdown
  - Thread title, category, timestamps
  - Original post content
  - All answers and comments
  - **[STAFF]** or **[STUDENT]** tags on every post

## Features

- **Institution-agnostic**: Works with any school using EdStem
- **Staff differentiation**: Clearly marks instructor/TA posts vs student posts
- **Structured output**: Markdown format for easy reading and searching
- **API-based**: Uses EdStem's official API (no scraping)
- **Flexible output**: Choose your own output directory and organization scheme

## Authentication

The skill uses a bearer token stored in the Python script. To use with your own account:

1. Log into EdStem in your browser
2. Open Developer Tools → Network tab
3. Reload any EdStem page
4. Find an API request and copy the `Authorization: Bearer ...` token
5. Update `ED_TOKEN` in `scripts/fetch-edstem.py`

**Current token location:** Line 20 in `scripts/fetch-edstem.py`

If API calls fail (401 Unauthorized), your token likely expired and needs refresh.

## Scripts

### fetch-edstem.py (recommended)
Full-featured Python script with markdown formatting and staff/student differentiation.

**Usage:**
```bash
python3 scripts/fetch-edstem.py <course_id> [output_dir] [options]
```

**Options:**
- `output_dir` - Where to save threads (default: `./edstem-<course_id>`)
- `--course-name NAME` - Display name for the course
- `--limit N` - Number of threads to fetch (default: 10)

**Features:**
- Fetches thread metadata and full details
- Full markdown formatting with answers and comments
- Automatic staff role detection
- JSON cache of thread list
- Auto-creates output directory

### fetch-edstem.sh (lightweight alternative)
Bash/curl version for raw JSON fetching without dependencies.

**Usage:**
```bash
bash scripts/fetch-edstem.sh <course_id> [output_dir]
```

**Outputs:**
- Raw JSON files for each thread
- Requires manual formatting or post-processing

## Common Workflows

### Check for new posts
```bash
python3 scripts/fetch-edstem.py 92041 ~/courses/ml-spring-2025
```

### Sync multiple courses
```bash
# Create a simple sync script
for course in "92041:machine-learning" "94832:advanced-rl"; do
    IFS=':' read -r id name <<< "$course"
    python3 scripts/fetch-edstem.py $id ~/courses/$name --course-name "$name"
done
```

### Review recent activity
After fetching, check the markdown files:
```bash
ls -lt ./edstem-92041/*.md | head
cat ./edstem-92041/thread-001.md
```

### Search across threads
```bash
grep -r "gradient descent" ./edstem-92041/*.md
```

## Output Structure

```
<output_dir>/
├── threads.json              # Thread metadata
├── thread-001.md             # Individual threads
├── thread-002.md
└── ...
```

Each markdown file contains:
- Thread metadata (number, title, category, timestamps)
- Original post with author role
- All answers (sorted, with role tags)
- All comments (with role tags)

## Integration Examples

### With LLM agents
```bash
# Fetch threads and analyze with your agent
python3 fetch-edstem.py 92041 ./course-data
# Then: "Summarize the most common questions in ./course-data/"
```

### Automated monitoring
```bash
# Add to cron for daily sync
0 9 * * * cd /path/to/skills/edstem/scripts && python3 fetch-edstem.py 92041 ~/courses/ml
```

### Custom organization
```bash
# Organize by semester and institution
python3 fetch-edstem.py 92041 ~/school/stanford/2025-spring/cs229
python3 fetch-edstem.py 94832 ~/school/mit/2025-spring/6.7920
```

## Troubleshooting

**401 Unauthorized:** Token expired. Re-authenticate and update `ED_TOKEN` in the script.

**Course not found:** Verify the course ID and that your account has access.

**Empty threads:** Check that the course has discussion posts and you're enrolled.

**Rate limiting:** EdStem may rate-limit API requests. Add delays between fetches if needed.

## Contributing

This skill is open-source and institution-agnostic by design. Improvements welcome:
- Better content parsing (EdStem uses XML-based document format)
- Support for filtering by category or date range
- Incremental sync (only fetch new threads)
- Export to other formats (JSON, HTML, etc.)

## Version History

- **1.1.0** - Made institution-agnostic with flexible parameters
- **1.0.0** - Initial release

## [Additional Markdown]

### CHANGELOG.md

# Changelog

All notable changes to the EdStem skill will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2025-02-17

### Changed
- **BREAKING**: Removed hardcoded Columbia course ID mappings
- Made skill institution-agnostic to work with any EdStem-using institution
- Changed Python script to accept command-line arguments instead of hardcoded mappings
- Default output directory now `./edstem-<course_id>` instead of fixed course paths
- Updated bash script to accept `[output_dir]` instead of `<course_dir_name>`

### Added
- `--course-name` option to specify custom course name
- `--limit` option to control number of threads fetched (default: 10)
- `output_dir` positional argument for flexible output location
- Auto-detection of course name from EdStem API
- Improved error handling for missing user data in threads
- VERSION file with semver version tracking
- README.md for ClawHub/repository listing
- CHANGELOG.md for version history
- Comprehensive documentation for multi-institution use
- Examples for different institutions (Stanford, MIT, etc.)
- Troubleshooting section in SKILL.md
- Integration examples for LLM agents and automation

### Fixed
- Handle missing user data gracefully (shows "(Unknown)" instead of crashing)
- Better error messages when course not found
- Improved path resolution (shows absolute path on completion)

### Documentation
- Removed all Columbia-specific language from SKILL.md
- Added "Finding Your Course ID" section
- Added "Integration Examples" section
- Added "Troubleshooting" section
- Updated all usage examples to be institution-neutral
- Clarified authentication token setup process

## [1.0.0] - 2025-02-17

### Added
- Initial release of EdStem skill
- Python script for fetching and formatting EdStem threads
- Bash script alternative for raw JSON fetching
- Staff/student role differentiation
- Markdown formatting for threads, answers, and comments
- JSON cache of thread metadata
- Support for Columbia courses (hardcoded mappings)
- SKILL.md documentation

### MIGRATION_NOTES.md

# Migration Notes: v1.0.0 → v1.1.0

## For Users Upgrading from v1.0.0

### What Changed

The EdStem skill has been completely refactored to be **institution-agnostic**. It now works with any school using EdStem, not just Columbia.

### Breaking Changes

#### 1. Command-Line Interface
**Old (v1.0.0):**
```bash
python3 fetch-edstem.py 92041  # Used hardcoded course mapping
```

**New (v1.1.0):**
```bash
python3 fetch-edstem.py 92041 ./output-dir --course-name "Your Course"
```

#### 2. Output Directory
**Old:**
- Hardcoded to `/home/axel/.openclaw/workspace/school/courses/<course-dir>/edstem/`
- Required course ID to be in predefined mapping

**New:**
- Defaults to `./edstem-<course_id>` in current directory
- Can be customized via positional argument
- No predefined mappings required

#### 3. Course Mappings Removed
The `course_dirs` dictionary in the Python script has been removed:
```python
# REMOVED:
course_dirs = {
    92041: "machine-learning",
    94832: "advanced-rl",
    93717: "applied-ml"
}
```

Now pass directories explicitly or use the default.

### Migration Steps

#### For Automated Scripts

**Old script:**
```bash
#!/bin/bash
for course_id in 92041 94832 93717; do
    python3 fetch-edstem.py $course_id
done
```

**Updated script:**
```bash
#!/bin/bash
# Define course mappings in your script
declare -A courses=(
    [92041]="machine-learning"
    [94832]="advanced-rl"
    [93717]="applied-ml"
)

for course_id in "${!courses[@]}"; do
    course_name="${courses[$course_id]}"
    python3 fetch-edstem.py $course_id ~/courses/$course_name --course-name "$course_name"
done
```

#### For Direct Usage

**Option 1: Keep old directory structure**
```bash
# Replicate old behavior manually
python3 fetch-edstem.py 92041 \
    ~/.openclaw/workspace/school/courses/machine-learning/edstem \
    --course-name "Machine Learning"
```

**Option 2: Use new default structure**
```bash
# Use new defaults (simpler)
cd ~/courses/machine-learning
python3 fetch-edstem.py 92041
```

### New Features in v1.1.0

1. **Flexible output directory:**
   ```bash
   python3 fetch-edstem.py 92041 ./any/path/you/want
   ```

2. **Course name specification:**
   ```bash
   python3 fetch-edstem.py 92041 --course-name "CS229 Machine Learning"
   ```

3. **Configurable thread limit:**
   ```bash
   python3 fetch-edstem.py 92041 --limit 25  # Fetch 25 threads instead of 10
   ```

4. **Auto-detection of course name:**
   If you don't specify `--course-name`, the script fetches it from the API automatically.

5. **Better error handling:**
   Handles missing user data gracefully instead of crashing.

### Configuration Changes

#### Authentication Token

No changes to authentication. The `ED_TOKEN` is still in the same location:
- **File:** `scripts/fetch-edstem.py`
- **Line:** ~20

Update it the same way as before.

#### File Locations

**Scripts:**
- ✅ `scripts/fetch-edstem.py` (updated)
- ✅ `scripts/fetch-edstem.sh` (updated)

**Documentation:**
- ✅ `SKILL.md` (completely rewritten)
- 🆕 `README.md` (new)
- 🆕 `CHANGELOG.md` (new)
- 🆕 `VERSION` (new)

### Examples for Different Institutions

The skill now works with any EdStem institution:

```bash
# Stanford
python3 fetch-edstem.py 12345 ~/stanford/cs229

# MIT
python3 fetch-edstem.py 67890 ~/mit/6.7920

# Your school
python3 fetch-edstem.py <your_course_id> ~/path/to/course
```

### Backward Compatibility

**None.** This is a breaking change requiring updates to any automated scripts or workflows using v1.0.0.

However, the migration is straightforward:
1. Add output directory parameter
2. Add course name if desired
3. Update any hardcoded path expectations

### Testing Your Migration

After updating, test with:
```bash
# Test help
python3 fetch-edstem.py --help

# Test fetch (dry run - check what it would do)
python3 fetch-edstem.py 92041 /tmp/test-edstem --limit 1

# Verify output
ls -la /tmp/test-edstem/
```

### Getting Help

- Review `README.md` for full usage examples
- Check `SKILL.md` for detailed documentation
- See `CHANGELOG.md` for complete list of changes
- Open an issue if you encounter problems

### Rollback to v1.0.0

If needed, you can rollback:
```bash
cd ~/.openclaw/workspace/skills/edstem
git checkout b9895a1  # v1.0.0 commit
```

However, we recommend migrating to v1.1.0 for better flexibility and ongoing support.

### PUBLISHING.md

# Publishing to ClawHub

This document outlines the steps to publish the EdStem skill to ClawHub.

## Pre-Publishing Checklist

- [x] Remove institution-specific code and documentation
- [x] Add flexible command-line parameters
- [x] Update SKILL.md with general documentation
- [x] Create README.md for repository listing
- [x] Add VERSION file (currently: 1.1.0)
- [x] Create CHANGELOG.md with version history
- [x] Test scripts with --help flag
- [x] Commit all changes to git

## Version: 1.1.0

**Release Date:** 2025-02-17

**Key Changes:**
- Made institution-agnostic (works with any EdStem school)
- Added flexible parameters (course_id, output_dir, --course-name)
- Removed hardcoded Columbia course mappings
- Improved error handling and documentation

## Git Repository Status

```bash
Current branch: master
Recent commits:
  8101fef - Add CHANGELOG.md documenting version history
  d3fa70c - Bump version to 1.1.0 and add README for ClawHub
  e1be476 - Make EdStem skill institution-agnostic
  b9895a1 - Initial EdStem skill (v1.0.0)
```

## Files Ready for Publishing

### Core Files
- `scripts/fetch-edstem.py` - Main Python script
- `scripts/fetch-edstem.sh` - Bash alternative
- `SKILL.md` - OpenClaw skill documentation

### Metadata
- `VERSION` - Version number (1.1.0)
- `README.md` - Repository/ClawHub listing
- `CHANGELOG.md` - Version history
- `PUBLISHING.md` - This file

### Git
- `.git/` - Git repository with full history

## Publishing Steps

### Option 1: Push to Public Git Repository

1. **Create GitHub/GitLab repository:**
   ```bash
   # On GitHub/GitLab, create new repository: openclaw-skill-edstem
   ```

2. **Add remote and push:**
   ```bash
   cd /home/axel/.openclaw/workspace/skills/edstem
   git remote add origin https://github.com/YOUR_USERNAME/openclaw-skill-edstem.git
   git branch -M main
   git push -u origin main
   ```

3. **Create release:**
   - Go to repository releases
   - Create new release with tag `v1.1.0`
   - Title: "EdStem Skill v1.1.0 - Institution-Agnostic"
   - Description: Copy from CHANGELOG.md [1.1.0] section
   - Attach: None needed (git release is sufficient)

### Option 2: Submit to ClawHub Registry

1. **Package the skill:**
   ```bash
   cd /home/axel/.openclaw/workspace/skills
   tar -czf edstem-1.1.0.tar.gz edstem/
   ```

2. **Submit to ClawHub:**
   ```bash
   openclaw skills publish edstem
   # Or manually upload edstem-1.1.0.tar.gz to ClawHub web interface
   ```

3. **Fill out ClawHub listing:**
   - Name: `edstem`
   - Version: `1.1.0`
   - Description: Copy from README.md overview
   - Tags: `edstem`, `education`, `forum`, `api`, `discussion`
   - License: `MIT`
   - Repository: (link to git repo if public)

## Installation Instructions (for users)

### Via ClawHub (when published):
```bash
openclaw skills install edstem
```

### Via Git:
```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/YOUR_USERNAME/openclaw-skill-edstem.git edstem
```

### Manual:
1. Download release tarball
2. Extract to `~/.openclaw/workspace/skills/edstem`
3. Update `ED_TOKEN` in `scripts/fetch-edstem.py`

## Post-Publishing

- [ ] Update ClawHub listing with repository URL
- [ ] Announce on OpenClaw community channels
- [ ] Monitor for issues and feature requests
- [ ] Plan next version improvements

## Future Version Ideas (v1.2.0+)

- Better XML parsing for thread content
- Filter by category or date range
- Incremental sync (fetch only new threads)
- Export to HTML or other formats
- Support for multiple authentication tokens
- EdStem webhook integration
- Search and indexing features

## Notes

**Security:** The skill includes a bearer token by default. Users should:
1. Replace with their own token
2. Keep the token private (add to .gitignore if forking)
3. Rotate token periodically for security

**Breaking Changes from v1.0.0:**
- Removed hardcoded Columbia course mappings
- Changed command-line interface (now requires course_id as argument)
- Changed default output location (now `./edstem-<course_id>` instead of fixed paths)

Users upgrading from v1.0.0 should review the new usage in README.md.

### README.md

# EdStem Integration Skill

Fetch, sync, and organize EdStem discussion threads from any course or institution with automatic staff/student differentiation.

## Overview

This skill provides tools to programmatically access EdStem discussion forums, making it easy to:
- Monitor course discussions
- Review student questions and instructor answers
- Archive forum content
- Analyze discussion patterns
- Integrate EdStem with LLM agents and automation workflows

**Institution-agnostic:** Works with any school using EdStem (not limited to any specific institution).

## Features

- ✅ **Staff differentiation**: Clearly marks instructor/TA posts vs student posts
- ✅ **Structured output**: Markdown format for easy reading and searching
- ✅ **API-based**: Uses EdStem's official API (no scraping)
- ✅ **Flexible output**: Choose your own output directory and organization scheme
- ✅ **Course auto-detection**: Automatically fetches course name from API
- ✅ **Lightweight alternative**: Bash script available for environments without Python

## Quick Start

```bash
# Clone or install the skill
cd ~/.openclaw/workspace/skills/edstem

# Fetch threads from any course
python3 scripts/fetch-edstem.py <course_id>

# Example with custom directory
python3 scripts/fetch-edstem.py 92041 ./my-course
```

## Installation

1. Install in your OpenClaw workspace:
   ```bash
   cd ~/.openclaw/workspace/skills
   git clone <repo-url> edstem
   ```

2. Configure authentication:
   - Log into EdStem in your browser
   - Open Developer Tools → Network tab
   - Copy the `Authorization: Bearer ...` token from any API request
   - Update `ED_TOKEN` in `scripts/fetch-edstem.py` (line 20)

3. Test it:
   ```bash
   cd edstem/scripts
   python3 fetch-edstem.py --help
   ```

## Usage Examples

### Basic fetch
```bash
python3 fetch-edstem.py 92041
```

### Specify output directory
```bash
python3 fetch-edstem.py 92041 ~/courses/machine-learning
```

### Add course name for clarity
```bash
python3 fetch-edstem.py 92041 --course-name "Machine Learning CS229"
```

### Fetch more threads
```bash
python3 fetch-edstem.py 92041 --limit 25
```

### Sync multiple courses
```bash
for course_id in 92041 94832 93717; do
    python3 fetch-edstem.py $course_id ~/courses/course-$course_id
done
```

## Finding Your Course ID

Your EdStem course ID is in the URL when you visit a course:
```
https://edstem.org/us/courses/12345/
                              ^^^^^
                           Course ID
```

Or use the API to list all your courses:
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \
  https://us.edstem.org/api/user | jq '.courses[] | {id: .course.id, name: .course.name}'
```

## Output Format

The skill saves:
- `threads.json` - Full thread list with metadata
- `thread-XXX.md` - Individual threads as readable markdown

Each markdown file includes:
- Thread title, category, and timestamps
- Original post with author role ([STAFF] or [STUDENT])
- All answers and comments with role tags
- Sorted chronologically

## Use Cases

### With LLM Agents
```bash
# Fetch and analyze
python3 fetch-edstem.py 92041 ./course-data
# Then ask your agent: "Summarize common questions in ./course-data/"
```

### Automated Monitoring
```bash
# Daily sync via cron
0 9 * * * cd ~/.openclaw/workspace/skills/edstem/scripts && \
  python3 fetch-edstem.py 92041 ~/courses/ml
```

### Multi-Institution Setup
```bash
# Organize by school and semester
python3 fetch-edstem.py 92041 ~/school/stanford/2025-spring/cs229
python3 fetch-edstem.py 94832 ~/school/mit/2025-spring/6.7920
```

### Search Across Threads
```bash
# After fetching
grep -r "gradient descent" ./edstem-92041/*.md
```

## Requirements

- Python 3.6+
- `requests` library (`pip install requests`)
- Valid EdStem authentication token

The bash script alternative only requires:
- `curl`
- `jq`

## Documentation

See [SKILL.md](SKILL.md) for complete documentation including:
- Detailed API usage
- Troubleshooting guide
- Integration examples
- Contributing guidelines

## Version History

- **1.1.0** (2025-02-17) - Made institution-agnostic with flexible parameters
- **1.0.0** - Initial release (Columbia-specific)

## License

MIT License - Free to use and modify

## Contributing

Contributions welcome! Areas for improvement:
- Better content parsing (EdStem uses XML-based document format)
- Support for filtering by category or date range
- Incremental sync (only fetch new threads)
- Export to other formats (JSON, HTML, etc.)

## Support

For issues or questions:
- Check [SKILL.md](SKILL.md) for troubleshooting
- Open an issue on the repository
- Review the EdStem API documentation

---

Built for the OpenClaw ecosystem 🐾


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "axel5o5",
  "slug": "edstem",
  "displayName": "EdStem",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771296827660,
    "commit": "https://github.com/openclaw/skills/commit/f3032f080802783ce78a333b6d283eab510856d5"
  },
  "history": []
}
```

### scripts/fetch-edstem.py

```python
#!/usr/bin/env python3
"""
Fetch EdStem threads for any course and save with staff/student differentiation

Usage: 
    python3 fetch-edstem.py <course_id> [output_dir] [--course-name NAME]
    
Examples:
    python3 fetch-edstem.py 92041
    python3 fetch-edstem.py 92041 ./ml-course
    python3 fetch-edstem.py 92041 --course-name "Machine Learning"
    python3 fetch-edstem.py 92041 ./ml-course --course-name "Machine Learning"
"""

import sys
import json
import requests
import argparse
from pathlib import Path
from datetime import datetime

ED_TOKEN = "dptT0u.adkdSAKHoFQpttiLLmuxaJRqxekDmNMIxaYZgLUn"
ED_BASE = "https://us.edstem.org/api"

def fetch_course_info(course_id):
    """Get course info including staff list"""
    headers = {"Authorization": f"Bearer {ED_TOKEN}"}
    resp = requests.get(f"{ED_BASE}/user", headers=headers)
    resp.raise_for_status()
    user_data = resp.json()
    
    # Find the course
    for entry in user_data['courses']:
        if entry['course']['id'] == course_id:
            return entry['course']
    
    raise ValueError(f"Course {course_id} not found")

def fetch_threads(course_id, limit=50):
    """Fetch recent threads for a course"""
    headers = {"Authorization": f"Bearer {ED_TOKEN}"}
    resp = requests.get(
        f"{ED_BASE}/courses/{course_id}/threads",
        params={"limit": limit, "sort": "new"},
        headers=headers
    )
    resp.raise_for_status()
    return resp.json()['threads']

def fetch_thread_detail(thread_id):
    """Fetch full thread with comments"""
    headers = {"Authorization": f"Bearer {ED_TOKEN}"}
    resp = requests.get(f"{ED_BASE}/threads/{thread_id}", headers=headers)
    resp.raise_for_status()
    return resp.json()['thread']

def is_staff(user_role):
    """Check if user is staff (instructor/TA)"""
    return user_role in ['staff', 'admin', 'tutor']

def format_thread_markdown(thread):
    """Format thread as markdown with staff differentiation"""
    md = []
    md.append(f"# Thread #{thread['number']}: {thread['title']}")
    md.append(f"**Category:** {thread['category']}")
    md.append(f"**Posted:** {thread['created_at']}")
    
    # Handle cases where user might not be present
    if 'user' in thread and thread['user']:
        author = thread['user']['name']
        role = '[STAFF]' if is_staff(thread['user'].get('role')) else '[STUDENT]'
        md.append(f"**Author:** {author} {role}")
    else:
        md.append(f"**Author:** (Unknown)")
    
    md.append("")
    md.append("---")
    md.append("")
    
    # Main post content (simplified - would need XML parsing for full content)
    md.append("## Original Post")
    md.append("")
    md.append(thread.get('document', '(Content unavailable)'))
    md.append("")
    
    # Answers
    if thread.get('answers'):
        md.append("## Answers")
        md.append("")
        for ans in thread['answers']:
            if 'user' in ans and ans['user']:
                author = ans['user']['name']
                role = '[STAFF]' if is_staff(ans['user'].get('role')) else '[STUDENT]'
            else:
                author = '(Unknown)'
                role = ''
            md.append(f"### {author} {role}")
            md.append(f"*Posted: {ans['created_at']}*")
            md.append("")
            md.append(ans.get('document', '(Content unavailable)'))
            md.append("")
    
    # Comments
    if thread.get('comments'):
        md.append("## Comments")
        md.append("")
        for comment in thread['comments']:
            if 'user' in comment and comment['user']:
                author = comment['user']['name']
                role = '[STAFF]' if is_staff(comment['user'].get('role')) else '[STUDENT]'
            else:
                author = '(Unknown)'
                role = ''
            md.append(f"- **{author} {role}:** {comment.get('content', '(Content unavailable)')}")
        md.append("")
    
    return "\n".join(md)

def main():
    parser = argparse.ArgumentParser(
        description='Fetch EdStem threads for any course',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 fetch-edstem.py 92041
  python3 fetch-edstem.py 92041 ./ml-course
  python3 fetch-edstem.py 92041 --course-name "Machine Learning"
  python3 fetch-edstem.py 92041 ./ml-course --course-name "Machine Learning"
        """
    )
    
    parser.add_argument('course_id', type=int, help='EdStem course ID')
    parser.add_argument('output_dir', nargs='?', default=None,
                       help='Output directory for threads (default: ./edstem-<course_id>)')
    parser.add_argument('--course-name', type=str, default=None,
                       help='Course name for display purposes')
    parser.add_argument('--limit', type=int, default=10,
                       help='Number of threads to fetch (default: 10)')
    
    args = parser.parse_args()
    
    course_id = args.course_id
    
    # Determine output directory
    if args.output_dir:
        edstem_dir = Path(args.output_dir)
    else:
        edstem_dir = Path(f"./edstem-{course_id}")
    
    edstem_dir.mkdir(parents=True, exist_ok=True)
    
    # Fetch course info if course name not provided
    course_name = args.course_name
    if not course_name:
        try:
            course_info = fetch_course_info(course_id)
            course_name = course_info.get('name', f'Course {course_id}')
        except Exception as e:
            print(f"Warning: Could not fetch course info: {e}")
            course_name = f"Course {course_id}"
    
    print(f"Fetching threads for {course_name} (ID: {course_id})...")
    
    # Fetch threads
    threads = fetch_threads(course_id, limit=max(args.limit, 50))
    
    # Save threads list
    with open(edstem_dir / "threads.json", "w") as f:
        json.dump(threads, f, indent=2)
    
    print(f"Found {len(threads)} threads. Fetching details for {args.limit} most recent...")
    
    # Fetch and save each thread
    for thread in threads[:args.limit]:
        thread_id = thread['id']
        thread_num = thread['number']
        
        print(f"  Thread #{thread_num}: {thread['title']}")
        
        detail = fetch_thread_detail(thread_id)
        md_content = format_thread_markdown(detail)
        
        with open(edstem_dir / f"thread-{thread_num:03d}.md", "w") as f:
            f.write(md_content)
    
    print(f"✅ Done! Threads saved to {edstem_dir.resolve()}/")

if __name__ == "__main__":
    main()
```

### scripts/fetch-edstem.sh

```shell
#!/bin/bash
# Fetch EdStem threads for any course
# Usage: ./fetch-edstem.sh <course_id> [output_dir]
#
# Examples:
#   ./fetch-edstem.sh 92041
#   ./fetch-edstem.sh 92041 ./ml-course

if [ $# -lt 1 ]; then
    echo "Usage: $0 <course_id> [output_dir]"
    echo ""
    echo "Examples:"
    echo "  $0 92041"
    echo "  $0 92041 ./ml-course"
    exit 1
fi

COURSE_ID=$1
OUTPUT_DIR=${2:-"./edstem-${COURSE_ID}"}
ED_TOKEN="dptT0u.adkdSAKHoFQpttiLLmuxaJRqxekDmNMIxaYZgLUn"

mkdir -p "$OUTPUT_DIR"

echo "Fetching threads for course $COURSE_ID..."

# Fetch threads
curl -s -H "Authorization: Bearer $ED_TOKEN" \
  "https://us.edstem.org/api/courses/$COURSE_ID/threads?limit=20&sort=new" \
  > "$OUTPUT_DIR/threads.json"

# Extract thread IDs and fetch details
jq -r '.threads[] | "\(.id)|\(.number)|\(.title)"' "$OUTPUT_DIR/threads.json" | while IFS='|' read -r thread_id thread_num title; do
  echo "  Thread #$thread_num: $title"
  
  # Fetch full thread
  curl -s -H "Authorization: Bearer $ED_TOKEN" \
    "https://us.edstem.org/api/threads/$thread_id" \
    > "$OUTPUT_DIR/thread-$thread_num-raw.json"
done

echo "✅ Done! Threads saved to $OUTPUT_DIR/"
echo "Note: For formatted markdown with staff differentiation, use fetch-edstem.py instead"
```

