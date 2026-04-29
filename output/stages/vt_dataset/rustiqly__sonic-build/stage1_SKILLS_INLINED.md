---
name: sonic-build
description: Build SONiC (Software for Open Networking in the Cloud) switch images from sonic-buildimage. Use when building VS/ASIC images, configuring build parallelism/memory/caching, debugging build failures, managing submodules, cleaning artifacts, or optimizing build performance. Covers all platforms (VS, broadcom, mellanox, marvell, nvidia-bluefield).
---

# SONiC Image Build

## Quick Start

```bash
cd sonic-buildimage
make init
make configure PLATFORM=vs   # or broadcom, mellanox, etc.
make SONIC_BUILD_JOBS=4 target/sonic-vs.img.gz
```

For dev builds (skip tests): add `BUILD_SKIP_TEST=y`.

## Build Architecture

Two-phase build via GNU Make → slave.mk → sonic-slave Docker container:

1. **Bookworm phase** — compile all packages (debs, python wheels, Docker images) into `target/debs/bookworm/`
2. **Trixie phase** — assemble final image from phase 1 packages into `target/debs/trixie/`

Makefile invokes `Makefile.work` with different `BLDENV` per phase. The `configure` target creates per-distro directories.

## Configuration

All knobs in `rules/config`. Override in `rules/config.user` (gitignored, persists across rebases).

### Key Knobs

| Knob | Default | Recommended | Effect |
|------|---------|-------------|--------|
| `SONIC_CONFIG_BUILD_JOBS` | 1 | 4 | Parallel top-level package builds |
| `SONIC_CONFIG_MAKE_JOBS` | `$(nproc)` | default | Compiler threads per package |
| `BUILD_SKIP_TEST` | n | y (dev) | Skip unit tests |
| `SONIC_BUILD_MEMORY` | unset | 24g | Docker `--memory` — contains OOM in container |
| `SONIC_DPKG_CACHE_METHOD` | none | rwcache | Cache .deb packages for incremental builds |
| `DEFAULT_BUILD_LOG_TIMESTAMP` | none | simple | Timestamps in build logs |
| `SONIC_CONFIG_USE_NATIVE_DOCKERD_FOR_BUILD` | unset | y | Host Docker daemon instead of DinD |

### Recommended `rules/config.user`

```makefile
SONIC_CONFIG_BUILD_JOBS = 4
BUILD_SKIP_TEST = y
SONIC_BUILD_MEMORY = 24g
DEFAULT_BUILD_LOG_TIMESTAMP = simple
```

## Parallelism

**Rule of thumb:** `JOBS × 6GB ≤ available RAM`.

- JOBS=1: ~3h VS build, ~10GB RAM
- JOBS=4: significant speedup, ~20GB RAM
- JOBS=8: OOM risk on <48GB RAM

**Why JOBS=1 is slow:** 64/194 packages depend on `libswsscommon` (critical path bottleneck). JOBS=1 leaves most cores idle.

## Memory Protection

Without limits, parallel builds can trigger the **kernel OOM killer** on any host process.

```bash
# Container-scoped OOM (host stays healthy):
SONIC_BUILD_MEMORY = 24g
# Or via CLI:
make SONIC_BUILDER_EXTRA_CMDLINE="--memory=24g" ...
```

## Caching

### DPKG cache (package-level)
```makefile
SONIC_DPKG_CACHE_METHOD = rwcache
SONIC_DPKG_CACHE_SOURCE = /var/cache/sonic/artifacts
```

### Version cache (downloads)
```makefile
SONIC_VERSION_CACHE_METHOD = cache
```

## Rebuilding a Single Package

```bash
make target/debs/bookworm/sonic-utilities_1.2-1_all.deb
make target/docker-syncd-vs.gz
ls target/debs/bookworm/ | grep <name>
```

## Clean Builds

When to clean: after branch switch, rebase, or unexplained failures.

```bash
rm -rf target/*   # always full clean, not selective
make configure PLATFORM=vs
make SONIC_BUILD_JOBS=4 target/sonic-vs.img.gz
```

> Stale artifacts (`.bin`, squashfs) confuse make into skipping phases.

## Submodules

```bash
make init                                          # after clone or pull
git submodule update --init --force src/<module>    # fix corrupted submodule
```

SSH clone is more reliable than HTTPS (HTTPS can give HTTP 500).

## Common Pitfalls

For detailed troubleshooting, see `references/troubleshooting.md`.

## Prerequisites

See `references/prerequisites.md` for host setup (Docker, Python, jinjanator).

## VS Platform Notes

See `references/vs-platform.md` for VS-specific details (TAP devices, port mapping, sai.profile, oper speed).

## PR Submission

- Single commit per PR (squash before push)
- `git commit -s` for DCO sign-off
- Rebase to latest master before force-push
- Add tests — run `BUILD_SKIP_TEST=n` at least once
- Monitor CI after push

## [Additional Markdown]

### references/prerequisites.md

# Prerequisites

## Hardware

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| CPU | 4 cores | 16+ cores |
| RAM | 8 GB | 32 GB+ |
| Disk | 300 GB free | 500 GB+ |
| KVM | Required | Required (nested virt for VMs) |

## Host OS

Ubuntu 22.04 or 24.04 recommended.

## Python & Jinja

```bash
sudo apt install -y python3-pip
pip3 install --user jinjanator
```

> `j2cli` is broken on Python 3.12+ (uses removed `imp` module). Use `jinjanator` — drop-in replacement.

Ensure `~/.local/bin` is in `$PATH` (re-login after install).

## Docker

```bash
sudo apt install -y docker-ce docker-ce-cli
sudo gpasswd -a ${USER} docker
newgrp docker  # or re-login
sudo modprobe overlay
```

Linux kernel 5.3+ requires Docker 20.10.10+ (clone3 syscall).

Remove any snap-based Docker installation first to avoid read-only filesystem bugs.

## Automated Setup

A local copy of the upstream prerequisites script is bundled at `scripts/prerequisites.sh` (relative to this skill's root).

```bash
# Run the bundled script (no network fetch needed):
bash <skill_dir>/scripts/prerequisites.sh

# Override defaults via env vars:
SONIC_REPO=git@github.com:sonic-net/sonic-buildimage.git \
SONIC_DIR=~/sonic-buildimage \
BRANCH=master \
  bash <skill_dir>/scripts/prerequisites.sh
```

Installs pip, jinjanator, Docker, configures groups, and clones the repo with submodules.

> The script is sourced from `sonic-buildimage/scripts/prerequisites.sh`. To update, copy the latest version from the repo.

### references/troubleshooting.md

# Troubleshooting

## Common Build Failures

| Problem | Cause | Fix |
|---------|-------|-----|
| `j2: command not found` | Python 3.12+ removed `imp` | `pip3 install jinjanator` |
| Build dies silently | OOM killer | Set `SONIC_BUILD_MEMORY`, reduce JOBS |
| Trixie phase missing | Stale artifacts in `target/` | `rm -rf target/*` and rebuild |
| `sg docker` nesting fails | Docker group session lost in subshell | Keep `sg docker` as outermost wrapper |
| `make: Nothing to be done` | Stale target files exist | Clean `target/` completely |
| DCO check fails on PR | Missing `Signed-off-by` | `git commit --amend --signoff` + force-push |
| Submodule checkout fails | HTTPS HTTP 500 | Use SSH remotes |
| Container exits immediately | `nohup bash -c 'sg docker -c "..."'` nesting | Use `sg docker -c 'nohup make ...'` (sg outermost) |

## Diagnosing OOM

Check kernel logs after a silent build death:

```bash
dmesg | grep -i "oom\|killed" | tail -20
```

Look for `CONSTRAINT_MEMCG` (container OOM, expected with `SONIC_BUILD_MEMORY`) vs system-wide OOM (dangerous).

## Diagnosing Stale Artifacts

If make skips phases or produces incomplete images:

```bash
ls -la target/*.bin target/*.gz target/*.squashfs 2>/dev/null
```

If any exist from a prior build, `rm -rf target/*` and reconfigure.

## Build Monitoring

```bash
# Live resource usage
watch -n5 'uptime && free -h && docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}"'

# Check build container is running
docker ps | grep sonic

# Per-package logs (when main log is sparse)
ls target/debs/bookworm/*.log
```

## Docker Image Cleanup

Build images accumulate (~14GB each):

```bash
docker system df
docker image prune -a --filter "until=72h"
docker images | grep sonic-slave | awk '{print $3}' | xargs docker rmi
```

### references/vs-platform.md

# VS Platform Notes

## Architecture

VS (Virtual Switch) simulates a BCM56850 ASIC using TAP devices inside a KVM VM.

## Port Mapping

VS uses TAP devices with `SAI_VS_HOSTIF_USE_TAP_DEVICE=true`:

- eth1 → Ethernet0
- eth2 → Ethernet4
- eth3 → Ethernet8
- First 3 virtio NICs after eth0 (management)
- Remaining 29 ports: TAP devices exist but no backing NIC → oper=down

Port config: `/usr/share/sonic/device/x86_64-kvm_x86_64-r0/Force10-S6000/port_config.ini`

## SAI Profiles

**Master template:** `src/sonic-device-data/src/sai.vs_profile` — gets copied as `sai.profile` into ALL ~200 VS HwSKU dirs at build time.

Individual files under `src/device/x86_64-kvm_x86_64-r0/` are **gitignored and auto-generated** — edit only the templates.

`device/virtual/` profiles are used by `docker-sonic-vs` (single-container variant), NOT by full KVM image.

SAI profile inside running VM: `/etc/sai.d/sai.profile` (syncd container).

## Oper Speed

virtio NICs report `-1` for link speed via sysfs, causing VS SAI to report `0xFFFFFFFF` oper speed.

Fix: `SAI_VS_USE_CONFIGURED_SPEED_AS_OPER_SPEED=true` in sai.profile makes ports report configured speed instead.

## Testing on VS VM

```bash
# Deploy image
sudo virt-install --name sonic-vs --ram 4096 --vcpus 4 \
  --disk path=sonic-vs.img,format=raw --import --os-variant debian12

# SSH access
ssh admin@<vm-ip>  # default password: YourPaSsWoRd

# Verify
show version
show interfaces status
show ip bgp summary
```

## sonic-cfggen Template Testing

`sonic-cfggen -t template.j2` uses `os.path.basename()` + FileSystemLoader with `['/', '/usr/share/sonic/templates']`. System template is found before your file. Must copy patched template to `/usr/share/sonic/templates/` for VM testing.


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "rustiqly",
  "slug": "sonic-build",
  "displayName": "sonic-build",
  "latest": {
    "version": "1.1.0",
    "publishedAt": 1771126384324,
    "commit": "https://github.com/openclaw/skills/commit/e22e4eaac166a07d1a9c244e062e6a3e238a394e"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1770967691179,
      "commit": "https://github.com/openclaw/skills/commit/3115d58a140cd3bcc609f08eb57712ca72281cc7"
    }
  ]
}
```

### scripts/prerequisites.sh

```shell
#!/usr/bin/env bash
# Strict mode: exit on error, undefined variable, or pipeline failure
set -euo pipefail

###############################################
# Error Handling
###############################################
trap 'echo "[ERROR] Script failed at line $LINENO. Exiting."; exit 1' ERR

# Wrapper to provide better log messages for each step
run_step() {
    local msg="$1"
    shift
    echo "==> $msg"
    "$@"
    echo "==> Completed: $msg"
}

###############################################
# Configurable Variables
# Can be overridden via environment variables:
#   SONIC_REPO=<url> SONIC_DIR=<path> BRANCH=<name> bash prerequisites.sh
###############################################
SONIC_REPO="${SONIC_REPO:-https://github.com/sonic-net/sonic-buildimage.git}"
SONIC_DIR="${SONIC_DIR:-$HOME/sonic-buildimage}"
BRANCH="${BRANCH:-master}"

###############################################
# Steps Begin
###############################################

run_step "Updating apt package index" \
    sudo apt update

run_step "Installing prerequisites (python3-pip, git)" \
    sudo apt install -y python3-pip git

run_step "Installing jinjanator (j2)" \
    bash -c 'pip3 install --user jinjanator || sudo apt-get install -y j2cli'

echo "==> Testing j2 availability..."
if ! command -v j2 >/dev/null 2>&1; then
    echo "[ERROR] j2 is not runnable."
    echo "If installed via pip, ensure ~/.local/bin is in your PATH."
    echo "Please logout and login, then run the script again."
    exit 1
else
    echo "==> j2 is available: $(command -v j2)"
fi

###############################################
# Docker Install Check
###############################################
if ! command -v docker >/dev/null 2>&1; then
    run_step "Installing Docker dependencies" \
        sudo apt install -y ca-certificates curl gnupg lsb-release

    run_step "Adding Docker GPG key" \
        bash -c "curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg"

    run_step "Adding Docker apt repository" \
        bash -c "echo \
        \"deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] \
        https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable\" \
        | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null"

    run_step "Updating apt after adding Docker repo" \
        sudo apt update

    run_step "Installing Docker Engine" \
        sudo apt install -y docker-ce docker-ce-cli containerd.io
else
    echo "==> Docker already installed, skipping."
fi

run_step "Adding user '${USER}' to docker group" \
    sudo gpasswd -a "${USER}" docker

echo "==> Testing Docker availability without sudo..."
if ! docker ps >/dev/null 2>&1; then
    echo "[WARNING] Docker cannot be run without sudo yet."
    echo "Please log out and log back in for the docker group membership to take effect."
    echo "After logging back in, you can continue with the build process."
else
    echo "==> Docker is available without sudo."
fi

###############################################
# Clone SONiC Repo
###############################################
if [ -d "$SONIC_DIR" ]; then
    echo "==> Directory $SONIC_DIR already exists, skipping clone."
else
    run_step "Cloning SONiC repository" \
        git clone --recurse-submodules "$SONIC_REPO" "$SONIC_DIR"
fi

cd "$SONIC_DIR"

run_step "Checking out branch ${BRANCH}" \
    git checkout "${BRANCH}"

run_step "Fetching latest code" \
    git fetch

###############################################
# Done
###############################################
echo "===================================================="
echo "Done!"
echo "===================================================="

```

