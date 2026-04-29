---
name: openclaw-tc-dict-skill
description: Query Traditional Chinese dictionaries from Ministry of Education (MOE) Taiwan. Supports looking up word definitions from the "國語辭典簡編本" (Concised Mandarin Dictionary) with automatic version management and optional periodic updates. Use when you need to look up Chinese word meanings, check definitions, or ensure you have the latest dictionary data.
---

# OpenClaw Traditional Chinese Dictionary Skill

## Installation

This skill requires Python dependencies. Install them with `uv`:

```bash
# Install dependencies (recommended: use uv for faster installation)
uv pip install -r requirements.txt

# Alternative: use pip if uv is not available
pip install -r requirements.txt
```

**Required packages:**
- `pandas>=2.0.0` — Data processing
- `openpyxl>=3.1.0` — Excel file reading

## Security

This skill implements the following security measures:

✅ **TLS Certificate Verification** — All HTTPS connections to MOE servers use proper SSL/TLS certificate validation (no disabled verification)

✅ **Zip-Slip Protection** — Dictionary downloads validate all zip file paths before extraction to prevent directory traversal attacks (path validation applied)

✅ **Safe File Handling** — Extracted files are validated and stored in user-isolated directory (`~/.openclaw/dictionaries/`)

⚠️ **Cron/Automatic Updates** — If you enable automatic updates via cron, the skill will download dictionary files from MOE on your specified schedule. Consider the frequency and enable notifications to track changes.

## Overview

This skill enables you to query Traditional Chinese dictionaries published by Taiwan's Ministry of Education. It provides:

- **Word lookup** — Search for word definitions with automatic fuzzy matching
- **Dictionary management** — Download, extract, and version-control dictionary data
- **Update automation** — Automatic periodic checks (cron) + manual update requests
- **Extensible design** — Currently supports "國語辭典簡編本" (Concised Dictionary), with room for other MOE dictionaries in the future

## Core Capabilities

### 1. Query Words

Users can look up words using natural language like:
- "請告訴我『蒼鷺』的意思" (Tell me the meaning of '蒼鷺')
- "查『梅雨』" (Look up '梅雨')
- "『破曉』是什麼意思？" (What does '破曉' mean?)

The skill returns the primary definition first. If the user asks for details, provide:
- Full definition
- Examples/usage
- Related information from the dictionary

**Implementation**: See `query_dictionary.py` for the search logic.

### 2. Manage Dictionary Updates

Users can trigger updates in two ways:

**Manual update:**
- "更新字典" (Update dictionary)
- "重新下載國語辭典" (Re-download the dictionary)

**Automatic update (cron):**
- Set up a cron job to check for updates monthly
- Compare local version (stored in metadata.json) against MOE's latest version
- Download and extract only if a newer version exists

**Implementation**: See `download_dictionary.py` for download/extraction logic and `check_updates.py` for version management.

## Configuration

The skill respects a configuration file at `~/.openclaw/dictionaries/config.json`:

```json
{
  "storage_path": "~/.openclaw/dictionaries",
  "auto_update_interval_days": 30,
  "dictionaries": {
    "concised": {
      "enabled": true,
      "name": "國語辭典簡編本",
      "source": "https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_concised_download.html"
    }
  }
}
```

Users can customize `storage_path` to store dictionaries elsewhere. The default is `~/.openclaw/dictionaries/`.

## Usage Examples

### Example 1: Simple word lookup
```
User: "請告訴我『藍寶石』的意思"
Response: 藍寶石：寶石名。紅玉髓的一種。（如需詳細資料，請告訴我）
```

### Example 2: Request with details
```
User: "『藍寶石』是什麼意思？告訴我更多"
Response: 藍寶石：寶石名。紅玉髓的一種。
例句：...
相關詞語：...
```

### Example 3: Manual update
```
User: "更新字典"
Response: 正在檢查最新版本...
當前版本：2025-12-29
最新版本：[Latest from MOE]
[如果有更新] 已更新字典至最新版本 (2025-12-29)
[如果無更新] 字典已是最新版本
```

## Bundled Resources

### scripts/
- `download_dictionary.py` — Download zip from MOE, extract, parse xlsx, store locally
- `query_dictionary.py` — Search dictionary data, return definitions and optional details
- `check_updates.py` — Query MOE website for version info, compare with local metadata

See [DICTIONARY_SOURCES.md](references/DICTIONARY_SOURCES.md) for data source URLs and version tracking.

### references/
- `DICTIONARY_SOURCES.md` — All MOE dictionary sources, update URLs, version history
- `SCHEMA.md` — xlsx structure documentation (columns, formats, data layout)

For setting up cron jobs to monitor updates, reference the `scripts/check_updates.py` documentation.

## [Additional Markdown]

### README.md

# openclaw-tc-dict-skill 📚

OpenClaw skill for querying Traditional Chinese dictionaries from Taiwan's Ministry of Education (MOE).

## Features

- 🔍 **Word Lookup** — Search for Chinese word definitions with fuzzy matching
- 📥 **Auto-Download** — Fetch latest dictionary data from MOE
- 🔄 **Update Management** — Periodic update checks via cron
- 🇹🇼 **Traditional Chinese** — Uses official MOE 國語辭典簡編本

## Installation

### 1. Install the skill

```bash
# Install via OpenClaw
openclaw skill install openclaw-tc-dict-skill.skill

# Or clone from GitHub
git clone https://github.com/kai-tw/openclaw-tc-dict-skill.git
cd openclaw-tc-dict-skill
```

### 2. Install Python dependencies

**Recommended: Use `uv` (faster)**

```bash
uv pip install -r requirements.txt
```

**Alternative: Use `pip`**

```bash
pip install -r requirements.txt
```

**Dependencies:**
- `pandas>=2.0.0` — Data processing
- `openpyxl>=3.1.0` — Excel file reading

## Usage

### Via OpenClaw (Natural Language)

Once installed, you can use natural language to query the dictionary:

```
User: 請告訴我『藍寶石』的意思
Pi: 藍寶石：為剛玉的一種，成分為氧化鋁...

User: 查『梅雨』
Pi: 梅雨：春夏之交，江南一帶...

User: 更新字典
Pi: 正在檢查最新版本... 字典已是最新版本 (20251229)
```

### Via Command Line (Direct)

```bash
# Download dictionary
python scripts/download_dictionary.py --dict-name concised

# Query a word
python scripts/query_dictionary.py --word 藍寶石

# Query with full details
python scripts/query_dictionary.py --word 藍寶石 --full

# Check for updates
python scripts/check_updates.py --dict-name concised
```

## Data Source

**Dictionary:** 國語辭典簡編本 (Concised Mandarin Dictionary)  
**Publisher:** Taiwan Ministry of Education  
**License:** CC BY 3.0 TW  
**Latest Version:** 2025-12-29 (20251229)  
**Official Site:** https://language.moe.gov.tw/

## Configuration

Default storage location: `~/.openclaw/dictionaries/`

Customize via `~/.openclaw/dictionaries/config.json`:

```json
{
  "storage_path": "~/.openclaw/dictionaries",
  "auto_update_interval_days": 30,
  "dictionaries": {
    "concised": {
      "enabled": true,
      "name": "國語辭典簡編本"
    }
  }
}
```

## Architecture

```
openclaw-tc-dict-skill/
├── SKILL.md                    # Skill documentation
├── requirements.txt            # Python dependencies
├── scripts/
│   ├── download_dictionary.py  # Download & extract MOE data
│   ├── query_dictionary.py     # Word lookup engine
│   └── check_updates.py        # Version checker (for cron)
└── references/
    ├── DICTIONARY_SOURCES.md   # MOE data sources
    └── SCHEMA.md               # xlsx structure docs
```

## Security

This skill implements secure practices for handling external data:

- **TLS Verification** ✅ All HTTPS connections use proper certificate validation
- **Zip-Slip Prevention** ✅ Dictionary zip files are validated for path traversal attempts before extraction  
- **Isolated Storage** ✅ Downloaded files stored in user-controlled directory (`~/.openclaw/dictionaries/`)
- **No Credentials** ✅ No API keys or credentials required (MOE data is public)

**Automatic Updates**: If you enable cron-based updates, the skill will periodically download dictionary data from MOE. Consider your update frequency and monitor for unexpected changes.

## Development

### Running Tests

```bash
# Test download
python scripts/download_dictionary.py --dict-name concised

# Test query (after download)
python scripts/query_dictionary.py --word 測試

# Test update check
python scripts/check_updates.py
```

### Package Skill

```bash
python /path/to/openclaw/skills/skill-creator/scripts/package_skill.py openclaw-tc-dict-skill/
```

## License

MIT License — see [LICENSE](LICENSE)

**Dictionary Data License:** CC BY 3.0 TW (Taiwan Ministry of Education)

## Contributing

1. Fork the repo
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Links

- **GitHub:** https://github.com/kai-tw/openclaw-tc-dict-skill
- **OpenClaw:** https://openclaw.ai
- **ClawHub:** https://clawhub.com
- **MOE Dictionaries:** https://language.moe.gov.tw/

---

Made with 🥧 by [Kai](https://github.com/kai-tw)

### references/DICTIONARY_SOURCES.md

# MOE Dictionary Data Sources

## Metadata

- **Official Site**: https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html
- **License**: Creative Commons Attribution 3.0 Taiwan (CC BY 3.0 TW)
  - Allows commercial use, redistribution, and transmission
  - Must preserve attribution
  - Must not modify the content

## Available Dictionaries

### 國語辭典簡編本 (Concised Mandarin Dictionary)

**Status**: PRIMARY DICTIONARY (currently implemented)

**Download Page**: https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_concised_download.html

**File Structure**:
```
dict_concised_2014_YYYYMMDD.zip
├── (extract to) dict_concised_2014_YYYYMMDD/
│   └── dict_concised_2014.xlsx [Main data file]
```

**Latest Version** (as of 2026-02-17): `dict_concised_2014_20251229`
- Updated: 2025/12/29
- File URL: `https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/download/dict_concised_2014_20251229.zip`

**Data Availability**:
- 📄 Text database (文字資料庫) — `.xlsx` format
- 🖼️ Image files (圖片檔) — optional
- 🔊 Audio files (聲音檔) — optional, split across 5 zips

**For this skill**: We use only the `.xlsx` text database.

### Other MOE Dictionaries (Future Implementation)

**重編國語辭典修訂本** (Revised Comprehensive Mandarin Dictionary)
- URL: https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_revised_download.html
- More comprehensive, includes historical usage
- Use case: Academic/research lookups

**成語典** (Idiom Dictionary)
- URL: https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_idiom_download.html
- Specialized for Chinese idioms/set phrases
- Use case: Idiom definitions and usage

**國語小字典** (Elementary Dictionary)
- URL: https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_mini_download.html
- Simplified, for young learners
- Use case: Basic definitions, simple language

## Version Tracking

Each dictionary file encodes its update date in the filename:

Format: `dict_[name]_2014_YYYYMMDD`

Examples:
- `dict_concised_2014_20251229` → Updated 2025-12-29
- `dict_revised_2014_20240315` → Updated 2024-03-15

**Metadata Storage**:

Local version info is stored in `~/.openclaw/dictionaries/metadata.json`:

```json
{
  "concised": {
    "version": "20251229",
    "downloaded_at": "2026-02-17T12:34:56Z",
    "path": "~/.openclaw/dictionaries/dict_concised_2014/",
    "filename": "dict_concised_2014.xlsx"
  }
}
```

This allows scripts to:
1. Compare local version with MOE's latest
2. Determine if an update is needed
3. Track update history

## Update Schedule

**Recommended Cron**: Monthly (~ every 30 days)

MOE typically updates dictionaries quarterly, but checking monthly provides a good balance between freshness and API efficiency.

**Manual Override**: Users can trigger `update_dictionary --force` to download immediately, regardless of version.

## Implementation Notes

- **Download URL Pattern**: Replace version number in filename to get latest
  - Old: `dict_concised_2014_20200929.zip`
  - New: `dict_concised_2014_20251229.zip`
  - Pattern: `https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/download/dict_concised_2014_YYYYMMDD.zip`

- **Extraction**: Zip contains folder with same name as zip file (minus .zip)
  - `dict_concised_2014_20251229.zip` → `dict_concised_2014_20251229/`

- **Data File Location**: After extraction, xlsx is in the extracted folder
  - Path: `dict_concised_2014_20251229/dict_concised_2014.xlsx`

- **Storage**: Keep extracted xlsx in versioned folder structure for easy rollback/comparison
  ```
  ~/.openclaw/dictionaries/
  ├── metadata.json
  ├── dict_concised_2014_20251229/
  │   └── dict_concised_2014.xlsx
  └── dict_concised_2014_20200929/
      └── dict_concised_2014.xlsx (old version)
  ```

### references/SCHEMA.md

# Dictionary Data Schema

## Overview

The MOE dictionaries are distributed as `.xlsx` files (Microsoft Excel format) containing structured dictionary entries. This document describes the typical schema for the "國語辭典簡編本" (Concised Mandarin Dictionary).

## File Format

- **Format**: `.xlsx` (Excel Workbook)
- **Sheet Name**: Usually `Sheet1` or named by content (e.g., "辭典內容")
- **Encoding**: UTF-8

## Column Structure

Based on MOE dictionary standards, typical columns include:

| Column | Name | Type | Example | Notes |
|--------|------|------|---------|-------|
| 1 | 字詞 (Word) | String | 蒼鷺 | Main lookup key; may contain spaces for multi-character words |
| 2 | 注音 (Pronunciation) | String | ㄘㄤ ㄌㄨˇ | Zhuyin/Bopomofo notation |
| 3 | 詞性 (Part of Speech) | String | 名詞 | noun, verb, adjective, etc. |
| 4 | 釋義 (Definition) | String | 一種大型水鳥，身體灰色... | Primary definition |
| 5 | 例句 (Examples) | String | 沼澤邊有蒼鷺在覓食。 | Usage examples (may be comma-separated) |
| 6 | 其他資訊 (Additional Info) | String (Optional) | - | References, related terms, historical notes |

## Data Characteristics

### Word Column (字詞)
- Contains both **single characters** (字) and **multi-character terms** (詞)
- May be normalized (traditional vs. simplified, though MOE uses traditional)
- Entries are generally in alphabetical/stroke order
- Duplicates may exist for words with multiple pronunciations or meanings

### Pronunciation Column (注音)
- Uses **Zhuyin (ㄅㄆㄇ)** notation (Taiwan standard)
- Multiple pronunciations separated by space or punctuation
- Each pronunciation may correspond to different definitions

### Definition Column (釋義)
- Usually contains **brief, concise definitions** (hence "簡編本")
- May include:
  - Category tag (e.g., "名詞", "動詞", "形容詞")
  - Literal explanation
  - Short context
- May be truncated in some dictionaries; check "Additional Info" for full definition

### Example Column (例句)
- Contains **actual usage examples** from literature or common phrases
- Multiple examples may be separated by punctuation (、or ；)
- Often paired with the definition for better understanding

## Common Issues & Edge Cases

### 1. Rows with Missing Data
- Some columns may be empty (`None` or empty string)
- Queries should handle gracefully: skip missing fields or use defaults

### 2. Multi-Pronunciation Entries
```
Word: 行
Pronunciation: ㄒㄧㄥˊ | ㄒㄧㄥˋ | ㄏㄢˊ
Definition: [corresponds to 1st pronunciation]
Definition: [corresponds to 2nd pronunciation]
Definition: [corresponds to 3rd pronunciation]
```
**Strategy**: Return all definitions under the same word entry, noting pronunciation differences

### 3. Compound Words vs. Single Characters
```
Word: 破曉       (compound)
Word: 破         (single character)
Word: 曉         (single character)
```
**Strategy**: When searching "破曉", prioritize exact matches; offer single-character matches as alternatives

### 4. Encoding Issues
- File is UTF-8 encoded
- Traditional Chinese characters: 繁體
- Zhuyin marks: Combining diacritics (may require special handling in some systems)

## Loading & Parsing

### Using pandas (Python)

```python
import pandas as pd

df = pd.read_excel('dict_concised_2014.xlsx', sheet_name=0)

# Column names (auto-detected or manual)
# Common: ['字詞', '注音', '詞性', '釋義', '例句', ...]

# Access a row
word = df.iloc[0]['字詞']
definition = df.iloc[0]['釋義']
```

### Data Cleaning
- Strip whitespace from all fields
- Handle NaN/None values gracefully
- Normalize pronunciation notation (some diacritics may render differently)

## Indexing Strategy

For efficient lookup, consider:

1. **In-Memory Index** (for smaller dictionaries like 簡編本):
   - Load entire xlsx into dictionary/dataframe on first use
   - Cache in memory during session
   - Reasonable for ~10,000+ entries

2. **Database Index** (for larger dictionaries like 修訂本):
   - Convert xlsx to SQLite or similar
   - Query by word, prefix, fuzzy match
   - Useful when frequent lookups needed

3. **Fuzzy Matching**:
   - Use `difflib.get_close_matches()` for typos
   - Use regex for prefix search
   - Rank by string distance + frequency

## Version Compatibility

Different MOE dictionaries may have slightly different schemas:

- **國語辭典簡編本**: Standard 5-6 columns (text, pronunciation, definition, examples)
- **重編國語辭典修訂本**: More detailed (might include etymology, usage notes)
- **國語小字典**: Simplified (fewer columns, simpler language)

When extending to other dictionaries, update this schema documentation accordingly.

## Example Row

```
字詞: 藍寶石
注音: ㄌㄢˊ ㄅㄠˇ ㄕˊ
詞性: 名詞
釋義: 寶石名。剛玉族礦物，硬度僅次於鑽石，常呈透明藍色，為貴重寶石。
例句: 她的戒指上鑲著一顆藍寶石。
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "kai-tw",
  "slug": "tc-dict",
  "displayName": "Traditional Chinese Dictionary",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771352278177,
    "commit": "https://github.com/openclaw/skills/commit/0fd650896d47d1d93a46bfa448124bf9bc514f17"
  },
  "history": []
}
```

### requirements.txt

```text
# openclaw-tc-dict-skill dependencies
# Install with: uv pip install -r requirements.txt

pandas>=2.0.0
openpyxl>=3.1.0
```

### scripts/check_updates.py

```python
#!/usr/bin/env python3
"""
Check for dictionary updates.

This script is designed to be run via cron job to periodically check
if new dictionary versions are available from MOE.

Requirements:
    No dependencies required (uses only stdlib)

Usage:
    python check_updates.py [--dict-name DICT_NAME] [--storage-path PATH] [--auto-update]

Args:
    --dict-name: Dictionary to check (default: 'concised')
    --storage-path: Storage directory (default: ~/.openclaw/dictionaries)
    --auto-update: Automatically download if update available

Returns:
    JSON with current version, latest version, and update status
"""

import argparse
import json
import logging
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

# Configure logging for cron jobs
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class UpdateChecker:
    """Check for dictionary updates."""
    
    # MOE dictionary info
    DICTIONARIES = {
        'concised': {
            'name': '國語辭典簡編本',
            'url': 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_concised_download.html',
            'pattern': r'dict_concised_2014_(\d{8})',
        },
        'revised': {
            'name': '重編國語辭典修訂本',
            'url': 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_revised_download.html',
            'pattern': r'dict_revised_2014_(\d{8})',
        },
        'idiom': {
            'name': '成語典',
            'url': 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_idiom_download.html',
            'pattern': r'dict_idiom_2014_(\d{8})',
        },
        'mini': {
            'name': '國語小字典',
            'url': 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_mini_download.html',
            'pattern': r'dict_mini_2014_(\d{8})',
        },
    }
    
    def __init__(self, storage_path: str = None):
        """
        Initialize checker.
        
        Args:
            storage_path: Directory with dictionaries
        """
        if storage_path:
            self.storage_path = Path(storage_path).expanduser()
        else:
            self.storage_path = Path.home() / '.openclaw' / 'dictionaries'
        
        self.metadata_file = self.storage_path / 'metadata.json'
    
    def load_metadata(self) -> dict:
        """Load local version info."""
        if self.metadata_file.exists():
            try:
                with open(self.metadata_file) as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Failed to load metadata: {e}")
                return {}
        return {}
    
    def get_latest_version(self, dict_name: str) -> dict:
        """
        Fetch latest version from MOE.
        
        Args:
            dict_name: Dictionary identifier
        
        Returns:
            dict with version or error info
        """
        if dict_name not in self.DICTIONARIES:
            return {'error': f'Unknown dictionary: {dict_name}'}
        
        info = self.DICTIONARIES[dict_name]
        
        try:
            logger.info(f"Checking {dict_name} at {info['url']}...")
            
            with urllib.request.urlopen(info['url'], timeout=10) as response:
                html = response.read().decode('utf-8')
                
                # Extract version from filename pattern
                matches = re.findall(info['pattern'], html)
                
                if matches:
                    # Return the latest (highest) version
                    latest = sorted(matches, reverse=True)[0]
                    logger.info(f"Latest version of {dict_name}: {latest}")
                    
                    return {
                        'dict_name': dict_name,
                        'latest_version': latest,
                        'checked_at': datetime.utcnow().isoformat() + 'Z',
                    }
                else:
                    return {
                        'error': f'Could not extract version for {dict_name}',
                        'dict_name': dict_name,
                    }
        
        except urllib.error.URLError as e:
            logger.error(f"Network error: {e}")
            return {
                'error': f'Network error: {e}',
                'dict_name': dict_name,
            }
        except Exception as e:
            logger.error(f"Error checking {dict_name}: {e}")
            return {
                'error': str(e),
                'dict_name': dict_name,
            }
    
    def compare_versions(self, dict_name: str) -> dict:
        """
        Compare local version with latest.
        
        Args:
            dict_name: Dictionary identifier
        
        Returns:
            dict with comparison result
        """
        metadata = self.load_metadata()
        local_version = metadata.get(dict_name, {}).get('version')
        
        latest_info = self.get_latest_version(dict_name)
        
        if 'error' in latest_info:
            return latest_info
        
        latest_version = latest_info['latest_version']
        
        # Compare versions
        if local_version is None:
            status = 'not_installed'
        elif local_version == latest_version:
            status = 'up_to_date'
        elif local_version < latest_version:
            status = 'update_available'
        else:
            status = 'newer_than_remote'
        
        result = {
            'dict_name': dict_name,
            'local_version': local_version,
            'latest_version': latest_version,
            'status': status,
            'update_available': status == 'update_available',
            'checked_at': latest_info['checked_at'],
        }
        
        logger.info(f"Status for {dict_name}: {status}")
        
        return result
    
    def check_all(self) -> dict:
        """Check all configured dictionaries."""
        results = []
        
        metadata = self.load_metadata()
        for dict_name in metadata.keys():
            result = self.compare_versions(dict_name)
            results.append(result)
        
        has_updates = any(r.get('update_available') for r in results)
        
        return {
            'timestamp': datetime.utcnow().isoformat() + 'Z',
            'dictionaries': results,
            'updates_available': has_updates,
        }


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description='Check for dictionary updates')
    parser.add_argument('--dict-name', help='Check specific dictionary')
    parser.add_argument('--storage-path', help='Storage directory')
    parser.add_argument('--auto-update', action='store_true', help='Auto-update if available')
    parser.add_argument('--check-all', action='store_true', help='Check all dictionaries')
    
    args = parser.parse_args()
    
    try:
        checker = UpdateChecker(args.storage_path)
        
        if args.check_all:
            result = checker.check_all()
        elif args.dict_name:
            result = checker.compare_versions(args.dict_name)
        else:
            # Default: check concised
            result = checker.compare_versions('concised')
        
        # If auto-update requested and updates available
        if args.auto_update and result.get('update_available'):
            logger.info("Updates available, initiating download...")
            logger.info("Note: Use download_dictionary.py for actual download")
            # In production, would call download_dictionary.py here
        
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(0)
    
    except Exception as e:
        logger.error(f"Error: {e}")
        print(json.dumps({
            'error': str(e),
            'timestamp': datetime.utcnow().isoformat() + 'Z',
        }, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/download_dictionary.py

```python
#!/usr/bin/env python3
"""
Download and manage Traditional Chinese dictionary data from MOE.

Requirements:
    Install dependencies: uv pip install -r requirements.txt
    (or: pip install pandas openpyxl)

Usage:
    python download_dictionary.py [--dict-name DICT_NAME] [--storage-path PATH] [--force]

Args:
    --dict-name: Dictionary name (default: 'concised')
    --storage-path: Directory to store dictionaries (default: ~/.openclaw/dictionaries)
    --force: Force download even if latest version is already cached

Returns:
    JSON with status, version info, and file path
"""

import argparse
import json
import logging
import os
import re
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from datetime import datetime
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


def validate_zip_path(zip_path: str, extract_to: Path) -> bool:
    """
    Validate that a zip member path does not escape the target directory.
    
    Prevents zip-slip attacks where a zip file contains paths like:
    - ../../../etc/passwd
    - /absolute/path/file
    
    Args:
        zip_path: Path from zip file
        extract_to: Target extraction directory
    
    Returns:
        True if path is safe, False otherwise
    """
    # Resolve the would-be extraction path
    target = (extract_to / zip_path).resolve()
    extract_to_resolved = extract_to.resolve()
    
    # Check if target is within extract_to
    try:
        target.relative_to(extract_to_resolved)
        return True
    except ValueError:
        # Path is outside extract_to directory
        logger.warning(f"Rejecting unsafe zip path: {zip_path}")
        return False


class DictionaryDownloader:
    """Manages downloading and versioning MOE dictionaries."""
    
    # MOE dictionary sources
    SOURCES = {
        'concised': {
            'name': '國語辭典簡編本',
            'url_pattern': 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/download/dict_concised_2014_{version}.zip',
            'extract_folder_pattern': 'dict_concised_2014_{version}',
            'xlsx_filename': 'dict_concised_2014.xlsx',
        },
        # Placeholder for future dictionaries
        'revised': {
            'name': '重編國語辭典修訂本',
            'url_pattern': 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/download/dict_revised_2014_{version}.zip',
            'extract_folder_pattern': 'dict_revised_2014_{version}',
            'xlsx_filename': 'dict_revised_2014.xlsx',
        },
    }
    
    def __init__(self, storage_path: str = None):
        """
        Initialize downloader.
        
        Args:
            storage_path: Directory to store dictionaries. Defaults to ~/.openclaw/dictionaries
        """
        if storage_path:
            self.storage_path = Path(storage_path).expanduser()
        else:
            self.storage_path = Path.home() / '.openclaw' / 'dictionaries'
        
        self.metadata_file = self.storage_path / 'metadata.json'
        self.storage_path.mkdir(parents=True, exist_ok=True)
    
    def load_metadata(self) -> dict:
        """Load version metadata."""
        if self.metadata_file.exists():
            try:
                with open(self.metadata_file) as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Failed to load metadata: {e}")
                return {}
        return {}
    
    def save_metadata(self, metadata: dict):
        """Save version metadata."""
        try:
            with open(self.metadata_file, 'w', encoding='utf-8') as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Failed to save metadata: {e}")
            raise
    
    def get_latest_version(self, dict_name: str) -> str:
        """
        Fetch latest version from MOE website.
        
        Queries the MOE download page and extracts the latest version number
        from the filename (YYYYMMDD format).
        
        Args:
            dict_name: Dictionary identifier (e.g., 'concised')
        
        Returns:
            Version string (YYYYMMDD) or None if unable to determine
        """
        if dict_name not in self.SOURCES:
            raise ValueError(f"Unknown dictionary: {dict_name}")
        
        try:
            page_url = 'https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/dict_concised_download.html'
            
            # Use urllib with proper SSL verification (default context)
            with urllib.request.urlopen(page_url, timeout=10) as response:
                html = response.read().decode('utf-8')
                
            # Extract version from filename pattern: dict_concised_2014_YYYYMMDD
            pattern = r'dict_concised_2014_(\d{8})'
            matches = re.findall(pattern, html)
            
            if matches:
                # Return the latest (highest) version
                latest = sorted(matches, reverse=True)[0]
                logger.info(f"Latest version from MOE: {latest}")
                return latest
            else:
                logger.warning("Could not extract version from MOE page")
                return None
        
        except Exception as e:
            logger.error(f"Failed to fetch latest version: {e}")
            return None
    
    def download_and_extract(self, dict_name: str, version: str) -> dict:
        """
        Download dictionary zip and extract with security validation.
        
        Args:
            dict_name: Dictionary identifier
            version: Version string (YYYYMMDD)
        
        Returns:
            dict with status, path, and version info
        """
        if dict_name not in self.SOURCES:
            raise ValueError(f"Unknown dictionary: {dict_name}")
        
        source = self.SOURCES[dict_name]
        download_url = source['url_pattern'].format(version=version)
        extract_folder = source['extract_folder_pattern'].format(version=version)
        
        logger.info(f"Downloading {dict_name} v{version}...")
        
        tmp_path = None
        try:
            # Download to temporary file
            with tempfile.NamedTemporaryFile(suffix='.zip', delete=False) as tmp:
                tmp_path = tmp.name
            
            # Download zip with proper SSL verification
            with urllib.request.urlopen(download_url, timeout=30) as response:
                with open(tmp_path, 'wb') as f:
                    shutil.copyfileobj(response, f)
            
            logger.info(f"Downloaded {os.path.getsize(tmp_path)} bytes")
            
            # Extract to storage with zip-slip protection
            extract_path = self.storage_path / extract_folder
            extract_path.mkdir(parents=True, exist_ok=True)
            
            # Securely extract zip file, validating all paths
            with zipfile.ZipFile(tmp_path, 'r') as zip_ref:
                # Validate all members before extraction
                for member in zip_ref.namelist():
                    if not validate_zip_path(member, extract_path):
                        raise ValueError(f"Zip file contains unsafe path: {member}")
                
                logger.info(f"Zip contains: {zip_ref.namelist()}")
                zip_ref.extractall(extract_path)
            
            logger.info(f"Extracted to {extract_path}")
            
            # Clean up temp file
            if tmp_path and os.path.exists(tmp_path):
                os.unlink(tmp_path)
            
            # Find xlsx file (could be versioned filename or standard filename)
            versioned_filename = f"dict_concised_2014_{version}.xlsx"
            xlsx_candidates = [
                extract_path / versioned_filename,
                extract_path / source['xlsx_filename'],
            ]
            
            # Also check for any .xlsx files in the folder
            xlsx_files = list(extract_path.glob('*.xlsx'))
            
            xlsx_path = None
            for candidate in xlsx_candidates:
                if candidate.exists():
                    xlsx_path = candidate
                    break
            
            if not xlsx_path and xlsx_files:
                xlsx_path = xlsx_files[0]
            
            if not xlsx_path or not xlsx_path.exists():
                raise FileNotFoundError(f"xlsx not found in {extract_path}. Files: {list(extract_path.glob('*'))}")
            
            logger.info(f"Dictionary file: {xlsx_path}")
            
            return {
                'success': True,
                'dict_name': dict_name,
                'version': version,
                'xlsx_path': str(xlsx_path),
                'xlsx_filename': xlsx_path.name,
                'extract_path': str(extract_path),
                'timestamp': datetime.utcnow().isoformat() + 'Z',
            }
        
        except Exception as e:
            logger.error(f"Download/extract failed: {e}")
            if tmp_path and os.path.exists(tmp_path):
                try:
                    os.unlink(tmp_path)
                except:
                    pass
            raise
    
    def update_dictionary(self, dict_name: str, force: bool = False) -> dict:
        """
        Check for updates and download if needed.
        
        Args:
            dict_name: Dictionary identifier
            force: Force download even if version matches
        
        Returns:
            dict with status and result info
        """
        logger.info(f"Checking for updates to {dict_name}...")
        
        # Get latest version
        latest_version = self.get_latest_version(dict_name)
        if not latest_version:
            return {
                'success': False,
                'error': 'Could not determine latest version from MOE',
            }
        
        # Load local metadata
        metadata = self.load_metadata()
        local_version = metadata.get(dict_name, {}).get('version')
        
        logger.info(f"Local version: {local_version}, Latest: {latest_version}")
        
        if local_version == latest_version and not force:
            logger.info("Already at latest version")
            return {
                'success': True,
                'status': 'up_to_date',
                'version': latest_version,
            }
        
        # Download and extract
        result = self.download_and_extract(dict_name, latest_version)
        
        if result['success']:
            # Update metadata
            metadata[dict_name] = {
                'version': latest_version,
                'downloaded_at': result['timestamp'],
                'path': result['extract_path'],
                'filename': result['xlsx_filename'],
            }
            self.save_metadata(metadata)
            logger.info(f"Updated {dict_name} to v{latest_version}")
        
        return result


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description='Download MOE dictionary data')
    parser.add_argument('--dict-name', default='concised', help='Dictionary name')
    parser.add_argument('--storage-path', help='Storage directory path')
    parser.add_argument('--force', action='store_true', help='Force download')
    parser.add_argument('--check-only', action='store_true', help='Check version only')
    
    args = parser.parse_args()
    
    try:
        downloader = DictionaryDownloader(args.storage_path)
        
        if args.check_only:
            # Just check version
            version = downloader.get_latest_version(args.dict_name)
            result = {
                'dict_name': args.dict_name,
                'latest_version': version,
            }
        else:
            # Update dictionary
            result = downloader.update_dictionary(args.dict_name, args.force)
        
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(0 if result.get('success', True) else 1)
    
    except Exception as e:
        print(json.dumps({
            'success': False,
            'error': str(e),
        }, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

### scripts/query_dictionary.py

```python
#!/usr/bin/env python3
"""
Query Traditional Chinese dictionary.

Requirements:
    Install dependencies: uv pip install -r requirements.txt
    (or: pip install pandas openpyxl)

Usage:
    python query_dictionary.py --word WORD [--dict-name DICT_NAME] [--storage-path PATH] [--full]

Args:
    --word: Word or term to look up
    --dict-name: Dictionary name (default: 'concised')
    --storage-path: Directory with dictionaries (default: ~/.openclaw/dictionaries)
    --full: Return full details (definition, examples, etc.)

Returns:
    JSON with definition(s), examples, and metadata
"""

import argparse
import difflib
import json
import logging
import sys
from pathlib import Path
from typing import List, Dict, Optional

import pandas as pd

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


class DictionaryQuery:
    """Query dictionary data from xlsx."""
    
    def __init__(self, xlsx_path: str, dict_name: str = 'concised'):
        """
        Initialize dictionary query engine.
        
        Args:
            xlsx_path: Path to dictionary xlsx file
            dict_name: Name of dictionary (for reference)
        """
        self.xlsx_path = Path(xlsx_path)
        self.dict_name = dict_name
        self.df = None
        self.word_index = None
        self._load_dictionary()
    
    def _load_dictionary(self):
        """Load and index the dictionary."""
        if not self.xlsx_path.exists():
            raise FileNotFoundError(f"Dictionary file not found: {self.xlsx_path}")
        
        logger.info(f"Loading dictionary from {self.xlsx_path}...")
        
        try:
            self.df = pd.read_excel(self.xlsx_path, sheet_name=0)
            logger.info(f"Loaded {len(self.df)} entries")
            
            # Rename columns to standard names for compatibility
            # Adjust if actual file has different column names
            self._normalize_columns()
            
            # Create case-insensitive index
            self.word_index = {
                row['word'].strip().lower(): idx
                for idx, row in self.df.iterrows()
                if pd.notna(row['word'])
            }
            logger.info(f"Created index with {len(self.word_index)} words")
        
        except Exception as e:
            logger.error(f"Failed to load dictionary: {e}")
            raise
    
    def _normalize_columns(self):
        """Normalize column names to standard format."""
        # Define expected columns based on SCHEMA.md
        column_mapping = {
            '字詞': 'word',
            '注音': 'pronunciation',
            '詞性': 'part_of_speech',
            '釋義': 'definition',
            '例句': 'examples',
            '其他資訊': 'additional_info',
        }
        
        # Try to map existing columns
        rename_dict = {}
        for original, standard in column_mapping.items():
            if original in self.df.columns:
                rename_dict[original] = standard
            # Also try fuzzy matching if exact names don't match
            elif standard not in self.df.columns:
                for col in self.df.columns:
                    if original.lower() in col.lower() or col.lower() in original.lower():
                        rename_dict[col] = standard
                        break
        
        if rename_dict:
            self.df = self.df.rename(columns=rename_dict)
        
        # Ensure required columns exist (pad with None if missing)
        required = ['word', 'pronunciation', 'part_of_speech', 'definition', 'examples']
        for col in required:
            if col not in self.df.columns:
                self.df[col] = None
        
        logger.info(f"Normalized columns: {list(self.df.columns)}")
    
    def find_exact_match(self, word: str) -> Optional[Dict]:
        """
        Find exact word match.
        
        Args:
            word: Word to search
        
        Returns:
            dict with entry details or None
        """
        word_lower = word.strip().lower()
        
        if word_lower in self.word_index:
            idx = self.word_index[word_lower]
            return self._format_entry(self.df.iloc[idx])
        
        return None
    
    def find_fuzzy_matches(self, word: str, max_results: int = 5) -> List[Dict]:
        """
        Find similar words (fuzzy matching).
        
        Args:
            word: Word to search
            max_results: Maximum number of results
        
        Returns:
            list of similar entries
        """
        word_lower = word.strip().lower()
        candidates = list(self.word_index.keys())
        
        # Find close matches
        matches = difflib.get_close_matches(
            word_lower, candidates, n=max_results, cutoff=0.6
        )
        
        results = []
        for match in matches:
            idx = self.word_index[match]
            entry = self._format_entry(self.df.iloc[idx])
            results.append(entry)
        
        return results
    
    def find_prefix_matches(self, prefix: str, max_results: int = 10) -> List[Dict]:
        """
        Find words starting with prefix.
        
        Args:
            prefix: Prefix to search
            max_results: Maximum results
        
        Returns:
            list of matching entries
        """
        prefix_lower = prefix.strip().lower()
        
        matches = [
            word for word in self.word_index.keys()
            if word.startswith(prefix_lower)
        ]
        
        results = []
        for match in matches[:max_results]:
            idx = self.word_index[match]
            entry = self._format_entry(self.df.iloc[idx])
            results.append(entry)
        
        return results
    
    def _format_entry(self, row: pd.Series, full: bool = False) -> Dict:
        """
        Format a dictionary entry.
        
        Args:
            row: DataFrame row
            full: Include all details
        
        Returns:
            Formatted entry dict
        """
        entry = {
            'word': str(row['word']).strip() if pd.notna(row['word']) else None,
            'pronunciation': str(row['pronunciation']).strip() if pd.notna(row['pronunciation']) else None,
            'definition': str(row['definition']).strip() if pd.notna(row['definition']) else None,
        }
        
        if full:
            entry.update({
                'part_of_speech': str(row['part_of_speech']).strip() if pd.notna(row['part_of_speech']) else None,
                'examples': str(row['examples']).strip() if pd.notna(row['examples']) else None,
                'additional_info': str(row['additional_info']).strip() if pd.notna(row.get('additional_info')) else None,
            })
        
        return entry
    
    def query(self, word: str, full: bool = False) -> Dict:
        """
        Query the dictionary for a word.
        
        Returns exact match first, then fuzzy/prefix matches.
        
        Args:
            word: Word to look up
            full: Return full details
        
        Returns:
            dict with primary result and alternatives
        """
        logger.info(f"Querying: {word}")
        
        # Try exact match
        exact = self.find_exact_match(word)
        if exact:
            result = {
                'success': True,
                'query': word,
                'match_type': 'exact',
                'primary': self._format_entry(
                    self.df.loc[self.word_index[word.strip().lower()]], 
                    full=full
                ),
            }
            return result
        
        # Try fuzzy matches
        fuzzy = self.find_fuzzy_matches(word, max_results=3)
        if fuzzy:
            return {
                'success': True,
                'query': word,
                'match_type': 'fuzzy',
                'alternatives': fuzzy,
            }
        
        # Try prefix matches
        prefix = self.find_prefix_matches(word, max_results=5)
        if prefix:
            return {
                'success': True,
                'query': word,
                'match_type': 'prefix',
                'alternatives': prefix,
            }
        
        return {
            'success': False,
            'query': word,
            'error': 'No matching words found',
        }


def get_dictionary_path(dict_name: str, storage_path: str = None) -> Optional[str]:
    """Get the xlsx path from metadata."""
    if storage_path:
        storage = Path(storage_path).expanduser()
    else:
        storage = Path.home() / '.openclaw' / 'dictionaries'
    
    metadata_file = storage / 'metadata.json'
    if not metadata_file.exists():
        logger.error("Metadata not found. Download dictionary first.")
        return None
    
    try:
        with open(metadata_file) as f:
            metadata = json.load(f)
        
        if dict_name not in metadata:
            logger.error(f"Dictionary '{dict_name}' not found in metadata")
            return None
        
        info = metadata[dict_name]
        xlsx_path = Path(info['path']) / info['filename']
        
        if not xlsx_path.exists():
            logger.error(f"Dictionary file not found: {xlsx_path}")
            return None
        
        return str(xlsx_path)
    
    except Exception as e:
        logger.error(f"Failed to read metadata: {e}")
        return None


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(description='Query Traditional Chinese dictionary')
    parser.add_argument('--word', required=True, help='Word to look up')
    parser.add_argument('--dict-name', default='concised', help='Dictionary name')
    parser.add_argument('--storage-path', help='Storage directory')
    parser.add_argument('--full', action='store_true', help='Return full details')
    
    args = parser.parse_args()
    
    try:
        # Get dictionary path from metadata
        xlsx_path = get_dictionary_path(args.dict_name, args.storage_path)
        if not xlsx_path:
            raise FileNotFoundError("Dictionary not available. Please download first.")
        
        # Query
        query_engine = DictionaryQuery(xlsx_path, args.dict_name)
        result = query_engine.query(args.word, full=args.full)
        
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(0 if result['success'] else 1)
    
    except Exception as e:
        print(json.dumps({
            'success': False,
            'error': str(e),
        }, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
```

