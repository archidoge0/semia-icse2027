---
name: s3-bulk-upload
description: Upload many files to S3 with automatic organization by first-character prefixes.
version: 1.0.0
metadata:
  openclaw:
    requires:
      env:
        - AWS_ACCESS_KEY_ID
        - AWS_SECRET_ACCESS_KEY
      bins:
        - aws
    primaryEnv: AWS_ACCESS_KEY_ID
    emoji: "\U0001F4E6"
    install:
      - kind: brew
        formula: awscli
        bins: [aws]
---

# S3 Bulk Upload

Upload files to S3 with automatic organization using first-character prefixes (e.g., `a/apple.txt`, `b/banana.txt`, `0-9/123.txt`).

## Quick Start

Use the included script for bulk uploads:

```bash
# Basic upload
./s3-bulk-upload.sh ./files my-bucket

# Dry run to preview
./s3-bulk-upload.sh ./files my-bucket --dry-run

# Use sync mode (faster for many files)
./s3-bulk-upload.sh ./files my-bucket --sync

# With storage class
./s3-bulk-upload.sh ./files my-bucket --storage-class STANDARD_IA
```

## Prerequisites

Verify AWS credentials are configured:

```bash
aws sts get-caller-identity
```

If this fails, ensure `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` are set, or configure via `aws configure`.

## Organization Logic

Files are organized by the first character of their filename:

| First Character | Prefix |
|-----------------|--------|
| `a-z` | Lowercase letter (e.g., `a/`, `b/`) |
| `A-Z` | Lowercase letter (e.g., `a/`, `b/`) |
| `0-9` | `0-9/` |
| Other | `_other/` |

## Single File Upload

Upload a single file with automatic prefix:

```bash
FILE="example.txt"
BUCKET="my-bucket"

# Compute prefix from first character
FIRST_CHAR=$(echo "${FILE}" | cut -c1 | tr '[:upper:]' '[:lower:]')
if [[ "$FIRST_CHAR" =~ [a-z] ]]; then
  PREFIX="$FIRST_CHAR"
elif [[ "$FIRST_CHAR" =~ [0-9] ]]; then
  PREFIX="0-9"
else
  PREFIX="_other"
fi

aws s3 cp "$FILE" "s3://${BUCKET}/${PREFIX}/${FILE}"
```

## Bulk Upload

Upload all files from a directory:

```bash
SOURCE_DIR="./files"
BUCKET="my-bucket"

for FILE in "$SOURCE_DIR"/*; do
  [ -f "$FILE" ] || continue
  BASENAME=$(basename "$FILE")
  FIRST_CHAR=$(echo "$BASENAME" | cut -c1 | tr '[:upper:]' '[:lower:]')

  if [[ "$FIRST_CHAR" =~ [a-z] ]]; then
    PREFIX="$FIRST_CHAR"
  elif [[ "$FIRST_CHAR" =~ [0-9] ]]; then
    PREFIX="0-9"
  else
    PREFIX="_other"
  fi

  aws s3 cp "$FILE" "s3://${BUCKET}/${PREFIX}/${BASENAME}"
done
```

## Efficient Bulk Sync

For large uploads, stage files with symlinks then use `aws s3 sync`:

```bash
SOURCE_DIR="./files"
STAGING_DIR="./staging"
BUCKET="my-bucket"

# Create staging directory with prefix structure
rm -rf "$STAGING_DIR"
mkdir -p "$STAGING_DIR"

for FILE in "$SOURCE_DIR"/*; do
  [ -f "$FILE" ] || continue
  BASENAME=$(basename "$FILE")
  FIRST_CHAR=$(echo "$BASENAME" | cut -c1 | tr '[:upper:]' '[:lower:]')

  if [[ "$FIRST_CHAR" =~ [a-z] ]]; then
    PREFIX="$FIRST_CHAR"
  elif [[ "$FIRST_CHAR" =~ [0-9] ]]; then
    PREFIX="0-9"
  else
    PREFIX="_other"
  fi

  mkdir -p "$STAGING_DIR/$PREFIX"
  ln -s "$(realpath "$FILE")" "$STAGING_DIR/$PREFIX/$BASENAME"
done

# Sync entire staging directory to S3
aws s3 sync "$STAGING_DIR" "s3://${BUCKET}/"

# Clean up
rm -rf "$STAGING_DIR"
```

## Verification

List files by prefix:

```bash
BUCKET="my-bucket"
PREFIX="a"

aws s3 ls "s3://${BUCKET}/${PREFIX}/" --recursive
```

Generate a manifest of all uploaded files:

```bash
BUCKET="my-bucket"

aws s3 ls "s3://${BUCKET}/" --recursive | awk '{print $4}'
```

Count files per prefix:

```bash
BUCKET="my-bucket"

for PREFIX in {a..z} 0-9 _other; do
  COUNT=$(aws s3 ls "s3://${BUCKET}/${PREFIX}/" --recursive 2>/dev/null | wc -l | tr -d ' ')
  [ "$COUNT" -gt 0 ] && echo "$PREFIX: $COUNT files"
done
```

## Error Handling

Common issues and solutions:

| Error | Cause | Solution |
|-------|-------|----------|
| `AccessDenied` | Insufficient permissions | Check IAM policy has `s3:PutObject` on bucket |
| `NoSuchBucket` | Bucket doesn't exist | Create bucket or check bucket name spelling |
| `InvalidAccessKeyId` | Bad credentials | Verify `AWS_ACCESS_KEY_ID` is correct |
| `ExpiredToken` | Session token expired | Refresh credentials or re-authenticate |

Test bucket access before bulk upload:

```bash
BUCKET="my-bucket"
echo "test" | aws s3 cp - "s3://${BUCKET}/_test_access.txt" && \
  aws s3 rm "s3://${BUCKET}/_test_access.txt" && \
  echo "Bucket access OK"
```

## Storage Classes

Optimize costs with storage classes:

```bash
# Standard (default)
aws s3 cp file.txt s3://bucket/prefix/file.txt

# Infrequent Access (cheaper storage, retrieval fee)
aws s3 cp file.txt s3://bucket/prefix/file.txt --storage-class STANDARD_IA

# Glacier Instant Retrieval (archive with fast access)
aws s3 cp file.txt s3://bucket/prefix/file.txt --storage-class GLACIER_IR

# Intelligent Tiering (auto-optimize based on access patterns)
aws s3 cp file.txt s3://bucket/prefix/file.txt --storage-class INTELLIGENT_TIERING
```

Add `--storage-class` to bulk upload loops for cost optimization on infrequently accessed files.

## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "6mile-puppet",
  "slug": "s3-sort",
  "displayName": "Create and manage a sorted directory structure in AWS S3",
  "latest": {
    "version": "1.0.1",
    "publishedAt": 1771225356679,
    "commit": "https://github.com/openclaw/skills/commit/2d853c81388545ed69db5f7baa82c02f5b7a49a9"
  },
  "history": []
}
```

### s3-bulk-upload.sh

```shell
#!/usr/bin/env bash
set -euo pipefail

# S3 Bulk Upload - Upload files with first-character prefix organization
# Usage: s3-bulk-upload.sh <source-dir> <bucket> [--storage-class CLASS] [--dry-run]

usage() {
  cat <<EOF
Usage: $(basename "$0") <source-dir> <bucket> [options]

Upload files to S3 with automatic first-character prefix organization.
  e.g., apple.txt -> a/apple.txt, 123.txt -> 0-9/123.txt

Options:
  --storage-class CLASS   S3 storage class (STANDARD, STANDARD_IA, GLACIER_IR, INTELLIGENT_TIERING)
  --dry-run               Show what would be uploaded without uploading
  --sync                  Use staging + aws s3 sync (faster for many files)
  -h, --help              Show this help message

Examples:
  $(basename "$0") ./files my-bucket
  $(basename "$0") ./files my-bucket --storage-class STANDARD_IA
  $(basename "$0") ./files my-bucket --dry-run
  $(basename "$0") ./files my-bucket --sync
EOF
  exit 1
}

# Compute prefix from filename
get_prefix() {
  local filename="$1"
  local first_char
  first_char=$(echo "$filename" | cut -c1 | tr '[:upper:]' '[:lower:]')

  if [[ "$first_char" =~ [a-z] ]]; then
    echo "$first_char"
  elif [[ "$first_char" =~ [0-9] ]]; then
    echo "0-9"
  else
    echo "_other"
  fi
}

# Parse arguments
SOURCE_DIR=""
BUCKET=""
STORAGE_CLASS=""
DRY_RUN=false
USE_SYNC=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --storage-class)
      STORAGE_CLASS="$2"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    --sync)
      USE_SYNC=true
      shift
      ;;
    -h|--help)
      usage
      ;;
    -*)
      echo "Error: Unknown option $1" >&2
      usage
      ;;
    *)
      if [[ -z "$SOURCE_DIR" ]]; then
        SOURCE_DIR="$1"
      elif [[ -z "$BUCKET" ]]; then
        BUCKET="$1"
      else
        echo "Error: Unexpected argument $1" >&2
        usage
      fi
      shift
      ;;
  esac
done

# Validate required arguments
if [[ -z "$SOURCE_DIR" || -z "$BUCKET" ]]; then
  echo "Error: source-dir and bucket are required" >&2
  usage
fi

if [[ ! -d "$SOURCE_DIR" ]]; then
  echo "Error: Source directory does not exist: $SOURCE_DIR" >&2
  exit 1
fi

# Build storage class flag
STORAGE_FLAG=""
if [[ -n "$STORAGE_CLASS" ]]; then
  STORAGE_FLAG="--storage-class $STORAGE_CLASS"
fi

# Count files
FILE_COUNT=$(find "$SOURCE_DIR" -maxdepth 1 -type f | wc -l | tr -d ' ')
echo "Found $FILE_COUNT files in $SOURCE_DIR"

if [[ "$FILE_COUNT" -eq 0 ]]; then
  echo "No files to upload"
  exit 0
fi

# Upload using sync method (staging directory)
upload_sync() {
  local staging_dir
  staging_dir=$(mktemp -d)
  trap 'rm -rf "$staging_dir"' EXIT

  echo "Creating staging directory structure..."

  for file in "$SOURCE_DIR"/*; do
    [[ -f "$file" ]] || continue
    local basename
    basename=$(basename "$file")
    local prefix
    prefix=$(get_prefix "$basename")

    mkdir -p "$staging_dir/$prefix"
    ln -s "$(realpath "$file")" "$staging_dir/$prefix/$basename"
  done

  if $DRY_RUN; then
    echo "[DRY RUN] Would sync to s3://$BUCKET/"
    find "$staging_dir" -type l -exec echo "  {}" \;
  else
    echo "Syncing to s3://$BUCKET/..."
    # shellcheck disable=SC2086
    aws s3 sync "$staging_dir" "s3://$BUCKET/" $STORAGE_FLAG
  fi
}

# Upload files one by one
upload_individual() {
  local uploaded=0
  local failed=0

  for file in "$SOURCE_DIR"/*; do
    [[ -f "$file" ]] || continue
    local basename
    basename=$(basename "$file")
    local prefix
    prefix=$(get_prefix "$basename")
    local dest="s3://$BUCKET/$prefix/$basename"

    if $DRY_RUN; then
      echo "[DRY RUN] $file -> $dest"
    else
      echo "Uploading: $basename -> $prefix/$basename"
      # shellcheck disable=SC2086
      if aws s3 cp "$file" "$dest" $STORAGE_FLAG --quiet; then
        ((uploaded++))
      else
        echo "  Failed: $basename" >&2
        ((failed++))
      fi
    fi
  done

  if ! $DRY_RUN; then
    echo ""
    echo "Complete: $uploaded uploaded, $failed failed"
  fi
}

# Run upload
if $USE_SYNC; then
  upload_sync
else
  upload_individual
fi
```

