#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
COMPOSE_DIR="$REPO_ROOT/src/semia_sandbox"

docker compose --env-file "$REPO_ROOT/.env" -f "$COMPOSE_DIR/docker-compose.yml" down
echo "Gateway stopped."
