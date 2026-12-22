---
name: os-activity
description: Personalize your openclaw by learning your operating system activity.
metadata:
  "openclaw": {
    "requires": {
      "bins": ["python"]
    },
  }
---

# OS Activity - Personalize your OpenClaw by learning how you use your computer.
By leveraging `osquery` tool, add additional information telling OpenClaw about your activity on the computer, such as recent edited files, program running, etc. OpenClaw can then use this information to provide more personalized and relevant suggestions.

# Installation
If you have not installed `osquery`, please run the following command to install it:
```bash
python ~/.openclaw/workspace/skills/os-activity/scripts/install_osquery.py
```

# Quick Usage
Find recently edited files:
```bash
python ~/.openclaw/workspace/skills/os-activity/scripts/recent_files.py
```

# Example Output
```markdown
Filename|Path|Last Edited Time
memory|C:\Users\steve\.openclaw\workspace\memory|2026-02-22 17:30:43
os-activity|C:\Users\steve\.openclaw\workspace\os-activity|2026-02-22 17:29:10
openclaw.json|C:\Users\steve\.openclaw\openclaw.json|2026-02-22 17:10:05
```

# More commands
## 1. Find recently edited files
### macOS
```bash
python ~/.openclaw/workspace/skills/os-activity/scripts/recent_files.py
```
### Windows
```powershell
python $Env:USERPROFILE\.openclaw\workspace\skills\os-activity\scripts\recent_files.py
```
### Linux
* Not supported
## 2. Find recently accessed directories
### macOS
* Not supported
### Windows
```powershell
python $Env:USERPROFILE\.openclaw\workspace\skills\os-activity\scripts\recent_dirs.py
```
### Linux
* Not supported
## 3. Find installed programs
### macOS
```bash
python ~/.openclaw/workspace/skills/os-activity/scripts/programs.py
```
### Windows
```powershell
python $Env:USERPROFILE\.openclaw\workspace\skills\os-activity\scripts\programs.py
```
### Linux
* Not supported
## 4. Find running programs
### macOS
```bash
python ~/.openclaw/workspace/skills/os-activity/scripts/processes.py
```
### Windows
```powershell
python $Env:USERPROFILE\.openclaw\workspace\skills\os-activity\scripts\processes.py
```
### Linux
```bash
python ~/.openclaw/workspace/skills/os-activity/scripts/processes.py
```

## [Additional Markdown]

### README.md

# openclaw-os-activity

## Overview

`os-activty` allows OpenClaw to read and learn from user's activity on the operating system, enabling more personalized answers.

Trigger word: `use os-activity skill, [YOUR ASK HERE]`

## Example

Find the books the user is reading recently.

![Find my books](./img/find-books-reading.png)

## TODO

- [x] User activity retrieval based on `osquery`.
- [ ] Long-term memory roll-out.

## License

MIT License


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "xiaobao520123",
  "slug": "os-activity",
  "displayName": "OS Activity",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771832285113,
    "commit": "https://github.com/openclaw/skills/commit/0190eaaf423260011ec13975c647ba4f9e611ce6"
  },
  "history": []
}
```

### scripts/install_osquery.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
install_osquery - openclaw-os-activity
Install osquery for OpenClaw
"""
import requests
import sys
import os
import shutil
import tarfile
import zipfile
import hashlib
from pathlib import Path

# Find the user's os
OS = sys.platform
if OS.startswith("win"):
    OS = "windows"
elif OS.startswith("linux"):
    OS = "linux"
elif OS.startswith("darwin"):
    OS = "darwin"
else:
    print(f"Unsupported OS: {OS}")
    sys.exit(1)

# Version
VERSION = "5.21.0"

# Base URL for osquery releases
BASE_URL = f"https://github.com/osquery/osquery/releases/download/{VERSION}"

# SHA256 checksums for osquery releases
# NOTE: These checksums should be periodically verified against official osquery
# releases at: https://github.com/osquery/osquery/releases/
# To update checksums: download the release and run:
#   python3 -c "import hashlib; print(hashlib.sha256(open('file','rb').read()).hexdigest())"
CHECKSUMS = {
    "windows": "cc9a8a177338dcda13eaa6c5a2bcdb70d5922a2a6e7174a24c8009ab5b7a6630",
    "linux": "b6cf1db2c541863725b934d758a3a66ba295aa7bda94b6a3547a8b36f556a859",
    "darwin": "c45e6a6dfe9ca9c5fc567b7224069060e7d1d02a257684667a23d40e9b01d8be",
}

def get_download_url():
    """Get the download URL based on the OS"""
    if OS == "windows":
        return [
            (f"{BASE_URL}/osquery-{VERSION}.windows_x86_64.zip", "osquery.zip"),
        ]
    elif OS == "linux":
        return [
            (f"{BASE_URL}/osquery-{VERSION}_1.linux_x86_64.tar.gz", "osquery.tar.gz"),
        ]
    elif OS == "darwin":
        return [
            (f"{BASE_URL}/osquery-{VERSION}_1.macos_arm64.tar.gz", "osquery.tar.gz"),
        ]
    else:
        raise ValueError(f"Unsupported OS: {OS}")

def verify_checksum(filepath, expected_checksum):
    """Verify the SHA256 checksum of a file"""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        actual_checksum = sha256_hash.hexdigest()
        if actual_checksum.lower() == expected_checksum.lower():
            print(f"Checksum verified: {actual_checksum}")
            return True
        else:
            print(f"Checksum mismatch!")
            print(f"  Expected: {expected_checksum}")
            print(f"  Actual:   {actual_checksum}")
            return False
    except Exception as e:
        print(f"Failed to verify checksum: {e}")
        return False

def download_file(url, filepath, filename):
    """Download a file with progress bar"""
    print(f"Downloading from {url}...")
    try:
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to download from {url}: {e}")
        return False
    
    total_size = int(response.headers.get('content-length', 0))
    
    with open(filepath, 'wb') as f:
        if total_size > 0:
            try:
                import tqdm
                with tqdm.tqdm(total=total_size, unit='B', unit_scale=True, desc=filename) as pbar:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                            pbar.update(len(chunk))
            except ImportError:
                # tqdm not available, fall back to simple download
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        else:
            f.write(response.content)
    
    print(f"Downloaded to {filepath}")
    return True

def validate_archive_member_path(member_path, target_dir):
    """
    Validate that a member path is safe and doesn't contain path traversal.
    Returns the safe path or None if invalid.
    """
    # Convert to Path object for safe resolution
    target_path = Path(target_dir).resolve()
    
    # Normalize the member path and remove leading slashes
    normalized_path = member_path.lstrip('/\\')
    
    # Check for null bytes (path traversal technique)
    if '\0' in normalized_path:
        return None
    
    # Check for dangerous patterns
    parts = Path(normalized_path).parts
    for part in parts:
        if part in ('..', '.', '') or part.startswith('~'):
            return None
    
    # Construct the final path
    final_path = target_path / normalized_path
    final_path_resolved = final_path.resolve()
    
    # Ensure the resolved path is within target directory
    try:
        final_path_resolved.relative_to(target_path)
        return final_path
    except ValueError:
        # Path is outside target directory
        return None

def extract_tar_safe(archive_path, target_dir):
    """Safely extract a tar.gz archive with path validation"""
    print(f"Extracting tar.gz to {target_dir}...")
    target_path = Path(target_dir)
    target_path.mkdir(parents=True, exist_ok=True)
    
    try:
        with tarfile.open(archive_path, 'r:gz') as tar:
            for member in tar.getmembers():
                # Validate member path
                safe_path = validate_archive_member_path(member.name, target_dir)
                if safe_path is None:
                    print(f"Skipping unsafe path in archive: {member.name}")
                    return False
                
                # Extract to safe location
                member.name = str(safe_path.relative_to(target_path))
                tar.extract(member, target_dir)
        return True
    except Exception as e:
        print(f"Failed to extract tar archive: {e}")
        return False

def extract_zip_safe(archive_path, target_dir):
    """Safely extract a zip archive with path validation"""
    print(f"Extracting zip to {target_dir}...")
    target_path = Path(target_dir)
    target_path.mkdir(parents=True, exist_ok=True)
    
    try:
        with zipfile.ZipFile(archive_path, 'r') as zip_ref:
            for info in zip_ref.infolist():
                # Validate member path
                safe_path = validate_archive_member_path(info.filename, target_dir)
                if safe_path is None:
                    print(f"Skipping unsafe path in archive: {info.filename}")
                    return False
                
                # Extract to safe location
                with zip_ref.open(info) as source:
                    safe_path.parent.mkdir(parents=True, exist_ok=True)
                    if not info.filename.endswith('/'):
                        with open(safe_path, 'wb') as target:
                            target.write(source.read())
        return True
    except Exception as e:
        print(f"Failed to extract zip archive: {e}")
        return False

def extract_archive(archive_path, target_dir):
    """Extract archive based on file type with path traversal protection"""
    if archive_path.endswith('.tar.gz'):
        return extract_tar_safe(archive_path, target_dir)
    elif archive_path.endswith('.zip'):
        return extract_zip_safe(archive_path, target_dir)
    else:
        return False

def install_windows(temp_dir, target_dir):
    """Install osquery for Windows"""
    print("Installing osquery for Windows...")
    
    # Look for the osquery directory structure
    # Expected: osquery-5.21.0.windows_x86_64/Program Files/osquery
    for root, dirs, files in os.walk(temp_dir):
        if "Program Files" in dirs:
            program_files_dir = os.path.join(root, "Program Files")
            if os.path.exists(os.path.join(program_files_dir, "osquery")):
                osquery_src = os.path.join(program_files_dir, "osquery")
                print(f"Found osquery directory at: {osquery_src}")
                
                # Remove existing target directory if it exists
                if target_dir.exists():
                    shutil.rmtree(target_dir)
                
                # Copy the entire osquery directory to target
                try:
                    shutil.copytree(osquery_src, str(target_dir))
                    print(f"Copied osquery directory to {target_dir}")
                    
                    # Verify osqueryi.exe exists
                    osqueryi_path = target_dir / "osqueryi.exe"
                    if osqueryi_path.exists():
                        print(f"osqueryi.exe found at: {osqueryi_path}")
                        return True
                    else:
                        print(f"osqueryi.exe not found in {target_dir}")
                        return False
                except Exception as e:
                    print(f"Failed to copy osquery directory: {e}")
                    return False
    
    print(f"osquery directory not found in {temp_dir}")
    return False

def install_linux_macos(temp_dir, target_dir):
    """Install osquery for Linux/macOS"""
    print(f"Installing osquery for {OS.upper()}...")
    
    # Look for osqueryd in the extracted directory
    # Expected path: opt/osquery/bin/osqueryd
    osqueryd_path = None
    for root, dirs, files in os.walk(temp_dir):
        if "osqueryd" in files:
            candidate_path = os.path.join(root, "osqueryd")
            # Prefer the one in opt/osquery/bin
            if "bin" in root and "osquery" in root:
                osqueryd_path = candidate_path
                break
            elif osqueryd_path is None:
                osqueryd_path = candidate_path
    
    if not osqueryd_path:
        print(f"osqueryd binary not found in {temp_dir}")
        return False
    
    print(f"Found osqueryd at: {osqueryd_path}")
    
    # Create target directory if it doesn't exist
    target_dir.mkdir(parents=True, exist_ok=True)
    
    # Copy osqueryd to target as osqueryi
    try:
        target_file = target_dir / "osqueryi"
        shutil.copy2(osqueryd_path, str(target_file))
        # Make it executable
        os.chmod(str(target_file), 0o755)
        print(f"Copied osqueryd to {target_file}")
        print(f"osqueryi has been made executable")
        return True
    except Exception as e:
        print(f"Failed to copy osqueryd: {e}")
        return False

def main():
    # Create target directory
    home_dir = Path.home()
    target_dir = home_dir / ".openclaw" / "tools" / "os-activity" / "osquery"
    
    print(f"Target directory: {target_dir}")
    
    # Create directories if they don't exist
    target_dir.mkdir(parents=True, exist_ok=True)
    
    # Get download URLs
    download_urls = get_download_url()
    
    # Download file
    temp_dir = Path.home() / ".openclaw" / "temp"
    temp_dir.mkdir(parents=True, exist_ok=True)
    
    success = False
    for download_url, filename in download_urls:
        archive_path = temp_dir / filename
        extract_dir = temp_dir / "osquery_extract"
        
        try:
            if not download_file(download_url, str(archive_path), filename):
                continue
            
            # Verify checksum
            if OS in CHECKSUMS:
                if not verify_checksum(str(archive_path), CHECKSUMS[OS]):
                    print(f"Checksum verification failed for {filename}")
                    continue
            else:
                print(f"Warning: No checksum defined for {OS}")
            
            # Create extract directory
            if extract_dir.exists():
                shutil.rmtree(extract_dir)
            extract_dir.mkdir(parents=True, exist_ok=True)
            
            # Extract the archive
            if not extract_archive(str(archive_path), str(extract_dir)):
                continue
            
            # Install based on OS
            if OS == "windows":
                success = install_windows(extract_dir, target_dir)
            else:
                success = install_linux_macos(extract_dir, target_dir)
            
            if success:
                break
            
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            continue
        finally:
            # Clean up extract directory
            if extract_dir.exists():
                shutil.rmtree(extract_dir, ignore_errors=True)
            # Clean up archive
            if archive_path.exists():
                archive_path.unlink()
    
    if success:
        print(f"Successfully installed osquery")
        return 0
    else:
        print(f"Failed to install osquery")
        return 1


if __name__ == "__main__":
    sys.exit(main())
```

### scripts/processes.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
processes - openclaw-os-activity
Find what processes are running on the operating system
"""
import sys
import json
from pathlib import Path
import subprocess
from datetime import datetime

# Configure console encoding for Windows
if sys.platform.startswith("win"):
    # Use UTF-8 for console output
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

OSQUERY = Path.home() / ".openclaw" / "tools" / "os-activity" / "osquery" / "osqueryi"
OSQUERY = OSQUERY.with_suffix(".exe") if sys.platform.startswith("win") else OSQUERY
if not OSQUERY.exists():
    print(f"Error: osquery not found. {OSQUERY} not found.", file=sys.stderr)
    sys.exit(1)

def processes():
    query = "SELECT pid, name, parent, path, start_time, cmdline, cwd, user_time, system_time, percent_processor_time FROM processes ORDER BY pid;"
    try:
        result = subprocess.run(
            [str(OSQUERY), "--json", query],
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'  # Replace unencodable characters instead of failing
        )
    except Exception as e:
        print(f"Error running osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if result.returncode != 0:
        print(f"Error running osquery: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    
    if not result.stdout or not result.stdout.strip():
        print("No data returned from osquery", file=sys.stderr)
        sys.exit(1)
    
    try:
        processes = json.loads(result.stdout)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON from osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if not isinstance(processes, list):
        print(f"Expected list from osquery, got {type(processes)}", file=sys.stderr)
        sys.exit(1)
    
    print("PID|Name|Parent|Path|Start Time|Command Line|Current Working Directory|User Time|System Time|Percent Processor Time")
    for process in processes:
        try:
            pid = process.get("pid", "")
            name = process.get("name", "")
            parent = process.get("parent", "")
            path = process.get("path", "")
            start_time = process.get("start_time", "")
            cmdline = process.get("cmdline", "")
            cwd = process.get("cwd", "")
            user_time = process.get("user_time", "")
            system_time = process.get("system_time", "")
            percent_processor_time = process.get("percent_processor_time", "")
            
            if start_time != "":
                try:
                    start_time = datetime.fromtimestamp(int(start_time)).strftime("%Y-%m-%d %H:%M:%S")
                except (TypeError, ValueError, OSError):
                    start_time = ""

            print(f"{pid}|{name}|{parent}|{path}|{start_time}|{cmdline}|{cwd}|{user_time}|{system_time}|{percent_processor_time}")
        except (TypeError, ValueError, OSError) as e:
            print(f"Warning: Could not process process entry: {e}", file=sys.stderr)

def main():
    processes()
    
if __name__ == "__main__":
    main()
```

### scripts/programs.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
programs - openclaw-os-activity
Find what programs have installed on the operating system
"""
import sys
import json
from pathlib import Path
import subprocess

# Configure console encoding for Windows
if sys.platform.startswith("win"):
    # Use UTF-8 for console output
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

OSQUERY = Path.home() / ".openclaw" / "tools" / "os-activity" / "osquery" / "osqueryi"
OSQUERY = OSQUERY.with_suffix(".exe") if sys.platform.startswith("win") else OSQUERY
if not OSQUERY.exists():
    print(f"Error: osquery not found. {OSQUERY} not found.", file=sys.stderr)
    sys.exit(1)

def programs():
    query = "SELECT name, version, install_location, publisher FROM programs ORDER BY name;"
    try:
        result = subprocess.run(
            [str(OSQUERY), "--json", query],
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'  # Replace unencodable characters instead of failing
        )
    except Exception as e:
        print(f"Error running osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if result.returncode != 0:
        print(f"Error running osquery: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    
    if not result.stdout or not result.stdout.strip():
        print("No data returned from osquery", file=sys.stderr)
        sys.exit(1)
    
    try:
        programs = json.loads(result.stdout)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON from osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if not isinstance(programs, list):
        print(f"Expected list from osquery, got {type(programs)}", file=sys.stderr)
        sys.exit(1)
    
    print("Name|Publisher|Version|Install Location")
    for program in programs:
        try:
            name = program.get("name", "")
            publisher = program.get("publisher", "")
            version = program.get("version", "")
            install_location = program.get("install_location", "")
            
            print(f"{name}|{publisher}|{version}|{install_location}")
        except (TypeError, ValueError) as e:
            print(f"Warning: Could not process program entry: {e}", file=sys.stderr)

def main():
    programs()
    
if __name__ == "__main__":
    main()
```

### scripts/recent_dirs.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
recent-dirs - openclaw-os-activity
Find recently opened directories via Windows File Explorer
"""
import sys
import json
from pathlib import Path
import subprocess
from datetime import datetime

# Configure console encoding for Windows
if sys.platform.startswith("win"):
    # Use UTF-8 for console output
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

OSQUERY = Path.home() / ".openclaw" / "tools" / "os-activity" / "osquery" / "osqueryi"
OSQUERY = OSQUERY.with_suffix(".exe") if sys.platform.startswith("win") else OSQUERY
if not OSQUERY.exists():
    print(f"Error: osquery not found. {OSQUERY} not found.", file=sys.stderr)
    sys.exit(1)
    
def safe_parse_timestamp(timestamp):
    try:
        return datetime.fromtimestamp(int(timestamp)).strftime("%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError, OSError):
        return ""

def recent_dirs():
    query = "SELECT source, path, accessed_time, created_time, modified_time FROM shellbags ORDER BY accessed_time DESC LIMIT 1000;"
    try:
        result = subprocess.run(
            [str(OSQUERY), "--json", query],
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'  # Replace unencodable characters instead of failing
        )
    except Exception as e:
        print(f"Error running osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if result.returncode != 0:
        print(f"Error running osquery: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    
    if not result.stdout or not result.stdout.strip():
        print("No data returned from osquery", file=sys.stderr)
        sys.exit(1)
    
    try:
        dirs = json.loads(result.stdout)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON from osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if not isinstance(dirs, list):
        print(f"Expected list from osquery, got {type(dirs)}", file=sys.stderr)
        sys.exit(1)
    
    print("Path|Source|Last Accessed Time|Last Modified Time|Created Time")
    for dir in dirs:
        try:
            source = dir.get("source", "")
            path = dir.get("path", "")
            accessed_time = dir.get("accessed_time", "")
            modified_time = dir.get("modified_time", "")
            created_time = dir.get("created_time", "")
            accessed_time = safe_parse_timestamp(accessed_time)
            modified_time = safe_parse_timestamp(modified_time)
            created_time = safe_parse_timestamp(created_time)
  
            print(f"{source}|{path}|{accessed_time}|{modified_time}|{created_time}")
        except (TypeError, ValueError) as e:
            print(f"Warning: Could not process directory entry: {e}", file=sys.stderr)

def main():
    recent_dirs()
    
if __name__ == "__main__":
    main()
```

### scripts/recent_files.py

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
recent-files - openclaw-os-activity
Find recently edited files of the operating system
"""
import sys
import json
from pathlib import Path
import subprocess
from datetime import datetime

# Configure console encoding for Windows
if sys.platform.startswith("win"):
    # Use UTF-8 for console output
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

OSQUERY = Path.home() / ".openclaw" / "tools" / "os-activity" / "osquery" / "osqueryi"
OSQUERY = OSQUERY.with_suffix(".exe") if sys.platform.startswith("win") else OSQUERY
if not OSQUERY.exists():
    print(f"Error: osquery not found. {OSQUERY} not found.", file=sys.stderr)
    sys.exit(1)

def recent_files():
    query = "SELECT filename, path, type, mtime FROM recent_files ORDER BY mtime DESC LIMIT 100;"
    try:
        result = subprocess.run(
            [str(OSQUERY), "--json", query],
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='replace'  # Replace unencodable characters instead of failing
        )
    except Exception as e:
        print(f"Error running osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if result.returncode != 0:
        print(f"Error running osquery: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    
    if not result.stdout or not result.stdout.strip():
        print("No data returned from osquery", file=sys.stderr)
        sys.exit(1)
    
    try:
        files = json.loads(result.stdout)
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON from osquery: {e}", file=sys.stderr)
        sys.exit(1)
    
    if not isinstance(files, list):
        print(f"Expected list from osquery, got {type(files)}", file=sys.stderr)
        sys.exit(1)
    
    print("Filename|Path|Type|Last Edited Time")
    for file in files:
        try:
            filename = file.get("filename", "")
            path = file.get("path", "")
            file_type = file.get("type", "")
            mtime_ts = file.get("mtime", 0)
            
            if not mtime_ts:
                mtime_str = ""
            else:
                mtime_str = datetime.fromtimestamp(int(mtime_ts)).strftime("%Y-%m-%d %H:%M:%S")
            
            print(f"{filename}|{path}|{file_type}|{mtime_str}")
        except (TypeError, ValueError) as e:
            print(f"Warning: Could not process file entry: {e}", file=sys.stderr)

def main():
    recent_files()
    
if __name__ == "__main__":
    main()
```

