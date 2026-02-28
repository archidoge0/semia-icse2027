#!/usr/bin/env bash
# Auto-restart wrapper for crawl_clawhub_htmls.py
# Keeps restarting on crash until all files are fetched.
set -euo pipefail

cd "$(dirname "$0")/.."

LOG="output/crawl_clawhub.log"
HTML_DIR="resources/clawhub_htmls"
WORKERS=6
MAX_RETRIES=50
RETRY=0

echo "=== crawl_clawhub_loop.sh started at $(date) ===" | tee -a "$LOG"

while [ "$RETRY" -lt "$MAX_RETRIES" ]; do
    RETRY=$((RETRY + 1))
    echo "" | tee -a "$LOG"
    echo "=== Attempt $RETRY / $MAX_RETRIES  at $(date) ===" | tee -a "$LOG"

    uv run python scripts/crawl_clawhub_htmls.py \
        --workers "$WORKERS" --headless 2>&1 | tee -a "$LOG"
    EXIT_CODE=${PIPESTATUS[0]}

    FILE_COUNT=$(ls "$HTML_DIR" 2>/dev/null | wc -l)
    echo "--- Exit code: $EXIT_CODE | HTML files: $FILE_COUNT | $(date) ---" | tee -a "$LOG"

    if [ "$EXIT_CODE" -eq 0 ]; then
        echo "=== Crawl completed successfully at $(date) ===" | tee -a "$LOG"
        exit 0
    fi

    echo "Crashed (exit $EXIT_CODE). Sleeping 10s before restart..." | tee -a "$LOG"
    sleep 10
done

echo "=== Exhausted $MAX_RETRIES retries at $(date) ===" | tee -a "$LOG"
exit 1
