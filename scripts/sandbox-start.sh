#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
COMPOSE_DIR="$REPO_ROOT/src/semia_sandbox"

# Build base OpenClaw image if missing
if ! docker image inspect openclaw:local >/dev/null 2>&1; then
    echo "Building openclaw:local from upstream..."
    docker build -t openclaw:local \
        "https://github.com/openclaw/openclaw.git#main"
fi

# Build sandbox image if missing
if ! docker image inspect openclaw-sandbox:bookworm-slim >/dev/null 2>&1; then
    echo "Building openclaw-sandbox:bookworm-slim..."
    docker build -t openclaw-sandbox:bookworm-slim \
        -f - /dev/null <<'SBXEOF'
FROM debian:bookworm-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
    bash ca-certificates curl git jq python3 ripgrep \
  && rm -rf /var/lib/apt/lists/*
RUN useradd --create-home --shell /bin/bash sandbox
USER sandbox
WORKDIR /home/sandbox
CMD ["sleep", "infinity"]
SBXEOF
fi

# Build gateway image (openclaw + docker CLI) and start
docker compose --env-file "$REPO_ROOT/.env" -f "$COMPOSE_DIR/docker-compose.yml" build openclaw-gateway
docker compose --env-file "$REPO_ROOT/.env" -f "$COMPOSE_DIR/docker-compose.yml" up -d openclaw-gateway

echo "Waiting for gateway..."
sleep 5

# Fix permissions so host Python SDK can read device identity
sudo chmod -R a+r ~/.openclaw/ 2>/dev/null || true
sudo find ~/.openclaw -type d -exec chmod a+rx {} + 2>/dev/null || true

docker compose --env-file "$REPO_ROOT/.env" -f "$COMPOSE_DIR/docker-compose.yml" logs --tail 5 openclaw-gateway
echo ""
echo "Gateway running. Validate with: make sandbox-validate"
