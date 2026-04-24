---
name: MacPowerTools
description: A unified suite of power user tools for macOS, combining system cleanup and secure Android file transfer.
author: tempguest
version: 1.0.0
license: MIT
---

# MacPowerTools

MacPowerTools combines essential utilities for developers and power users into a single, cohesive skill.

## Features

### System Cleanup
- **Trash**: Empties the Trash.
- **Caches**: Cleans old cache files (older than 7 days) from `~/Library/Caches`.
- **Downloads**: Removes downloads older than 30 days.
- **Safety**: Defaults to `--dry-run` to prevent accidental deletion.

### Secure File Transfer
- **Android Integration**: Push files to Android devices via ADB.
- **Integrity Check**: Verifies SHA256 checksums on both ends.
- **Safety**: Checks for existing files to prevent accidental overwrites.

## Commands

- `cleanup [--force]`: Run the system cleanup. Without `--force`, it performs a dry run.
- `transfer <source_file> [--dest <remote_path>] [--force]`: Securely transfer a file to a connected Android device.

## Usage Examples

```bash
# Clean up system (Dry Run)
cleanup

# Actually delete files
cleanup --force

# Transfer a file to Android
transfer ./release_build.apk --dest /sdcard/Builds/
```

## [Additional Markdown]

### README.md

# MacPowerTools Skill

This skill provides a unified interface for### System Cleanup
- **Trash**: Empties the Trash.
- **Caches**: Cleans old cache files (older than 7 days) from `~/Library/Caches`.
- **Downloads**: Removes downloads older than 30 days.
- **Safety**: Defaults to `--dry-run`. Interactive confirmation required for deletion.

### Secure File Transfer (Android)
- **Android Integration**: Push files to Android devices via ADB.
- **Integrity Check**: Verifies SHA256 checksums on both ends.
- **Safety**:
    - Checks for existing files to prevent accidental overwrites.
    - Strict filename validation (alphanumeric/safe chars only).
    - Symlink detection to prevent transferring linked files.
    - Destination path restriction (must be `/sdcard/`, `/storage/`, or `/data/local/tmp`).

### External Drive Transfer
- **Auto-Detection**: Finds external drives (default keyword "Toshiba").
- **Write Check**: Detects if the drive is read-only (common with NTFS on macOS) and warns the user.
- **Smart Copy**: Handles both files and directories, merging folders if needed.
system maintenance and device interoperability on macOS.

## Installation

This skill is part of the `Tenqua/builtin_skills` package. Ensure dependencies are met:
- Python 3.6+
- `adb` (Android Debug Bridge) for transfer functionality.
    - Install via Homebrew: `brew install android-platform-tools`
- `transfer <source_file> [--dest <remote_path>] [--force]`: Securely transfer a file to a connected Android device.
- `drive-transfer <source> [--drive <keyword>] [--dest-folder <folder>] [--dry-run]`: Transfer data to an external drive.

## Architecture

The skill is modularized into:
- `scripts/power_tools.py`: Main CLI entry point.
- `scripts/cleanup.py`: Cleanup logic.
- `scripts/transfer.py`: Transfer logic.
- `scripts/utils.py`: Shared utilities.

## Usage Examples

```bash
# Clean up system (Dry Run)
cleanup

# Transfer file to Android
transfer ./release_build.apk --dest /sdcard/Builds/

# Transfer to Toshiba Drive
drive-transfer ./MyBackupFolder --drive Toshiba --dest-folder Backups
```

## Development

To add new tools, create a new module in `scripts/` and register it in `power_tools.py`.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "aadipapp",
  "slug": "mac-power-tools",
  "displayName": "MacPowerTools",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771388164924,
    "commit": "https://github.com/openclaw/skills/commit/27823d2c9d28f9d41ae2be2ce0b24acf3cb203c4"
  },
  "history": []
}
```

### scripts/cleanup.py

```python
import os
import shutil
import time
from .utils import setup_logging

logger = setup_logging('mac_cleanup')

def get_file_age_days(filepath):
    """Returns the age of the file in days."""
    return (time.time() - os.path.getmtime(filepath)) / (24 * 3600)

def cleanup_directory(directory, max_age_days=0, dry_run=True):
    """
    Cleans up files in a directory.
    If max_age_days > 0, only deletes files older than that.
    """
    if not os.path.exists(directory):
        logger.warning(f"Directory not found: {directory}")
        return 0, 0

    logger.info(f"Scanning {directory}...")
    count = 0
    size_freed = 0

    try:
        for item in os.listdir(directory):
            item_path = os.path.join(directory, item)
            
            try:
                if os.path.isfile(item_path):
                    age = get_file_age_days(item_path)
                    if max_age_days > 0 and age < max_age_days:
                        continue
                    
                    size_freed += os.path.getsize(item_path)
                    if dry_run:
                        logger.info(f"[DRY RUN] Would delete file: {item_path} (Age: {age:.1f} days)")
                    else:
                        os.remove(item_path)
                        logger.info(f"Deleted file: {item_path}")
                    count += 1
                
                elif os.path.isdir(item_path):
                    if directory.endswith(".Trash"):
                         # In trash, delete directories too
                        if dry_run:
                            logger.info(f"[DRY RUN] Would delete directory: {item_path}")
                        else:
                            shutil.rmtree(item_path)
                            logger.info(f"Deleted directory: {item_path}")
                        count += 1
                    
            except Exception as e:
                logger.error(f"Error processing {item_path}: {e}")

    except PermissionError:
        logger.error(f"Permission denied accessing {directory}")

    logger.info(f"Found {count} items to clean in {directory}. Est. space: {size_freed / (1024*1024):.2f} MB")
    return count, size_freed

def run_cleanup(dry_run=True):
    if not dry_run:
        print("WARNING: You are about to permanently delete files.")
        choice = input("Are you sure you want to proceed? (y/N): ").lower()
        if choice != 'y':
            logger.info("Cleanup cancelled by user.")
            return

    logger.info(f"Starting Cleanup (Dry Run: {dry_run})")
    
    total_files = 0
    total_size = 0

    # 1. Clean Trash
    trash_dir = os.path.expanduser("~/.Trash")
    c, s = cleanup_directory(trash_dir, dry_run=dry_run)
    total_files += c
    total_size += s

    # 2. Clean Caches
    caches_dir = os.path.expanduser("~/Library/Caches")
    logger.warning("Excessive cache cleaning can slow down system temporarily.")
    c, s = cleanup_directory(caches_dir, max_age_days=7, dry_run=dry_run)
    total_files += c
    total_size += s

    # 3. Clean Downloads
    downloads_dir = os.path.expanduser("~/Downloads")
    c, s = cleanup_directory(downloads_dir, max_age_days=30, dry_run=dry_run)
    total_files += c
    total_size += s

    logger.info(f"Cleanup Complete. Total items: {total_files}, Total freed: {total_size / (1024*1024):.2f} MB")
```

### scripts/drive_transfer.py

```python
import os
import shutil
import subprocess
import sys
from .utils import setup_logging

logger = setup_logging('drive_transfer')

def list_volumes():
    """Lists all mounted volumes in /Volumes."""
    if not os.path.exists("/Volumes"):
        return []
    return [d for d in os.listdir("/Volumes") if not d.startswith('.')]

def find_target_drive(name_keyword):
    """Finds a drive matching the keyword."""
    volumes = list_volumes()
    matches = [v for v in volumes if name_keyword.lower() in v.lower()]
    
    if not matches:
        return None
    
    if len(matches) > 1:
        logger.warning(f"Multiple drives found matching '{name_keyword}': {matches}. Using the first one.")
    
    return os.path.join("/Volumes", matches[0])

def check_writable(path):
    """Checks if the path is writable."""
    return os.access(path, os.W_OK)

def copy_data(source, dest, dry_run=False):
    """Copies file or directory to destination."""
    if dry_run:
        logger.info(f"[DRY RUN] Would copy '{source}' to '{dest}'")
        return True

    try:
        if os.path.isdir(source):
            if os.path.exists(dest):
                logger.warning(f"Destination '{dest}' already exists. Merging/Overwriting...")
                # shutil.copytree requires dest to NOT exist for python < 3.8 with dirs_exist_ok.
                # simpler to use cp -R for Mac specific skill or handle merge manually.
                # Let's use subprocess cp for robustness on Mac.
                subprocess.run(["cp", "-R", source, dest], check=True)
            else:
                shutil.copytree(source, dest)
        else:
            shutil.copy2(source, dest)
        
        logger.info(f"Successfully copied to '{dest}'")
        return True
    except Exception as e:
        logger.error(f"Copy failed: {e}")
        return False

def run_drive_transfer(source, drive_keyword="Toshiba", dest_folder="Transfer", dry_run=False):
    # 1. Validate Source
    source_path = os.path.abspath(source)
    if not os.path.exists(source_path):
        logger.error(f"Source not found: {source_path}")
        return False

    # 2. Find Drive
    logger.info(f"Searching for drive with keyword: '{drive_keyword}'...")
    drive_path = find_target_drive(drive_keyword)
    
    if not drive_path:
        logger.error(f"No drive found matching '{drive_keyword}'. Mounted volumes: {list_volumes()}")
        return False
    
    logger.info(f"Target drive found: {drive_path}")

    # 3. Check Writable
    if not check_writable(drive_path):
        logger.error(f"Drive '{drive_path}' is Read-Only! This happens often with NTFS drives on macOS.")
        logger.error("Solution: Install an NTFS driver (e.g., Paragon, Tuxera) or format drive to ExFAT.")
        return False

    # 4. Prepare Destination
    dest_path = os.path.join(drive_path, dest_folder, os.path.basename(source_path))
    parent_dest = os.path.dirname(dest_path)
    
    if not dry_run and not os.path.exists(parent_dest):
        try:
            os.makedirs(parent_dest, exist_ok=True)
        except OSError as e:
            logger.error(f"Failed to create destination folder '{parent_dest}': {e}")
            return False

    # 5. Perform Transfer
    logger.info(f"Transferring '{source_path}' -> '{dest_path}'")
    return copy_data(source_path, dest_path, dry_run=dry_run)
```

### scripts/power_tools.py

```python
#!/usr/bin/env python3
import argparse
import sys
import os

# Ensure the skill root directory is in the python path so that 'scripts' module can be imported
current_dir = os.path.dirname(os.path.abspath(__file__))
skill_root = os.path.dirname(current_dir)
if skill_root not in sys.path:
    sys.path.insert(0, skill_root)

from scripts.cleanup import run_cleanup
from scripts.transfer import run_transfer
from scripts.drive_transfer import run_drive_transfer

def main():
    parser = argparse.ArgumentParser(description="MacPowerTools: A collection of utilities for macOS power users.")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Subcommand: cleanup
    parser_cleanup = subparsers.add_parser("cleanup", help="Clean up system caches, trash, and old downloads.")
    parser_cleanup.add_argument("--dry-run", action="store_true", help="Print actions without deleting files", default=True)
    parser_cleanup.add_argument("--force", action="store_false", dest="dry_run", help="Actually delete files")

    # Subcommand: transfer (Android)
    parser_transfer = subparsers.add_parser("transfer", help="Securely transfer files to Android.")
    parser_transfer.add_argument("source", help="Path to the source file on Mac")
    parser_transfer.add_argument("--dest", help="Destination path on Android (default: /sdcard/Download/)", default="/sdcard/Download/")
    parser_transfer.add_argument("--force", action="store_true", help="Overwrite existing file on device")

    # Subcommand: drive-transfer (External Drive)
    parser_drive = subparsers.add_parser("drive-transfer", help="Transfer files to external drive (e.g., Toshiba).")
    parser_drive.add_argument("source", help="Path to the source file or folder")
    parser_drive.add_argument("--drive", help="Keyword to find drive (default: Toshiba)", default="Toshiba")
    parser_drive.add_argument("--dest-folder", help="Folder on drive to copy to", default="Transfer")
    parser_drive.add_argument("--dry-run", action="store_true", help="Simulate transfer")

    args = parser.parse_args()

    if args.command == "cleanup":
        run_cleanup(dry_run=args.dry_run)
    elif args.command == "transfer":
        success = run_transfer(args.source, args.dest, args.force)
        if not success:
            sys.exit(1)
    elif args.command == "drive-transfer":
        success = run_drive_transfer(args.source, args.drive, args.dest_folder, args.dry_run)
        if not success:
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
```

### scripts/transfer.py

```python
import os
import sys
import hashlib
import shlex
import subprocess
from .utils import setup_logging, check_command_installed

logger = setup_logging('android_transfer')

def calculate_sha256(filepath):
    """Calculates the SHA256 checksum of a file."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        # Read and update hash string value in blocks of 4K
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def check_device_authorized():
    """Checks if a device is connected and authorized."""
    try:
        if not check_command_installed("adb"):
            logger.error("'adb' is not found. Please install Android Platform Tools.")
            return False

        result = subprocess.run(["adb", "devices"], capture_output=True, text=True, check=True)
        lines = result.stdout.strip().split('\n')[1:] # Skip header
        valid_devices = [line for line in lines if "device" in line and "offline" not in line and "unauthorized" not in line]
        
        if not valid_devices:
            logger.error("No authorized Android device found. Please connect your device and enable USB Debugging.")
            return False
        
        if len(valid_devices) > 1:
            logger.warning(f"Multiple devices found. Using the first one: {valid_devices[0].split()[0]}")
        
        return True
    except subprocess.CalledProcessError:
        return False

def sanitize_path(path):
    """Sanitizes user input path to prevent traversal."""
    if ".." in path:
        raise ValueError("Invalid path: Directory traversal ('..') is not allowed.")
    return path

import re

# ... existing imports ...

def validate_filename(filename):
    """Ensures filename only contains safe characters."""
    if not re.match(r'^[a-zA-Z0-9_.-]+$', filename):
        raise ValueError(f"Invalid filename '{filename}'. Only alphanumeric, dot, underscore, and dash allowed.")

def validate_dest_path(path):
    """Ensures destination is in a safe allowed directory."""
    allowed_prefixes = ["/sdcard/", "/storage/", "/data/local/tmp/"]
    if not any(path.startswith(prefix) for prefix in allowed_prefixes):
        raise ValueError(f"Destination path '{path}' is not in an allowed directory ({', '.join(allowed_prefixes)}).")

def run_transfer(source, dest, force=False):
    # 1. Environment Check
    if not check_device_authorized():
        return False

    # 2. Path Validation & Sanitization
    try:
        source_path = os.path.abspath(sanitize_path(source))
        
        # Security: Symlink Check
        if os.path.islink(source_path):
            logger.error(f"Security Error: Source '{source_path}' is a symlink. Transferring symlinks is prohibited.")
            return False

        if not os.path.exists(source_path):
             logger.error(f"Source file does not exist: {source_path}")
             return False
        
        # Security: Filename Validation
        filename = os.path.basename(source_path)
        validate_filename(filename)

        dest_dir = dest
        if not dest_dir.endswith("/"):
            dest_dir += "/"
        
        if not dest_dir.startswith("/"):
             logger.error("Destination path must be absolute (start with /).")
             return False
        
        # Security: Destination Whitelist
        validate_dest_path(dest_dir)

        dest_path = dest_dir + filename
        
    except ValueError as e:
        logger.error(f"Security Error: {e}")
        return False

    # 3. Overwrite Protection
    logger.info(f"Checking destination: {dest_path}...")
    check_cmd = ["adb", "shell", "[ -f " + shlex.quote(dest_path) + " ] && echo 'EXISTS'"]
    check_res = subprocess.run(check_cmd, capture_output=True, text=True)
    if "EXISTS" in check_res.stdout and not force:
        logger.error(f"File already exists at {dest_path}. Use --force to overwrite.")
        return False

    # 4. Calculate Local Checksum
    logger.info(f"Calculating local SHA256 for {source_path}...")
    local_sha256 = calculate_sha256(source_path)
    logger.info(f"Local SHA256: {local_sha256}")

    # 5. Transfer
    logger.info(f"Transferring to {dest_path}...")
    push_res = subprocess.run(["adb", "push", source_path, dest_path], capture_output=True, text=True)
    if push_res.returncode != 0:
        logger.error(f"Transfer Failed: {push_res.stderr}")
        return False

    # 6. Verify Integrity
    logger.info("Verifying remote checksum...")
    remote_res = subprocess.run(["adb", "shell", "sha256sum", shlex.quote(dest_path)], capture_output=True, text=True)
    
    remote_hash = None
    if remote_res.returncode == 0 and remote_res.stdout.strip():
        remote_hash = remote_res.stdout.split()[0]
    else:
        # Check if sha256sum was missing
        if "not found" in remote_res.stderr:
            logger.error("Device does not support sha256sum verification. Cannot guarantee highest security.")
            # Cleanup
            subprocess.run(["adb", "shell", "rm", shlex.quote(dest_path)])
            return False
    
    if remote_hash == local_sha256:
        logger.info("Success! File transferred securely and verified.")
        return True
    else:
        logger.critical("Checksum mismatch!")
        logger.critical(f"Local:  {local_sha256}")
        logger.critical(f"Remote: {remote_hash}")
        logger.info("Deleting corrupted file from device...")
        subprocess.run(["adb", "shell", "rm", shlex.quote(dest_path)])
        return False
```

### scripts/utils.py

```python
import logging
import sys
import shutil
import subprocess

def setup_logging(name, level=logging.INFO):
    """
    Sets up a logger with the given name and level.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Check if handlers already exist to avoid duplicate logs
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
    return logger

def check_command_installed(command):
    """
    Checks if a command-line tool is installed and available in the PATH.
    """
    return shutil.which(command) is not None

def run_subprocess(command, check=True, capture_output=True, text=True):
    """
    Wrapper around subprocess.run with common defaults.
    """
    try:
        result = subprocess.run(
            command, 
            check=check, 
            capture_output=capture_output, 
            text=text
        )
        return result
    except subprocess.CalledProcessError as e:
        # Re-raise or handle, here we re-raise to let caller decide
        raise e
```

### tests/test_drive_transfer.py

```python
import unittest
from unittest.mock import MagicMock, patch
import sys
import os

# Add skill root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scripts.drive_transfer import find_target_drive, check_writable

class TestDriveTransfer(unittest.TestCase):
    @patch('os.listdir')
    @patch('os.path.exists')
    def test_find_drive(self, mock_exists, mock_listdir):
        mock_exists.return_value = True
        mock_listdir.return_value = ['Macintosh HD', 'Toshiba Ext', 'Recovery']
        
        drive = find_target_drive("Toshiba")
        self.assertEqual(drive, "/Volumes/Toshiba Ext")
    
    @patch('os.listdir')
    def test_find_drive_not_found(self, mock_listdir):
        mock_listdir.return_value = ['Macintosh HD']
        drive = find_target_drive("Toshiba")
        self.assertIsNone(drive)

    @patch('os.access')
    def test_check_writable(self, mock_access):
        mock_access.return_value = True
        self.assertTrue(check_writable("/Volumes/Toshiba"))
        
        mock_access.return_value = False
        self.assertFalse(check_writable("/Volumes/Toshiba"))

if __name__ == '__main__':
    unittest.main()
```

### tests/test_validation.py

```python
import unittest
import sys
import os

# Add skill root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scripts.transfer import validate_filename, validate_dest_path

class TestValidation(unittest.TestCase):
    def test_filename_valid(self):
        validate_filename("valid_file.txt")
        validate_filename("my-file_1.png")
    
    def test_filename_invalid(self):
        with self.assertRaises(ValueError):
            validate_filename("file;rm -rf /")
        with self.assertRaises(ValueError):
            validate_filename("../file")

    def test_dest_valid(self):
        validate_dest_path("/sdcard/Download/")
        validate_dest_path("/storage/emulated/0/")
        validate_dest_path("/data/local/tmp/test")

    def test_dest_invalid(self):
        with self.assertRaises(ValueError):
            validate_dest_path("/system/bin/")
        with self.assertRaises(ValueError):
            validate_dest_path("/etc/")

if __name__ == '__main__':
    unittest.main()
```

